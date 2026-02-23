"""
Module de base de données – Gestion de l'agenda (SQLite).
Source unique de vérité pour les événements, notifications et journal de décisions.
"""

import sqlite3
import uuid
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

DB_PATH = Path(__file__).parent.parent / "agenda.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db():
    """Initialise les tables de la base de données."""
    conn = get_connection()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS events (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'confirmed',
            movability TEXT NOT NULL DEFAULT 'flexible',
            type TEXT NOT NULL DEFAULT 'meeting',
            slot_type TEXT NOT NULL DEFAULT 'rendez_vous',
            priority INTEGER NOT NULL DEFAULT 5,
            location TEXT,
            participants TEXT,
            created_by TEXT NOT NULL DEFAULT 'dirigeant',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            notes TEXT
        );

        CREATE TABLE IF NOT EXISTS notifications (
            id TEXT PRIMARY KEY,
            event_id TEXT NOT NULL,
            action TEXT NOT NULL,
            performed_by TEXT NOT NULL,
            message TEXT NOT NULL,
            read INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS decision_log (
            id TEXT PRIMARY KEY,
            event_id TEXT NOT NULL,
            action TEXT NOT NULL,
            performed_by TEXT NOT NULL,
            reason TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE CASCADE
        );
    """)
    conn.commit()
    conn.close()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _now_iso() -> str:
    return datetime.now().isoformat()


def _row_to_dict(row: sqlite3.Row) -> dict:
    return dict(row)


def _parse_participants(raw: Optional[str]) -> list[str]:
    if not raw:
        return []
    return [p.strip() for p in raw.split(",") if p.strip()]


def _serialize_participants(participants: list[str] | None) -> str | None:
    if not participants:
        return None
    return ",".join(participants)


# ---------------------------------------------------------------------------
# EVENTS – CRUD
# ---------------------------------------------------------------------------

def create_event(
    title: str,
    start_time: str,
    end_time: str,
    status: str = "confirmed",
    movability: str = "flexible",
    event_type: str = "meeting",
    slot_type: str = "rendez_vous",
    priority: int = 5,
    location: str | None = None,
    participants: list[str] | None = None,
    created_by: str = "dirigeant",
    notes: str | None = None,
) -> dict:
    """Crée un événement et retourne le dict complet."""
    event_id = f"evt_{uuid.uuid4().hex[:8]}"
    now = _now_iso()
    conn = get_connection()
    conn.execute(
        """INSERT INTO events
           (id, title, start_time, end_time, status, movability, type, slot_type,
            priority, location, participants, created_by, created_at, updated_at, notes)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            event_id, title, start_time, end_time, status, movability,
            event_type, slot_type, priority, location,
            _serialize_participants(participants),
            created_by, now, now, notes,
        ),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM events WHERE id = ?", (event_id,)).fetchone()
    conn.close()
    return _row_to_dict(row)


def get_event(event_id: str) -> dict | None:
    conn = get_connection()
    row = conn.execute("SELECT * FROM events WHERE id = ?", (event_id,)).fetchone()
    conn.close()
    return _row_to_dict(row) if row else None


def get_events(from_dt: str, to_dt: str) -> list[dict]:
    """Retourne les événements dont la plage chevauche [from_dt, to_dt]."""
    conn = get_connection()
    rows = conn.execute(
        """SELECT * FROM events
           WHERE start_time < ? AND end_time > ?
             AND status != 'cancelled'
           ORDER BY start_time""",
        (to_dt, from_dt),
    ).fetchall()
    conn.close()
    return [_row_to_dict(r) for r in rows]


def get_all_events() -> list[dict]:
    """Retourne tous les événements non annulés."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM events WHERE status != 'cancelled' ORDER BY start_time"
    ).fetchall()
    conn.close()
    return [_row_to_dict(r) for r in rows]


def update_event(event_id: str, **changes) -> dict | None:
    """Met à jour un événement. Retourne le dict mis à jour ou None."""
    allowed = {
        "title", "start_time", "end_time", "status", "movability",
        "type", "slot_type", "priority", "location", "participants",
        "notes",
    }
    filtered = {k: v for k, v in changes.items() if k in allowed and v is not None}
    if not filtered:
        return get_event(event_id)

    if "participants" in filtered and isinstance(filtered["participants"], list):
        filtered["participants"] = _serialize_participants(filtered["participants"])

    filtered["updated_at"] = _now_iso()
    set_clause = ", ".join(f"{k} = ?" for k in filtered)
    values = list(filtered.values()) + [event_id]

    conn = get_connection()
    conn.execute(f"UPDATE events SET {set_clause} WHERE id = ?", values)
    conn.commit()
    row = conn.execute("SELECT * FROM events WHERE id = ?", (event_id,)).fetchone()
    conn.close()
    return _row_to_dict(row) if row else None


def delete_event(event_id: str) -> bool:
    """Supprime (annule) un événement."""
    conn = get_connection()
    conn.execute(
        "UPDATE events SET status = 'cancelled', updated_at = ? WHERE id = ?",
        (_now_iso(), event_id),
    )
    conn.commit()
    conn.close()
    return True


# ---------------------------------------------------------------------------
# CONFLICT DETECTION
# ---------------------------------------------------------------------------

def check_conflicts(
    start_time: str,
    end_time: str,
    exclude_event_id: str | None = None,
) -> dict:
    """
    Vérifie les conflits pour un créneau donné.
    Retourne : { conflict_level, conflicts_with, message }
    """
    conn = get_connection()
    query = """
        SELECT * FROM events
        WHERE start_time < ? AND end_time > ?
          AND status != 'cancelled'
    """
    params: list = [end_time, start_time]
    if exclude_event_id:
        query += " AND id != ?"
        params.append(exclude_event_id)

    rows = conn.execute(query, params).fetchall()
    conn.close()

    if not rows:
        return {
            "conflict_level": "none",
            "conflicts_with": [],
            "message": "Aucun conflit détecté.",
        }

    conflicts = [_row_to_dict(r) for r in rows]
    conflict_ids = [c["id"] for c in conflicts]

    # Déterminer le niveau de conflit
    has_hard = any(
        c["movability"] == "non_deplacable" and c["status"] == "confirmed"
        for c in conflicts
    )
    has_protected = any(c["slot_type"] == "protected" for c in conflicts)
    has_unavailable = any(c["slot_type"] == "unavailable" for c in conflicts)

    if has_hard or has_unavailable:
        level = "hard"
        msg = "⚠️ Conflit critique : chevauchement avec un rendez-vous non déplaçable ou un créneau bloqué."
    elif has_protected:
        level = "hard"
        msg = "⚠️ Conflit : ce créneau est un temps protégé (focus / personnel)."
    else:
        level = "soft"
        msg = "⚠️ Conflit souple : chevauchement avec un rendez-vous déplaçable."

    return {
        "conflict_level": level,
        "conflicts_with": conflict_ids,
        "message": msg,
    }


def check_duplicates(
    title: str,
    start_time: str,
    participants: list[str] | None = None,
) -> dict:
    """Détecte les doublons potentiels."""
    from datetime import datetime as dt

    try:
        ref = dt.fromisoformat(start_time)
    except ValueError:
        return {"is_duplicate": False, "duplicates": [], "message": ""}

    window_start = (ref - timedelta(minutes=15)).isoformat()
    window_end = (ref + timedelta(minutes=15)).isoformat()

    conn = get_connection()
    rows = conn.execute(
        """SELECT * FROM events
           WHERE start_time >= ? AND start_time <= ?
             AND status != 'cancelled'""",
        (window_start, window_end),
    ).fetchall()
    conn.close()

    duplicates = []
    title_lower = title.lower()
    for row in rows:
        r = _row_to_dict(row)
        if title_lower in r["title"].lower() or r["title"].lower() in title_lower:
            duplicates.append(r)
        elif participants:
            existing_p = _parse_participants(r.get("participants"))
            if set(participants) & set(existing_p):
                duplicates.append(r)

    if duplicates:
        return {
            "is_duplicate": True,
            "duplicates": [d["id"] for d in duplicates],
            "message": f"⚠️ Doublon potentiel détecté avec {len(duplicates)} rendez-vous similaire(s).",
        }

    return {"is_duplicate": False, "duplicates": [], "message": ""}


# ---------------------------------------------------------------------------
# NOTIFICATIONS
# ---------------------------------------------------------------------------

def create_notification(
    event_id: str,
    action: str,
    performed_by: str,
    message: str,
) -> dict:
    notif_id = f"notif_{uuid.uuid4().hex[:8]}"
    now = _now_iso()
    conn = get_connection()
    conn.execute(
        """INSERT INTO notifications (id, event_id, action, performed_by, message, read, created_at)
           VALUES (?, ?, ?, ?, ?, 0, ?)""",
        (notif_id, event_id, action, performed_by, message, now),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM notifications WHERE id = ?", (notif_id,)).fetchone()
    conn.close()
    return _row_to_dict(row)


def get_notifications(unread_only: bool = False) -> list[dict]:
    conn = get_connection()
    query = "SELECT * FROM notifications"
    if unread_only:
        query += " WHERE read = 0"
    query += " ORDER BY created_at DESC"
    rows = conn.execute(query).fetchall()
    conn.close()
    return [_row_to_dict(r) for r in rows]


def mark_notification_read(notif_id: str) -> bool:
    conn = get_connection()
    conn.execute("UPDATE notifications SET read = 1 WHERE id = ?", (notif_id,))
    conn.commit()
    conn.close()
    return True


def mark_all_notifications_read() -> bool:
    conn = get_connection()
    conn.execute("UPDATE notifications SET read = 1")
    conn.commit()
    conn.close()
    return True


# ---------------------------------------------------------------------------
# DECISION LOG
# ---------------------------------------------------------------------------

def log_decision(
    event_id: str,
    action: str,
    performed_by: str,
    reason: str | None = None,
) -> dict:
    log_id = f"log_{uuid.uuid4().hex[:8]}"
    now = _now_iso()
    conn = get_connection()
    conn.execute(
        """INSERT INTO decision_log (id, event_id, action, performed_by, reason, created_at)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (log_id, event_id, action, performed_by, reason, now),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM decision_log WHERE id = ?", (log_id,)).fetchone()
    conn.close()
    return _row_to_dict(row)


# ---------------------------------------------------------------------------
# TENTATIVES
# ---------------------------------------------------------------------------

def get_pending_tentatives() -> list[dict]:
    """Retourne tous les rendez-vous tentatifs non annulés."""
    conn = get_connection()
    rows = conn.execute(
        """SELECT * FROM events
           WHERE status = 'tentative' AND status != 'cancelled'
           ORDER BY start_time"""
    ).fetchall()
    conn.close()
    return [_row_to_dict(r) for r in rows]


def confirm_tentative(event_id: str) -> dict | None:
    """Confirme un rendez-vous tentatif."""
    return update_event(event_id, status="confirmed")


# ---------------------------------------------------------------------------
# SEED DATA (pour le développement)
# ---------------------------------------------------------------------------

def seed_demo_data():
    """Insère des données de démo si la base est vide."""
    conn = get_connection()
    count = conn.execute("SELECT COUNT(*) FROM events").fetchone()[0]
    conn.close()

    if count > 0:
        return

    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)

    demo_events = [
        {
            "title": "Comité de direction",
            "start_time": (today.replace(hour=9, minute=0)).isoformat(),
            "end_time": (today.replace(hour=10, minute=30)).isoformat(),
            "status": "confirmed",
            "movability": "non_deplacable",
            "event_type": "meeting",
            "slot_type": "rendez_vous",
            "priority": 2,
            "location": "Salle du conseil",
            "participants": ["DG", "DAF", "DRH", "DSI"],
            "created_by": "secretaire",
        },
        {
            "title": "Point projet Alpha",
            "start_time": (today.replace(hour=11, minute=0)).isoformat(),
            "end_time": (today.replace(hour=11, minute=45)).isoformat(),
            "status": "confirmed",
            "movability": "flexible",
            "event_type": "meeting",
            "slot_type": "rendez_vous",
            "priority": 5,
            "location": "Bureau",
            "participants": ["Chef de projet Alpha"],
            "created_by": "secretaire",
        },
        {
            "title": "Déjeuner client Dupont",
            "start_time": (today.replace(hour=12, minute=30)).isoformat(),
            "end_time": (today.replace(hour=14, minute=0)).isoformat(),
            "status": "confirmed",
            "movability": "non_deplacable",
            "event_type": "meeting",
            "slot_type": "rendez_vous",
            "priority": 1,
            "location": "Restaurant Le Comptoir",
            "participants": ["M. Dupont", "Mme Martin"],
            "created_by": "secretaire",
        },
        {
            "title": "Temps focus – préparation CA",
            "start_time": (today.replace(hour=14, minute=30)).isoformat(),
            "end_time": (today.replace(hour=16, minute=0)).isoformat(),
            "status": "confirmed",
            "movability": "flexible",
            "event_type": "focus",
            "slot_type": "protected",
            "priority": 6,
            "created_by": "dirigeant",
            "notes": "Préparation du Conseil d'Administration de vendredi",
        },
        {
            "title": "Call partenaire stratégique",
            "start_time": (today.replace(hour=16, minute=30)).isoformat(),
            "end_time": (today.replace(hour=17, minute=0)).isoformat(),
            "status": "tentative",
            "movability": "flexible",
            "event_type": "meeting",
            "slot_type": "rendez_vous",
            "priority": 3,
            "participants": ["Partenaire XYZ"],
            "created_by": "dirigeant",
            "notes": "À confirmer – discussion informelle",
        },
        {
            "title": "Réunion équipe commerciale",
            "start_time": (today + timedelta(days=1)).replace(hour=10, minute=0).isoformat(),
            "end_time": (today + timedelta(days=1)).replace(hour=11, minute=0).isoformat(),
            "status": "confirmed",
            "movability": "flexible",
            "event_type": "meeting",
            "slot_type": "rendez_vous",
            "priority": 4,
            "participants": ["Équipe commerciale"],
            "created_by": "secretaire",
        },
    ]

    for evt in demo_events:
        create_event(**evt)

    print(f"✅ {len(demo_events)} événements de démo créés.")

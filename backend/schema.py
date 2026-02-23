"""
Schéma GraphQL – Strawberry
Définit les types, queries, mutations et subscriptions pour l'agenda.
"""

import strawberry
from datetime import datetime
from typing import Optional
from backend import database as db


# ---------------------------------------------------------------------------
# Types
# ---------------------------------------------------------------------------

@strawberry.type
class Event:
    id: str
    title: str
    start_time: str
    end_time: str
    status: str
    movability: str
    type: str
    slot_type: str
    priority: int
    location: Optional[str]
    participants: Optional[str]
    created_by: str
    created_at: str
    updated_at: str
    notes: Optional[str]

    @strawberry.field
    def participants_list(self) -> list[str]:
        if not self.participants:
            return []
        return [p.strip() for p in self.participants.split(",") if p.strip()]


@strawberry.type
class ConflictResult:
    conflict_level: str
    conflicts_with: list[str]
    message: str


@strawberry.type
class DuplicateResult:
    is_duplicate: bool
    duplicates: list[str]
    message: str


@strawberry.type
class Notification:
    id: str
    event_id: str
    action: str
    performed_by: str
    message: str
    read: bool
    created_at: str


@strawberry.type
class DecisionLog:
    id: str
    event_id: str
    action: str
    performed_by: str
    reason: Optional[str]
    created_at: str


@strawberry.type
class OperationResult:
    success: bool
    message: str


# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------

@strawberry.input
class CreateEventInput:
    title: str
    start_time: str
    end_time: str
    status: str = "confirmed"
    movability: str = "flexible"
    type: str = "meeting"
    slot_type: str = "rendez_vous"
    priority: int = 5
    location: Optional[str] = None
    participants: Optional[str] = None
    created_by: str = "dirigeant"
    notes: Optional[str] = None


@strawberry.input
class UpdateEventInput:
    title: Optional[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    status: Optional[str] = None
    movability: Optional[str] = None
    type: Optional[str] = None
    slot_type: Optional[str] = None
    priority: Optional[int] = None
    location: Optional[str] = None
    participants: Optional[str] = None
    notes: Optional[str] = None


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _dict_to_event(d: dict) -> Event:
    return Event(
        id=d["id"],
        title=d["title"],
        start_time=d["start_time"],
        end_time=d["end_time"],
        status=d["status"],
        movability=d["movability"],
        type=d["type"],
        slot_type=d["slot_type"],
        priority=d["priority"],
        location=d.get("location"),
        participants=d.get("participants"),
        created_by=d["created_by"],
        created_at=d["created_at"],
        updated_at=d["updated_at"],
        notes=d.get("notes"),
    )


def _dict_to_notification(d: dict) -> Notification:
    return Notification(
        id=d["id"],
        event_id=d["event_id"],
        action=d["action"],
        performed_by=d["performed_by"],
        message=d["message"],
        read=bool(d["read"]),
        created_at=d["created_at"],
    )


# ---------------------------------------------------------------------------
# Query
# ---------------------------------------------------------------------------

@strawberry.type
class Query:

    @strawberry.field
    def events(self, from_date: str, to_date: str) -> list[Event]:
        """Récupère les événements entre deux dates ISO."""
        rows = db.get_events(from_date, to_date)
        return [_dict_to_event(r) for r in rows]

    @strawberry.field
    def all_events(self) -> list[Event]:
        """Récupère tous les événements."""
        rows = db.get_all_events()
        return [_dict_to_event(r) for r in rows]

    @strawberry.field
    def event(self, id: str) -> Optional[Event]:
        """Récupère un événement par son ID."""
        row = db.get_event(id)
        return _dict_to_event(row) if row else None

    @strawberry.field
    def check_conflicts(self, start_time: str, end_time: str, exclude_event_id: Optional[str] = None) -> ConflictResult:
        """Vérifie les conflits pour un créneau donné."""
        result = db.check_conflicts(start_time, end_time, exclude_event_id)
        return ConflictResult(**result)

    @strawberry.field
    def check_duplicates(self, title: str, start_time: str, participants: Optional[str] = None) -> DuplicateResult:
        """Vérifie les doublons potentiels."""
        p_list = [p.strip() for p in participants.split(",") if p.strip()] if participants else None
        result = db.check_duplicates(title, start_time, p_list)
        return DuplicateResult(**result)

    @strawberry.field
    def pending_tentatives(self) -> list[Event]:
        """Liste les rendez-vous tentatifs en attente."""
        rows = db.get_pending_tentatives()
        return [_dict_to_event(r) for r in rows]

    @strawberry.field
    def notifications(self, unread_only: bool = False) -> list[Notification]:
        """Liste les notifications."""
        rows = db.get_notifications(unread_only)
        return [_dict_to_notification(r) for r in rows]


# ---------------------------------------------------------------------------
# Mutation
# ---------------------------------------------------------------------------

@strawberry.type
class Mutation:

    @strawberry.mutation
    def create_event(self, input: CreateEventInput) -> Event:
        """Crée un nouvel événement."""
        row = db.create_event(
            title=input.title,
            start_time=input.start_time,
            end_time=input.end_time,
            status=input.status,
            movability=input.movability,
            event_type=input.type,
            slot_type=input.slot_type,
            priority=input.priority,
            location=input.location,
            participants=[p.strip() for p in input.participants.split(",") if p.strip()] if input.participants else None,
            created_by=input.created_by,
            notes=input.notes,
        )
        # Notification automatique à la secrétaire
        db.create_notification(
            event_id=row["id"],
            action="created",
            performed_by=input.created_by,
            message=f"Nouveau rendez-vous créé : {input.title}",
        )
        db.log_decision(
            event_id=row["id"],
            action="created",
            performed_by=input.created_by,
        )
        return _dict_to_event(row)

    @strawberry.mutation
    def update_event(self, id: str, changes: UpdateEventInput) -> Optional[Event]:
        """Met à jour un événement existant."""
        changes_dict = {}
        for field in [
            "title", "start_time", "end_time", "status", "movability",
            "type", "slot_type", "priority", "location", "participants", "notes",
        ]:
            val = getattr(changes, field, None)
            if val is not None:
                changes_dict[field] = val

        row = db.update_event(id, **changes_dict)
        if row:
            db.create_notification(
                event_id=id,
                action="updated",
                performed_by="system",
                message=f"Rendez-vous modifié : {row['title']}",
            )
            db.log_decision(
                event_id=id,
                action="updated",
                performed_by="system",
            )
            return _dict_to_event(row)
        return None

    @strawberry.mutation
    def delete_event(self, id: str, reason: str = "") -> OperationResult:
        """Annule un événement."""
        event = db.get_event(id)
        if not event:
            return OperationResult(success=False, message="Événement introuvable.")

        db.delete_event(id)
        db.create_notification(
            event_id=id,
            action="deleted",
            performed_by="system",
            message=f"Rendez-vous annulé : {event['title']}. Raison : {reason or 'non précisée'}",
        )
        db.log_decision(
            event_id=id,
            action="deleted",
            performed_by="system",
            reason=reason,
        )
        return OperationResult(success=True, message=f"Rendez-vous « {event['title']} » annulé.")

    @strawberry.mutation
    def confirm_tentative(self, id: str) -> Optional[Event]:
        """Confirme un rendez-vous tentatif."""
        row = db.confirm_tentative(id)
        if row:
            db.create_notification(
                event_id=id,
                action="confirmed",
                performed_by="secretaire",
                message=f"Rendez-vous confirmé : {row['title']}",
            )
            return _dict_to_event(row)
        return None

    @strawberry.mutation
    def mark_notification_read(self, id: str) -> OperationResult:
        """Marque une notification comme lue."""
        db.mark_notification_read(id)
        return OperationResult(success=True, message="Notification marquée comme lue.")

    @strawberry.mutation
    def mark_all_notifications_read(self) -> OperationResult:
        """Marque toutes les notifications comme lues."""
        db.mark_all_notifications_read()
        return OperationResult(success=True, message="Toutes les notifications marquées comme lues.")


# ---------------------------------------------------------------------------
# Schema
# ---------------------------------------------------------------------------

schema = strawberry.Schema(query=Query, mutation=Mutation)

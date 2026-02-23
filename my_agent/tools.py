"""
Tools de l'agent IA – Fonctions métier pour la gestion de l'agenda.
Utilisés à la fois par l'agent google-adk et par l'endpoint de chat du backend.
"""

import json
from datetime import datetime, timedelta
from backend import database as db


def get_agenda_snapshot(from_date: str, to_date: str) -> dict:
    """Récupérer les rendez-vous de l'agenda entre deux dates.

    Args:
        from_date: Date/heure de début au format ISO (ex: 2026-02-23T00:00)
        to_date: Date/heure de fin au format ISO (ex: 2026-02-23T23:59)

    Returns:
        dict contenant la liste des événements trouvés
    """
    events = db.get_events(from_date, to_date)
    # Simplifier la sortie pour l'agent
    simplified = []
    for evt in events:
        simplified.append({
            "id": evt["id"],
            "title": evt["title"],
            "start": evt["start_time"],
            "end": evt["end_time"],
            "status": evt["status"],
            "movability": evt["movability"],
            "type": evt["type"],
            "location": evt.get("location", ""),
            "participants": evt.get("participants", ""),
        })
    return {"events": simplified}


def check_conflicts(start_time: str, end_time: str, exclude_event_id: str = "") -> dict:
    """Vérifier s'il y a des conflits sur un créneau donné.
    Toujours appeler AVANT de créer ou modifier un rendez-vous.

    Args:
        start_time: Début du créneau (format ISO)
        end_time: Fin du créneau (format ISO)
        exclude_event_id: ID d'un événement à exclure (pour les modifications)

    Returns:
        dict avec conflict_level (none/soft/hard), conflicts_with, message
    """
    excl = exclude_event_id if exclude_event_id else None
    return db.check_conflicts(start_time, end_time, excl)


def create_event(
    title: str,
    start_time: str,
    end_time: str,
    status: str = "confirmed",
    movability: str = "flexible",
    location: str = "",
    participants: str = "",
    notes: str = "",
) -> dict:
    """Créer un nouveau rendez-vous dans l'agenda.
    Toujours vérifier les conflits AVANT d'appeler cette fonction.

    Args:
        title: Titre du rendez-vous
        start_time: Date/heure de début (format ISO)
        end_time: Date/heure de fin (format ISO)
        status: Statut – confirmed ou tentative
        movability: flexible ou non_deplacable
        location: Lieu du rendez-vous
        participants: Participants séparés par des virgules
        notes: Notes additionnelles

    Returns:
        dict avec le rendez-vous créé
    """
    participants_list = (
        [p.strip() for p in participants.split(",") if p.strip()]
        if participants else None
    )
    event = db.create_event(
        title=title,
        start_time=start_time,
        end_time=end_time,
        status=status,
        movability=movability,
        location=location or None,
        participants=participants_list,
        created_by="dirigeant",
        notes=notes or None,
    )
    # Notification automatique
    db.create_notification(
        event_id=event["id"],
        action="created",
        performed_by="dirigeant",
        message=f"Le dirigeant a créé : {title}",
    )
    db.log_decision(
        event_id=event["id"],
        action="created",
        performed_by="dirigeant",
    )
    return {"success": True, "event_id": event["id"], "title": event["title"]}


def update_event(
    event_id: str,
    title: str = "",
    start_time: str = "",
    end_time: str = "",
    status: str = "",
    notes: str = "",
) -> dict:
    """Modifier un rendez-vous existant.

    Args:
        event_id: ID de l'événement à modifier
        title: Nouveau titre (laisser vide pour ne pas changer)
        start_time: Nouvelle heure de début (laisser vide pour ne pas changer)
        end_time: Nouvelle heure de fin (laisser vide pour ne pas changer)
        status: Nouveau statut (laisser vide pour ne pas changer)
        notes: Nouvelles notes (laisser vide pour ne pas changer)

    Returns:
        dict avec le résultat de la modification
    """
    changes = {}
    if title:
        changes["title"] = title
    if start_time:
        changes["start_time"] = start_time
    if end_time:
        changes["end_time"] = end_time
    if status:
        changes["status"] = status
    if notes:
        changes["notes"] = notes

    event = db.update_event(event_id, **changes)
    if event:
        db.create_notification(
            event_id=event_id,
            action="updated",
            performed_by="dirigeant",
            message=f"Le dirigeant a modifié : {event['title']}",
        )
        db.log_decision(
            event_id=event_id,
            action="updated",
            performed_by="dirigeant",
        )
        return {"success": True, "event_id": event_id, "title": event["title"]}
    return {"success": False, "error": "Événement introuvable"}


def delete_event(event_id: str, reason: str = "") -> dict:
    """Annuler un rendez-vous. Toujours demander confirmation à l'utilisateur avant.

    Args:
        event_id: ID de l'événement à annuler
        reason: Raison de l'annulation

    Returns:
        dict avec le résultat de l'annulation
    """
    event = db.get_event(event_id)
    if not event:
        return {"success": False, "error": "Événement introuvable"}

    db.delete_event(event_id)
    db.create_notification(
        event_id=event_id,
        action="deleted",
        performed_by="dirigeant",
        message=f"Le dirigeant a annulé : {event['title']}. Raison : {reason or 'non précisée'}",
    )
    db.log_decision(
        event_id=event_id,
        action="deleted",
        performed_by="dirigeant",
        reason=reason,
    )
    return {"success": True, "message": f"Rendez-vous « {event['title']} » annulé."}


def get_pending_tentatives() -> dict:
    """Lister tous les rendez-vous tentatifs en attente de confirmation.

    Returns:
        dict contenant la liste des rendez-vous tentatifs
    """
    tentatives = db.get_pending_tentatives()
    simplified = []
    for evt in tentatives:
        simplified.append({
            "id": evt["id"],
            "title": evt["title"],
            "start": evt["start_time"],
            "end": evt["end_time"],
            "participants": evt.get("participants", ""),
        })
    return {"tentatives": simplified}

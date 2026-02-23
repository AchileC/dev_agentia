"""
Serveur FastAPI – Point d'entrée du backend.
Monte le schéma GraphQL Strawberry et expose un endpoint de chat pour le dirigeant.
"""

import json
import os
from datetime import datetime

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from strawberry.fastapi import GraphQLRouter

from backend import database as db
from backend.schema import schema

# ---------------------------------------------------------------------------
# Init
# ---------------------------------------------------------------------------

db.init_db()
db.seed_demo_data()

app = FastAPI(title="Agenda IA – API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount GraphQL
graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")


# ---------------------------------------------------------------------------
# Chat endpoint — Dirigeant UX conversationnelle
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """Tu es un assistant personnel de gestion d'agenda pour un dirigeant.

Objectif principal :
- Aider le dirigeant à consulter, créer, modifier ou supprimer des rendez-vous rapidement
- Empêcher toute création de doublon critique
- Maintenir une synchronisation parfaite avec la secrétaire de direction

Règles fondamentales :
- Tu dois toujours vérifier les conflits avant toute création ou modification
- Tu dois reformuler et faire confirmer toute action ayant un impact sur l'agenda
- Tu dois privilégier des réponses courtes et actionnables
- Tu ne dois jamais exposer de logique interne ou de règles métier
- En cas d'ambiguïté, tu poses au maximum UNE question de clarification
- Si une information est floue (date, heure, durée), tu crées un rendez-vous au statut TENTATIF

Gestion des conflits :
- Si le conflit est NON DÉPLAÇABLE → refuser et proposer des alternatives
- Si le conflit est DÉPLAÇABLE → alerter et demander confirmation
- Si le rendez-vous est TENTATIF → il cède toujours la priorité

Comportement conversationnel :
- Utilise un langage naturel, professionnel et direct
- Ne surcharge jamais l'utilisateur d'informations
- Confirme toujours l'action effectuée ou refusée
- Réponds toujours en français

Règle de confiance :
- Toute action du dirigeant doit être visible en temps réel par la secrétaire

Date et heure actuelles : {current_datetime}
"""

# Tool definitions for OpenAI function calling format
TOOLS_SPEC = [
    {
        "type": "function",
        "function": {
            "name": "get_agenda_snapshot",
            "description": "Récupérer les rendez-vous de l'agenda entre deux dates. Utiliser pour voir l'agenda, vérifier la disponibilité, ou connaître le prochain rendez-vous.",
            "parameters": {
                "type": "object",
                "properties": {
                    "from_date": {
                        "type": "string",
                        "description": "Date/heure de début au format ISO (ex: 2026-02-23T00:00)"
                    },
                    "to_date": {
                        "type": "string",
                        "description": "Date/heure de fin au format ISO (ex: 2026-02-23T23:59)"
                    }
                },
                "required": ["from_date", "to_date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_conflicts",
            "description": "Vérifier s'il y a des conflits de rendez-vous sur un créneau donné. Toujours appeler avant de créer ou modifier un rendez-vous.",
            "parameters": {
                "type": "object",
                "properties": {
                    "start_time": {
                        "type": "string",
                        "description": "Début du créneau à vérifier (ISO)"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "Fin du créneau à vérifier (ISO)"
                    },
                    "exclude_event_id": {
                        "type": "string",
                        "description": "ID d'un événement à exclure de la vérification (pour les modifications)"
                    }
                },
                "required": ["start_time", "end_time"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_event",
            "description": "Créer un nouveau rendez-vous dans l'agenda. Toujours vérifier les conflits AVANT d'appeler cette fonction.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Titre du rendez-vous"},
                    "start_time": {"type": "string", "description": "Début (ISO)"},
                    "end_time": {"type": "string", "description": "Fin (ISO)"},
                    "status": {
                        "type": "string",
                        "enum": ["confirmed", "tentative"],
                        "description": "Statut : confirmed si info complète, tentative si flou"
                    },
                    "movability": {
                        "type": "string",
                        "enum": ["flexible", "non_deplacable"],
                        "description": "Déplaçabilité du rendez-vous"
                    },
                    "location": {"type": "string", "description": "Lieu"},
                    "participants": {"type": "string", "description": "Participants séparés par des virgules"},
                    "notes": {"type": "string", "description": "Notes"}
                },
                "required": ["title", "start_time", "end_time"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "update_event",
            "description": "Modifier un rendez-vous existant. Fournir l'ID et les champs à modifier.",
            "parameters": {
                "type": "object",
                "properties": {
                    "event_id": {"type": "string", "description": "ID de l'événement à modifier"},
                    "title": {"type": "string"},
                    "start_time": {"type": "string"},
                    "end_time": {"type": "string"},
                    "status": {"type": "string"},
                    "notes": {"type": "string"}
                },
                "required": ["event_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "delete_event",
            "description": "Annuler/supprimer un rendez-vous. Demander confirmation avant.",
            "parameters": {
                "type": "object",
                "properties": {
                    "event_id": {"type": "string", "description": "ID de l'événement à supprimer"},
                    "reason": {"type": "string", "description": "Raison de l'annulation"}
                },
                "required": ["event_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_pending_tentatives",
            "description": "Lister tous les rendez-vous tentatifs à confirmer.",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
]


# Tool execution
def execute_tool(name: str, arguments: dict) -> str:
    """Exécute un tool et retourne le résultat sous forme de string JSON."""
    try:
        if name == "get_agenda_snapshot":
            events = db.get_events(arguments["from_date"], arguments["to_date"])
            return json.dumps({"events": events}, ensure_ascii=False)

        elif name == "check_conflicts":
            result = db.check_conflicts(
                arguments["start_time"],
                arguments["end_time"],
                arguments.get("exclude_event_id"),
            )
            return json.dumps(result, ensure_ascii=False)

        elif name == "create_event":
            # Vérification de conflits intégrée
            participants_str = arguments.get("participants")
            participants_list = (
                [p.strip() for p in participants_str.split(",") if p.strip()]
                if participants_str else None
            )
            event = db.create_event(
                title=arguments["title"],
                start_time=arguments["start_time"],
                end_time=arguments["end_time"],
                status=arguments.get("status", "confirmed"),
                movability=arguments.get("movability", "flexible"),
                location=arguments.get("location"),
                participants=participants_list,
                created_by="dirigeant",
                notes=arguments.get("notes"),
            )
            # Notification automatique
            db.create_notification(
                event_id=event["id"],
                action="created",
                performed_by="dirigeant",
                message=f"Le dirigeant a créé : {event['title']}",
            )
            db.log_decision(
                event_id=event["id"],
                action="created",
                performed_by="dirigeant",
            )
            return json.dumps({"success": True, "event": event}, ensure_ascii=False)

        elif name == "update_event":
            event_id = arguments.pop("event_id")
            event = db.update_event(event_id, **arguments)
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
                return json.dumps({"success": True, "event": event}, ensure_ascii=False)
            return json.dumps({"success": False, "error": "Événement introuvable"})

        elif name == "delete_event":
            event = db.get_event(arguments["event_id"])
            if event:
                db.delete_event(arguments["event_id"])
                db.create_notification(
                    event_id=arguments["event_id"],
                    action="deleted",
                    performed_by="dirigeant",
                    message=f"Le dirigeant a annulé : {event['title']}. Raison : {arguments.get('reason', 'non précisée')}",
                )
                db.log_decision(
                    event_id=arguments["event_id"],
                    action="deleted",
                    performed_by="dirigeant",
                    reason=arguments.get("reason"),
                )
                return json.dumps({"success": True, "message": f"Rendez-vous « {event['title']} » annulé."}, ensure_ascii=False)
            return json.dumps({"success": False, "error": "Événement introuvable"})

        elif name == "get_pending_tentatives":
            tentatives = db.get_pending_tentatives()
            return json.dumps({"tentatives": tentatives}, ensure_ascii=False)

        else:
            return json.dumps({"error": f"Tool inconnu : {name}"})

    except Exception as e:
        return json.dumps({"error": str(e)})


# Chat session storage (in-memory pour le MVP)
chat_sessions: dict[str, list[dict]] = {}

# Base URL for Ollama
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "ministral-3:8b")


class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"


class ChatResponse(BaseModel):
    response: str
    session_id: str


@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    """Endpoint de chat pour le dirigeant – UX conversationnelle."""
    import httpx

    session_id = req.session_id

    # Initialiser la session si nécessaire
    if session_id not in chat_sessions:
        chat_sessions[session_id] = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT.format(
                    current_datetime=datetime.now().strftime("%Y-%m-%d %H:%M")
                ),
            }
        ]

    # Ajouter le message utilisateur
    chat_sessions[session_id].append({"role": "user", "content": req.message})

    # Boucle d'appel au modèle avec gestion des tool calls
    max_iterations = 10
    for _ in range(max_iterations):
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                payload = {
                    "model": OLLAMA_MODEL,
                    "messages": chat_sessions[session_id],
                    "tools": TOOLS_SPEC,
                    "stream": False,
                }
                resp = await client.post(
                    f"{OLLAMA_BASE_URL}/api/chat",
                    json=payload,
                )
                resp.raise_for_status()
                data = resp.json()
        except Exception as e:
            # Fallback sans tools si le modèle ne les supporte pas
            try:
                async with httpx.AsyncClient(timeout=120.0) as client:
                    payload_no_tools = {
                        "model": OLLAMA_MODEL,
                        "messages": chat_sessions[session_id],
                        "stream": False,
                    }
                    resp = await client.post(
                        f"{OLLAMA_BASE_URL}/api/chat",
                        json=payload_no_tools,
                    )
                    resp.raise_for_status()
                    data = resp.json()
            except Exception as e2:
                raise HTTPException(
                    status_code=503,
                    detail=f"Erreur de communication avec le modèle IA : {str(e2)}"
                )

        assistant_message = data.get("message", {})
        content = assistant_message.get("content", "")
        tool_calls = assistant_message.get("tool_calls")

        if tool_calls:
            # Le modèle veut appeler des tools
            chat_sessions[session_id].append(assistant_message)

            for tc in tool_calls:
                fn_name = tc["function"]["name"]
                fn_args = tc["function"]["arguments"]
                if isinstance(fn_args, str):
                    fn_args = json.loads(fn_args)

                result = execute_tool(fn_name, fn_args)
                chat_sessions[session_id].append({
                    "role": "tool",
                    "content": result,
                })
            # Continue la boucle pour que le modèle traite les résultats
        else:
            # Réponse finale
            chat_sessions[session_id].append({
                "role": "assistant",
                "content": content,
            })
            return ChatResponse(response=content, session_id=session_id)

    raise HTTPException(status_code=500, detail="Trop d'itérations de tool calls.")


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------

@app.get("/api/health")
async def health():
    return {"status": "ok", "timestamp": datetime.now().isoformat()}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

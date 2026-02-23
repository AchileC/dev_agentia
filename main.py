"""
Agenda IA – Point d'entrée principal.
Lance le serveur backend (FastAPI + GraphQL) sur le port 8000.
"""

import uvicorn
from backend.server import app  # noqa: F401


def main():
    print("🚀 Démarrage d'Agenda IA – Backend API")
    print("   📡 GraphQL : http://localhost:8000/graphql")
    print("   💬 Chat    : http://localhost:8000/api/chat")
    print("   ❤️  Health  : http://localhost:8000/api/health")
    print()
    print("   🖥️  Frontend : lancez 'npm run dev' dans le dossier frontend/")
    print()
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()

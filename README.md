# 📅 Agenda IA – Assistant intelligent de gestion de rendez-vous

Application de gestion d'agenda pour un **dirigeant** et sa **secrétaire de direction**, avec un assistant IA conversationnel et détection intelligente des conflits.

## 🏗️ Architecture

```
├── backend/              # API GraphQL (FastAPI + Strawberry)
│   ├── database.py       # Couche données (SQLite)
│   ├── schema.py         # Schéma GraphQL (types, queries, mutations)
│   └── server.py         # Serveur FastAPI + endpoint chat
├── frontend/             # Interface Vue.js
│   └── src/
│       ├── views/
│       │   ├── LoginView.vue        # Sélection du profil
│       │   ├── DirigeanteView.vue   # Chat IA (dirigeant)
│       │   └── SecretaireView.vue   # Calendrier (secrétaire)
│       └── graphql/                 # Queries et mutations GraphQL
├── my_agent/             # Agent IA (Google ADK)
│   ├── agent.py          # Définition de l'agent + prompt système
│   └── tools.py          # Outils métier (CRUD agenda, conflits)
└── rules/                # Spécifications produit
```

## 🚀 Démarrage rapide

### Prérequis
- Python 3.12+
- Node.js 18+
- [Ollama](https://ollama.com/) avec le modèle Ministral (`ollama pull ministral-3:8b`)
- [uv](https://docs.astral.sh/uv/) (gestionnaire de paquets Python)

### 0. Préparer Ollama (IA)

```bash
# Télécharger le modèle Ministral (une seule fois)
ollama pull ministral-3:8b

# S'assurer qu'Ollama tourne
ollama serve
```

### 1. Backend (Terminal 1)

```bash
# Installer les dépendances Python
uv sync

# Lancer le serveur backend sur le port 8000
uv run python main.py
```

Le backend expose :
- **GraphQL** : http://localhost:8000/graphql (playground interactif)
- **Chat IA** : `POST http://localhost:8000/api/chat`
- **Health** : `GET http://localhost:8000/api/health`

### 2. Frontend (Terminal 2)

```bash
# Aller dans le dossier frontend
cd frontend

# Installer les dépendances Node (une seule fois)
npm install

# Lancer le serveur de développement Vue.js
npm run dev
```

L'application est accessible sur **http://localhost:5173**

### 3. Résumé – Lancement complet

```bash
# Terminal 1 – Backend
uv run python main.py

# Terminal 2 – Frontend
cd frontend && npm run dev

# Pré-requis – Ollama doit tourner (dans un 3ème terminal ou en service)
ollama serve
```

> **Ouvrir http://localhost:5173** dans le navigateur → choisir le profil **Dirigeant** (chat IA) ou **Secrétaire** (calendrier).

### 4. Agent IA (optionnel – mode ADK)

```bash
uv run adk run my_agent
```

## 👥 Deux profils utilisateur

### 👤 Dirigeant – Interface conversationnelle
- Chat en langage naturel avec l'assistant IA
- Consultation rapide (prochain RDV, résumé journée, vérification dispo)
- Création / modification / suppression de rendez-vous par la conversation
- Détection automatique des conflits et doublons
- Reformulation systématique avant action

### 📋 Secrétaire – Vue calendrier
- Calendrier interactif (jour / semaine / mois) via FullCalendar
- Panneau de notifications en temps réel
- Gestion des rendez-vous tentatifs (confirmer / supprimer)
- Formulaire de création avec vérification de conflits
- Détail des événements en modal

## 🔧 API GraphQL

### Queries
| Query | Description |
|-------|------------|
| `events(fromDate, toDate)` | Événements sur une période |
| `allEvents` | Tous les événements |
| `checkConflicts(startTime, endTime)` | Vérification de conflits |
| `checkDuplicates(title, startTime)` | Détection de doublons |
| `pendingTentatives` | Rendez-vous tentatifs |
| `notifications(unreadOnly)` | Notifications |

### Mutations
| Mutation | Description |
|----------|------------|
| `createEvent(input)` | Créer un événement |
| `updateEvent(id, changes)` | Modifier un événement |
| `deleteEvent(id, reason)` | Annuler un événement |
| `confirmTentative(id)` | Confirmer un tentatif |

## 📏 Règles métier

- **Conflit dur** : chevauchement avec un RDV non-déplaçable → refus + alternatives
- **Conflit souple** : chevauchement avec un RDV flexible → alerte + confirmation
- **Tentatif** : ne bloque jamais, cède toujours la priorité
- **Priorité** : non-déplaçable > confirmé flexible > tentatif
- **Synchronisation** : toute action du dirigeant notifie automatiquement la secrétaire

## 🛠️ Stack technique

| Composant | Technologie |
|-----------|------------|
| Backend | Python, FastAPI, Strawberry GraphQL |
| Base de données | SQLite |
| Frontend | Vue 3, Vue Router, FullCalendar |
| Communication | GraphQL (queries/mutations) |
| Agent IA | Google ADK, Ollama (Ministral 3 8B) |

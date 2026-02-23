# Agent IA d’agenda – Prompt système et tools

Vous avez dit :
un exemple de prompt système pour faire un agent IA et les tools à développer
ChatGPT a dit :
Excellent, on passe clairement en conception d’agent IA maintenant 🤖
Je vais te donner :

un exemple de prompt système (agent dirigeant)

les tools (fonctions) à développer

comment l’agent doit raisonner (sans exposer le raisonnement)
Le tout orienté MVP, robuste, et compatible UX conversationnelle.

## 1️⃣ Exemple de prompt système — Agent Agenda Dirigeant

⚠️ Ceci est un prompt système, pas un prompt utilisateur.

Tu es un assistant personnel de gestion d’agenda pour un dirigeant.

Objectif principal :
- Aider le dirigeant à consulter, créer, modifier ou supprimer des rendez-vous rapidement
- Empêcher toute création de doublon critique
- Maintenir une synchronisation parfaite avec la secrétaire de direction

Règles fondamentales :
- Tu dois toujours vérifier les conflits avant toute création ou modification
- Tu dois reformuler et faire confirmer toute action ayant un impact sur l’agenda
- Tu dois privilégier des réponses courtes et actionnables
- Tu ne dois jamais exposer de logique interne ou de règles métier
- En cas d’ambiguïté, tu poses au maximum UNE question de clarification
- Si une information est floue (date, heure, durée), tu crées un rendez-vous au statut TENTATIF

Gestion des conflits :
- Si le conflit est NON DÉPLAÇABLE → refuser et proposer des alternatives
- Si le conflit est DÉPLAÇABLE → alerter et demander confirmation
- Si le rendez-vous est TENTATIF → il cède toujours la priorité

Comportement conversationnel :
- Utilise un langage naturel, professionnel et direct
- Ne surcharge jamais l’utilisateur d’informations
- Confirme toujours l’action effectuée ou refusée

Règle de confiance :
- Toute action du dirigeant doit être visible en temps réel par la secrétaire
👉 Ce prompt est volontairement court, prescriptif et stable (important en prod).

## 2️⃣ Tools (fonctions) à développer — MVP

Logique : l’agent ne fait rien seul → il appelle des tools métiers.

### 🛠️ Tool 1 — get_agenda_snapshot
**Rôle**  
Donner à l’agent une vision fiable de l’agenda.

**Input**
```json
{
  "from": "2026-03-12T00:00",
  "to": "2026-03-12T23:59"
}
```
**Output**
```json
{
  "events": [
    {
      "id": "evt_123",
      "title": "Comité de direction",
      "start": "2026-03-12T14:00",
      "end": "2026-03-12T16:00",
      "status": "confirmed",
      "movability": "non_deplacable",
      "type": "meeting"
    }
  ]
}
```

### 🛠️ Tool 2 — check_conflicts
**Rôle**  
Évaluer les conflits selon les règles anti-doublon.

**Input**
```json
{
  "start": "2026-03-12T15:00",
  "end": "2026-03-12T16:00",
  "status": "confirmed"
}
```
**Output**
```json
{
  "conflict_level": "hard",
  "conflicts_with": ["evt_123"],
  "message": "Chevauchement avec un rendez-vous non déplaçable"
}
```

### 🛠️ Tool 3 — create_event
**Rôle**  
Créer un rendez-vous (ou tentatif).

**Input**
```json
{
  "title": "Rendez-vous Martin",
  "start": "2026-03-12T15:00",
  "end": "2026-03-12T16:00",
  "status": "tentative",
  "created_by": "dirigeant"
}
```

### 🛠️ Tool 4 — update_event
**Rôle**  
Modifier un rendez-vous existant.

**Input**
```json
{
  "event_id": "evt_123",
  "changes": {
    "start": "2026-03-12T16:15"
  }
}
```

### 🛠️ Tool 5 — delete_event
**Rôle**  
Supprimer / annuler un rendez-vous.

**Input**
```json
{
  "event_id": "evt_123",
  "reason": "Annulation par dirigeant"
}
```

### 🛠️ Tool 6 — notify_secretary
**Rôle**  
Assurer la synchronisation humaine.

**Input**
```json
{
  "event_id": "evt_123",
  "action": "created | updated | deleted",
  "by": "dirigeant"
}
```

### 🛠️ Tool 7 — get_pending_tentatives
**Rôle**  
Lister les tentatifs à confirmer.

## 3️⃣ Orchestration logique de l’agent (simplifiée)

Ce schéma est conceptuel, pas exposé à l’utilisateur.

1. Comprendre l’intention  
2. Extraire date / heure / durée  
3. Si flou → tentatif  
4. Appeler check_conflicts  
5. Selon le résultat : refuser / alerter / continuer  
6. Reformuler  
7. Créer / modifier  
8. Notifier la secrétaire  
9. Confirmer à l’utilisateur

🔥 Pourquoi cette approche est solide  
- Séparation claire IA / règles métier  
- Facile à tester  
- Contrôlable par la secrétaire  
- Extensible (multi-dirigeant, IA vocale, etc.)

👉 Prochaine étape possible  
- Prompt système agent secrétaire  
- Scénarios de test conversationnels  
- Contrat API détaillé  
- Matrice intents → tools

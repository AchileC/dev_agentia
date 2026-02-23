# User stories MVP – Dirigeant et Secrétaire

## User stories MVP dirigeant – découpage

Vous avez dit :
"découpage en US du MVP dirigeant"

ChatGPT a dit :
Parfait 👍
Je te propose un découpage en User Stories (US) du MVP Dirigeant, structuré par capacités, avec pour chaque US :

- la valeur métier
- des critères d’acceptation clés (niveau MVP)
- et quand utile, le lien avec l’UX conversationnelle

👉 C’est directement exploitable pour un backlog PO / sprint 0–1.

### 🧑‍💼 MVP Dirigeant — Découpage en User Stories

#### 🧩 EPIC 1 — Consulter rapidement son agenda

**US 1.1 — Voir son prochain rendez-vous**  
En tant que dirigeant  
Je veux connaître mon prochain rendez-vous  
Afin de me situer immédiatement sans ouvrir un agenda

_Critères d’acceptation_  
- Affiche le prochain rendez-vous confirmé ou tentatif  
- Inclut : titre, heure, lieu (si connu)  
- Réponse courte par défaut  
- Si aucun rendez-vous → message explicite

**US 1.2 — Obtenir un résumé de sa journée**  
En tant que dirigeant  
Je veux un résumé clair de ma journée  
Afin d’anticiper mes temps forts et contraintes

_Critères d’acceptation_  
- Liste des rendez-vous par ordre chronologique  
- Distinction visuelle / verbale des tentatifs  
- Signalement des zones à risque (enchaînements serrés)  
- Pas plus de 5 éléments détaillés (sinon synthèse)

**US 1.3 — Vérifier une disponibilité**  
En tant que dirigeant  
Je veux savoir si je suis disponible à un créneau donné  
Afin de répondre immédiatement à une demande

_Critères d’acceptation_  
- Comprend des formulations naturelles ("demain matin", "à 15h")  
- Réponse binaire + nuance si nécessaire : disponible / disponible avec risque / indisponible  
- Ne crée aucun rendez-vous

#### 🧩 EPIC 2 — Ajouter un rendez-vous sans erreur

**US 2.1 — Ajouter un rendez-vous confirmé**  
En tant que dirigeant  
Je veux ajouter un rendez-vous rapidement  
Afin de ne pas interrompre mon activité

_Critères d’acceptation_  
- Comprend titre, date, heure, durée (ou durée par défaut)  
- Vérifie systématiquement les conflits  
- Reformule avant validation  
- Crée un rendez-vous confirmé si info complète

**US 2.2 — Ajouter un rendez-vous tentatif**  
En tant que dirigeant  
Je veux poser une intention de rendez-vous  
Afin de ne pas oublier sans bloquer mon agenda

_Critères d’acceptation_  
- Créé automatiquement si date/heure floue  
- Statut = tentatif  
- Visible par la secrétaire  
- N’empêche pas d’autres ajouts

**US 2.3 — Être alerté en cas de conflit**  
En tant que dirigeant  
Je veux être alerté si un rendez-vous crée un conflit  
Afin de décider en connaissance de cause

_Critères d’acceptation_  
- Distinction conflit dur / souple / contextuel  
- Message explicite et compréhensible  
- Proposition d’action claire  
- Aucun jargon métier exposé

#### 🧩 EPIC 3 — Modifier un rendez-vous existant

**US 3.1 — Décaler un rendez-vous**  
En tant que dirigeant  
Je veux décaler un rendez-vous  
Afin de m’adapter à un imprévu

_Critères d’acceptation_  
- Comprend "décale de 15 min", "demain", "plus tard"  
- Identifie le bon rendez-vous par contexte  
- Vérifie les impacts et conflits  
- Une seule question de clarification max

**US 3.2 — Modifier la durée ou l’horaire**  
En tant que dirigeant  
Je veux ajuster un rendez-vous  
Afin de refléter la réalité terrain

_Critères d’acceptation_  
- Modification simple (heure OU durée)  
- Déclenche un check anti-doublon  
- Confirmation explicite de la modification

#### 🧩 EPIC 4 — Annuler / supprimer un rendez-vous

**US 4.1 — Annuler un rendez-vous**  
En tant que dirigeant  
Je veux annuler un rendez-vous  
Afin de libérer du temps sans erreur

_Critères d’acceptation_  
- Demande de confirmation avant suppression  
- Identification claire du rendez-vous annulé  
- Suppression effective après validation

**US 4.2 — Informer automatiquement la secrétaire**  
En tant que dirigeant  
Je veux que ma secrétaire soit informée  
Afin de maintenir un agenda fiable

_Critères d’acceptation_  
- Notification envoyée à chaque création / modification / suppression  
- Inclut : quoi, quand, par qui  
- Pas d’action requise côté dirigeant

#### 🧩 EPIC 5 — Sécurité et confiance

**US 5.1 — Reformulation systématique**  
En tant que dirigeant  
Je veux que l’assistant reformule mes actions  
Afin d’éviter toute mauvaise interprétation

_Critères d’acceptation_  
- Reformulation avant toute action impactante  
- Demande de confirmation explicite ("je fais ça ?")  
- Pas de reformulation pour simple consultation

**US 5.2 — Feedback clair après action**  
En tant que dirigeant  
Je veux savoir clairement ce qui a été fait  
Afin de faire confiance à l’outil

_Critères d’acceptation_  
- Message de confirmation après chaque action  
- Mention du statut (confirmé / tentatif)

---

### 🧠 Découpage MVP recommandé (si tu dois prioriser)

**Sprint 1**  
- US 1.1 / 1.3  
- US 2.1 / 2.2  
- US 5.1

**Sprint 2**  
- US 3.1  
- US 4.1 / 4.2  
- US 2.3

👉 Prochaine suite logique :  
- critères d’acceptation Given / When / Then  
- mapping intent → US → tool  
- ou découpage technique backend / IA / front

---

## Exemple de mapping d’une US (US 1.1)

📌 **US 1.1 — Voir son prochain rendez-vous**  
En tant que dirigeant, je veux connaître mon prochain rendez-vous afin de me situer immédiatement.

1️⃣ Intent utilisateur (UX conversationnelle)  
**Intent principal** : `get_next_event`

_Exemples de phrases utilisateur_  
- "C’est quoi mon prochain rendez-vous ?"  
- "J’ai quoi après ?"  
- "Mon prochain meeting ?"  
- "Prochaine réunion"  
👉 Toutes ces phrases mappent vers le même intent.

2️⃣ Règles de compréhension (NLP / NLU)  
- Entités à détecter : temps implicite (maintenant / aujourd’hui)  
- Zone temporelle : celle du dirigeant  
- Filtrage : événements passés et annulés exclus  
👉 Aucune date explicite requise.

3️⃣ User Story → Capacités système  
Besoin → Capacité  
- Identifier le prochain RDV → Accès à l’agenda en temps réel  
- Prioriser l’info utile → Tri chronologique  
- Réponse rapide → Synthèse courte  
- Confiance → Données à jour

4️⃣ Orchestration agent → tools  
Étape 1 — Appel tool agenda  
```json
get_agenda_snapshot {
  "from": "now",
  "to": "end_of_day"
}
```
Étape 2 — Sélection métier  
Logique interne : exclure événements passés, inclure confirmés et tentatifs, prendre le plus proche dans le futur.

5️⃣ Règles métier appliquées  
- Un rendez-vous tentatif est affiché  
- Si le prochain rendez-vous est tentatif → le préciser  
- Si aucun rendez-vous → message explicite

6️⃣ Format de réponse (UX)  
- Cas nominal : "Ton prochain rendez-vous est à 14h, Comité de direction."  
- Cas tentatif : "Tu as un rendez-vous tentatif à 15h avec Martin."  
- Cas vide : "Tu n’as plus de rendez-vous prévu aujourd’hui."

7️⃣ Critères d’acceptation (Given / When / Then)  
```gherkin
Given l'agenda contient un rendez-vous confirmé à 14h
And l'heure actuelle est 10h
When le dirigeant demande son prochain rendez-vous
Then l'assistant affiche le rendez-vous de 14h
And ne mentionne aucun rendez-vous passé

Given le prochain rendez-vous est tentatif
When le dirigeant demande son prochain rendez-vous
Then l'assistant précise qu'il est tentatif
```

8️⃣ Liens techniques (tools impliqués)  
- `get_agenda_snapshot` : lecture agenda  
- (aucun autre) : pas de modification

🧠 Pourquoi ce mapping est solide  
- 1 intent clair  
- 1 US  
- 1 chemin technique  
- Peu d’ambiguïtés  
- Facile à tester automatiquement

👉 Possibles suites :  
- mapping sur une US plus complexe (ex : ajout avec conflit)  
- matrice complète US → intents → tools  
- outillage côté NLU

---

## User stories MVP secrétaire – à définir

🔧 À compléter ultérieurement sur le même modèle (EPICs, US, critères d’acceptation) lorsque le MVP secrétaire sera détaillé en User Stories.

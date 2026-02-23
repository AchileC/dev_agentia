# Conception – gestion des rendez-vous dirigeante / secrétaire

## Jobs To Be Done initiaux et intention produit

Vous avez dit :
je veux concevoir un produit numérique pour aider à gérer les rendez vous pour un dirigeant et sa secrétaire de direction. Je vois comme idée importante la possibilité pour le dirigeant de savoir quels sont ses rendez vous si il peut en rajouter un sans avoir de doublon ça lui arrive souvent et permettre à sa secrétaire d'avoir en temps réel la vision de son edt de rendez vous. Peux tu me poser en mode jobs to be done pour chacun des deux users
ChatGPT a dit :
Excellente idée de produit 👍 et très bon réflexe de partir en Jobs To Be Done.
Je te propose une version claire, actionnable, avec des jobs séparés pour le dirigeant et la secrétaire de direction, en distinguant job principal, jobs fonctionnels, émotionnels et sociaux.

## 🎯 Utilisateur 1 : le Dirigeant
### Job principal (core job)
Quand je dois planifier ou accepter un rendez-vous,
je veux savoir immédiatement si je suis disponible,
afin d’éviter les doublons et de garder le contrôle sur mon agenda.

### Jobs fonctionnels
Quand je suis en réunion / déplacement, je veux :

- voir rapidement mes rendez-vous à venir
- connaître mes plages libres réelles

Quand on me propose un rendez-vous, je veux :

- vérifier instantanément s’il n’y a pas de conflit
- ajouter un rendez-vous moi-même sans perturber l’agenda existant

Quand un changement survient, je veux :

- être sûr que l’information est immédiatement partagée avec ma secrétaire

### Jobs émotionnels
- Me sentir serein et en confiance avec mon agenda
- Ne plus ressentir la frustration de découvrir un doublon trop tard
- Avoir le sentiment de maîtriser mon temps, même avec un agenda chargé

### Jobs sociaux
- Donner l’image d’un dirigeant organisé et fiable
- Éviter les situations gênantes (annuler, déplacer, faire attendre)

## 🎯 Utilisateur 2 : la Secrétaire de direction
### Job principal (core job)
Quand je gère l’agenda du dirigeant,
je veux avoir une vision en temps réel et fiable de tous ses rendez-vous,
afin d’anticiper, organiser et éviter toute erreur de planification.

### Jobs fonctionnels
Quand le dirigeant ajoute ou modifie un rendez-vous, je veux :

- le voir immédiatement dans l’agenda
- comprendre le contexte (priorité, type de rendez-vous)

Quand je planifie un nouveau rendez-vous, je veux :

- savoir avec certitude quelles plages sont disponibles
- éviter toute collision avec un ajout fait par le dirigeant

Quand l’agenda évolue, je veux :

- être alertée des changements
- garder une trace claire de qui a fait quoi

### Jobs émotionnels
- Me sentir en contrôle et en sécurité dans mon travail
- Réduire le stress lié aux erreurs de planification
- Être reconnue comme efficace et professionnelle

### Jobs sociaux
- Être perçue comme une assistante fiable et proactive
- Renforcer la relation de confiance avec le dirigeant

### 🔎 Insight clé (opportunité produit)
Les deux utilisateurs ont un job commun implicite :

Co-ordonner l’agenda sans friction, sans communication supplémentaire et sans risque d’erreur.

👉 Ça ouvre naturellement vers :

    - agenda partagé temps réel

    - règles anti-doublon intelligentes

    - niveaux de droits (qui peut voir / créer / bloquer)

    - signaux visuels de disponibilité “réelle”



## Scénarios d’usage critiques – première exploration


### 🔴 Scénario critique 1 — Le dirigeant ajoute un rendez-vous seul
#### Contexte

- Le dirigeant est en déplacement
- Le dirigeant est entre deux réunions
- Le dirigeant est au téléphone avec un partenaire
- Il ajoute un rendez-vous lui-même, rapidement

#### Problème actuel

- Il ne voit pas clairement les temps de déplacement
- Il ne voit pas clairement les réunions “bloquées mais flexibles”
- Il crée involontairement un doublon
- La secrétaire découvre le problème trop tard

#### Job à accomplir

- Quand j’ajoute un rendez-vous moi-même,
  je veux être immédiatement alerté si cela crée un conflit,
  afin d’éviter une erreur invisible

#### Opportunité produit

- Alerte instantanée “⚠️ conflit détecté”
- Affichage simple : disponible / risqué / impossible
- Blocage optionnel selon les règles définies avec la secrétaire

### 🔴 Scénario critique 2 — La secrétaire planifie pendant que le dirigeant modifie
#### Contexte

- La secrétaire planifie un rendez-vous pour vendredi
- En parallèle, le dirigeant ajoute un rendez-vous au même créneau

#### Problème actuel

- Décalage de synchronisation
- Double réservation
- Arbitrage manuel pénible

#### Job à accomplir

- Quand nous modifions l’agenda en parallèle,
  je veux que les changements soient synchronisés en temps réel,
  afin qu’il n’y ait jamais deux versions de la vérité

#### Opportunité produit

- Agenda temps réel
- Verrouillage temporaire de créneaux
- Historique clair des modifications (qui / quand / quoi)

### 🔴 Scénario critique 3 — Rendez-vous “officieux” ou à confirmer
#### Contexte

- Appel informel
- Intention de rendez-vous sans date ferme
- “On se cale ça la semaine prochaine”

#### Problème actuel

- Le dirigeant garde ça en tête
- La secrétaire n’est pas au courant
- Créneau bloqué mentalement mais pas réellement

#### Job à accomplir

- Quand un rendez-vous est encore incertain,
  je veux pouvoir réserver une intention sans figer l’agenda,
  afin d’anticiper sans bloquer inutilement

#### Opportunité produit

- Statut : tentatif / à confirmer
- Visibilité différente selon les rôles
- Rappels automatiques de confirmation

### 🔴 Scénario critique 4 — Changement de dernière minute
#### Contexte

- Retard
- Annulation
- Déplacement imprévu

#### Problème actuel

- La secrétaire n’est pas informée
- Les parties prenantes ne sont pas prévenues
- Effet domino sur la journée

#### Job à accomplir

- Quand un rendez-vous change,
  je veux que l’information soit immédiatement propagée,
  afin d’éviter le chaos opérationnel

#### Opportunité produit

- Notifications temps réel
- Suggestions automatiques de replanification
- Indicateur “agenda perturbé”

### 🔴 Scénario critique 5 — Lecture rapide vs gestion fine
#### Contexte

- Le dirigeant veut voir
- La secrétaire veut gérer

#### Problème actuel

- Outils trop complexes pour le dirigeant
- Outils pas assez détaillés pour la secrétaire

#### Job à accomplir

- Quand je consulte l’agenda,
  je veux une vue adaptée à mon rôle,
  afin de prendre la bonne décision sans surcharge cognitive

#### Opportunité produit

- Vues différenciées par rôle
- Niveau de détail progressif
- Mode “lecture rapide” vs “gestion”

### 🔴 Scénario critique 6 — Perte de confiance
#### Contexte

- Plusieurs erreurs passées
- Agenda devenu “non fiable”

#### Problème actuel

- Double vérification permanente
- Communication inutile
- Stress latent

#### Job à accomplir

- Quand j’utilise l’outil,
  je veux pouvoir lui faire confiance à 100 %,
  afin de ne plus compenser par des échanges humains inutiles

#### Opportunité produit

- Règles explicites
- Feedback clair
- Historique + traçabilité

🧠 Ce que ça te donne pour la suite
Tu as maintenant :

des scénarios prioritaires MVP

des points de rupture actuels

des leviers produit très concrets

👉 Prochaine étape possible :

transformer ces scénarios en user stories + critères d’acceptation

identifier les 3 scénarios MVP non négociables

dessiner un parcours utilisateur (dirigeant vs secrétaire)

Dis-moi ce que tu veux attaquer maintenant, et je t’aide à le structurer proprement 💪

## UX conversationnelle côté dirigeant

Vous avez dit :
amélioration côté dirigeant je voudrais qu'il puisse aller vite pour soit avoir des informations sur ses rendez vous soit ajouter ou modifier ou supprimer des rendez vous je me disais que la vue dirigeant pourrait être en ux conversationnelle il pourrait avoir un assistant dans son téléphone
ChatGPT a dit :
Très bonne intuition — et franchement très pertinente pour un dirigeant 👌
L’UX conversationnelle colle parfaitement à ses jobs : rapidité, faible charge cognitive, mobilité, décisions immédiates.

Je te propose de structurer ça en 4 niveaux :

Job to be done spécifique “UX conversationnelle”

Scénarios critiques côté dirigeant (en conversation)

Principes UX clés

Opportunités produit différenciantes

### 1️⃣ Job to be done – Dirigeant (version conversationnelle)

- **Quand** je n’ai que quelques secondes,
- **je veux** parler ou écrire naturellement à un assistant,
- **afin d’** obtenir une information fiable ou agir sur mon agenda sans naviguer dans une interface complexe.

### 2️⃣ Scénarios d’usage critiques en UX conversationnelle
#### 🔴 Scénario A — Consultation ultra rapide
#### Contexte

Entre deux réunions

Dans un taxi

Avant un appel

#### Intent utilisateur

“C’est quoi mon prochain rendez-vous ?”

#### Réponse attendue

Une seule info utile

Pas de surcharge

#### Job

Quand je demande une info,
je veux une réponse courte, contextualisée,
afin de décider immédiatement.

#### Opportunité UX

Réponses synthétiques par défaut

“Voir plus” seulement si demandé

#### 🔴 Scénario B — Ajouter un rendez-vous sans réfléchir
#### Contexte

Appel imprévu

Accord verbal immédiat

#### Intent utilisateur

“Ajoute un rendez-vous avec Martin jeudi à 14h”

#### Risque

Conflit

Durée implicite

Déplacement non pris en compte

#### Job

Quand j’ajoute un rendez-vous à la volée,
je veux que l’assistant sécurise ma décision,
afin d’éviter toute erreur invisible.

#### UX conversationnelle

Reformulation

Vérification minimale

Alerte intelligente

#### 🔴 Scénario C — Modification rapide
#### Contexte

Retard

Déplacement qui s’allonge

#### Intent utilisateur

“Décale mon rendez-vous de 15 minutes”

#### Ambiguïté

Lequel ?

#### Impact sur la suite

#### Job

Quand je modifie un rendez-vous,
je veux comprendre immédiatement les conséquences,
afin de décider sans friction.

#### UX

Question de clarification unique

Proposition automatique

#### 🔴 Scénario D — Suppression / annulation
#### Contexte

Priorité qui change

#### Intent utilisateur

“Annule mon rendez-vous de cet après-midi”

#### Job

Quand j’annule,
je veux être sûr que les bonnes personnes sont informées,
afin d’éviter un faux pas relationnel.

#### UX

Confirmation explicite

Récap de diffusion

#### 🔴 Scénario E — Vision globale simplifiée
#### Contexte

Début de journée

Préparation mentale

#### Intent

“Comment est ma journée ?”

#### Job

Quand je veux une vision d’ensemble,
je veux un résumé intelligible,
afin d’anticiper sans ouvrir un agenda.

#### UX

Résumé intelligent

Signal des zones à risque

### 3️⃣ Principes UX clés pour le dirigeant
🧠 1. Zéro apprentissage
Langage naturel

Pas de commandes à mémoriser

⚡ 2. Une action = une phrase
Lire / ajouter / modifier / supprimer

Jamais plus de 1 clarification sauf risque critique

🔒 3. Sécurité silencieuse
Détection de conflit automatique

Blocage doux (alerte > interdiction)

🧭 4. Confiance
Reformulation systématique

Feedback clair “c’est fait”

### 4️⃣ Différenciation produit forte 🚀
Ce que ton produit fait mieux que :

Google Calendar

Outlook

Assistants vocaux génériques

👉 Il comprend le contexte métier et la relation dirigeant–secrétaire.

Exemples puissants
“Est-ce que je peux caler un rendez-vous demain matin ?”

“Qu’est-ce que ça impacte si je décale ce rendez-vous ?”

“Ma secrétaire est au courant ?”

🔥 Feature MVP conversationnelle (dirigeant)
Si tu devais en garder 5 :

“C’est quoi mon prochain rendez-vous ?”

“Ajoute un rendez-vous…”

“Décale / annule…”

“Est-ce que je suis dispo à…”

“Résumé de ma journée”

Si tu veux, on peut maintenant :

écrire les user stories conversationnelles (avec intents / réponses)

définir les règles anti-doublon intelligentes

dessiner le parcours conversationnel minimal (happy path + erreurs)

Tu veux aller dans quelle direction maintenant ? 😊

## Règles anti-doublon (conflits de rendez-vous)

Vous avez dit :
commencer par définir les règles anti doublon
ChatGPT a dit :
Les règles anti-doublon sont la colonne vertébrale du produit, surtout avec une UX conversationnelle où la dirigeante va très vite.

Les définitions de créneaux, les types de conflits, les règles sur les doublons et la hiérarchie de décision sont désormais centralisées dans le document de référence suivant :

- [produit/regles-conflits-rendezvous.md](produit/regles-conflits-rendezvous.md)

Ce fichier décrit :
- les définitions clés (conflit, doublon, rendez-vous flexible / non déplaçable, types de créneaux) ;
- les règles de détection (chevauchement, créneaux protégés, doublons stricts / probables / récurrents) ;
- les règles de priorité en cas de conflit ;
- le comportement attendu de l’assistant et la synchronisation avec la secrétaire.

Tu peux t’y référer comme base unique pour les règles métier et les tests d’acceptation.


Vous avez dit :
peux tu me synthetiser les types de créneaux possibles et les règles associées dans un tableau
ChatGPT a dit :
Oui, très bonne idée 👍
Un tableau de types de créneaux + règles associées, c’est parfait pour aligner produit / tech / UX / métier.

Je te propose une synthèse orientée MVP, lisible et directement exploitable.

## 🧱 Types de créneaux & règles associées

| Type de créneau          | Description                             | Bloquant ? | Priorité   | Règles anti-doublon                     | Création par dirigeant                     | Impact UX conversationnelle                    |
|--------------------------|-----------------------------------------|------------|-----------|-----------------------------------------|--------------------------------------------|-----------------------------------------------|
| Confirmé – non déplaçable | Rendez-vous critique (CA, client clé, comité) | 🟥 Oui     | Très haute | ❌ Aucun chevauchement autorisé         | ⚠️ Oui (avec confirmation explicite)       | Alerte bloquante + choix obligatoire          |
| Confirmé – déplaçable    | Rendez-vous standard (interne, suivi)  | 🟧 Semi    | Moyenne   | ⚠️ Chevauchement autorisé avec alerte  | ✅ Oui                                     | Alerte douce + reformulation                  |
| Tentatif                 | Intention de rendez-vous à confirmer   | 🟨 Non     | Faible    | ⚠️ Cède la priorité à tous             | ✅ Oui (par défaut si flou)                | Reformulation + proposition de confirmation   |
| Plage tampon             | Temps de respiration / déplacement     | 🟧 Semi    | Moyenne   | ⚠️ Peut être rognée avec alerte        | ❌ (souvent définie par secrétaire)        | Alerte contextuelle                           |
| Temps personnel / focus  | Travail individuel, préparation        | 🟧 Semi    | Variable  | ⚠️ Chevauchement possible selon règles | ✅ Oui                                     | Alerte “impact concentration”                 |
| Bloqué (indisponible)    | Absence, congé, déplacement long       | 🟥 Oui     | Très haute| ❌ Aucun ajout autorisé                 | ❌ (sauf override exceptionnel)            | Refus clair                                   |
| Créneau libre            | Aucun événement                        | 🟩 —       | —         | ✅ Ajout autorisé                       | ✅ Oui                                     | Création silencieuse                          |

## 🔑 Règles transverses (à appliquer à tous les créneaux)

| Règle                 | Description                                      |
|-----------------------|--------------------------------------------------|
| Priorité hiérarchique | Non déplaçable > Déplaçable > Tentatif          |
| Le tentatif ne bloque jamais | Il est déplacé ou supprimé si conflit    |
| Tout ajout déclenche un check | Même pour le dirigeant                  |
| Règle explicable      | Le système doit pouvoir justifier un refus      |
| Traçabilité           | Qui a créé / modifié / confirmé                 |

ℹ️ Pour la définition détaillée du **statut tentatif** (comportement, expiration, priorité vis-à-vis des rendez-vous confirmés), se référer aux règles métier dans : [Règles métiers – Conflits et doublons de rendez-vous](produit/regles-conflits-rendezvous.md).

## 🧠 Lecture rapide pour le dirigeant (mental model)
❌ Rouge → “je ne peux pas”

⚠️ Orange → “je peux mais attention”

🟨 Jaune → “ce n’est pas sûr”

✅ Vert → “aucun souci”

🚀 Pourquoi ce tableau est important
Base claire pour règles métier

Facile à transformer en user stories

Facilite l’implémentation des alertes intelligentes

Renforce la confiance utilisateur

Si tu veux, je peux ensuite :

- transformer ce tableau en spécifications MVP
- écrire les tests d’acceptation
- ou créer une matrice de décision automatique

👉 La spécification détaillée du MVP Dirigeant et Secrétaire est désormais centralisée dans le document suivant : [Spécification MVP – Dirigeant et Secrétaire](produit/spec-mvp-dirigeant-secretaire.md).

**Résumé MVP par persona**
- **Dirigeant** : consulter très rapidement son agenda (prochain rendez-vous, journée, disponibilité), créer/modifier/annuler des rendez-vous en langage naturel, avec vérification systématique des conflits et sans naviguer dans une interface complexe.
- **Secrétaire de direction** : disposer d’une vue calendrier fiable et temps réel, gérer les rendez-vous tentatifs, arbitrer et résoudre les conflits, ajuster les règles simples (durées par défaut, créneaux bloquants) et assurer la traçabilité minimale des actions.

## Agent IA d’agenda – prompt système et tools

La spécification détaillée de l’agent IA (prompt système, tools métier et orchestration logique) est désormais centralisée dans : [Agent IA d’agenda – Prompt système et tools](produit/spec-agent-ia-agenda.md).

## Backlog MVP – Vue synthétique (epics / US / persona)

Ce tableau synthétise le backlog MVP par persona (pour l’instant côté Dirigeant), avec le découpage EPIC/US, une description courte et un lien vers la spécification détaillée des User Stories.

| Persona   | EPIC                                   | US    | Description courte                                                                 | Spécification détaillée                                      |
|-----------|----------------------------------------|-------|-------------------------------------------------------------------------------------|--------------------------------------------------------------|
| Dirigeant | EPIC 1 — Consulter rapidement son agenda | US 1.1 — Voir son prochain rendez-vous        | Voir immédiatement le prochain rendez-vous sans ouvrir l’agenda.                  | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 1 — Consulter rapidement son agenda | US 1.2 — Obtenir un résumé de sa journée      | Obtenir un résumé clair de la journée pour anticiper contraintes et temps forts.  | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 1 — Consulter rapidement son agenda | US 1.3 — Vérifier une disponibilité           | Vérifier sa disponibilité à un créneau donné pour répondre immédiatement.         | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 2 — Ajouter un rendez-vous sans erreur | US 2.1 — Ajouter un rendez-vous confirmé   | Ajouter rapidement un rendez-vous complet et confirmé, avec check de conflits.    | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 2 — Ajouter un rendez-vous sans erreur | US 2.2 — Ajouter un rendez-vous tentatif   | Poser une intention de rendez-vous sans bloquer l’agenda (statut tentatif).       | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 2 — Ajouter un rendez-vous sans erreur | US 2.3 — Être alerté en cas de conflit    | Être alerté en cas de conflit pour décider en connaissance de cause.              | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 3 — Modifier un rendez-vous existant | US 3.1 — Décaler un rendez-vous              | Décaler un rendez-vous simplement pour gérer les imprévus.                         | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 3 — Modifier un rendez-vous existant | US 3.2 — Modifier la durée ou l’horaire      | Ajuster l’heure ou la durée d’un rendez-vous pour refléter la réalité terrain.    | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 4 — Annuler / supprimer un rendez-vous | US 4.1 — Annuler un rendez-vous            | Annuler un rendez-vous de façon sûre et explicite.                                 | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 4 — Annuler / supprimer un rendez-vous | US 4.2 — Informer automatiquement la secrétaire | Informer automatiquement la secrétaire des changements d’agenda.              | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 5 — Sécurité et confiance          | US 5.1 — Reformulation systématique         | Faire reformuler l’assistant avant toute action impactante.                       | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |
| Dirigeant | EPIC 5 — Sécurité et confiance          | US 5.2 — Feedback clair après action        | Recevoir un feedback clair après chaque action sur l’agenda.                      | [US MVP détaillées](produit/spec-us-mvp-dirigeant-secretaire.md) |

👉 Les spécifications complètes des US (rédaction détaillée, critères d’acceptation, mapping intent → tools, priorisation par sprint) sont décrites dans : [User stories MVP – Dirigeant et Secrétaire](produit/spec-us-mvp-dirigeant-secretaire.md).

## Exemple de mapping d’une US (US 1.1)

Vous avez dit :
exemple mapping sur l'US 1.1
ChatGPT a dit :
Parfait 👍
Je te fais un exemple de mapping complet et concret sur l’US 1.1, exactement comme tu pourrais le présenter à une équipe produit / tech / IA.

📌 US 1.1 — Voir son prochain rendez-vous
En tant que dirigeant, je veux connaître mon prochain rendez-vous afin de me situer immédiatement.

1️⃣ Intent utilisateur (UX conversationnelle)
Intent principal
get_next_event

Exemples de phrases utilisateur
“C’est quoi mon prochain rendez-vous ?”

“J’ai quoi après ?”

“Mon prochain meeting ?”

“Prochaine réunion”

👉 Toutes ces phrases mappent vers le même intent.

2️⃣ Règles de compréhension (NLP / NLU)
Entités à détecter
Temps implicite : maintenant / aujourd’hui

Zone temporelle : celle du dirigeant

Filtrage :

événements passés exclus

événements annulés exclus

👉 Aucune date explicite requise.

3️⃣ User Story → Capacités système
Besoin	Capacité
Identifier le prochain RDV	Accès à l’agenda en temps réel
Prioriser l’info utile	Tri chronologique
Réponse rapide	Synthèse courte
Confiance	Données à jour
4️⃣ Orchestration agent → tools
Étape 1 — Appel tool agenda
```json
get_agenda_snapshot {
  "from": "now",
  "to": "end_of_day"
}
```
Étape 2 — Sélection métier
Logique interne :

exclure événements passés

inclure :

confirmés

tentatifs

prendre le plus proche dans le futur

5️⃣ Règles métier appliquées
Un rendez-vous tentatif est affiché

Si le prochain rendez-vous est tentatif → le préciser

Si aucun rendez-vous → message explicite

6️⃣ Format de réponse (UX)
Cas nominal
“Ton prochain rendez-vous est à 14h, Comité de direction.”

Cas tentatif
“Tu as un rendez-vous tentatif à 15h avec Martin.”

Cas vide
“Tu n’as plus de rendez-vous prévu aujourd’hui.”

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
Tool	Rôle
get_agenda_snapshot	Lecture agenda
(aucun autre)	Pas de modification
🧠 Pourquoi ce mapping est solide
1 intent clair

1 US

1 chemin technique

Peu d’ambiguïtés

Facile à tester automatiquement

Si tu veux, je peux faire :

un mapping sur une US plus complexe (ex : ajout avec conflit)

une matrice complète US → intents → tools

ou t’aider à outiller ça côté NLU


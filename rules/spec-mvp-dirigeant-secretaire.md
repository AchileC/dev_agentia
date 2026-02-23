# Spécification MVP – Dirigeant et Secrétaire

Vous avez dit :
spec MVP dirigeant et spec mvp secrétaire
ChatGPT a dit :
Parfait. Je te propose une spec MVP claire, séparée par rôle, orientée valeur + règles + UX, pas une liste de features “catalogue”.
Objectif : un produit utilisable, fiable, différenciant dès la V1.

## 🧑‍💼 MVP – Dirigeant

### 🎯 Objectif MVP

- Permettre au dirigeant d’aller vite.
- Ne pas créer de doublons.
- Ne pas ouvrir un agenda complexe.
- S’appuyer sur une UX conversationnelle fiable.

### ✅ Périmètre fonctionnel MVP

#### 1️⃣ Consultation rapide (lecture seule)

- **Fonctionnalités**
  - Prochain rendez-vous.
  - Résumé de la journée.
  - Vérification de disponibilité.
- **UX**
  - Conversationnelle (texte / voix).
  - Réponses synthétiques par défaut.
- **Critères de succès**
  - < 5 secondes pour obtenir l’info.
  - 0 navigation manuelle.

#### 2️⃣ Ajout de rendez-vous (sécurisé)

- **Fonctionnalités**
  - Ajout via langage naturel.
  - Durée par défaut si non précisée.
  - (Optionnel selon règles) Création en tentatif si information floue.
- **Règles**
  - Check anti-doublon systématique.
  - Reformulation avant validation.
  - Alerte selon type de conflit.
- **Out of scope MVP**
  - Invitations externes automatiques.
  - Gestion fine des participants.

#### 3️⃣ Modification simple

- **Fonctionnalités**
  - Décaler (ex : +15 min, demain, semaine prochaine).
  - Modifier durée / heure.
  - Basé sur le contexte (dernier rendez-vous, prochain).
- **Règles**
  - Une seule question de clarification max.
  - Affichage des impacts majeurs.

#### 4️⃣ Suppression / annulation

- **Fonctionnalités**
  - Annulation explicite.
  - Confirmation avant suppression.
- **Règles**
  - Notification automatique à la secrétaire.
  - Option “prévenir les participants” (hors envoi réel en MVP).

#### 5️⃣ Gestion des conflits (cœur MVP)

- **Fonctionnalités**
  - Détection des conflits (dur / souple / contextuel).
  - Proposition d’action.
- **UX**
  - Langage simple.
  - Jamais technique.

### ❌ Hors périmètre MVP dirigeant

- Vues calendrier graphiques.
- Paramétrage avancé.
- Historique détaillé.
- Multi-agendas complexes.

### 📏 KPI MVP Dirigeant

- % de rendez-vous créés sans intervention de la secrétaire.
- % de conflits détectés avant création.
- Temps moyen d’ajout d’un rendez-vous.

## 🧑‍💼 MVP – Secrétaire de direction

### 🎯 Objectif MVP

- Donner à la secrétaire une vision fiable et temps réel de l’agenda.
- Lui permettre d’arbitrer, sécuriser et corriger les actions rapides du dirigeant.

### ✅ Périmètre fonctionnel MVP

#### 1️⃣ Vision temps réel de l’agenda

- **Fonctionnalités**
  - Vue calendrier complète.
  - Distinction visuelle des types de créneaux.
  - Rafraîchissement temps réel.
- **Règles**
  - Une seule source de vérité.

#### 2️⃣ Gestion des tentatifs

- **Fonctionnalités**
  - Liste dédiée des rendez-vous tentatifs.
  - Confirmation / suppression.
  - Ajustement des créneaux.
- **Règles**
  - Expiration automatique.
  - Priorité aux rendez-vous confirmés.

#### 3️⃣ Arbitrage des conflits

- **Fonctionnalités**
  - Visualisation des conflits.
  - Recommandations automatiques.
  - Capacité à déplacer / requalifier un rendez-vous.
- **Règles**
  - Le dirigeant reste décisionnaire.
  - La secrétaire exécute et sécurise.

#### 4️⃣ Paramétrage des règles (léger)

- **Fonctionnalités**
  - Durées par défaut.
  - Types de rendez-vous bloquants.
  - Créneaux sacrés / plages tampon.
- **Règles**
  - Paramétrage simple.
  - Validation implicite par le dirigeant.

#### 5️⃣ Traçabilité minimale

- **Fonctionnalités**
  - Qui a créé / modifié.
  - Dernière action visible.

### ❌ Hors périmètre MVP secrétaire

- Reporting avancé.
- Gestion multi-dirigeants.
- Automatisation email / SMS.
- Gestion RH / congés.

### 📏 KPI MVP Secrétaire

- Nombre de conflits résolus.
- Temps moyen de correction.
- Nombre de surprises / doublons post-création.

🔗 Point clé : la frontière entre les deux MVP
Dirigeant	Secrétaire
Va vite	Sécurise
Décide	Exécute
Parle	Visualise
Intention	Organisation

🔥 Prochaine étape logique
Je te recommande :

transformer ces specs en user stories (dirigeant / secrétaire)

écrire les critères d’acceptation Given / When / Then

définir le contrat d’interface entre assistant et agenda

Tu veux qu’on continue sur quoi ?

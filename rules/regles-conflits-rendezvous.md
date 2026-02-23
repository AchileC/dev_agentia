# Règles métiers – Conflits et doublons de rendez-vous

## 1. Définitions

- **Conflit de rendez-vous** : deux (ou plus) événements qui se chevauchent sur la même plage horaire.
- **Doublon de rendez-vous** : deux événements distincts mais portant sur le même sujet / même interlocuteur / même lieu dans une période jugée trop proche (paramétrable).
- **Rendez-vous flexible** : rendez-vous pouvant être déplacé sans impact majeur (ex. point interne récurrent, créneau de travail individuel).
- **Rendez-vous non déplaçable** : rendez-vous à enjeu fort ou contraint (ex. client stratégique, engagement externe formel, deadline légale).

### Statuts de rendez-vous

- **Statut confirmé** : rendez-vous validé, considéré comme bloquant selon son type (flexible ou non déplaçable) et les règles de priorité associées.
- **Statut tentatif** : intention de rendez-vous à confirmer (information partielle ou incertaine sur la date / l’heure / la durée / les participants) ;
   - ne doit **jamais être considéré comme bloquant** dans la détection de conflits ;
   - **cède toujours la priorité** à tout rendez-vous confirmé en cas de conflit ;
   - peut être supprimé ou déplacé automatiquement lors de l’arbitrage ;
   - peut faire l’objet de règles d’expiration (par exemple auto-annulation après une certaine durée sans confirmation).

### Types de créneaux

- **Créneau de rendez-vous** : plage horaire occupée par un événement planifié (interne ou externe).
- **Créneau protégé** : plage réservée à un usage spécifique (focus, temps perso, repos) sur laquelle les rendez-vous sont en principe interdits ou fortement découragés.
- **Créneau libre** : plage sans rendez-vous ni protection particulière, disponible pour la planification.
- **Créneau d’indisponibilité globale** : plage sur laquelle aucun rendez-vous ne doit être planifié (congés, absences, fermeture exceptionnelle).

---

## 2. Règles de détection des conflits

1. **Chevauchement horaire simple**  
   - Si un rendez-vous A occupe [A_début, A_fin] et un rendez-vous B occupe [B_début, B_fin], alors :  
   - Conflit si les plages se recouvrent : `A_début < B_fin` **et** `B_début < A_fin`.

2. **Conflit sur créneau réservé / temps protégé**  
   - Certains créneaux sont marqués comme **temps protégé** (focus, temps perso, temps de repos, etc.).  
   - Toute tentative de créer un rendez-vous sur un temps protégé est signalée comme **conflit de règle**, même sans autre rendez-vous.

4. **Conflit multi-participants (optionnel / futur)**  
   - Si l’outil gère les disponibilités de plusieurs personnes : conflit si un créneau ne respecte pas la disponibilité minimale requise (par ex. dirigeante + interlocuteur principal).

---

## 3. Règles de détection des doublons

1. **Doublon strict sur interlocuteur et créneau**  
   - Même interlocuteur principal **et** créneau identique (ou très proche, ex. ± 15 minutes) → proposer la fusion ou la suppression d’un des deux rendez-vous.

2. **Doublon probable sur sujet / titre**  
   - Titre / sujet très similaire (score de similarité texte au-dessus d’un seuil) **et** même interlocuteur ou même organisation **et** même semaine → alerter la dirigeante et le secrétaire.

3. **Doublon sur rendez-vous récurrent**  
   - Si un rendez-vous appartient à une série récurrente, toute création manuelle très proche d’un créneau de la série doit être signalée comme doublon potentiel.

---

## 4. Règles de priorité en cas de conflit

1. **Rendez-vous non déplaçable > rendez-vous flexible**  
   - En cas de conflit, privilégier par défaut le rendez-vous non déplaçable.  
   - Proposer de déplacer uniquement les rendez-vous flexibles.

1.bis **Priorité hiérarchique des statuts (confirmé vs tentatif)**  
   - En cas de conflit entre un rendez-vous **confirmé** et un rendez-vous **tentatif** :
     - le rendez-vous tentatif est toujours celui qui est déplacé, replanifié ou supprimé en premier ;
     - il ne doit jamais empêcher la création ou le maintien d’un rendez-vous confirmé.
   - En cas de conflit entre plusieurs rendez-vous tentatifs, appliquer les mêmes règles de priorité que pour les rendez-vous flexibles (enjeu, type, etc.) ou les supprimer/reprogrammer selon les choix du dirigeant / de la secrétaire.

2. **Enjeu et type de rendez-vous**  
   - Priorité par ordre indicatif (à affiner) :  
     1. Client / partenaire stratégique externe.  
     2. Instance de gouvernance (comité de direction, CA…).  
     3. Rendez-vous externes importants.  
     4. Réunions internes clés.  
     5. Points internes récurrents.  
     6. Travail individuel / focus (sauf s’ils sont explicitement marqués comme non déplaçables).

3. **Règles spécifiques définies avec le secrétaire**  
   - Certaines catégories peuvent être marquées comme **jamais déplacées par l’assistant sans validation explicite** (ex. rendez-vous juridique, rendez-vous avec un client VIP).

---

## 5. Règles de comportement de l’assistant (côté dirigeante)

1. **Alerte systématique mais non bloquante par défaut**  
   - Lors d’un ajout ou d’une modification créant un conflit ou un doublon, l’assistant signale le problème et propose des alternatives.  
   - La dirigeante peut forcer la création en connaissance de cause, sauf règles de blocage explicites.

2. **Blocage pour certains cas critiques**  
   - Si une règle de blocage a été définie (ex. ne jamais superposer deux rendez-vous externes stratégiques), l’assistant refuse l’action et explique clairement pourquoi.

3. **Explication claire du conflit**  
   - L’assistant doit indiquer : avec quel(s) rendez-vous il y a conflit, la nature du conflit (horaire, temps protégé, doublon probable) et les options possibles (déplacer, annuler, ignorer).

4. **Propositions d’alternatives**  
   - Pour chaque conflit, proposer au moins 2–3 créneaux alternatifs compatibles avec les règles de priorité et les temps protégés.

---

## 6. Règles de synchronisation avec le secrétaire

1. **Notification des conflits résolus par la dirigeante**  
   - Si la dirigeante force un rendez-vous en conflit, le secrétaire est notifié pour éventuellement réorganiser le reste de l’agenda.

2. **Journal des décisions**  
   - Les décisions de forcer / ignorer un conflit sont historisées (qui, quand, pourquoi) pour aider à comprendre a posteriori les choix faits.

3. **Alignement des règles**  
   - Les paramètres clés (définition des temps protégés, priorités par type de rendez-vous, règles de blocage) sont configurés conjointement par la dirigeante et son secrétaire.

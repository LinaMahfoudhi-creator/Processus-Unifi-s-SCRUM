# Gestion de stages — Pilotage du projet avec SCRUM

**Projet :** Plateforme web de gestion des offres de stage, des candidatures et du suivi de stage
**Projet de référence (Processus Unifié) :** https://github.com/NourMahmoud151515/Processus-Unifi-s
**Projet JIRA :** https://insat-team-ikmtpkic.atlassian.net/jira/software/projects/SCRUM/boards/1
**Période :** 2 décembre 2026 → 8 décembre 2026 (2 Sprints)

> Ce document reprend le projet réalisé avec le Processus Unifié (UC1 à UC6, architecture FastAPI en couches, UC3 déjà implémenté et testé) et le pilote avec SCRUM. Chaque élément cité ici existe dans le projet JIRA (clés `SCRUM-n`).

---

## 1. Organisation de l'équipe SCRUM

### 1.1 Membres et rôles

| Membre | Rôle SCRUM | Responsabilités dans le projet |
|---|---|---|
| **Lina Mahfoudhi** | **Product Owner** | Porte la vision du portail, représente étudiants, RH et encadrants, ordonne le Product Backlog, précise les critères d'acceptation, accepte ou refuse les User Stories à la Sprint Review. |
| **Yosr Bouslahi** | **Scrum Master** | Facilite les événements SCRUM, lève les obstacles, veille au respect de la Definition of Done et à la tenue du tableau JIRA. |
| **Nour Mahmoud** | **Developer** | Conçoit, développe, teste et intègre les fonctionnalités ; maintient l'API FastAPI, les tests et la documentation technique. |

> **Assignation dans JIRA (provisoire) :** Nour n'est pas encore membre du projet JIRA ; les tickets de développement sont donc temporairement assignés à Lina et Yosr. Ils seront réassignés à Nour dès qu'il rejoint le projet.

### 1.2 Principes
- Équipe auto-organisée : les Developers choisissent comment réaliser les User Stories d'un Sprint.
- Un seul Product Backlog, ordonné par le Product Owner.
- Transparence : tout le travail est visible sur le tableau JIRA.

---

## 2. Pilotage et préparation du projet

### 2.1 Product Goal

> **Offrir une plateforme unique qui accompagne un stage de la publication de l'offre jusqu'à l'attestation, avec notification automatique des changements d'état.**

**Problème :** aujourd'hui, offres, candidatures et suivi passent par e-mails et tableurs, sans traçabilité.
**Utilisateurs :** étudiants, RH, encadrants.
**Critère de réussite :** un stage peut être suivi de bout en bout (offre → candidature → décision → journal/rapport → évaluation → attestation) sans e-mail manuel.

### 2.2 Besoins et fonctionnalités principales

| UC | Fonctionnalité | Acteur | Epic JIRA |
|---|---|---|---|
| UC1 | Publier une offre | RH | EP1 (SCRUM-5) |
| UC2 | Postuler à une offre | Étudiant | EP2 (SCRUM-6) |
| UC3 | Accepter/refuser une candidature et notifier | RH | EP3 (SCRUM-7) |
| UC4 | Consulter l'état de sa candidature | Étudiant | EP2 (SCRUM-6) |
| UC5 | Déposer journal et rapport | Étudiant | EP4 (SCRUM-8) |
| UC6 | Évaluer le stage et délivrer l'attestation | Encadrant | EP5 (SCRUM-9) |
| — | Exigences techniques (sécurité, persistance, mobile) | Équipe | EP6 (SCRUM-10) |

### 2.3 Exigences fonctionnelles et non fonctionnelles

| Fonctionnelles | Non fonctionnelles |
|---|---|
| **EF1** Publier une offre (UC1) | **ET1** Sécurité : authentification et droits par rôle |
| **EF2** Postuler avec CV et lettre (UC2) | **ET2** Intégration e-mail externe, asynchrone, 3 réessais |
| **EF3** Accepter/refuser une candidature (UC3) | **ET3** Fiabilité : changement d'état uniquement depuis EN_COURS ; un échec d'e-mail n'annule jamais la décision |
| **EF4** Consulter l'état de sa candidature (UC4) | **ET4** Performance : < 2 s pour 500 utilisateurs simultanés |
| **EF5** Déposer journal et rapport (UC5) | **ET5** Application web Python (FastAPI), ordinateur et mobile |
| **EF6** Valider le rapport, délivrer l'attestation (UC6) | **ET6** Architecture en couches, tests automatisés, CI |
| | **ET7** Fichiers PDF, 5 Mo maximum |

*(Les valeurs chiffrées sont des hypothèses de travail.)*

### 2.4 Product Backlog priorisé

Priorité = valeur métier × risque. UC3 est traité en premier car c'est le cas à risque (machine à états + service e-mail externe).

| Rang | Clé | User Story | Epic | SP | Priorité | Sprint |
|---|---|---|---|---|---|---|
| 1 | SCRUM-14 | US4 Consulter une candidature | EP3 | 2 | Highest | 1 |
| 2 | SCRUM-15 | US5 Accepter une candidature | EP3 | 3 | Highest | 1 |
| 3 | SCRUM-16 | US6 Refuser une candidature | EP3 | 2 | Highest | 1 |
| 4 | SCRUM-17 | US7 Notification e-mail avec réessais | EP3 | 5 | Highest | 1 |
| 5 | SCRUM-11 | US1 Publier une offre | EP1 | 5 | High | 1 |
| 6 | SCRUM-13 | US3 Postuler à une offre | EP2 | 5 | High | 1 |
| 7 | SCRUM-12 | US2 Consulter la liste des offres | EP1 | 3 | Medium | 1 |
| 8 | SCRUM-22 | US12 Authentification et droits par rôle | EP6 | 8 | High | 2 |
| 9 | SCRUM-18 | US8 Consulter l'état de ma candidature | EP2 | 3 | Medium | 2 |
| 10 | SCRUM-19 | US9 Déposer journal et rapport | EP4 | 5 | Medium | 2 |
| 11 | SCRUM-20 | US10 Valider le rapport et évaluer | EP5 | 5 | Medium | 2 |
| 12 | SCRUM-21 | US11 Délivrer l'attestation | EP5 | 3 | Low | 2 |
| 13 | SCRUM-23 | US13 Persistance en base de données | EP6 | 8 | Medium | Backlog |
| 14 | SCRUM-24 | US14 Interface adaptée au mobile | EP6 | 3 | Low | Backlog |

**Total :** 60 SP — 25 en Sprint 1, 24 en Sprint 2, 11 restent au Backlog (US13, US14 ; hors périmètre de la semaine).

### 2.5 Architecture du système

Architecture en trois couches, déjà en place dans `app/` :

```mermaid
flowchart LR
    C[Client web / mobile] --> R[Route<br/>app/routes.py]
    R --> S[Service métier<br/>app/services.py]
    S --> D[(Dépôt de données<br/>app/repository.py)]
    S --> N[Notification e-mail<br/>app/notification.py]
    N --> M[Serveur SMTP externe]
```

| Couche | Rôle | Fichier |
|---|---|---|
| Route | Expose l'API REST, renvoie 200 / 404 / 409 | `app/routes.py` |
| Service métier | Règles métier, machine à états de la candidature | `app/services.py` |
| Dépôt | Stockage (en mémoire aujourd'hui, base de données ensuite — US13) | `app/repository.py` |
| Notification | Envoi d'e-mail avec 3 réessais | `app/notification.py` |

**Technologies :** Python, FastAPI, pytest, GitHub Actions (CI), PlantUML.

### 2.6 Conception générale

**Machine à états d'une candidature :**

```mermaid
stateDiagram-v2
    [*] --> DEPOSEE: Étudiant postule (UC2)
    DEPOSEE --> EN_COURS: RH consulte (UC3)
    EN_COURS --> ACCEPTEE: RH accepte
    EN_COURS --> REFUSEE: RH refuse
    ACCEPTEE --> [*]
    REFUSEE --> [*]
```

**Cas d'utilisation :** voir `diagrams/use-cases.puml` du projet PU (acteurs : Étudiant, RH, Encadrant, Service e-mail).
**Classes et séquence du UC3 :** `uc3-classes.puml` et `uc3-sequence.puml` du projet PU.

---

## 3. Planification et organisation des Sprints

### 3.1 Découpage

- **Nombre de Sprints : 2**, sur une semaine.
- **Sprint 1 :** mercredi 2 décembre → vendredi 4 décembre 2026 (3 jours).
- **Sprint 2 :** samedi 5 décembre → mardi 8 décembre 2026 (4 jours).
- Capacité : environ 25 Story Points par Sprint.

### 3.2 Sprint Goals

| Sprint | Sprint Goal |
|---|---|
| **Sprint 1** — Cœur du processus de recrutement | Permettre à la RH de publier une offre, à l'étudiant de postuler, et à la RH de décider d'une candidature avec notification e-mail fiable (UC1, UC2, UC3). |
| **Sprint 2** — Suivi du stage et attestation | Permettre à l'étudiant de suivre sa candidature et son stage, à l'encadrant d'évaluer et délivrer l'attestation, avec accès sécurisé par rôle (UC4, UC5, UC6, ET1). |

### 3.3 Hiérarchie Epics → User Stories → Tâches

```
EP1 Gestion des offres (SCRUM-5)
 ├─ US1 Publier une offre (SCRUM-11)
 │   ├─ T1.1 Route et service de publication (SCRUM-25)
 │   └─ T1.2 Tests de UC1 (SCRUM-26)
 └─ US2 Consulter la liste des offres (SCRUM-12)
     └─ T2.1 Liste des offres (SCRUM-31)
EP2 Candidatures étudiants (SCRUM-6)
 ├─ US3 Postuler à une offre (SCRUM-13)
 │   ├─ T3.1 Création de candidature (SCRUM-27)
 │   └─ T3.2 Validation format/taille fichiers (SCRUM-28)
 └─ US8 Consulter l'état de ma candidature (SCRUM-18)
     └─ T8.1 Consultation de mes candidatures (SCRUM-32)
EP3 Traitement des candidatures et notifications (SCRUM-7)
 ├─ US4 Consulter une candidature (SCRUM-14)
 ├─ US5 Accepter une candidature (SCRUM-15)
 ├─ US6 Refuser une candidature (SCRUM-16)
 └─ US7 Notification e-mail avec réessais (SCRUM-17)
EP4 Suivi du stage (SCRUM-8)
 └─ US9 Déposer journal et rapport (SCRUM-19)
     └─ T9.1 Dépôt du journal et du rapport (SCRUM-29)
EP5 Évaluation et attestation (SCRUM-9)
 ├─ US10 Valider le rapport et évaluer (SCRUM-20)
 │   └─ T10.1 Validation et évaluation (SCRUM-33)
 └─ US11 Délivrer l'attestation (SCRUM-21)
     └─ T11.1 Attestation PDF (SCRUM-34)
EP6 Socle technique et qualité (SCRUM-10)
 ├─ US12 Authentification et droits par rôle (SCRUM-22)
 │   └─ T12.1 Authentification par jeton + rôles (SCRUM-30)
 ├─ US13 Persistance en base de données (SCRUM-23)
 └─ US14 Interface adaptée au mobile (SCRUM-24)
```

### 3.4 Sprint Backlog 1 — 25 SP

| Clé | User Story | SP | Assigné | État de départ |
|---|---|---|---|---|
| SCRUM-14 | US4 Consulter une candidature | 2 | Lina | Terminé (code PU) |
| SCRUM-15 | US5 Accepter une candidature | 3 | Lina | Terminé (code PU) |
| SCRUM-16 | US6 Refuser une candidature | 2 | Lina | Terminé (code PU) |
| SCRUM-17 | US7 Notification e-mail avec réessais | 5 | Yosr | Terminé (code PU) |
| SCRUM-11 | US1 Publier une offre | 5 | Lina | À réaliser |
| SCRUM-12 | US2 Consulter la liste des offres | 3 | Yosr | À réaliser |
| SCRUM-13 | US3 Postuler à une offre | 5 | Yosr | À réaliser |

Le UC3 (12 SP) était déjà implémenté et couvert par 7 tests dans le projet Processus Unifié (branche `uc3-traiter-candidature`) : il est repris comme travail terminé. Le **reste à faire du Sprint 1 est donc de 13 SP**.

### 3.5 Sprint Backlog 2 — 24 SP

| Clé | User Story | SP | Assigné |
|---|---|---|---|
| SCRUM-22 | US12 Authentification et droits par rôle | 8 | Lina |
| SCRUM-18 | US8 Consulter l'état de ma candidature | 3 | Yosr |
| SCRUM-19 | US9 Déposer journal et rapport | 5 | Yosr |
| SCRUM-20 | US10 Valider le rapport et évaluer | 5 | Lina |
| SCRUM-21 | US11 Délivrer l'attestation | 3 | Lina |

### 3.6 Estimation en Story Points

Échelle de Fibonacci (1, 2, 3, 5, 8). Référence de calibrage : **US6 « Refuser une candidature » = 2 SP** (une route, une transition d'état, un test). Exemples :

| SP | Exemple | Justification |
|---|---|---|
| 2 | US4, US6 | Une route + une transition, logique déjà connue |
| 3 | US2, US5, US8 | CRUD simple ou règle métier avec cas d'erreur |
| 5 | US1, US3, US7, US9, US10 | Plusieurs règles, fichiers ou service externe |
| 8 | US12 | Transversal : touche toutes les routes |

### 3.7 User Stories et critères d'acceptation

Format : *En tant que [utilisateur], je souhaite [fonctionnalité] afin de [bénéfice].* Les critères complets sont dans la description de chaque ticket JIRA.

**US1 — Publier une offre (SCRUM-11, 5 SP)**
En tant que **membre RH**, je souhaite **publier une offre de stage** afin de **la rendre visible aux étudiants sans e-mails ni tableurs**.
- Formulaire valide → offre enregistrée, code 201.
- Titre ou description vide → 422, rien n'est enregistré.
- L'offre publiée apparaît dans la liste.

**US3 — Postuler à une offre (SCRUM-13, 5 SP)**
En tant qu'**étudiant**, je souhaite **postuler avec mon CV et ma lettre** afin de **être considéré pour le stage**.
- Candidature créée avec le statut DEPOSEE.
- Fichiers PDF de 5 Mo maximum, sinon 422.
- Double candidature à la même offre → 409 ; offre inexistante → 404.

**US5 — Accepter une candidature (SCRUM-15, 3 SP)**
En tant que **membre RH**, je souhaite **accepter une candidature** afin de **confirmer le stage au candidat**.
- Candidature EN_COURS → ACCEPTEE, code 200.
- Statut ≠ EN_COURS ou déjà décidée → 409, rien n'est modifié.
- Candidature introuvable → 404.

**US7 — Notification avec réessais (SCRUM-17, 5 SP)**
En tant qu'**étudiant**, je souhaite **être notifié par e-mail de la décision** afin de **connaître le résultat sans relancer la RH**.
- Un e-mail est demandé après chaque décision.
- Échec d'envoi → 3 réessais.
- Échec persistant → la décision reste valide, l'échec est mémorisé.

**US8 — Consulter l'état de ma candidature (SCRUM-18, 3 SP)**
En tant qu'**étudiant**, je souhaite **consulter l'état de ma candidature** afin de **savoir si elle est déposée, en cours, acceptée ou refusée**.
- Seules mes candidatures sont visibles.
- Réponse en moins de 2 secondes.

**US10 — Valider le rapport et évaluer (SCRUM-20, 5 SP)**
En tant qu'**encadrant**, je souhaite **valider le rapport et évaluer le stagiaire** afin de **formaliser la fin du stage**.
- Je vois les rapports de mes stagiaires.
- Je valide ou rejette avec un commentaire.
- L'évaluation est figée après validation.

**US12 — Authentification et droits par rôle (SCRUM-22, 8 SP)**
En tant qu'**utilisateur**, je souhaite **m'authentifier et accéder seulement aux fonctions de mon rôle** afin de **protéger les données des candidatures**.
- Sans jeton valide → 401.
- Seule la RH publie une offre et accepte/refuse (403 sinon).

### 3.8 Traçabilité scénario UC3 → tests (exemple concret)

| Scénario | Test existant |
|---|---|
| Nominal | `test_accepter_de_bout_en_bout` |
| A1 Refus | `test_refuser_change_le_statut` |
| A2 Introuvable | `test_api_candidature_introuvable` |
| A3 Transition interdite | `test_api_transition_invalide`, `test_impossible_de_decider_deux_fois` |
| A4 Échec e-mail | `test_notification_reessaie_puis_reussit`, `test_echec_notification_ne_bloque_pas_la_decision` |

### 3.9 Prototypes et maquettes

**Maquette 1 — Publier une offre (RH, US1)**
```
+----------------------------------------------+
|  Gestion de stages        [RH] Lina  Quitter |
+----------------------------------------------+
|  Publier une offre                            |
|  Titre*        [______________________]       |
|  Description*  [______________________]       |
|                [______________________]       |
|  Durée (mois)  [ 2 v ]                        |
|  Compétences   [______________________]       |
|                        [Annuler] [Publier]    |
+----------------------------------------------+
```

**Maquette 2 — Traiter une candidature (RH, US4/US5/US6)**
```
+----------------------------------------------+
|  Candidature #12 — Offre : Stage Python       |
|  Candidat : A. Ben Salah     Statut: EN_COURS |
|  [Voir CV]  [Voir lettre]                     |
|                                               |
|        [ Refuser ]        [ Accepter ]        |
|                                               |
|  Un e-mail sera envoyé au candidat.           |
+----------------------------------------------+
```

**Maquette 3 — Suivi de ma candidature (Étudiant, US8)**
```
+----------------------------------------------+
|  Mes candidatures                             |
|  Stage Python      ● ACCEPTEE                 |
|  Stage Data        ● EN_COURS                 |
|  Stage Web         ● REFUSEE                  |
+----------------------------------------------+
```

### 3.10 Definition of Done

Une User Story est **terminée** lorsque :
1. Tous les critères d'acceptation sont vérifiés.
2. Le code respecte l'architecture en couches (route → service → dépôt).
3. Des tests automatisés (unitaires et intégration) écrits à partir des critères d'acceptation passent en local et dans la CI GitHub Actions.
4. Le code est relu via une pull request (`Closes #N`) puis fusionné dans `main`.
5. Les codes d'erreur (404, 409, 422, 401, 403) sont documentés dans l'API (page `/docs`).
6. La documentation du dossier `docs/` est à jour.
7. Le ticket JIRA est en « Terminé » et validé par le Product Owner.
8. Aucun bug bloquant n'est ouvert sur la story.

### 3.11 Événements SCRUM

| Événement | Date | Durée | Contenu |
|---|---|---|---|
| **Sprint Planning 1** | Mer. 2 déc., 09:00 | 1 h | Définition du Sprint Goal 1, choix des stories, estimation en SP, répartition. |
| **Daily Scrum** | Chaque jour, 09:15 | 15 min | Qu'ai-je fait ? Que vais-je faire ? Quels blocages ? Mise à jour du tableau. |
| **Sprint Review 1** | Ven. 4 déc., 16:00 | 30 min | Démonstration de UC1, UC2, UC3 au Product Owner. |
| **Sprint Retrospective 1** | Ven. 4 déc., 16:45 | 30 min | Ce qui a bien marché, ce qu'on améliore. |
| **Sprint Planning 2** | Sam. 5 déc., 09:00 | 1 h | Sprint Goal 2, ajustement avec la vélocité du Sprint 1. |
| **Sprint Review 2** | Mar. 8 déc., 16:00 | 45 min | Démonstration de UC4, UC5, UC6 et de la sécurité. |
| **Sprint Retrospective 2** | Mar. 8 déc., 17:00 | 30 min | Bilan final, actions d'amélioration. |

Le tableau ci-dessus est le **planning** ; les comptes rendus réels (décisions, actions de rétrospective) seront ajoutés à la section 4.5 après chaque événement.

---

## 4. Suivi et évaluation de l'avancement

### 4.1 Suivi des User Stories et tâches

Le tableau Scrum JIRA suit les colonnes de workflow du projet : **Idée → À faire → En cours → En cours de revue → Terminé**. Chaque Developer met à jour ses tickets quotidiennement au Daily Scrum. Une story passe en « En cours de revue » à l'ouverture de la pull request et en « Terminé » une fois la DoD vérifiée.

### 4.2 Burndown Chart (prévision)

**Sprint 1** — 25 SP au total, 12 SP déjà terminés au démarrage (UC3), reste à faire 13 SP :

| Jour | Mer. 2 | Jeu. 3 | Ven. 4 |
|---|---|---|---|
| Reste à faire (idéal, fin de journée) | 8,7 | 4,3 | 0 |

**Sprint 2** — 24 SP :

| Jour | Sam. 5 | Dim. 6 | Lun. 7 | Mar. 8 |
|---|---|---|---|---|
| Reste à faire (idéal, fin de journée) | 18 | 12 | 6 | 0 |

Le Burndown Chart réel se lit dans JIRA : *Rapports → Burndown Chart*. La courbe réelle sera comparée à la droite idéale à chaque Daily.

### 4.3 Sprint Report et Velocity

- **Sprint Report** (JIRA : *Rapports → Rapport de Sprint*) : stories terminées, non terminées, ajoutées en cours de Sprint.
- **Velocity Chart** (JIRA : *Rapports → Vélocité*) : engagé vs terminé, Sprint par Sprint.
- Vélocité cible : 25 SP (Sprint 1), 24 SP (Sprint 2).

### 4.4 Prévu vs réalisé

| Sprint | Engagé (SP) | Réalisé (SP) | Écart | Cause / action |
|---|---|---|---|---|
| Sprint 1 | 25 | *à renseigner le 4 déc.* | | |
| Sprint 2 | 24 | *à renseigner le 8 déc.* | | |

### 4.5 Comptes rendus des événements

**Sprint 1, jour 1 (mercredi 2 décembre)**
- UC3 (US4 à US7) repris du projet PU : 12 SP terminés.
- UC1, liste des offres et UC2 (US1, US2, US3, 13 SP) codés avec 12 nouveaux tests ; 19 tests passent au total (7 UC3 + 12 nouveaux). Commit `feat(uc1,uc2)` sur la branche `uc1-uc2-offres-candidatures`.
- Sous-tâches SCRUM-25, 26, 27, 28 et 31 terminées. Stories SCRUM-11, 12 et 13 en « En cours de revue » : il reste la pull request, la CI et la validation du Product Owner pour les passer en « Terminé ».
- Limite connue : le contrôle du rôle RH sur la publication d'offre dépend de US12 (Sprint 2). Les fichiers sont validés (PDF, 5 Mo) mais pas encore stockés durablement (US13).

*Les comptes rendus des Reviews et Rétrospectives restent à compléter (décisions, feedback du Product Owner, actions d'amélioration).*

### 4.6 Roadmap

| Période | Livrable | Epic |
|---|---|---|
| 2 → 4 déc. | Recrutement : offres, candidature, décision RH, notification | EP1, EP2, EP3 |
| 5 → 8 déc. | Suivi du stage, évaluation, attestation, sécurité | EP2, EP4, EP5, EP6 |
| Après le 8 déc. | Persistance base de données, mobile, test de charge | EP6 |

---

## 5. Prise en main de JIRA

Configuration réalisée dans le projet **SCRUM** (« Gestion des stages ») :

| Élément demandé | Réalisation |
|---|---|
| Projet Scrum | Projet SCRUM, tableau « SCRUM board » |
| Epics | 6 Epics : SCRUM-5 à SCRUM-10 |
| Stories | 14 User Stories (type « Feature »), SCRUM-11 à SCRUM-24 |
| Tasks | Sous-tâches SCRUM-25 à SCRUM-34 et tâche SCRUM-35 (mise à jour du document) |
| Story Points | Champ « Story point estimate » renseigné sur chaque story |
| Priorités | Highest (UC3), High, Medium, Low |
| Assignation | Lina Mahfoudhi, Yosr Bouslahi (provisoire, à réassigner à Nour Mahmoud) |
| Sprint Backlogs | Sprint 1 (7 stories), Sprint 2 (5 stories), Backlog (2 stories) |
| Objectifs et dates | Renseignés pour les deux Sprints |
| Lancement | Sprint 1 démarré le 2 décembre 2026 |
| Tableau Scrum | Statuts Idée / À faire / En cours / En cours de revue / Terminé |
| Rapports | Burndown, Velocity, Sprint Report (section 4) |

**Limites constatées dans la configuration JIRA actuelle :** le projet ne propose que les types Epic, Feature, Task et Subtask. Les User Stories sont donc créées avec le type « Feature » et le label `user-story`. Aucun ticket « Bug » n'existe encore : il sera créé dès qu'un défaut apparaît pendant les Sprints.

---

## 6. Correspondance avec les livrables attendus

| Livrable | Section |
|---|---|
| Organisation de l'équipe SCRUM | 1 |
| Product Goal et Product Backlog | 2.1, 2.4 |
| Architecture et conception générale | 2.5, 2.6 |
| Planification des Sprints et Sprint Backlogs | 3.1 à 3.5 |
| User Stories et critères d'acceptation | 3.7 |
| Prototypes et maquettes | 3.9 |
| Événements SCRUM | 3.11 |
| Definition of Done | 3.10 |
| Suivi et évaluation | 4 |
| Projet JIRA | 5 |

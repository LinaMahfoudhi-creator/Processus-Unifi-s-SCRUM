# Pilotage du projet « Gestion de stages » avec SCRUM

**Projet source :** [Processus-Unifi-s](https://github.com/NourMahmoud151515/Processus-Unifi-s)  
**Produit :** plateforme web de gestion des offres, candidatures et du suivi des stages  
**Équipe :** Lina Mahfoudhi, Yosr Bouslahi, Nour Mahmoud  
**Planification proposée :** 3 Sprints de 2 semaines, à partir du 2 décembre 2026  
**Version de travail :** proposition de planification — les mesures de performance réelles sont à alimenter dans Jira pendant les Sprints.

> Ce document distingue les fonctionnalités déjà présentes dans le dépôt des fonctionnalités planifiées. Les estimations et rapports prévisionnels sont des bases de travail à valider par l’équipe, et non des résultats de Sprints déjà exécutés.

## 1. Organisation de l’équipe SCRUM

| Membre | Rôle SCRUM | Responsabilités dans ce projet |
|---|---|---|
| Lina Mahfoudhi | Product Owner | Porter la vision du portail, représenter étudiants/RH/encadrants, ordonner le Product Backlog, préciser les critères d’acceptation et valider les Incréments. |
| Yosr Bouslahi | Scrum Master | Faciliter les événements SCRUM, aider l’équipe à éliminer les obstacles, rendre visibles les règles de travail et encourager l’amélioration continue. |
| Nour Mahmoud | Developer | Concevoir, développer, tester et intégrer les fonctionnalités ; maintenir les API FastAPI, les tests et la documentation technique. |

Le Developer est une personne dans cette proposition ; il assume collectivement les activités de développement, test et intégration. Le Product Owner et le Scrum Master ne se substituent pas aux responsabilités de réalisation de l’équipe.

## 2. Vision, préparation et pilotage

### Product Goal

Permettre aux étudiants, aux RH et aux encadrants de gérer sur une plateforme unique et traçable le cycle d’un stage, depuis la publication de l’offre et la candidature jusqu’au suivi des livrables et à la délivrance de l’attestation.

### Besoins et valeur

- **RH :** publier des offres, consulter les candidatures, prendre une décision cohérente et notifier le candidat.
- **Étudiant :** consulter les offres, postuler avec les pièces requises, suivre sa candidature et déposer les livrables du stage.
- **Encadrant :** suivre les livrables, évaluer le stage et délivrer une attestation.
- **Organisation :** réduire les échanges dispersés par courriel et tableurs, et garder une trace des états et décisions.

### Product Backlog ordonné

L’ordre ci-dessous privilégie d’abord la mise à disposition du parcours offre-candidature, puis le suivi étudiant, les livrables et la clôture du stage. Les points sont des estimations relatives en échelle Fibonacci ; l’équipe les ré-estime au Refinement.

| Ordre | Epic | User Story (US) | Priorité | Points | État au départ |
|---:|---|---|---|---:|---|
| 1 | EP1 — Accès et sécurité | US-SEC — Authentification et contrôle des rôles | Haute | 5 | À faire |
| 2 | EP2 — Offres de stage | US-01 — Publier une offre (UC1) | Haute | 5 | À faire |
| 3 | EP3 — Candidatures | US-02 — Déposer une candidature (UC2) | Haute | 8 | À faire |
| — | EP3 — Candidatures | US-03 — Décider et notifier (UC3) | Haute | 8 | **Réalisée dans le dépôt** |
| 4 | EP4 — Suivi étudiant | US-04 — Consulter l’état de candidature (UC4) | Haute | 3 | À faire |
| 5 | EP5 — Suivi du stage | US-05 — Déposer journal et rapport (UC5) | Moyenne | 8 | À faire |
| 6 | EP6 — Évaluation | US-06 — Évaluer le stage et délivrer l’attestation (UC6) | Moyenne | 8 | À faire |
| 7 | EP1/EP5 — Qualité | US-NFR — Validation des fichiers et vérification de performance | Moyenne | 5 | À faire |

**Tâches Jira associées (exemples à décomposer sous les Stories) :**

- US-SEC : définir les rôles et permissions ; ajouter les contrôles d’accès aux routes ; tester accès autorisé et refusé.
- US-01 : définir les champs d’une offre ; créer l’API de publication ; vérifier la visibilité aux étudiants.
- US-02 : définir les règles de pièces jointes ; implémenter l’envoi CV/lettre ; empêcher une seconde candidature à la même offre.
- US-04 : exposer le statut à l’étudiant ; protéger les informations d’autres candidatures ; tester les états visibles.
- US-05 : valider type et taille du fichier ; enregistrer journal/rapport ; confirmer le dépôt à l’étudiant.
- US-06 : enregistrer l’évaluation ; valider le rapport ; générer et rendre disponible l’attestation.
- US-NFR : vérifier la limite PDF de 5 Mo ; exécuter un test de charge représentatif ; documenter les résultats et limites.

**Exemples de Bugs Jira à créer si le défaut est observé :**

- BUG-01 — Une candidature déjà décidée peut être modifiée une seconde fois.
- BUG-02 — Un échec du service e-mail annule la décision RH.
- BUG-03 — Un fichier dépassant 5 Mo ou d’un format non autorisé est accepté.

Ces Bugs sont des tickets de suivi conditionnels, pas l’affirmation que ces défauts existent actuellement. Les règles du UC3 sont déjà couvertes par les tests existants.

### Architecture et conception générale

Le dépôt décrit une application web Python/FastAPI avec séparation des responsabilités :

```text
Navigateur (Étudiant / RH / Encadrant)
                 |
            API FastAPI
          app/routes.py
                 |
          Services métier
          app/services.py
          /             \
 Repository         Notification e-mail
app/repository.py   app/notification.py
   (en mémoire)       (service externe)
```

- Les routes exposent l’API et traduisent les erreurs métier en réponses HTTP.
- Les services portent les règles métier ; les dépôts abstraient le stockage.
- Le dépôt de candidatures est actuellement en mémoire. Un stockage persistant constitue une évolution à décider si le périmètre l’exige.
- La notification est séparée du traitement métier ; UC3 conserve la décision même en cas d’échec de notification et prévoit trois essais.
- Les diagrammes PlantUML existants couvrent les cas d’utilisation, le modèle en Y, ainsi que les classes et séquences UC3.
- GitHub Actions exécute les tests pytest lors des push et pull requests.

**Conception générale des parcours :**

1. La RH crée une offre et la rend visible.
2. L’étudiant choisit une offre et dépose une candidature avec CV et lettre.
3. La RH consulte puis accepte ou refuse ; le système enregistre une décision définitive et notifie l’étudiant.
4. L’étudiant consulte l’état de candidature et, une fois le stage engagé, dépose journal et rapport.
5. L’encadrant valide le rapport, évalue le stage et délivre l’attestation.

### Exigences principales

| Catégorie | Exigence issue du projet |
|---|---|
| Fonctionnelle | EF1–EF6 : publier une offre, postuler, décider, suivre une candidature, déposer journal/rapport, évaluer et délivrer l’attestation. |
| Sécurité | Authentifier les utilisateurs et appliquer les droits par rôle ; seule la RH décide d’une candidature. |
| Intégration | Envoyer les notifications par e-mail de manière asynchrone avec jusqu’à trois essais. |
| Fiabilité | Seule une candidature EN_COURS peut être décidée ; la décision est définitive et n’est pas annulée par un échec e-mail. |
| Performance | Hypothèse du TP : consultation en moins de 2 secondes pour 500 utilisateurs simultanés. À valider par un test de charge. |
| Plateforme | Application web Python/FastAPI utilisable depuis un navigateur sur ordinateur et mobile. |
| Maintenabilité | Architecture route/service/dépôt et tests automatisés dans GitHub Actions. |
| Fichiers | CV et livrables PDF, taille maximale proposée de 5 Mo selon l’hypothèse des exigences. |

Les valeurs de performance et de taille de fichier sont des hypothèses indiquées dans le document d’exigences du projet ; le Product Owner doit les confirmer.

## 3. Planification des Sprints

### Calendrier et objectifs

| Sprint | Dates proposées | Sprint Goal | Contenu sélectionné |
|---|---|---|---|
| Sprint 1 | 2–15 décembre 2026 | Un utilisateur autorisé peut publier une offre et un étudiant peut déposer une candidature complète. | US-SEC, US-01, US-02 |
| Sprint 2 | 16–29 décembre 2026 | L’étudiant peut suivre sa candidature et déposer les livrables du stage de façon contrôlée. | US-04, US-05, tâches de validation de fichiers |
| Sprint 3 | 30 décembre 2026–12 janvier 2027 | L’encadrant peut clôturer le parcours par une évaluation et une attestation, avec les exigences transverses vérifiées. | US-06, US-NFR, intégration et recette |

UC3 est enregistré comme fonctionnalité déjà réalisée avant ces Sprints. Il ne doit pas être ajouté artificiellement aux points de travail restant ; il peut servir d’exemple d’Incrément et de démonstration de la DoD.

### Sprint Backlogs proposés

| Sprint | Story / tâche | Points | Critère de sélection |
|---|---|---:|---|
| 1 | US-SEC — Authentification et rôles | 5 | Prérequis de sécurité pour les parcours. |
| 1 | US-01 — Publier une offre | 5 | Parcours RH prioritaire. |
| 1 | US-02 — Postuler à une offre | 8 | Complète le premier parcours de valeur. |
|  | **Total Sprint 1** | **18** | Prévision initiale, à adapter à la capacité réelle. |
| 2 | US-04 — Consulter l’état | 3 | Retour direct à l’étudiant après décision. |
| 2 | US-05 — Déposer journal et rapport | 8 | Permet le suivi du stage en cours. |
| 2 | Tâches de validation PDF/taille et tests d’accès | 3 | Contrôles nécessaires aux pièces déposées. |
|  | **Total Sprint 2** | **14** | Prévision initiale. |
| 3 | US-06 — Évaluer et délivrer l’attestation | 8 | Termine le parcours métier. |
| 3 | US-NFR — Performance et vérification transverse | 5 | Valide l’hypothèse de performance et les limites des fichiers. |
| 3 | Tâches d’intégration, recette et documentation | 3 | Prépare la démonstration et la livraison. |
|  | **Total Sprint 3** | **16** | Prévision initiale. |

Les totaux ne constituent pas une vélocité connue : l’équipe n’a pas encore exécuté ces Sprints selon SCRUM. La capacité du Developer unique et les congés/jours fériés doivent être pris en compte lors du Sprint Planning.

### Stories et critères d’acceptation

#### US-SEC — Accès par rôle (5 points)

**En tant qu’utilisateur (étudiant, RH ou encadrant), je souhaite accéder uniquement aux actions autorisées pour mon rôle afin de protéger les données du stage.**

- AC1 : une action réservée à la RH est refusée à un étudiant et à un encadrant.
- AC2 : un utilisateur non authentifié ne peut pas accéder aux opérations protégées.
- AC3 : les tests automatisés couvrent au moins un accès autorisé et un accès refusé pour chaque rôle concerné.

#### US-01 — Publier une offre (5 points)

**En tant que membre RH, je souhaite publier une offre de stage afin que les étudiants puissent la consulter.**

- AC1 : la RH peut créer une offre avec les champs obligatoires convenus (intitulé, description, période et critères).
- AC2 : une requête invalide est rejetée avec une erreur explicite et ne crée pas d’offre partielle.
- AC3 : une offre publiée apparaît dans la liste accessible aux étudiants.
- AC4 : un étudiant ne peut pas créer ou modifier une offre RH.

#### US-02 — Postuler à une offre (8 points)

**En tant qu’étudiant, je souhaite postuler à une offre en joignant mon CV et ma lettre afin de candidater sans échanges manuels.**

- AC1 : l’étudiant peut soumettre une candidature pour une offre disponible avec CV et lettre.
- AC2 : le système empêche une deuxième candidature du même étudiant pour la même offre.
- AC3 : les pièces acceptées sont des PDF de 5 Mo maximum ; les autres formats ou tailles sont refusés avec un message utile.
- AC4 : après succès, la candidature est créée au statut DEPOSEE et reçoit un identifiant consultable.

#### US-03 — Décider et notifier (8 points, terminée dans le dépôt)

**En tant que membre RH, je souhaite accepter ou refuser une candidature en cours afin d’informer l’étudiant d’une décision traçable.**

- AC1 : seule une candidature EN_COURS peut être acceptée ou refusée.
- AC2 : une décision déjà prise ne peut pas être remplacée ; l’API renvoie 409 en cas de transition invalide.
- AC3 : une candidature inconnue renvoie 404.
- AC4 : le système déclenche une notification avec trois essais ; l’échec e-mail ne révoque pas la décision.
- AC5 : les tests couvrent l’acceptation, le refus, l’introuvable, la transition invalide et les échecs/réessais de notification.

Le dépôt décrit ces règles, les routes `POST /candidatures/{id}/consulter`, `/accepter`, `/refuser` et sept tests UC3. Le statut Jira « Done » doit être réservé au code et aux tests effectivement vérifiés.

#### US-04 — Consulter l’état (3 points)

**En tant qu’étudiant, je souhaite consulter le statut de ma candidature afin de savoir si elle est en cours, acceptée ou refusée.**

- AC1 : l’étudiant peut consulter ses candidatures et leur statut courant.
- AC2 : l’étudiant ne peut pas consulter les candidatures d’un autre étudiant.
- AC3 : les états affichés correspondent aux états métier DEPOSEE, EN_COURS, ACCEPTEE et REFUSEE.

#### US-05 — Déposer journal et rapport (8 points)

**En tant qu’étudiant, je souhaite déposer mon journal et mon rapport de stage afin que mon encadrant puisse suivre mon avancement.**

- AC1 : l’étudiant peut téléverser le type de livrable autorisé pour son stage.
- AC2 : les fichiers non PDF ou de plus de 5 Mo sont rejetés, avec indication de la règle.
- AC3 : le dépôt est associé au bon stage et sa confirmation est visible par l’étudiant.
- AC4 : un autre étudiant ne peut ni remplacer ni consulter ce livrable.

#### US-06 — Évaluer et délivrer l’attestation (8 points)

**En tant qu’encadrant, je souhaite valider le rapport et évaluer le stage afin de clôturer le parcours et délivrer une attestation.**

- AC1 : seul l’encadrant autorisé peut enregistrer l’évaluation.
- AC2 : l’attestation n’est disponible qu’après validation des préconditions convenues, dont le rapport.
- AC3 : l’étudiant peut consulter ou télécharger l’attestation délivrée.
- AC4 : l’action et son résultat sont associés au stage concerné.

#### US-NFR — Vérification transverse (5 points)

**En tant que responsable du produit, je souhaite vérifier la sécurité, la performance et les limites de dépôt afin de livrer un service fiable.**

- AC1 : un test de charge documente le comportement vis-à-vis de l’hypothèse de 500 utilisateurs simultanés et d’une réponse en moins de 2 secondes.
- AC2 : un test démontre le rejet des fichiers dépassant 5 Mo et des formats interdits.
- AC3 : les tests automatisés passent dans GitHub Actions ; les écarts aux hypothèses sont consignés comme Bugs ou décisions du Product Owner.

### Maquettes fonctionnelles (wireframes)

Ces schémas sont des prototypes textuels de basse fidélité à valider avant réalisation.

**Écran étudiant — Offres**

```text
+----------------------------------------------------+
| Gestion de stages                 [Mon espace]     |
| Rechercher [____________]   Domaine [Tous v]       |
+----------------------------------------------------+
| Développeur Python     Tunis       [Voir] [Postuler]|
| Stage Data             Sousse      [Voir] [Postuler]|
+----------------------------------------------------+
```

**Écran de candidature — dépôt**

```text
+----------------------------------------------------+
| Candidater à : Développeur Python                  |
| CV (PDF, max 5 Mo)       [Choisir un fichier]      |
| Lettre (PDF, max 5 Mo)   [Choisir un fichier]      |
| [Envoyer ma candidature]                           |
| Statut après envoi : DEPOSEE                       |
+----------------------------------------------------+
```

**Écran RH — décision**

```text
+----------------------------------------------------+
| Candidature #104 — Statut : EN_COURS               |
| Étudiant : ...   Offre : Développeur Python        |
| CV [Ouvrir]       Lettre [Ouvrir]                  |
| [Accepter] [Refuser]                               |
| Confirmation : décision enregistrée / notification |
+----------------------------------------------------+
```

**Écran encadrant — suivi**

```text
+----------------------------------------------------+
| Stage de l'étudiant — Livrables                    |
| Journal : reçu       Rapport : reçu [Consulter]    |
| Évaluation [________________________]              |
| [Valider le rapport] [Délivrer l'attestation]      |
+----------------------------------------------------+
```

## 4. Definition of Done et événements SCRUM

### Definition of Done (DoD)

Une Story est terminée lorsque :

1. les critères d’acceptation sont vérifiés avec des tests pertinents ;
2. le code respecte l’architecture et les règles métier du projet ;
3. la revue de code/pull request est approuvée et intégrée à la branche principale ;
4. les tests automatisés passent localement et dans GitHub Actions ;
5. les contrôles de sécurité et de validation de données applicables sont réalisés ;
6. l’API ou l’interface et la documentation associée sont mises à jour ;
7. aucune régression connue ne bloque le parcours accepté ;
8. le Product Owner accepte la Story et le ticket Jira contient les liens utiles (PR, tests, documentation).

Un ticket n’est pas Done parce que le code a été commencé ou parce que son statut a été déplacé dans Jira.

### Événements et cadence

| Événement | Quand / durée proposée | Déroulement adapté au projet |
|---|---|---|
| Sprint Planning | Début de chaque Sprint, jusqu’à 2 h | Revoir l’objectif du produit, choisir des Stories prioritaires selon capacité, définir un Sprint Goal et un plan réalisable. |
| Daily Scrum | Chaque jour ouvré, 15 min | Developer inspecte la progression vers le Sprint Goal, planifie le travail du jour et rend visibles les blocages ; le Scrum Master aide à les lever. |
| Backlog Refinement | Une fois par semaine, 30–60 min | Clarifier UC, critères, dépendances, tâches et points avant le prochain Planning. |
| Sprint Review | Fin de Sprint, jusqu’à 1 h | Démontrer l’Incrément fonctionnel au Product Owner et recueillir le retour des utilisateurs représentés. |
| Sprint Retrospective | Après la Review, jusqu’à 45 min | Examiner qualité, collaboration et processus ; choisir une action d’amélioration concrète pour le prochain Sprint. |

## 5. Suivi et évaluation de l’avancement

### Suivi quotidien et tableau Scrum

Chaque Story et tâche est suivie dans le tableau Jira avec les colonnes **To Do**, **In Progress**, **Done**. La Definition of Done s’applique avant le passage à Done. Les blocages sont indiqués sur le ticket et discutés au Daily Scrum. Les Bugs sont priorisés selon impact utilisateur et risque métier.

La traçabilité reprend la convention existante : **UC → issue → branche → classes → tests → pull request**. Pour le travail ajouté, utiliser par exemple des clés Jira dans les branches/commits si cette convention est retenue par l’équipe.

### Burndown Chart — données prévisionnelles, pas un rapport observé

Les points restants sont mis à jour à partir des tickets réellement Done dans le Sprint. Exemple de ligne idéale pour les charges planifiées ; le rapport Jira réel devra remplacer ces valeurs après démarrage.

| Sprint | Charge initiale | J0 | J1 | J2 | J3 | J4 | J5 | J6 | J7 | J8 | J9 | J10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprint 1 (idéal) | 18 | 18 | 16 | 14 | 12 | 11 | 9 | 7 | 5 | 4 | 2 | 0 |
| Sprint 2 (idéal) | 14 | 14 | 13 | 11 | 10 | 8 | 7 | 5 | 4 | 2 | 1 | 0 |
| Sprint 3 (idéal) | 16 | 16 | 14 | 13 | 11 | 10 | 8 | 6 | 5 | 3 | 2 | 0 |

La ligne idéale est une répartition indicative des points ; elle ne prétend pas représenter la courbe réelle. Dans Jira, utiliser le Burndown Chart du Sprint pour comparer le travail restant réellement à cette trajectoire.

### Sprint Reports et comparaison prévu/réalisé

Au Sprint Review, consigner les Stories sélectionnées au Planning, celles terminées selon DoD, les Stories reportées, les Bugs ouverts et la raison des écarts. Modèle à remplir après chaque Sprint :

| Sprint | Prévu (points) | Terminé (points) | Reporté (points) | Écart / explication |
|---|---:|---:|---:|---|
| Sprint 1 | 18 | À mesurer dans Jira | À mesurer dans Jira | À compléter après Sprint Review |
| Sprint 2 | 14 | À mesurer dans Jira | À mesurer dans Jira | À compléter après Sprint Review |
| Sprint 3 | 16 | À mesurer dans Jira | À mesurer dans Jira | À compléter après Sprint Review |

La vélocité correspond aux points réellement terminés par Sprint, pas aux points initialement sélectionnés. Les valeurs 18, 14 et 16 sont des prévisions de charge et non une vélocité historique. Après les premiers Sprints, comparer la capacité observée au plan et ajuster les engagements, sans utiliser la vélocité comme mesure individuelle.

### Rapports Jira à exploiter

- **Burndown Chart :** travail restant du Sprint jour par jour.
- **Sprint Report :** tickets terminés/non terminés et changements de périmètre.
- **Velocity Chart :** points planifiés et réalisés par Sprint une fois plusieurs Sprints terminés.
- **Roadmap :** Epics et échéances des trois Sprints, avec UC3 marqué comme déjà terminé.

## 6. Mise en pratique Jira

### Configuration proposée

| Réglage | Valeur proposée |
|---|---|
| Type de projet | Scrum |
| Nom | Gestion de stages |
| Clé de projet | `STAGE` (si disponible ; Jira peut imposer une autre clé unique) |
| Équipe | Lina Mahfoudhi (PO), Yosr Bouslahi (SM), Nour Mahmoud (Developer) |
| Estimation | Story Points |
| Colonnes | To Do, In Progress, Done |
| Types de tickets | Epic, Story, Task, Bug |
| Versions / Roadmap | Sprint 1, Sprint 2, Sprint 3 ; dates du calendrier ci-dessus |

### Structure des tickets

- Créer les Epics EP1 à EP6 pour accès/sécurité, offres, candidatures, suivi étudiant, suivi du stage et évaluation.
- Créer une Story par US et renseigner rôle, bénéfice, critères d’acceptation, points, priorité et Epic parent.
- Décomposer les Stories en Tasks techniques ; ouvrir les Bugs seulement lors de la découverte d’un défaut concret.
- Assigner les tickets au responsable approprié ; ne pas assigner automatiquement chaque ticket au Developer si la responsabilité n’est pas décidée.
- Créer les trois Sprints avec le nom, l’objectif et les dates du tableau. Placer les Stories sélectionnées dans leur Sprint Backlog.
- Représenter UC3 comme Done uniquement en s’appuyant sur le code et les tests existants ; ne pas l’inclure dans un Sprint actif comme travail restant.
- Tenir le tableau à jour tout au long du Sprint et capturer les rapports après chaque Sprint Review.

**État de configuration :** aucun projet Jira n’a été créé ni configuré pendant la préparation de ce document, l’espace Atlassian n’étant pas accessible depuis cette session. Cette section décrit la configuration prévue, pas une preuve de réalisation ; celle-ci doit être apportée par l’URL/clé du projet, les tickets et les rapports visibles dans l’espace Atlassian.

## Sources du projet

- `README.md` : vision, acteurs, UC1–UC6, architecture, description UC3, tests et CI.
- `docs/exigences.md` : exigences EF1–EF6, exigences techniques et hypothèses (500 utilisateurs, 2 secondes, fichiers PDF de 5 Mo).
- `docs/uc3/fiche-uc3.md` : scénario nominal et alternatif, règles UC3 et traçabilité vers les tests.
- `docs/diagrams/use-cases.puml` et les diagrammes UC3 : acteurs, cas d’utilisation, classes et interactions.
- Issues GitHub #1 à #6 : tickets de cas d’utilisation ; issue #3 est fermée, les autres apparaissent ouvertes au moment de la préparation.

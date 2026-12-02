# Processus-Unifi-s-SCRUM
Livrables SCRUM et préparation Jira pour le projet de gestion de stages Processus-Unifi-s

## Livrable
- [Document SCRUM — Gestion de stages](docs/livrable-scrum-gestion-stages.md)

## Code
Application FastAPI (architecture route / service / dépôt), reprise du projet de référence [Processus-Unifi-s](https://github.com/NourMahmoud151515/Processus-Unifi-s) et complétée pendant les Sprints.

- `app/` : API (offres, candidatures, notification e-mail)
- `tests/` : tests pytest (UC1, UC2, UC3)
- Lancer les tests : `pip install -r requirements.txt && pytest`
- Lancer l'API : `uvicorn app.main:app --reload` puis ouvrir `/docs`

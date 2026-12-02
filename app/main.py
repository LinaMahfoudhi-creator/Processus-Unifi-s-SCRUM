from fastapi import FastAPI
from app.models import Candidature, Offre
from app.notification import NotificationService
from app.repository import CandidatureRepository, OffreRepository
from app.routes import creer_router, creer_router_offres
from app.services import CandidatureService, OffreService


def create_app(repo=None, notification=None, offres=None) -> FastAPI:
    repo = repo or CandidatureRepository()
    notification = notification or NotificationService()
    offres = offres or OffreRepository()
    service = CandidatureService(repo, notification, offres)
    offre_service = OffreService(offres)
    app = FastAPI(title="Gestion de stages")
    app.include_router(creer_router(service))
    app.include_router(creer_router_offres(offre_service, service))
    return app


def _app_demo() -> FastAPI:
    repo = CandidatureRepository()
    repo.ajouter(Candidature(id=1, etudiant_email="etudiant@exemple.tn", offre_id=1))
    offres = OffreRepository()
    offres.ajouter(Offre(1, "Stage Python", "Développement d'une API FastAPI", 2, "Python, FastAPI"))
    return create_app(repo, offres=offres)


app = _app_demo()
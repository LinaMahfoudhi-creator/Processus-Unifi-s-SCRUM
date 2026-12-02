from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pydantic import BaseModel
from app.services import (
    CandidatureDejaDeposee, CandidatureIntrouvable, FichierInvalide,
    OffreIntrouvable, OffreInvalide, TransitionInvalide,
)


class OffreIn(BaseModel):
    titre: str
    description: str
    duree_mois: int = 2
    competences: str = ""


def offre_json(o):
    return {"id": o.id, "titre": o.titre, "description": o.description,
            "duree_mois": o.duree_mois, "competences": o.competences}


def creer_router_offres(offre_service, candidature_service) -> APIRouter:
    router = APIRouter(prefix="/offres", tags=["offres"])

    @router.post("", status_code=201)
    def publier(donnees: OffreIn):
        try:
            return offre_json(offre_service.publier(**donnees.model_dump()))
        except OffreInvalide as e:
            raise HTTPException(status_code=422, detail=str(e))

    @router.get("")
    def lister():
        offres = [offre_json(o) for o in offre_service.lister()]
        return {"offres": offres, "message": None if offres else "Aucune offre disponible"}

    @router.post("/{offre_id}/candidatures", status_code=201)
    async def postuler(offre_id: int, etudiant_email: str = Form(...),
                       cv: UploadFile = File(...), lettre: UploadFile = File(...)):
        try:
            c = candidature_service.postuler(
                etudiant_email, offre_id,
                (cv.filename or "", await cv.read()),
                (lettre.filename or "", await lettre.read()),
            )
        except OffreIntrouvable as e:
            raise HTTPException(status_code=404, detail=str(e))
        except FichierInvalide as e:
            raise HTTPException(status_code=422, detail=str(e))
        except CandidatureDejaDeposee as e:
            raise HTTPException(status_code=409, detail=str(e))
        return {"id": c.id, "statut": c.statut.value}

    return router


def creer_router(service) -> APIRouter:
    router = APIRouter(prefix="/candidatures", tags=["candidatures"])

    def reponse(c):
        return {"id": c.id, "statut": c.statut.value}

    def executer(action, candidature_id: int):
        try:
            return reponse(action(candidature_id))
        except CandidatureIntrouvable as e:
            raise HTTPException(status_code=404, detail=str(e))
        except TransitionInvalide as e:
            raise HTTPException(status_code=409, detail=str(e))

    @router.post("/{candidature_id}/consulter")
    def consulter(candidature_id: int):
        return executer(service.consulter, candidature_id)

    @router.post("/{candidature_id}/accepter")
    def accepter(candidature_id: int):
        return executer(service.accepter, candidature_id)

    @router.post("/{candidature_id}/refuser")
    def refuser(candidature_id: int):
        return executer(service.refuser, candidature_id)

    return router
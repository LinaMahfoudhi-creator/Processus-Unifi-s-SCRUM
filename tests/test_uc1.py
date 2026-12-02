from fastapi.testclient import TestClient

from app.main import create_app
from app.repository import OffreRepository
from app.services import OffreInvalide, OffreService
import pytest


OFFRE = {"titre": "Stage Python", "description": "API FastAPI", "duree_mois": 2,
         "competences": "Python"}


# --- US1 : publier une offre ---
def test_publier_une_offre_retourne_201():
    client = TestClient(create_app())
    r = client.post("/offres", json=OFFRE)
    assert r.status_code == 201
    assert r.json()["id"] == 1 and r.json()["titre"] == "Stage Python"


def test_titre_ou_description_vide_retourne_422_et_rien_enregistre():
    client = TestClient(create_app())
    assert client.post("/offres", json={**OFFRE, "titre": "   "}).status_code == 422
    assert client.post("/offres", json={**OFFRE, "description": ""}).status_code == 422
    assert client.get("/offres").json()["offres"] == []


def test_service_refuse_une_duree_invalide():
    service = OffreService(OffreRepository())
    with pytest.raises(OffreInvalide):
        service.publier("Titre", "Desc", duree_mois=0)


# --- US2 : liste des offres ---
def test_offre_publiee_apparait_dans_la_liste():
    client = TestClient(create_app())
    client.post("/offres", json=OFFRE)
    r = client.get("/offres")
    assert r.status_code == 200
    assert [o["titre"] for o in r.json()["offres"]] == ["Stage Python"]
    assert r.json()["message"] is None


def test_liste_vide_affiche_un_message():
    r = TestClient(create_app()).get("/offres")
    assert r.json() == {"offres": [], "message": "Aucune offre disponible"}

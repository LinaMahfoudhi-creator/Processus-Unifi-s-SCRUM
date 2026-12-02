from fastapi.testclient import TestClient

from app.main import create_app

PDF = b"%PDF-1.4 contenu"


def client_avec_offre():
    client = TestClient(create_app())
    client.post("/offres", json={"titre": "Stage", "description": "Desc"})
    return client


def postuler(client, offre_id=1, email="etu@exemple.tn", cv=("cv.pdf", PDF),
             lettre=("lettre.pdf", PDF)):
    return client.post(
        f"/offres/{offre_id}/candidatures",
        data={"etudiant_email": email},
        files={"cv": cv, "lettre": lettre},
    )


# --- US3 : postuler à une offre ---
def test_candidature_valide_est_deposee():
    r = postuler(client_avec_offre())
    assert r.status_code == 201
    assert r.json() == {"id": 1, "statut": "DEPOSEE"}


def test_fichier_non_pdf_retourne_422():
    r = postuler(client_avec_offre(), cv=("cv.docx", b"PK contenu"))
    assert r.status_code == 422


def test_faux_pdf_retourne_422():
    r = postuler(client_avec_offre(), lettre=("lettre.pdf", b"pas un pdf"))
    assert r.status_code == 422


def test_fichier_de_plus_de_5_mo_retourne_422():
    gros = b"%PDF" + b"0" * (5 * 1024 * 1024)
    assert postuler(client_avec_offre(), cv=("cv.pdf", gros)).status_code == 422


def test_double_candidature_retourne_409():
    client = client_avec_offre()
    assert postuler(client).status_code == 201
    assert postuler(client).status_code == 409


def test_offre_inexistante_retourne_404():
    assert postuler(client_avec_offre(), offre_id=99).status_code == 404


# --- Intégration avec UC3 : la candidature déposée peut être traitée ---
def test_candidature_deposee_suit_le_cycle_uc3():
    client = client_avec_offre()
    cid = postuler(client).json()["id"]
    assert client.post(f"/candidatures/{cid}/consulter").json()["statut"] == "EN_COURS"
    assert client.post(f"/candidatures/{cid}/accepter").json()["statut"] == "ACCEPTEE"

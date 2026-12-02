from app.models import Candidature, Offre, Statut


class CandidatureIntrouvable(Exception):
    pass


class TransitionInvalide(Exception):
    pass


class OffreIntrouvable(Exception):
    pass


class OffreInvalide(Exception):
    pass


class FichierInvalide(Exception):
    pass


class CandidatureDejaDeposee(Exception):
    pass


TAILLE_MAX_OCTETS = 5 * 1024 * 1024  # ET7 : 5 Mo maximum


def valider_pdf(nom: str, contenu: bytes) -> None:
    """ET7 : PDF uniquement, 5 Mo maximum."""
    if not nom.lower().endswith(".pdf") or not contenu.startswith(b"%PDF"):
        raise FichierInvalide(f"{nom or 'fichier'} : seul le format PDF est accepté")
    if len(contenu) > TAILLE_MAX_OCTETS:
        raise FichierInvalide(f"{nom} : taille maximale de 5 Mo dépassée")


class OffreService:
    """UC1 : publier une offre ; liste des offres pour l'étudiant."""

    def __init__(self, repo):
        self.repo = repo

    def publier(self, titre: str, description: str, duree_mois: int = 2,
                competences: str = "") -> Offre:
        if not titre.strip() or not description.strip():
            raise OffreInvalide("Le titre et la description sont obligatoires")
        if duree_mois < 1:
            raise OffreInvalide("La durée doit être d'au moins 1 mois")
        offre = Offre(self.repo.prochain_id(), titre.strip(), description.strip(),
                      duree_mois, competences.strip())
        self.repo.ajouter(offre)
        return offre

    def lister(self) -> list[Offre]:
        return self.repo.lister()


class CandidatureService:
    def __init__(self, repo, notification, offres=None):
        self.repo = repo
        self.notification = notification
        self.offres = offres

    def postuler(self, etudiant_email: str, offre_id: int,
                 cv: tuple[str, bytes], lettre: tuple[str, bytes]) -> Candidature:
        """UC2 : crée une candidature DEPOSEE (404 offre, 422 fichier, 409 doublon)."""
        if self.offres is None or self.offres.trouver(offre_id) is None:
            raise OffreIntrouvable(f"Offre {offre_id} introuvable")
        valider_pdf(*cv)
        valider_pdf(*lettre)
        if self.repo.trouver_par_etudiant_et_offre(etudiant_email, offre_id):
            raise CandidatureDejaDeposee("Vous avez déjà postulé à cette offre")
        c = Candidature(self.repo.prochain_id(), etudiant_email, offre_id,
                        cv_nom=cv[0], lettre_nom=lettre[0])
        self.repo.ajouter(c)
        return c

    def _get(self, candidature_id: int) -> Candidature:
        c = self.repo.trouver(candidature_id)
        if c is None:
            raise CandidatureIntrouvable(f"Candidature {candidature_id} introuvable")
        return c

    def consulter(self, candidature_id: int) -> Candidature:
        c = self._get(candidature_id)
        if c.statut == Statut.DEPOSEE:
            c.statut = Statut.EN_COURS
            self.repo.sauvegarder(c)
        return c

    def accepter(self, candidature_id: int) -> Candidature:
        return self._decider(candidature_id, Statut.ACCEPTEE)

    def refuser(self, candidature_id: int) -> Candidature:
        return self._decider(candidature_id, Statut.REFUSEE)

    def _decider(self, candidature_id: int, nouveau: Statut) -> Candidature:
        c = self._get(candidature_id)
        if c.statut != Statut.EN_COURS:
            raise TransitionInvalide(
                f"Impossible de passer de {c.statut.value} à {nouveau.value}"
            )
        c.statut = nouveau
        self.repo.sauvegarder(c)
        self.notification.notifier(
            c.etudiant_email,
            f"Votre candidature à l'offre {c.offre_id} est {nouveau.value}.",
        )
        return c
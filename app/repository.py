from typing import Optional
from app.models import Candidature, Offre


class CandidatureRepository:
    """Accès aux données (en mémoire pour l'instant)."""

    def __init__(self):
        self._data: dict[int, Candidature] = {}

    def ajouter(self, candidature: Candidature) -> None:
        self._data[candidature.id] = candidature

    def trouver(self, candidature_id: int) -> Optional[Candidature]:
        return self._data.get(candidature_id)

    def sauvegarder(self, candidature: Candidature) -> None:
        self._data[candidature.id] = candidature

    def prochain_id(self) -> int:
        return max(self._data, default=0) + 1

    def trouver_par_etudiant_et_offre(self, email: str, offre_id: int) -> Optional[Candidature]:
        for c in self._data.values():
            if c.etudiant_email == email and c.offre_id == offre_id:
                return c
        return None


class OffreRepository:
    """Accès aux offres (en mémoire pour l'instant)."""

    def __init__(self):
        self._data: dict[int, Offre] = {}

    def ajouter(self, offre: Offre) -> None:
        self._data[offre.id] = offre

    def trouver(self, offre_id: int) -> Optional[Offre]:
        return self._data.get(offre_id)

    def lister(self) -> list[Offre]:
        return list(self._data.values())

    def prochain_id(self) -> int:
        return max(self._data, default=0) + 1

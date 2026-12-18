from typing import Self

from algo_genetique.codage import Codage
from algo_genetique.coordonnee import Coordonnee
from algo_genetique.fenetre import Fenetre


class Individu:
    def __init__(self, coordonnees: list[Coordonnee]) -> None:
        self.coordonnees = coordonnees
        self.performance : float | None = None

    @classmethod
    def uniforme(cls, codage : Codage, fenetres: list[Fenetre]) -> Self:
        return cls([Coordonnee.uniforme(codage, f) for f in fenetres])

    def __str__(self) -> str:
        res = ""
        for (i,coor) in enumerate(self.coordonnees):
            res += f"x_ {i} = {coor.valeur} "
        return res

from typing import Self

from algo_genetique.codage import Codage
from algo_genetique.evaluation import Evaluation
from algo_genetique.fenetre import Fenetre
from algo_genetique.individu import Individu


class Population:
    def __init__(
        self, taille: int, fenetres: list[Fenetre], individus: list[Individu]
    ) -> None:
        self.taille = taille
        self.fenetres = fenetres
        self.individus = individus

    @classmethod
    def uniforme(cls, taille : int, codage: Codage, fenetres: list[Fenetre]) -> Self:
        return cls(
            taille,
            fenetres,
            [Individu.uniforme(codage, fenetres) for _ in range(taille)],
        )

    def best(self, evaluation: Evaluation) -> Individu:
        return min(self.individus, key=evaluation)

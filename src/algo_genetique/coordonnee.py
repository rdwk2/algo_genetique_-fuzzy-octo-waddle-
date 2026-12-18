from random import uniform
from typing import Self

from algo_genetique.chromosome import Chromosome
from algo_genetique.codage import Codage
from algo_genetique.fenetre import Fenetre


class Coordonnee:
    def __init__(self, valeur: float, chromosome: Chromosome, fenetre: Fenetre) -> None:
        self.valeur = valeur
        self.fenetre = fenetre
        self.chromosome = chromosome

    @classmethod
    def uniforme(cls, codage: Codage, fenetre: Fenetre) -> Self:
        valeur = uniform(fenetre.borne_min, fenetre.borne_max)
        return cls(valeur, codage.code(valeur), fenetre)

    @classmethod
    def from_chromosome(
        cls, codage: Codage, chromosome: Chromosome, fenetre: Fenetre
    ) -> Self:
        valeur = codage.decode(chromosome)
        if not (fenetre.borne_min <= valeur <= fenetre.borne_max):
            valeur = (
                fenetre.borne_min if valeur < fenetre.borne_min else fenetre.borne_max
            )

        return cls(valeur, codage.code(valeur), fenetre)

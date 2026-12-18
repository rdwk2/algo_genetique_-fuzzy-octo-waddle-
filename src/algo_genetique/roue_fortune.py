import random

from algo_genetique.individu import Individu
from algo_genetique.selection import Selection


class RoueFortune(Selection):
    def select(
        self,
        parent: tuple[Individu, Individu],
        child: tuple[Individu, Individu],
    ) -> tuple[Individu, Individu]:
        individus = list(parent + child)
        individu1, individu2 = random.sample(individus, k=2)
        return individu1, individu2

import math

from algo_genetique.evaluation import Evaluation
from algo_genetique.fenetre import Fenetre
from algo_genetique.individu import Individu


class Schwefel(Evaluation):
    def __init__(self, dimension: int = 2) -> None:
        super().__init__([Fenetre(-500, 500) for _ in range(dimension)])

    def eval(self, ind: Individu) -> float:
        s = 0.0
        for coor in ind.coordonnees:
            s += -coor.valeur * math.sin(math.sqrt(abs(coor.valeur)))
        return s

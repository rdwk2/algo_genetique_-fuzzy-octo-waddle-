from algo_genetique.evaluation import Evaluation
from algo_genetique.fenetre import Fenetre
from algo_genetique.individu import Individu


class Sphere(Evaluation):
    def __init__(self, dimension: int = 2) -> None:
        super().__init__([Fenetre(-500, 500) for _ in range(dimension)])

    def eval(self, ind: Individu) -> float:
        s = 0.0
        for c in ind.coordonnees:
            s += c.valeur**2
        return s

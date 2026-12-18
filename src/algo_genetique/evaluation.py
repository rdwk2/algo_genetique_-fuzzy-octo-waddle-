from abc import ABC, abstractmethod

from algo_genetique.fenetre import Fenetre
from algo_genetique.individu import Individu


class Evaluation(ABC):
    def __init__(self, fenetres: list[Fenetre]) -> None:
        self.fenetres = fenetres

    @abstractmethod
    def eval(self, ind: Individu) -> float: ...

    def cache_eval(self, ind: Individu) -> float:
        if ind.performance is None:
            ind.performance = self.eval(ind)
        return ind.performance

    def __call__(self, ind: Individu) -> float:
        return self.cache_eval(ind)

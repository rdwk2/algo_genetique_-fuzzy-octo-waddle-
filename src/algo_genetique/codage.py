from abc import ABC, abstractmethod

from algo_genetique.chromosome import Chromosome


class Codage(ABC):
    @abstractmethod
    def code(self, valeur: float) -> Chromosome: ...

    @abstractmethod
    def decode(self, chromosome: Chromosome) -> float: ...

from abc import ABC, abstractmethod

from algo_genetique.individu import Individu

# faire un coupe de signe + mantisse + exposant en 3 partie choisit aleatoirement et selectionner
#  père   mère
# p1p2p3 m1m2m3
#   child1 child
# p1m2p3 m1p2m3


class Crossover(ABC):
    @abstractmethod
    def do_crossover(
        self, ind1: Individu, ind2: Individu
    ) -> tuple[Individu, Individu]: ...

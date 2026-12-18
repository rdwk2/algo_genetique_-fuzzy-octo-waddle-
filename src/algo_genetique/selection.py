from abc import ABC, abstractmethod

from algo_genetique.individu import Individu


class Selection(ABC):
    @abstractmethod
    def select(
        self,
        parent: tuple[Individu, Individu],
        child: tuple[Individu, Individu],
    ) -> tuple[Individu, Individu]: ...

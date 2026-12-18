import random
from collections.abc import Callable

from algo_genetique.codage import Codage
from algo_genetique.crossover import Crossover
from algo_genetique.evaluation import Evaluation
from algo_genetique.individu import Individu
from algo_genetique.population import Population
from algo_genetique.selection import Selection


class AlgoGenetique:
    def __init__(
        self,
        evaluation: Evaluation,
        crossover: Crossover,
        selection: Selection,
        codage: Codage,
    ) -> None:
        self.evaluation = evaluation
        self.crossover = crossover
        self.selection = selection
        self.codage = codage

    def minimiser(
        self,
        taille: int,
        max_iter: int = 100,
        callback: Callable[[int, Individu, Population], None] | None = None,
    ) -> tuple[Individu, float]:

        pop = Population.uniforme(taille, self.codage, self.evaluation.fenetres)

        meilleur = pop.best(self.evaluation)
        if callback is not None: callback(0, meilleur, pop)

        for i in range(max_iter):
            idx1, idx2 = random.sample(range(len(pop.individus)), 2)
            pere, mere = pop.individus[idx1], pop.individus[idx2]
            enfant1, enfant2 = self.crossover.do_crossover(pere, mere)
            new_ind1, new_ind2 = self.selection.select((pere, mere), (enfant1, enfant2))
            meilleur = min([meilleur, enfant1, enfant2], key=self.evaluation)

            if callback is not None: callback(i+1, meilleur, pop)

            pop.individus[idx1] = new_ind1
            pop.individus[idx2] = new_ind2

        return meilleur, self.evaluation(meilleur)

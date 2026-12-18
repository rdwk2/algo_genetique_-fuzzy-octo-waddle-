"""
Fichier : __main__.py
Description : Point d'entrée principal de l'application Algo génétique
"""

from algo_genetique.ag import AlgoGenetique
from algo_genetique.crossover_point import CrossoverPoint
from algo_genetique.mantisse_exposant import MantisseExposant
from algo_genetique.roue_fortune import RoueFortune
from algo_genetique.schwefel import Schwefel
from algo_genetique.sphere import Sphere


def main_carre() -> None:
    evaluation = Sphere()
    codage = MantisseExposant()
    cross = CrossoverPoint(2, codage)
    selection = RoueFortune()

    ag = AlgoGenetique(evaluation, cross, selection, codage)

    ind, v = ag.minimiser(1000, 100)
    print(f"Minimum atteint au point {ind}, avec la valeur {v}")


def main_schwefel() -> None:
    evaluation = Schwefel()
    codage = MantisseExposant()
    cross = CrossoverPoint(2, codage)
    selection = RoueFortune()

    ag = AlgoGenetique(evaluation, cross, selection, codage)

    ind, v = ag.minimiser(100_000, 8000)
    print(f"Minimum atteint au point {ind}, avec la valeur {v}")


def main() -> None:
    main_schwefel()


if __name__ == "__main__":
    main()

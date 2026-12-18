import random

from algo_genetique.chromosome import Chromosome
from algo_genetique.codage import Codage
from algo_genetique.coordonnee import Coordonnee
from algo_genetique.crossover import Crossover
from algo_genetique.individu import Individu


class CrossoverPoint(Crossover):
    def __init__(self, nb_points: int, codage: Codage) -> None:
        super().__init__()
        if nb_points < 1:
            raise ValueError("Il faut au moins un point de coupe")
        self.nb_points = nb_points
        self.codage = codage

    def decouper(self, chaine: str, points: list[int]) -> list[str]:
        morceaux = []
        debut = 0
        for fin in points + [len(chaine)]:
            morceaux.append(chaine[debut:fin])
            debut = fin
        return morceaux

    def croisement(
        self, morceaux_pere: list[str], morceaux_mere: list[str]
    ) -> tuple[list[str], list[str]]:
        # Les morceaux alternent entre les parents :
        #   enfant1 = p1 m2 p3 ...
        #   enfant2 = m1 p2 m3 ...
        enfant1 = []
        enfant2 = []
        for i, (morceau_p, morceau_m) in enumerate(
            zip(morceaux_pere, morceaux_mere, strict=True)
        ):
            if i % 2 == 0:
                enfant1.append(morceau_p)
                enfant2.append(morceau_m)
            else:
                enfant1.append(morceau_m)
                enfant2.append(morceau_p)
        return enfant1, enfant2

    def croiser_chromosomes(
        self, pere: Chromosome, mere: Chromosome
    ) -> tuple[Chromosome, Chromosome]:
        if pere.precisions != mere.precisions:
            raise ValueError(
                f"Formats différents : {pere.precisions} et {mere.precisions}"
            )

        chaine_pere = pere.en_chaine()
        chaine_mere = mere.en_chaine()

        # Mêmes points de coupe pour les deux parents
        points = sorted(random.sample(range(1, len(chaine_pere)), self.nb_points))
        enfant1, enfant2 = self.croisement(
            self.decouper(chaine_pere, points),
            self.decouper(chaine_mere, points),
        )

        return (
            Chromosome.depuis_chaine(pere.precisions, "".join(enfant1)),
            Chromosome.depuis_chaine(pere.precisions, "".join(enfant2)),
        )

    def do_crossover(
        self, ind1: Individu, ind2: Individu
    ) -> tuple[Individu, Individu]:
        if len(ind1.coordonnees) != len(ind2.coordonnees):
            raise ValueError(
                "Les deux individus n'ont pas le même nombre de coordonnées"
            )

        coor_enfant1 = []
        coor_enfant2 = []
        for coor_p, coor_m in zip(ind1.coordonnees, ind2.coordonnees):
            chrom1, chrom2 = self.croiser_chromosomes(
                coor_p.chromosome, coor_m.chromosome
            )
            coor_enfant1.append(
                Coordonnee.from_chromosome(self.codage, chrom1, coor_p.fenetre)
            )
            coor_enfant2.append(
                Coordonnee.from_chromosome(self.codage, chrom2, coor_p.fenetre)
            )

        return Individu(coor_enfant1), Individu(coor_enfant2)

import math

from algo_genetique.chromosome import Chromosome
from algo_genetique.codage import Codage


class MantisseExposant(Codage):
    PRECISIONS = (1, 32,1, 8)
    def code(self, valeur: float) -> Chromosome:
        signe = "1" if valeur < 0 else "0"
        valeur = abs(valeur)
        str_valeur = f"{valeur:.8e}"
        left,right = str_valeur.split("e")
        exp_val = int(right)
        signe_exp = "1" if exp_val < 0 else "0"
        mantisse_left,mantisse_right = left.split(".")
        mant_val = int(mantisse_left + mantisse_right)

        exposant = bin(abs(exp_val))[2:].zfill(8)
        mantisse = bin(mant_val)[2:].zfill(32)

        return Chromosome(list(self.PRECISIONS), [signe, mantisse, signe_exp,exposant])

    def decode(self, chromosome: Chromosome) -> float:
        if chromosome.precisions != list(self.PRECISIONS):
            raise ValueError(
                f"Format {chromosome.precisions} reçu, {self.PRECISIONS} attendu"
            )

        signe_bit, mantisse_bits, signe_exp_bit, exposant_bits = chromosome.genes
        signe = -1.0 if signe_bit == "1" else 1.0
        mantisse = int(mantisse_bits, 2)
        exposant = int(exposant_bits, 2)

        if mantisse == 0:
            return 0.0

        exp_signe = -exposant if signe_exp_bit == "1" else exposant
        nb_chiffres = len(str(mantisse))
        return signe * mantisse * (10.0 ** (exp_signe - (nb_chiffres - 1)))

    # def code(self, valeur: float) -> Chromosome:

    #     signe = "1" if valeur < 0 else "0"
    #     valeur = abs(valeur)
    #     str_valeur = f"{valeur:.15f}".rstrip("0")
    #     left, right = str_valeur.split(".")
    #     mantisse = bin(int(left + right))[2:]
    #     exposant = bin(len(right))[2:]

    #     if len(mantisse) < 59:
    #         mantisse = "0" * (59 - len(mantisse)) + mantisse
    #     if len(exposant) < 4:
    #         exposant = "0" * (4 - len(exposant)) + exposant

    #     return Chromosome(list(self.PRECISIONS), [signe, mantisse, exposant])

    # def decode(self, chromosome: Chromosome) -> float:
    #     if chromosome.precisions != list(self.PRECISIONS):
    #                 raise ValueError(
    #                     f"Format {chromosome.precisions} reçu, {self.PRECISIONS} attendu"
    #                 )


    #     signe = -1.0 if  chromosome.genes[0] == "1" else 1.0
    #     mantisse = int(chromosome.genes[1], 2)
    #     exposant = int(chromosome.genes[2], 2)
    #     value = signe *  mantisse * 10.0 ** (-exposant)
    #     return value


if __name__ == "__main__":
    m = MantisseExposant()
    values = [3.14, -7.5, 1e-05, 0.0, 2.0, 0.0012345678912345677]
    for v in values:
        print(v)
        ch = m.code(v)
        print(ch)
        c1 = m.decode(ch)
        print(c1, math.isclose(v,c1))

from typing import Self


class Chromosome:
    def __init__(self, precisions: list[int], genes: list[str]) -> None:
        if len(genes) != len(precisions):
            raise ValueError(
                f"{len(genes)} gènes pour {len(precisions)} précisions"
            )

        for i, (precision, gene) in enumerate(zip(precisions, genes)):
            if len(gene) != precision:
                raise ValueError(
                    f"Le gène {i} fait {len(gene)} bits au lieu de {precision}"
                )

        self.precisions: list[int] = precisions
        self.genes: list[str] = genes

    def en_chaine(self) -> str:
        """Tous les gènes collés en une seule chaîne de bits."""
        return "".join(self.genes)

    @classmethod
    def depuis_chaine(cls, precisions: list[int], chaine: str) -> Self:
        """Redécoupe une chaîne de bits en gènes, selon les précisions."""
        if len(chaine) != sum(precisions):
            raise ValueError(
                f"La chaîne fait {len(chaine)} bits au lieu de {sum(precisions)}"
            )

        genes = []
        debut = 0
        for precision in precisions:
            genes.append(chaine[debut : debut + precision])
            debut += precision

        return cls(list(precisions), genes)

    def __str__(self) -> str:
        res = ""
        for precision, gene in zip(self.precisions, self.genes):
            res += f"(precision = {precision}, gene = {gene}) "
        return res

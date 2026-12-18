# Algorithme génétique

TP1 M2 MMAA, INFO901 : minimiser une fonction de ℝⁿ dans ℝ avec un algorithme génétique.

Chaque individu est un point de ℝⁿ. Chaque coordonnée est codée en binaire au format mantisse/exposant. Les individus se croisent pour produire des enfants, et la population se rapproche peu à peu du minimum de la fonction.

Les consignes pour le travail de groupe sont dans [TACHES.md](TACHES.md).

---

## Prérequis

- **Python 3.12 ou plus récent.** Vérifie avec `python --version` (sous Linux ou macOS : `python3 --version`).
- **Git.**

## Installation

### Windows (PowerShell)

```powershell
git clone https://github.com/rdwk2/algo_genetique_-fuzzy-octo-waddle-.git
cd algo_genetique_-fuzzy-octo-waddle-
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

### Linux et macOS

```bash
git clone https://github.com/rdwk2/algo_genetique_-fuzzy-octo-waddle-.git
cd algo_genetique_-fuzzy-octo-waddle-
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Ce que font ces commandes :
- `python -m venv .venv` crée un environnement virtuel : un dossier `.venv` qui contient un Python propre au projet.
- L'activation le met en service dans le terminal. `(.venv)` apparaît alors au début de la ligne. **Il faut l'activer à chaque nouveau terminal.**
- `pip install -e ".[dev]"` installe le projet et ses outils de développement (mypy, pytest, ruff). Le `-e` (mode *editable*) fait que tes modifications du code sont prises en compte tout de suite, sans réinstaller.

## Lancer l'application

```bash
algo_genetique                              # exemple en console
streamlit run src/algo_genetique/app.py     # interface graphique (une fois la tâche 3 faite)
```

`python -m algo_genetique` fait la même chose que `algo_genetique`.

## Vérifier son code avant de le pousser

```bash
ruff format          # met en forme le code (PEP 8), modifie les fichiers
ruff check           # signale les problèmes de style et de nommage
mypy                 # vérifie les types (mode strict)
pytest               # lance les tests
```

Les quatre commandes doivent passer sans erreur avant chaque pull request.

---

## Comment marche l'algorithme

La boucle suit celle vue en cours :

1. **Population initiale** : `taille` individus tirés au hasard, chaque coordonnée dans sa fenêtre [min, max].
2. **Choix du père et de la mère** : deux individus différents, tirés au hasard.
3. **Crossover** : les chromosomes des parents sont coupés aux mêmes points (2 par défaut), et les morceaux alternent pour donner deux enfants.
4. **Évaluation** des enfants.
5. **Sélection** : on garde 2 individus parmi les 4 (père, mère, deux enfants). Ils reprennent la place du père et de la mère dans la population.
6. **Mémoire du meilleur** : on garde le meilleur individu rencontré depuis le début.

Les étapes 2 à 6 se répètent `max_iter` fois. Chaque itération ne change que 2 individus, donc il faut beaucoup d'itérations (plusieurs milliers).

### Le codage d'une coordonnée

Chaque coordonnée est un chromosome de 4 gènes binaires, `[1, 32, 1, 8]` bits :

| Gène | Taille | Contenu |
|---|---|---|
| Signe | 1 bit | `0` = positif, `1` = négatif |
| Mantisse | 32 bits | 9 chiffres significatifs |
| Signe de l'exposant | 1 bit | `0` = positif, `1` = négatif |
| Exposant | 8 bits | puissance de 10, de 0 à 255 |

Exemple : 2532,58 = +2,53258000 × 10³, ce qui donne la mantisse 253 258 000 et l'exposant +3.

Ce format représente des valeurs de 10⁻²⁵⁵ à 10²⁵⁵, avec une précision relative d'environ 5 × 10⁻⁹. Après un crossover, la valeur décodée est ramenée dans sa fenêtre si elle en sort.

---

## Organisation du code

Tout le code est dans `src/algo_genetique/`.

| Fichier | Rôle |
|---|---|
| `ag.py` | `AlgoGenetique` : la boucle principale (`minimiser`) |
| `population.py` | `Population` : création aléatoire, recherche du meilleur |
| `individu.py` | `Individu` : une liste de coordonnées, et sa performance gardée en cache |
| `coordonnee.py` | `Coordonnee` : une valeur réelle, son chromosome et sa fenêtre |
| `fenetre.py` | `Fenetre` : les bornes min et max d'une coordonnée |
| `chromosome.py` | `Chromosome` : les gènes binaires et leurs tailles, avec vérification des longueurs |
| `codage.py` | `Codage` : interface (`code`, `decode`) |
| `mantisse_exposant.py` | `MantisseExposant` : le codage décrit plus haut |
| `crossover.py`, `crossover_point.py` | `Crossover` : interface. `CrossoverPoint` : crossover à N points |
| `selection.py`, `roue_fortune.py` | `Selection` : interface (garder 2 individus parmi 4). `RoueFortune` : tire les 2 au hasard |
| `evaluation.py` | `Evaluation` : interface des fonctions à minimiser, avec leurs fenêtres et le cache |
| `schwefel.py`, `sphere.py`, … | Les fonctions à minimiser |
| `__main__.py` | La commande `algo_genetique` |

Les classes `Codage`, `Crossover`, `Selection` et `Evaluation` sont des interfaces. Pour ajouter un nouveau codage, un nouveau crossover ou une nouvelle fonction, on crée une classe qui en hérite, sans toucher au reste du code.

## Diagramme de classes

*À compléter (tâche 1 de [TACHES.md](TACHES.md)).*

---

## Règles communes

- **Une branche par tâche**, puis une pull request relue par Mathis avant d'être fusionnée.
- **`ruff format`, `ruff check`, `mypy` et `pytest` passent** avant chaque pull request.
- **Noms en français, sans accents** : `Coordonnee`, `minimiser`, `meilleur`. Les commentaires, les docstrings et les messages d'erreur sont aussi en français.
- **Conventions PEP 8** : `NomDeClasse`, `nom_de_fonction`, `NOM_DE_CONSTANTE`. `ruff check` les vérifie.
- **Tout est typé** : mypy est en mode strict, une fonction sans annotations est refusée.
- **Toute nouvelle fonction d'évaluation a un test** qui vérifie son minimum connu.

## Problèmes fréquents

- **« l'exécution de scripts est désactivée sur ce système »** en activant `.venv` sous Windows : lance une fois `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, puis réessaie.
- **`algo_genetique`, `mypy` ou `streamlit` introuvable** : l'environnement virtuel n'est pas activé dans ce terminal (pas de `(.venv)` au début de la ligne).
- **Une nouvelle dépendance ou commande n'est pas prise en compte** : après une modification de `pyproject.toml`, relance `pip install -e ".[dev]"`. Pour une simple modification du code, ce n'est pas nécessaire.
- **mypy signale `Source file found twice under different module names`** : un import commence par `src.`. Écris `from algo_genetique.xxx import ...`, jamais `from src.algo_genetique...`.

## Licence

MIT, voir [LICENSE](LICENSE).

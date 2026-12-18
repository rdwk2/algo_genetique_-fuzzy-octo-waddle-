# Tâches du projet

Le backend (l'algorithme génétique) est fait. Ce fichier répartit la suite du travail : documentation, nouvelles fonctions d'évaluation, interface Streamlit, comparaisons pour le rapport et intégration continue.

Avant de commencer, lis le [README](README.md) : installation, fonctionnement de l'algorithme, organisation du code et règles communes.

## Suivi

| Tâche | Responsable | Branche | État |
|---|---|---|---|
| P1 à P3. Prérequis backend | Mathis | | |
| 1. Lire et documenter le code | | | |
| 2. Nouvelles fonctions d'évaluation et tests | | | |
| 3a. Streamlit : page, paramètres, convergence, écart type | | | |
| 3b. Streamlit : carte 2D et générations | | | |
| 4. Comparaisons pour le rapport | | | |
| 5. Intégration continue (GitHub Actions) | | | |

**Ordre** : les prérequis P1 à P3 d'abord. La tâche 1 peut démarrer tout de suite. Les tâches 2 à 5 démarrent une fois les prérequis fusionnés.

## Comment travailler

1. Récupère la dernière version : `git checkout main` puis `git pull`.
2. Crée ta branche : `git checkout -b tache-2-rastrigin` (un nom court qui dit ce que tu fais).
3. Code, puis vérifie : `ruff format`, `ruff check`, `mypy`, `pytest`.
4. Commite et pousse : `git push -u origin tache-2-rastrigin`.
5. Ouvre une pull request sur GitHub. Mathis la relit avant de la fusionner.

Fais des pull requests petites et fréquentes plutôt qu'une énorme à la fin : elles sont plus faciles à relire et donnent moins de conflits.

---

## P1 à P3. Prérequis backend (Mathis)

Ces trois changements touchent le cœur du code, et les autres tâches en dépendent.

### P1. Un callback dans `minimiser`

Il permet à l'interface de suivre l'algorithme pendant qu'il tourne.

```python
from collections.abc import Callable

def minimiser(
    self,
    taille: int,
    max_iter: int = 10_000,
    callback: Callable[[int, Individu, Population], None] | None = None,
) -> tuple[Individu, float]:
```

- **Appel** : une fois avant la boucle (itération 0), puis à chaque itération, après la mise à jour du meilleur.
- **Docstring** : préciser que le callback lit la population mais ne doit pas la modifier.

### P2. Les fonctions d'évaluation calculent sur une liste de nombres

Aujourd'hui, `eval` reçoit un `Individu`. Pour dessiner la carte d'une fonction (tâche 3b), il faut la calculer en des milliers de points de grille qui ne sont pas des individus. On sépare donc le calcul pur, sur une liste de nombres, de l'adaptation à un `Individu` :

```python
class Evaluation(ABC):
    @abstractmethod
    def f(self, valeurs: list[float]) -> float: ...

    def eval(self, ind: Individu) -> float:
        return self.f([c.valeur for c in ind.coordonnees])
```

Le cache (`cache_eval`) ne change pas. Ça simplifie aussi les tâches 2 et 3b : une nouvelle fonction n'a qu'à implémenter `f`, et un test s'écrit `Rastrigin(2).f([0.0, 0.0])`.

### P3. Dépendances et dossier de tests

Dans `pyproject.toml` :

```toml
[project]
dependencies = ["streamlit>=1.40", "matplotlib>=3.8", "numpy>=1.26"]

[project.optional-dependencies]
dev = ["mypy>=1.10", "pytest>=8", "ruff>=0.6"]

[tool.mypy]
files = ["src", "tests"]

[tool.ruff.lint]
extend-select = ["N"]
```

La dernière section active les règles de nommage PEP 8 dans `ruff check`, qui ne les vérifie pas par défaut.

Crée ensuite un dossier `tests/` avec un premier test qui sert d'exemple (voir la tâche 2). Préviens le groupe de relancer `pip install -e ".[dev]"` une fois que c'est fusionné.

Streamlit, matplotlib et numpy fournissent leurs annotations de types : ils passent mypy en mode strict sans configuration en plus.

---

## 1. Lire et documenter le code

**But** : que tout le groupe comprenne le backend, et que le code soit documenté.

- **Répartissez-vous les fichiers** de `src/algo_genetique/` (voir le tableau du README).
- **Pour chaque fichier, écris les docstrings** :
  - une phrase qui dit à quoi sert chaque classe ;
  - pour chaque méthode publique, ce qu'elle fait, ses paramètres, ce qu'elle renvoie, et les erreurs qu'elle peut lever.
- **Fais le diagramme de classes** dans le README, section « Diagramme de classes », en [Mermaid](https://mermaid.js.org/syntax/classDiagram.html). GitHub l'affiche directement comme un schéma. Partez du diagramme dessiné en cours. `pyreverse` (fourni avec pylint) peut générer un premier jet.
- **Note tes questions sur le code** et pose-les à Mathis : si quelque chose est difficile à comprendre, c'est souvent que le code ou la doc peut être amélioré.

**Terminé quand** : chaque classe et chaque méthode publique a une docstring, et le diagramme s'affiche correctement sur GitHub.

---

## 2. Nouvelles fonctions d'évaluation et tests

**But** : pouvoir tester l'algorithme sur des fonctions variées, faciles ou difficiles.

Pour chaque fonction :
1. **Un fichier par fonction**, par exemple `src/algo_genetique/rastrigin.py`, avec une classe qui hérite d'`Evaluation`.
2. **Le constructeur crée les fenêtres.**
   - Pour une fonction à n dimensions, il reçoit `dimension: int = 2`, comme `Schwefel`.
   - Pour une fonction en 2D seulement, il ne reçoit pas de dimension, et `f` lève une `ValueError` si `valeurs` n'a pas 2 éléments.
3. **`f(valeurs)` calcule la formule.**
4. **Un test dans `tests/`** vérifie que `f` vaut le minimum connu au point connu, et que le nombre de fenêtres est le bon.

Exemple de test :

```python
import pytest

from algo_genetique.himmelblau import Himmelblau


def test_minimum_himmelblau() -> None:
    assert Himmelblau().f([3.0, 2.0]) == pytest.approx(0.0, abs=1e-9)


def test_fenetres_himmelblau() -> None:
    assert len(Himmelblau().fenetres) == 2
```

### Fonctions à ajouter

Répartissez-vous la liste. Toutes les valeurs ont été vérifiées par calcul.

| Fonction | Dimension | Fenêtre | Minimum | Atteint en |
|---|---|---|---|---|
| Schwefel *(déjà faite)* | n | [−500, 500] | −418,9829 × n | (420,9687 ; … ; 420,9687) |
| Sphère *(déjà faite)* | n | libre (aujourd'hui [−500, 500]) | 0 | (0 ; … ; 0) |
| Rastrigin | n | [−5,12 ; 5,12] | 0 | (0 ; … ; 0) |
| Rosenbrock | n ≥ 2 | non bornée, prendre par ex. [−5, 5] | 0 | (1 ; … ; 1) |
| Styblinski-Tang | n | [−5, 5] | ≈ −39,16617 × n | (−2,903534 ; … ; −2,903534) |
| Ackley | 2 | [−5, 5] | 0 | (0 ; 0) |
| Himmelblau | 2 | [−5, 5] | 0 | 4 points : (3 ; 2), (−2,805118 ; 3,131312), (−3,779310 ; −3,283186), (3,584428 ; −1,848126) |
| Six-Hump Camel | 2 | x ∈ [−3, 3], y ∈ [−2, 2] | ≈ −1,031628 | 2 points : (0,0898 ; −0,7126), (−0,0898 ; 0,7126) |
| Three-Hump Camel | 2 | [−5, 5] | 0 | (0 ; 0) |
| Booth | 2 | [−10, 10] | 0 | (1 ; 3) |
| Beale | 2 | [−4,5 ; 4,5] | 0 | (3 ; 0,5) |
| Easom | 2 | [−100, 100] | −1 | (π ; π) |
| Lévi N.13 | 2 | [−10, 10] | 0 | (1 ; 1) |

Formules, en syntaxe Python. `v` est la liste des valeurs et `n = len(v)`. En 2D, `x, y = v`. `cos`, `sin`, `exp`, `sqrt`, `pi` et `e` viennent du module `math`.

- **Rastrigin** : `10 * n + sum(x**2 - 10 * cos(2 * pi * x) for x in v)`
- **Rosenbrock** : `sum(100 * (v[i + 1] - v[i]**2)**2 + (1 - v[i])**2 for i in range(n - 1))`
- **Styblinski-Tang** : `sum(x**4 - 16 * x**2 + 5 * x for x in v) / 2`
- **Ackley** : `-20 * exp(-0.2 * sqrt(0.5 * (x**2 + y**2))) - exp(0.5 * (cos(2 * pi * x) + cos(2 * pi * y))) + e + 20`
- **Himmelblau** : `(x**2 + y - 11)**2 + (x + y**2 - 7)**2`
- **Six-Hump Camel** : `(4 - 2.1 * x**2 + x**4 / 3) * x**2 + x * y + (-4 + 4 * y**2) * y**2`
- **Three-Hump Camel** : `2 * x**2 - 1.05 * x**4 + x**6 / 6 + x * y + y**2`
- **Booth** : `(x + 2 * y - 7)**2 + (2 * x + y - 5)**2`
- **Beale** : `(1.5 - x + x * y)**2 + (2.25 - x + x * y**2)**2 + (2.625 - x + x * y**3)**2`
- **Easom** : `-cos(x) * cos(y) * exp(-((x - pi)**2 + (y - pi)**2))`
- **Lévi N.13** : `sin(3 * pi * x)**2 + (x - 1)**2 * (1 + sin(3 * pi * y)**2) + (y - 1)**2 * (1 + sin(2 * pi * y)**2)`

Pour les points donnés avec 4 à 6 décimales (Himmelblau, Six-Hump Camel, Styblinski-Tang, Schwefel), le test doit tolérer un petit écart. Utilise `pytest.approx(..., abs=1e-3)`.

Easom est un cas intéressant pour le rapport : son minimum est un pic très étroit au milieu d'un plateau presque plat, donc l'algorithme a beaucoup de mal à le trouver.

Sources : [Wikipédia, *Test functions for optimization*](https://en.wikipedia.org/wiki/Test_functions_for_optimization) et, pour Six-Hump Camel, la [bibliothèque de l'université Simon Fraser](https://www.sfu.ca/~ssurjano/camel6.html).

**Terminé quand** : chaque fonction a son fichier et ses tests, et `mypy` et `pytest` passent.

---

## 3. Interface Streamlit

L'interface est dans `src/algo_genetique/app.py`. On la lance avec `streamlit run src/algo_genetique/app.py`.

À savoir avant de commencer :
- **Streamlit relance tout le script à chaque clic** ou changement d'un curseur. On lance donc l'algorithme seulement quand on clique sur un bouton, et on garde les résultats dans `st.session_state`. Sinon, ils disparaissent au clic suivant.
- **Les données viennent du callback de `minimiser`** (prérequis P1). Comme la population est modifiée sur place pendant l'algorithme, il faut **copier les valeurs** et non garder les objets : `[[c.valeur for c in ind.coordonnees] for ind in pop.individus]`.
- **Ne pas enregistrer à chaque itération** : il y en a des milliers. Enregistre toutes les `pas` itérations. Chaque itération ne change que 2 individus, donc `pas = taille // 2` correspond à peu près à une génération.

### 3a. Page, paramètres, convergence et écart type

- **Barre latérale** (`st.sidebar`) :
  - choix de la fonction (`st.selectbox`) ;
  - dimension (2 par défaut, imposée à 2 pour les fonctions 2D) ;
  - taille de la population et nombre d'itérations (`st.slider`) ;
  - bouton « Lancer » (`st.button`).
- **Pendant le calcul** : une barre de progression (`st.progress`) mise à jour depuis le callback.
- **Pendant le calcul, toutes les `pas` itérations**, enregistre :
  - le numéro d'itération ;
  - la valeur du meilleur individu ;
  - la moyenne et l'écart type des performances de la population (`statistics.mean`, `statistics.pstdev`). Pour obtenir la performance d'un individu, utilise `evaluation(ind)` : il passe par le cache et ne recalcule rien.
- **Affichage des résultats** :
  - des indicateurs (`st.metric`) : nombre d'itérations, taille de la population, meilleure valeur trouvée, minimum connu, écart type final ;
  - la courbe de convergence : la meilleure valeur en fonction des itérations (`st.line_chart`) ;
  - la courbe de l'écart type en fonction des itérations. Il est grand au début, quand la population est variée, puis diminue quand elle se regroupe autour d'un minimum.

### 3b. Carte 2D et générations (dimension 2 seulement)

- **La carte de la fonction** : une grille d'environ 150 × 150 points sur les fenêtres (`numpy.linspace`, `numpy.meshgrid`). La valeur en chaque point se calcule avec `evaluation.f([x, y])` (prérequis P2). Mets ce calcul en cache avec `@st.cache_data`, pour ne pas le refaire à chaque clic.
- **Le dessin** avec matplotlib :
  - `contourf` pour la fonction, avec une `colorbar` ;
  - `scatter` pour les individus de la génération choisie ;
  - un marqueur pour le meilleur individu, et un autre pour le minimum connu.
- **Un curseur « Génération »** (`st.slider`) pour parcourir les instantanés enregistrés.
- **Affichage** : `st.pyplot(fig)`, puis `plt.close(fig)`. Sans `plt.close`, les figures s'accumulent en mémoire à chaque clic.

**Terminé quand** : on peut choisir une fonction et des paramètres, lancer l'algorithme, voir la convergence et l'écart type, et en 2D suivre la population génération par génération. `mypy` doit passer sur `app.py`.

---

## 4. Comparaisons pour le rapport

**But** : mesurer ce que fait vraiment l'algorithme. Il est aléatoire, donc un seul lancement ne prouve rien.

- **Un script `src/algo_genetique/experiences.py`** (ou un onglet de l'interface) qui lance l'algorithme N fois (par ex. N = 20) sur chaque fonction. Avant chaque lancement, fixe une graine avec `random.seed(i)` pour que les résultats soient reproductibles.
- **Pour chaque fonction**, calcule la moyenne, l'écart type, le meilleur et le pire des résultats, ainsi que l'écart moyen au minimum connu.
- **Fais varier un paramètre à la fois** :
  - la taille de la population (20, 50, 100) ;
  - le nombre d'itérations ;
  - le nombre de points de coupe du crossover (1, 2, 3).
- **Sors des tableaux** (en Markdown ou en CSV) et des graphiques pour le rapport.

**Terminé quand** : le script produit les tableaux et les graphiques, et quelqu'un d'autre que toi obtient les mêmes résultats en le relançant.

---

## 5. Intégration continue (GitHub Actions)

**But** : vérifier automatiquement chaque pull request, pour que les règles tiennent même avec plusieurs personnes.

Crée `.github/workflows/ci.yml`, qui se lance à chaque `push` et à chaque `pull_request` :
1. récupère le code (`actions/checkout`) ;
2. installe Python 3.12 (`actions/setup-python`) ;
3. lance `pip install -e ".[dev]"` ;
4. lance `ruff format --check`, puis `ruff check`, `mypy` et `pytest`.

**Terminé quand** : une pull request affiche une coche verte si tout passe, et une croix rouge sinon.

---

## Bonus (si le temps le permet)

- **Une mutation** : elle n'est pas dans la boucle vue en cours, donc demandez d'abord au prof si elle est attendue. Avec les méthodes `en_chaine` et `depuis_chaine` de `Chromosome`, il suffit d'inverser quelques bits puis de reconstruire le chromosome.
- **D'autres sélections**, pour les comparer à `RoueFortune` dans la tâche 4. Par exemple, garder les 2 meilleurs parmi les 4.

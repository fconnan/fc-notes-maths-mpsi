# Norme infinie

La **norme infinie** est un outil très utilisé en MPSI, surtout en analyse (intégration, suites de fonctions,
convergence uniforme).

Voici une explication générale, puis son application spécifique à l’intégration.

---

## 1. Définition générale (norme infinie sur un ensemble)

Soit $f : X \to \mathbb{R}$ (ou $\mathbb{C}$) une fonction **bornée** sur $X$.  
On définit la **norme infinie** (ou norme de la convergence uniforme) par :

### $$ \|f\|_\infty = \sup_{x \in X} |f(x)| $$

$$ \|f\|_\infty = \sup_{x \in X} |f(x)| $$

C’est le **plus petit majorant** des valeurs absolues de $f$.

### Remarques importantes

- Si $f$ est **continue sur un intervalle fermé borné** $[a,b]$, alors le $\sup$ est en fait un $\max$ (atteint
  grâce au théorème des valeurs extrêmes).
- On note parfois $\|f\|_\infty = \max_{x\in [a,b]} |f(x)|$ dans ce cas.

### Exemple

$$ f(x) = x^2 \quad\text{sur}\quad [0,2] $$ $$ \|f\|_\infty = \max_{x\in[0,2]} |x^2| = 4 $$

---

## 2. Pourquoi « infinie » ?

Par opposition aux normes $L^p$ (que tu verras peut-être en deuxième année) : $$ \|f\|_p = \left( \int_a^b |f(x)|^p dx
\right)^{1/p} $$ Quand $p \to +\infty$, on peut montrer que $|f|_p \to |f|_\infty$.

D’où le nom : **norme $L^\infty$** = norme infinie.

---

## 3. Norme infinie dans le contexte de l’intégration

En MPSI, on l’utilise surtout pour **majorer des intégrales** et pour la **convergence uniforme** des suites de
fonctions.

TODO : voir convergence uniforme

### a) Inégalité fondamentale (majoration grossière)

Si $f$ est bornée sur $[a,b]$ : $$ \left| \int_a^b f(x) dx \right| \le \int_a^b |f(x)| dx \le (b-a) \cdot
\|f\|_\infty $$

TODO : faire un schema de ces trois choses

C’est très utile pour montrer qu’une intégrale tend vers $0$ si la longueur de l’intervalle tend vers $0$.

TODO : pourquoi ? ca peut etre différent de 0 quand l'intervalle tend vers 0 ?

### b) Exemple : continuité d’une fonction définie par une intégrale

Soit $F(x) = \int_a^x f(t) dt$ avec $f$ bornée.

TODO :

Alors : $$ |F(x) - F(y)| \le |x-y| \cdot \|f\|_\infty $$

TODO : représentation graphique

Donc $F$ est **lipschitzienne** (donc uniformément continue).

TODO : pourquoi **lipschitzienne**

---

## 4. Lien avec la convergence uniforme (important pour les suites de fonctions)

Une suite de fonctions $(f_n)$ converge **uniformément** vers $f$ sur $X$ ssi : $$ \|f_n - f\|_\infty \to 0
\quad\text{quand } n\to\infty $$

### Pour l’intégration : théorème d’interversion limite/intégrale

Si $f_n \to f$ **uniformément** sur $[a,b]$ et chaque $f_n$ est continue (ou intégrable), alors : $$ \int_a^b
f_n(x) dx \;\longrightarrow\; \int_a^b f(x) dx $$ La preuve utilise justement la majoration par la norme infinie : $$
\left| \int_a^b f_n - \int_a^b f \right| \le (b-a) \cdot \|f_n - f\|_\infty \to 0 $$

---

## 5. Piège classique en MPSI

Ne pas confondre :

- **Convergence simple** : $f_n(x) \to f(x)$ pour chaque $x$ (pas d’info sur la norme infinie).
- **Convergence uniforme** : $\|f_n - f\|_\infty \to 0$ (beaucoup plus forte).

TODO : intuition convergence simple vs uniforme

Contre-exemple classique sur $[0,1]$ : $$ f_n(x) = x^n $$

- Convergence simple vers $0$ sur $[0,1[$ et vers $1$ en $x=1$.
- $\|f_n - 0\|_\infty = 1$ → **pas** de convergence uniforme.
- On ne peut pas permuter limite et intégrale (car $\int_0^1 x^n dx = \frac{1}{n+1} \to 0$ ? Ici ça marche par hasard,
  mais ce n’est pas garanti en général).

Vrai contre-exemple pour l’interversion :

$f_n(x) = n x^n$

sur $[0,1]$ :

- $f_n(x) \to 0$ simplement mais $\int_0^1 f_n = \frac{n}{n+1} \to 1 \neq 0$.

---

## 6. Résumé pour tes révisions

| Contexte                               | Rôle de $\|f\|_\infty$              |
| -------------------------------------- | -------------------------------------- |
| Majoration d’intégrale                 | $\|\int f\| \le (b-a)\|f\|_\infty$  |
| Continuité de $x \mapsto \int_a^x f$ | Lipschitz de rapport $\|f\|_\infty$ |
| Convergence uniforme                   | Condition $\|f_n-f\|_\infty \to 0$   |
| Permutation limite/intégrale           | Suffisante (pas nécessaire)            |

---

Veux-tu que je te donne un **exercice typique de MPSI** mélangeant norme infinie, intégration et suites de fonctions ?

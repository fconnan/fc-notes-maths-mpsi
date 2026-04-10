# Principes de l'Integration

Bonjour ! Tu es en MPSI, donc tu commences tout juste à voir l’intégration de façon rigoureuse (intégrale de Riemann).
Voici une explication qui replace la notion dans ses différents aspects.

## 1. L’idée intuitive : « l’aire sous la courbe »

Graphiquement, pour une fonction $ f : [a,b] \to \mathbb{R} $ **continue positive**, l’intégrale  
$$ \int_a^b f(t)\, dt $$  
représente l’aire du domaine limité par l’axe des abscisses, la courbe et les droites verticales $ x=a $ et $ x=b $.

C’est la première vision qu’on a au lycée.

---

## 2. La définition rigoureuse (Riemann) – programme MPSI

On découpe l’intervalle $[a,b]$ en petits sous-intervalles, on approxime l’aire par des rectangles, puis on fait
tendre le pas vers 0.

Une fonction est **intégrable (au sens de Riemann)** sur $[a,b]$ si les sommes de Riemann convergent vers une même
limite indépendante du choix des points intermédiaires.

**Propriété importante :** Toute fonction continue par morceaux sur $[a,b]$ est intégrable.

---

## 3. Les deux grands théorèmes qui lient intégration et dérivation

C’est **le cœur de l’analyse** :

- **Théorème fondamental de l’analyse (partie 1)** :  
  Si $ f $ est continue sur $[a,b]$, alors la fonction  
  $$ F(x) = \int_a^x f(t)\, dt $$  
  est dérivable et $ F'(x) = f(x) $.  
  → L’intégrale « à borne variable » redonne une primitive.

- **Théorème fondamental (partie 2)** :  
  Si $ F $ est une primitive de $ f $ (continue), alors  
  $$ \int_a^b f(t)\, dt = F(b) - F(a). $$

Ainsi, **intégrer = primitiver**, quand on sait calculer explicitement une primitive.

---

## 4. L’intégrale comme « somme continue »

En physique ou en probas (plus tard), on voit l’intégrale comme une généralisation de la somme :  
$$ \sum_{k} f(x_k)\,\Delta x \;\longrightarrow\; \int f(x)\,dx. $$

Cela permet de calculer une valeur moyenne, un travail, une probabilité, une charge totale, etc.

---

## 5. Ce que tu vas apprendre en MPSI sur l’intégration

- **Propriétés** : linéarité, positivité, croissance, inégalité triangulaire, relation de Chasles.
- **Techniques** : IPP (intégration par parties), changement de variable.
- **Encadrement** : Inégalité de la moyenne, théorème de la moyenne.
- **Fonctions définies par une intégrale** : continuité, dérivabilité sous l’intégrale (théorème de Leibniz).
- **Intégrales impropres** (généralisées) : quand la borne ou la fonction n’est pas bornée.

---

## 6. Un résumé en une phrase

> **L’intégration, c’est l’opération qui mesure une aire algébrique, qui inverse la dérivation (à une constante près),
> et qui généralise la notion de somme à une infinité de termes infiniment petits.**

# Sommes de Riemann

Les sommes de Riemann sont **la porte d’entrée rigoureuse** vers l’intégration en MPSI.  
Voici une explication détaillée, adaptée à ton niveau.

---

## 1. Idée de base

On veut définir $\int_a^b f(t) dt$ pour une fonction **bornée** sur $[a,b]$.

L’idée géométrique :

- Découper $[a,b]$ en petits morceaux.
- Sur chaque petit morceau, remplacer $f$ par une valeur constante (hauteur d’un rectangle).
- Sommer les aires des rectangles.
- Faire tendre la taille des morceaux vers $0$.

---

## 2. Découpage de l’intervalle

Soit $n \ge 1$ un entier.

Une **subdivision** (ou partition) de $[a,b]$ :  
$$ a = x_0 \lt x_1 \lt x_2 \lt \dots \lt x_{n-1} \lt x_n = b $$

Le **pas** de la subdivision :  
$$ \Delta x_i = x_i - x_{i-1} $$ On ne suppose pas forcément les $\Delta x_i$ égaux (sauf cas particulier de la
subdivision régulière).

---

## 3. Choix des points intermédiaires

Dans chaque sous-intervalle $[x_{i-1}, x_i]$, on choisit **un point** $c_i$ quelconque.

Les points $c_i$ peuvent être :

- $x_{i-1}$ (borne gauche) → **somme de Riemann gauche**
- $x_i$ (borne droite) → **somme de Riemann droite**
- $\frac{x_{i-1}+x_i}{2}$ (milieu) → **somme du point milieu**
- n’importe quelle valeur (maximum, minimum, etc.)

---

## 4. Définition de la somme de Riemann

$$ S(f, \mathcal{P}, (c_i)) = \sum_{i=1}^n f(c_i) \, \Delta x_i $$

C’est l’aire **signée** (positive si $f \ge 0$, négative si $f$ devient négative).

---

## 5. Vers l’intégrale : notion de limite

On fait varier les subdivisions : on dit que **le pas** $\max_i \Delta x_i$ tend vers $0$.

Si, **quelle que soit** la suite de subdivisions avec pas tendant vers $0$ et **quel que soit** le choix des $c_i$,
la somme $S(f,\mathcal{P},(c_i))$ tend **vers la même limite** $L$, alors :

- $f$ est **intégrable (au sens de Riemann)** sur $[a,b]$
- On note : $$ \int_a^b f(t)\, dt = L $$

---

## 6. Exemple fondamental : $f(x)=x$ sur $[0,1]$

Prenons une **subdivision régulière** : $$ x_i = \frac{i}{n}, \quad \Delta x = \frac{1}{n} $$ Choisissons $c_i = x_i$
(extrémité droite).

$$ S_n = \sum_{i=1}^n f\!\left(\frac{i}{n}\right) \cdot \frac{1}{n} = \sum_{i=1}^n \frac{i}{n} \cdot \frac{1}{n} =
\frac{1}{n^2} \sum_{i=1}^n i $$ $$ \sum_{i=1}^n i = \frac{n(n+1)}{2} $$ $$ S_n = \frac{n(n+1)}{2n^2} = \frac{1 +
\frac1n}{2} $$ Quand $n\to\infty$, $S_n \to \frac12$.

On vérifie que $\int_0^1 x\, dx = \frac12$ (par primitive $\frac{x^2}{2}$).

Avec d’autres choix de $c_i$ (gauche, milieu) et d’autres subdivisions (non régulières), on trouvera aussi $\frac12$
pour une fonction continue comme $x$.

---

## 7. Pourquoi ce n’est pas toujours aussi simple

Avec des **fonctions discontinues** (ex: $f(x)=0$ si $x$ rationnel, $1$ sinon), les sommes de Riemann peuvent
prendre des valeurs différentes selon le choix des $c_i$ (car on peut choisir que des rationnels ou que des
irrationnels).  
Ces fonctions ne sont **pas intégrables au sens de Riemann**.

Les fonctions **continues par morceaux** (ton programme MPSI) le sont.

---

## 8. Lien avec la primitive (théorème fondamental)

Pour une fonction continue $f$, on **peut** calculer l’intégrale via primitive, mais les sommes de Riemann restent la
**définition**.

Exemple utile pour les suites : $$ \lim_{n\to\infty} \frac1n \sum_{k=1}^n f\!\left(\frac{k}{n}\right) = \int_0^1 f(t)\,
dt $$ (c’est le cas particulier de la subdivision régulière avec points à droite).

---

## 9. Résumé pour tes révisions

| Élément                     | Rôle                           |
| --------------------------- | ------------------------------ |
| Subdivision $\mathcal{P}$ | découpage de $[a,b]$         |
| Pas $\max \Delta x_i$     | finesse du découpage           |
| Points $c_i$              | où on évalue $f$             |
| $S(f,\mathcal{P},(c_i))$  | somme des aires des rectangles |
| Limite indépendante         | c’est l’intégrale              |

# Norme infinie

La **norme infinie** est un outil très utilisé en MPSI, surtout en analyse (intégration, suites de fonctions,
convergence uniforme).

Voici une explication générale, puis son application spécifique à l’intégration.

---

## 1. Définition générale (norme infinie sur un ensemble)

Soit $f : X \to \mathbb{R}$ (ou $\mathbb{C}$) une fonction **bornée** sur $X$.  
On définit la **norme infinie** (ou norme de la convergence uniforme) par :

### $$ \|f\|_\infty = \sup_{x \in X} |f(x)| $$

C’est le **plus petit majorant** des valeurs absolues de $f$.

### Remarques importantes

- Si $f$ est **continue sur un intervalle fermé borné** $[a,b]$, alors le $\sup$ est en fait un $\max$ (atteint
  grâce au théorème des valeurs extrêmes).
- On note parfois $\|f\|_\infty = \max_{x\in [a,b]} |f(x)|$ dans ce cas.

### Exemple :

$$ f(x) = x^2 \quad\text{sur}\quad [0,2] $$ $$ \|f\|_\infty = \max_{x\in[0,2]} |x^2| = 4 $$

---

## 2. Pourquoi « infinie » ?

Par opposition aux normes $L^p$ (que tu verras peut-être en deuxième année) : $$ \|f\|_p = \left( \int_a^b |f(x)|^p dx
\right)^{1/p} $$ Quand $p \to +\infty$, on peut montrer que $|f|_p \to |f|_\infty$.

D’où le nom : **norme $L^\infty$** = norme infinie.

### Intuition

Voir [normes-p](normes-p.md) pour voir l'intérêt de mettre à la puissance $p$ puis puissance $\frac{1}{p}$.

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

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

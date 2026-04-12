Voici une synthèse adaptée à ton niveau **MPSI** (avec un premier aperçu de ce qui t’attend en maths spé, mais rendu accessible).

---

## 1. Contexte : approximation uniforme

En analyse, on veut souvent remplacer une fonction « compliquée » (continue, par morceaux, etc.) par une fonction « simple » (polynôme, polynôme trigonométrique) avec une erreur aussi petite qu’on veut, **uniformément** sur un intervalle.

La **convergence uniforme** sur $[a,b]$ signifie :
$$
\sup_{x\in[a,b]} |f(x)-P_n(x)| \to 0
$$
quand $n\to\infty$.

---

## 2. Premier théorème : Weierstrass (version polynômes)

> **Théorème de Weierstrass (1885)**  
> Toute fonction continue $f : [a,b] \to \mathbb{R}$ peut être approchée uniformément par une suite de polynômes.

Ce théorème est fondamental car :
- Il justifie qu’on peut interpoler ou approcher n’importe quelle fonction continue par des polynômes.
- Il ne dit pas *comment* trouver ces polynômes, mais assure leur existence.

**Idée de preuve (pour la culture)** :  
On peut utiliser les **polynômes de Bernstein** :
$$
B_n(f)(x) = \sum_{k=0}^n f\left(\frac{k}{n}\right) \binom{n}{k} x^k (1-x)^{n-k}
$$
pour $[0,1]$ (on s’y ramène par changement de variable). On montre $B_n(f) \to f$ uniformément.

**Limite** : La convergence est parfois lente (beaucoup de termes nécessaires).

---

## 3. Généralisation : théorème de Stone-Weierstrass

C’est une version beaucoup plus puissante qu’on voit en maths spé, mais je te donne l’idée.

> **Stone-Weierstrass**  
> Soit $K$ un espace métrique compact (ex : $[a,b]$, mais aussi un cercle, un carré, etc.).  
> Soit $\mathcal{A}$ une sous-algèbre de $\mathcal{C}(K,\mathbb{R})$ (ensemble des fonctions continues réelles) telle que :  
> 1. $\mathcal{A}$ contient les constantes.  
> 2. $\mathcal{A}$ sépare les points (pour $x\neq y$, il existe $f\in\mathcal{A}$ avec $f(x)\neq f(y)$).  
> Alors $\mathcal{A}$ est dense dans $\mathcal{C}(K)$ pour la norme uniforme.

**En clair** :  
Dès qu’un ensemble de fonctions vérifie ces deux propriétés et est stable par combinaison linéaire et produit, on peut approcher uniformément toute fonction continue par des fonctions de $\mathcal{A}$.

**Cas particulier** :  
Prendre $\mathcal{A} = \{\text{polynômes réels}\}$ sur $[a,b]$ :  
- Contient les constantes ✅  
- Sépare les points : $x \mapsto x$ suffit ✅  
- On retrouve Weierstrass.

**Autre exemple utile en MPSI** :  
Sur $[-\pi,\pi]$ avec $\mathcal{A} = \{\text{polynômes trigonométriques}\}$ (combinaisons linéaires de $\cos(kx), \sin(kx)$) → densité des séries de Fourier pour les fonctions continues par morceaux (convergence en moyenne quadratique, pas uniforme sans conditions, nuance).

---

## 4. Ce qu’on utilise vraiment en MPSI

| Contexte | Approximation par | Théorème |
|----------|------------------|-----------|
| Fonction continue sur $[a,b]$ | Polynômes | Weierstrass |
| Fonction $2\pi$-périodique continue par morceaux | Polynômes trigonométriques | Dirichlet / Fejér (moyenne de Cesàro) → convergence uniforme si continue |
| Approximation en norme quadratique | Polynômes / polynômes trigo | Projection orthogonale dans $L^2$ |

**Attention** :  
- La convergence uniforme est plus forte que la convergence simple.  
- L’approximation par des polynômes de degré $n$ peut nécessiter $n$ très grand si la fonction est irrégulière.

---

## 5. Exemple typique de sujet MPSI

On te donne $f$ continue sur $[0,1]$, on veut montrer qu’il existe un polynôme $P$ tel que $\|f-P\|_\infty \le \varepsilon$.

On utilise :
- Weierstrass (existence théorique).
- Parfois on construit explicitement avec Bernstein ou avec l’approximation par des fonctions en escalier puis polynômes d’interpolation (mais ceux-ci peuvent diverger : phénomène de Runge).

---

## 6. À retenir pour les exercices

1. **Weierstrass** : toute fonction continue sur un segment est limite uniforme de polynômes.
2. **Stone-Weierstrass** : structure plus générale, utile pour d’autres ensembles que les polynômes.
3. **Application typique** : pour montrer qu’une forme linéaire positive sur $\mathcal{C}([a,b])$ est une intégrale par rapport à une mesure (théorème de Riesz).

---

Si tu veux, je peux te donner un exercice MPSI corrigé qui utilise le théorème de Weierstrass pour démontrer un résultat d’analyse fonctionnelle.
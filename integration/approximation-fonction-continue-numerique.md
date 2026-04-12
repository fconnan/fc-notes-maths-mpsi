Voici une synthèse adaptée à ton niveau **MPSI** (avec un premier aperçu de ce qui viendra en maths spé) sur les **théorèmes d’approximation** dans le cadre de l’analyse numérique, en particulier pour les **fonctions continues** approximées par **polynômes par morceaux (splines)**.

---

## 1. Contexte général

En MPSI, tu as vu que :

- Une fonction continue sur un segment est limite uniforme de polynômes (Weierstrass).
- L’interpolation polynomiale globale peut diverger (phénomène de Runge).
- On préfère alors **des polynômes par morceaux** (interpolation polynomiale locale).

L’analyse numérique approche une fonction \( f \) continue sur \([a,b]\) par une fonction \( \phi \) :
- simple à évaluer,
- facile à intégrer/dériver,
- avec une erreur contrôlée.

---

## 2. Approximation polynomiale par morceaux (splines)

### Définition (de base)

Soit une subdivision  
\[
a = x_0 < x_1 < \dots < x_n = b
\]
Une **spline de degré \(d\)** est une fonction \(S\) telle que :
- sur chaque intervalle \([x_{i-1}, x_i]\), \(S\) est un polynôme de degré \(\le d\),
- \(S\) est \(C^{d-1}\) sur \([a,b]\) (continuité des dérivées jusqu’à l’ordre \(d-1\)).

### Cas le plus simple : spline linéaire (polynôme de degré 1 par morceaux)
- \(d=1\) → fonction affine par morceaux, continue (mais pas dérivable aux nœuds).
- C’est la **ligne brisée** reliant \((x_i, f(x_i))\).

**Théorème d’approximation (linéaire par morceaux)**  
Si \(f \in C^2([a,b])\), alors pour la subdivision régulière de pas \(h = \frac{b-a}{n}\) :
\[
\|f - S_1\|_\infty \le \frac{h^2}{8} \|f''\|_\infty
\]
où \(\| \cdot \|_\infty\) est la norme de la convergence uniforme.

→ Cela donne **convergence uniforme** quand \(h \to 0\) (i.e. \(n\to\infty\)).

---

### Spline cubique (\(d=3\))

La plus utilisée : polynôme de degré 3 sur chaque intervalle, \(C^2\) aux nœuds.

**Théorème d’approximation (spline cubique)**  
Si \(f \in C^4([a,b])\), alors pour la spline cubique d’interpolation (\(S(x_i) = f(x_i)\)) :
\[
\|f - S_3\|_\infty \le C \, h^4 \|f^{(4)}\|_\infty
\]
avec \(C\) une constante (par exemple \(\frac{5}{384}\) pour des nœuds équidistants).

→ **Convergence d’ordre 4** : très rapide quand \(h\) diminue.

---

## 3. Théorème de base qui justifie l’approximation par polynômes par morceaux

### Théorème de Weierstrass (version constructive pour MPSI)
Toute fonction continue sur \([a,b]\) peut être approchée uniformément par des fonctions affines par morceaux (ou splines linéaires).

**Preuve en MPSI** :  
- On prend une subdivision assez fine.
- Sur chaque intervalle, on remplace \(f\) par la corde (interpolation affine).
- Par continuité uniforme de \(f\), l’erreur maximale sur chaque intervalle tend vers 0.

Ce théorème montre que **les splines linéaires suffisent** pour approcher uniformément toute fonction continue.  
Mais les splines de degré supérieur donnent une meilleure précision pour des fonctions régulières.

---

## 4. Lien avec l’analyse numérique pratique

| Méthode | Ordre de convergence | Régularité nécessaire |
|---------|----------------------|------------------------|
| Affine par morceaux | \(O(h^2)\) | \(C^2\) |
| Cubique par morceaux | \(O(h^4)\) | \(C^4\) |
| Interpolation globale (Lagrange) | instable pour grand \(n\) | \(C^\infty\) (mais pas garanti) |

**Conclusion MPSI** :  
Pour une fonction continue quelconque : on utilise les **splines linéaires** (convergence assurée).  
Pour une fonction plus régulière (physique, modélisation) : **splines cubiques** (convergence bien plus rapide).

---

## 5. Résumé pour tes révisions

- **Polynômes par morceaux** = interpoler localement plutôt que globalement.
- **Spline linéaire** : erreur en \(h^2 \|f''\|_\infty\).
- **Spline cubique** : erreur en \(h^4 \|f^{(4)}\|_\infty\).
- **Théorème fondamental** : toute fonction continue est approchable uniformément par des splines linéaires (conséquence de la continuité uniforme).

Si tu veux, je peux te détailler une démonstration simple du théorème d’approximation pour la spline linéaire (avec les accroissements finis).
Voici une description des théorèmes d’approximation dans le contexte de la **théorie des nombres**, où l’on cherche à approcher un **nombre réel** par des **rationnels**, en lien avec la **densité de ℚ dans ℝ**.

---

## 1. Densité de ℚ dans ℝ – un premier théorème d’approximation

> **Théorème (densité classique)** : ℚ est dense dans ℝ.  
Cela signifie que pour tout réel \( x \) et tout \( \varepsilon > 0 \), il existe un rationnel \( r = \frac{p}{q} \) tel que  
\[
|x - r| < \varepsilon.
\]

C’est une propriété topologique : entre deux réels distincts, il y a toujours un rationnel.  
Cependant, ce théorème ne dit rien sur la **taille du dénominateur** \( q \).

**📌 RAPPEL**
Lorsque l’on dit que « ℚ est dense dans ℝ » est une propriété topologique, on veut dire que cette affirmation ne dépend que de la structure d’espace topologique (c’est-à-dire de la notion d’ouverts ou de voisinages) et non d’autres structures comme la multiplication, l’addition ou l’ordre total.


[Structure d'espace topologique](structure-espace-topologique.md)

---

## 2. Approximation diophantienne – théorie qualitative

La théorie des nombres affine ce résultat : on veut des approximations avec un dénominateur \( q \) **pas trop grand** par rapport à la précision.

> **Théorème de Dirichlet (1842)** : Soit \( x \in \mathbb{R} \). Pour tout entier \( N \ge 1 \), il existe des entiers \( p, q \) avec \( 1 \le q \le N \) tels que  
\[
\left| x - \frac{p}{q} \right| < \frac{1}{qN}.
\]

En particulier, pour tout \( x \), il existe une infinité de rationnels \( p/q \) avec  
\[
\left| x - \frac{p}{q} \right| < \frac{1}{q^2}.
\]

Ce seuil \( 1/q^2 \) est optimal dans le sens suivant :

> **Théorème de Liouville (1844)** : Si \( x \) est algébrique de degré \( d \ge 2 \), alors il existe une constante \( c(x) > 0 \) telle que pour tout rationnel \( p/q \) (avec \( q>0 \)) :  
\[
\left| x - \frac{p}{q} \right| > \frac{c(x)}{q^d}.
\]

Ainsi, l’exposant 2 de Dirichlet ne peut pas être amélioré pour tous les irrationnels.

---

## 3. Nombres mal approchables et meilleure constante

- **Théorème de Hurwitz (1891)** : Pour tout irrationnel \( x \), il existe une infinité de \( p/q \) tels que  
\[
\left| x - \frac{p}{q} \right| < \frac{1}{\sqrt{5} \, q^2}.
\]
La constante \( \sqrt{5} \) est la meilleure possible (atteinte par le nombre d’or).

- **Théorème de Roth (1955, prix Fields)** : Si \( x \) est algébrique irrationnel, alors pour tout \( \varepsilon > 0 \), il n’existe qu’un nombre fini de \( p/q \) tels que  
\[
\left| x - \frac{p}{q} \right| < \frac{1}{q^{2+\varepsilon}}.
\]

Autrement dit, l’exposant 2 ne peut pas être dépassé (même de \( \varepsilon \)) pour les algébriques.

---

## 4. Nombres transcendants – approximation exceptionnelle

Certains nombres (comme \( \sum 10^{-n!} \), ou la constante de Liouville) ont des approximations bien meilleures que \( 1/q^2 \) : pour tout \( k \), une infinité de \( p/q \) vérifient  
\[
\left| x - \frac{p}{q} \right| < \frac{1}{q^k}.
\]
Ce sont les **nombres de Liouville**, tous transcendants.

---

## 5. Récapitulatif des énoncés fondamentaux

| Théorème | Portée | Résultat |
|----------|--------|----------|
| Densité de ℚ | tout réel \( x \) | \( \forall \varepsilon>0, \exists p/q \) avec \( |x-p/q|<\varepsilon \) |
| Dirichlet | tout réel \( x \) | une infinité de \( p/q \) avec \( |x-p/q|<1/q^2 \) |
| Liouville | algébrique degré \( d\ge2 \) | minoration \( c/q^d \) |
| Hurwitz | tout irrationnel | \( < 1/(\sqrt{5}q^2) \) (meilleure constante) |
| Roth | algébrique irrationnel | \( \forall\varepsilon>0\), fini de \( p/q \) avec \( <1/q^{2+\varepsilon} \) |

---

En résumé, la **densité de ℚ** assure qu’on peut approcher n’importe quel réel par des rationnels avec une précision arbitraire, mais les théorèmes d’approximation diophantienne quantifient **la qualité de l’approximation en fonction du dénominateur** et distinguent les nombres algébriques des transcendants.

# Principes de l'Integration

En MPSI, tu commences tout juste à voir l’intégration de façon rigoureuse (intégrale de Riemann). Voici une explication qui replace la notion dans ses différents aspects.

---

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

L’intégration, c’est l’opération qui mesure une aire algébrique, qui inverse la dérivation (à une constante près), et qui généralise la notion de somme à une infinité de termes infiniment petits.

## 7. Notions Complémentaires

- [Sommes de Riemann](./somme-riemann.md)
- [Norme infinie](./norme-infinie.md)
- [Theoremes d'approximation](./approximation.md)
- [Utilisation des differentes formules de Taylor](./taylor.md)

Et pour les exercices :

- comparaison serie-integrale

Extras

- [Norme p (MP/MP*)](./norme-infinie.md) pour voir l'intérêt de mettre à la puissance $p$ puis puissance $\frac{1}{p}$.
- [Norme p dans l'espace 2D](./puissances-2d.md)
- [Puissances en physique](./puissances-grandeurs-physiques.md) pour comprendre le passages aux puissances d'un vecteur
- [Integrations par parties](./ipp.md)

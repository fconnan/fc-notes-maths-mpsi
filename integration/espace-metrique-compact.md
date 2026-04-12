Excellente question. En MPSI, c'est un concept central du cours de topologie. Voici une explication claire et détaillée.

---

## 1. Définition d'un **espace métrique compact**

Un **espace métrique compact** est un couple \((X, d)\) où :

- \(X\) est un ensemble,
- \(d\) est une distance (métrique) sur \(X\),
- et **toute suite d'éléments de \(X\) possède une sous-suite convergente** (dans \(X\)).

C'est la définition **séquentielle** de la compacité, qui est la plus adaptée en MPSI (car les suites y sont maîtrisées).

---

## 2. Reformulation

Un espace métrique compact, c'est un espace où **on ne peut pas "fuir à l'infini"** et où **il n'y a pas de trous** :

- Pas de fuite à l'infini : c'est le caractère **borné** (dans \(\mathbb{R}^n\), compact ⟺ fermé + borné, mais en général c'est plus subtil).
- Pas de trous : toute suite a un point d'accumulation dans l'espace.

---

## 3. Exemples fondamentaux

| Exemple | Compact ? | Pourquoi ? |
|---------|------------|-------------|
| \([0,1]\) avec \(d(x,y)=\|x-y\|\) | **Oui** | Toute suite réelle bornée a une sous-suite convergente (Bolzano-Weierstrass) et la limite reste dans \([0,1]\) car fermé. |
| \(]0,1]\) (ouvert en 0) | **Non** | La suite \((1/n)\) n'a pas de sous-suite convergeant dans \(]0,1]\) (la limite 0 n'est pas dedans). |
| \(\mathbb{R}\) | **Non** | La suite \((n)\) n'a pas de sous-suite convergente (pas bornée). |
| Cercle \(\mathbb{S}^1 = \{z \in \mathbb{C}, \|z\|=1\}\) | **Oui** | Fermé + borné dans \(\mathbb{R}^2\). |
| Ensemble fini (avec n'importe quelle distance) | **Oui** | Toute suite a forcément une valeur prise une infinité de fois → sous-suite constante convergente. |
| Boule unité ouverte de \(\mathbb{R}^n\) | **Non** | Une suite qui tend vers la frontière n'a pas de limite dans l'ouvert. |

---

## 4. Propriétés essentielles (théorèmes au programme MPSI)

Soit \((X,d)\) compact :

1. **Toute fonction continue \(f : X \to \mathbb{R}\) est bornée et atteint ses bornes** (théorème des bornes atteintes).
   - Exemple : sur \([0,1]\), une fonction continue a un max et un min. Sur \(]0,1]\), non (ex : \(1/x\) non bornée).

2. **Toute fonction continue \(f : X \to Y\) avec \(Y\) métrique est uniformément continue** (théorème de Heine).
   - En MPSI, on le voit surtout pour \(X=[a,b]\).

3. **De toute couverture par des ouverts, on peut extraire une sous-couverture finie** (définition initiale de la compacité, équivalente en métrique).

4. **Un compact est toujours séparable** (il existe une suite dense), mais ce point est plus avancé.

---

## 5. Lien avec ton message précédent sur l'approximation

Pourquoi a-t-on besoin d'un **compact** dans Stone-Weierstrass ?

- Parce que la convergence uniforme sur un compact permet de contrôler globalement l'approximation.
- Et surtout : sur un compact, une fonction continue est **uniformément continue**, ce qui simplifie les preuves de densité (on peut utiliser des subdivisions régulières pour les polynômes).
- L'exemple typique : sur \([0,1]\), les polynômes approchent toute fonction continue. Sur \(\mathbb{R}\) entier, ce n'est pas vrai (un polynôme non constant tend vers l'infini à l'infini, donc ne peut pas approcher une fonction bornée comme \(\arctan\) uniformément sur \(\mathbb{R}\)).

---

## 6. Image mentale

- **Compact** = ensemble fermé, borné, sans trous, dans lequel on ne peut pas "partir à l'infini" ni "sortir de l'espace" en prenant une limite.
- Dans \(\mathbb{R}^n\) (vu en MPSI), compact **⟺** fermé + borné.
- Mais attention : dans un espace métrique général, "fermé + borné" **ne suffit pas** (exemple : la boule unité fermée d'un espace de dimension infinie n'est pas compacte).

---

## 7. Résumé pour retenir

> **Un espace métrique compact** : de toute suite, on peut extraire une sous-suite convergente **dans l'espace**.  
> Conséquence : pas de fuite à l’infini, pas de limite manquante.  
> En MPSI, tu rencontreras surtout des compacts de \(\mathbb{R}^n\) (fermés bornés) et des espaces de fonctions continues sur un compact (pour l'approximation).

Si tu veux, je peux t'expliquer pourquoi la boule unité fermée de \(\mathcal{C}([0,1])\) (avec norme sup) n'est **pas** compacte — c'est un exemple classique pour montrer que “fermé + borné” ne suffit pas en dimension infinie.
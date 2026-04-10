# Normes \(L^p\)

Tu anticipes sur le programme de deuxième année (MP/MPI ou PC/PSI).  
La définition fait souvent peur au premier abord, mais l’intuition est très géométrique et physique.

Voici comment y voir clair.

---

## 1. La définition (pour mémoire)

Pour une fonction \(f : [a,b] \to \mathbb{R}\) (ou \(\mathbb{C}\)), avec \(1 \le p \lt \infty\) :

\[
\boxed{\|f\|_p = \left( \int_a^b |f(x)|^p \, dx \right)^{1/p}}
\]

Pour \(p = \infty\), c’est la norme infinie que tu connais : \(\|f\|_\infty = \sup |f(x)|\).

---

## 2. Découpons la formule en 3 étapes

Prenons \(f(x)\) positive (pour l’intuition).

### Étape 1 : Élever à la puissance \(p\)

\[
|f(x)|^p
\]

**Intuition :**  
- Si \(|f(x)| \gt 1\), la puissance \(p\) l’**amplifie** (ex: \(2^3 = 8\)).  
- Si \(|f(x)| \lt 1\), la puissance \(p\) l’**atténue** (ex: \(0{,}5^3 = 0{,}125\)).  
- Si \(|f(x)| = 1\), ça reste 1.

👉 La puissance \(p\) **accentue les grandes valeurs** et **écrase les petites**.

### Étape 2 : Intégrer

\[
\int_a^b |f(x)|^p \, dx
\]

**Intuition :**  
C’est l’**aire sous la courbe** de la fonction \(f\) « déformée » par la puissance \(p\).  
Cette aire mesure une **énergie** ou une **masse totale** après transformation.

### Étape 3 : Racine \(p\)-ième

\[
\left( \text{aire} \right)^{1/p}
\]

**Intuition :**  
La racine \(p\)-ième **remet les choses à l’échelle** pour que la norme ait la même unité que \(f\) (et non pas \(f^p\)).

---

## 3. Analogie avec les vecteurs dans \(\mathbb{R}^n\) (très parlante)

Pour un vecteur \(x = (x_1, \dots, x_n)\) :

\[
\|x\|_p = \left( |x_1|^p + \dots + |x_n|^p \right)^{1/p}
\]

- **\(p=1\)** : norme « Manhattan » = somme des valeurs absolues.
- **\(p=2\)** : norme euclidienne = \(\sqrt{x_1^2 + \dots + x_n^2}\) (Pythagore généralisé).
- **\(p \to \infty\)** : \(\|x\|_\infty = \max |x_i|\) (seule la plus grande coordonnée compte).

En passant aux fonctions, la somme devient une intégrale.

---

## 4. Pourquoi \(p=2\) est spécial (et que tu connais déjà sans le savoir)

Pour \(p=2\) :

\[
\|f\|_2 = \sqrt{\int_a^b f(x)^2 \, dx}
\]

C’est la **norme associée au produit scalaire** (en MPSI tu as vu le produit scalaire de fonctions) :

\[
\langle f, g \rangle = \int_a^b f(x) g(x) \, dx
\]
\[
\|f\|_2 = \sqrt{\langle f, f \rangle}
\]

C’est l’analogue fonctionnel de la longueur d’un vecteur.

---

## 5. Que mesure chaque norme \(L^p\) ?

Prenons une fonction qui est **grande sur une petite zone** (ex: un pic très haut mais très étroit).

| Norme | Sensibilité |
|-------|--------------|
| \(\|f\|_1\) | Sensible à la **masse totale** (aire sous \(\|f\|\)). Un pic étroit peut avoir une petite \(\|f\|_1\) si sa base est minuscule. |
| \(\|f\|_2\) | Pénalise davantage les grandes valeurs (à cause du carré). Un pic très haut donne un \(\|f\|_2\) plus grand que \(\|f\|_1\) (relativement). |
| \(\|f\|_\infty\) | Ne regarde que la **hauteur maximale**. La largeur du pic n’importe pas du tout. |

### Exemple concret

Soit \(f_n(x) = n\) sur \([0, 1/n]\), et \(0\) ailleurs.

- \(\|f_n\|_1 = n \times \frac1n = 1\) (constant)
- \(\|f_n\|_2 = \sqrt{n^2 \times \frac1n} = \sqrt{n} \to \infty\)
- \(\|f_n\|_\infty = n \to \infty\)

👉 Pour \(p=1\), le pic est « invisible » (même masse).  
👉 Pour \(p\gt 1\), le pic explose car on amplifie la hauteur.

---

## 6. Pourquoi \(p\) varie-t-on ?

Chaque \(p\) donne une **sensibilité différente** aux valeurs extrêmes.

- **Petit \(p\)** (\(p=1\)) : norme robuste, sensible à la répartition générale.
- **Grand \(p\)** : norme sensible aux pics, aux grandes valeurs.
- **\(p=\infty\)** : ne voit que le maximum.

C’est utile :
- En **analyse de Fourier** (norme \(L^2\) énergie)
- En **probabilités** (moments : \(\mathbb{E}[|X|^p]^{1/p}\))
- En **optimisation** (choisir \(p\) selon le type de données)

---

## 7. La raison de la racine \(p\)-ième (la plus subtile)

Pourquoi ne pas garder simplement \(\int |f|^p\) ?

Parce qu’alors, multiplier \(f\) par un scalaire \(\lambda\) :

- Sans racine : \(\int |\lambda f|^p = |\lambda|^p \int |f|^p\) → n’est pas homogène de degré 1.
- Avec racine : \(\|\lambda f\|_p = |\lambda| \cdot \|f\|_p\) → **propriété de norme** (homogénéité).

C’est indispensable pour que \(\|\cdot\|_p\) se comporte comme une longueur.

---

## 8. Résumé intuitif (à retenir)

**La norme \(L^p\) est une « longueur généralisée » d’une fonction :**

1. On élève à la puissance \(p\) pour accentuer les grandes valeurs.

2. On intègre pour « additionner » sur tout l’intervalle.

3. On prend la racine \(p\)-ième pour que la norme soit homogène de degré 1.

| \(p\) | Surnom | Ce que ça mesure |
|-------|--------|------------------|
| 1 | Norme aire | Masse totale (intégrale de \(\|f\|\)) |
| 2 | Norme énergie | Racine de l’énergie (produit scalaire) |
| \(\infty\) | Norme max | Valeur maximale |

---

Veux-tu un **exemple numérique simple** avec une fonction en escalier pour voir l’effet de \(p\) sur une valeur concrète ?

# Pourquoi l'aire mesure une énergie ou une masse totale ?

Très bonne question, elle touche au cœur de **pourquoi les mathématiques sont utiles en physique** (et en probabilités).  

L’intuition est la suivante : l’intégrale transforme une « densité » en une « quantité totale ».  

Je vais te donner **trois analogies** (mathématique, physique, probabiliste) pour que tu voies pourquoi on parle d’**énergie** ou de **masse totale** quand on intègre \(|f|^p\).

---

## 1. Analogie mathématique simple : des petits bouts qu’on additionne

Imagine une fonction \(f(x)\) qui représente une **densité linéique** (masse par unité de longueur, par exemple en kg/m).

Sur un petit intervalle \([x, x+dx]\), la masse contenue est :
\[
\text{masse} \approx f(x) \, dx
\]
Pour avoir la **masse totale** du segment \([a,b]\), on **additionne** (intègre) toutes ces petites masses :
\[
\text{Masse totale} = \int_a^b f(x) \, dx
\]
👉 L’intégrale transforme une **densité** en une **quantité totale**.

C’est pourquoi on dit que \(\int f\) est une « masse totale » quand \(f\) est une densité.

---

## 2. Pourquoi \(|f|^2\) représente une **énergie** ?

Cela vient de la physique (mécanique, électricité, signal).

### a) En mécanique (ressort, cinétique)
L’énergie cinétique d’une particule de masse \(m\) et vitesse \(v\) est \(\frac12 m v^2\).  
L’énergie potentielle d’un ressort de raideur \(k\) et d’élongation \(x\) est \(\frac12 k x^2\).

👉 Le **carré** d’une grandeur apparaît naturellement dans l’énergie.

### b) En traitement du signal
Un signal électrique \(f(t)\) (tension ou courant) traverse une résistance \(R=1\Omega\).  
La puissance instantanée est \(f(t)^2\).  
L’**énergie totale** du signal sur \([a,b]\) est :
\[
\int_a^b f(t)^2 \, dt
\]
C’est exactement \(\|f\|_2^2\).

👉 **Sans la racine carrée** : \(\int f^2\) = énergie.  
👉 **Avec la racine carrée** : \(\|f\|_2 = \sqrt{\text{énergie}}\) = « valeur efficace » (racine de l’énergie moyenne).

---

## 3. Généralisation à \(L^p\) : énergie généralisée

Pourquoi \(\int |f|^p\) ressemble encore à une énergie ?

En physique ou en analyse, on définit parfois des **énergies non quadratiques** :

- En mécanique des fluides : \(\int |\nabla u|^p\) (p-énergie)
- En traitement d’images : \(\int |f|^p\) pour \(p \lt 2\) favorise les contours nets.
- En probabilités : \(\mathbb{E}[|X|^p]\) est le **moment d’ordre \(p\)** (une sorte d’énergie généralisée).

👉 L’intégrale de \(|f|^p\) mesure **une quantité totale** après avoir « amplifié » les valeurs par la puissance \(p\).

---

## 4. Résumé pour retenir

| Expression | Ce que ça représente (intuition) |
|------------|----------------------------------|
| \(\int f\) | Masse totale (si \(f\) densité) / somme continue |
| \(\int f^2\) | Énergie totale (physique des signaux, mécanique) |
| \(\int \|f\|^p\) | Énergie généralisée / moment d’ordre \(p\) |
| \(\|f\|_p = (\int \|f\|^p)^{1/p}\) | Norme : même unité que \(f\) (homogène) |

---

## 5. Pourquoi la racine \(p\)-ième enlève l’effet « énergie » ?

Quand tu prends \(\|f\|_2 = \sqrt{\int f^2}\) :

- \(\int f^2\) est une énergie (en joule par exemple).
- \(\|f\|_2\) est une **tension efficace** (en volt), pas une énergie.

La norme \(L^p\) **n’est pas** une énergie, c’est **une mesure de taille** qui préserve l’homogénéité (multiplier \(f\) par 2 multiplie \(\|f\|_p\) par 2).

Mais on dit « énergie » pour \(\int f^2\) par habitude de physique.

---

## 6. Dernière intuition globale

> **Intégrer une fonction, c’est additionner des petites contributions \(f(x)dx\).**  
> - Si \(f\) est une **densité de masse**, l’intégrale donne une **masse**.  
> - Si \(f\) est une **amplitude** (tension, vitesse), l’intégrale du **carré** donne une **énergie**.  
> - Si on élève à une puissance \(p\) avant d’intégrer, on mesure une **quantité totale** où les grandes valeurs sont plus ou moins pénalisées selon \(p\).

---

Est-ce que tu veux que je te montre un **exemple concret chiffré** avec deux fonctions (l’une avec un pic, l’autre sans) pour visualiser comment \(\int f^p\) change avec \(p\) ?

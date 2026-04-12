Voici une description de ces trois notions fondamentales en topologie, en partant de l’intuition géométrique pour arriver à la définition formelle.

---

## 1. Structure topologique

Une **structure topologique** sur un ensemble $X$ est la donnée d’une famille $\mathcal{T}$ de parties de $X$ (appelées **ouverts**) vérifiant trois axiomes :

1. $\emptyset \in \mathcal{T}$ et $X \in \mathcal{T}$.
2. L’intersection d’un **nombre fini** d’ouverts est un ouvert.
3. La réunion d’une **famille quelconque** (finie ou infinie) d’ouverts est un ouvert.

On dit que $(X, \mathcal{T})$ est un **espace topologique**.

**Intuition** : la topologie est ce qui permet de parler de « proximité », de « continuité », de « limite », **sans avoir besoin de distance**. Elle définit quels ensembles sont « ouverts », c’est-à-dire des ensembles où chaque point est entouré d’autres points de l’ensemble.

> La topologie usuelle de $\mathbb{R}$ est celle dont les ouverts sont les réunions quelconques d’intervalles ouverts $]a, b[$.

---

## 2. Ouvert

### Définition formelle

Dans un espace topologique $(X, \mathcal{T})$, un **ouvert** est simplement un élément de $\mathcal{T}$.

### Intuition dans $\mathbb{R}$ (topologie usuelle)

Un ensemble $U \subset \mathbb{R}$ est ouvert si pour chaque point $x \in U$, il existe un petit intervalle centré en $x$ entièrement contenu dans $U$ :
$$
\exists \varepsilon > 0,\; ]x-\varepsilon,\; x+\varepsilon[ \subset U.
$$

**Exemples** :

- $]0, 1[$ est ouvert.
- $\mathbb{R}$ est ouvert.
- $\emptyset$ est ouvert.
- $[0, 1[$ n’est pas ouvert (car le point $0$ n’a pas de voisinage contenu dans l’ensemble).

### Propriété clé

Un ouvert est un ensemble où **on peut bouger un peu** autour de chaque point sans sortir de l’ensemble.

---

## 3. Voisinage

### Définition formelle

Soit $x \in X$. Un **voisinage** de $x$ est un ensemble $V \subset X$ qui contient **un ouvert** contenant $x$.
Autrement dit :
$$
\exists U \in \mathcal{T},\; x \in U \subset V.
$$

### Intuition

Un voisinage de $x$ est un ensemble qui contient une petite « boule » (au sens topologique) autour de $x$. On n’exige pas que le voisinage lui-même soit ouvert, seulement qu’il contienne un ouvert autour de $x$.

**Exemples dans $\mathbb{R}$** :

- $[-1, 2]$ est un voisinage de $0$ car il contient $]-0.5, 0.5[$ (ouvert contenant 0).
- $\{0\} \cup [1, 2]$ n’est **pas** un voisinage de $0$ : aucun intervalle ouvert autour de 0 n’est contenu dedans (à cause du trou entre 0 et 1).

### Voisinage vs ouvert

- Tout ouvert contenant $x$ est un voisinage de $x$.
- Un voisinage n’est pas forcément ouvert (exemple ci-dessus).

---

## 4. Lien avec la densité

Rappel : $A \subset X$ est **dense** si tout ouvert non vide de $X$ rencontre $A$.

Cela peut aussi se dire avec les voisinages :  
$A$ est dense si et seulement si pour tout $x \in X$ et tout voisinage $V$ de $x$, $V \cap A \neq \emptyset$.

**Exemple** : $\mathbb{Q}$ dense dans $\mathbb{R}$ signifie que tout intervalle ouvert non vide contient un rationnel. C’est bien une propriété qui ne dépend que des ouverts (ou des voisinages) de $\mathbb{R}$.

---

## 5. Résumé tableau

| Notion | Définition (formelle) | Intuition |
|--------|----------------------|------------|
| **Topologie** $\mathcal{T}$ | Famille d’ensembles (ouverts) vérifiant les 3 axiomes | Permet de définir la proximité sans distance |
| **Ouvert** $U$ | $U \in \mathcal{T}$ | Autour de chaque point, on peut rester dans $U$ en bougeant un peu |
| **Voisinage** $V$ de $x$ | Contient un ouvert contenant $x$ | Ensemble qui « entoure » $x$ (peut être plus gros qu’un ouvert) |

---

## 6. Pourquoi ces définitions sont utiles

- Elles permettent de faire des mathématiques dans des espaces **sans distance** (ex : espaces de fonctions, topologie quotient, topologie faible, etc.).
- Elles unifient des notions comme la **continuité** : une fonction $f : X \to Y$ est continue si l’image réciproque de tout ouvert de $Y$ est un ouvert de $X$.
- Elles permettent de parler de **limite**, de **compacité**, de **connexité**, de **densité** de manière très générale.

Dans ton contexte initial (approximation des réels par des rationnels), la structure topologique usuelle de $\mathbb{R}$ est celle qui donne son sens à la phrase « on peut approcher un réel par des rationnels aussi précisément qu’on veut ».


# Pourquoi une topologie est basée sur des familles d'ouverts (listes) et non sur des ensembles (parties) ?

Excellente question, elle touche au cœur de la rigueur mathématique. La réponse courte est : **on n’a pas besoin des doublons**, et on pourrait presque toujours utiliser un ensemble de parties à la place. Mais la notion de famille est plus **souple** et **plus pratique** pour deux raisons techniques.

Voici le détail.

---

## 1. En pratique, les doublons ne servent à rien dans la réunion

Quand on écrit « la réunion d’une famille de parties » :
\[
\bigcup_{i \in I} U_i
\]
si deux indices différents désignent la même partie (\(U_i = U_j\)), cela ne change pas la réunion. Un ensemble de parties (sans doublons) suffirait mathématiquement.

Donc **ce n’est pas pour les doublons** qu’on utilise « famille ».

---

## 2. La vraie raison : l’ensemble d’indices peut être plus gros que l’ensemble des parties

Une famille \((U_i)_{i \in I}\) permet que \(I\) soit **n’importe quel ensemble**, même de taille gigantesque.  
Un ensemble de parties est simplement une collection **sans structure d’indexation**.

Mais en topologie, on a souvent besoin de **choisir** un ouvert pour chaque élément d’un ensemble d’indices donné à l’avance, même si les ouverts choisis se répètent.

### Exemple concret
Soit \(I = \mathbb{R}\). Définissons pour chaque \(t \in \mathbb{R}\) l’ouvert \(U_t = ]t-1, t+1[\).  
C’est une **famille** \((U_t)_{t \in \mathbb{R}}\).  
L’ensemble des valeurs distinctes de cette famille est beaucoup plus petit (c’est l’ensemble de tous les intervalles de longueur 2). Mais l’indexation par \(\mathbb{R}\) est utile pour dire « pour chaque réel \(t\), je prends l’intervalle centré en \(t\) ».

Si on n’utilisait qu’un **ensemble** d’ouverts, on perdrait l’information de **quel ouvert est associé à quel indice**. Or parfois, l’indice sert à autre chose qu’à distinguer les ouverts (par exemple, il peut être un paramètre dans une preuve par récurrence transfinie, ou un élément d’un espace topologique qu’on est en train de recouvrir).

---

## 3. Comparaison avec l’informatique

- **Ensemble de parties** = `set` de sets. Pas d’ordre, pas de répétitions.  
  Exemple : `{ {1,2}, {3,4} }`.

- **Famille** = `list` (ou `array`) de sets, ou plus généralement un **dictionnaire** (tableau associatif) : des clés (les indices) vers des valeurs (les parties).  
  Exemple : `{ 0: {1,2}, 1: {3,4}, 2: {1,2} }` – les doublons sont permis, et l’ordre/identité des clés compte.

En topologie, on n’a pas besoin de l’ordre, mais on a besoin de pouvoir dire : « soit \((U_i)_{i \in I}\) une famille d’ouverts » sans se demander si les \(U_i\) sont distincts ou non. L’important, c’est qu’il y a une **fonction** \(i \mapsto U_i\) définie sur \(I\).

---

## 4. La raison technique profonde : le langage de la théorie des ensembles

En théorie des ensembles formelle (ZFC) :
- Un **ensemble de parties** est un sous-ensemble de \(\mathcal{P}(X)\).
- Une **famille** indexée par \(I\) est une **fonction** \(U : I \to \mathcal{P}(X)\).

Quand on dit « soit \((U_i)_{i \in I}\) une famille d’ouverts », on dit simplement : soit \(I\) un ensemble, et soit \(U\) une fonction de \(I\) dans l’ensemble des ouverts de \(X\).

Cette formulation est **plus générale** et plus **commode** pour les constructions où l’ensemble d’indices est imposé par ailleurs (par exemple, un recouvrement d’un compact : pour chaque point \(x\), on choisit un ouvert \(U_x\) contenant \(x\)).

Avec un ensemble d’ouverts, on ne peut pas « choisir un ouvert par point » de manière explicite sans introduire une fonction de toute façon. La famille est exactement cette fonction.

---

## 5. Mais alors, pourquoi ne pas dire simplement « fonction » ?

On pourrait. En fait, \((U_i)_{i \in I}\) est exactement une fonction \(i \mapsto U_i\).  
Mais la notation « famille » est plus légère et plus visuelle pour les réunions et les intersections indexées : \(\bigcup_{i \in I} U_i\).

De plus, en topologie, on manipule souvent des familles **non nécessairement injectives** (des répétitions) parce qu’on ne veut pas perdre de temps à éliminer les doublons. Cela n’apporte rien de les supprimer, et cela compliquerait les énoncés (il faudrait dire « soit \(A\) un ensemble d’ouverts, puis considérer la famille obtenue en prenant chaque ouvert de \(A\) une fois » – inutile).

---

## 6. Résumé : pourquoi « famille » et pas « ensemble » ?

| Critère | Ensemble de parties | Famille (indexée) |
|---------|--------------------|-------------------|
| Doublons autorisés | Non | Oui |
| Indexation explicite | Non (juste appartenance) | Oui (chaque élément a un indice) |
| Utile pour paramétrer par un ensemble imposé | Non | Oui |
| Notation \(\bigcup_{i \in I} U_i\) | Possible mais sans \(i\) | Naturelle |
| En théorie des ensembles, c’est… | Un sous-ensemble de \(\mathcal{P}(X)\) | Une fonction \(I \to \mathcal{P}(X)\) |

**Conclusion** : Ce n’est pas parce qu’on a besoin des doublons, mais parce qu’on a besoin **d’indexer** par un ensemble \(I\) quelconque. Les doublons sont une conséquence accidentelle de cette liberté d’indexation. On pourrait les interdire (en exigeant que la fonction soit injective), mais ce serait une contrainte inutile qui compliquerait les preuves.
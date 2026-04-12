Voici une description des **théorèmes d’approximation** dans le contexte de la topologie des espaces métriques compacts, vue depuis une classe de MPSI (ou MP/MPI). On va distinguer clairement les résultats, leurs hypothèses et leurs conclusions.

---

## 1. Contexte général

On se place dans un **espace métrique compact** \((K, d)\).  

📌 [Espace métrique compact](espace-metrique-compact.md) : pas de fuite à l'infini, pas de trou (espace fermé et borné ; de toute suite, on peut extraire une sous-suite convergente).


L’ensemble des **fonctions continues** de \(K\) dans \(\mathbb{R}\) (ou \(\mathbb{C}\)) est noté \(\mathcal{C}(K, \mathbb{R})\) (ou \(\mathcal{C}(K)\)).  
On le munit de la **norme de la convergence uniforme** :

\[
\|f\|_\infty = \sup_{x \in K} |f(x)|
\]

Un théorème d’approximation dit : **un sous-ensemble \(A \subset \mathcal{C}(K)\) est dense** (pour cette norme) dans \(\mathcal{C}(K)\) si et seulement si … (conditions).


---

## 2. Théorème de Stone-Weierstrass (cas réel)

C’est le résultat central.

> **Théorème (Stone-Weierstrass, version réelle)**  
> Soit \(K\) un espace métrique compact. Soit \(A \subset \mathcal{C}(K, \mathbb{R})\) une sous-algèbre unitaire (contient les constantes, stable par combinaisons linéaires et produit) et **séparante** : pour tous \(x \neq y\) dans \(K\), il existe \(f \in A\) telle que \(f(x) \neq f(y)\).  
> Alors \(A\) est dense dans \(\mathcal{C}(K, \mathbb{R})\) pour la norme uniforme.

**Pourquoi “points” ?**  
La condition séparante est exactement “\(A\) sépare les points” : elle permet de distinguer deux points différents par une fonction de \(A\).  
Sans cela, on pourrait avoir toutes les fonctions constantes sur une partie, et on n’approcherait pas certaines fonctions.

**Cas particulier important :**  
Si \(K = [a, b] \subset \mathbb{R}\), alors l’ensemble des polynômes réels (qui est une sous-algèbre unitaire et sépare les points car \(x \mapsto x\) sépare) est dense dans \(\mathcal{C}([a, b], \mathbb{R})\) — c’est le **théorème de Weierstrass** (version polynomiale).

---

## 3. Théorème de Weierstrass trigonométrique

Pour les fonctions périodiques : \(K = \mathbb{R} / 2\pi\mathbb{Z}\) (c’est compact : cercle).  
L’ensemble des **polynômes trigonométriques** (combinaisons linéaires de \(1, \cos(nx), \sin(nx)\)) est dense dans \(\mathcal{C}_{\text{per}}(\mathbb{R})\) (fonctions continues \(2\pi\)-périodiques) pour la norme uniforme.  
C’est aussi un cas de Stone-Weierstrass (l’algèbre des polynômes trigonométriques est unitaire, sépare les points sur le cercle).

---

## 4. Théorème de Weierstrass “points”

Tu fais allusion à “approximation par des constantes” : effectivement, approcher une fonction continue quelconque par une constante est généralement impossible (sauf si la fonction est constante).  
Donc l’espace des fonctions constantes n’est **pas dense** dans \(\mathcal{C}(K)\) (sauf si \(K\) est un singleton).  
Ceci illustre qu’il faut une algèbre plus riche que les constantes.

---

## 5. Autres exemples en topologie compacte

- **Approximation par des fonctions en escalier** :  
  Sur \([a, b]\), les fonctions en escalier sont denses dans les fonctions réglées (limites uniformes de fonctions en escalier), mais pas dans \(\mathcal{C}([a, b])\) ?  
  Si, si : une fonction continue sur un segment est uniformément continue, donc on peut l’approcher uniformément par des fonctions en escalier (prendre une subdivision fine). Donc les fonctions en escalier (qui ne sont pas une algèbre) sont denses dans \(\mathcal{C}([a, b])\).  
  Ça n’est pas un cas de Stone-Weierstrass (pas une algèbre).

- **Approximation par des polynômes** (cas compact de \(\mathbb{R}^n\)) :  
  Si \(K \subset \mathbb{R}^n\) est compact, l’ensemble des polynômes en \(n\) variables restreints à \(K\) est dense dans \(\mathcal{C}(K)\) (Stone-Weierstrass).

- **Sans la condition unitaire** ?  
  Stone-Weierstrass sans 1 : on peut approcher les fonctions qui s’annulent en un point fixé, etc.

---

## 6. Résumé pour MPSI

| Théorème | Hypothèse sur \(K\) | Ensemble dense | Conclusion |
|----------|--------------------|----------------|-------------|
| Weierstrass (polynômes) | \([a, b]\) | Polynômes réels | dense dans \(\mathcal{C}([a, b])\) |
| Weierstrass trigo | Cercle | Polynômes trigo | dense dans \(\mathcal{C}_{\text{per}}\) |
| Stone-Weierstrass général | Compact métrique | Sous-algèbre unitaire séparante | dense dans \(\mathcal{C}(K)\) |
| Approximation par escalier | \([a, b]\) | Fonctions en escalier | dense (mais pas une algèbre) |

**À retenir :**  
La séparation des points + structure d’algèbre unitaire → densité uniforme.  
C’est le bon cadre pour comprendre “pourquoi les polynômes ou les polynômes trigonométriques approchent toute fonction continue”.
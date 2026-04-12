Voici une explication claire et détaillée de ce que signifie **« \( x \) est algébrique de degré \( n \) »** dans le contexte du théorème de Liouville.

---

## 1. Nombre algébrique – définition

Un nombre réel (ou complexe) \( x \) est dit **algébrique** s’il existe un polynôme non nul à coefficients **entiers** (ou rationnels, c’est équivalent) dont \( x \) est une racine.

\[
P(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0 = 0,
\]
avec \( a_i \in \mathbb{Z} \), \( a_n \neq 0 \).

### Exemples
- \( \sqrt{2} \) est algébrique car racine de \( X^2 - 2 = 0 \).
- \( \frac{3}{5} \) est algébrique (racine de \( 5X - 3 = 0 \), degré 1).
- \( i \) (nombre complexe) est algébrique (racine de \( X^2 + 1 = 0 \)).

### Contre-exemple
- \( \pi \) et \( e \) ne sont **pas** algébriques : on dit qu’ils sont **transcendants**.

---

## 2. Degré d’un nombre algébrique

Le **degré** d’un nombre algébrique \( x \) est le plus petit degré possible d’un polynôme non nul à coefficients entiers (ou rationnels) dont \( x \) est racine, **après avoir simplifié** (polynôme irréductible).

Autrement dit :
1. On prend le polynôme **unitaire** (coefficient dominant 1) à coefficients **rationnels** de plus petit degré tel que \( P(x) = 0 \).
2. On le multiplie par un dénominateur commun pour obtenir un polynôme à coefficients entiers **primitifs** (coefficients premiers entre eux).
3. Le degré de ce polynôme est le **degré** de \( x \).

### Exemples
- \( \sqrt{2} \) : polynôme minimal \( X^2 - 2 \), degré 2.
- \( \sqrt[3]{5} \) : polynôme minimal \( X^3 - 5 \), degré 3.
- \( \frac{2}{3} \) : polynôme minimal \( X - \frac{2}{3} \) → après mise au dénominateur \( 3X - 2 \), degré 1.
- \( 1 + \sqrt{2} \) : polynôme minimal \( X^2 - 2X - 1 \), degré 2.

### Cas particuliers
- **Les rationnels** sont exactement les nombres algébriques de degré 1.
- **Les irrationnels algébriques** sont de degré \( \ge 2 \).

---

## 3. Théorème de Liouville – pourquoi degré ≥ 2 ?

Le **théorème de Liouville** (1844) s’énonce :

> Soit \( x \) un nombre algébrique **irrationnel** (donc de degré \( d \ge 2 \)).  
> Alors il existe une constante \( c(x) > 0 \) telle que pour tout rationnel \( \frac{p}{q} \) (avec \( q > 0 \)) :
> \[
> \left| x - \frac{p}{q} \right| > \frac{c(x)}{q^d}.
> \]

### Pourquoi « degré ≥ 2 » ?
- Si \( x \) est rationnel (degré 1), l’inégalité serait fausse : on peut prendre \( x = p/q \) exactement, la différence est nulle, donc inférieure à n’importe quelle constante positive. On exclut donc ce cas trivial.
- Le théorème montre que les irrationnels algébriques ne peuvent pas être **trop bien** approchés par des rationnels : la précision est limitée par \( 1/q^d \).
- Plus le degré \( d \) est grand, plus la borne est faible (meilleure approximation possible), mais toujours moins bonne que \( 1/q^2 \) dès que \( d \ge 2 \).

---

## 4. Illustration avec des exemples

| Nombre | Degré | Approximation possible ? |
|--------|-------|--------------------------|
| \( 2/3 \) | 1 | approximation exacte (pas d’intérêt) |
| \( \sqrt{2} \) | 2 | \( \left\| \sqrt{2} - \frac{p}{q} \right\| > \frac{c}{q^2} \) |
| \( \sqrt[3]{2} \) | 3 | \( > \frac{c}{q^3} \) (moins bonne que pour \( \sqrt{2} \)) |

Ainsi, plus le degré est élevé, plus l’approximation par des rationnels est **difficile** (au sens où l’erreur ne peut pas descendre aussi vite que \( 1/q^3 \), \( 1/q^4 \), etc.).

---

## 5. Récapitulatif simple

- **Algébrique** = racine d’un polynôme à coefficients entiers.
- **Degré 1** = rationnel.
- **Degré ≥ 2** = irrationnel algébrique.
- **Liouville** : un irrationnel algébrique ne peut pas être approché par des rationnels avec une précision meilleure que \( \text{constante} / q^{\deg} \).

C’est ce théorème qui a permis pour la première fois d’exhiber des **nombres transcendants** explicites (les nombres de Liouville), en construisant des nombres qui admettent des approximations bien meilleures que \( 1/q^n \) pour tout \( n \), donc impossibles pour un algébrique.



# classification des rééls

Excellente question. La réponse courte : **du point de vue de l’algèbre et de la théorie des nombres**, les réels se divisent en **deux grandes catégories exclusives et exhaustives** :

\[
\mathbb{R} = \text{Nombres algébriques} \;\cup\; \text{Nombres transcendants}
\]

Mais on peut affiner la classification selon d’autres critères. Voici une vue d’ensemble.

---

## 1. La partition fondamentale : algébriques / transcendants

| Type | Définition | Exemples |
|------|-------------|----------|
| **Algébrique** | Racine d’un polynôme non nul à coefficients entiers (ou rationnels) | \( \frac{2}{3},\; \sqrt{5},\; \sqrt[3]{2},\; i\ (\text{dans }\mathbb{C}),\; 1+\sqrt{2} \) |
| **Transcendant** | N’est racine d’aucun polynôme non nul à coefficients entiers | \( \pi,\; e,\; 2^{\sqrt{2}},\; \sin(1),\;\ln(2) \) (supposé, non démontré pour certains) |

- **Tous les rationnels** sont algébriques (degré 1).
- Presque tous les réels (au sens de la mesure de Lebesgue) sont transcendants, mais on n’en connaît explicitement que relativement peu.

---

## 2. À l’intérieur des algébriques : classification par degré

| Degré | Exemples | Remarque |
|-------|----------|----------|
| 1 | \( \frac{2}{3},\; 5,\; -\frac{7}{2} \) | Ce sont exactement les **rationnels** |
| 2 | \( \sqrt{2},\; \frac{1+\sqrt{5}}{2},\; \sqrt{3} \) | Irrationnels quadratiques |
| 3 | \( \sqrt[3]{2},\; \) racines de \( x^3 - x - 1 = 0 \) | Cubiques irrationnels |
| \( d \ge 2 \) | ... | Irrationnels algébriques de degré \( d \) |

---

## 3. À l’intérieur des transcendants : sous-catégories (non exhaustives, mais importantes)

### a) Nombres de Liouville
- Transcendants **très bien approchables** par des rationnels (mieux que \( 1/q^n \) pour tout \( n \)).
- Exemple : \( \sum_{k=1}^{\infty} 10^{-k!} = 0,110001000000000000000001\ldots \)

### b) Nombres de Liouville non constructibles explicitement ?  
Si, ceux de Liouville sont explicites.

### c) Nombres normaux (Borel)
- Chaque bloc de chiffres apparaît avec la fréquence attendue (dans toute base).
- Presque tout réel est normal, mais peu d’exemples explicites.
- On ignore si \( \pi \) ou \( e \) sont normaux (conjecturé oui).

### d) Nombres calculables / non calculables
- **Calculable** : il existe un algorithme (théorie de la calculabilité) qui donne ses décimales unes à unes.  
  Exemples : \( \pi, e, \sqrt{2} \) (donc des algébriques aussi).
- **Non calculable** : existe-t-il ? Oui, la plupart des réels sont non calculables (car il n’y a qu’une infinité dénombrable d’algorithmes, mais une infinité non dénombrable de réels).  
  Exemple concret : constante de Chaitin \( \Omega \), liée au problème de l’arrêt.

### e) Nombres définissables / indéfinissables
- **Définissable** (dans un langage formel comme ZFC) : il existe une formule qui le décrit uniquement.
- **Indéfinissable** : existe (car il n’y a qu’une infinité dénombrable de formules).  
  Presque tous les réels sont indéfinissables, mais on ne peut pas en exhiber un sans paradoxe.

---

## 4. Tableau récapitulatif des « types » de réels

| Catégorie | Sous-catégorie | Exemple |
|-----------|----------------|---------|
| **Algébriques** | Rationnels (degré 1) | \( 2/3 \) |
| | Irrationnels quadratiques (degré 2) | \( \sqrt{2} \) |
| | Irrationnels cubiques (degré 3) | \( \sqrt[3]{2} \) |
| | Degré \( d \ge 4 \) | racine de \( x^5 - x - 1 = 0 \) |
| **Transcendants** | Liouville | \( \sum 10^{-n!} \) |
| | Normaux (conjecturé pour \( \pi \)) | \( 0,123456789101112… \) (Champernowne) |
| | Calculables | \( \pi, e \) |
| | Non calculables | Constante de Chaitin \( \Omega \) |
| | Définissables | \( \pi, e, \Omega \) (si on accepte une définition) |
| | Indéfinissables (existent mais pas d’exemple) | – |

---

## 5. Ce qu’il faut retenir pour le théorème de Liouville

- **Le théorème de Liouville ne concerne que les algébriques de degré ≥ 2**.
- Il dit : ils ne sont pas trop bien approchables.
- Les transcendants **peuvent** (mais pas tous) être très bien approchables (exemple : nombres de Liouville).
- Certains transcendants (comme \( \pi, e \)) sont mal approchables (au sens de l’exposant d’approximation, qui est 2 pour \( e \) d’après un théorème, et supposé 2 pour \( \pi \)).

---

## 6. Conclusion très simple

> Dans \( \mathbb{R} \), tout nombre est soit **algébrique** (racine d’une équation polynomiale à coefficients entiers), soit **transcendant** (sinon).  
> Les algébriques se subdivisent par degré (1 = rationnels, ≥ 2 = irrationnels algébriques).  
> Les transcendants forment un monde immense, mal connu, avec des sous-catégories comme les nombres de Liouville (très bien approchables), les nombres normaux, calculables, etc.
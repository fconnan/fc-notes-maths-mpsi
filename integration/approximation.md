# Les théorèmes d'approximation

Les théorèmes d’approximation désignent en réalité toute une famille de résultats fondamentaux en analyse. Je vais te donner une vision générale, puis me concentrer sur celui qui est essentiel en MPSI dans le contexte de l’intégration.

---

## 1. Sens général : qu’est-ce qu’un théorème d’approximation ?

Dans son sens large, un **théorème d’approximation** dit :

> **Tout objet mathématique « compliqué » (d’une certaine classe) peut être approché aussi précisément qu’on veut par des objets « simples » (d’une sous-classe plus maniable).**

Exemples :

- on peut approcher un nombre réel (algébrique ou transcendant) par des rationnels
- on peut approcher une fonction continue par des polynômes
- on peut approcher une fonction intégrable par des fonctions en escalier

Cela permet :

- De remplacer un problème difficile par une suite de problèmes plus faciles.
- De prouver des propriétés sur les objets compliqués par passage à la limite.

### Exemples hors intégration (pour l’intuition)

| Domaine | Objets compliqués | Objets simples | Théorème |
|---------|------------------|----------------|-----------|
| Théorie des nombres | Nombre réel | Rationnels | [Densité de ℚ dans ℝ](approximation-nombre-reel.md) |
| Analyse fonctionnelle | Fonction continue | Polynômes | [Stone-Weierstrass](approximation-fonction-continue-fonctionnelle.md) |
| Analyse numérique | Fonction continue | Polynômes par morceaux (splines) | [Approximation polynomiale par morceaux](approximation-fonction-continue-numerique.md) |
| Topologie | Espace métrique compact | Points (approximation par des constantes ? non) | [Densité des polynômes](approximation-espace-compact.md) |

---

## 2. Le théorème d’approximation dans le contexte de l’intégration (MPSI)

En MPSI, le théorème d’approximation que tu rencontreras pour l’intégration est souvent le suivant (parfois appelé « théorème d’approximation des fonctions intégrables par des fonctions en escalier ») :

> **Toute fonction intégrable (au sens de Riemann) sur $[a,b]$ peut être approchée, en moyenne (ou en norme $L^1$), par des fonctions en escalier.**

Plus précisément : pour toute fonction $f$ intégrable sur $[a,b]$ et tout $\varepsilon > 0$, il existe des fonctions en escalier $\varphi$ et $\psi$ sur $[a,b]$ telles que :
$$
\varphi(x) \le f(x) \le \psi(x) \quad \text{pour tout } x\in [a,b]
$$
et
$$
\int_a^b (\psi(x) - \varphi(x)) \, dx < \varepsilon.
$$

Ou bien, en version plus simple (mais un peu moins forte) : il existe une suite de fonctions en escalier $(\varphi_n)$ telle que
$$
\int_a^b |f(x) - \varphi_n(x)| \, dx \to 0.
$$

---

## 3. Pourquoi ce théorème est-il important ?

### a) Pour **définir** l’intégrale (méthode de Darboux)

Une façon de définir $\int_a^b f$ est :

- On approxime $f$ par des fonctions en escalier « par dessus » et « par dessous ».
- On prend la borne inférieure des intégrales des fonctions en escalier qui majorent $f$, et la borne supérieure de celles qui minorent $f$.
- Si ces deux nombres coïncident, $f$ est intégrable.

### b) Pour **démontrer** les propriétés de l’intégrale

Une fois qu’on sait qu’on peut approcher $f$ par des fonctions en escalier :

- On prouve d’abord une propriété (linéarité, positivité, Chasles, etc.) pour les fonctions en escalier (c’est facile).
- On passe à la limite pour l’obtenir pour toute fonction intégrable.

C’est un **principe de prolongement par densité**.

### c) Pour les **théorèmes de convergence**

Le théorème d’approximation permet de montrer que si $f_n \to f$ uniformément, alors $\int f_n \to \int f$ : on approche chaque $f_n$ par des fonctions en escalier, on utilise la convergence uniforme pour contrôler l’erreur.

---

## 4. Lien avec la norme infinie vs norme $L^1$

Attention : le théorème d’approximation **en intégrale** (convergence en moyenne) est **plus faible** que l’approximation uniforme (norme infinie).

- Approximation uniforme : $\|f - \varphi\|_\infty < \varepsilon$ → très forte, mais toutes les fonctions intégrables ne sont pas approchables uniformément par des fonctions en escalier (une fonction continue oui, une fonction avec une discontinuité de saut non).
- Approximation en moyenne ($L^1$) : $\int |f - \varphi| < \varepsilon$ → plus faible, mais **toute fonction intégrable** (même très irrégulière) peut être approchée ainsi.

C’est pourquoi en théorie de l’intégration de Riemann, on utilise la convergence en moyenne.

---

## 5. Exemple concret pour visualiser

Prenons $f(x) = \frac{1}{\sqrt{x}}$ sur $[0,1]$ (intégrable car $\int_0^1 x^{-1/2} dx = 2$).

On peut l’approcher par des fonctions en escalier $\varphi_n$ qui valent :

- Sur $[0, 1/n]$, une constante (par exemple $f(1/n)$)
- Sur chaque petit intervalle suivant, une constante égale à $f$ en un point.

L’erreur $\int_0^1 |f - \varphi_n|$ tend vers 0 quand $n\to\infty$, mais $\|f - \varphi_n\|_\infty$ reste infini (car $f$ explose en 0, pas $\varphi_n$).

---

## 6. Résumé pour tes révisions

| Aspect | Contenu |
|--------|---------|
| **Sens général** | Approcher des objets compliqués par des objets simples (polynômes, fonctions en escalier, etc.) |
| **Contexte intégration (MPSI)** | Toute fonction intégrable est limite en moyenne ($L^1$) de fonctions en escalier |
| **Pourquoi c’est utile** | Définition de l’intégrale (Darboux), démonstration des propriétés, théorèmes de convergence |
| **À ne pas confondre** | Convergence uniforme (plus forte, réservée aux fonctions continues) vs convergence en moyenne (plus faible, pour les intégrables) |

---

Veux-tu que je te montre **une démonstration simple** utilisant ce théorème (par exemple la linéarité de l’intégrale ou la relation de Chasles) pour voir comment on s’en sert concrètement ?

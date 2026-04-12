Absolument ! Les **formules de Taylor** sont un outil central en MPSI (et ensuite). Elles servent à **approcher une fonction par un polynôme** au voisinage d’un point, avec un contrôle de l’erreur.

Il y a **trois grandes formules** (à connaître par cœur), chacune ayant son usage spécifique.

Je vais te les présenter clairement, avec **quand les utiliser** et **un exemple typique** pour chacune.

---

## 1. Taylor-Young (l’approximation locale, sans contrôle sur l’intervalle)

### Formule (au voisinage de \(a\))
Si \(f\) est \(n\) fois dérivable en \(a\) (la dérivée \(n\)-ième existe, pas forcément continue) :
\[
f(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \dots + \frac{f^{(n)}(a)}{n!}(x-a)^n + o\big((x-a)^n\big)
\]
Le \(o\big((x-a)^n\big)\) signifie une erreur négligeable devant \((x-a)^n\) quand \(x\to a\).

### Quand l’utiliser ?
- **Calculs de limites** (levée d’indétermination)
- **Développements limités** (équivalents)
- **Étude locale** (tangente, courbure, points d’inflexion)

### Exemple typique MPSI
Calculer \(\lim_{x\to 0} \frac{\sin x - x}{x^3}\).

On sait : \(\sin x = x - \frac{x^3}{6} + o(x^3)\).

Alors :
\[
\frac{\sin x - x}{x^3} = \frac{-\frac{x^3}{6} + o(x^3)}{x^3} = -\frac16 + o(1) \to -\frac16
\]

[Detail sur le calcul](taylor-young.md)

👉 **Taylor-Young est idéale ici** car on travaille au voisinage de 0, pas besoin d’un encadrement précis sur un intervalle.

---

## 2. Taylor-Lagrange (contrôle global avec reste explicite)

### Formule (sur \([a,x]\) ou \([x,a]\))
Si \(f\) est \(n+1\) fois dérivable sur \([a,b]\) avec \(f^{(n+1)}\) **continue** (ou au moins existante, selon l’énoncé), alors il existe \(c\) strictement entre \(a\) et \(x\) tel que :
\[
f(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x-a)^k + \frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}
\]

### Quand l’utiliser ?
- **Majoration d’erreur** (quand on veut une inégalité, pas seulement un équivalent)
- **Convergence de méthodes numériques** (méthode d’Euler, Newton)
- **Inégalités** (ex: \(|\sin x - x| \le \frac{|x|^3}{6}\))

### Exemple typique MPSI
Montrer que pour tout \(x \ge 0\) :
\[
\left| e^x - \left(1 + x + \frac{x^2}{2}\right) \right| \le \frac{x^3}{6} e^x
\]

Avec Taylor-Lagrange à l’ordre 2 (\(n=2\)) pour \(f(t)=e^t\) entre \(0\) et \(x\) :
\[
e^x = 1 + x + \frac{x^2}{2} + \frac{e^c}{6}x^3
\]
avec \(c\in]0,x[\). Comme \(e^c \le e^x\), on a bien la majoration.

👉 **Taylor-Lagrange donne un vrai encadrement**, pas seulement un \(o()\).

---

## 3. Taylor avec reste intégral (le plus précis, mais plus lourd)

### Formule
Si \(f\) est \(n+1\) fois dérivable sur \([a,b]\) avec \(f^{(n+1)}\) **continue** (donc intégrable) :
\[
f(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x-a)^k + \int_a^x \frac{(x-t)^n}{n!} f^{(n+1)}(t) \, dt
\]

### Quand l’utiliser ?
- Pour **démontrer des résultats théoriques** (formule de Taylor-Lagrange elle-même se déduit de celle-ci)
- Quand on a besoin d’une expression **exacte** de l’erreur (pas seulement une majoration)
- En **analyse numérique** (erreur des méthodes de quadrature)

### Exemple typique (théorique)
Montrer que \(\ln(1+x) = \int_0^x \frac{dt}{1+t}\) est cohérent avec le développement limité.

Pour \(f(t)=\ln(1+t)\) en \(a=0\) :
\[
\ln(1+x) = 0 + x + \int_0^x (x-t) \cdot \frac{-1}{(1+t)^2} \, dt
\]
(on peut ensuite majorer ou calculer exactement selon le besoin).

👉 **Reste intégral** : lourd pour les calculs en MPSI, mais fondamental en théorie.

---

## 4. Tableau récapitulatif pour choisir

| Formule | Type de résultat | Contrôle de l’erreur | Utilisation typique |
|---------|------------------|----------------------|---------------------|
| **Taylor-Young** | Développement asymptotique | \(o((x-a)^n)\) (pas de valeur explicite) | Limites, équivalents, DL |
| **Taylor-Lagrange** | Égalité + existence d’un \(c\) inconnu | Majoration via \(\sup |f^{(n+1)}|\) | Inégalités, convergence de méthodes |
| **Taylor avec reste intégral** | Égalité exacte | Expression intégrale | Démonstrations théoriques |

---

## 5. Piège classique en MPSI

**Ne pas utiliser Taylor-Young pour une majoration sur un intervalle !**

❌ Faux : \(|\sin x - x| \le \frac{|x|^3}{6}\) en écrivant \(\sin x = x - \frac{x^3}{6} + o(x^3)\)  
✅ Vrai : c’est Taylor-Lagrange qui donne cette inégalité (avec \(c\) entre 0 et \(x\), \(|\cos c| \le 1\)).

**Règle d’or :**
- \(o((x-a)^n)\) → limite locale
- \(\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}\) → encadrement global (si on borne \(f^{(n+1)}\))

---

## 6. Exercice pour t’entraîner (corrigé rapide)

**Question :** Encadrer \(\sqrt{1+x}\) pour \(x \in [0, 1]\) par un polynôme de degré 1, avec une erreur explicite.

**Solution :** Taylor-Lagrange à l’ordre 1 pour \(f(t)=\sqrt{1+t}\) en \(a=0\) :
\[
\sqrt{1+x} = 1 + \frac{x}{2} + \frac{f''(c)}{2} x^2
\]
avec \(c\in]0,x[\). \(f''(t) = -\frac{1}{4(1+t)^{3/2}}\), donc \(|f''(c)| \le \frac14\).

D’où :
\[
1 + \frac{x}{2} - \frac{x^2}{8} \le \sqrt{1+x} \le 1 + \frac{x}{2}
\]
(le signe moins vient de \(f''(c) \le 0\)).

---

Veux-tu que je te donne **un autre exemple** mêlant Taylor et intégration (par exemple pour majorer une intégrale avec reste intégral) ?
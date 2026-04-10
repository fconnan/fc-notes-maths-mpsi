
# Les IPP (Intégrations par parties)

L’**intégration par parties (IPP)** est une technique fondamentale en MPSI. Elle permet de transformer une intégrale « compliquée » en une autre, théoriquement plus simple.

Voici une explication pas à pas, avec la théorie, un moyen mnémotechnique, et des exemples typiques de MPSI.

---

## 1. La formule (à connaître par cœur)

Soient \(u\) et \(v\) deux fonctions **dérivables** sur \([a,b]\), avec \(u'\) et \(v'\) **continues** (ou au moins intégrables). Alors :

\[
\boxed{\int_a^b u(x) \, v'(x) \, dx \;=\; \Big[u(x)\,v(x)\Big]_a^b \;-\; \int_a^b u'(x) \, v(x) \, dx}
\]

Sous forme **d’intégrale indéfinie** (primitives) :
\[
\int u \, dv \;=\; u\,v \;-\; \int v \, du
\]
où \(dv = v'(x)dx\) et \(du = u'(x)dx\).

---

## 2. Comment retenir la formule ? (Astuce mnémotechnique)

> **« Un jour, je Visiterai Des Villes Inconnues »**  
> \( \int u \, dv = uv - \int v \, du \)

Ou la version « produit » :
\[
(uv)' = u'v + uv' \quad\Rightarrow\quad uv' = (uv)' - u'v
\]
Puis on intègre entre \(a\) et \(b\) :
\[
\int_a^b uv' = [uv]_a^b - \int_a^b u'v
\]

---

## 3. Quand utiliser une IPP ?

Tu poses une IPP quand l’intégrale contient **un produit** de deux fonctions, et que :
- L’une des deux s’intègre facilement (pour devenir \(v\))
- L’autre se dérive facilement (pour devenir \(u'\))
- Le nouveau produit \(u' v\) est plus simple que \(uv'\).

Cas classiques :

| Type d’intégrale | Choix de \(u\) | Choix de \(dv\) |
|----------------|---------------|----------------|
| \(\int x^n e^{ax}dx\) | \(x^n\) | \(e^{ax}dx\) |
| \(\int x^n \ln x \, dx\) | \(\ln x\) | \(x^n dx\) |
| \(\int e^{ax} \sin(bx)dx\) | On peut faire deux IPP (par rotation) |
| \(\int \ln x \, dx\) | \(\ln x\) | \(dx\) |

---

## 4. Exemple 1 : classique MPSI

Calculer \(\displaystyle I = \int_0^1 x e^x dx\).

**Choix :**  
- \(u(x) = x\) → \(u'(x) = 1\) (se simplifie)  
- \(dv = e^x dx\) → \(v(x) = e^x\) (s’intègre facilement)

Appliquons :
\[
\int_0^1 \underbrace{x}_{u} \underbrace{e^x dx}_{dv}
= \Big[ x e^x \Big]_0^1 - \int_0^1 1 \cdot e^x dx
\]
\[
= (1\cdot e^1 - 0) - \int_0^1 e^x dx
\]
\[
= e - \big[e^x\big]_0^1 = e - (e - 1) = 1
\]

---

## 5. Exemple 2 : \(\int \ln x \, dx\) (astucieux)

On écrit \(\ln x = 1 \cdot \ln x\).  
Poser \(u = \ln x\), \(dv = 1\cdot dx\).

- \(u = \ln x\) → \(u' = \frac1x\)  
- \(dv = dx\) → \(v = x\)

\[
\int \ln x \, dx = x\ln x - \int x \cdot \frac1x \, dx
= x\ln x - \int 1\, dx
= x\ln x - x + C
\]

---

## 6. Exemple 3 : avec exponentielle et sinus (rotation)

Calculer \(J = \int e^{2x} \sin(3x) dx\).

On pose \(u = \sin(3x)\), \(dv = e^{2x}dx\) → \(du = 3\cos(3x)dx\), \(v = \frac12 e^{2x}\).

\[
J = \frac12 e^{2x}\sin(3x) - \frac32 \int e^{2x} \cos(3x) dx
\]
On note \(K = \int e^{2x}\cos(3x)dx\) et on fait une IPP sur \(K\) avec \(u=\cos(3x), dv=e^{2x}dx\) :

\[
K = \frac12 e^{2x}\cos(3x) + \frac32 \int e^{2x}\sin(3x) dx
= \frac12 e^{2x}\cos(3x) + \frac32 J
\]
On remplace \(K\) dans l’expression de \(J\) :

\[
J = \frac12 e^{2x}\sin(3x) - \frac32 \left( \frac12 e^{2x}\cos(3x) + \frac32 J \right)
\]
\[
J = \frac12 e^{2x}\sin(3x) - \frac34 e^{2x}\cos(3x) - \frac94 J
\]
\[
J + \frac94 J = \frac12 e^{2x}\sin(3x) - \frac34 e^{2x}\cos(3x)
\]
\[
\frac{13}{4} J = \frac{e^{2x}}{4} \big( 2\sin(3x) - 3\cos(3x) \big)
\]
\[
J = \frac{e^{2x}}{13} \big( 2\sin(3x) - 3\cos(3x) \big) + C
\]

---

## 7. Pièges à éviter en MPSI

- **Oublier le crochet** \([uv]_a^b\) : c’est une erreur fréquente.
- **Choisir \(u\) et \(dv\) n’importe comment** : parfois le nouveau produit est plus compliqué.
- **Négliger les conditions** : \(u\) et \(v\) doivent être dérivables, \(u'\) et \(v'\) intégrables (c’est presque toujours vrai en MPSI sur un segment avec des fonctions usuelles).
- **Mal gérer les signes** : la formule est \(uv - \int v\, du\), pas \(uv + \int v\, du\).

---

## 8. Quand l’IPP ne sert à rien ?

Quand le produit ne se simplifie pas après dérivation (ex: \(\int \sqrt{x} \, e^{x^2} dx\) → pas d’IPP miracle, changement de variable ou rien).

---

## 9. Résumé pour tes révisions

| Étape | Action |
|-------|--------|
| 1 | Identifier un produit \(f(x)g(x)\) |
| 2 | Choisir \(u\) (celle qu’on dérive) et \(dv\) (celle qu’on intègre) |
| 3 | Calculer \(du = u'(x)dx\) et \(v = \int dv\) |
| 4 | Appliquer \(\int u\, dv = uv - \int v\, du\) |
| 5 | Simplifier et calculer la nouvelle intégrale (parfois une autre IPP) |

---

Veux-tu que je te donne **un exercice type MPSI corrigé** avec IPP + changement de variable pour t’entraîner ?

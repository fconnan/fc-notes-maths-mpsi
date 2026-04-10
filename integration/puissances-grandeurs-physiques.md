# Les puissances sur les grandeurs physique

Tu cherches à comprendre le **sens physique** des puissances (carré, cube, etc.) appliquées aux unités.

Voici une synthèse structurée pour t’aider à y voir clair.

---

## 1. Les « bonnes » puissances (qui tombent juste)

Quand on élève une unité à une puissance, on obtient généralement une nouvelle grandeur **extensive** (qui dépend de la
taille du système) ou **intensive** (qui n’en dépend pas). En voici une liste par catégorie.

### **Longueur (m)**

- **m²** → surface (ex: aire d’un carré)
- **m³** → volume
- **m⁴** → moment d’inertie géométrique (en résistance des matériaux : \(I = \int y^2 dA\)), sans sens physique immédiat
  en mécanique du point

### **Temps (s)**

- **s²** → accélération apparaît en \(m/s^2\) (donc \(s^{-2}\) pour l’unité seule, mais \(s^2\) peut apparaître dans des
  constantes, voir plus bas)
- **s³** → rare seul, mais \(s^3\) apparait par exemple dans la constante de Hubble inverse (cosmologie) : \(1/H_0 \sim
  14 \text{ Ga} \rightarrow 14\times 10^9\) ans en secondes, et \(H_0\)en \(s^{-1}\), donc \(H_0^{-1}\) en \(s\).

Cependant, une **seconde seule au carré** n’a pas de sens physique simple : ce n’est pas une durée au carré d’un
intervalle de temps, mais une unité qui n’apparait qu’associée à d’autres unités.

### **Masse (kg)**

- **kg²** → n’a pas de sens usuel (sauf en physique des particules dans certains couplages exotiques). On évite.

### **Vitesse (m/s)** – grandeur composée, pas fondamentale

- \((m/s)^2 = m^2/s^2\) → **énergie cinétique massique** (par unité de masse) : \(e_c = \frac12 v^2\) donne des \(J/kg =
  m^2/s^2\).
- C’est aussi l’unité de la **constante des gaz parfaits** (\(R = 8,314\ \mathrm{J.mol^{-1}.K^{-1}}\)) mais ici le
  \(m^2/s^2\) est caché dans le Joule (\(J = kg\cdot m^2/s^2\)).

### **Accélération (m/s²)**

- \((m/s^2)^2 = m^2/s^4\) → pas de grandeur usuelle en mécanique classique.

### **Fréquence (Hz = s⁻¹)**

- \(s^{-2}\) → accélération angulaire en \(rad/s^2\) (mais \(rad\) est sans dimension). En vibration, \(s^{-2}\)
  apparait dans \(\omega^2\) avec \(\omega\) en \(s^{-1}\).

---

## 2. Les puissances des unités composées utiles

### **Surface × temps**

- \(m^2\cdot s\) → **constante de diffusion** (loi de Fick) : \(D\) en \(m^2/s\) (c’est \(m^2\cdot s^{-1}\), donc
  l’inverse de \(s\)).

### **Volume × densité** → \(m^3 \cdot kg/m^3 = kg\) (masse), pas de puissance pure

### **Énergie (\(J = kg\cdot m^2/s^2\))**

- \(J^2\) → en physique statistique : \(\langle E^2 \rangle\) variance de l’énergie, cela a du sens (quantité \(\neq\)
  unité physique nouvelle). L’unité \(J^2\) est correcte mais rare.
- \(J\cdot s\) → **action** (constante de Planck \(h\), \(6,626\times 10^{-34}\ J\cdot s\)).
- \(J/s = W\) → puissance.

### **Puissance (\(W = J/s = kg\cdot m^2/s^3\))**

- \(W^2\) n’a pas de sens simple.

---

## 3. Grandeurs sans dimension (puissances sans conséquence)

Ce sont les **nombres purs** : angle (rad), rendement, coefficient de frottement, nombre de Reynolds, etc. Leur unité
est \(1\) (et \(1^n = 1\)).  
Exemple : \(rad^2\) n’a pas de sens physique car \(rad\) est sans dimension. On peut écrire \(\theta^2\)
mathématiquement, mais l’unité reste \(1\).

---

## 4. Ce qui **n’a pas de sens** physique (à éviter)

### **Seconde seule au carré (\(s^2\))**

Aucune grandeur de la physique usuelle ne se mesure en \(s^2\) **seule**. Pourquoi ?  
Car une durée \(T\) est un scalaire, \(T^2\) n’est pas une durée au carré d’un intervalle (pas d’espace-temps euclidien
en relativité restreinte où \((ct)^2\) apparait mais avec \(c\) pour homogénéiser à une longueur).  
En mécanique classique, \(s^2\) apparait forcément multiplié par \(m\) (\(m/s^2\)), \(kg\) (\(kg\cdot s^2\) : raideur
inverse ? non, raideur \(k\) en \(N/m = kg/s^2\), donc \(1/k\) en \(s^2/kg\)… encore une fois \(s^2\) associé à une
autre unité).

Donc **\(s^2\) seul n’a pas de réalité mesurable**. C’est comme demander « un mètre au carré de temps » : aucun sens.

### **Seconde au cube (\(s^3\))**

Pareil : n’existe jamais seul. Apparaît combiné à d’autres unités, par exemple en mécanique des fluides : débit
volumique \(Q\) en \(m^3/s\), donc \(s^3\) n’apparaitrait que pour \(1/Q\) (mais avec des \(m^3\) au numérateur).

### **Masse au carré (\(kg^2\))**

N’a pas de sens en physique classique. En physique des particules, on utilise parfois \(GeV^2\) (équivalent à \(kg^2\)
via \(E=mc^2\)) mais c’est une convention d’unité naturelle.

### **Température au carré (\(K^2\))**

Aucune grandeur usuelle. En rayonnement du corps noir, la loi de Stefan-Boltzmann donne \(P = \sigma T^4\) : c’est
\(T^4\), pas \(T^2\). \(T^2\) seul n’a pas de sens physique.

---

## 5. Règle d’or (pour la MPSI)

> **Une grandeur physique a du sens si elle s’exprime comme produit de puissances entières (positives ou négatives) des
> 7 unités de base (kg, m, s, A, K, mol, cd) et qu’elle correspond à une observable mesurable.**

- Les puissances paires ou impaires n’ont pas de signification particulière en soi.
- Ce qui compte, c’est l’homogénéité : dans une équation physique, les deux membres doivent avoir la même unité de
  mesure, éventuellement avec des puissances fractionnaires (ex: \(\sqrt{m}\) n’existe pas en physique classique, sauf
  \(\sqrt{kg\cdot m^2/s^2} = \sqrt{J}\) pour une vitesse RMS, mais c’est une grandeur dérivée).

---

## 6. Exemples supplémentaires utiles pour toi

| Grandeur                      | Unité                          | Explication                                              |
| ----------------------------- | ------------------------------ | -------------------------------------------------------- |
| Surface                       | \(m^2\)                        | Aire                                                     |
| Volume                        | \(m^3\)                        | Capacité                                                 |
| Vitesse angulaire             | \(s^{-1}\)                     | \(\omega = d\theta/dt\)                                  |
| Accélération angulaire        | \(s^{-2}\)                     | \(\alpha = d\omega/dt\)                                  |
| Moment d’inertie              | \(kg\cdot m^2\)                | \(I = \sum m_i r_i^2\)                                   |
| Énergie cinétique de rotation | \(J = kg\cdot m^2/s^2\)        | \(\frac12 I \omega^2\)                                   |
| Constante de raideur          | \(kg/s^2\)                     | \(k = F/x\)                                              |
| Résistance électrique         | \(kg\cdot m^2/(s^3\cdot A^2)\) | \(\Omega\) (loi d’Ohm)                                   |
| Conductivité thermique        | \(kg\cdot m/(s^3\cdot K)\)     | \(\lambda\) dans \(\vec{j}_Q = -\lambda \vec{\nabla}T\) |
| Viscosité dynamique           | \(kg/(m\cdot s)\)              | \(\eta\) dans \(\tau = \eta \dot{\gamma}\)               |
| Diffusivité thermique         | \(m^2/s\)                      | \(\alpha = \lambda/(\rho c_p)\)                          |

---

### **Conclusion pour ton examen / tes révisions :**

- \(m^2\), \(m^3\) : OK (surface, volume)
- \(s^2\) seul : pas de sens (mais \(s^{-2}\) existe : accélération angulaire)
- \(s^3\) seul : pas de sens
- \(kg^2\), \(K^2\) : pas de sens physique usuel
- Toute unité élevée à une puissance **négative** a souvent du sens (\(s^{-1}\) = fréquence, \(s^{-2}\) = accélération
  angulaire, \(m^{-1}\) = nombre d’onde, etc.)

Si tu veux, je peux te faire un tableau complet des unités de base et dérivées avec les puissances qui apparaissent
naturellement en mécanique, électricité, thermodynamique.

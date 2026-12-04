---
tittel: Skalarprodukt og vektorprodukt
rekkefølge: 1
---
Skalarproduktet gir vinkler og avgjør om vektorer står vinkelrett på hverandre. Vektorproduktet gir en vektor som står vinkelrett på begge, og lengden er arealet av parallellogrammet de utspenner.

## Regler
- **Lengde og skalarprodukt**: $$|[x, y, z]| = \sqrt{x^2 + y^2 + z^2} \qquad \vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2 + z_1 z_2 = |\vec{u}|\,|\vec{v}|\cos v$$
- **Vektorprodukt**: $$[x_1, y_1, z_1] \times [x_2, y_2, z_2] = \left[y_1 z_2 - z_1 y_2,\; z_1 x_2 - x_1 z_2,\; x_1 y_2 - y_1 x_2\right]$$
- **Areal**: $$A_{\text{parallellogram}} = \left|\vec{u} \times \vec{v}\right| \qquad A_{\text{trekant}} = \frac{1}{2}\left|\overrightarrow{AB} \times \overrightarrow{AC}\right|$$
- **Volum**: $$V_{\text{pyramide}} = \frac{1}{6}\left|\left(\overrightarrow{AB} \times \overrightarrow{AC}\right) \cdot \overrightarrow{AD}\right|$$
- **Avstand fra punkt** $C$ **til linje gjennom** $A$ **og** $B$: $$d = \frac{\left|\overrightarrow{AC} \times \overrightarrow{AB}\right|}{\left|\overrightarrow{AB}\right|}$$

## Nøkkelpunkter
- $\vec{u} \times \vec{v}$ står vinkelrett på både $\vec{u}$ og $\vec{v}$. Sjekk svaret med skalarprodukt lik null.
- $\vec{u} \times \vec{v} = -\vec{v} \times \vec{u}$. Rekkefølgen endrer bare fortegnet.
- Pyramide med trekantet grunnflate: $\frac{1}{6}$ av volumet av parallellepipedet.
- Bruk CAS på del 2, men vis hvilke vektorer du regner med.

## Eksamensoppgaver
### eksamen-1: Volum, areal og avstand i en pyramide
- eksamen: R2 vår 2023
- dato: 2023-05-24
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V23_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Punktene $A(0, 0, 0)$, $B(4, 0, 0)$, $C(2, 3, 0)$ og $T(0, 0, 6)$ danner en pyramide. Regn ut volumet av pyramiden.

##### Hint
Grunnflaten $ABC$ ligger i $xy$-planet, og høyden er 6.

##### Løsning
$$A_{ABC} = \frac{1}{2} \cdot 4 \cdot 3 = 6 \qquad V = \frac{1}{3} \cdot 6 \cdot 6 = 12$$

#### b)
Regn ut arealet av trekant $BCT$.

##### Hint
Regn ut $\overrightarrow{BC} \times \overrightarrow{BT}$.

##### Løsning
$$\overrightarrow{BC} = [-2, 3, 0] \qquad \overrightarrow{BT} = [-4, 0, 6]$$
$$\overrightarrow{BC} \times \overrightarrow{BT} = [18, 12, 12] = 6[3, 2, 2]$$
$$A_{BCT} = \frac{1}{2} \cdot 6\sqrt{9 + 4 + 4} = 3\sqrt{17}$$

#### c)
Bestem avstanden fra $A$ til planet gjennom $B$, $C$ og $T$.

##### Hint
Bruk volumet: $V = \frac{1}{3} \cdot A_{BCT} \cdot d$.

##### Løsning
$$12 = \frac{1}{3} \cdot 3\sqrt{17} \cdot d \quad\Rightarrow\quad d = \frac{12}{\sqrt{17}} = \frac{12\sqrt{17}}{17}$$

### eksamen-2: Trekant, linje og plan
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 4
- poeng: 8
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING

#### a)
Gitt punktene $A(1, 0, 1)$, $B(3, 1, 1)$ og $C(1, 2, 0)$. Bestem arealet av trekant $ABC$.

##### Hint
$A = \frac{1}{2}\left|\overrightarrow{AB} \times \overrightarrow{AC}\right|$.

##### Løsning
$$\overrightarrow{AB} = [2, 1, 0] \qquad \overrightarrow{AC} = [0, 2, -1]$$
$$\overrightarrow{AB} \times \overrightarrow{AC} = [-1, 2, 4] \qquad A = \frac{1}{2}\sqrt{1 + 4 + 16} = \frac{\sqrt{21}}{2}$$

#### b)
Bestem avstanden fra $C$ til linja gjennom $A$ og $B$.

##### Hint
Arealet er også $\frac{1}{2} \cdot |AB| \cdot d$.

##### Løsning
$$\frac{\sqrt{21}}{2} = \frac{1}{2}\sqrt{5} \cdot d \quad\Rightarrow\quad d = \frac{\sqrt{21}}{\sqrt{5}} = \frac{\sqrt{105}}{5}$$

#### c)
$A$, $B$ og $C$ ligger i planet $\alpha$. Lag en parameterframstilling for linja $\ell$ som går gjennom $P(1, -2, 3)$ og står vinkelrett på $\alpha$.

##### Hint
En normalvektor til $\alpha$ er en retningsvektor for $\ell$.

##### Løsning
$$\ell: \begin{cases} x = 1 - t \\ y = -2 + 2t \\ z = 3 + 4t \end{cases}$$

#### d)
En linje $m$ går gjennom $P$, er parallell med $\alpha$ og skjærer $z$-aksen i punktet $D$. Bestem koordinatene til $D$.

##### Hint
$D = (0, 0, s)$. $\overrightarrow{PD}$ må stå vinkelrett på normalvektoren $[-1, 2, 4]$.

##### Løsning
$$\overrightarrow{PD} = [-1, 2, s - 3] \qquad [-1, 2, s - 3] \cdot [-1, 2, 4] = 1 + 4 + 4s - 12 = 4s - 7 = 0$$
$$s = \frac{7}{4} \qquad D = \left(0, 0, \frac{7}{4}\right)$$

## Øvingsoppgaver
### oving-1: Lengde, skalarprodukt og vinkel
- nivå: lett

#### a)
$\vec{u} = [1, 2, 2]$ og $\vec{v} = [3, 0, -4]$. Finn $|\vec{u}|$, $\vec{u} \cdot \vec{v}$ og vinkelen mellom vektorene.

##### Hint
$|\vec{v}| = 5$.

##### Løsning
$$|\vec{u}| = \sqrt{1 + 4 + 4} = 3 \qquad \vec{u} \cdot \vec{v} = 3 + 0 - 8 = -5$$
$$\cos v = \frac{-5}{3 \cdot 5} = -\frac{1}{3} \quad\Rightarrow\quad v \approx 109{,}5^{\circ}$$

### oving-2: Vektorprodukt og areal
- nivå: middels

#### a)
Regn ut $[1, 2, 0] \times [0, 1, 3]$, kontroller at svaret står vinkelrett på begge vektorene, og finn arealet av parallellogrammet de utspenner.

##### Hint
Bruk formelen koordinat for koordinat.

##### Løsning
$$[1, 2, 0] \times [0, 1, 3] = [2 \cdot 3 - 0 \cdot 1,\; 0 \cdot 0 - 1 \cdot 3,\; 1 \cdot 1 - 2 \cdot 0] = [6, -3, 1]$$
Kontroll: $[6, -3, 1] \cdot [1, 2, 0] = 6 - 6 = 0$ og $[6, -3, 1] \cdot [0, 1, 3] = -3 + 3 = 0$.
$$A = \sqrt{36 + 9 + 1} = \sqrt{46}$$

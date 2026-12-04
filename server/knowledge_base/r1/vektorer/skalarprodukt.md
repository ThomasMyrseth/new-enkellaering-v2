---
tittel: Skalarprodukt
rekkefølge: 2
---
Skalarproduktet av to vektorer er et tall. Det knytter sammen koordinatene, lengdene og vinkelen mellom vektorene, og det er null når vektorene står vinkelrett på hverandre.

## Regler
- **Skalarprodukt på koordinatform**: $$[x_1, y_1] \cdot [x_2, y_2] = x_1 x_2 + y_1 y_2$$
- **Skalarprodukt og vinkel**: $$\vec{u} \cdot \vec{v} = |\vec{u}|\,|\vec{v}|\cos v$$
- **Ortogonale vektorer** ($\vec{u}, \vec{v} \neq \vec{0}$): $$\vec{u} \perp \vec{v} \;\Leftrightarrow\; \vec{u} \cdot \vec{v} = 0$$
- **Lengde**: $$\vec{u} \cdot \vec{u} = |\vec{u}|^2$$

## Nøkkelpunkter
- Fortegnet avslører vinkelen: positivt gir spiss vinkel, null gir rett vinkel og negativt gir stump vinkel.
- Vinkelen ved $A$ i en trekant: bruk vektorer som starter i $A$, altså $\overrightarrow{AB}$ og $\overrightarrow{AC}$.
- Like lange vektorer: sett $\left|\overrightarrow{AB}\right|^2 = \left|\overrightarrow{AC}\right|^2$, så slipper du kvadratrøtter.
- En rett vinkel i $C$ krever $\overrightarrow{CA} \cdot \overrightarrow{CB} = 0$. Sjekk at punktene ikke ligger på linje.

## Eksamensoppgaver
### eksamen-3: Rett vinkel og like lange sider
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 7
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
Gitt punktene $A(2, 1)$, $B(6, 4)$ og $C(-2, a)$. Bestem $a$ slik at $\angle BAC = 90^{\circ}$.

##### Hint
$\overrightarrow{AB} \cdot \overrightarrow{AC} = 0$.

##### Løsning
$$\overrightarrow{AB} = [4, 3] \qquad \overrightarrow{AC} = [-4, a - 1]$$
$$-16 + 3(a - 1) = 0 \quad\Rightarrow\quad a = \frac{19}{3}$$

#### b)
Bestem $a$ slik at $\left|\overrightarrow{AB}\right| = \left|\overrightarrow{AC}\right|$.

##### Hint
Kvadrer begge lengdene.

##### Løsning
$$\left|\overrightarrow{AB}\right|^2 = 16 + 9 = 25 \qquad \left|\overrightarrow{AC}\right|^2 = 16 + (a - 1)^2$$
$$(a - 1)^2 = 9 \quad\Rightarrow\quad a = 4 \;\text{eller}\; a = -2$$

### eksamen-4: Punkt med parameter
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Gitt punktene $A(1, 2)$, $B(5, 4)$ og $C(2 + t, 3t)$ der $t \in \mathbb{R}$. Bestem $t$ slik at $A$, $B$ og $C$ ligger på en rett linje.

##### Hint
$\overrightarrow{AC}$ må være parallell med $\overrightarrow{AB}$.

##### Løsning
$$\overrightarrow{AB} = [4, 2] \qquad \overrightarrow{AC} = [1 + t,\; 3t - 2]$$
$$(1 + t) \cdot 2 - 4(3t - 2) = 0 \quad\Rightarrow\quad 10 - 10t = 0 \quad\Rightarrow\quad t = 1$$

#### b)
Bestem $t$ slik at $A$, $B$ og $C$ danner en trekant der $\angle C = 90^{\circ}$.

##### Hint
$\overrightarrow{CA} \cdot \overrightarrow{CB} = 0$.

##### Løsning
$$\overrightarrow{CA} = [-1 - t,\; 2 - 3t] \qquad \overrightarrow{CB} = [3 - t,\; 4 - 3t]$$
$$(-1 - t)(3 - t) + (2 - 3t)(4 - 3t) = 10t^2 - 20t + 5 = 0$$
$$t^2 - 2t + \frac{1}{2} = 0 \quad\Rightarrow\quad t = 1 \pm \frac{\sqrt{2}}{2}$$
Ingen av verdiene er $t = 1$, så punktene danner en trekant.

## Øvingsoppgaver
### oving-3: Vinkel mellom vektorer
- nivå: middels

#### a)
Finn vinkelen mellom $\vec{u} = [1, 2]$ og $\vec{v} = [3, 1]$.

##### Hint
$\cos v = \frac{\vec{u} \cdot \vec{v}}{|\vec{u}|\,|\vec{v}|}$.

##### Løsning
$$\cos v = \frac{3 + 2}{\sqrt{5} \cdot \sqrt{10}} = \frac{5}{\sqrt{50}} = \frac{1}{\sqrt{2}} \quad\Rightarrow\quad v = 45^{\circ}$$

### oving-4: Nærmeste punkt på en linje
- nivå: vanskelig

#### a)
En linje går gjennom $A(1, 2)$ og har retningsvektor $\vec{r} = [2, 1]$. Finn punktet $P$ på linja som ligger nærmest $Q(6, 1)$, og avstanden $|PQ|$.

##### Hint
Skriv $P = (1 + 2t,\; 2 + t)$. Nærmeste punkt gir $\overrightarrow{PQ} \perp \vec{r}$.

##### Løsning
$$\overrightarrow{PQ} = [5 - 2t,\; -1 - t]$$
$$\overrightarrow{PQ} \cdot [2, 1] = 10 - 4t - 1 - t = 9 - 5t = 0 \quad\Rightarrow\quad t = \frac{9}{5}$$
$$P = \left(\frac{23}{5}, \frac{19}{5}\right) \qquad \overrightarrow{PQ} = \left[\frac{7}{5}, -\frac{14}{5}\right]$$
$$|PQ| = \frac{7}{5}\sqrt{1 + 4} = \frac{7\sqrt{5}}{5}$$

---
tittel: Skalarprodukt
rekkefølge: 2
---
Skalarproduktet av to vektorer er et tall. Det knytter sammen koordinatene, lengdene og vinkelen mellom vektorene, og det er null når vektorene står vinkelrett på hverandre.

## Regler
- **Skalarprodukt på koordinatform**: $$[x_1, y_1] \cdot [x_2, y_2] = x_1 x_2 + y_1 y_2$$

  Gang $x$-koordinatene med hverandre, gang $y$-koordinatene med hverandre, og legg sammen. Svaret er et tall, ikke en vektor. Det er derfor det heter skalarprodukt: en skalar er et tall.

  Eksempel:

  $$[3, -2] \cdot [4, 5] = 12 - 10 = 2 \qquad [2, 1] \cdot [-1, 2] = -2 + 2 = 0$$

  Det siste skalarproduktet er 0, så de to vektorene står vinkelrett på hverandre.

  Vanlig feil: å skrive svaret som en vektor, for eksempel $[12, -10]$.
- **Skalarprodukt og vinkel**: $$\vec{u} \cdot \vec{v} = |\vec{u}|\,|\vec{v}|\cos v$$

  $v$ er vinkelen mellom vektorene når begge starter i samme punkt, og $0^{\circ} \leq v \leq 180^{\circ}$. Formelen følger av cosinussetningen i trekanten som $\vec{u}$, $\vec{v}$ og $\vec{u} - \vec{v}$ danner. Bruk den til å finne vinkelen: regn ut skalarproduktet med koordinater, og løs for $\cos v$.

  Eksempel: $\vec{u} = \left[1, \sqrt{3}\right]$ og $\vec{v} = [2, 0]$ har $\vec{u} \cdot \vec{v} = 2$, $|\vec{u}| = 2$ og $|\vec{v}| = 2$:

  $$\cos v = \frac{2}{2 \cdot 2} = \frac{1}{2} \quad\Rightarrow\quad v = 60^{\circ}$$

  Omvendt: er $|\vec{u}| = 3$, $|\vec{v}| = 4$ og $v = 120^{\circ}$, så er $\vec{u} \cdot \vec{v} = 3 \cdot 4 \cdot \left(-\frac{1}{2}\right) = -6$.

  Vanlig feil: å bruke vektorer som ikke starter i samme punkt. Da får du $180^{\circ} - v$.
- **Ortogonale vektorer** ($\vec{u}, \vec{v} \neq \vec{0}$): $$\vec{u} \perp \vec{v} \;\Leftrightarrow\; \vec{u} \cdot \vec{v} = 0$$

  Ortogonal betyr vinkelrett. Siden $\cos 90^{\circ} = 0$, er skalarproduktet 0 når vektorene står vinkelrett på hverandre. Omvendt: er skalarproduktet 0 og ingen av vektorene er nullvektoren, må $\cos v = 0$, altså $v = 90^{\circ}$. Bruk dette til å finne ukjente i oppgaver med rette vinkler.

  Eksempel: Bestem $t$ slik at $[t, 2] \perp [3, -6]$:

  $$3t - 12 = 0 \quad\Rightarrow\quad t = 4$$

  Tips: $[a, b]$ står alltid vinkelrett på $[-b, a]$, for eksempel $[3, 4]$ og $[-4, 3]$.

  Vanlig feil: å blande med parallelle vektorer, der den ene er et tall ganger den andre.
- **Lengde**: $$\vec{u} \cdot \vec{u} = |\vec{u}|^2$$

  For $\vec{u} = [x, y]$ er $\vec{u} \cdot \vec{u} = x^2 + y^2$, som er lengden i andre. Vinkelformelen gir det samme, fordi vinkelen mellom $\vec{u}$ og seg selv er $0^{\circ}$ og $\cos 0^{\circ} = 1$. Regelen lar deg regne ut lengder også når vektorene ikke er gitt med koordinater.

  Eksempel: $|\vec{a}| = 3$, $|\vec{b}| = 2$ og $\vec{a} \cdot \vec{b} = 1$:

  $$\left|\vec{a} + \vec{b}\right|^2 = \left(\vec{a} + \vec{b}\right) \cdot \left(\vec{a} + \vec{b}\right) = 9 + 2 \cdot 1 + 4 = 15$$

  Altså er $\left|\vec{a} + \vec{b}\right| = \sqrt{15}$.

  Vanlig feil: å tro at $\left|\vec{a} + \vec{b}\right| = |\vec{a}| + |\vec{b}|$. Det gjelder bare når vektorene har samme retning.

## Nøkkelpunkter
- Fortegnet avslører vinkelen: positivt gir spiss vinkel, null gir rett vinkel og negativt gir stump vinkel.

  Lengdene $|\vec{u}|$ og $|\vec{v}|$ er positive. Fortegnet til $\vec{u} \cdot \vec{v}$ er derfor det samme som fortegnet til $\cos v$. Cosinus er positiv for vinkler under $90^{\circ}$, null for $90^{\circ}$ og negativ for vinkler over $90^{\circ}$. Du kan altså avgjøre typen vinkel uten å regne den ut.

  Eksempel:

  $$[2, 3] \cdot [4, -1] = 8 - 3 = 5 > 0 \qquad [1, 2] \cdot [3, -2] = 3 - 4 = -1 < 0$$

  Den første vinkelen er spiss, og den andre er stump.

  Vanlig feil: å tro at et negativt skalarprodukt gir en negativ vinkel. Vinkelen er alltid mellom $0^{\circ}$ og $180^{\circ}$.
- Vinkelen ved $A$ i en trekant: bruk vektorer som starter i $A$, altså $\overrightarrow{AB}$ og $\overrightarrow{AC}$.

  Vinkelformelen gir vinkelen mellom to vektorer som starter i samme punkt. Snur du den ene vektoren, får du nabovinkelen, $180^{\circ}$ minus den riktige.

  Eksempel: $A(0, 0)$, $B(4, 0)$ og $C(1, 3)$. Da er $\overrightarrow{AB} = [4, 0]$ og $\overrightarrow{AC} = [1, 3]$:

  $$\cos A = \frac{4}{4 \cdot \sqrt{10}} = \frac{1}{\sqrt{10}} \quad\Rightarrow\quad A \approx 71{,}6^{\circ}$$

  Bruker du $\overrightarrow{BA} = [-4, 0]$ i stedet, får du $\cos v = -\frac{1}{\sqrt{10}}$ og $v \approx 108{,}4^{\circ}$. Det er nabovinkelen.

  Vanlig feil: å bruke $\overrightarrow{BA}$ eller $\overrightarrow{CA}$ når vinkelen ved $A$ skal finnes.
- Like lange vektorer: sett $\left|\overrightarrow{AB}\right|^2 = \left|\overrightarrow{AC}\right|^2$, så slipper du kvadratrøtter.

  Lengder er aldri negative. Derfor er to lengder like nøyaktig når kvadratene er like. Kvadratet av en lengde er $x^2 + y^2$, uten rottegn, og likningen blir enklere å løse.

  Slik gjør du det: regn ut begge vektorene, skriv opp kvadratet av lengdene, sett dem like, og løs.

  Eksempel: $A(1, 1)$, $B(4, 5)$ og $C(a, 1)$. Da er $\left|\overrightarrow{AB}\right|^2 = 9 + 16 = 25$ og $\left|\overrightarrow{AC}\right|^2 = (a - 1)^2$:

  $$(a - 1)^2 = 25 \quad\Rightarrow\quad a = 6 \;\text{ eller }\; a = -4$$

  Vanlig feil: å glemme den negative roten, slik at du bare finner én av løsningene.
- En rett vinkel i $C$ krever $\overrightarrow{CA} \cdot \overrightarrow{CB} = 0$. Sjekk at punktene ikke ligger på linje.

  Vinkelen i $C$ er mellom vektorene som starter i $C$. Derfor bruker du $\overrightarrow{CA}$ og $\overrightarrow{CB}$. Skalarproduktet blir også 0 hvis $C$ faller sammen med $A$ eller $B$, fordi en av vektorene da er nullvektoren. Da finnes det ingen trekant. Sjekk derfor at løsningen gir tre punkter som ikke ligger på linje.

  Eksempel: $A(0, 0)$, $B(4, 0)$ og $C(t, 2)$:

  $$[-t, -2] \cdot [4 - t, -2] = t^2 - 4t + 4 = (t - 2)^2 = 0$$

  Det gir $t = 2$ og $C = (2, 2)$, som ikke ligger på linjen gjennom $A$ og $B$. Med $C(t, 0)$ ville likningen gitt $t = 0$ eller $t = 4$, altså $C = A$ eller $C = B$. Det er ingen trekant.

  Vanlig feil: å bruke $\overrightarrow{AB}$ og $\overrightarrow{AC}$. Da regner du på vinkelen i $A$, ikke i $C$.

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
- regel: ortogonale-vektorer, lengde, skalarprodukt-pa-koordinatform

#### a)
Gitt punktene $A(2, 1)$, $B(6, 4)$ og $C(-2, a)$. Bestem $a$ slik at $\angle BAC = 90^{\circ}$.

##### Hint
$\overrightarrow{AB} \cdot \overrightarrow{AC} = 0$.

##### Løsning
$$\overrightarrow{AB} = [4, 3] \qquad \overrightarrow{AC} = [-4, a - 1]$$
$$-16 + 3(a - 1) = 0 \quad\Rightarrow\quad a = \frac{19}{3}$$

##### Svar
løsninger: 19/3

#### b)
Bestem $a$ slik at $\left|\overrightarrow{AB}\right| = \left|\overrightarrow{AC}\right|$.

##### Hint
Kvadrer begge lengdene.

##### Løsning
$$\left|\overrightarrow{AB}\right|^2 = 16 + 9 = 25 \qquad \left|\overrightarrow{AC}\right|^2 = 16 + (a - 1)^2$$
$$(a - 1)^2 = 9 \quad\Rightarrow\quad a = 4 \;\text{eller}\; a = -2$$

##### Svar
løsninger: 4; -2

### eksamen-4: Punkt med parameter
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING
- regel: ortogonale-vektorer, skalarprodukt-pa-koordinatform

#### a)
Gitt punktene $A(1, 2)$, $B(5, 4)$ og $C(2 + t, 3t)$ der $t \in \mathbb{R}$. Bestem $t$ slik at $A$, $B$ og $C$ ligger på en rett linje.

##### Hint
$\overrightarrow{AC}$ må være parallell med $\overrightarrow{AB}$.

##### Løsning
$$\overrightarrow{AB} = [4, 2] \qquad \overrightarrow{AC} = [1 + t,\; 3t - 2]$$
$$(1 + t) \cdot 2 - 4(3t - 2) = 0 \quad\Rightarrow\quad 10 - 10t = 0 \quad\Rightarrow\quad t = 1$$

##### Svar
løsninger: 1

#### b)
Bestem $t$ slik at $A$, $B$ og $C$ danner en trekant der $\angle C = 90^{\circ}$.

##### Hint
$\overrightarrow{CA} \cdot \overrightarrow{CB} = 0$.

##### Løsning
$$\overrightarrow{CA} = [-1 - t,\; 2 - 3t] \qquad \overrightarrow{CB} = [3 - t,\; 4 - 3t]$$
$$(-1 - t)(3 - t) + (2 - 3t)(4 - 3t) = 10t^2 - 20t + 5 = 0$$
$$t^2 - 2t + \frac{1}{2} = 0 \quad\Rightarrow\quad t = 1 \pm \frac{\sqrt{2}}{2}$$
Ingen av verdiene er $t = 1$, så punktene danner en trekant.

##### Svar
løsninger: 1 + sqrt(2)/2; 1 - sqrt(2)/2

## Øvingsoppgaver
### oving-3: Vinkel mellom vektorer
- nivå: middels
- regel: skalarprodukt-og-vinkel

#### a)
Finn vinkelen mellom $\vec{u} = [1, 2]$ og $\vec{v} = [3, 1]$.

##### Hint
$\cos v = \frac{\vec{u} \cdot \vec{v}}{|\vec{u}|\,|\vec{v}|}$.

##### Løsning
$$\cos v = \frac{3 + 2}{\sqrt{5} \cdot \sqrt{10}} = \frac{5}{\sqrt{50}} = \frac{1}{\sqrt{2}} \quad\Rightarrow\quad v = 45^{\circ}$$

##### Svar
tall: 45

### oving-4: Nærmeste punkt på en linje
- nivå: vanskelig
- regel: ortogonale-vektorer, skalarprodukt-pa-koordinatform

#### a)
En linje går gjennom $A(1, 2)$ og har retningsvektor $\vec{r} = [2, 1]$. Finn punktet $P$ på linja som ligger nærmest $Q(6, 1)$, og avstanden $|PQ|$.

##### Hint
Skriv $P = (1 + 2t,\; 2 + t)$. Nærmeste punkt gir $\overrightarrow{PQ} \perp \vec{r}$.

##### Løsning
$$\overrightarrow{PQ} = [5 - 2t,\; -1 - t]$$
$$\overrightarrow{PQ} \cdot [2, 1] = 10 - 4t - 1 - t = 9 - 5t = 0 \quad\Rightarrow\quad t = \frac{9}{5}$$
$$P = \left(\frac{23}{5}, \frac{19}{5}\right) \qquad \overrightarrow{PQ} = \left[\frac{7}{5}, -\frac{14}{5}\right]$$
$$|PQ| = \frac{7}{5}\sqrt{1 + 4} = \frac{7\sqrt{5}}{5}$$

##### Svar
[P, x-koordinat] tall: 4,6
[P, y-koordinat] tall: 3,8
[avstanden PQ] uttrykk: 7sqrt(5)/5

## Flervalg
### flervalg-1
- regel: skalarprodukt-pa-koordinatform

Regn ut $[3, -2] \cdot [4, 5]$.

- [x] $2$
  Riktig. $3 \cdot 4 + (-2) \cdot 5 = 12 - 10 = 2$.
- [ ] $[12, -10]$
  Skalarproduktet er et tall, ikke en vektor. Legg sammen produktene: $12 + (-10) = 2$.
- [ ] $22$
  Fortegnsfeil. $(-2) \cdot 5 = -10$, så summen er $12 - 10$.
- [ ] $7$
  Du har ganget på kryss, $3 \cdot 5 + (-2) \cdot 4$. Gang førstekoordinat med førstekoordinat og andrekoordinat med andrekoordinat.

### flervalg-2
- regel: skalarprodukt-og-vinkel

Hva er vinkelen mellom $\vec{u} = [2, 0]$ og $\vec{v} = \left[1, \sqrt{3}\right]$?

- [x] $60^{\circ}$
  Riktig. $\cos v = \frac{2 \cdot 1 + 0}{2 \cdot 2} = \frac{1}{2}$, så $v = 60^{\circ}$.
- [ ] $30^{\circ}$
  $30^{\circ}$ har $\sin v = \frac{1}{2}$. Formelen gir $\cos v = \frac{1}{2}$, og det svarer til $60^{\circ}$.
- [ ] $120^{\circ}$
  $\cos 120^{\circ} = -\frac{1}{2}$. Skalarproduktet er positivt, så vinkelen er spiss.
- [ ] $0{,}5^{\circ}$
  $0{,}5$ er verdien av $\cos v$, ikke vinkelen. Finn vinkelen med $\cos^{-1}$.

### flervalg-3
- regel: skalarprodukt-og-vinkel

To vektorer har $\vec{u} \cdot \vec{v} = -6$. Hva vet du om vinkelen mellom dem?

- [x] Den er stump, mellom $90^{\circ}$ og $180^{\circ}$.
  Riktig. $|\vec{u}|\,|\vec{v}| > 0$, så $\cos v$ har samme fortegn som skalarproduktet. $\cos v < 0$ gir stump vinkel.
- [ ] Den er negativ.
  Vinkelen mellom to vektorer er alltid mellom $0^{\circ}$ og $180^{\circ}$. Et negativt skalarprodukt gir en stump vinkel.
- [ ] Den er spiss.
  Et positivt skalarprodukt gir spiss vinkel. Her er det negativt.
- [ ] Den er $90^{\circ}$.
  Rett vinkel gir skalarprodukt 0, ikke $-6$.

### flervalg-4
- regel: ortogonale-vektorer

For hvilken $k$ står $[k, 3]$ vinkelrett på $[2, -4]$?

- [x] $k = 6$
  Riktig. $[k, 3] \cdot [2, -4] = 2k - 12 = 0$ gir $k = 6$.
- [ ] $k = -6$
  Fortegnsfeil. $3 \cdot (-4) = -12$, så $2k - 12 = 0$ og $k = 6$.
- [ ] $k = -\frac{3}{2}$
  Du har gjort vektorene parallelle i stedet for vinkelrette. Vinkelrett betyr skalarprodukt 0.
- [ ] $k = 12$
  Du har glemt å dele på 2. $2k = 12$ gir $k = 6$.

### flervalg-5
- regel: lengde

$|\vec{a}| = 3$, $|\vec{b}| = 4$ og $\vec{a} \cdot \vec{b} = 0$. Hva er $\left|\vec{a} + \vec{b}\right|$?

- [x] $5$
  Riktig. $\left|\vec{a} + \vec{b}\right|^2 = \vec{a} \cdot \vec{a} + 2\,\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{b} = 9 + 0 + 16 = 25$.
- [ ] $7$
  $\left|\vec{a} + \vec{b}\right| = |\vec{a}| + |\vec{b}|$ gjelder bare når vektorene har samme retning. Her står de vinkelrett.
- [ ] $25$
  $25$ er $\left|\vec{a} + \vec{b}\right|^2$. Ta kvadratroten til slutt.
- [ ] $1$
  Du har trukket fra lengdene. Regn ut $\left(\vec{a} + \vec{b}\right) \cdot \left(\vec{a} + \vec{b}\right)$ og ta kvadratroten.

### flervalg-6
- regel: lengde

$|\vec{a}| = 2$, $|\vec{b}| = 3$ og $\vec{a} \cdot \vec{b} = 3$. Hva er $\left|\vec{a} + \vec{b}\right|$?

- [x] $\sqrt{19}$
  Riktig. $\left|\vec{a} + \vec{b}\right|^2 = 4 + 2 \cdot 3 + 9 = 19$.
- [ ] $5$
  $|\vec{a}| + |\vec{b}|$ gjelder bare når vektorene har samme retning. Bruk $\left|\vec{a} + \vec{b}\right|^2 = \vec{a} \cdot \vec{a} + 2\,\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{b}$.
- [ ] $\sqrt{13}$
  Du har glemt leddet $2\,\vec{a} \cdot \vec{b}$. Det er bare 0 når vektorene står vinkelrett.
- [ ] $4$
  Du har glemt faktoren 2 i $2\,\vec{a} \cdot \vec{b}$. Det gir $4 + 3 + 9 = 16$ i stedet for $4 + 6 + 9 = 19$.

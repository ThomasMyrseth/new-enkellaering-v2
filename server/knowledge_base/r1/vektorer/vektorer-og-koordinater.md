---
tittel: Vektorer på koordinatform
rekkefølge: 1
---
På koordinatform skriver vi en vektor som $[x, y]$. Da blir sum, differanse, lengde og parallellitet ren regning med tall.

## Regler
- **Vektor mellom to punkter**: $$\overrightarrow{AB} = \left[x_B - x_A,\; y_B - y_A\right]$$
- **Lengde**: $$\left|[x, y]\right| = \sqrt{x^2 + y^2}$$
- **Sum og multiplikasjon med tall**: $$[x_1, y_1] + [x_2, y_2] = [x_1 + x_2,\; y_1 + y_2] \qquad t \cdot [x, y] = [tx,\; ty]$$
- **Parallelle vektorer** ($\vec{v} \neq \vec{0}$): $$\vec{u} \parallel \vec{v} \;\Leftrightarrow\; \vec{u} = t\,\vec{v} \text{ for et tall } t$$
- **Vektorkjede**: $$\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{BC} \qquad \overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA}$$

## Nøkkelpunkter
- En vektor kan flyttes. Det er bare lengden og retningen som teller.
- Tre punkter ligger på en rett linje når $\overrightarrow{AB} \parallel \overrightarrow{AC}$.
- Uttrykk vektorer ved to gitte vektorer $\vec{a}$ og $\vec{b}$ med en vektorkjede via punkter du kjenner.
- Skriv eksakte lengder: $\sqrt{20} = 2\sqrt{5}$.

## Eksamensoppgaver
### eksamen-1: Vektorer i en trekant
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 8
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
I trekanten $OAB$ ligger $P$ på $OA$ slik at $OP$ er $\frac{3}{4}$ av $OA$, og $R$ ligger på $OB$ slik at $OR$ er $\frac{3}{4}$ av $OB$. La $\vec{a} = \overrightarrow{OA}$ og $\vec{b} = \overrightarrow{OB}$. Uttrykk $\overrightarrow{AB}$ og $\overrightarrow{PR}$ ved $\vec{a}$ og $\vec{b}$.

##### Hint
Gå via $O$: $\overrightarrow{PR} = \overrightarrow{PO} + \overrightarrow{OR}$.

##### Løsning
$$\overrightarrow{AB} = \overrightarrow{AO} + \overrightarrow{OB} = \vec{b} - \vec{a}$$
$$\overrightarrow{PR} = \overrightarrow{PO} + \overrightarrow{OR} = -\frac{3}{4}\vec{a} + \frac{3}{4}\vec{b} = \frac{3}{4}\left(\vec{b} - \vec{a}\right)$$

#### b)
Vis at $\overrightarrow{AB} \parallel \overrightarrow{PR}$.

##### Hint
Sammenlign uttrykkene fra a.

##### Løsning
$$\overrightarrow{PR} = \frac{3}{4}\overrightarrow{AB}$$
Den ene vektoren er et tall ganger den andre, så de er parallelle.

#### c)
Hvor lang er $AB$ dersom $\left|\overrightarrow{PR}\right| = \frac{3\sqrt{2}}{4}$?

##### Hint
$\left|\overrightarrow{AB}\right| = \frac{4}{3}\left|\overrightarrow{PR}\right|$.

##### Løsning
$$\left|\overrightarrow{AB}\right| = \frac{4}{3} \cdot \frac{3\sqrt{2}}{4} = \sqrt{2}$$

### eksamen-2: Posisjoner på en basketballbane
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
I et koordinatsystem over en basketballbane står Jonas i $J(0, 0)$, Nora i $N(-2, 1)$ og Ali i $A(2, 3)$. Enheten er meter. Hvor langt er det mellom Nora og Ali? Gi svaret eksakt.

##### Hint
Regn ut $\left|\overrightarrow{NA}\right|$.

##### Løsning
$$\overrightarrow{NA} = [2 - (-2),\; 3 - 1] = [4, 2]$$
$$\left|\overrightarrow{NA}\right| = \sqrt{16 + 4} = \sqrt{20} = 2\sqrt{5}$$
Det er $2\sqrt{5}$ meter mellom dem.

#### b)
En ball ligger i punktet $(-3, a)$. Vektoren fra Jonas til ballen er parallell med vektoren fra Nora til Ali. Bestem $a$.

##### Hint
Sett $[-3, a] = t \cdot [4, 2]$ og finn $t$ fra førstekoordinaten.

##### Løsning
$$-3 = 4t \quad\Rightarrow\quad t = -\frac{3}{4}$$
$$a = 2t = -\frac{3}{2}$$

## Øvingsoppgaver
### oving-1: Regn med koordinater
- nivå: lett

#### a)
$\vec{a} = [2, -1]$ og $\vec{b} = [3, 4]$. Regn ut $\vec{a} + 2\vec{b}$ og $\left|\vec{b}\right|$.

##### Hint
Gang hver koordinat i $\vec{b}$ med 2 før du legger sammen.

##### Løsning
$$\vec{a} + 2\vec{b} = [2 + 6,\; -1 + 8] = [8, 7] \qquad \left|\vec{b}\right| = \sqrt{9 + 16} = 5$$

### oving-2: Parallelle vektorer med parameter
- nivå: middels

#### a)
Bestem $t$ slik at $[t, 2]$ og $[3, t - 1]$ er parallelle.

##### Hint
To vektorer $[x_1, y_1]$ og $[x_2, y_2]$ er parallelle når $x_1 y_2 - x_2 y_1 = 0$.

##### Løsning
$$t(t - 1) - 3 \cdot 2 = 0 \quad\Rightarrow\quad t^2 - t - 6 = 0 \quad\Rightarrow\quad t = 3 \;\text{eller}\; t = -2$$

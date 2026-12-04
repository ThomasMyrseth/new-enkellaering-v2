---
tittel: Logaritmiske skalaer
rekkefølge: 3
---
pH, desibel og momentmagnitude er logaritmiske skalaer. Et steg på skalaen svarer til at den målte størrelsen blir ganget med et fast tall.

## Regler
- **Løse ut fra en logaritmisk formel** ($a \neq 0$): $$y = a\lg x + b \;\Leftrightarrow\; x = 10^{\frac{y - b}{a}}$$
- **Ett steg opp på skalaen** ($y$ øker med 1): $$x \text{ blir ganget med } 10^{\frac{1}{a}}$$
- **pH**: $$\text{pH} = -\lg c \qquad c = 10^{-\text{pH}}$$

## Nøkkelpunkter
- Isoler logaritmen først, og opphøy deretter 10 i begge sider.
- Sammenlign to verdier ved å se på forholdet $\frac{x_2}{x_1}$. Startverdien forsvinner da.
- Når pH synker med 1, blir konsentrasjonen 10 ganger så stor.
- Skriv svært store og små tall på standardform.

## Eksamensoppgaver
### eksamen-4: Energi og magnitude
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING

#### a)
På en tenkt skala for jordskjelv er sammenhengen mellom magnituden $M$ og energien $E$ (i joule)
$$M = \frac{1}{2}\lg E - 2{,}5$$
Bestem et uttrykk for $E$ uttrykt ved $M$. Bruk uttrykket til å finne energien i et jordskjelv med magnitude $4{,}5$.

##### Hint
Isoler $\lg E$ og opphøy 10 i begge sider.

##### Løsning
$$\frac{1}{2}\lg E = M + 2{,}5 \quad\Rightarrow\quad \lg E = 2M + 5 \quad\Rightarrow\quad E = 10^{2M + 5}$$
$$M = 4{,}5: \quad E = 10^{2 \cdot 4{,}5 + 5} = 10^{14}$$
Jordskjelvet frigjør $10^{14}$ J.

#### b)
Hvor mange ganger så stor blir energien når $M$ øker med 1?

##### Hint
Sammenlign $10^{2(M + 1) + 5}$ med $10^{2M + 5}$.

##### Løsning
$$\frac{10^{2(M + 1) + 5}}{10^{2M + 5}} = 10^{2} = 100$$
Energien blir 100 ganger så stor.

## Øvingsoppgaver
### oving-5: pH og konsentrasjon
- nivå: lett

#### a)
pH-verdien i en løsning synker fra 6 til 4. Hvor mange ganger så stor blir konsentrasjonen $c$ av hydrogenioner?

##### Hint
Bruk $c = 10^{-\text{pH}}$ for begge verdiene og del.

##### Løsning
$$\frac{10^{-4}}{10^{-6}} = 10^{2} = 100$$
Konsentrasjonen blir 100 ganger så stor.

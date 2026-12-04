---
tittel: Aritmetiske og geometriske rekker
rekkefølge: 1
---
I en aritmetisk rekke er differansen mellom to ledd fast. I en geometrisk rekke er forholdet fast. En uendelig geometrisk rekke har en sum når forholdstallet ligger mellom $-1$ og $1$.

## Regler
- **Aritmetisk rekke** (differanse $d$): $$a_n = a_1 + (n - 1)d \qquad S_n = \frac{n\,(a_1 + a_n)}{2}$$
- **Geometrisk rekke** (kvotient $k \neq 1$): $$a_n = a_1 \cdot k^{n-1} \qquad S_n = a_1 \cdot \frac{k^n - 1}{k - 1}$$
- **Uendelig geometrisk rekke** ($-1 < k < 1$): $$S = \frac{a_1}{1 - k}$$

## Nøkkelpunkter
- Sjekk typen: like differanser gir aritmetisk, like forhold gir geometrisk.
- Konvergensområde: når $k$ inneholder $x$, løser du ulikheten $-1 < k < 1$.
- Krymper en lengde med 10 %, blir arealet ganget med $0{,}9^2 = 0{,}81$ for hvert steg.
- I praktiske oppgaver må leddene ofte være positive. Det gir et største antall ledd.

## Eksamensoppgaver
### eksamen-1: To tårn av treplater
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 6
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Mia bygger et tårn av kvadratiske plater. Den nederste har sidelengde 4 m, og hver ny plate har 0,2 m kortere side enn platen under. Sett opp en aritmetisk rekke for summen av sidelengdene. Hvor mange plater kan det høyst bli, og hva er summen av sidelengdene da?

##### Hint
Sidelengden må være positiv: $a_n = 4 - 0{,}2(n - 1) > 0$.

##### Løsning
$$4 + 3{,}8 + 3{,}6 + \dots \qquad a_n = 4 - 0{,}2(n - 1)$$
$$4 - 0{,}2(n - 1) > 0 \quad\Rightarrow\quad n < 21$$
Det kan bli høyst 20 plater. Da er $a_{20} = 0{,}2$ og
$$S_{20} = \frac{20(4 + 0{,}2)}{2} = 42$$
Summen av sidelengdene er 42 m.

#### b)
Ola bygger et annet tårn. Den nederste platen har areal $36 \text{ m}^2$, og hver ny plate har 20 % kortere side enn platen under. Hvor stort kan det samlede arealet av platene bli?

##### Hint
Når siden ganges med $0{,}8$, ganges arealet med $0{,}8^2$.

##### Løsning
Arealene danner en geometrisk rekke med $a_1 = 36$ og $k = 0{,}64$. Siden $|k| < 1$, er
$$S = \frac{36}{1 - 0{,}64} = \frac{36}{0{,}36} = 100$$
Det samlede arealet kan ikke bli større enn $100 \text{ m}^2$.

## Øvingsoppgaver
### oving-1: Ledd og sum i en aritmetisk rekke
- nivå: lett

#### a)
En aritmetisk rekke har $a_1 = 3$ og $d = 4$. Finn $a_{20}$ og $S_{20}$.

##### Hint
Bruk $a_n = a_1 + (n - 1)d$ først.

##### Løsning
$$a_{20} = 3 + 19 \cdot 4 = 79 \qquad S_{20} = \frac{20(3 + 79)}{2} = 820$$

### oving-2: Konvergensområde
- nivå: vanskelig

#### a)
For hvilke $x$ konvergerer den geometriske rekken $1 + (2x - 1) + (2x - 1)^2 + \dots$? Finn summen uttrykt ved $x$.

##### Hint
Kvotienten er $k = 2x - 1$.

##### Løsning
$$-1 < 2x - 1 < 1 \quad\Rightarrow\quad 0 < x < 1$$
$$S(x) = \frac{1}{1 - (2x - 1)} = \frac{1}{2 - 2x}$$

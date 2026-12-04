---
tittel: Aritmetiske rekker
rekkefølge: 1
---
I en aritmetisk rekke er differansen $d$ mellom to ledd som følger etter hverandre, alltid den samme. Summen finner vi ved å ta gjennomsnittet av første og siste ledd og gange med antall ledd.

## Regler
- **Ledd nummer $n$** (fast differanse $d$): $$a_n = a_1 + (n - 1)d$$
- **Sum av de $n$ første leddene**: $$S_n = \frac{n\,(a_1 + a_n)}{2}$$
- **Antall ledd** fra $a_1$ til $a_n$: $$n = \frac{a_n - a_1}{d} + 1$$

## Nøkkelpunkter
- Sjekk at rekken er aritmetisk: regn ut $a_2 - a_1$ og $a_3 - a_2$. De skal være like.
- Vanlig feil er å telle antall ledd feil. Bruk formelen for $n$, og husk $+1$.
- Når du kjenner to ledd, for eksempel $a_4$ og $a_{10}$, gir formelen for $a_n$ to likninger med $a_1$ og $d$ som ukjente.
- På del 1 er summeformelen nok. På del 2 kan eleven bruke CAS, for eksempel `Sum(3n + 1, n, 1, 20)`.

## Eksamensoppgaver
### eksamen-1: Sum når to ledd er kjent
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 1
- oppgave: 3a
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING

#### a)
I en aritmetisk rekke er $a_5 = 23$ og $a_{12} = 51$. Bestem summen av de 25 første leddene i rekken.

##### Hint
Sett opp $a_5 = a_1 + 4d$ og $a_{12} = a_1 + 11d$. Trekk likningene fra hverandre for å finne $d$.

##### Løsning
$$a_{12} - a_5 = 7d = 51 - 23 = 28 \quad\Rightarrow\quad d = 4$$
$$a_1 = a_5 - 4d = 23 - 16 = 7$$
$$a_{25} = 7 + 24 \cdot 4 = 103$$
$$S_{25} = \frac{25\,(7 + 103)}{2} = 25 \cdot 55 = 1375$$

## Øvingsoppgaver
### oving-1: Ledd og sum i en aritmetisk rekke
- nivå: lett

#### a)
Rekken $2 + 5 + 8 + 11 + \dots$ er aritmetisk. Finn $a_{20}$ og summen av de 20 første leddene.

##### Hint
Her er $a_1 = 2$ og $d = 3$. Finn $a_{20}$ først, og bruk den i summeformelen.

##### Løsning
$$a_{20} = 2 + 19 \cdot 3 = 59$$
$$S_{20} = \frac{20\,(2 + 59)}{2} = 10 \cdot 61 = 610$$

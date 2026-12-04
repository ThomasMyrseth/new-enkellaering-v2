---
tittel: Regresjon og valg av modell
rekkefølge: 1
---
Med regresjon finner et digitalt verktøy den funksjonen av en valgt type som passer best til et datasett. Typen velger du selv ut fra hvordan dataene vokser.

## Regler
- **Lineær modell** (fast økning per enhet): $$f(x) = ax + b$$
- **Eksponentiell modell** (fast prosentvis endring per enhet): $$f(x) = a \cdot b^x$$
- **Potensmodell**: $$f(x) = a \cdot x^b$$
- **Andregradsmodell** (stiger og synker, eller omvendt): $$f(x) = ax^2 + bx + c$$

## Nøkkelpunkter
- Like differanser mellom $y$-verdiene (ved like steg i $x$) tyder på lineær vekst. Like forhold tyder på eksponentiell vekst.
- «Vis at modellen er god»: regn ut modellverdiene for $x$-verdiene i tabellen, eller tegn punktene og grafen sammen, og sammenlign.
- Definer $x$ tydelig, for eksempel «antall måneder etter lansering», og pass på at tabellen bruker samme $x$.
- En god tilpasning til dataene betyr ikke at modellen gjelder langt fram i tid. Kommenter det alltid når du spår.

## Eksamensoppgaver
### eksamen-1: Eksponentiell modell for brukere av en app
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Tabellen viser antall brukere av en ny app $x$ måneder etter lansering.

| $x$ (måneder) | 1 | 3 | 6 | 9 | 12 |
|---|---|---|---|---|---|
| Brukere | 120 | 175 | 300 | 520 | 890 |

Vis at $B(x) = 100 \cdot 1{,}2^x$ er en god modell for antall brukere.

##### Hint
Regn ut $B(x)$ for hver $x$ i tabellen, eller tegn punktene og grafen til $B$ i samme koordinatsystem.

##### Løsning
$$B(1) = 120, \quad B(3) \approx 173, \quad B(6) \approx 299, \quad B(9) \approx 516, \quad B(12) \approx 892$$
Modellverdiene ligger svært nær tallene i tabellen, så $B$ er en god modell for perioden.

#### b)
Bestem stigningstallet til linjen gjennom $(3, B(3))$ og $(12, B(12))$. Gi en praktisk tolkning.

##### Hint
Dette er den gjennomsnittlige vekstfarten fra måned 3 til måned 12.

##### Løsning
$$\frac{B(12) - B(3)}{12 - 3} \approx \frac{891{,}6 - 172{,}8}{9} \approx 79{,}9$$
Fra måned 3 til måned 12 økte antallet brukere i gjennomsnitt med omtrent 80 per måned.

#### c)
Hvor mange brukere har appen 18 måneder etter lansering ifølge modellen?

##### Hint
Regn ut $B(18)$.

##### Løsning
$$B(18) = 100 \cdot 1{,}2^{18} \approx 2662$$
Ifølge modellen har appen omtrent 2700 brukere. Det forutsetter at veksten på 20 % per måned fortsetter, noe som er usikkert.

## Øvingsoppgaver
### oving-1: Tolk en eksponentiell modell
- nivå: lett

#### a)
Antall elever ved en skole $t$ år etter 2020 er gitt ved $N(t) = 500 \cdot 1{,}04^t$. Hva betyr tallene 500 og 1,04? Hvor mange elever er det i 2030 ifølge modellen?

##### Hint
Hva er $N(0)$? Hvilken prosent svarer vekstfaktoren 1,04 til?

##### Løsning
500 er antall elever i 2020, og vekstfaktoren 1,04 betyr at elevtallet øker med 4 % per år.
$$N(10) = 500 \cdot 1{,}04^{10} \approx 740$$

### oving-2: Lineær eller eksponentiell?
- nivå: middels

#### a)
En størrelse har verdiene 50, 60, 72, 86,4 og 103,68 for $x = 0, 1, 2, 3, 4$. Avgjør om en lineær eller en eksponentiell modell passer best, og finn modellen.

##### Hint
Se på differansene og på forholdene mellom verdiene som følger etter hverandre.

##### Løsning
Differansene er 10, 12, 14,4 og 17,28, så veksten er ikke lineær. Forholdene er
$$\frac{60}{50} = \frac{72}{60} = \frac{86{,}4}{72} = \frac{103{,}68}{86{,}4} = 1{,}2$$
Veksten er eksponentiell, og modellen er $f(x) = 50 \cdot 1{,}2^x$.

---
tittel: Tallmønstre og generalisering
rekkefølge: 2
---
Når en figur eller en tallfølge vokser etter et fast mønster, kan du finne en formel for figur nummer $n$. Det kalles å generalisere.

## Regler
- **Lineært mønster** (øker med like mye $d$ hver gang): $$a_n = a_1 + (n - 1) \cdot d$$
- **Kvadrattall**: $$K_n = n^2$$
- **Rektangeltall**: $$R_n = n \cdot (n + 1)$$
- **Trekanttall**: $$T_n = \frac{n \cdot (n + 1)}{2}$$

## Nøkkelpunkter
- Lag en tabell med figurnummer $n$ og antall. Se på differansene. Like differanser gir en lineær formel.
- Øker differansene med like mye hver gang, har formelen et ledd med $n^2$.
- Se på hvordan figuren er bygd: en fast del pluss en del som vokser med $n$.
- Sjekk formelen ved å sette inn $n = 1$, $2$ og $3$.
- I programmering lager en løkke som legger til det samme hver runde, et lineært mønster.

## Eksamensoppgaver
### eksamen-3: Kvadrater i et mønster
- eksamen: 1P vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1P_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Figurer er laget av små kvadrater. Hver figur består av et stort kvadrat bygd av små kvadrater, og i tillegg ett lite kvadrat midt på hver av de fire sidene. Figur 1 har 5 små kvadrater, figur 2 har 8, og figur 3 har 13.

Hvor mange små kvadrater er det i figur 5?

##### Hint
Hvor mange små kvadrater er det i det store kvadratet i figur $n$?

##### Løsning
Det store kvadratet i figur 5 har $5 \cdot 5 = 25$ små kvadrater. Med de fire ekstra blir det
$$25 + 4 = 29$$

#### b)
Lag en formel for antallet små kvadrater i figur $n$.

##### Hint
Skriv antallet som det store kvadratet pluss de fire ekstra.

##### Løsning
$$A_n = n^2 + 4$$
Sjekk: $1 + 4 = 5$, $4 + 4 = 8$ og $9 + 4 = 13$.

### eksamen-4: Formel for en tallfølge
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 10
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING

#### a)
Jonas arbeider med tallfølgen $2, 5, 10, 17, 26, \ldots$ Han ser et mønster og skriver
$$0 \cdot 2 + 2 = 2 \qquad 1 \cdot 3 + 2 = 5 \qquad 2 \cdot 4 + 2 = 10 \qquad 3 \cdot 5 + 2 = 17$$
Bestem tall nummer 8 i tallfølgen.

##### Hint
For tall nummer $n$ ganger Jonas $n - 1$ med $n + 1$.

##### Løsning
$$7 \cdot 9 + 2 = 63 + 2 = 65$$

#### b)
Sett opp en formel for tall nummer $n$ i tallfølgen.

##### Hint
Bruk mønsteret fra a), og forenkle gjerne uttrykket.

##### Løsning
$$a_n = (n - 1) \cdot (n + 1) + 2 = n^2 - 1 + 2 = n^2 + 1$$

## Øvingsoppgaver
### oving-3: Trekanttall
- nivå: vanskelig

#### a)
Trekanttallene er $1, 3, 6, 10, \ldots$ Tall nummer $n$ er $T_n = \frac{n \cdot (n + 1)}{2}$. Finn trekanttall nummer 20.

##### Hint
Sett inn $n = 20$.

##### Løsning
$$T_{20} = \frac{20 \cdot 21}{2} = 210$$

#### b)
Hvilket nummer har trekanttallet 465?

##### Hint
Løs likningen $\frac{n \cdot (n + 1)}{2} = 465$, for eksempel med CAS eller ved å prøve deg fram. $n$ må være positivt.

##### Løsning
$$\frac{n \cdot (n + 1)}{2} = 465 \quad\Rightarrow\quad n \cdot (n + 1) = 930$$
$30 \cdot 31 = 930$, så $n = 30$. (Den andre løsningen, $n = -31$, gir ikke mening.)

---
tittel: Lage og bruke modeller
rekkefølge: 1
---
Mange priser og lønninger kan beskrives med en lineær modell: et fast beløp pluss et beløp per enhet. Fast prosentvis vekst gir en eksponentiell modell. Med modellene kan vi finne når ulike tilbud lønner seg.

## Regler
- **Lineær modell** (fast beløp $b$ pluss $a$ per enhet): $$f(x) = ax + b$$
- **Eksponentiell modell** (startverdi $c$, vekstfaktor $a$): $$f(x) = c \cdot a^x$$
- **Overskudd** (inntekt minus kostnad): $$O(x) = I(x) - K(x)$$
- **To tilbud koster like mye** (skjæringspunktet): $$f(x) = g(x)$$

## Nøkkelpunkter
- Bestem hva $x$ og $f(x)$ står for, med enheter, før du lager uttrykket.
- Tegn alle tilbudene i samme koordinatsystem i GeoGebra, og finn skjæringspunktene.
- Et fast tilbud (samme pris uansett antall) er en vannrett linje, ofte med en øvre grense for antallet.
- Skriv konklusjonen med ord: «For færre enn 40 elever er tilbud 1 billigst …»
- Eksponentielle tilbud starter lavt, men kan gå forbi alle de lineære tilbudene.

## Eksamensoppgaver
### eksamen-1: Tre tilbud på buss til klassetur
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_25

#### a)
10. trinn skal på tur og har fått tre tilbud på buss:

- Tilbud 1: 120 kroner per elev
- Tilbud 2: 2 400 kroner i fast pris pluss 60 kroner per elev
- Tilbud 3: 5 400 kroner for inntil 70 elever

Lag funksjonsuttrykk for de tre tilbudene, og tegn dem i samme koordinatsystem for 0 til 70 elever.

##### Hint
La $x$ være antall elever. Tilbud 3 koster det samme uansett antall elever.

##### Løsning
$$T_1(x) = 120x, \qquad T_2(x) = 60x + 2400, \qquad T_3(x) = 5400, \qquad 0 \leq x \leq 70$$
$T_1$ er en rett linje gjennom origo, $T_2$ en slakere linje som starter i 2 400, og $T_3$ en vannrett linje i høyden 5 400.

#### b)
Sammenlign tilbudene, og finn ut når klassen bør velge hvert av dem.

##### Hint
Finn skjæringspunktene: når er $T_1 = T_2$, og når er $T_2 = T_3$?

##### Løsning
$$120x = 60x + 2400 \;\Rightarrow\; x = 40, \qquad 60x + 2400 = 5400 \;\Rightarrow\; x = 50$$
- Under 40 elever er tilbud 1 billigst.
- Mellom 40 og 50 elever er tilbud 2 billigst.
- Over 50 elever (opp til 70) er tilbud 3 billigst.

Ved nøyaktig 40 elever koster tilbud 1 og 2 det samme, og ved 50 elever koster tilbud 2 og 3 det samme.

### eksamen-2: Tre lønnstilbud
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 2
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del2.pdf
- side: 5
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_26

#### a)
Amir skal hjelpe til på en gård. Han får betalt for høyst 10 timer og kan velge mellom tre lønnstilbud:

- Tilbud 1: 175 kroner per time
- Tilbud 2: 900 kroner for å møte opp, pluss 50 kroner per time
- Tilbud 3: 2 kroner for å møte opp, og beløpet dobles for hver time han jobber

Lag funksjonsuttrykk for tilbudene, og tegn dem i samme koordinatsystem.

##### Hint
Tilbud 3 er eksponentielt: etter $x$ timer er beløpet $2 \cdot 2^x$.

##### Løsning
$$T_1(x) = 175x, \qquad T_2(x) = 50x + 900, \qquad T_3(x) = 2 \cdot 2^x, \qquad 0 \leq x \leq 10$$
$T_1$ og $T_2$ er rette linjer. $T_3$ ligger nesten langs $x$-aksen de første timene og stiger svært bratt til slutt.

#### b)
Sammenlign tilbudene. Hvor mange timer må Amir jobbe for at hvert av tilbudene skal lønne seg best?

##### Hint
Finn skjæringspunktet mellom $T_1$ og $T_2$ ved regning. Lag en tabell for $x = 7, 8, 9, 10$ for å sammenligne med $T_3$.

##### Løsning
$$175x = 50x + 900 \;\Rightarrow\; 125x = 900 \;\Rightarrow\; x = 7{,}2$$

| Timer | $T_1$ | $T_2$ | $T_3$ |
|---|---|---|---|
| 7 | 1225 | 1250 | 256 |
| 8 | 1400 | 1300 | 512 |
| 9 | 1575 | 1350 | 1024 |
| 10 | 1750 | 1400 | 2048 |

- Jobber Amir 7 timer eller mindre, lønner tilbud 2 seg best.
- Jobber han 8 eller 9 timer, lønner tilbud 1 seg best.
- Jobber han alle 10 timene, lønner tilbud 3 seg best, med 2 048 kroner.

Tilbud 3 er et sjansespill: blir jobben ferdig etter 9 timer, får han bare 1 024 kroner.

## Øvingsoppgaver
### oving-1: Taxipris
- nivå: lett

#### a)
En taxi koster 85 kroner i startpris og 16 kroner per kilometer. Lag en modell for prisen, og finn prisen for en tur på 12 km.

##### Hint
Startprisen er konstantleddet, og prisen per kilometer er stigningstallet.

##### Løsning
$$f(x) = 16x + 85, \qquad f(12) = 16 \cdot 12 + 85 = 277$$
En tur på 12 km koster 277 kroner.

### oving-2: Modell fra en tabell
- nivå: middels

#### a)
Temperaturen i en ovn blir målt annenhver minutt etter at den er slått på:

| Minutter | 0 | 2 | 4 | 6 |
|---|---|---|---|---|
| Grader | 20 | 50 | 80 | 110 |

Lag en lineær modell for temperaturen, og finn når ovnen er 200 grader ifølge modellen.

##### Hint
Hvor mye stiger temperaturen per minutt? Hva er temperaturen ved start?

##### Løsning
Temperaturen stiger med 30 grader på 2 minutter, altså 15 grader per minutt:
$$T(x) = 15x + 20$$
$$15x + 20 = 200 \quad\Rightarrow\quad x = 12$$
Ifølge modellen er ovnen 200 grader etter 12 minutter.

#### b)
Hvorfor kan ikke modellen brukes for alle verdier av $x$?

##### Hint
Hva skjer når ovnen når temperaturen den er stilt inn på?

##### Løsning
Når ovnen når innstilt temperatur, slutter den å varme opp, og temperaturen holder seg omtrent konstant. Modellen gjelder bare fra $x = 0$ til ovnen er varm, ikke for alle $x$.

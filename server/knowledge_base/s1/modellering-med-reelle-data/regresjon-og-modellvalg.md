---
tittel: Regresjon og valg av modell
rekkefølge: 1
---
Regresjon gir den funksjonen av valgt type som passer best til dataene. Valget av type skal begrunnes ut fra hvordan dataene utvikler seg og hva vi vet om situasjonen.

## Regler
- **Lineær modell** (fast økning per år): $$f(x) = ax + b$$
- **Eksponentiell modell** (fast prosentvis vekst per år): $$f(x) = a \cdot b^x, \qquad p = (b - 1) \cdot 100$$
- **Potensmodell**: $$f(x) = a \cdot x^b$$
- **Gjennomsnittlig årlig vekstfaktor** fra $V_0$ til $V_n$ over $n$ år: $$b = \left(\frac{V_n}{V_0}\right)^{\frac{1}{n}}$$

## Nøkkelpunkter
- Velg $x$ som år etter et startår, ikke selve årstallet. Ellers blir tallene i modellen uhåndterlige.
- Lineær vekst: like store økninger. Eksponentiell vekst: like store prosentvise økninger. Se på differanser og forhold i tabellen.
- Gjennomsnittlig årlig prosentvis vekst regnes med vekstfaktor, ikke ved å dele den samlede prosenten på antall år.
- Et selvstendig arbeid med reelle data følger fem steg: still et spørsmål, hent data (for eksempel fra SSB), velg og lag modell, analyser med derivasjon og vekstfart, og presenter funnene med en vurdering av gyldigheten.

## Eksamensoppgaver
### eksamen-1: Leieprisen på en hybel
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING

#### a)
Tabellen viser månedsleia for en hybel noen år.

| År | 2012 | 2014 | 2017 | 2019 | 2022 | 2024 |
|---|---|---|---|---|---|---|
| Leie (kr) | 4200 | 4450 | 4900 | 5150 | 5700 | 6050 |

Hva har den gjennomsnittlige årlige prosentvise økningen i leia vært fra 2012 til 2024?

##### Hint
Det er 12 år. Bruk $b = \left(\frac{6050}{4200}\right)^{\frac{1}{12}}$.

##### Løsning
$$b = \left(\frac{6050}{4200}\right)^{\frac{1}{12}} \approx 1{,}0309$$
Leia har i gjennomsnitt økt med omtrent 3,1 % per år.

#### b)
Bruk tabellen til å lage en eksponentiell modell $g$ for leia $x$ år etter 2012.

##### Hint
Legg inn $x = 0, 2, 5, 7, 10, 12$ og leia i regnearket, og bruk eksponentiell regresjon.

##### Løsning
Eksponentiell regresjon gir
$$g(x) \approx 4193 \cdot 1{,}031^x$$

#### c)
En leietakerforening krever at leia i 2030 ikke skal være høyere enn 6800 kr. Hvor stor årlig prosentvis økning kan leia høyst ha fra 2024 for at kravet skal oppfylles?

##### Hint
Fra 2024 til 2030 er det 6 år. Løs $6050 \cdot b^6 = 6800$.

##### Løsning
$$b = \left(\frac{6800}{6050}\right)^{\frac{1}{6}} \approx 1{,}0197$$
Leia kan øke med høyst omtrent 2,0 % per år.

## Øvingsoppgaver
### oving-1: Tolk en modell med nedgang
- nivå: lett

#### a)
Antall abonnenter på et ukeblad er $N(t) = 1200 \cdot 0{,}92^t$, der $t$ er år etter 2020. Hva betyr tallene 1200 og 0,92? Hvor mange abonnenter er det i 2025 ifølge modellen?

##### Hint
$N(0)$ er startverdien. En vekstfaktor under 1 betyr nedgang.

##### Løsning
1200 er antall abonnenter i 2020. Vekstfaktoren 0,92 betyr at antallet synker med 8 % per år.
$$N(5) = 1200 \cdot 0{,}92^5 \approx 791$$

### oving-2: Lineær eller eksponentiell prognose
- nivå: middels

#### a)
En kommune har 3000 innbyggere over 80 år. Én prognose sier at tallet øker med 150 per år, en annen at det øker med 5 % per år. Sammenlign prognosene om 10 år, og forklar hvorfor de spriker mer jo lenger fram vi ser.

##### Hint
Lineær modell: $3000 + 150t$. Eksponentiell modell: $3000 \cdot 1{,}05^t$.

##### Løsning
$$3000 + 150 \cdot 10 = 4500, \qquad 3000 \cdot 1{,}05^{10} \approx 4887$$
Det første året gir begge en økning på 150. Den eksponentielle modellen øker med 5 % av et stadig større tall, så økningen per år vokser, mens den lineære holder seg på 150.

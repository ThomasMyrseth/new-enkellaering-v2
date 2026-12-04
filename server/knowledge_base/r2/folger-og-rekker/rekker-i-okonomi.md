---
tittel: Rekker i økonomi
rekkefølge: 2
---
Sparing med faste innskudd og lån med faste terminbeløp gir geometriske rekker. Nøkkelen er å skrive opp hvor mange renteår hvert beløp får.

## Regler
- **Sluttverdi av faste innskudd** (innskudd $P$ i begynnelsen av hvert av $n$ år, rentefaktor $q = 1 + r$): $$S = P q + P q^2 + \dots + P q^n = P q \cdot \frac{q^n - 1}{q - 1}$$
- **Nåverdi av faste terminbeløp** ($n$ terminer $T$, første etter ett år): $$L = \frac{T}{q} + \frac{T}{q^2} + \dots + \frac{T}{q^n} = \frac{T}{q} \cdot \frac{1 - q^{-n}}{1 - q^{-1}}$$
- **Annuitetslån** (lån $L$, rente $r$, $n$ terminer): $$T = \frac{L \cdot r}{1 - (1 + r)^{-n}}$$

## Nøkkelpunkter
- Tegn en tidslinje og tell renteår for hvert beløp før du summerer.
- Innskudd i starten av året får renter samme år. Det gir faktoren $q$ foran.
- Nåverdi: hvert terminbeløp diskonteres tilbake til tidspunktet lånet tas opp.
- Ukjent rentesats løses med CAS: sett opp likningen og bruk «Løs».

## Eksamensoppgaver
### eksamen-2: Sparing og lån
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING

#### a)
Emil setter inn et fast beløp på en konto 1. januar hvert år fra 2027 til og med 2046. Han vil ha 1 500 000 kroner på kontoen etter at rentene for 2046 er lagt til. Den årlige renten er 3 %. Hvor stort må det årlige beløpet være?

##### Hint
Det er 20 innskudd. Det første får 20 renteår, det siste 1 renteår.

##### Løsning
$$P \cdot 1{,}03 \cdot \frac{1{,}03^{20} - 1}{0{,}03} = 1\,500\,000 \quad\Rightarrow\quad P \approx 54\,198$$
Emil må sette inn omtrent 54 200 kroner hvert år.

#### b)
Emil tar opp et lån på 2 000 000 kroner 1. januar 2027. Han betaler 120 000 kroner hvert år, første gang 1. januar 2028 og siste gang 1. januar 2052. Hvilken årlig rentesats har han regnet med?

##### Hint
Det er 25 terminer. Summen av nåverdiene av terminbeløpene skal være lik lånet.

##### Løsning
$$\sum_{k=1}^{25} \frac{120\,000}{(1 + r)^k} = 2\,000\,000$$
CAS gir $r \approx 0{,}034$. Emil har regnet med en rentesats på omtrent 3,4 %.

## Øvingsoppgaver
### oving-3: Terminbeløp på et annuitetslån
- nivå: middels

#### a)
Et annuitetslån på 500 000 kroner skal betales tilbake med 10 årlige terminer. Renten er 4 % per år, og første termin betales ett år etter at lånet er tatt opp. Finn terminbeløpet.

##### Hint
Bruk formelen for annuitetslån med $r = 0{,}04$ og $n = 10$.

##### Løsning
$$T = \frac{500\,000 \cdot 0{,}04}{1 - 1{,}04^{-10}} \approx 61\,645$$
Terminbeløpet er omtrent 61 645 kroner.

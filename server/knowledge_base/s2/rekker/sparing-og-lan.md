---
tittel: Sparing og annuitetslån
rekkefølge: 4
---
Faste innskudd på en konto med rente og faste terminbeløp på et lån gir geometriske rekker. Sluttverdien av sparing er en sum av framtidige verdier, og et lån er summen av nåverdiene av terminbeløpene.

## Regler
- **Sparing** (beløp $B$ ved starten av hver periode, rentefaktor $k = 1 + \frac{p}{100}$, verdien like etter innskudd nummer $n$): $$S_n = B + Bk + Bk^2 + \dots + Bk^{n - 1} = B \cdot \frac{k^n - 1}{k - 1}$$
- **Annuitetslån** (lån $L$, terminbeløp $T$, $n$ terminer, første termin etter én periode): $$L = \frac{T}{k} + \frac{T}{k^2} + \dots + \frac{T}{k^n} = T \cdot \frac{1 - k^{-n}}{k - 1}$$
- **Restlån** etter $m$ av $n$ terminer (nåverdien av terminene som er igjen): $$R_m = T \cdot \frac{1 - k^{-(n - m)}}{k - 1}$$

## Nøkkelpunkter
- Tegn en tidslinje. Marker når pengene settes inn eller betales, og når verdien skal regnes ut.
- «Like etter siste innskudd» og «ett år etter siste innskudd» gir svar som skiller seg med en faktor $k$.
- For lån: diskonter hvert terminbeløp tilbake til lånedatoen med $\frac{1}{k}$, $\frac{1}{k^2}$, …
- Når nedbetalingstiden eller renten er ukjent, løser du likningen med CAS. Rund antall terminer oppover og forklar at den siste terminen blir mindre.
- På eksamen må eleven vise rekken eller formelen, ikke bare et svar fra en finanskalkulator.

## Eksamensoppgaver
### eksamen-3: Annuitetslån som utvides
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING

#### a)
Siri tar opp et annuitetslån på 3 000 000 kroner med årlige terminer og 20 års nedbetalingstid. Første terminbeløp betales om ett år, og renten er 4,8 % per år. Hvor store blir terminbeløpene?

##### Hint
Lånet er lik summen av nåverdiene av de 20 terminbeløpene. Bruk $k = 1{,}048$.

##### Løsning
$$3\,000\,000 = \frac{T}{1{,}048} + \frac{T}{1{,}048^2} + \dots + \frac{T}{1{,}048^{20}} = T \cdot \frac{1 - 1{,}048^{-20}}{0{,}048}$$
CAS gir $T \approx 236\,662$. Terminbeløpene blir omtrent 236 662 kroner.

#### b)
Rett etter at Siri har betalt termin nummer 4, låner hun 400 000 kroner ekstra til samme rente. Lånet skal fortsatt være nedbetalt etter de opprinnelige 20 årene. Hvor store blir de nye terminbeløpene?

##### Hint
Finn restlånet etter 4 terminer, altså nåverdien av de 16 terminene som er igjen. Legg til 400 000 kroner, og regn ut et nytt terminbeløp over 16 år.

##### Løsning
$$R_4 = 236\,662 \cdot \frac{1 - 1{,}048^{-16}}{0{,}048} \approx 2\,601\,799$$
Nytt lån: $2\,601\,799 + 400\,000 = 3\,001\,799$ kroner.
$$3\,001\,799 = T_2 \cdot \frac{1 - 1{,}048^{-16}}{0{,}048} \quad\Rightarrow\quad T_2 \approx 273\,047$$
De nye terminbeløpene blir omtrent 273 047 kroner.

#### c)
Siri vil heller betale 250 000 kroner per termin etter utvidelsen. Hvor lang blir nedbetalingstiden da?

##### Hint
Løs $3\,001\,799 = 250\,000 \cdot \frac{1 - 1{,}048^{-n}}{0{,}048}$ med CAS. Husk de 4 årene som alt er betalt.

##### Løsning
$$3\,001\,799 = 250\,000 \cdot \frac{1 - 1{,}048^{-n}}{0{,}048} \quad\Rightarrow\quad n \approx 18{,}3$$
Hun trenger 18 fulle terminer og en mindre siste termin etter utvidelsen. Samlet nedbetalingstid blir omtrent $4 + 18{,}3 \approx 22{,}3$ år, altså 23 årlige terminer der den siste er mindre.

### eksamen-4: Sparing med faste og økende innskudd
- eksamen: S2 høst 2023
- dato: 2023-11-20
- del: 2
- oppgave: 2
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H23_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/S2_2023_h%C3%B8st_L%C3%98SNING

#### a)
Jonas setter inn 25 000 kroner på en konto i begynnelsen av hvert år. Den årlige renten er fast 4 %. Vis at han har omtrent 500 590 kroner på kontoen like etter innskudd nummer 15.

##### Hint
Det siste innskuddet har ikke fått rente, det nest siste har fått rente ett år, og det første har fått rente i 14 år.

##### Løsning
$$S_{15} = 25\,000 + 25\,000 \cdot 1{,}04 + \dots + 25\,000 \cdot 1{,}04^{14} = 25\,000 \cdot \frac{1{,}04^{15} - 1}{0{,}04} \approx 500\,590$$

#### b)
Lina sparer på samme måte og til samme rente, men med et annet fast beløp. Like etter innskudd nummer 15 har hun 700 826 kroner. Hvor mye setter hun inn hvert år?

##### Hint
Sett opp samme rekke med et ukjent beløp $B$ og løs likningen.

##### Løsning
$$B \cdot \frac{1{,}04^{15} - 1}{0{,}04} = 700\,826 \quad\Rightarrow\quad B \approx 35\,000$$
Lina setter inn 35 000 kroner hvert år.

#### c)
Jonas vil heller ha 600 000 kroner på kontoen like etter innskudd nummer 15. Det første innskuddet skal fortsatt være 25 000 kroner, men han øker innskuddet med et fast beløp $h$ hvert år. Bestem $h$.

##### Hint
Innskudd nummer $i$ er $25\,000 + (i - 1)h$ og får rente i $15 - i$ år. Summer alle bidragene og løs med CAS.

##### Løsning
$$\sum_{i=1}^{15} \big(25\,000 + (i - 1)h\big) \cdot 1{,}04^{15 - i} = 600\,000$$
CAS gir $h \approx 791{,}5$. Han må øke innskuddet med omtrent 792 kroner hvert år.

## Øvingsoppgaver
### oving-5: Sparing i ti år
- nivå: middels

#### a)
Mia setter inn 10 000 kroner i begynnelsen av hvert år i 10 år. Renten er 3 % per år. Hvor mye har hun på kontoen like etter det tiende innskuddet, og hvor mye har hun ett år senere?

##### Hint
Bruk sparingsformelen med $B = 10\,000$, $k = 1{,}03$ og $n = 10$. Ett år senere har alt fått ett år ekstra rente.

##### Løsning
$$S_{10} = 10\,000 \cdot \frac{1{,}03^{10} - 1}{0{,}03} \approx 114\,639$$
Ett år senere: $114\,639 \cdot 1{,}03 \approx 118\,078$ kroner.

---
tittel: Logaritmer og logaritmeregler
rekkefølge: 2
---
Logaritmen svarer på spørsmålet «hvilken eksponent?». $\lg x$ er den eksponenten 10 må opphøyes i for å gi $x$, og $\ln x$ er den eksponenten $e$ må opphøyes i.

## Regler
- **Definisjon** ($x > 0$): $$10^{\lg x} = x, \qquad e^{\ln x} = x$$
- **Produkt** ($a, b > 0$): $$\lg(a \cdot b) = \lg a + \lg b$$
- **Brøk** ($a, b > 0$): $$\lg\frac{a}{b} = \lg a - \lg b$$
- **Potens** ($a > 0$): $$\lg a^n = n \cdot \lg a$$
- **Logaritme med annet grunntall** ($a > 0$, $a \neq 1$): $$\log_a x = \frac{\lg x}{\lg a}$$

## Nøkkelpunkter
- $\lg 1 = \ln 1 = 0$, $\lg 10 = 1$ og $\ln e = 1$. Bruk dem til å regne ut uten hjelpemidler.
- Logaritmen av en sum kan ikke deles opp: $\lg(a + b) \neq \lg a + \lg b$.
- For å sammenligne tall uten kalkulator: plasser dem mellom kjente verdier. For eksempel er $\lg 20 = 1 + \lg 2$ og $0 < \lg 2 < 0{,}5$ fordi $2 < \sqrt{10}$.
- Logaritmeskalaer gjør store forhold til små differanser. Desibelskalaen: $L = 10 \cdot \lg\left(\frac{I}{I_0}\right)$. pH: $\text{pH} = -\lg c$.

## Eksamensoppgaver
### eksamen-2: Sorter tall og forenkle et logaritmeuttrykk
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Sorter tallene i stigende rekkefølge, og begrunn svaret: $$\log_3 9, \qquad e^{2\ln 1}, \qquad \lg 20, \qquad \sqrt{3}$$

##### Hint
Regn ut de to første eksakt. Plasser $\lg 20$ og $\sqrt{3}$ mellom 1 og 2, og sammenlign dem med $1{,}5$.

##### Løsning
- $\log_3 9 = 2$, fordi $3^2 = 9$.
- $e^{2\ln 1} = e^0 = 1$.
- $\lg 20 = \lg 10 + \lg 2 = 1 + \lg 2$. Siden $2 < \sqrt{10}$, er $\lg 2 < 0{,}5$, så $1 < \lg 20 < 1{,}5$.
- $1{,}5^2 = 2{,}25 < 3 < 4$, så $1{,}5 < \sqrt{3} < 2$.

Rekkefølgen er $$e^{2\ln 1} < \lg 20 < \sqrt{3} < \log_3 9$$

#### b)
Skriv så enkelt som mulig $$\lg\left(a^2b\right) - \lg\frac{a}{b^2} + \lg(1000b)$$

##### Hint
Del opp hver logaritme med produkt-, brøk- og potensregelen. $\lg 1000 = 3$.

##### Løsning
$$\big(2\lg a + \lg b\big) - \big(\lg a - 2\lg b\big) + \big(3 + \lg b\big) = \lg a + 4\lg b + 3$$

### eksamen-3: Lydstyrke i desibel
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING

#### a)
Lydstyrken $L$ (dB) og lydintensiteten $I$ (W per m²) henger sammen ved $$L = 120 + 10 \cdot \lg I$$ Bestem lydintensiteten når lydstyrken er 100 dB.

##### Hint
Løs for $\lg I$, og bruk at $10^{\lg I} = I$.

##### Løsning
$$120 + 10\lg I = 100 \quad\Rightarrow\quad \lg I = -2 \quad\Rightarrow\quad I = 10^{-2} = 0{,}01$$
Lydintensiteten er 0,01 W per m².

#### b)
Hvor mange prosent øker lydintensiteten når lydstyrken øker med 3 dB?

##### Hint
Når $L$ øker med 3, øker $\lg I$ med $0{,}3$. Hva skjer da med $I$?

##### Løsning
$\lg I$ øker med $0{,}3$, så $I$ multipliseres med $10^{0{,}3} \approx 1{,}995$. Lydintensiteten øker med omtrent 99,5 %, altså nesten en dobling.

#### c)
Lydintensiteten fra en høyttaler avtar med avstanden $r$ slik at $I = \frac{E}{4\pi r^2}$, der $E$ er en konstant. Lydstyrken er 120 dB i avstanden 20 m. Bestem den minste avstanden der lydstyrken er lavere enn 100 dB.

##### Hint
Når $r$ multipliseres med $k$, deles $I$ på $k^2$, og $L$ synker med $10 \cdot \lg k^2 = 20\lg k$.

##### Løsning
$$L(r) = 120 - 20\lg\left(\frac{r}{20}\right) < 100 \quad\Rightarrow\quad \lg\left(\frac{r}{20}\right) > 1 \quad\Rightarrow\quad r > 200$$
Lydstyrken er under 100 dB når avstanden er mer enn 200 m.

## Øvingsoppgaver
### oving-2: Logaritmeregler og pH
- nivå: middels

#### a)
Skriv som én logaritme: $2\ln x + \ln\left(x^2\right) - \ln\left(x^3\right)$, der $x > 0$.

##### Hint
Bruk potensregelen på hvert ledd først.

##### Løsning
$$2\ln x + 2\ln x - 3\ln x = \ln x$$

#### b)
pH i en løsning er $\text{pH} = -\lg c$, der $c$ er konsentrasjonen av hydrogenioner. Finn pH når $c = 0{,}001$, og forklar hva som skjer med pH når $c$ blir 100 ganger så stor.

##### Hint
$0{,}001 = 10^{-3}$. Bruk produktregelen på $\lg(100c)$.

##### Løsning
$$\text{pH} = -\lg 10^{-3} = 3$$
$$-\lg(100c) = -\lg 100 - \lg c = -2 - \lg c$$
pH synker med 2 når konsentrasjonen blir 100 ganger så stor. Løsningen blir surere.

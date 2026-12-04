---
tittel: Tolke modeller med derivasjon
rekkefølge: 2
---
Når vi har en modell, forteller funksjonsverdien hvor stor størrelsen er, og den deriverte hvor fort den endrer seg. Gjennomsnittlig vekstfart sammenligner perioder.

## Regler
- **Momentan vekstfart**: $$f'(t) \text{ har enheten «enhet for } f \text{ per enhet for } t\text{»}$$
- **Deriverte av eksponentiell modell**: $$\left(a \cdot b^t\right)' = a \cdot b^t \cdot \ln b$$
- **Deriverte av potensmodell**: $$\left(a \cdot x^b\right)' = a \cdot b \cdot x^{b - 1}$$
- **Dobling i en potensmodell**: $$f(2x) = 2^b \cdot f(x)$$

## Nøkkelpunkter
- Svar i to deler: tallet med enhet, og hva det betyr i situasjonen. «$V'(20) \approx 572$: i 2020 økte verdien med omtrent 572 milliarder kroner per år.»
- I en eksponentiell modell er vekstfarten proporsjonal med verdien. Derfor vokser den absolutte økningen selv om prosenten er fast.
- En modell bygd på data fra et begrenset tidsrom kan ikke brukes langt utenfor det uten en vurdering. Sjekk om svaret er realistisk.
- Bruk CAS til å derivere og regne ut, men skriv tolkningen selv.

## Eksamensoppgaver
### eksamen-2: Verdien av et investeringsfond
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Verdien av et fond i milliarder kroner $t$ år etter 2000 er modellert ved $V(t) = 250 \cdot 1{,}15^t$. Bestem $V(20)$ og $V'(20)$, og gi en praktisk tolkning av svarene.

##### Hint
$V'(t) = 250 \cdot 1{,}15^t \cdot \ln 1{,}15$.

##### Løsning
$$V(20) \approx 4092, \qquad V'(20) = V(20) \cdot \ln 1{,}15 \approx 572$$
I 2020 var fondet verdt omtrent 4092 milliarder kroner, og verdien økte da med omtrent 572 milliarder kroner per år.

#### b)
Sammenlign den gjennomsnittlige vekstfarten i intervallene $[0, 10]$ og $[15, 25]$.

##### Hint
Regn ut $\frac{V(10) - V(0)}{10}$ og $\frac{V(25) - V(15)}{10}$.

##### Løsning
$$\frac{V(10) - V(0)}{10} \approx 76{,}1, \qquad \frac{V(25) - V(15)}{10} \approx 619{,}5$$
I 2000–2010 økte verdien med omtrent 76 milliarder kroner per år i gjennomsnitt, mens den i 2015–2025 økte med omtrent 620 milliarder per år. Med fast prosentvis vekst blir den årlige økningen i kroner større og større.

### eksamen-3: Potensmodell for appelsiner
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Tabellen viser diameter og masse for noen appelsiner.

| Diameter (cm) | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| Masse (g) | 105 | 168 | 250 | 355 | 488 |

Lag en modell på formen $m(x) = a \cdot x^b$ for massen som funksjon av diameteren $x$.

##### Hint
Bruk potensregresjon i regnearket.

##### Løsning
Potensregresjon gir
$$m(x) \approx 0{,}486 \cdot x^{3{,}00}$$
Det er rimelig: massen er proporsjonal med volumet, og volumet av en kule er proporsjonalt med diameteren i tredje.

#### b)
Bestem $m'(8)$, og gi en praktisk tolkning.

##### Hint
Deriver med potensregelen, eller bruk CAS.

##### Løsning
$$m'(x) = 0{,}486 \cdot 3{,}00 \cdot x^{2{,}00}, \qquad m'(8) \approx 94$$
Når diameteren er 8 cm, øker massen med omtrent 94 gram per centimeter økning i diameter.

#### c)
Hvor mange ganger større blir massen når diameteren dobles, ifølge modellen?

##### Hint
$m(2x) = 2^b \cdot m(x)$.

##### Løsning
$2^{3{,}00} \approx 8$. Massen blir omtrent 8 ganger så stor.

## Øvingsoppgaver
### oving-3: Vekstfart og gyldighet i en smittemodell
- nivå: vanskelig

#### a)
I starten av et utbrudd er antall smittede $S(t) = 20 \cdot 1{,}3^t$ etter $t$ dager. Bestem $S'(5)$, og gi en tolkning.

##### Hint
$S'(t) = 20 \cdot 1{,}3^t \cdot \ln 1{,}3$.

##### Løsning
$$S'(5) = 20 \cdot 1{,}3^5 \cdot \ln 1{,}3 \approx 19{,}5$$
Etter 5 dager øker antallet smittede med omtrent 20 per dag.

#### b)
Vurder om modellen kan brukes for $t = 60$.

##### Hint
Regn ut $S(60)$ og sammenlign med folketallet i Norge.

##### Løsning
$S(60) \approx 1{,}4 \cdot 10^8$, som er langt mer enn Norges befolkning på omtrent 5,6 millioner. Modellen kan ikke gjelde så lenge. Veksten må avta når mange allerede er smittet eller tiltak settes inn.

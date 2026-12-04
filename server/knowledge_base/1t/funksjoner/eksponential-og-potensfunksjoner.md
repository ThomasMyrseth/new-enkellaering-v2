---
tittel: Eksponentialfunksjoner og potensfunksjoner
rekkefølge: 3
---
I en eksponentialfunksjon står $x$ i eksponenten, og størrelsen endrer seg med samme prosent per enhet. I en potensfunksjon står $x$ i grunntallet.

## Regler
- **Eksponentialfunksjon** ($a > 0$, $b > 0$): $$f(x) = a \cdot b^x$$
- **Vekstfaktor** (økning eller nedgang på $p$ prosent per enhet): $$b = 1 + \frac{p}{100} \quad\text{eller}\quad b = 1 - \frac{p}{100}$$
- **Potensfunksjon**: $$f(x) = a \cdot x^b$$
- **Når $x$ dobles i en potensfunksjon**: $$f(2x) = 2^b \cdot f(x)$$

## Nøkkelpunkter
- I $a \cdot b^x$ er $a$ startverdien, $f(0) = a$, og $b$ er vekstfaktoren per enhet.
- $b > 1$ gir vekst, $0 < b < 1$ gir nedgang. Grafen til $a \cdot b^x$ har $y = 0$ som horisontal asymptote.
- En modell $a \cdot b^x + k$ nærmer seg $k$ når $b < 1$. Les tolkningen av $k$ fra teksten.
- Når to modeller skal sammenlignes, løs $f(x) > g(x)$ grafisk eller med CAS. Svar med årstall når $x$ er år etter et startår.

## Eksamensoppgaver
### eksamen-6: Papiravis og digital avis
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 1
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Antall abonnenter på papirutgaven av en lokalavis $x$ år etter 2012 er gitt ved $$P(x) = 2400 \cdot 0{,}9^x + 400$$ Vis på to ulike måter hvor mange som abonnerte på papirutgaven i 2012.

##### Hint
Året 2012 svarer til $x = 0$. Du kan regne ut $P(0)$, eller lese av grafen.

##### Løsning
Regning: $P(0) = 2400 \cdot 0{,}9^0 + 400 = 2400 + 400 = 2800$.

Grafisk: tegn $P$ og les av skjæringen med $y$-aksen, som er $(0, 2800)$. I 2012 abonnerte 2800 personer på papirutgaven.

#### b)
I 2018 abonnerte 800 personer på den digitale utgaven. Antallet økte med 8 % hvert år fra 2018 til 2025. Hvilket år var det for første gang flere abonnenter på den digitale utgaven enn på papirutgaven?

##### Hint
Med $x$ år etter 2012 er den digitale modellen $D(x) = 800 \cdot 1{,}08^{x - 6}$. Finn første hele $x$ der $D(x) > P(x)$.

##### Løsning
$$D(10) \approx 1088 < P(10) \approx 1237, \qquad D(11) \approx 1175 > P(11) \approx 1153$$
Det første året med flere digitale abonnenter er $x = 11$, altså 2023.

## Øvingsoppgaver
### oving-4: Verdifall på en bil
- nivå: lett

#### a)
En bil koster 250 000 kr og taper 12 % av verdien hvert år. Lag en modell for verdien etter $x$ år, og finn verdien etter 5 år.

##### Hint
Vekstfaktoren er $1 - \frac{12}{100}$.

##### Løsning
$$V(x) = 250\,000 \cdot 0{,}88^x, \qquad V(5) = 250\,000 \cdot 0{,}88^5 \approx 131\,933$$
Bilen er verdt omtrent 132 000 kr etter 5 år.

### oving-5: Potensfunksjon og dobling
- nivå: middels

#### a)
En potensfunksjon er gitt ved $f(x) = 2x^{1{,}5}$. Regn ut $f(4)$, og finn hvor mange ganger større funksjonsverdien blir når $x$ dobles.

##### Hint
$4^{1{,}5} = 4 \cdot \sqrt{4}$. Bruk $f(2x) = 2^b \cdot f(x)$.

##### Løsning
$$f(4) = 2 \cdot 4^{1{,}5} = 2 \cdot 8 = 16$$
$$f(2x) = 2 \cdot (2x)^{1{,}5} = 2^{1{,}5} \cdot f(x) \approx 2{,}83 \cdot f(x)$$
Funksjonsverdien blir omtrent 2,83 ganger så stor.

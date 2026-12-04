---
tittel: Bestemt integral og areal
rekkefølge: 2
---
Det bestemte integralet $\int_a^b f(x)\,dx$ er et tall. Når $f(x) \geq 0$ på $[a, b]$, er det arealet mellom grafen og $x$-aksen. Analysens fundamentalteorem gjør at vi kan regne det ut med en antiderivert.

## Regler
- **Analysens fundamentalteorem** ($F' = f$): $$\int_a^b f(x)\,dx = \Big[F(x)\Big]_a^b = F(b) - F(a)$$
- **Areal under en graf** ($f(x) \geq 0$ på $[a, b]$): $$A = \int_a^b f(x)\,dx$$
- **Areal mellom to grafer** ($f(x) \geq g(x)$ på $[a, b]$): $$A = \int_a^b \big(f(x) - g(x)\big)\,dx$$

## Nøkkelpunkter
- Konstanten $C$ forsvinner i et bestemt integral, fordi den trekkes fra seg selv.
- Når grafen ligger under $x$-aksen, blir integralet negativt. Arealet er da tallverdien.
- Areal mellom grafer: finn skjæringspunktene først, og sjekk hvilken graf som ligger øverst.
- En opplysning om et areal kan brukes til å bestemme en ukjent konstant, akkurat som et punkt.
- Se figuren [Areal under grafen](kb:s2/integrasjon/figur/areal-under-graf) for hvordan arealet vokser med øvre grense.

## Eksamensoppgaver
### eksamen-2: Finn f ut fra f′ og et areal
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Bestem et uttrykk for $f$ når du vet at

- $f'(x) = -\frac{4}{x^3}$
- arealet av området mellom grafen til $f$, $x$-aksen og linjene $x = 1$ og $x = 2$ er $\frac{3}{2}$, og området ligger over $x$-aksen.

##### Hint
Integrer $f'$ for å finne $f$ med en ukjent konstant $C$. Bruk så arealet til å bestemme $C$.

##### Løsning
$$f(x) = \int -4x^{-3}\,dx = 2x^{-2} + C = \frac{2}{x^2} + C$$
Området ligger over $x$-aksen, så arealet er integralet:
$$\int_1^2 \left(\frac{2}{x^2} + C\right)dx = \Big[-\frac{2}{x} + Cx\Big]_1^2 = (-1 + 2C) - (-2 + C) = 1 + C$$
$$1 + C = \frac{3}{2} \quad\Rightarrow\quad C = \frac{1}{2}$$
$$f(x) = \frac{2}{x^2} + \frac{1}{2}$$

## Øvingsoppgaver
### oving-3: Bestemt integral med logaritme
- nivå: middels

#### a)
Regn ut $$\int_1^e \frac{2}{x}\,dx$$

##### Hint
En antiderivert til $\frac{2}{x}$ er $2\ln x$ når $x > 0$.

##### Løsning
$$\int_1^e \frac{2}{x}\,dx = \Big[2\ln x\Big]_1^e = 2\ln e - 2\ln 1 = 2 \cdot 1 - 0 = 2$$

### oving-4: Areal mellom to grafer
- nivå: vanskelig

#### a)
Finn arealet av området mellom grafene til $f(x) = x^2$ og $g(x) = 2x$.

##### Hint
Løs $x^2 = 2x$ for å finne grensene. Sjekk hvilken graf som ligger øverst mellom dem.

##### Løsning
$x^2 = 2x$ gir $x = 0$ og $x = 2$. Mellom disse er $2x \geq x^2$, så
$$A = \int_0^2 \left(2x - x^2\right)dx = \Big[x^2 - \frac{x^3}{3}\Big]_0^2 = 4 - \frac{8}{3} = \frac{4}{3}$$

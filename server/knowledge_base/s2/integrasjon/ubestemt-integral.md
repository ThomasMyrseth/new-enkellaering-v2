---
tittel: Antiderivert og ubestemt integral
rekkefølge: 1
---
En antiderivert til $f$ er en funksjon $F$ der $F'(x) = f(x)$. Det ubestemte integralet $\int f(x)\,dx = F(x) + C$ samler alle antideriverte.

## Regler
- **Potensregelen** ($n \neq -1$): $$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C$$
- **Tilfellet $n = -1$**: $$\int \frac{1}{x}\,dx = \ln|x| + C$$
- **Eksponentialfunksjoner** ($k \neq 0$): $$\int e^{kx}\,dx = \frac{1}{k}e^{kx} + C$$
- **Konstant faktor og sum**: $$\int \big(a\,f(x) + b\,g(x)\big)\,dx = a\int f(x)\,dx + b\int g(x)\,dx$$
- **Telleren er den deriverte av nevneren**: $$\int \frac{u'(x)}{u(x)}\,dx = \ln|u(x)| + C$$

## Nøkkelpunkter
- Sjekk alltid svaret ved å derivere det: du skal få tilbake integranden.
- Konstanten $C$ hører med i alle ubestemte integraler.
- Når du kjenner ett punkt på grafen til $F$, kan du bestemme $C$.
- Se etter mønsteret $\frac{u'}{u}$: deriver nevneren og sammenlign med telleren før du begynner å regne.

## Eksamensoppgaver
### eksamen-1: Regn ut integralene
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Regn ut $$\int_0^1 \left(3e^x + 3x^2\right)dx$$

##### Hint
Finn en antiderivert til hvert ledd for seg, og sett inn grensene til slutt.

##### Løsning
$$\int_0^1 \left(3e^x + 3x^2\right)dx = \Big[3e^x + x^3\Big]_0^1 = (3e + 1) - (3 + 0) = 3e - 2$$

#### b)
Regn ut $$\int \frac{2x + 3}{x^2 + 3x - 4}\,dx$$

##### Hint
Deriver nevneren. Hva legger du merke til?

##### Løsning
Nevneren er $u(x) = x^2 + 3x - 4$, og $u'(x) = 2x + 3$, som er telleren. Da er
$$\int \frac{2x + 3}{x^2 + 3x - 4}\,dx = \int \frac{u'(x)}{u(x)}\,dx = \ln\left|x^2 + 3x - 4\right| + C$$

## Øvingsoppgaver
### oving-1: Ubestemt integral av et polynom
- nivå: lett

#### a)
Finn $$\int \left(4x^3 + 2\right)dx$$

##### Hint
Bruk potensregelen på hvert ledd. Husk at $2 = 2x^0$.

##### Løsning
$$\int \left(4x^3 + 2\right)dx = 4 \cdot \frac{x^4}{4} + 2x + C = x^4 + 2x + C$$

### oving-2: Finn den antideriverte gjennom et punkt
- nivå: middels

#### a)
$F$ er en antiderivert til $f(x) = 6x^2 - \frac{2}{x}$ for $x > 0$, og $F(1) = 3$. Bestem $F(x)$.

##### Hint
Finn først det ubestemte integralet med en ukjent $C$. Sett så inn $x = 1$.

##### Løsning
$$F(x) = \int \left(6x^2 - \frac{2}{x}\right)dx = 2x^3 - 2\ln x + C$$
$$F(1) = 2 - 0 + C = 3 \quad\Rightarrow\quad C = 1$$
$$F(x) = 2x^3 - 2\ln x + 1$$

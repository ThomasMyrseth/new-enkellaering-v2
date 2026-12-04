---
tittel: Bestemt integral og areal
rekkefølge: 3
---
Når $f(x) \geq 0$, er $\int_a^b f(x)\,dx$ arealet mellom grafen og $x$-aksen. Arealet mellom to grafer er integralet av den øverste minus den nederste.

## Regler
- **Areal under en graf** ($f(x) \geq 0$ på $[a, b]$): $$A = \int_a^b f(x)\,dx$$
- **Areal mellom to grafer** ($f(x) \geq g(x)$ på $[a, b]$): $$A = \int_a^b \big(f(x) - g(x)\big)\,dx$$
- **Funksjon fra den deriverte og ett punkt** ($f(x_0) = y_0$): $$f(x) = \int f'(x)\,dx \quad\text{der } C \text{ bestemmes av } f(x_0) = y_0$$

## Nøkkelpunkter
- Integralet blir negativt der grafen ligger under $x$-aksen. Arealet er da tallverdien, så del opp ved nullpunktene.
- Areal mellom grafer: finn skjæringspunktene først, og sjekk hvilken graf som ligger øverst.
- $\ln$-ledd dukker opp når du integrerer $\frac{1}{x}$. Skriv svaret eksakt, for eksempel $\frac{15}{2} - 8\ln 2$.

## Eksamensoppgaver
### eksamen-4: Finn f og et areal mellom grafer
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Om en funksjon $f$ vet du at den er definert for $x > 0$, at $f'(x) = \frac{3}{x^2}$, og at grafen går gjennom $(1, 2)$. Bestem $f(x)$.

##### Hint
Integrer $3x^{-2}$ og bruk punktet til å finne $C$.

##### Løsning
$$f(x) = \int 3x^{-2}\,dx = -\frac{3}{x} + C$$
$$f(1) = -3 + C = 2 \quad\Rightarrow\quad C = 5 \qquad f(x) = -\frac{3}{x} + 5$$

#### b)
Funksjonene $g(x) = x$ og $h(x) = -\frac{4}{x} + 5$ er gitt for $x > 0$. Finn arealet av området som er avgrenset av grafene til $g$ og $h$.

##### Hint
Løs $x = -\frac{4}{x} + 5$. Sjekk hvilken graf som ligger øverst mellom skjæringspunktene.

##### Løsning
$$x^2 - 5x + 4 = 0 \quad\Rightarrow\quad x = 1 \;\text{eller}\; x = 4$$
For $x = 2$ er $h(2) = 3 > g(2) = 2$, så $h$ ligger øverst.
$$A = \int_1^4 \left(5 - \frac{4}{x} - x\right)dx = \Big[5x - 4\ln x - \frac{x^2}{2}\Big]_1^4$$
$$= (20 - 4\ln 4 - 8) - \left(5 - 0 - \frac{1}{2}\right) = \frac{15}{2} - 8\ln 2$$

## Øvingsoppgaver
### oving-6: Areal under en parabel
- nivå: lett

#### a)
Finn arealet mellom grafen til $f(x) = x^2 + 1$ og $x$-aksen fra $x = 0$ til $x = 3$.

##### Hint
$f(x) > 0$ overalt, så arealet er integralet.

##### Løsning
$$\int_0^3 \left(x^2 + 1\right)dx = \Big[\frac{x^3}{3} + x\Big]_0^3 = 9 + 3 = 12$$

### oving-7: Fundamentalteoremet baklengs
- nivå: middels

#### a)
La $F(x) = \int_0^x e^{t^2}\,dt$. Bestem $F'(x)$ og $F(0)$, og forklar hvorfor $F$ er voksende.

##### Hint
Bruk den andre formen av analysens fundamentalteorem.

##### Løsning
$$F'(x) = e^{x^2} \qquad F(0) = \int_0^0 e^{t^2}\,dt = 0$$
$F'(x) = e^{x^2} > 0$ for alle $x$, så $F$ er voksende. Vi trenger ikke kjenne en formel for $F$ for å se dette.

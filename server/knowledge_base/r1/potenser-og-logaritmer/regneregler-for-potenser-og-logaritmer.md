---
tittel: Regneregler for potenser og logaritmer
rekkefølge: 1
---
En logaritme svarer på spørsmålet «hvilken eksponent må grunntallet ha for å gi dette tallet?». $\lg x$ har grunntall 10, og $\ln x$ har grunntall $e$.

## Regler
- **Potensregler** ($a > 0$): $$a^m \cdot a^n = a^{m+n} \qquad \frac{a^m}{a^n} = a^{m-n} \qquad \left(a^m\right)^n = a^{m \cdot n}$$
- **Rot som potens** ($a > 0$): $$\sqrt[n]{a^m} = a^{\frac{m}{n}}$$
- **Definisjonen av logaritmen** ($b > 0$): $$10^{\lg b} = b \qquad e^{\ln b} = b \qquad \lg 10^x = x \qquad \ln e^x = x$$
- **Logaritmereglene** ($a, b > 0$): $$\ln(a \cdot b) = \ln a + \ln b \qquad \ln\frac{a}{b} = \ln a - \ln b \qquad \ln a^p = p\ln a$$
- **Andre grunntall** ($a > 0$, $a \neq 1$, $b > 0$): $$\log_a b = \frac{\ln b}{\ln a}$$

## Nøkkelpunkter
- De samme reglene gjelder for $\lg$, $\ln$ og $\log_a$.
- Vanlige feil: $\ln(a + b)$ er **ikke** $\ln a + \ln b$, og $(\ln x)^2$ er **ikke** $2\ln x$.
- $\lg 1 = \ln 1 = 0$, $\lg 10 = 1$ og $\ln e = 1$. Disse verdiene brukes hele tiden på del 1.
- Sammenligne tall uten hjelpemidler: skriv dem med samme grunntall, eller plasser hvert tall mellom to hele tall.
- Logaritmen er bare definert for positive tall. Sjekk det når du forenkler uttrykk med variabler.

## Eksamensoppgaver
### eksamen-1: Sorter og forenkle logaritmeuttrykk
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
Sorter uttrykkene i stigende rekkefølge. Husk å begrunne svaret.
$$\log_3 27 \qquad e^{2\ln 1} \qquad \lg 5 \qquad \sqrt[3]{2^4}$$

##### Hint
Regn ut de uttrykkene som blir hele tall. Plasser de andre mellom to hele tall.

##### Løsning
- $\log_3 27 = 3$, fordi $3^3 = 27$.
- $e^{2\ln 1} = e^{2 \cdot 0} = e^0 = 1$.
- $0 < \lg 5 < 1$, fordi $10^0 < 5 < 10^1$.
- $\sqrt[3]{2^4} = \sqrt[3]{16}$. Siden $2^3 = 8 < 16 < 27 = 3^3$, er $2 < \sqrt[3]{16} < 3$.

$$\lg 5 < e^{2\ln 1} < \sqrt[3]{2^4} < \log_3 27$$

#### b)
Skriv så enkelt som mulig
$$\lg\left(a^2 b\right) - \lg\frac{a}{b^2} + \lg(10b)$$

##### Hint
Del opp hvert ledd med logaritmereglene før du samler like ledd. Husk at $\lg 10 = 1$.

##### Løsning
$$\lg\left(a^2 b\right) - \lg\frac{a}{b^2} + \lg(10b) = \left(2\lg a + \lg b\right) - \left(\lg a - 2\lg b\right) + \left(1 + \lg b\right)$$
$$= \lg a + 4\lg b + 1$$

## Øvingsoppgaver
### oving-1: Forenkle potenser og logaritmer
- nivå: lett

#### a)
Regn ut $$\ln e^3 + \ln\frac{1}{e}$$

##### Hint
Skriv $\frac{1}{e}$ som $e^{-1}$, og bruk $\ln e^x = x$.

##### Løsning
$$\ln e^3 + \ln e^{-1} = 3 + (-1) = 2$$

#### b)
Skriv som én potens av $a$ ($a > 0$): $$\frac{a^3 \cdot a^{-1}}{\sqrt{a}}$$

##### Hint
Skriv $\sqrt{a} = a^{\frac{1}{2}}$ og legg sammen eksponentene.

##### Løsning
$$\frac{a^3 \cdot a^{-1}}{a^{\frac{1}{2}}} = a^{3 - 1 - \frac{1}{2}} = a^{\frac{3}{2}}$$

---
tittel: Derivasjonsregler
rekkefølge: 2
---
Med noen få grunnregler og reglene for produkt, brøk og kjerne kan vi derivere alle funksjonene i R1 uten å gå veien om definisjonen.

## Regler
- **Potens**: $$\left(x^n\right)' = n x^{n-1}$$
- **Eksponential og logaritme** ($a > 0$, $x > 0$ for $\ln x$): $$\left(e^{x}\right)' = e^{x} \qquad \left(a^{x}\right)' = a^{x}\ln a \qquad \left(\ln x\right)' = \frac{1}{x}$$
- **Produktregelen**: $$(u \cdot v)' = u' v + u v'$$
- **Brøkregelen**: $$\left(\frac{u}{v}\right)' = \frac{u' v - u v'}{v^2}$$
- **Kjerneregelen**: $$\big(g(u(x))\big)' = g'(u) \cdot u'(x)$$

## Nøkkelpunkter
- Konstantledd forsvinner. $\left(2\pi\right)' = 0$ og $\left(\pi^2\right)' = 0$ er vanlige feller på del 1.
- $\left(\ln(kx)\right)' = \frac{1}{x}$ for $k > 0$, fordi $\ln(kx) = \ln k + \ln x$.
- Skriv $\frac{3}{x - 2} = 3(x - 2)^{-1}$ og bruk kjerneregelen. Det er ofte raskere enn brøkregelen.
- $\left(e^{kx}\right)' = k e^{kx}$. Glem ikke den indre deriverte.
- Faktoriser svaret når du skal bruke det videre, for eksempel i en fortegnslinje.

## Eksamensoppgaver
### eksamen-1: Produkt med logaritme
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Deriver funksjonen $$f(x) = 3x^2 \cdot \ln(2x)$$

##### Hint
Bruk produktregelen. Den deriverte av $\ln(2x)$ er $\frac{1}{x}$.

##### Løsning
$$f'(x) = 6x \cdot \ln(2x) + 3x^2 \cdot \frac{1}{x} = 6x\ln(2x) + 3x$$

### eksamen-2: Polynom og brøk
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
Deriver funksjonen $$h(x) = 2x^3 + 4 - \frac{5}{x + 1}$$

##### Hint
Skriv brøken som $5(x + 1)^{-1}$.

##### Løsning
$$h'(x) = 6x^2 - 5 \cdot (-1)(x + 1)^{-2} = 6x^2 + \frac{5}{(x + 1)^2}$$

### eksamen-3: Eksponentialfunksjon og konstantledd
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Deriver funksjonen $$f(x) = e^{-3x} + \frac{1}{4}x^4 - \pi^2$$

##### Hint
$\pi^2$ er et tall. Bruk kjerneregelen på $e^{-3x}$.

##### Løsning
$$f'(x) = -3e^{-3x} + x^3$$

## Øvingsoppgaver
### oving-3: Produkt og kjerne
- nivå: middels

#### a)
Deriver $f(x) = x^3 e^{2x}$, og skriv svaret på faktorisert form.

##### Hint
Produktregelen, og $\left(e^{2x}\right)' = 2e^{2x}$. Sett $x^2 e^{2x}$ utenfor.

##### Løsning
$$f'(x) = 3x^2 e^{2x} + x^3 \cdot 2e^{2x} = x^2 e^{2x}(2x + 3)$$

### oving-4: Brøkregelen med logaritme
- nivå: vanskelig

#### a)
Deriver $f(x) = \frac{\ln x}{x^2}$, og finn $x$-verdien der $f'(x) = 0$.

##### Hint
Bruk brøkregelen og forkort med $x$.

##### Løsning
$$f'(x) = \frac{\frac{1}{x} \cdot x^2 - \ln x \cdot 2x}{x^4} = \frac{x - 2x\ln x}{x^4} = \frac{1 - 2\ln x}{x^3}$$
$$1 - 2\ln x = 0 \quad\Rightarrow\quad \ln x = \frac{1}{2} \quad\Rightarrow\quad x = e^{\frac{1}{2}} = \sqrt{e}$$

---
tittel: Derivasjonsregler
rekkefølge: 2
---
Med noen få grunnregler og tre sammensetningsregler (produkt, brøk og kjerne) kan vi derivere alle funksjonene i S1.

## Regler
- **Potens**: $$\left(x^n\right)' = n x^{n - 1}$$
- **Eksponential og logaritme** ($x > 0$ for $\ln x$): $$\left(e^x\right)' = e^x, \qquad \left(e^{kx}\right)' = k e^{kx}, \qquad \left(\ln x\right)' = \frac{1}{x}$$
- **Produktregelen**: $$(u \cdot v)' = u' \cdot v + u \cdot v'$$
- **Brøkregelen**: $$\left(\frac{u}{v}\right)' = \frac{u' \cdot v - u \cdot v'}{v^2}$$
- **Kjerneregelen**: $$\big(g(u(x))\big)' = g'(u) \cdot u'(x)$$

## Nøkkelpunkter
- Konstanter forsvinner ved derivasjon, også $\pi$ og $e^2$.
- $\ln(kx) = \ln k + \ln x$, så $\left(\ln(kx)\right)' = \frac{1}{x}$.
- Skriv $\frac{a}{x + b}$ som $a(x + b)^{-1}$ og bruk kjerneregelen: den deriverte er $-\frac{a}{(x + b)^2}$.
- Faktoriser svaret når oppgaven senere spør etter nullpunkter til $f'$. Sett felles faktor som $e^{x}$ utenfor.

## Eksamensoppgaver
### eksamen-3: Produktregelen med ln
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Deriver funksjonen $f(x) = 3x^2 \cdot \ln(2x)$.

##### Hint
Bruk produktregelen med $u = 3x^2$ og $v = \ln(2x)$.

##### Løsning
$$f'(x) = 6x \cdot \ln(2x) + 3x^2 \cdot \frac{1}{x} = 6x\ln(2x) + 3x$$

### eksamen-4: Brøkregelen med e
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
Deriver funksjonen $$f(x) = \frac{e^{3x}}{x}$$

##### Hint
Bruk brøkregelen. Den deriverte av $e^{3x}$ er $3e^{3x}$.

##### Løsning
$$f'(x) = \frac{3e^{3x} \cdot x - e^{3x} \cdot 1}{x^2} = \frac{e^{3x}(3x - 1)}{x^2}$$

### eksamen-5: Kjerneregelen
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Deriver $$g(x) = 4x^2 + 1 - \frac{2}{x + 3}$$

##### Hint
Skriv brøken som $2(x + 3)^{-1}$.

##### Løsning
$$g'(x) = 8x - 2 \cdot (-1)(x + 3)^{-2} = 8x + \frac{2}{(x + 3)^2}$$

#### b)
Deriver $$h(x) = (2x - 1)^4 + \ln(5x)$$

##### Hint
Kjernen i første ledd er $u = 2x - 1$ med $u' = 2$.

##### Løsning
$$h'(x) = 4(2x - 1)^3 \cdot 2 + \frac{5}{5x} = 8(2x - 1)^3 + \frac{1}{x}$$

## Øvingsoppgaver
### oving-3: Deriver et polynom
- nivå: lett

#### a)
Deriver $f(x) = 4x^3 - 2x + 7$.

##### Hint
Bruk potensregelen på hvert ledd. Konstanten forsvinner.

##### Løsning
$$f'(x) = 12x^2 - 2$$

### oving-4: Produkt og kjerne
- nivå: middels

#### a)
Deriver $f(x) = x^2 e^{-x}$, og faktoriser svaret.

##### Hint
Produktregelen, og $\left(e^{-x}\right)' = -e^{-x}$.

##### Løsning
$$f'(x) = 2x e^{-x} + x^2 \cdot \left(-e^{-x}\right) = (2x - x^2)e^{-x} = x(2 - x)e^{-x}$$

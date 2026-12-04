---
tittel: Derivasjonsregler
rekkefølge: 1
---
Med noen få regler kan vi derivere alle funksjonene i S2: polynomer, $e^x$, $\ln x$ og sammensetninger av dem. Kjerneregelen er den som oftest glemmes.

## Regler
- **Potensregelen**: $$\left(x^n\right)' = n\,x^{n - 1}$$
- **Eksponentialfunksjoner** ($k$ konstant): $$\left(e^{kx}\right)' = k\,e^{kx} \qquad \left(a^x\right)' = a^x \ln a$$
- **Logaritmen** ($x > 0$): $$\left(\ln x\right)' = \frac{1}{x}$$
- **Kjerneregelen** ($u$ er kjernen): $$\big(g(u(x))\big)' = g'(u) \cdot u'(x)$$
- **Produktregelen**: $$(u \cdot v)' = u' \cdot v + u \cdot v'$$
- **Brøkregelen** ($v \neq 0$): $$\left(\frac{u}{v}\right)' = \frac{u' \cdot v - u \cdot v'}{v^2}$$

## Nøkkelpunkter
- Se etter kjernen: i $e^{0{,}2t - 1}$ er kjernen $0{,}2t - 1$, og den deriverte blir $0{,}2\,e^{0{,}2t - 1}$.
- $\ln\left(x^2 + 1\right)$ deriveres med kjerneregelen: $\frac{2x}{x^2 + 1}$.
- Faktoriser svaret, for eksempel $(2x - x^2)e^{-x} = x(2 - x)e^{-x}$. Da er fortegnslinja lett å lage.
- Sjekk med CAS på del 2, men vis regelen på del 1.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Deriver en sum av funksjoner
- nivå: lett

#### a)
Deriver $f(x) = 3e^{2x} - 4\ln x + x^3$, $x > 0$.

##### Hint
Deriver ledd for ledd. Bruk $\left(e^{kx}\right)' = k\,e^{kx}$ på det første leddet.

##### Løsning
$$f'(x) = 3 \cdot 2e^{2x} - 4 \cdot \frac{1}{x} + 3x^2 = 6e^{2x} - \frac{4}{x} + 3x^2$$

### oving-2: Produktregel og kjerneregel
- nivå: middels

#### a)
Deriver $g(x) = x^2 e^{-x}$ og faktoriser svaret.

##### Hint
Bruk produktregelen med $u = x^2$ og $v = e^{-x}$. Husk at $\left(e^{-x}\right)' = -e^{-x}$.

##### Løsning
$$g'(x) = 2x \cdot e^{-x} + x^2 \cdot \left(-e^{-x}\right) = \left(2x - x^2\right)e^{-x} = x(2 - x)e^{-x}$$

#### b)
Deriver $h(x) = \ln\left(x^2 + 1\right)$.

##### Hint
Kjernen er $u = x^2 + 1$, og $(\ln u)' = \frac{1}{u} \cdot u'$.

##### Løsning
$$h'(x) = \frac{1}{x^2 + 1} \cdot 2x = \frac{2x}{x^2 + 1}$$

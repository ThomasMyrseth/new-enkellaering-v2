---
tittel: Funksjonsdrøfting
rekkefølge: 2
---
Fortegnet til $f'$ forteller hvor grafen stiger og synker, og fortegnet til $f''$ forteller hvor grafen krummer opp eller ned. Topp- og bunnpunkter finner vi der $f'$ skifter fortegn, og vendepunkter der $f''$ skifter fortegn.

## Regler
- **Monotoni**: $$f'(x) > 0 \Rightarrow f \text{ stiger}, \qquad f'(x) < 0 \Rightarrow f \text{ synker}$$
- **Topp- eller bunnpunkt** ($f'$ skifter fortegn i $x_0$): $$f'(x_0) = 0$$
- **Vendepunkt** ($f''$ skifter fortegn i $x_0$): $$f''(x_0) = 0$$
- **Krumning**: $$f''(x) > 0 \Rightarrow \text{hul side opp}, \qquad f''(x) < 0 \Rightarrow \text{hul side ned}$$

## Nøkkelpunkter
- $f'(x_0) = 0$ er ikke nok. Lag fortegnslinje og sjekk at $f'$ faktisk skifter fortegn.
- $e^{kx}$ er alltid positiv, så fortegnet til $\left(2 - x\right)e^{-x}$ bestemmes av $2 - x$.
- I et vendepunkt er vekstfarten størst eller minst. Det brukes mye i vekstmodeller.
- Oppgi både $x$-verdien og funksjonsverdien når oppgaven spør etter et punkt.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Toppunkt og vendepunkt
- nivå: vanskelig

#### a)
Funksjonen $f$ er gitt ved $f(x) = x\,e^{-\frac{x}{2}}$, $x \geq 0$. Bestem toppunktet på grafen.

##### Hint
Bruk produktregelen og faktoriser ut $e^{-\frac{x}{2}}$. Fortegnet bestemmes av den andre faktoren.

##### Løsning
$$f'(x) = e^{-\frac{x}{2}} + x \cdot \left(-\frac{1}{2}\right)e^{-\frac{x}{2}} = \left(1 - \frac{x}{2}\right)e^{-\frac{x}{2}}$$
$f'(x) > 0$ for $x < 2$ og $f'(x) < 0$ for $x > 2$. Toppunktet er
$$\left(2, f(2)\right) = \left(2, \frac{2}{e}\right) \approx (2;\ 0{,}74)$$

#### b)
Bestem vendepunktet på grafen.

##### Hint
Deriver $f'(x) = \left(1 - \frac{x}{2}\right)e^{-\frac{x}{2}}$ én gang til med produktregelen.

##### Løsning
$$f''(x) = -\frac{1}{2}e^{-\frac{x}{2}} + \left(1 - \frac{x}{2}\right)\left(-\frac{1}{2}\right)e^{-\frac{x}{2}} = \left(\frac{x}{4} - 1\right)e^{-\frac{x}{2}}$$
$f''$ skifter fortegn i $x = 4$. Vendepunktet er
$$\left(4, \frac{4}{e^2}\right) \approx (4;\ 0{,}54)$$

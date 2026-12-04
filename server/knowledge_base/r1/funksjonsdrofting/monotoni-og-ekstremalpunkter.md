---
tittel: Monotoni og ekstremalpunkter
rekkefølge: 1
---
Fortegnet til $f'(x)$ forteller om grafen stiger eller synker. Der $f'$ skifter fortegn, har grafen et topp- eller bunnpunkt.

## Regler
- **Monotoni**: $$f'(x) > 0 \Rightarrow f \text{ vokser} \qquad f'(x) < 0 \Rightarrow f \text{ avtar}$$
- **Toppunkt og bunnpunkt** ($f'(a) = 0$): $$f' \text{ skifter fra } + \text{ til } - \Rightarrow \text{toppunkt} \qquad f' \text{ skifter fra } - \text{ til } + \Rightarrow \text{bunnpunkt}$$
- **Andrederiverttesten** ($f'(a) = 0$): $$f''(a) < 0 \Rightarrow \text{toppunkt} \qquad f''(a) > 0 \Rightarrow \text{bunnpunkt}$$

## Nøkkelpunkter
- Faktoriser $f'(x)$ og lag en fortegnslinje for hver faktor. $e^x > 0$ for alle $x$, så den faktoren påvirker ikke fortegnet.
- Et punkt har to koordinater. Regn ut $f(a)$ også.
- «Vis at $f'(x) = \dots$»: deriver $f$ og omform til det oppgitte uttrykket. Ikke start med svaret.
- I en avgrenset definisjonsmengde må endepunktene også undersøkes.

## Eksamensoppgaver
### eksamen-1: Drøfting av en eksponentialfunksjon
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
En funksjon er gitt ved $f(x) = e^x\left(4 - e^x\right)$. Bestem eventuelle nullpunkter til $f$.

##### Hint
Et produkt er null når en av faktorene er null. Kan $e^x$ være null?

##### Løsning
$e^x > 0$, så $f(x) = 0$ bare når
$$4 - e^x = 0 \quad\Rightarrow\quad e^x = 4 \quad\Rightarrow\quad x = \ln 4$$

#### b)
Vis at $f'(x) = 2e^x\left(2 - e^x\right)$.

##### Hint
Gang ut først: $f(x) = 4e^x - e^{2x}$.

##### Løsning
$$f'(x) = 4e^x - 2e^{2x} = 2e^x\left(2 - e^x\right)$$

#### c)
Bestem koordinatene til eventuelle topp- eller bunnpunkter, og avgjør hva slags punkter det er.

##### Hint
Bare faktoren $2 - e^x$ kan skifte fortegn.

##### Løsning
$$2 - e^x = 0 \quad\Rightarrow\quad x = \ln 2$$
For $x < \ln 2$ er $2 - e^x > 0$, og for $x > \ln 2$ er $2 - e^x < 0$. $f'$ skifter fra $+$ til $-$, så det er et toppunkt.
$$f(\ln 2) = 2(4 - 2) = 4$$
Toppunktet er $(\ln 2, 4)$.

### eksamen-2: Produkt av eksponentialfunksjon og kvadrat
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
En funksjon er gitt ved $g(x) = e^x (x - 2)^2$. Bestem eventuelle nullpunkter til $g$.

##### Hint
$e^x$ er aldri null.

##### Løsning
$$(x - 2)^2 = 0 \quad\Rightarrow\quad x = 2$$

#### b)
Vis at $g'(x) = x(x - 2)e^x$.

##### Hint
Bruk produktregelen og sett $e^x(x - 2)$ utenfor.

##### Løsning
$$g'(x) = e^x(x - 2)^2 + e^x \cdot 2(x - 2) = e^x(x - 2)\big((x - 2) + 2\big) = x(x - 2)e^x$$

#### c)
Finn koordinatene til eventuelle topp- og bunnpunkter på grafen til $g$.

##### Hint
Lag fortegnslinje for $x$ og $x - 2$.

##### Løsning
$g'(x) = 0$ for $x = 0$ og $x = 2$.

- $x < 0$: $g'(x) > 0$
- $0 < x < 2$: $g'(x) < 0$
- $x > 2$: $g'(x) > 0$

$$g(0) = e^0 \cdot 4 = 4 \qquad g(2) = 0$$
Toppunkt $(0, 4)$ og bunnpunkt $(2, 0)$.

## Øvingsoppgaver
### oving-1: Bunnpunkt for en andregradsfunksjon
- nivå: lett

#### a)
Finn hvor $f(x) = x^2 - 4x + 1$ vokser og avtar, og finn bunnpunktet.

##### Hint
$f'(x) = 2x - 4$.

##### Løsning
$f'(x) = 2(x - 2)$ er negativ for $x < 2$ og positiv for $x > 2$. $f$ avtar for $x < 2$ og vokser for $x > 2$.
$$f(2) = 4 - 8 + 1 = -3$$
Bunnpunktet er $(2, -3)$.

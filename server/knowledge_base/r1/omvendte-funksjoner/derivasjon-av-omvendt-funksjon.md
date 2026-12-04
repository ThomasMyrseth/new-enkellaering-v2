---
tittel: Derivasjon av omvendt funksjon
rekkefølge: 2
---
Når grafen speiles om $y = x$, blir stigningstallet til tangenten invertert. Derfor kan vi finne $g'$ uten å kjenne uttrykket for $g$.

## Regler
- **Den deriverte til den omvendte funksjonen** ($f'\big(g(x)\big) \neq 0$): $$g'(x) = \frac{1}{f'\big(g(x)\big)}$$
- **I et punkt** ($f(a) = b$, $f'(a) \neq 0$): $$g'(b) = \frac{1}{f'(a)}$$
- **Eksempel** ($g = \ln$ er omvendt til $f = e^x$): $$(\ln x)' = \frac{1}{e^{\ln x}} = \frac{1}{x}$$

## Nøkkelpunkter
- Finn først $a$ slik at $f(a) = b$. Da er $g(b) = a$, og punktet $(b, a)$ ligger på grafen til $g$.
- En tangent til $f$ med stigningstall $m$ i $(a, b)$ svarer til en tangent til $g$ med stigningstall $\frac{1}{m}$ i $(b, a)$.
- Er $f'(a) = 0$, har grafen til $g$ en loddrett tangent i $(f(a), a)$, og $g$ er ikke deriverbar der.

## Eksamensoppgaver
### eksamen-2: Den deriverte til en omvendt logaritmefunksjon
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
Funksjonen $f(x) = \ln(2x - 1)$ har en omvendt funksjon $g$. Bestem $g'(0)$.

##### Hint
Finn $a$ slik at $f(a) = 0$. Da er $g'(0) = \frac{1}{f'(a)}$.

##### Løsning
$$\ln(2a - 1) = 0 \quad\Rightarrow\quad 2a - 1 = 1 \quad\Rightarrow\quad a = 1$$
$$f'(x) = \frac{2}{2x - 1} \qquad f'(1) = 2$$
$$g'(0) = \frac{1}{f'(1)} = \frac{1}{2}$$

### eksamen-3: Tangenter til grafen til en omvendt funksjon
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 2
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Funksjonen $f(x) = x^3 - 6x^2 + 5$ har definisjonsmengden $I = [a, b]$. Bestem det største intervallet $I$ slik at $f$ har en omvendt funksjon $g$ når $1 \in I$.

##### Hint
$f$ må være strengt monoton på $I$. Finn der $f'$ skifter fortegn.

##### Løsning
$$f'(x) = 3x^2 - 12x = 3x(x - 4)$$
$f'(x) \leq 0$ på $[0, 4]$, med likhet bare i endepunktene, så $f$ er strengt avtakende der. Utenfor skifter $f'$ fortegn. Det største intervallet som inneholder 1, er
$$I = [0, 4]$$

#### b)
Bestem stigningstallet til tangenten til grafen til $g$ i punktet $(0, 1)$.

##### Hint
$(0, 1)$ på grafen til $g$ svarer til $(1, 0)$ på grafen til $f$.

##### Løsning
$f(1) = 1 - 6 + 5 = 0$ og $f'(1) = 3 - 12 = -9$.
$$g'(0) = \frac{1}{f'(1)} = -\frac{1}{9}$$

#### c)
Grafen til $g$ har en annen tangent med samme stigningstall. Bestem koordinatene til tangeringspunktet.

##### Hint
Finn de andre $x$-verdiene i $I$ der $f'(x) = -9$.

##### Løsning
$$3x^2 - 12x = -9 \quad\Rightarrow\quad x^2 - 4x + 3 = 0 \quad\Rightarrow\quad x = 1 \;\text{eller}\; x = 3$$
$$f(3) = 27 - 54 + 5 = -22$$
Punktet $(3, -22)$ på grafen til $f$ svarer til tangeringspunktet $(-22, 3)$ på grafen til $g$.

## Øvingsoppgaver
### oving-3: Omvendt funksjon uten uttrykk
- nivå: vanskelig

#### a)
La $f(x) = x^3 + x$. Forklar at $f$ har en omvendt funksjon $g$, og finn likningen for tangenten til grafen til $g$ i punktet $(2, 1)$.

##### Hint
Er $f'(x)$ alltid positiv? Sjekk at $f(1) = 2$.

##### Løsning
$f'(x) = 3x^2 + 1 > 0$ for alle $x$, så $f$ er strengt voksende og har en omvendt funksjon.

$f(1) = 2$, så $g(2) = 1$, og $f'(1) = 4$ gir
$$g'(2) = \frac{1}{4}$$
$$y = \frac{1}{4}(x - 2) + 1 = \frac{1}{4}x + \frac{1}{2}$$

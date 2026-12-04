---
tittel: Omvendt funksjon
rekkefølge: 1
---
$f$ har en omvendt funksjon $g$ når hver funksjonsverdi bare kommer fra én $x$-verdi. Da bytter $g$ om på rollene til $x$ og $y$.

## Regler
- **Når finnes en omvendt funksjon** ($f$ er én-entydig, for eksempel strengt voksende eller strengt avtakende): $$x_1 \neq x_2 \;\Rightarrow\; f(x_1) \neq f(x_2)$$
- **Definisjon**: $$g(y) = x \;\Leftrightarrow\; f(x) = y \qquad D_g = V_f \qquad V_g = D_f$$
- **Sammensetning**: $$f\big(g(x)\big) = x \qquad g\big(f(x)\big) = x$$
- **Viktig par**: $$y = e^{x} \;\Leftrightarrow\; x = \ln y$$

## Nøkkelpunkter
- Grafen til $g$ er speilbildet av grafen til $f$ om linja $y = x$.
- Slik finner du $g$: løs $y = f(x)$ for $x$, og bytt så navn på $x$ og $y$.
- Er $f$ ikke monoton, kan du begrense definisjonsmengden. $f(x) = x^2$ har en omvendt funksjon på $[0, \to\rangle$.
- $D_g$ er verdimengden til $f$. Det er ikke nødvendigvis alle $x$ der uttrykket for $g$ gir mening.

## Eksamensoppgaver
### eksamen-1: Påstand om en omvendt funksjon
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 5b
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
En funksjon er gitt ved $g(x) = e^{x + 2} - 1$, $x \in \mathbb{R}$.

**Påstand:** Den omvendte funksjonen er $g^{-1}(x) = \ln(x + 1) - 2$ med $D_{g^{-1}} = \langle 0, \to \rangle$.

Avgjør om påstanden er sann eller usann. Forklar hvordan du resonnerer.

##### Hint
Finn uttrykket for den omvendte funksjonen. Hva er verdimengden til $g$?

##### Løsning
$$y = e^{x + 2} - 1 \quad\Rightarrow\quad e^{x + 2} = y + 1 \quad\Rightarrow\quad x = \ln(y + 1) - 2$$
Uttrykket stemmer. Men $e^{x + 2}$ tar alle positive verdier, så $V_g = \langle -1, \to \rangle$. Da er $D_{g^{-1}} = V_g = \langle -1, \to \rangle$, ikke $\langle 0, \to \rangle$. Påstanden er usann.

## Øvingsoppgaver
### oving-1: Omvendt lineær funksjon
- nivå: lett

#### a)
Finn den omvendte funksjonen til $f(x) = 2x + 3$.

##### Hint
Løs $y = 2x + 3$ for $x$.

##### Løsning
$$y = 2x + 3 \quad\Rightarrow\quad x = \frac{y - 3}{2}$$
$$g(x) = \frac{x - 3}{2}$$

### oving-2: Omvendt eksponentialfunksjon
- nivå: middels

#### a)
Finn den omvendte funksjonen $g$ til $f(x) = e^{2x} + 1$, $x \in \mathbb{R}$, og bestem $D_g$.

##### Hint
Isoler $e^{2x}$ og ta $\ln$ på begge sider.

##### Løsning
$$y = e^{2x} + 1 \quad\Rightarrow\quad 2x = \ln(y - 1) \quad\Rightarrow\quad x = \frac{1}{2}\ln(y - 1)$$
$$g(x) = \frac{1}{2}\ln(x - 1)$$
$e^{2x} > 0$, så $V_f = \langle 1, \to \rangle$ og $D_g = \langle 1, \to \rangle$.

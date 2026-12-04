---
tittel: Kontinuitet og delt forskrift
rekkefølge: 2
---
En funksjon er kontinuerlig i et punkt når grafen henger sammen der. For funksjoner med delt forskrift må vi sjekke skjøtene mellom delene.

## Regler
- **Kontinuitet i $x = a$** ($a$ i definisjonsmengden): $$\lim_{x \to a} f(x) = f(a)$$
- **Ved en skjøt** (venstre og høyre grenseverdi): $$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = f(a)$$
- **Delt forskrift**: $$f(x) = \begin{cases} g(x), & x < a \\ h(x), & x \geq a \end{cases}$$

## Nøkkelpunkter
- Polynomer, eksponentialfunksjoner og logaritmefunksjoner er kontinuerlige i hele definisjonsmengden. Problemene oppstår i skjøtene.
- Sjekk tre ting: grenseverdien fra venstre, grenseverdien fra høyre og funksjonsverdien i punktet.
- Bestem ukjente konstanter ved å kreve at delene møtes i skjøten.
- Diskontinuerlige funksjoner i praksis: porto etter vektklasser, parkering per påbegynte time, trinnskatt og strømstøtte med grenseverdier.

## Eksamensoppgaver
### eksamen-5: Er funksjonene kontinuerlige i null?
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Avgjør om $f$ er kontinuerlig i $x = 0$:
$$f(x) = \begin{cases} 3 - x^2, & x < 0 \\ 3e^{-x}, & x \geq 0 \end{cases}$$

##### Hint
Regn ut grenseverdien fra venstre og $f(0)$.

##### Løsning
$$\lim_{x \to 0^-} \left(3 - x^2\right) = 3, \qquad f(0) = 3e^0 = 3, \qquad \lim_{x \to 0^+} 3e^{-x} = 3$$
Alle tre er like, så $f$ er kontinuerlig i $x = 0$.

#### b)
Avgjør om $g$ er kontinuerlig i $x = 0$:
$$g(x) = \begin{cases} 3 - x^2, & x < 0 \\ 1, & x = 0 \\ 3e^{-x}, & x > 0 \end{cases}$$

##### Hint
Sammenlign grenseverdien med funksjonsverdien $g(0)$.

##### Løsning
Grenseverdien fra begge sider er 3, men $g(0) = 1$. Siden $\lim_{x \to 0} g(x) \neq g(0)$, er $g$ ikke kontinuerlig i $x = 0$.

## Øvingsoppgaver
### oving-4: Bestem en konstant
- nivå: middels

#### a)
Bestem $a$ slik at $f$ blir kontinuerlig:
$$f(x) = \begin{cases} x^2 + a, & x \leq 2 \\ 3x - 1, & x > 2 \end{cases}$$

##### Hint
Krev at begge delene gir samme verdi i $x = 2$.

##### Løsning
$$2^2 + a = 3 \cdot 2 - 1 \quad\Rightarrow\quad 4 + a = 5 \quad\Rightarrow\quad a = 1$$

### oving-5: To konstanter og tre deler
- nivå: vanskelig

#### a)
Bestem $a$ og $b$ slik at $f$ blir kontinuerlig for alle $x$:
$$f(x) = \begin{cases} x^2, & x < 1 \\ ax + b, & 1 \leq x \leq 3 \\ 18 - 3x, & x > 3 \end{cases}$$

##### Hint
Det gir to likninger: én for skjøten i $x = 1$ og én for $x = 3$.

##### Løsning
$$x = 1: \quad 1 = a + b, \qquad x = 3: \quad 3a + b = 18 - 9 = 9$$
Trekker vi likningene fra hverandre, får vi $2a = 8$, altså $a = 4$ og $b = -3$.

### oving-6: Parkering per påbegynte time
- nivå: lett

#### a)
Et parkeringshus tar 30 kr for hver påbegynte time. La $P(t)$ være prisen når du står parkert i $t$ timer, $0 < t \leq 3$. Hva koster 1 time og 1,1 time? Hvor er $P$ ikke kontinuerlig?

##### Hint
Tegn grafen. Den ser ut som en trapp.

##### Løsning
$P(1) = 30$ kr og $P(1{,}1) = 60$ kr. Grafen hopper i $t = 1$ og $t = 2$, så $P$ er ikke kontinuerlig der. Grenseverdien fra høyre er 30 kr høyere enn funksjonsverdien.

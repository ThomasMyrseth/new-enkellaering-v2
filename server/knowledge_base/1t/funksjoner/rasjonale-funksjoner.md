---
tittel: Rasjonale funksjoner og asymptoter
rekkefølge: 2
---
En rasjonal funksjon er en brøk med polynomer i teller og nevner. Grafen har ofte en vertikal asymptote der nevneren er 0 og en horisontal asymptote når $x$ blir stor.

## Regler
- **Vertikal asymptote** ($q(a) = 0$ og $p(a) \neq 0$): $$f(x) = \frac{p(x)}{q(x)} \quad\Rightarrow\quad x = a$$
- **Horisontal asymptote for $\frac{ax + b}{cx + d}$** ($c \neq 0$): $$y = \frac{a}{c}$$
- **Nullpunkt** ($q(x) \neq 0$): $$\frac{p(x)}{q(x)} = 0 \quad\Leftrightarrow\quad p(x) = 0$$

## Nøkkelpunkter
- Sjekk at telleren ikke også er 0 der nevneren er 0. Da kan det være et hull i grafen i stedet for en asymptote.
- Når teller og nevner har samme grad, er den horisontale asymptoten forholdet mellom koeffisientene foran høyeste potens.
- Når nevneren har høyere grad enn telleren, er $y = 0$ horisontal asymptote.
- To vertikale asymptoter krever en nevner med to nullpunkter, for eksempel $(x - 2)(x + 2)$. En nevner uten nullpunkter, som $x^2 + 1$, gir ingen vertikal asymptote.
- Skriv asymptoter som likninger: $x = 2$ og $y = 2$, ikke bare tall.

## Eksamensoppgaver
### eksamen-4: Finn asymptotene
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En funksjon $f$ er gitt ved $$f(x) = \frac{6x + 4}{3x - 6}$$ Bestem likningene for eventuelle asymptoter til grafen til $f$.

##### Hint
Finn hvor nevneren er 0, og sjekk at telleren ikke er 0 der. Se på forholdet mellom $x$-leddene for den horisontale.

##### Løsning
Nevneren er 0 for $x = 2$, og telleren er $6 \cdot 2 + 4 = 16 \neq 0$. Vertikal asymptote: $x = 2$.

Når $x$ blir stor, nærmer $f(x)$ seg $\frac{6}{3} = 2$. Horisontal asymptote: $y = 2$.

### eksamen-5: Lag en rasjonal funksjon
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 3
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
En rasjonal funksjon $f$ har asymptotene $x = -1$ og $y = 3$, og nullpunktet $x = 2$. Bestem et mulig funksjonsuttrykk, og forklar hvordan du tenkte.

##### Hint
Nevneren bestemmer den vertikale asymptoten og telleren nullpunktet. Velg koeffisienten foran $x$ i telleren slik at den horisontale asymptoten blir riktig.

##### Løsning
- Vertikal asymptote $x = -1$: nevneren kan være $x + 1$.
- Nullpunkt $x = 2$: telleren må være 0 for $x = 2$, for eksempel $k(x - 2)$.
- Horisontal asymptote $y = 3$: forholdet mellom $x$-leddene må være 3, så $k = 3$.

$$f(x) = \frac{3(x - 2)}{x + 1} = \frac{3x - 6}{x + 1}$$

## Øvingsoppgaver
### oving-2: Asymptoter, nullpunkt og skjæring med y-aksen
- nivå: middels

#### a)
Funksjonen $f$ er gitt ved $f(x) = \frac{2x - 4}{x + 1}$. Finn asymptotene, nullpunktet og skjæringspunktet med $y$-aksen.

##### Hint
Se på nevneren, telleren og $f(0)$ hver for seg.

##### Løsning
- Vertikal asymptote: $x = -1$ (telleren er $-6 \neq 0$ der).
- Horisontal asymptote: $y = \frac{2}{1} = 2$.
- Nullpunkt: $2x - 4 = 0$ gir $x = 2$.
- Skjæring med $y$-aksen: $f(0) = \frac{-4}{1} = -4$, altså $(0, -4)$.

### oving-3: To vertikale asymptoter eller ingen
- nivå: vanskelig

#### a)
Finn et mulig uttrykk for en rasjonal funksjon $f$ med vertikale asymptoter $x = -2$ og $x = 2$, horisontal asymptote $y = 0$ og $f(0) = -1$.

##### Hint
Bruk nevneren $(x - 2)(x + 2) = x^2 - 4$ og en konstant teller.

##### Løsning
Prøv $f(x) = \frac{a}{x^2 - 4}$. Nevneren har høyere grad enn telleren, så $y = 0$ er horisontal asymptote.
$$f(0) = \frac{a}{-4} = -1 \quad\Rightarrow\quad a = 4, \qquad f(x) = \frac{4}{x^2 - 4}$$

#### b)
Finn et mulig uttrykk for en rasjonal funksjon $g$ uten vertikale asymptoter, med horisontal asymptote $y = 0$ og $g(0) = 2$.

##### Hint
Velg en nevner som aldri er 0.

##### Løsning
$x^2 + 1 \geq 1$ for alle $x$, så $g(x) = \frac{a}{x^2 + 1}$ har ingen vertikal asymptote. $g(0) = a = 2$ gir
$$g(x) = \frac{2}{x^2 + 1}$$

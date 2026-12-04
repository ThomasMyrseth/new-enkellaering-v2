---
tittel: Polynomdivisjon og faktorsetningen
rekkefølge: 1
---
Når vi deler et polynom $P(x)$ på $x - a$, får vi en kvotient og en rest. Er resten 0, er $x - a$ en faktor i $P(x)$.

## Regler
- **Divisjon med rest**: $$P(x) = (x - a) \cdot Q(x) + R$$
- **Restsetningen**: $$R = P(a)$$
- **Faktorsetningen**: $$P(a) = 0 \quad\Leftrightarrow\quad x - a \text{ er en faktor i } P(x)$$
- **Omskriving av en brøk**: $$\frac{P(x)}{x - a} = Q(x) + \frac{R}{x - a}$$

## Nøkkelpunkter
- Still opp som vanlig divisjon: del leddet med høyest grad, multipliser tilbake, trekk fra, og fortsett.
- Ta med ledd med koeffisient 0 hvis en potens mangler, for eksempel $x^3 + 0x^2 - 4x + 1$.
- Sjekk svaret ved å multiplisere kvotienten med divisoren og legge til resten.
- Restsetningen er en rask kontroll: $P(a)$ gir resten uten å dividere.
- Når $P(x) = A(x) \cdot B(x)$, kan du dele på enten $A(x)$ eller $B(x)$. Begge divisjonene går opp og viser samme faktorisering.

## Eksamensoppgaver
### eksamen-1: To divisjoner som viser samme faktorisering
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 2
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Jonas påstår at to ulike polynomdivisjoner begge viser at
$$2x^3 - x^2 - 13x - 6 = (2x^2 + 5x + 2)(x - 3)$$
Hvilke to divisjoner kan han ha utført? Utfør dem, og forklar hvorfor hver av dem viser at faktoriseringen er riktig.

##### Hint
Del venstre side på hver av de to faktorene. Hvilken rest må du få?

##### Løsning
Divisjon på $x - 3$:
$$\begin{aligned} &(2x^3 - x^2 - 13x - 6) : (x - 3) = 2x^2 + 5x + 2 \\ &\underline{-(2x^3 - 6x^2)} \\ &\qquad\;\; 5x^2 - 13x \\ &\qquad\;\; \underline{-(5x^2 - 15x)} \\ &\qquad\qquad\qquad 2x - 6 \\ &\qquad\qquad\qquad \underline{-(2x - 6)} \\ &\qquad\qquad\qquad\qquad 0 \end{aligned}$$
Divisjon på $2x^2 + 5x + 2$ gir på samme måte kvotienten $x - 3$ og rest 0.

Når divisjonen går opp med rest 0, er $P(x) = \text{divisor} \cdot \text{kvotient}$. Begge divisjonene gir derfor $2x^3 - x^2 - 13x - 6 = (2x^2 + 5x + 2)(x - 3)$.

## Øvingsoppgaver
### oving-1: Divisjon som går opp
- nivå: lett

#### a)
Utfør polynomdivisjonen $$(x^3 + x^2 - 10x + 8) : (x - 1)$$

##### Hint
Start med $x^3 : x = x^2$. Multipliser $x^2$ med $x - 1$ og trekk fra.

##### Løsning
$$(x^3 + x^2 - 10x + 8) : (x - 1) = x^2 + 2x - 8$$
Kontroll: $(x - 1)(x^2 + 2x - 8) = x^3 + 2x^2 - 8x - x^2 - 2x + 8 = x^3 + x^2 - 10x + 8$.

### oving-2: Divisjon med rest
- nivå: middels

#### a)
Utfør divisjonen $(2x^3 + x^2 - 4x + 5) : (x + 2)$, og skriv svaret på formen $Q(x) + \frac{R}{x + 2}$.

##### Hint
Kontroller resten med restsetningen: regn ut $P(-2)$.

##### Løsning
$$(2x^3 + x^2 - 4x + 5) : (x + 2) = 2x^2 - 3x + 2 + \frac{1}{x + 2}$$
Restsetningen: $P(-2) = -16 + 4 + 8 + 5 = 1$, som stemmer med resten.

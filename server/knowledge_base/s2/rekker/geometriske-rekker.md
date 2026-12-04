---
tittel: Geometriske rekker
rekkefølge: 2
---
I en geometrisk rekke får vi neste ledd ved å gange med det samme tallet $k$, kvotienten. Geometriske rekker dukker opp overalt der noe vokser eller avtar med en fast prosent.

## Regler
- **Ledd nummer $n$** (fast kvotient $k$): $$a_n = a_1 \cdot k^{n - 1}$$
- **Sum av de $n$ første leddene** ($k \neq 1$): $$S_n = a_1 \cdot \frac{k^n - 1}{k - 1}$$
- **Kvotienten**: $$k = \frac{a_2}{a_1} = \frac{a_3}{a_2}$$

## Nøkkelpunkter
- Sjekk at rekken er geometrisk: $\frac{a_2}{a_1}$ og $\frac{a_3}{a_2}$ skal være like.
- Når $n$ er ukjent i $k^n$, løser vi med logaritmer: $k^n = c$ gir $n = \frac{\ln c}{\ln k}$.
- Spør oppgaven etter «hvor mange ledd», må svaret være et helt tall. Rund oppover og sjekk med ett ledd mindre.
- En vekstfaktor på $p$ prosent gir kvotienten $k = 1 + \frac{p}{100}$.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-2: Hvor mange ledd trengs?
- nivå: middels

#### a)
Rekken $3 + 6 + 12 + 24 + \dots$ er geometrisk. Hvor mange ledd må vi ta med for at summen skal bli større enn 10 000?

##### Hint
Finn $k$ og sett opp $S_n$. Løs ulikheten $S_n > 10\,000$, og husk at $n$ er et helt tall.

##### Løsning
Her er $a_1 = 3$ og $k = 2$, så
$$S_n = 3 \cdot \frac{2^n - 1}{2 - 1} = 3\left(2^n - 1\right)$$
$$3\left(2^n - 1\right) > 10\,000 \quad\Rightarrow\quad 2^n > 3334{,}3 \quad\Rightarrow\quad n > \frac{\ln 3334{,}3}{\ln 2} \approx 11{,}7$$
Kontroll: $S_{11} = 6141$ og $S_{12} = 12\,285$. Vi må ta med 12 ledd.

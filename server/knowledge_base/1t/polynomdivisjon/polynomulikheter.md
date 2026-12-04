---
tittel: Polynomulikheter og rasjonale ulikheter
rekkefølge: 3
---
Når et polynom er faktorisert, gir en fortegnslinje svaret på ulikheten. Rasjonale ulikheter løses på samme måte, men nevneren kan aldri være 0.

## Regler
- **Fortegnslinje**: $$\text{fortegnet til et produkt eller en brøk} = \text{produktet av fortegnene til faktorene}$$
- **Rasjonal ulikhet** ($q(x) \neq 0$): $$\frac{p(x)}{q(x)} \leq 0 \quad\Rightarrow\quad \text{nullpunkter i } q \text{ er aldri med}$$
- **Parameter fra faktorsetningen**: $$x - a \text{ er en faktor} \quad\Leftrightarrow\quad P(a) = 0$$

## Nøkkelpunkter
- Faktoriser helt før du lager fortegnslinje. Bruk [tredjegradslikninger](kb:1t/polynomdivisjon/tredjegradslikninger) for å finne faktorene.
- Gang aldri opp med nevneren i en ulikhet. Den kan være negativ, og da snur tegnet.
- Marker nullpunktene til nevneren med et kryss på fortegnslinjen.
- Skissen av grafen er en god kontroll: der grafen er under $x$-aksen, er $f(x) < 0$.

## Eksamensoppgaver
### eksamen-4: Tredjegradsulikhet med skisse
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = x^3 - 2x^2 - 5x + 6$. Løs ulikheten $f(x) < 0$, og illustrer løsningen med en skisse av grafen.

##### Hint
$f(1) = 0$. Del med $x - 1$, faktoriser videre og lag fortegnslinje.

##### Løsning
$f(1) = 1 - 2 - 5 + 6 = 0$.
$$(x^3 - 2x^2 - 5x + 6) : (x - 1) = x^2 - x - 6 = (x - 3)(x + 2)$$
$$f(x) = (x + 2)(x - 1)(x - 3)$$
Fortegnslinjen gir at $f(x) < 0$ når
$$x < -2 \quad\text{eller}\quad 1 < x < 3$$
Skissen: grafen kommer nedenfra, skjærer $x$-aksen i $-2$, går gjennom $(0, 6)$, skjærer i $1$, går under aksen og skjærer igjen i $3$. Den ligger under $x$-aksen akkurat på intervallene over.

## Øvingsoppgaver
### oving-4: Rasjonal ulikhet
- nivå: vanskelig

#### a)
Løs ulikheten $$\frac{x^2 - 4}{x - 1} \leq 0$$

##### Hint
Faktoriser telleren. Lag fortegnslinje for $x + 2$, $x - 2$ og $x - 1$. Husk at $x = 1$ ikke kan være med.

##### Løsning
$$\frac{(x + 2)(x - 2)}{x - 1} \leq 0$$
Fortegnslinjen gir negativ brøk for $x < -2$ og for $1 < x < 2$. Brøken er 0 for $x = -2$ og $x = 2$, mens $x = 1$ ikke er definert.
$$x \leq -2 \quad\text{eller}\quad 1 < x \leq 2$$

### oving-5: Bestem en parameter
- nivå: vanskelig

#### a)
Bestem $k$ slik at $x - 2$ er en faktor i $P(x) = x^3 + kx^2 - 4x + 12$.

##### Hint
Bruk faktorsetningen: $P(2) = 0$.

##### Løsning
$$P(2) = 8 + 4k - 8 + 12 = 4k + 12 = 0 \quad\Rightarrow\quad k = -3$$

#### b)
Løs likningen $P(x) = 0$ med denne verdien av $k$.

##### Hint
Del $P(x)$ på $x - 2$.

##### Løsning
$$(x^3 - 3x^2 - 4x + 12) : (x - 2) = x^2 - x - 6 = (x - 3)(x + 2)$$
Løsningene er $x = -2$, $x = 2$ og $x = 3$.

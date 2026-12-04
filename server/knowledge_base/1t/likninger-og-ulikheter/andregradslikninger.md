---
tittel: Andregradslikninger
rekkefølge: 1
---
En andregradslikning kan skrives $ax^2 + bx + c = 0$ med $a \neq 0$. Løsningene er nullpunktene til andregradsfunksjonen $f(x) = ax^2 + bx + c$.

## Regler
- **abc-formelen** ($a \neq 0$): $$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$
- **Diskriminanten** avgjør antall løsninger: $$D = b^2 - 4ac$$
- **Produktregelen for null**: $$p \cdot q = 0 \quad\Leftrightarrow\quad p = 0 \text{ eller } q = 0$$
- **Faktorisering med nullpunktene** ($x_1$ og $x_2$ er løsningene): $$ax^2 + bx + c = a(x - x_1)(x - x_2)$$

## Nøkkelpunkter
- $D > 0$ gir to løsninger, $D = 0$ én løsning og $D < 0$ ingen reelle løsninger.
- Uten konstantledd: sett $x$ utenfor parentes. Uten førstegradsledd: løs for $x^2$ direkte.
- Del aldri på $x$ i en likning, da mister du løsningen $x = 0$.
- Sjekk løsningene ved å sette dem inn i likningen.
- Skjæringspunkter med $x$-aksen oppgis som punkter, for eksempel $(3, 0)$.

## Eksamensoppgaver
### eksamen-1: Skjæringspunkter med x-aksen
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 1
- oppgave: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = x^2 + 2x - 15$. I hvilke punkter skjærer grafen til $f$ $x$-aksen?

##### Hint
Løs $f(x) = 0$. Finn to tall med produkt $-15$ og sum $2$, eller bruk abc-formelen.

##### Løsning
$$x^2 + 2x - 15 = (x + 5)(x - 3) = 0 \quad\Rightarrow\quad x = -5 \text{ eller } x = 3$$
Grafen skjærer $x$-aksen i punktene $(-5, 0)$ og $(3, 0)$.

## Øvingsoppgaver
### oving-1: Løs ved faktorisering
- nivå: lett

#### a)
Løs likningen $x^2 - 5x + 6 = 0$.

##### Hint
Finn to tall med produkt $6$ og sum $-5$.

##### Løsning
$$x^2 - 5x + 6 = (x - 2)(x - 3) = 0 \quad\Rightarrow\quad x = 2 \text{ eller } x = 3$$

### oving-2: abc-formelen og diskriminanten
- nivå: middels

#### a)
Løs likningen $2x^2 + 3x - 2 = 0$.

##### Hint
Bruk abc-formelen med $a = 2$, $b = 3$ og $c = -2$.

##### Løsning
$$x = \frac{-3 \pm \sqrt{9 + 16}}{4} = \frac{-3 \pm 5}{4}$$
$$x = \frac{1}{2} \quad\text{eller}\quad x = -2$$

#### b)
Hvor mange løsninger har likningen $x^2 - 4x + 7 = 0$?

##### Hint
Regn ut diskriminanten.

##### Løsning
$$D = (-4)^2 - 4 \cdot 1 \cdot 7 = 16 - 28 = -12 < 0$$
Likningen har ingen reelle løsninger. Grafen til $x^2 - 4x + 7$ ligger helt over $x$-aksen.

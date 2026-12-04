---
tittel: Tredjegradslikninger
rekkefølge: 2
---
En tredjegradslikning løser vi uten hjelpemidler ved å gjette én løsning, dele med polynomdivisjon og løse andregradslikningen som blir igjen.

## Regler
- **Heltallige løsninger** ($P(x) = x^3 + bx^2 + cx + d$ med heltallige koeffisienter): $$P(a) = 0 \text{ og } a \text{ heltall} \quad\Rightarrow\quad a \text{ går opp i } d$$
- **Faktorisering etter én løsning** ($P(a) = 0$): $$P(x) = (x - a) \cdot Q(x), \quad Q \text{ av andre grad}$$
- **Fullstendig faktorisering** (løsninger $x_1, x_2, x_3$): $$ax^3 + bx^2 + cx + d = a(x - x_1)(x - x_2)(x - x_3)$$

## Nøkkelpunkter
- Prøv små tall først: $\pm 1$, $\pm 2$, $\pm 3$. Når ledende koeffisient ikke er 1, kan også brøker som $\frac{1}{2}$ være løsninger.
- En tredjegradsfunksjon med positiv ledende koeffisient går fra $-\infty$ til $+\infty$. Den har minst ett nullpunkt.
- Skjæringen med $y$-aksen er konstantleddet $d$. Kombinert med nullpunktene og fortegnet på $x^3$-leddet kan du skissere grafen.
- På del 2 kan du løse likningen med CAS, men vis hvilken kommando du bruker.

## Eksamensoppgaver
### eksamen-2: Tredjegradslikning med en brøkløsning
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 3
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Løs likningen $$2x^3 - 3x^2 - 11x + 6 = 0$$

##### Hint
Prøv $x = 3$. Del så med $x - 3$.

##### Løsning
$P(3) = 54 - 27 - 33 + 6 = 0$, så $x - 3$ er en faktor.
$$(2x^3 - 3x^2 - 11x + 6) : (x - 3) = 2x^2 + 3x - 2$$
$$2x^2 + 3x - 2 = 0 \quad\Rightarrow\quad x = \frac{-3 \pm 5}{4}$$
Løsningene er $x = 3$, $x = \frac{1}{2}$ og $x = -2$.

### eksamen-3: Løs likningen og beskriv grafen
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Løs likningen $$x^3 - 4x^2 - 11x + 30 = 0$$

##### Hint
Løsningene er heltall som går opp i 30. Prøv $x = 2$.

##### Løsning
$P(2) = 8 - 16 - 22 + 30 = 0$.
$$(x^3 - 4x^2 - 11x + 30) : (x - 2) = x^2 - 2x - 15 = (x - 5)(x + 3)$$
Løsningene er $x = -3$, $x = 2$ og $x = 5$.

#### b)
Funksjonen $f$ er gitt ved $f(x) = x^3 - 4x^2 - 11x + 30$. Hvilke kjennetegn må grafen til $f$ ha? Begrunn svaret.

##### Hint
Bruk nullpunktene fra a), konstantleddet og fortegnet foran $x^3$.

##### Løsning
- Grafen skjærer $x$-aksen i $x = -3$, $x = 2$ og $x = 5$.
- Grafen skjærer $y$-aksen i $(0, 30)$.
- Leddet $x^3$ har positiv koeffisient, så grafen kommer nedenfra til venstre og går opp til høyre.

En graf som mangler ett av disse kjennetegnene, kan ikke være grafen til $f$.

## Øvingsoppgaver
### oving-3: Tre heltallige løsninger
- nivå: middels

#### a)
Løs likningen $x^3 - 6x^2 + 11x - 6 = 0$.

##### Hint
Summen av koeffisientene er 0. Hva betyr det for $P(1)$?

##### Løsning
$P(1) = 1 - 6 + 11 - 6 = 0$, så $x - 1$ er en faktor.
$$(x^3 - 6x^2 + 11x - 6) : (x - 1) = x^2 - 5x + 6 = (x - 2)(x - 3)$$
Løsningene er $x = 1$, $x = 2$ og $x = 3$.

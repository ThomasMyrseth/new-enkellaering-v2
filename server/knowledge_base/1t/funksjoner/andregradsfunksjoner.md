---
tittel: Andregradsfunksjoner
rekkefølge: 1
---
Grafen til en andregradsfunksjon er en parabel. Den er symmetrisk om en loddrett linje gjennom topp- eller bunnpunktet, midt mellom nullpunktene.

## Regler
- **Standardform** ($a \neq 0$): $$f(x) = ax^2 + bx + c$$
- **Symmetrilinje**: $$x = -\frac{b}{2a}$$
- **Nullpunktform** (nullpunkter $x_1$ og $x_2$): $$f(x) = a(x - x_1)(x - x_2)$$
- **Toppunktform** (ekstremalpunkt $(p, q)$): $$f(x) = a(x - p)^2 + q$$

## Nøkkelpunkter
- $a > 0$ gir bunnpunkt (hul side opp), $a < 0$ gir toppunkt.
- Konstantleddet $c$ er skjæringen med $y$-aksen: $f(0) = c$.
- Med nullpunktene og ett punkt til kan du bestemme $a$ i nullpunktformen.
- Én dobbel rot betyr at ekstremalpunktet ligger på $x$-aksen: $f(x) = a(x - p)^2$.
- Koble til [ulikheter](kb:1t/likninger-og-ulikheter/ulikheter): $f(x) > k$ løses ved å finne hvor grafen ligger over linjen $y = k$.

## Eksamensoppgaver
### eksamen-1: Funksjonsuttrykk fra nullpunkter og en ulikhet
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Grafen til en andregradsfunksjon $f$ skjærer $x$-aksen i $(-2, 0)$ og $(5, 0)$ og $y$-aksen i $(0, 20)$. Bestem $f(x)$.

##### Hint
Start med nullpunktformen $f(x) = a(x + 2)(x - 5)$, og bruk $f(0) = 20$ til å finne $a$.

##### Løsning
$$f(0) = a \cdot 2 \cdot (-5) = -10a = 20 \quad\Rightarrow\quad a = -2$$
$$f(x) = -2(x + 2)(x - 5) = -2x^2 + 6x + 20$$

#### b)
Løs ulikheten $f(x) > 12$.

##### Hint
Flytt 12 over, del på $-2$ (husk å snu tegnet) og faktoriser.

##### Løsning
$$-2x^2 + 6x + 20 > 12 \quad\Rightarrow\quad -2x^2 + 6x + 8 > 0 \quad\Rightarrow\quad x^2 - 3x - 4 < 0$$
$$(x - 4)(x + 1) < 0 \quad\Rightarrow\quad -1 < x < 4$$

### eksamen-2: Bunnpunktet fra nullpunktformen
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = (x + 5)(x - 1)$. Bestem koordinatene til bunnpunktet på grafen til $f$.

##### Hint
Symmetrilinjen ligger midt mellom nullpunktene.

##### Løsning
Nullpunktene er $x = -5$ og $x = 1$. Symmetrilinjen er $x = \frac{-5 + 1}{2} = -2$.
$$f(-2) = 3 \cdot (-3) = -9$$
Bunnpunktet er $(-2, -9)$.

### eksamen-3: Andregradsfunksjon med ett nullpunkt
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 3
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En andregradsfunksjon har nøyaktig ett nullpunkt, og grafen skjærer $y$-aksen i $(0, 4)$. Bestem et mulig funksjonsuttrykk.

##### Hint
Ett nullpunkt betyr at funksjonen kan skrives $a(x - p)^2$.

##### Løsning
Vi velger $a = 1$. Da må $p^2 = 4$, for eksempel $p = 2$:
$$f(x) = (x - 2)^2 = x^2 - 4x + 4$$
Kontroll: $f(0) = 4$, og $f(x) = 0$ bare for $x = 2$. Også for eksempel $(x + 2)^2$ eller $4(x - 1)^2$ er riktige svar.

## Øvingsoppgaver
### oving-1: Finn bunnpunktet
- nivå: lett

#### a)
Finn bunnpunktet på grafen til $f(x) = x^2 - 6x + 5$.

##### Hint
Bruk $x = -\frac{b}{2a}$.

##### Løsning
$$x = -\frac{-6}{2 \cdot 1} = 3, \qquad f(3) = 9 - 18 + 5 = -4$$
Bunnpunktet er $(3, -4)$.

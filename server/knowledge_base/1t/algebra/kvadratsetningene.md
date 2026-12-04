---
tittel: Kvadratsetningene og faktorisering
rekkefølge: 1
---
Kvadratsetningene gjør om et kvadrat av en sum eller differanse til et polynom, og omvendt. Brukt baklengs er de det viktigste verktøyet for å faktorisere andregradsuttrykk.

## Regler
- **Første kvadratsetning**: $$(a + b)^2 = a^2 + 2ab + b^2$$
- **Andre kvadratsetning**: $$(a - b)^2 = a^2 - 2ab + b^2$$
- **Konjugatsetningen (tredje kvadratsetning)**: $$(a + b)(a - b) = a^2 - b^2$$
- **Fullstendig kvadrat**: $$x^2 + bx = \left(x + \frac{b}{2}\right)^2 - \left(\frac{b}{2}\right)^2$$

## Nøkkelpunkter
- Den vanligste feilen er $(a + b)^2 = a^2 + b^2$. Vis med et kvadrat med side $a + b$ at de to rektanglene $ab$ mangler.
- Faktoriser alltid ut felles faktor først: $2x^2 - 18 = 2(x^2 - 9) = 2(x + 3)(x - 3)$.
- Sjekk en faktorisering ved å multiplisere ut igjen.
- Eksamen ber ofte om en identitet ut fra en arealfigur: regn ut det samme arealet på to måter og sett dem lik hverandre.
- Når du forkorter en brøk, må du bare stryke faktorer, aldri ledd.

## Eksamensoppgaver
### eksamen-1: Identitet fra et areal med et utklipt kvadrat
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Et kvadrat har side $x$, der $x > 2$. I det ene hjørnet klipper vi ut et lite kvadrat med side $2$. Resten av figuren er farget og kan deles i et rektangel med sider $x$ og $x - 2$ og et rektangel med sider $2$ og $x - 2$.

Sett opp en matematisk identitet med utgangspunkt i arealet av det fargede området.

##### Hint
Finn arealet på to måter: som stort kvadrat minus lite kvadrat, og som summen av de to rektanglene.

##### Løsning
Stort kvadrat minus lite kvadrat: $x^2 - 2^2 = x^2 - 4$.

Summen av rektanglene:
$$x(x - 2) + 2(x - 2) = (x + 2)(x - 2)$$
Arealet er det samme uansett hvordan vi regner, så
$$x^2 - 4 = (x + 2)(x - 2)$$
Dette er konjugatsetningen med $a = x$ og $b = 2$.

### eksamen-2: Identitet fra et oppdelt kvadrat
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Et stort kvadrat har side $p + 2$. Det er delt i et kvadrat med side $p$, et kvadrat med side $2$ og to like rektangler med sider $p$ og $2$.

Sett opp en matematisk identitet med utgangspunkt i arealet av det store kvadratet.

##### Hint
Arealet av det store kvadratet er $(p + 2)^2$. Legg sammen arealene av de fire delene.

##### Løsning
Delene har arealene $p^2$, $2^2 = 4$ og $2 \cdot 2p = 4p$. Da er
$$(p + 2)^2 = p^2 + 4p + 4$$
Dette er første kvadratsetning med $a = p$ og $b = 2$.

## Øvingsoppgaver
### oving-1: Bruk kvadratsetningene
- nivå: lett

#### a)
Multipliser ut $(3x - 2)^2$.

##### Hint
Bruk andre kvadratsetning med $a = 3x$ og $b = 2$.

##### Løsning
$$(3x - 2)^2 = (3x)^2 - 2 \cdot 3x \cdot 2 + 2^2 = 9x^2 - 12x + 4$$

#### b)
Multipliser ut $(x + 5)(x - 5)$.

##### Hint
Dette er konjugatsetningen.

##### Løsning
$$(x + 5)(x - 5) = x^2 - 25$$

### oving-2: Faktoriser og forkort
- nivå: middels

#### a)
Forkort brøken $$\frac{x^2 - 9}{x^2 + 6x + 9}$$

##### Hint
Faktoriser telleren med konjugatsetningen og nevneren med første kvadratsetning.

##### Løsning
$$\frac{x^2 - 9}{x^2 + 6x + 9} = \frac{(x + 3)(x - 3)}{(x + 3)^2} = \frac{x - 3}{x + 3}, \quad x \neq -3$$

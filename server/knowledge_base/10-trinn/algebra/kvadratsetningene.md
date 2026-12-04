---
tittel: Kvadratsetningene
rekkefølge: 2
---
Kvadratsetningene er tre snarveier for å gange ut spesielle parenteser. De kan forklares med arealet av kvadrater og rektangler, og de gjør hoderegning og faktorisering enklere.

## Regler
- **Første kvadratsetning**: $$(a + b)^2 = a^2 + 2ab + b^2$$
- **Andre kvadratsetning**: $$(a - b)^2 = a^2 - 2ab + b^2$$
- **Tredje kvadratsetning** (konjugatsetningen): $$(a + b)(a - b) = a^2 - b^2$$

## Nøkkelpunkter
- Geometrisk: et kvadrat med side $a + b$ består av et kvadrat $a^2$, et kvadrat $b^2$ og to rektangler som hvert har arealet $ab$.
- Vanlig feil: $(a + b)^2 = a^2 + b^2$. Det dobbelte produktet $2ab$ mangler.
- Som regnestrategi: $31^2 = (30 + 1)^2 = 900 + 60 + 1 = 961$, og $49 \cdot 51 = (50 - 1)(50 + 1) = 2500 - 1 = 2499$.
- Kvadratsetningene baklengs brukes til å faktorisere: $x^2 - 9 = (x + 3)(x - 3)$ og $x^2 + 6x + 9 = (x + 3)^2$.

## Eksamensoppgaver
### eksamen-2: Arealet av et kvadrat på to måter
- eksamen: 10. trinn vår 2023
- dato: 2023-05-22
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v23_del1.pdf
- side: 5
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_utrinn_V%C3%A5r_23

#### a)
Et kvadrat $ABCD$ har sider med lengde $x + 5$. Kvadratet er delt i fire deler: et kvadrat med side $x$, et kvadrat med side $5$ og to rektangler med sider $x$ og $5$. Asle påstår at arealet av $ABCD$ kan skrives som $x^2 + 10x + 25$.

Vis at Asle har rett, både ved å bruke delene av figuren og ved å regne.

##### Hint
Finn arealet av hver av de fire delene og legg dem sammen. Regn så ut $(x + 5)^2$ med første kvadratsetning.

##### Løsning
Med delene av figuren:
$$x^2 + 5x + 5x + 5^2 = x^2 + 10x + 25$$
Ved regning, med første kvadratsetning:
$$(x + 5)^2 = x^2 + 2 \cdot 5 \cdot x + 5^2 = x^2 + 10x + 25$$
Begge måtene gir samme uttrykk, så Asle har rett.

## Øvingsoppgaver
### oving-3: Bruk kvadratsetningene
- nivå: lett

#### a)
Regn ut $(x + 4)^2$.

##### Hint
Første kvadratsetning med $a = x$ og $b = 4$.

##### Løsning
$$(x + 4)^2 = x^2 + 8x + 16$$

#### b)
Regn ut $(3a - 2)^2$.

##### Hint
Andre kvadratsetning. Kvadratet av $3a$ er $9a^2$.

##### Løsning
$$(3a - 2)^2 = 9a^2 - 2 \cdot 3a \cdot 2 + 4 = 9a^2 - 12a + 4$$

#### c)
Regn ut $(x + 6)(x - 6)$.

##### Hint
Tredje kvadratsetning.

##### Løsning
$$(x + 6)(x - 6) = x^2 - 36$$

### oving-4: Hoderegning med kvadratsetningene
- nivå: middels

#### a)
Regn ut uten kalkulator: $41^2$, $29 \cdot 31$ og $98^2$.

##### Hint
Skriv $41 = 40 + 1$, $29 \cdot 31 = (30 - 1)(30 + 1)$ og $98 = 100 - 2$.

##### Løsning
$$41^2 = 40^2 + 2 \cdot 40 + 1 = 1600 + 80 + 1 = 1681$$
$$29 \cdot 31 = 30^2 - 1^2 = 900 - 1 = 899$$
$$98^2 = 100^2 - 2 \cdot 100 \cdot 2 + 2^2 = 10\,000 - 400 + 4 = 9604$$

### oving-5: Faktoriser og forkort
- nivå: vanskelig

#### a)
Forkort brøken $$\frac{x^2 - 16}{x^2 + 8x + 16}$$

##### Hint
Faktoriser telleren med tredje kvadratsetning og nevneren med første kvadratsetning.

##### Løsning
$$\frac{x^2 - 16}{x^2 + 8x + 16} = \frac{(x + 4)(x - 4)}{(x + 4)^2} = \frac{x - 4}{x + 4}$$
Dette gjelder for $x \neq -4$.

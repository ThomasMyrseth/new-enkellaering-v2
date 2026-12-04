---
tittel: Tallmønstre
rekkefølge: 1
---
Et tallmønster er en følge av tall som er laget etter en regel. Eleven skal finne regelen, beskrive den med egne ord og skrive en formel for ledd nummer $n$.

## Regler
- **Fast differanse $d$** (lineært mønster): $$a_n = a_1 + (n - 1) \cdot d$$
- **Kvadrattall**: $$1,\ 4,\ 9,\ 16,\ \ldots \qquad a_n = n^2$$
- **Trekanttall**: $$1,\ 3,\ 6,\ 10,\ \ldots \qquad a_n = \frac{n(n + 1)}{2}$$
- **Fast faktor $k$** (hvert ledd ganges med $k$): $$a_n = a_1 \cdot k^{n-1}$$

## Nøkkelpunkter
- Se på differansen mellom naboledd. Er den lik hver gang, er mønsteret lineært.
- Beskriv først med egne ord («legg til 4 hver gang»), så med en formel.
- Sjekk formelen på minst to ledd du allerede kjenner.
- Vanlig feil: å skrive $a_n = n + 4$ for mønsteret $5, 9, 13, 17$. Differansen 4 skal ganges med $n$, så formelen er $a_n = 4n + 1$.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Fortsett mønsteret
- nivå: lett

#### a)
Finn de to neste tallene i hvert mønster, og beskriv regelen med ord: $$7,\ 12,\ 17,\ 22,\ \ldots \qquad 3,\ 6,\ 12,\ 24,\ \ldots$$

##### Hint
Se på hva som skjer fra ett tall til det neste: legges det til, eller ganges det?

##### Løsning
Det første mønsteret øker med 5 hver gang: $27$ og $32$.
Det andre mønsteret dobles hver gang: $48$ og $96$.

### oving-2: Formel for et lineært mønster
- nivå: middels

#### a)
Finn en formel for ledd nummer $n$ i mønsteret $5, 9, 13, 17, \ldots$

##### Hint
Differansen er 4. Sammenlign mønsteret med 4-gangen: $4, 8, 12, 16$.

##### Løsning
Hvert ledd er én mer enn 4-gangen, så $$a_n = 4n + 1$$
Kontroll: $a_1 = 5$ og $a_4 = 17$.

#### b)
Hva er ledd nummer 50?

##### Hint
Sett inn $n = 50$ i formelen.

##### Løsning
$$a_{50} = 4 \cdot 50 + 1 = 201$$

#### c)
Er 98 med i mønsteret?

##### Hint
Løs ligningen $4n + 1 = 98$. Må $n$ være et helt tall?

##### Løsning
$$4n + 1 = 98 \;\Rightarrow\; 4n = 97 \;\Rightarrow\; n = 24{,}25$$
$n$ er ikke et helt tall, så 98 er ikke med i mønsteret. Alle tallene i mønsteret gir rest 1 når de deles på 4, men 98 gir rest 2.

### oving-3: Trekanttall
- nivå: vanskelig

#### a)
Trekanttallene er $1, 3, 6, 10, 15, \ldots$ Beskriv med egne ord hvordan mønsteret vokser, og finn trekanttall nummer 20.

##### Hint
Se på differansene: $2, 3, 4, 5, \ldots$ Bruk formelen for trekanttall.

##### Løsning
Fra trekanttall nummer $n - 1$ til nummer $n$ legger vi til $n$. Trekanttall nummer $n$ er altså $1 + 2 + \ldots + n$.
$$a_{20} = \frac{20 \cdot 21}{2} = 210$$

#### b)
Regn ut $1 + 3$, $3 + 6$ og $6 + 10$. Hva legger du merke til? Vis at det alltid gjelder.

##### Hint
Svarene er kvadrattall. Legg sammen formlene for trekanttall nummer $n$ og nummer $n + 1$.

##### Løsning
$1 + 3 = 4 = 2^2$, $3 + 6 = 9 = 3^2$ og $6 + 10 = 16 = 4^2$. Summen av to naboledd er et kvadrattall:
$$\frac{n(n + 1)}{2} + \frac{(n + 1)(n + 2)}{2} = \frac{(n + 1)(n + n + 2)}{2} = \frac{(n + 1) \cdot 2(n + 1)}{2} = (n + 1)^2$$

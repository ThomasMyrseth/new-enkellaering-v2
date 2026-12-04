---
tittel: Algoritmer, løkker og summer
rekkefølge: 1
---
En algoritme er en oppskrift i presise steg. En `for`-løkke gjentar steg et kjent antall ganger, mens en `while`-løkke gjentar så lenge en betingelse er sann.

## Regler
- **Summere med løkke** (startverdi 0): $$s \leftarrow s + a_i \quad\text{for } i = 1, 2, \ldots, n$$
- **Multiplisere med løkke** (startverdi 1): $$p \leftarrow p \cdot i \quad\text{for } i = 1, 2, \ldots, n$$
- **Fakultet**: $$n! = 1 \cdot 2 \cdot 3 \cdots n$$
- **Summen av de $n$ første partallene**: $$2 + 4 + \cdots + 2n = n(n + 1)$$

## Nøkkelpunkter
- Skriv algoritmen med ord før du koder: hva er startverdiene, hva gjentas, og når skal løkken stoppe?
- `range(1, n + 1)` i Python gir tallene 1 til og med $n$. Glemmer du $+1$, mangler det siste tallet.
- Et program som skriver ut mange verdier, er en god måte å finne et mønster på. Mønsteret må likevel begrunnes matematisk.
- Når du skal forklare et program, følg variablene steg for steg i en tabell.

## Eksamensoppgaver
### eksamen-1: Summen av partall
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 2
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
La $T_1 = 2$, $T_2 = 2 + 4$, $T_3 = 2 + 4 + 6$ og så videre. Lag et program som regner ut og skriver ut $T_1, T_2, \ldots, T_{15}$.

##### Hint
Start med en sum lik 0. Legg til $2n$ i hver runde, og skriv ut summen.

##### Løsning
```python
s = 0
for n in range(1, 16):
    s = s + 2*n
    print(n, s)
```
Programmet skriver ut 2, 6, 12, 20, 30, 42, … og til slutt 240.

#### b)
Beskriv sammenhengen du ser mellom $n$ og $T_n$, og argumenter for at den alltid gjelder.

##### Hint
Sammenlign $T_n$ med produktet $n(n + 1)$. Tenk deg $T_n$ som prikker ordnet i et rektangel.

##### Løsning
$2 = 1 \cdot 2$, $6 = 2 \cdot 3$, $12 = 3 \cdot 4$, $20 = 4 \cdot 5$. Det ser ut som $T_n = n(n + 1)$.

Argument: et rektangel med $n \cdot (n + 1)$ prikker utvides til $(n + 1)(n + 2)$ prikker ved å legge til
$$(n + 1)(n + 2) - n(n + 1) = 2(n + 1)$$
prikker, som er nettopp det neste partallet. Siden $T_1 = 2 = 1 \cdot 2$, og hvert nytt ledd passer med neste rektangel, er $T_n = n(n + 1)$ for alle $n$.

### eksamen-2: Fakultet og nuller på slutten
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 4
- poeng: 4
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Lag et program som regner ut $n!$ for et naturlig tall $n$. Bruk programmet til å regne ut $6!$, $12!$ og $20!$.

##### Hint
Start med produktet lik 1, og multipliser med $i$ for $i = 1, 2, \ldots, n$.

##### Løsning
```python
def fakultet(n):
    p = 1
    for i in range(1, n + 1):
        p = p * i
    return p

print(fakultet(6), fakultet(12), fakultet(20))
```
$$6! = 720, \qquad 12! = 479\,001\,600, \qquad 20! = 2\,432\,902\,008\,176\,640\,000$$

#### b)
Forklar hvorfor tallet $50!$ slutter på nøyaktig 12 nuller.

##### Hint
Hver null på slutten kommer fra en faktor $10 = 2 \cdot 5$. Det er mange flere faktorer 2 enn 5.

##### Løsning
Antall nuller er antall faktorer 5 i $50!$. Tallene 5, 10, 15, …, 50 gir én faktor 5 hver, altså 10 faktorer. Tallene 25 og 50 inneholder $5^2$ og gir én faktor 5 ekstra hver. Til sammen $10 + 2 = 12$ faktorer 5, og det er nok faktorer 2 til å lage 12 tiere.

## Øvingsoppgaver
### oving-1: Følg programmet
- nivå: lett

#### a)
Hva skriver programmet ut?
```python
s = 0
for i in range(1, 6):
    s = s + i**2
print(s)
```

##### Hint
`range(1, 6)` gir $i = 1, 2, 3, 4, 5$. Hva legges til hver gang?

##### Løsning
Programmet summerer kvadrattallene:
$$1 + 4 + 9 + 16 + 25 = 55$$
Det skriver ut 55.

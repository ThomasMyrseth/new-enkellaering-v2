---
tittel: Tallfølger og figurmønstre
rekkefølge: 2
---
Et mønster i en tallfølge eller i en rekke figurer kan ofte beskrives med en formel for ledd nummer $n$. Med formelen kan vi regne ut langt ut i følgen, og med et program kan vi telle og summere.

## Regler
- **Lineært mønster** (fast økning $d$): $$a_n = a_1 + (n - 1) \cdot d$$
- **Andregradsmønster** (differansene øker med fast tall): $$a_n = pn^2 + qn + r$$
- **Kvadrattall og rektangeltall**: $$n^2, \qquad n(n + 1)$$

## Nøkkelpunkter
- Regn ut differansene mellom leddene. Konstante differanser gir lineær formel. Konstante «andre-differanser» gir andregradsformel.
- Kontroller formelen med minst ett ledd du ikke brukte da du lagde den.
- Figurmønstre: tell hvordan figuren vokser fra én figur til den neste, og koble det til $n$.
- Når du skal finne hvor mange figurer du kan lage av et begrenset antall biter, passer en `while`-løkke.

## Eksamensoppgaver
### eksamen-3: Formel for en tallfølge
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Ola ser på tallfølgen 3, 7, 13, 21, 31, … og skriver
$$1 \cdot 2 + 1 = 3, \quad 2 \cdot 3 + 1 = 7, \quad 3 \cdot 4 + 1 = 13, \quad 4 \cdot 5 + 1 = 21$$
Bestem tall nummer 8 i følgen.

##### Hint
Følg mønsteret: tall nummer $n$ er $n$ ganger neste tall, pluss 1.

##### Løsning
$$8 \cdot 9 + 1 = 73$$

#### b)
Sett opp en formel for tall nummer $n$ i følgen.

##### Hint
Skriv mønsteret fra a) med $n$ i stedet for tallene.

##### Løsning
$$a_n = n(n + 1) + 1 = n^2 + n + 1$$
Kontroll: $a_5 = 5 \cdot 6 + 1 = 31$.

### eksamen-4: Figurer av kvadrater
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 4
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Noen figurer er satt sammen av små kvadrater etter et fast mønster. Figur 1 har 5 små kvadrater, figur 2 har 11 og figur 3 har 19. Økningen fra én figur til den neste blir 2 større for hver figur. Sett opp en algoritme for et program som skriver ut hvor mange små kvadrater det er i hver av de 20 første figurene.

##### Hint
Økningene er 6, 8, 10, … Når økningen vokser med 2 hver gang, har formelen et $n^2$-ledd. Trekk $n^2$ fra antallet og se hva som blir igjen.

##### Løsning
$5 - 1 = 4$, $11 - 4 = 7$ og $19 - 9 = 10$. Det som blir igjen, øker med 3, så det er $3n + 1$. Figur $n$ har altså $n^2 + 3n + 1$ små kvadrater. Algoritme:
1. La $n$ gå fra 1 til 20.
2. Regn ut $n^2 + 3n + 1$.
3. Skriv ut $n$ og antallet.

#### b)
Lag programmet.

##### Hint
Bruk en `for`-løkke med `range(1, 21)`.

##### Løsning
```python
for n in range(1, 21):
    print(n, n**2 + 3*n + 1)
```
Programmet skriver ut 5, 11, 19, 29, … og til slutt 461 for figur 20.

#### c)
Du har 1000 små kvadrater og lager figur 1, figur 2, figur 3 og så videre. Lag et program som finner hvor mange figurer du kan lage, og hvor mange kvadrater du har igjen.

##### Hint
Bruk en `while`-løkke som fortsetter så lenge du har nok kvadrater til neste figur.

##### Løsning
```python
igjen = 1000
n = 0
while igjen >= (n + 1)**2 + 3*(n + 1) + 1:
    n = n + 1
    igjen = igjen - (n**2 + 3*n + 1)
print(n, igjen)
```
Programmet skriver ut 12 og 104. Du kan lage 12 figurer, og 104 kvadrater blir igjen. Figur 13 ville trengt 209.

## Øvingsoppgaver
### oving-2: Finn formelen
- nivå: middels

#### a)
Finn en formel for ledd nummer $n$ i følgen 4, 9, 16, 25, 36, … og regn ut ledd nummer 10.

##### Hint
Kjenner du igjen tallene? Pass på at ledd nummer 1 er 4.

##### Løsning
Leddene er $2^2, 3^2, 4^2, \ldots$, så
$$a_n = (n + 1)^2, \qquad a_{10} = 11^2 = 121$$

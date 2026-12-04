---
tittel: Programmering med løkker
rekkefølge: 2
---
En `for`-løkke gjentar noe et fast antall ganger. En `while`-løkke gjentar til en betingelse ikke lenger er sann, og passer når vi skal finne når en sum eller et ledd passerer en grense.

## Regler
- **Rekursjon i en løkke**: oppdater variabelen med den rekursive formelen i hver runde, for eksempel $$a_n = a_{n-1} \cdot 1{,}06 \quad\text{blir}\quad \texttt{a = a*1.06}$$
- **Løpende sum**: $$S_n = S_{n-1} + a_n$$
- **Stoppbetingelse**: en `while`-løkke kjører så lenge betingelsen er sann, så for å finne første $n$ med $S_n \geq G$ bruker vi $$\texttt{while s < G}$$

## Nøkkelpunkter
- Python bruker desimalpunktum: $1{,}06$ skrives `1.06`.
- Oppdater i riktig rekkefølge: øk telleren, regn ut nytt ledd, legg leddet til summen.
- Sjekk programmet med de første leddene for hånd før du stoler på svaret.
- På eksamen skal både koden og utskriften vises. Forklar hva programmet gjør med ord.
- Når eleven skal forklare et gitt program, gå gjennom løkka for hånd for de to–tre første rundene.

## Eksamensoppgaver
### eksamen-2: To tilbud om ukepenger
- eksamen: S2 vår 2023
- dato: 2023-05-24
- del: 2
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V23_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S2_2023_v%C3%A5r_L%C3%98SNING

#### a)
Emil får to tilbud om ukepenger. I begge får han 120 kroner den første uken.

- Tilbud 1: $a_n = a_{n-1} + 15$
- Tilbud 2: $b_n = b_{n-1} \cdot 1{,}06$

Bestem beløpene de fire første ukene med hvert tilbud.

##### Hint
Start med $a_1 = b_1 = 120$ og bruk formlene tre ganger.

##### Løsning
Tilbud 1: $120,\ 135,\ 150,\ 165$ kroner.

Tilbud 2: $120,\ 127{,}20,\ 134{,}83,\ 142{,}92$ kroner.

#### b)
Hvor mange uker tar det før tilbud 2 gir mer ukepenger enn tilbud 1?

##### Hint
Lag et program som regner ut neste uke så lenge $b_n \leq a_n$.

##### Løsning
```python
a = 120
b = 120
uke = 1
while b <= a:
    a = a + 15
    b = b*1.06
    uke = uke + 1
print(uke)
```
Programmet skriver ut 25. I uke 25 gir tilbud 2 omtrent 486 kroner, mens tilbud 1 gir 480 kroner.

#### c)
Hvor mange uker tar det før tilbud 2 til sammen har gitt mer enn tilbud 1?

##### Hint
Utvid programmet med to summer som oppdateres hver uke.

##### Løsning
```python
a = 120
b = 120
sum_a = 120
sum_b = 120
uke = 1
while sum_b <= sum_a:
    a = a + 15
    b = b*1.06
    sum_a = sum_a + a
    sum_b = sum_b + b
    uke = uke + 1
print(uke)
```
Programmet skriver ut 34. Etter 34 uker har tilbud 2 til sammen gitt mer enn tilbud 1.

### eksamen-3: Spareplan med økende beløp
- eksamen: S2 høst 2025
- dato: 2025-11-17
- del: 2
- oppgave: 5
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/S2_2025_h%C3%B8st_L%C3%98SNING

#### a)
Nora sparer 2, 5, 9, 14 og 20 kroner de fem første dagene, til sammen 50 kroner. Hun fortsetter i samme mønster. Beskriv den rekursive sammenhengen mellom sparebeløpene, og lag et program som finner hvor mange dager hun må spare før hun har minst 50 000 kroner.

##### Hint
Differansene er $3, 4, 5, 6$. Dag $n$ øker beløpet med $n + 1$ kroner.

##### Løsning
$$a_n = a_{n-1} + (n + 1), \qquad a_1 = 2$$
```python
belop = 2
total = 2
dag = 1
while total < 50000:
    dag = dag + 1
    belop = belop + dag + 1
    total = total + belop
print(dag, total)
```
Programmet skriver ut `65 50050`. Nora må spare i 65 dager.

## Øvingsoppgaver
### oving-2: Sum av kvadrattall
- nivå: middels

#### a)
Lag et program som finner hvor mange ledd i summen $1 + 4 + 9 + 16 + \dots$ vi må ta med for at summen skal bli større enn 10 000.

##### Hint
Ledd nummer $n$ er $n^2$. Bruk en `while`-løkke som kjører så lenge summen er høyst 10 000.

##### Løsning
```python
s = 0
n = 0
while s <= 10000:
    n = n + 1
    s = s + n**2
print(n, s)
```
Programmet skriver ut `31 10416`. Vi må ta med 31 ledd. Kontroll: summen av de 30 første er 9455.

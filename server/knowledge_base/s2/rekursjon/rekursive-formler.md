---
tittel: Rekursive og eksplisitte formler
rekkefølge: 1
---
En rekursiv formel sier hvordan vi kommer fra $a_{n-1}$ til $a_n$, og trenger et startledd. En eksplisitt formel gir $a_n$ direkte fra $n$. Figurtall er typiske eksamensoppgaver: se på hvor mye som kommer til fra én figur til den neste.

## Regler
- **Aritmetisk** (legg til $d$): $$a_n = a_{n-1} + d \quad\Leftrightarrow\quad a_n = a_1 + (n - 1)d$$
- **Geometrisk** (gang med $k$): $$a_n = k \cdot a_{n-1} \quad\Leftrightarrow\quad a_n = a_1 \cdot k^{n - 1}$$
- **Tillegg som avhenger av $n$**: $$a_n = a_{n-1} + g(n) \quad\Leftrightarrow\quad a_n = a_1 + \sum_{i=2}^{n} g(i)$$
- **Nyttig sum**: $$1 + 2 + \dots + m = \frac{m(m + 1)}{2}$$

## Nøkkelpunkter
- Lag en tabell med $n$, $a_n$ og differansen $a_n - a_{n-1}$. Ofte er differansene aritmetiske.
- En rekursiv formel er ufullstendig uten startledd, for eksempel $a_1 = 1$.
- Sjekk den eksplisitte formelen ved å sette inn $n = 1, 2, 3$.
- På eksamen skal programmet bruke den rekursive sammenhengen, ikke den eksplisitte formelen, når oppgaven sier det.

## Eksamensoppgaver
### eksamen-1: Figurtall med sekskanter
- eksamen: S2 høst 2023
- dato: 2023-11-20
- del: 2
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H23_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/S2_2023_h%C3%B8st_L%C3%98SNING

#### a)
Kuler legges i sekskanter rundt én midtkule. Antall kuler $H_n$ i figur $n$ er 1, 7, 19, 37, 61, … Hver ny figur får en ny ytre sekskant der hver side har én kule mer enn i figuren før. Beskriv en rekursiv sammenheng mellom $H_n$ og $H_{n-1}$.

##### Hint
Regn ut differansene $7 - 1$, $19 - 7$, $37 - 19$, … Hva er mønsteret?

##### Løsning
Differansene er $6, 12, 18, 24$, altså $6(n - 1)$ fra figur $n - 1$ til figur $n$.
$$H_n = H_{n-1} + 6(n - 1), \qquad H_1 = 1$$

#### b)
Lag et program som regner ut $H_{100}$ ved å bruke den rekursive sammenhengen.

##### Hint
Start med `h = 1` og la en løkke gå fra $n = 2$ til $n = 100$.

##### Løsning
```python
h = 1
for n in range(2, 101):
    h = h + 6*(n - 1)
print(h)
```
Programmet skriver ut 29701, så $H_{100} = 29\,701$.

Kontroll med eksplisitt formel: $H_n = 1 + 6 \cdot \frac{(n - 1)n}{2} = 3n(n - 1) + 1$, og $3 \cdot 100 \cdot 99 + 1 = 29\,701$.

## Øvingsoppgaver
### oving-1: Fra rekursiv til eksplisitt formel
- nivå: lett

#### a)
En tallfølge er gitt ved $a_1 = 4$ og $a_n = a_{n-1} + 3$. Skriv opp de fem første leddene, og finn en eksplisitt formel for $a_n$.

##### Hint
Legg til 3 hver gang. Følgen er aritmetisk med $d = 3$.

##### Løsning
De fem første leddene er $4, 7, 10, 13, 16$.
$$a_n = 4 + (n - 1) \cdot 3 = 3n + 1$$

---
tittel: Rekursive sammenhenger og programmering
rekkefølge: 3
---
En rekursiv formel gir neste ledd ut fra det forrige. Den passer perfekt til en løkke i et program. En eksplisitt formel gir ledd nummer $n$ direkte og kan bevises med induksjon.

## Regler
- **Rekursiv formel**: $$a_{n+1} = f(a_n), \quad a_1 \text{ gitt}$$
- **Sum rekursivt**: $$S_{n+1} = S_n + a_{n+1}$$
- **Grenseverdi** (hvis følgen konvergerer mot $L$ og $f$ er kontinuerlig): $$L = f(L)$$

## Nøkkelpunkter
- Les koden linje for linje og lag en tabell over verdiene til variablene i hver runde.
- `while`-løkker stopper første gang betingelsen er usann. Sjekk om den siste verdien er med.
- `range(1, n + 1)` gir $1, 2, \dots, n$.
- En antatt eksplisitt formel kan sjekkes mot de første leddene og bevises med induksjon.

## Eksamensoppgaver
### eksamen-3: Hva skriver programmet ut?
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 9
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING

#### a)
En elev har laget dette programmet:

```python
n = 0
S = 0
while S <= 300:
    n = n + 1
    S = S + 6*n - 3
print(n)
```

Forklar hva eleven prøver å finne ut.

##### Hint
Hvilke tall legges til i $S$ i de første rundene?

##### Løsning
Programmet legger sammen leddene $3, 9, 15, 21, \dots$, altså $a_n = 6n - 3$. Det finner det minste antallet ledd $n$ som gir en sum større enn 300.

#### b)
Finn verdien som blir skrevet ut.

##### Hint
Den aritmetiske rekken har $S_n = \frac{n(3 + 6n - 3)}{2}$.

##### Løsning
$$S_n = \frac{n \cdot 6n}{2} = 3n^2$$
$S_{10} = 300$, som ikke er større enn 300, så løkka fortsetter. $S_{11} = 363 > 300$. Programmet skriver ut $11$.

### eksamen-4: Mønster, sum og induksjon
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING

#### a)
En elev har skrevet denne koden:

```python
a = 3
n = 5
for i in range(1, n + 1):
    print(a)
    a = a + 2*i + 3
```

Beskriv mønsteret i tallfølgen, og finn hva som skrives ut.

##### Hint
Lag en tabell med $i$ og $a$ for hver runde.

##### Løsning
Differansen mellom to ledd øker med 2 hver gang: $5, 7, 9, 11$. Programmet skriver ut
$$3, \; 8, \; 15, \; 24, \; 35$$

#### b)
Eleven endrer koden slik at den legger sammen tallene i stedet for å skrive dem ut, og skriver ut summen til slutt. Hva ønsker eleven å finne ut, og hva blir resultatet?

##### Hint
Legg sammen tallene fra a.

##### Løsning
Eleven finner summen av de fem første leddene:
$$3 + 8 + 15 + 24 + 35 = 85$$

#### c)
Bruk induksjon til å vise at $a_n = n(n + 2)$ for $n \geq 1$.

##### Hint
Den rekursive sammenhengen er $a_{n+1} = a_n + 2n + 3$.

##### Løsning
**Start:** $a_1 = 1 \cdot 3 = 3$. Stemmer.

**Induksjonstrinn:** Anta at $a_k = k(k + 2)$. Da er
$$a_{k+1} = a_k + 2k + 3 = k^2 + 2k + 2k + 3 = k^2 + 4k + 3 = (k + 1)(k + 3)$$
som er formelen med $n = k + 1$. Formelen gjelder derfor for alle $n \geq 1$.

## Øvingsoppgaver
### oving-4: Følge som stabiliserer seg
- nivå: vanskelig

#### a)
En følge er gitt ved $a_1 = 2$ og $a_{n+1} = 0{,}5\,a_n + 3$. Skriv et program som regner ut de 30 første leddene. Hva ser det ut til at følgen nærmer seg? Bekreft svaret med regning.

##### Hint
Hvis følgen konvergerer mot $L$, må $L = 0{,}5L + 3$.

##### Løsning
```python
a = 2
for n in range(29):
    a = 0.5*a + 3
print(a)
```
Programmet gir et tall svært nær 6. Regning:
$$L = 0{,}5L + 3 \quad\Rightarrow\quad 0{,}5L = 3 \quad\Rightarrow\quad L = 6$$

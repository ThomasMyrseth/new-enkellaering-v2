---
tittel: Numeriske metoder med programmering
rekkefølge: 3
---
Noen problemer er vanskelige å løse eksakt, men lette å løse tilnærmet med et program. To typiske eksempler i 1T er halveringsmetoden for nullpunkter og areal under en graf med mange smale rektangler.

## Regler
- **Halveringsmetoden** ($f(a)$ og $f(b)$ har ulikt fortegn): $$m = \frac{a + b}{2}, \quad \text{behold den halvdelen der fortegnet skifter}$$
- **Areal med rektangler** (venstre endepunkt, bredde $\Delta x = \frac{b - a}{n}$): $$A \approx \sum_{i = 0}^{n - 1} f(a + i \cdot \Delta x) \cdot \Delta x$$

## Nøkkelpunkter
- Halveringsmetoden halverer usikkerheten for hver runde. Etter 10 runder er intervallet omtrent 1000 ganger mindre.
- Med venstre endepunkt blir summen for stor når grafen synker, og for liten når den stiger.
- Flere og smalere rektangler gir en bedre tilnærming. Sammenlign svarene for 100, 1000 og 10 000 rektangler.
- Forklar hva hver linje i programmet gjør, særlig startverdiene og stoppbetingelsen.

## Eksamensoppgaver
### eksamen-5: Areal under en graf med rektangler
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 2
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = 4 - \frac{x^2}{4}$. Vi vil finne arealet av området mellom $y$-aksen, $x$-aksen og grafen til $f$ for $0 \leq x \leq 4$. Bestem summen av arealene av fire rektangler med bredde 1, der høyden til hvert rektangel er funksjonsverdien i venstre endepunkt.

##### Hint
Høydene er $f(0)$, $f(1)$, $f(2)$ og $f(3)$.

##### Løsning
$$f(0) + f(1) + f(2) + f(3) = 4 + 3{,}75 + 3 + 1{,}75 = 12{,}5$$
Summen av rektanglene er 12,5. Den er større enn det virkelige arealet fordi grafen synker.

#### b)
Lag et program som regner ut summen av arealene når du bruker $n$ rektangler.

##### Hint
Bredden er $\frac{4}{n}$. Rektangel nummer $i$ starter i $x = i \cdot \frac{4}{n}$.

##### Løsning
```python
def f(x):
    return 4 - x**2/4

n = 4000
b = 4/n
A = 0
for i in range(n):
    A = A + f(i*b)*b
print(A)
```

#### c)
Bruk programmet til å bestemme arealet med 4000 rektangler.

##### Hint
Kjør programmet med `n = 4000`.

##### Løsning
Programmet gir omtrent 10,669. Arealet er omtrent 10,67.

## Øvingsoppgaver
### oving-3: Halveringsmetoden
- nivå: vanskelig

#### a)
Likningen $x^3 + x - 5 = 0$ har én løsning mellom 1 og 2. Lag et program som bruker halveringsmetoden til å finne løsningen med tre desimaler.

##### Hint
Sjekk at $f(1) < 0$ og $f(2) > 0$. Velg midtpunktet, og behold den halvdelen der $f$ skifter fortegn. Gjenta til intervallet er kortere enn 0,0001.

##### Løsning
```python
def f(x):
    return x**3 + x - 5

a = 1
b = 2
while b - a > 0.0001:
    m = (a + b)/2
    if f(m) > 0:
        b = m
    else:
        a = m
print(a, b)
```
$f(1) = -3$ og $f(2) = 5$, så det finnes en løsning mellom. Programmet gir $x \approx 1{,}516$.

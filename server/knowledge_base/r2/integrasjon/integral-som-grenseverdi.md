---
tittel: Integralet som grenseverdi av summer
rekkefølge: 1
---
Vi deler $[a, b]$ i $n$ like deler og summerer arealene av rektangler. Når $n \to \infty$, går summen mot det bestemte integralet. Det samme prinsippet gir algoritmer for numerisk integrasjon.

## Regler
- **Riemannsum** ($\Delta x = \frac{b - a}{n}$, $x_i = a + i\,\Delta x$): $$\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i)\,\Delta x$$
- **Analysens fundamentalteorem** ($F' = f$): $$\int_a^b f(x)\,dx = F(b) - F(a) \qquad \frac{d}{dx}\int_a^x f(t)\,dt = f(x)$$
- **Trapesmetoden**: $$\int_a^b f(x)\,dx \approx \frac{\Delta x}{2}\Big(f(x_0) + 2f(x_1) + \dots + 2f(x_{n-1}) + f(x_n)\Big)$$
- **Sum av de første** $n$ **tallene**: $$\sum_{i=1}^{n} i = \frac{n(n + 1)}{2}$$

## Nøkkelpunkter
- Venstresum bruker venstre endepunkt i hvert delintervall, høyresum det høyre. For en voksende funksjon er venstresummen for liten og høyresummen for stor.
- Se figuren [Riemannsummer](kb:r2/integrasjon/figur/riemannsummer) for hvordan summen nærmer seg integralet når $n$ øker.
- Tolkning: når $f$ er en vekstfart, er integralet den samlede endringen (strekning, mengde, kostnad).
- En numerisk integrasjon i Python legger sammen $f(x) \cdot dx$ i en løkke:

```python
def f(x):
    return x**2

a, b, n = 0, 2, 1000
dx = (b - a) / n
s = 0
for i in range(n):
    s = s + f(a + i * dx) * dx
print(s)
```

## Eksamensoppgaver
### eksamen-1: Hva regner programmet ut?
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING

#### a)
Kim har skrevet denne koden:

```python
def f(x):
    return 3*x**2

def g(x):
    return -4*x

dx = 0.0001
s = 0
x = 0
while x <= 3:
    s = s + f(x)*dx + g(x)*dx
    x = x + dx
print(s)
```

Bestem verdien som blir skrevet ut (omtrent).

##### Hint
Løkka er en venstresum med svært smale rektangler for funksjonen $f(x) + g(x)$ fra 0 til 3.

##### Løsning
Programmet regner ut en tilnærmet verdi for
$$\int_0^3 \left(3x^2 - 4x\right)dx = \Big[x^3 - 2x^2\Big]_0^3 = 27 - 18 = 9$$
Det skrives ut et tall svært nær 9.

## Øvingsoppgaver
### oving-1: Venstresum for hånd
- nivå: lett

#### a)
Regn ut venstresummen for $f(x) = x^2$ på $[0, 2]$ med $n = 4$, og sammenlign med det eksakte integralet.

##### Hint
$\Delta x = 0{,}5$. Venstre endepunkter er $0$, $0{,}5$, $1$ og $1{,}5$.

##### Løsning
$$\left(0^2 + 0{,}5^2 + 1^2 + 1{,}5^2\right) \cdot 0{,}5 = 3{,}5 \cdot 0{,}5 = 1{,}75$$
$$\int_0^2 x^2\,dx = \frac{8}{3} \approx 2{,}67$$
Venstresummen er for liten, fordi $f$ er voksende på intervallet.

### oving-2: Integralet som grenseverdi
- nivå: vanskelig

#### a)
Bruk høyresummer og formelen for $\sum_{i=1}^{n} i$ til å vise at $\int_0^1 x\,dx = \frac{1}{2}$.

##### Hint
Med $n$ delintervaller er $\Delta x = \frac{1}{n}$ og $x_i = \frac{i}{n}$.

##### Løsning
$$S_n = \sum_{i=1}^{n} \frac{i}{n} \cdot \frac{1}{n} = \frac{1}{n^2} \cdot \frac{n(n + 1)}{2} = \frac{n + 1}{2n}$$
$$\int_0^1 x\,dx = \lim_{n \to \infty} \frac{n + 1}{2n} = \lim_{n \to \infty} \left(\frac{1}{2} + \frac{1}{2n}\right) = \frac{1}{2}$$

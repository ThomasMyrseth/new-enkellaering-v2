---
tittel: Den deriverte som grenseverdi
rekkefølge: 1
---
Stigningstallet til en sekant er gjennomsnittlig vekstfart. Når det andre punktet nærmer seg det første, går sekanten over i tangenten, og stigningstallet blir den deriverte.

## Regler
- **Definisjonen av den deriverte**: $$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$$
- **Tangenten i** $(a, f(a))$: $$y = f'(a)(x - a) + f(a)$$
- **Numerisk tilnærming** (liten $h$): $$f'(a) \approx \frac{f(a + h) - f(a)}{h} \qquad f'(a) \approx \frac{f(a + h) - f(a - h)}{2h}$$

## Nøkkelpunkter
- Gjennomsnittlig vekstfart er stigningstallet til en sekant. Momentan vekstfart er stigningstallet til tangenten.
- Se figuren [Fra sekant til tangent](kb:r1/derivasjon/figur/sekant-og-tangent) for hvordan sekanten nærmer seg tangenten når $h$ blir liten.
- Den symmetriske differansen (til høyre over) er mye mer nøyaktig enn den vanlige for samme $h$.
- Ikke deriverbar: der grafen har en knekk ($|x|$ i 0), et brudd, eller en loddrett tangent ($\sqrt[3]{x}$ i 0).
- Numerisk derivasjon i Python:

```python
def f(x):
    return x**3

a = 2
h = 0.0001
print((f(a + h) - f(a)) / h)
```

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Deriver ved hjelp av definisjonen
- nivå: middels

#### a)
Bruk definisjonen av den deriverte til å finne $f'(x)$ når $f(x) = x^2 + 3x$.

##### Hint
Regn ut $f(x + h) - f(x)$ først, og forkort med $h$ før du lar $h \to 0$.

##### Løsning
$$f(x + h) - f(x) = (x + h)^2 + 3(x + h) - x^2 - 3x = 2xh + h^2 + 3h$$
$$f'(x) = \lim_{h \to 0} \frac{2xh + h^2 + 3h}{h} = \lim_{h \to 0} (2x + h + 3) = 2x + 3$$

### oving-2: Numerisk derivasjon
- nivå: lett

#### a)
La $f(x) = x^3$. Regn ut $\frac{f(2 + h) - f(2)}{h}$ og $\frac{f(2 + h) - f(2 - h)}{2h}$ med $h = 0{,}001$. Sammenlign med den eksakte verdien $f'(2)$.

##### Hint
$f'(x) = 3x^2$. Bruk kalkulator eller et lite program.

##### Løsning
$$\frac{f(2{,}001) - f(2)}{0{,}001} \approx 12{,}006 \qquad \frac{f(2{,}001) - f(1{,}999)}{0{,}002} \approx 12{,}000001$$
Den eksakte verdien er $f'(2) = 3 \cdot 2^2 = 12$. Den symmetriske differansen er mye nærmere.

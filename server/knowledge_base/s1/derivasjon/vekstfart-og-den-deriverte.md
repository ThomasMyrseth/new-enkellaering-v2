---
tittel: Vekstfart og den deriverte
rekkefølge: 1
---
Gjennomsnittlig vekstfart er stigningstallet til en sekant. Når vi lar det andre punktet nærme seg det første, blir sekanten til en tangent, og grenseverdien er den deriverte.

## Regler
- **Gjennomsnittlig vekstfart** på $[a, b]$: $$\frac{\Delta f}{\Delta x} = \frac{f(b) - f(a)}{b - a}$$
- **Den deriverte som grenseverdi**: $$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$$
- **Tangenten i $(a, f(a))$**: $$y = f'(a)(x - a) + f(a)$$

## Nøkkelpunkter
- Gjennomsnittlig vekstfart gjelder et intervall, momentan vekstfart et punkt. Bruk riktig begrep i tolkningen.
- Fra en graf: les av to punkter for gjennomsnittlig vekstfart, og tegn tangenten og les av stigningstallet for momentan vekstfart.
- Momentan vekstfart null betyr vannrett tangent, ofte et topp- eller bunnpunkt.
- Se figuren [Fra sekant til tangent](kb:s1/derivasjon/figur/sekant-og-tangent) for hvordan stigningstallet til sekanten nærmer seg $f'(1)$.

## Eksamensoppgaver
### eksamen-1: Påstand om gjennomsnittlig vekstfart
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 2a
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
Avgjør om påstanden er sann eller usann, og forklar hvordan du resonnerer: «Den gjennomsnittlige vekstfarten til $f(x) = x^2 - 3$ i intervallet $[1, 5]$ er 6.»

##### Hint
Regn ut $f(1)$ og $f(5)$.

##### Løsning
$$\frac{f(5) - f(1)}{5 - 1} = \frac{22 - (-2)}{4} = 6$$
Påstanden er sann.

### eksamen-2: Vekstfart lest av en graf
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 6
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Grafen til en funksjon $f$ går gjennom $(0, 1)$ og $(3, 4)$. Bestem den gjennomsnittlige vekstfarten til $f$ i intervallet $[0, 3]$.

##### Hint
Bruk de to punktene.

##### Løsning
$$\frac{4 - 1}{3 - 0} = 1$$

#### b)
Tangenten til grafen i $(0, 1)$ går også gjennom $(1, 5)$, og tangenten i $(3, 4)$ går også gjennom $(4, 2)$. Bestem den momentane vekstfarten når $x = 0$ og når $x = 3$, og forklar hvordan du kommer fram til svarene.

##### Hint
Den momentane vekstfarten er stigningstallet til tangenten.

##### Løsning
$$f'(0) = \frac{5 - 1}{1 - 0} = 4, \qquad f'(3) = \frac{2 - 4}{4 - 3} = -2$$
Den momentane vekstfarten er stigningstallet til tangenten i punktet, og hver tangent er gitt ved to punkter.

## Øvingsoppgaver
### oving-1: Gjennomsnittlig vekstfart for en eksponentialfunksjon
- nivå: lett

#### a)
Finn den gjennomsnittlige vekstfarten til $f(x) = 2^x$ i intervallet $[0, 3]$.

##### Hint
$f(0) = 1$ og $f(3) = 8$.

##### Løsning
$$\frac{8 - 1}{3 - 0} = \frac{7}{3}$$

### oving-2: Derivasjon med definisjonen
- nivå: middels

#### a)
Bruk definisjonen av den deriverte til å vise at $f(x) = 3x^2$ har $f'(x) = 6x$.

##### Hint
Regn ut $f(x + h) - f(x)$ og forkort med $h$ før du lar $h \to 0$.

##### Løsning
$$\frac{3(x + h)^2 - 3x^2}{h} = \frac{6xh + 3h^2}{h} = 6x + 3h \;\to\; 6x \quad\text{når } h \to 0$$

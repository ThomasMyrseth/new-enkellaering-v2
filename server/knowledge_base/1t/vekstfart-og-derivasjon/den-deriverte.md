---
tittel: Den deriverte og tangenter
rekkefølge: 2
---
Den deriverte $f'(a)$ er den momentane vekstfarten i $x = a$. Vi finner den som grenseverdien av gjennomsnittlig vekstfart når intervallet krymper mot null, og den er stigningstallet til tangenten.

## Regler
- **Definisjonen av den deriverte**: $$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}$$
- **Potensregelen**: $$\left(x^n\right)' = n x^{n - 1}$$
- **Konstant og sum**: $$\big(a f(x) + b g(x) + c\big)' = a f'(x) + b g'(x)$$
- **Tangenten i $(a, f(a))$**: $$y - f(a) = f'(a)(x - a)$$

## Nøkkelpunkter
- Den deriverte av en konstant er 0.
- Tangentlikningen trenger to ting: punktet $(a, f(a))$ og stigningstallet $f'(a)$.
- Når grafen til $f'$ er gitt, leser du av stigningstallet til tangenten direkte på $f'$-grafen. Punktet må du hente fra $f$.
- Definisjonen må brukes når oppgaven sier «bruk definisjonen». Ellers holder derivasjonsreglene.
- I praktiske oppgaver har $f'(a)$ enheten «enhet for $y$ per enhet for $x$».

## Eksamensoppgaver
### eksamen-2: Tangent ut fra grafen til den deriverte
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 2
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Grafen til den deriverte $f'$ av en funksjon $f$ er en rett linje gjennom $(0, -1)$ og $(1, 1)$. Punktet $P(2, 3)$ ligger på grafen til $f$. Bestem likningen for tangenten til grafen til $f$ i $P$, og argumenter for at svaret er riktig.

##### Hint
Finn uttrykket for $f'(x)$ fra de to punktene. Stigningstallet til tangenten i $P$ er $f'(2)$.

##### Løsning
Linjen har stigningstall $\frac{1 - (-1)}{1 - 0} = 2$ og konstantledd $-1$, så $f'(x) = 2x - 1$. Da er $f'(2) = 3$.
$$y - 3 = 3(x - 2) \quad\Rightarrow\quad y = 3x - 3$$
Tangenten går gjennom $P$ fordi $3 \cdot 2 - 3 = 3$, og den har samme stigningstall som grafen til $f$ i $P$.

## Øvingsoppgaver
### oving-2: Derivasjon med definisjonen
- nivå: middels

#### a)
Bruk definisjonen av den deriverte til å finne $f'(x)$ når $f(x) = x^2 - 3x$.

##### Hint
Regn ut $f(x + h) - f(x)$, forkort med $h$ og la $h$ gå mot 0.

##### Løsning
$$f(x + h) - f(x) = (x + h)^2 - 3(x + h) - x^2 + 3x = 2xh + h^2 - 3h$$
$$f'(x) = \lim_{h \to 0} \frac{2xh + h^2 - 3h}{h} = \lim_{h \to 0} (2x + h - 3) = 2x - 3$$

### oving-3: Likningen for en tangent
- nivå: middels

#### a)
Finn likningen for tangenten til grafen til $f(x) = x^3 - 2x$ i punktet der $x = 1$.

##### Hint
Regn ut $f(1)$ og $f'(1)$.

##### Løsning
$$f(1) = 1 - 2 = -1, \qquad f'(x) = 3x^2 - 2, \qquad f'(1) = 1$$
$$y - (-1) = 1 \cdot (x - 1) \quad\Rightarrow\quad y = x - 2$$

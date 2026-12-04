---
tittel: Integrasjonsmetoder
rekkefølge: 2
---
Når integranden ikke står direkte i tabellen, prøver vi substitusjon, delvis integrasjon eller delbrøkoppspalting. Sjekk alltid svaret ved å derivere.

## Regler
- **Grunnintegraler**: $$\int \sin x\,dx = -\cos x + C \qquad \int \cos x\,dx = \sin x + C \qquad \int e^{kx}\,dx = \frac{1}{k}e^{kx} + C$$
- **Substitusjon** ($u = g(x)$, $du = g'(x)\,dx$): $$\int f\big(g(x)\big)\,g'(x)\,dx = \int f(u)\,du$$
- **Telleren er den deriverte av nevneren**: $$\int \frac{u'(x)}{u(x)}\,dx = \ln|u(x)| + C$$
- **Delvis integrasjon**: $$\int u'\,v\,dx = u\,v - \int u\,v'\,dx$$
- **Delbrøkoppspalting** ($a \neq b$): $$\frac{p x + q}{(x - a)(x - b)} = \frac{A}{x - a} + \frac{B}{x - b}$$

## Nøkkelpunkter
- Se etter en indre funksjon med den deriverte som faktor: $\sin^3 x \cdot \cos x$ har $u = \sin x$.
- Delvis integrasjon: velg $v$ slik at $v'$ blir enklere, ofte $v = x$.
- Delbrøk: faktoriser nevneren og finn $A$ og $B$ ved å sette inn nullpunktene.
- Bestemte integraler: bytt grenser ved substitusjon, eller sett tilbake før du setter inn grensene.

## Eksamensoppgaver
### eksamen-2: To integraler uten hjelpemidler
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING

#### a)
Regn ut $$\int_0^1 \left(3e^{3x} + 4x\right)dx$$

##### Hint
En antiderivert til $3e^{3x}$ er $e^{3x}$.

##### Løsning
$$\int_0^1 \left(3e^{3x} + 4x\right)dx = \Big[e^{3x} + 2x^2\Big]_0^1 = (e^3 + 2) - (1 + 0) = e^3 + 1$$

#### b)
Regn ut $$\int \frac{2x + 1}{x^2 + x - 2}\,dx$$

##### Hint
Deriver nevneren.

##### Løsning
$\left(x^2 + x - 2\right)' = 2x + 1$, som er telleren. Da er
$$\int \frac{2x + 1}{x^2 + x - 2}\,dx = \ln\left|x^2 + x - 2\right| + C$$

### eksamen-3: Substitusjon med trigonometriske funksjoner
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 9
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING

#### a)
Regn ut $$\int \cos^4 x \cdot \sin x\,dx$$

##### Hint
Sett $u = \cos x$. Da er $du = -\sin x\,dx$.

##### Løsning
$$\int \cos^4 x \cdot \sin x\,dx = -\int u^4\,du = -\frac{u^5}{5} + C = -\frac{\cos^5 x}{5} + C$$

## Øvingsoppgaver
### oving-3: Delvis integrasjon
- nivå: middels

#### a)
Regn ut $$\int x e^{2x}\,dx$$

##### Hint
Velg $v = x$ og $u' = e^{2x}$, så $u = \frac{1}{2}e^{2x}$.

##### Løsning
$$\int x e^{2x}\,dx = \frac{1}{2}x e^{2x} - \int \frac{1}{2}e^{2x}\,dx = \frac{1}{2}x e^{2x} - \frac{1}{4}e^{2x} + C = \frac{(2x - 1)e^{2x}}{4} + C$$

### oving-4: Delbrøkoppspalting
- nivå: middels

#### a)
Regn ut $$\int \frac{3}{x^2 - x - 2}\,dx$$

##### Hint
$x^2 - x - 2 = (x - 2)(x + 1)$.

##### Løsning
$$\frac{3}{(x - 2)(x + 1)} = \frac{A}{x - 2} + \frac{B}{x + 1} \quad\Rightarrow\quad 3 = A(x + 1) + B(x - 2)$$
$x = 2$ gir $A = 1$, og $x = -1$ gir $B = -1$.
$$\int \frac{3}{x^2 - x - 2}\,dx = \ln|x - 2| - \ln|x + 1| + C$$

### oving-5: Delvis integrasjon med grenser
- nivå: vanskelig

#### a)
Regn ut $$\int_0^{\pi} x\sin x\,dx$$

##### Hint
Velg $v = x$ og $u' = \sin x$.

##### Løsning
$$\int_0^{\pi} x\sin x\,dx = \Big[-x\cos x\Big]_0^{\pi} + \int_0^{\pi} \cos x\,dx = (-\pi \cdot (-1) - 0) + \Big[\sin x\Big]_0^{\pi} = \pi + 0 = \pi$$

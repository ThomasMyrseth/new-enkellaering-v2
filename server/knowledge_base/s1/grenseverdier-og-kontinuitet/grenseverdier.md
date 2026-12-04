---
tittel: Grenseverdier
rekkefølge: 1
---
$\lim_{x \to a} f(x) = L$ betyr at $f(x)$ kommer så nær $L$ vi vil når $x$ er nær nok $a$. Ofte kan vi sette inn $a$ direkte. Gir det $\frac{0}{0}$, må vi faktorisere og forkorte først.

## Regler
- **Sett inn** ($f$ kontinuerlig i $a$): $$\lim_{x \to a} f(x) = f(a)$$
- **Typen $\frac{0}{0}$**: $$\lim_{x \to a} \frac{(x - a)\,p(x)}{(x - a)\,q(x)} = \frac{p(a)}{q(a)}$$
- **Når $x \to \infty$** (del på høyeste potens i nevneren): $$\lim_{x \to \infty} \frac{ax^2 + bx + c}{dx^2 + ex + f} = \frac{a}{d}$$
- **Eksponentialfunksjoner** ($k > 0$): $$\lim_{x \to \infty} e^{-kx} = 0, \qquad \lim_{x \to -\infty} e^{kx} = 0$$

## Nøkkelpunkter
- Start alltid med å sette inn. Tall delt på 0 (ikke 0) betyr at grenseverdien ikke eksisterer. Funksjonen går mot $\pm\infty$ fra hver side.
- $\frac{0}{0}$ betyr at $x - a$ er en faktor i både teller og nevner. Faktoriser med kvadratsetningene eller polynomdivisjon.
- Med kvadratrot: bruk $x - 9 = (\sqrt{x} - 3)(\sqrt{x} + 3)$ og forkort.
- Skriv «grenseverdien eksisterer ikke» med en begrunnelse, ikke bare $\infty$.
- Grenseverdier når $x \to \pm\infty$ gir horisontale asymptoter og langtidsverdier i modeller.

## Eksamensoppgaver
### eksamen-1: Grenseverdi som ikke eksisterer og en med kvadratrot
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Bestem grenseverdien dersom den eksisterer: $$\lim_{x \to 2} \frac{2(x^2 - 1)}{x - 2}$$

##### Hint
Sett inn $x = 2$ i telleren og nevneren hver for seg.

##### Løsning
Telleren går mot $2(4 - 1) = 6$, mens nevneren går mot 0. Brøken vokser over alle grenser (mot $+\infty$ fra høyre og mot $-\infty$ fra venstre). Grenseverdien eksisterer ikke.

#### b)
Bestem $$\lim_{x \to 9} \frac{\sqrt{x} - 3}{x - 9}$$

##### Hint
Skriv nevneren som et konjugatprodukt med $\sqrt{x}$.

##### Løsning
$$\frac{\sqrt{x} - 3}{x - 9} = \frac{\sqrt{x} - 3}{(\sqrt{x} - 3)(\sqrt{x} + 3)} = \frac{1}{\sqrt{x} + 3} \;\to\; \frac{1}{6}$$

### eksamen-2: Faktoriser tredjegradsuttrykk
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING

#### a)
Bestem grenseverdien $$\lim_{x \to 3} \frac{x^3 - 27}{x^2 - 9}$$

##### Hint
Innsetting gir $\frac{0}{0}$. Del $x^3 - 27$ på $x - 3$.

##### Løsning
$$x^3 - 27 = (x - 3)(x^2 + 3x + 9), \qquad x^2 - 9 = (x - 3)(x + 3)$$
$$\lim_{x \to 3} \frac{x^2 + 3x + 9}{x + 3} = \frac{27}{6} = \frac{9}{2}$$

### eksamen-3: Grenseverdi når x går mot uendelig
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
Finn grenseverdien hvis den eksisterer: $$\lim_{x \to \infty} \frac{3x^2 - 2x + 5}{6x^2 + x}$$

##### Hint
Del teller og nevner på $x^2$.

##### Løsning
$$\frac{3 - \frac{2}{x} + \frac{5}{x^2}}{6 + \frac{1}{x}} \;\to\; \frac{3}{6} = \frac{1}{2}$$

### eksamen-4: Grenseverdier for en eksponentialfunksjon
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = 3 - e^{2x}$. Bestem $\lim_{x \to \infty} f(x)$ og $\lim_{x \to -\infty} f(x)$ dersom de eksisterer.

##### Hint
Hva skjer med $e^{2x}$ når $x$ blir stor positiv, og når $x$ blir stor negativ?

##### Løsning
Når $x \to \infty$, vokser $e^{2x}$ over alle grenser, så $f(x) \to -\infty$. Grenseverdien eksisterer ikke.

Når $x \to -\infty$, går $e^{2x}$ mot 0, så $$\lim_{x \to -\infty} f(x) = 3$$

## Øvingsoppgaver
### oving-1: Sett inn
- nivå: lett

#### a)
Bestem $\lim_{x \to 1} \left(x^2 + 3x\right)$.

##### Hint
Funksjonen er et polynom. Sett inn $x = 1$.

##### Løsning
$$\lim_{x \to 1} \left(x^2 + 3x\right) = 1 + 3 = 4$$

### oving-2: Faktoriser og forkort
- nivå: middels

#### a)
Bestem $$\lim_{x \to -2} \frac{x^2 + 5x + 6}{x + 2}$$

##### Hint
Faktoriser telleren. Én faktor er $x + 2$.

##### Løsning
$$\frac{(x + 2)(x + 3)}{x + 2} = x + 3 \;\to\; 1$$

### oving-3: Langtidsverdi i en modell
- nivå: vanskelig

#### a)
Antall brukere av en tjeneste (i tusen) er $N(t) = \frac{5 \cdot 2^t}{2^t + 3}$ etter $t$ måneder. Bestem $\lim_{t \to \infty} N(t)$, og tolk svaret.

##### Hint
Del teller og nevner på $2^t$.

##### Løsning
$$N(t) = \frac{5}{1 + \frac{3}{2^t}} \;\to\; \frac{5}{1 + 0} = 5$$
På lang sikt nærmer antallet brukere seg 5000. Det er et tak modellen aldri går over.

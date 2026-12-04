---
tittel: Grenseverdier og asymptoter
rekkefølge: 1
---
$\lim_{x \to a} f(x) = L$ betyr at $f(x)$ kommer så nær $L$ vi vil når $x$ kommer nær nok $a$. Funksjonen trenger ikke være definert i $a$.

## Regler
- **Sett inn** ($f$ kontinuerlig i $a$): $$\lim_{x \to a} f(x) = f(a)$$
- **Typen** $\frac{0}{0}$ (faktoriser og forkort): $$\lim_{x \to a} \frac{(x - a)\,g(x)}{(x - a)\,h(x)} = \frac{g(a)}{h(a)}$$
- **Kvadratrot** (konjugatsetningen, $x \geq 0$, $a > 0$): $$\frac{\sqrt{x} - \sqrt{a}}{x - a} = \frac{1}{\sqrt{x} + \sqrt{a}}$$
- **Når** $x \to \infty$ (del på høyeste potens av $x$ i nevneren): $$\lim_{x \to \infty} \frac{a_n x^n + \dots}{b_n x^n + \dots} = \frac{a_n}{b_n}$$
- **Eksponentialfunksjoner**: $$\lim_{x \to \infty} e^{-x} = 0 \qquad \lim_{x \to -\infty} e^{x} = 0$$

## Nøkkelpunkter
- Sett alltid inn først. Gir det $\frac{0}{0}$, må du omforme. Gir det $\frac{c}{0}$ med $c \neq 0$, finnes ingen grenseverdi.
- Grenseverdien eksisterer bare når venstre og høyre grenseverdi er like.
- **Vertikal asymptote** $x = a$: $f(x) \to \pm\infty$ når $x \to a$. **Horisontal asymptote** $y = b$: $f(x) \to b$ når $x \to \pm\infty$.
- Et nullpunkt i nevneren gir ikke alltid en vertikal asymptote. Er telleren også null der, kan det være et «hull» i grafen.
- Skriv svaret med ord når grenseverdien ikke finnes, og begrunn det med venstre og høyre grenseverdi.

## Eksamensoppgaver
### eksamen-1: Bestem to grenseverdier
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Bestem grenseverdien dersom den eksisterer: $$\lim_{x \to 2} \frac{2\left(x^2 + 1\right)}{x - 2}$$

##### Hint
Sett inn $x = 2$ i teller og nevner hver for seg. Er det typen $\frac{0}{0}$?

##### Løsning
Telleren går mot $2(4 + 1) = 10$, og nevneren går mot $0$. Dette er ikke typen $\frac{0}{0}$.
$$\lim_{x \to 2^-} \frac{2\left(x^2 + 1\right)}{x - 2} = -\infty \qquad \lim_{x \to 2^+} \frac{2\left(x^2 + 1\right)}{x - 2} = \infty$$
Grenseverdien eksisterer ikke.

#### b)
Bestem grenseverdien $$\lim_{x \to 9} \frac{\sqrt{x} - 3}{x - 9}$$

##### Hint
Skriv $x - 9 = \left(\sqrt{x} - 3\right)\left(\sqrt{x} + 3\right)$.

##### Løsning
$$\lim_{x \to 9} \frac{\sqrt{x} - 3}{\left(\sqrt{x} - 3\right)\left(\sqrt{x} + 3\right)} = \lim_{x \to 9} \frac{1}{\sqrt{x} + 3} = \frac{1}{3 + 3} = \frac{1}{6}$$

### eksamen-2: Grenseverdier for en eksponentialfunksjon
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = 3 - e^{x - 2}$, $D_f = \mathbb{R}$. Bestem $\lim_{x \to \infty} f(x)$ og $\lim_{x \to -\infty} f(x)$ dersom de eksisterer.

##### Hint
Hva skjer med $e^{x - 2}$ når $x$ blir veldig stor, og når $x$ blir veldig negativ?

##### Løsning
Når $x \to \infty$, vokser $e^{x - 2}$ over alle grenser, så $f(x) \to -\infty$. Grenseverdien eksisterer ikke.

Når $x \to -\infty$, går $e^{x - 2} \to 0$:
$$\lim_{x \to -\infty} f(x) = 3 - 0 = 3$$

## Øvingsoppgaver
### oving-1: Faktoriser og forkort
- nivå: lett

#### a)
Bestem $$\lim_{x \to 2} \frac{x^2 - 4}{x - 2}$$

##### Hint
Bruk konjugatsetningen på telleren.

##### Løsning
$$\lim_{x \to 2} \frac{(x - 2)(x + 2)}{x - 2} = \lim_{x \to 2} (x + 2) = 4$$

### oving-2: Grenseverdi når x går mot uendelig
- nivå: middels

#### a)
Bestem $$\lim_{x \to \infty} \frac{4x^2 - x}{2x^2 + 5}$$

##### Hint
Del teller og nevner med $x^2$.

##### Løsning
$$\lim_{x \to \infty} \frac{4 - \frac{1}{x}}{2 + \frac{5}{x^2}} = \frac{4 - 0}{2 + 0} = 2$$

### oving-3: Asymptote eller hull?
- nivå: vanskelig

#### a)
Finn alle asymptotene til $$f(x) = \frac{x^2 - 1}{x^2 - x - 2}$$ og forklar hva som skjer med grafen i $x = -1$.

##### Hint
Faktoriser teller og nevner før du ser på nullpunktene i nevneren.

##### Løsning
$$f(x) = \frac{(x - 1)(x + 1)}{(x - 2)(x + 1)} = \frac{x - 1}{x - 2}, \quad x \neq -1$$
- $x = 2$: telleren er $1 \neq 0$ og nevneren er $0$, så $x = 2$ er en vertikal asymptote.
- $x = -1$: faktoren forkortes bort. $f$ er ikke definert der, men $\lim_{x \to -1} f(x) = \frac{-2}{-3} = \frac{2}{3}$. Grafen har et hull i $\left(-1, \frac{2}{3}\right)$, ingen asymptote.
- $\lim_{x \to \pm\infty} f(x) = 1$, så $y = 1$ er en horisontal asymptote.

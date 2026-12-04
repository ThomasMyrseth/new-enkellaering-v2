---
tittel: Kontinuitet og deriverbarhet
rekkefølge: 2
---
En funksjon er kontinuerlig i $a$ når grafen henger sammen der. Den er deriverbar i $a$ når grafen i tillegg er glatt, uten knekk. For funksjoner med delt forskrift sjekker vi skjøtepunktene.

## Regler
- **Kontinuerlig i** $a$: $$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = f(a)$$
- **Deriverbar i** $a$ (delt forskrift der hver del er deriverbar, og $f$ er kontinuerlig i $a$): $$\lim_{x \to a^-} f'(x) = \lim_{x \to a^+} f'(x)$$
- **Deriverbar gir kontinuerlig**: $$f \text{ deriverbar i } a \;\Rightarrow\; f \text{ kontinuerlig i } a$$

## Nøkkelpunkter
- Hver del av en delt forskrift er som regel kontinuerlig. Sjekk bare skjøtepunktene.
- En knekk, som $|x|$ i $x = 0$, gir en funksjon som er kontinuerlig, men ikke deriverbar.
- Ukjente konstanter: kontinuitet i et skjøtepunkt gir én likning, og deriverbarhet gir én til.
- Kontinuitet handler om punkter i definisjonsmengden. Et punkt som ikke er med i definisjonsmengden, kan ikke være et bruddpunkt.
- Diskontinuerlige funksjoner i praksis: porto etter vekt, trinnvis skatt og strømstøtte med terskelverdier.

## Eksamensoppgaver
### eksamen-3: Kontinuerlig og deriverbar i skjøtepunktet?
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved
$$f(x) = \begin{cases} x^2 + 3x + 1, & x < 0 \\ e^{3x}, & x \geq 0 \end{cases}$$
Avgjør om $f$ er kontinuerlig i $x = 0$.

##### Hint
Sammenlign grenseverdien fra venstre med $f(0)$.

##### Løsning
$$\lim_{x \to 0^-} \left(x^2 + 3x + 1\right) = 1 \qquad f(0) = e^0 = 1$$
Grenseverdiene fra begge sider er lik $f(0) = 1$, så $f$ er kontinuerlig i $x = 0$.

#### b)
Avgjør om $f$ er deriverbar i $x = 0$.

##### Hint
Deriver hver del for seg, og sammenlign verdiene i $x = 0$.

##### Løsning
$$\lim_{x \to 0^-} (2x + 3) = 3 \qquad \lim_{x \to 0^+} 3e^{3x} = 3$$
$f$ er kontinuerlig, og den deriverte er 3 fra begge sider. Altså er $f$ deriverbar i $x = 0$.

### eksamen-4: Finn den midterste delen av en delt forskrift
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 3
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
En funksjon $f$ er kontinuerlig og deriverbar for alle $x \in \mathbb{R}$:
$$f(x) = \begin{cases} 4x + 6, & x \leq -1 \\ p(x), & -1 < x < 1 \\ x^2 - 2x, & x \geq 1 \end{cases}$$
Den midterste delen $p(x)$ er et tredjegradspolynom. Bestem $p(x)$.

##### Hint
Skriv $p(x) = ax^3 + bx^2 + cx + d$. Kontinuitet og deriverbarhet i $x = -1$ og $x = 1$ gir fire likninger.

##### Løsning
Kravene er
$$p(-1) = 4(-1) + 6 = 2 \qquad p'(-1) = 4 \qquad p(1) = 1 - 2 = -1 \qquad p'(1) = 2 \cdot 1 - 2 = 0$$
Med $p(x) = ax^3 + bx^2 + cx + d$ gir CAS
$$a = \frac{7}{4} \qquad b = -1 \qquad c = -\frac{13}{4} \qquad d = \frac{3}{2}$$
$$p(x) = \frac{7}{4}x^3 - x^2 - \frac{13}{4}x + \frac{3}{2}$$

## Øvingsoppgaver
### oving-4: Absoluttverdi i et punkt
- nivå: lett

#### a)
Er $f(x) = |x - 2|$ kontinuerlig i $x = 2$? Er den deriverbar der?

##### Hint
Skriv $f$ med delt forskrift: $2 - x$ for $x < 2$ og $x - 2$ for $x \geq 2$.

##### Løsning
Begge delene går mot $0 = f(2)$, så $f$ er kontinuerlig i $x = 2$. Den deriverte er $-1$ fra venstre og $1$ fra høyre. Grafen har en knekk, så $f$ er ikke deriverbar i $x = 2$.

### oving-5: Bestem konstantene
- nivå: middels

#### a)
Bestem $a$ og $b$ slik at $f$ blir deriverbar for alle $x$:
$$f(x) = \begin{cases} ax + b, & x < 1 \\ x^2 + 1, & x \geq 1 \end{cases}$$

##### Hint
Kontinuitet i $x = 1$ gir én likning, og like deriverte gir en til.

##### Løsning
$$\text{Kontinuitet: } a + b = 1^2 + 1 = 2 \qquad \text{Deriverbarhet: } a = 2 \cdot 1 = 2$$
$$a = 2, \quad b = 0$$

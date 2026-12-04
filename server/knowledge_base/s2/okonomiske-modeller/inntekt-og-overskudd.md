---
tittel: Inntekt, grenseinntekt og overskudd
rekkefølge: 2
---
Inntekten $I(x)$ er pris ganger antall solgte enheter. Overskuddet er inntekt minus kostnad, og det er størst der grenseinntekten er lik grensekostnaden.

## Regler
- **Inntekt** (pris $p(x)$ per enhet): $$I(x) = p(x) \cdot x$$
- **Pris fra inntekt**: $$p(x) = \frac{I(x)}{x}$$
- **Grenseinntekt**: $$I'(x) \approx I(x + 1) - I(x)$$
- **Overskudd**: $$O(x) = I(x) - K(x)$$
- **Størst overskudd** ($O'$ skifter fra positiv til negativ): $$I'(x) = K'(x)$$

## Nøkkelpunkter
- Fast pris $p$ gir $I(x) = px$ og grenseinntekt $I'(x) = p$.
- Grafisk: overskuddet er størst der tangenten til $K$ er parallell med tangenten til $I$.
- Grenseinntekt kan være negativ: da gir én solgt enhet til lavere samlet inntekt, fordi prisen må ned.
- Sjekk at du har et toppunkt, ikke et bunnpunkt, med fortegnslinje for $O'$.

## Eksamensoppgaver
### eksamen-3: Elevbedrift med inntekt og kostnad
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 1
- oppgave: 5
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING

#### a)
En elevbedrift selger $x$ enheter av en vare. Inntekten i kroner er $$I(x) = -\frac{x^2}{4} + 80x$$ Bestem grenseinntekten ved salg av 100 enheter, og gi en praktisk tolkning.

##### Hint
Grenseinntekten er $I'(x)$.

##### Løsning
$$I'(x) = -\frac{x}{2} + 80 \qquad I'(100) = -50 + 80 = 30$$
Når bedriften selger 100 enheter, gir én enhet til omtrent 30 kroner mer i inntekt.

#### b)
Bestem et uttrykk for prisen $p(x)$ kroner per enhet.

##### Hint
Inntekt er pris ganger antall, så $p(x) = \frac{I(x)}{x}$.

##### Løsning
$$p(x) = \frac{-\frac{x^2}{4} + 80x}{x} = -\frac{x}{4} + 80$$

#### c)
Kostnaden i kroner ved produksjon av $x$ enheter er $K(x) = 0{,}5x^2 + 20x + 200$. Bestem det største mulige overskuddet.

##### Hint
Sett opp $O(x) = I(x) - K(x)$ og løs $O'(x) = 0$.

##### Løsning
$$O(x) = -\frac{x^2}{4} + 80x - 0{,}5x^2 - 20x - 200 = -0{,}75x^2 + 60x - 200$$
$$O'(x) = -1{,}5x + 60 = 0 \quad\Rightarrow\quad x = 40$$
$$O(40) = -1200 + 2400 - 200 = 1000$$
Det største overskuddet er 1000 kroner, ved 40 enheter.

## Øvingsoppgaver
### oving-1: Fast pris og største overskudd
- nivå: lett

#### a)
En bedrift har kostnaden $K(x) = 0{,}1x^2 + 30x + 5000$ kroner og selger varen for 90 kroner per enhet. Bestem grensekostnaden ved 100 enheter, og finn hvor mange enheter som gir størst overskudd.

##### Hint
$K'(x) = 0{,}2x + 30$. Med fast pris er grenseinntekten 90.

##### Løsning
$$K'(100) = 0{,}2 \cdot 100 + 30 = 50$$
$$90 = 0{,}2x + 30 \quad\Rightarrow\quad x = 300$$
$$O(300) = 90 \cdot 300 - \left(0{,}1 \cdot 300^2 + 30 \cdot 300 + 5000\right) = 27\,000 - 23\,000 = 4000$$
Grensekostnaden ved 100 enheter er 50 kroner. Overskuddet er størst ved 300 enheter, og er da 4000 kroner.

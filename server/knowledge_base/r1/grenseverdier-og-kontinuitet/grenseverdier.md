---
tittel: Grenseverdier og asymptoter
rekkefølge: 1
---
$\lim_{x \to a} f(x) = L$ betyr at $f(x)$ kommer så nær $L$ vi vil når $x$ kommer nær nok $a$. Funksjonen trenger ikke være definert i $a$.

## Regler
- **Sett inn** ($f$ kontinuerlig i $a$): $$\lim_{x \to a} f(x) = f(a)$$

  Er $f$ kontinuerlig i $a$, har grafen verken hopp eller hull der. Da nærmer $f(x)$ seg funksjonsverdien $f(a)$, og du finner grenseverdien ved å sette inn $x = a$. Polynomer, $e^x$, $\ln x$ og røtter er kontinuerlige der de er definert. En brøk er kontinuerlig der nevneren ikke er 0.

  Eksempel:

  $$\lim_{x \to 2} \left(x^2 + 3x\right) = 4 + 6 = 10 \qquad \lim_{x \to 1} \left(e^{x - 1} + \ln x\right) = 1 + 0 = 1$$

  Vanlig feil: å sette inn uten å sjekke nevneren. Blir nevneren 0, er funksjonen ikke kontinuerlig der, og du må bruke en av de andre reglene.
- **Typen** $\frac{0}{0}$ (faktoriser og forkort): $$\lim_{x \to a} \frac{(x - a)\,g(x)}{(x - a)\,h(x)} = \frac{g(a)}{h(a)}$$

  Er både teller og nevner 0 i $a$, har begge faktoren $x - a$. Det følger av faktorsetningen: er $p(a) = 0$, så er $x - a$ en faktor i $p(x)$. Faktoren kan forkortes bort, fordi $x$ bare kommer nær $a$ og aldri er lik $a$. Etterpå setter du inn.

  Eksempel:

  $$\lim_{x \to 3} \frac{x^2 - 9}{x^2 - 2x - 3} = \lim_{x \to 3} \frac{(x - 3)(x + 3)}{(x - 3)(x + 1)} = \frac{3 + 3}{3 + 1} = \frac{3}{2}$$

  Vanlig feil: å tro at $\frac{0}{0}$ er 0, 1 eller «finnes ikke». Uttrykket sier ingenting før du har omformet det.
- **Kvadratrot** (konjugatsetningen, $x \geq 0$, $a > 0$): $$\frac{\sqrt{x} - \sqrt{a}}{x - a} = \frac{1}{\sqrt{x} + \sqrt{a}}$$

  Konjugatsetningen $(u - v)(u + v) = u^2 - v^2$ med $u = \sqrt{x}$ og $v = \sqrt{a}$ gir $x - a = \left(\sqrt{x} - \sqrt{a}\right)\left(\sqrt{x} + \sqrt{a}\right)$. Da kan $\sqrt{x} - \sqrt{a}$ forkortes bort. Bruk dette når en grenseverdi med kvadratrot gir $\frac{0}{0}$.

  Eksempel:

  $$\lim_{x \to 4} \frac{\sqrt{x} - 2}{x - 4} = \lim_{x \to 4} \frac{1}{\sqrt{x} + 2} = \frac{1}{2 + 2} = \frac{1}{4}$$

  Står roten i et annet uttrykk, som $\sqrt{x + 1} - 1$, ganger du teller og nevner med $\sqrt{x + 1} + 1$. Da forsvinner roten i telleren.

  Vanlig feil: å gange bare telleren med det konjugerte uttrykket. Da endrer du verdien av brøken.
- **Når** $x \to \infty$ (del på høyeste potens av $x$ i nevneren): $$\lim_{x \to \infty} \frac{a_n x^n + \dots}{b_n x^n + \dots} = \frac{a_n}{b_n}$$

  For store $x$ er det leddene med høyest potens som bestemmer. Del hvert ledd i teller og nevner med den høyeste potensen i nevneren. Ledd som $\frac{2}{x}$ og $\frac{1}{x^2}$ går mot 0. Har teller og nevner samme grad, står bare forholdet mellom koeffisientene igjen. Har nevneren høyest grad, går brøken mot 0.

  Eksempel:

  $$\lim_{x \to \infty} \frac{3x^2 + 2x}{6x^2 - 1} = \lim_{x \to \infty} \frac{3 + \frac{2}{x}}{6 - \frac{1}{x^2}} = \frac{3}{6} = \frac{1}{2}$$

  Vanlig feil: å tro at «$\frac{\infty}{\infty}$» er 1. Det er like lite et svar som $\frac{0}{0}$.
- **Eksponentialfunksjoner**: $$\lim_{x \to \infty} e^{-x} = 0 \qquad \lim_{x \to -\infty} e^{x} = 0$$

  $e^x$ vokser over alle grenser når $x \to \infty$. Derfor går $e^{-x} = \frac{1}{e^x}$ mot 0. Når $x \to -\infty$, er $e^x$ det samme som $e^{-x}$ for store positive $x$, og går også mot 0. Grafen har $x$-aksen som horisontal asymptote på den ene siden.

  Eksempel:

  $$\lim_{x \to \infty} \left(5 - 2e^{-x}\right) = 5 - 0 = 5 \qquad \lim_{x \to \infty} \frac{100}{1 + 4e^{-0{,}5x}} = \frac{100}{1 + 0} = 100$$

  Vanlig feil: å tro at $e^{-x}$ blir negativ. Den er alltid positiv, den blir bare liten. Husk også at $\lim_{x \to \infty} e^x$ ikke finnes.

## Nøkkelpunkter
- Sett alltid inn først. Gir det $\frac{0}{0}$, må du omforme. Gir det $\frac{c}{0}$ med $c \neq 0$, finnes ingen grenseverdi.

  Innsetting forteller deg hvilken type du har. Får du et tall, er du ferdig. Får du $\frac{0}{0}$, har teller og nevner en felles faktor som du kan forkorte. Får du $\frac{c}{0}$, er telleren nær $c$ og nevneren nær 0. Da blir brøken vilkårlig stor, og grenseverdien finnes ikke.

  Eksempel: For $x \to 1$ gir $\frac{x^2 - 1}{x - 1}$ typen $\frac{0}{0}$:

  $$\lim_{x \to 1} \frac{(x - 1)(x + 1)}{x - 1} = \lim_{x \to 1} (x + 1) = 2$$

  Men $\frac{x^2 + 1}{x - 1}$ gir $\frac{2}{0}$. Den går mot $\infty$ fra høyre og mot $-\infty$ fra venstre, så grenseverdien finnes ikke.

  Vanlig feil: å svare 0 når nevneren er 0.
- Grenseverdien eksisterer bare når venstre og høyre grenseverdi er like.

  $\lim_{x \to a^-} f(x)$ er venstre grenseverdi, når $x$ nærmer seg $a$ fra mindre verdier. $\lim_{x \to a^+} f(x)$ er høyre grenseverdi. Skal $f(x)$ nærme seg ett tall uansett hvor $x$ kommer fra, må de to være like. Sjekk begge sider for funksjoner med delt forskrift og ved $\frac{c}{0}$.

  Eksempel:

  $$f(x) = \begin{cases} x + 1 & x < 2 \\ 5 - x & x \geq 2 \end{cases}$$

  Fra venstre går $f(x) \to 3$, og fra høyre går $f(x) \to 5 - 2 = 3$. Begge er 3, så $\lim_{x \to 2} f(x) = 3$. Var den andre delen $4 - x$, ville høyre grenseverdi blitt 2, og grenseverdien ville ikke eksistert.

  Vanlig feil: å bare regne ut den ene siden.
- **Vertikal asymptote** $x = a$: $f(x) \to \pm\infty$ når $x \to a$. **Horisontal asymptote** $y = b$: $f(x) \to b$ når $x \to \pm\infty$.

  En asymptote er en linje som grafen nærmer seg mer og mer. En vertikal asymptote er en loddrett linje $x = a$. Der vokser $|f(x)|$ over alle grenser. En horisontal asymptote er en vannrett linje $y = b$ som grafen nærmer seg langt ut til høyre eller venstre.

  Slik gjør du det: for vertikale asymptoter, finn nullpunktene i nevneren og sjekk at telleren ikke er 0 der. For horisontale asymptoter, regn ut grenseverdien når $x \to \pm\infty$.

  Eksempel: $f(x) = \frac{2x + 1}{x - 3}$. Nevneren er 0 for $x = 3$, og telleren er $7 \neq 0$ der. Altså er $x = 3$ en vertikal asymptote. $\lim_{x \to \pm\infty} f(x) = 2$, så $y = 2$ er en horisontal asymptote.

  Vanlig feil: å svare med et tall, «3», i stedet for likningen $x = 3$.
- Et nullpunkt i nevneren gir ikke alltid en vertikal asymptote. Er telleren også null der, kan det være et «hull» i grafen.

  Er både teller og nevner 0 i $a$, kan du forkorte faktoren $x - a$. Blir grenseverdien et endelig tall, er grafen en sammenhengende kurve med ett punkt borte, et hull. Funksjonen er fortsatt ikke definert i $a$.

  Eksempel: $f(x) = \frac{x^2 - 4}{x - 2} = x + 2$ for $x \neq 2$. Grafen er linjen $y = x + 2$ med et hull i $(2, 4)$. Det er ingen asymptote.

  Står faktoren flere ganger i nevneren, kan det likevel bli en asymptote. $\frac{x - 2}{(x - 2)^2} = \frac{1}{x - 2}$ har en vertikal asymptote $x = 2$.

  Vanlig feil: å kalle hvert nullpunkt i nevneren en vertikal asymptote uten å faktorisere først.
- Skriv svaret med ord når grenseverdien ikke finnes, og begrunn det med venstre og høyre grenseverdi.

  På eksamen må du vise hvorfor grenseverdien ikke finnes. Regn ut venstre og høyre grenseverdi, skriv dem opp, og konkluder med en hel setning.

  Eksempel: $\lim_{x \to 0} \frac{|x|}{x}$. For $x > 0$ er $\frac{|x|}{x} = 1$, og for $x < 0$ er den $-1$:

  $$\lim_{x \to 0^-} \frac{|x|}{x} = -1 \qquad \lim_{x \to 0^+} \frac{|x|}{x} = 1$$

  Svar: Grenseverdien eksisterer ikke, fordi venstre og høyre grenseverdi er ulike.

  Ved typen $\frac{c}{0}$ skriver du hva hver side går mot, for eksempel $-\infty$ fra venstre og $\infty$ fra høyre for $\frac{1}{x}$ i $x = 0$.

  Vanlig feil: å skrive «$= \infty$» eller «udefinert» uten begrunnelse. $\infty$ er ikke et tall, og sensor vil se begge sidene.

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
- regel: sett-inn, kvadratrot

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

##### Svar
uttrykk: 1/6

### eksamen-2: Grenseverdier for en eksponentialfunksjon
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING
- regel: eksponentialfunksjoner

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
- regel: typen

#### a)
Bestem $$\lim_{x \to 2} \frac{x^2 - 4}{x - 2}$$

##### Hint
Bruk konjugatsetningen på telleren.

##### Løsning
$$\lim_{x \to 2} \frac{(x - 2)(x + 2)}{x - 2} = \lim_{x \to 2} (x + 2) = 4$$

##### Svar
tall: 4

### oving-2: Grenseverdi når x går mot uendelig
- nivå: middels
- regel: nar

#### a)
Bestem $$\lim_{x \to \infty} \frac{4x^2 - x}{2x^2 + 5}$$

##### Hint
Del teller og nevner med $x^2$.

##### Løsning
$$\lim_{x \to \infty} \frac{4 - \frac{1}{x}}{2 + \frac{5}{x^2}} = \frac{4 - 0}{2 + 0} = 2$$

##### Svar
tall: 2

### oving-3: Asymptote eller hull?
- nivå: vanskelig
- regel: typen, nar

#### a)
Finn alle asymptotene til $$f(x) = \frac{x^2 - 1}{x^2 - x - 2}$$ og forklar hva som skjer med grafen i $x = -1$.

##### Hint
Faktoriser teller og nevner før du ser på nullpunktene i nevneren.

##### Løsning
$$f(x) = \frac{(x - 1)(x + 1)}{(x - 2)(x + 1)} = \frac{x - 1}{x - 2}, \quad x \neq -1$$
- $x = 2$: telleren er $1 \neq 0$ og nevneren er $0$, så $x = 2$ er en vertikal asymptote.
- $x = -1$: faktoren forkortes bort. $f$ er ikke definert der, men $\lim_{x \to -1} f(x) = \frac{-2}{-3} = \frac{2}{3}$. Grafen har et hull i $\left(-1, \frac{2}{3}\right)$, ingen asymptote.
- $\lim_{x \to \pm\infty} f(x) = 1$, så $y = 1$ er en horisontal asymptote.

## Flervalg
### flervalg-1
- regel: sett-inn

Bestem $\lim\limits_{x \to 3} \frac{x + 1}{x - 3}$ dersom den eksisterer.

- [x] Grenseverdien eksisterer ikke.
  Riktig. Telleren går mot 4 og nevneren mot 0. Fra venstre går brøken mot $-\infty$, fra høyre mot $\infty$.
- [ ] $0$
  Du har svart 0 fordi nevneren blir 0. Når telleren går mot $4 \neq 0$, blir brøken tallmessig stor, ikke liten.
- [ ] $\infty$
  Du har bare sett på høyre side. Fra venstre er nevneren negativ, og brøken går mot $-\infty$. Dessuten er $\infty$ ikke et tall.
- [ ] $4$
  Du har bare satt inn i telleren. Nevneren går mot 0, så du kan ikke sette inn $x = 3$.

### flervalg-2
- regel: typen

Bestem $\lim\limits_{x \to 3} \frac{x^2 - 9}{x^2 - 3x}$.

- [x] $2$
  Riktig. $\frac{(x - 3)(x + 3)}{x(x - 3)} = \frac{x + 3}{x}$, som går mot $\frac{6}{3} = 2$.
- [ ] $1$
  Du har tolket $\frac{0}{0}$ som 1. Uttrykket sier ingenting før du har faktorisert og forkortet.
- [ ] $0$
  Du har tolket $\frac{0}{0}$ som 0. Faktoriser og forkort bort $(x - 3)$ først.
- [ ] Grenseverdien eksisterer ikke.
  Nevneren blir 0, men det gjør telleren også. Typen $\frac{0}{0}$ må omformes før du kan konkludere.

### flervalg-3
- regel: kvadratrot

Bestem $\lim\limits_{x \to 4} \frac{\sqrt{x} - 2}{x - 4}$.

- [x] $\frac{1}{4}$
  Riktig. $x - 4 = \left(\sqrt{x} - 2\right)\left(\sqrt{x} + 2\right)$, så brøken er $\frac{1}{\sqrt{x} + 2}$, som går mot $\frac{1}{2 + 2}$.
- [ ] $1$
  Du har ganget bare telleren med $\sqrt{x} + 2$. Da endrer du verdien av brøken. Gang teller og nevner med det samme.
- [ ] $4$
  Du har glemt at $\sqrt{x} + 2$ står i nevneren. Brøken er $\frac{1}{\sqrt{x} + 2}$, ikke $\sqrt{x} + 2$.
- [ ] $0$
  Du har tolket $\frac{0}{0}$ som 0. Bruk konjugatsetningen og forkort først.

### flervalg-4
- regel: nar

Bestem $\lim\limits_{x \to \infty} \frac{6x^2 + x}{3x^3 - 2}$.

- [x] $0$
  Riktig. Del på $x^3$: $\frac{\frac{6}{x} + \frac{1}{x^2}}{3 - \frac{2}{x^3}} \to \frac{0}{3} = 0$. Nevneren har høyest grad.
- [ ] $2$
  Du har delt de ledende koeffisientene, $\frac{6}{3}$. Det gjelder bare når teller og nevner har samme grad. Her har nevneren grad 3.
- [ ] $1$
  Du har tolket «$\frac{\infty}{\infty}$» som 1. Del på høyeste potens av $x$ i nevneren.
- [ ] $\infty$
  Nevneren vokser raskere enn telleren, fordi $x^3$ har høyere grad enn $x^2$. Brøken går derfor mot 0.

### flervalg-5
- regel: eksponentialfunksjoner

Bestem $\lim\limits_{x \to \infty} \left(4 + 2e^{-x}\right)$.

- [x] $4$
  Riktig. $e^{-x} \to 0$ når $x \to \infty$, så uttrykket går mot $4 + 0 = 4$.
- [ ] $6$
  Du har satt $e^{-x} = 1$. Det gjelder bare for $x = 0$. Når $x \to \infty$, går $e^{-x} \to 0$.
- [ ] $-\infty$
  $e^{-x}$ blir aldri negativ. Den er alltid positiv og går mot 0.
- [ ] Grenseverdien eksisterer ikke.
  Du har blandet $e^{-x}$ med $e^{x}$. Det er $e^{x}$ som vokser over alle grenser. $e^{-x} = \frac{1}{e^x} \to 0$.

### flervalg-6
- regel: typen

Hvilke vertikale asymptoter har $f(x) = \frac{x^2 - 4}{x^2 - 2x}$?

- [x] Bare $x = 0$
  Riktig. $f(x) = \frac{(x - 2)(x + 2)}{x(x - 2)} = \frac{x + 2}{x}$ for $x \neq 2$. I $x = 2$ er grenseverdien 2, så grafen har et hull der, ikke en asymptote.
- [ ] $x = 0$ og $x = 2$
  Du har kalt hvert nullpunkt i nevneren en asymptote. Telleren er også 0 i $x = 2$, og faktoren forkortes bort. Der er det et hull.
- [ ] Bare $x = 2$
  $x = 2$ forkortes bort og gir et hull. I $x = 0$ er telleren $-4 \neq 0$, så der er asymptoten.
- [ ] $x = -2$
  $x = -2$ er et nullpunkt i telleren. Der er $f(x) = 0$. Asymptoter kommer fra nullpunkter i nevneren.

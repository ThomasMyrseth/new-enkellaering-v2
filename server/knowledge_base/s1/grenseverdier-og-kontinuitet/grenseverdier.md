---
tittel: Grenseverdier
rekkefølge: 1
---
$\lim_{x \to a} f(x) = L$ betyr at $f(x)$ kommer så nær $L$ vi vil når $x$ er nær nok $a$. Ofte kan vi sette inn $a$ direkte. Gir det $\frac{0}{0}$, må vi faktorisere og forkorte først.

## Regler
- **Sett inn** ($f$ kontinuerlig i $a$): $$\lim_{x \to a} f(x) = f(a)$$

  Er funksjonen kontinuerlig i $a$, finner du grenseverdien ved å sette inn $x = a$. Kontinuerlig betyr at grafen henger sammen uten hopp eller hull der. Da nærmer $f(x)$ seg $f(a)$ når $x$ nærmer seg $a$.

  Polynomer er kontinuerlige overalt. Det samme er eksponentialfunksjoner. En brøk med polynomer er kontinuerlig overalt der nevneren ikke er 0.

  Eksempel: $\lim_{x \to 2} \left(x^2 - 3x + 5\right) = 4 - 6 + 5 = 3$.

  Med en brøk: $\lim_{x \to 1} \frac{x + 3}{x + 1} = \frac{4}{2} = 2$. Nevneren er 2, ikke 0, så innsetting er lov.

  Vanlig feil: å sette inn og stoppe selv om nevneren blir 0. Da er funksjonen ikke kontinuerlig i $a$, og du må se på telleren også. Gir det $\frac{0}{0}$, faktoriserer du. Gir det et tall delt på 0, eksisterer ikke grenseverdien.
- **Typen $\frac{0}{0}$**: $$\lim_{x \to a} \frac{(x - a)\,p(x)}{(x - a)\,q(x)} = \frac{p(a)}{q(a)}$$

  Gir innsetting $\frac{0}{0}$, er både teller og nevner 0 i $x = a$. Da har begge faktoren $x - a$. Den kan du forkorte bort. Grenseverdien er det som blir igjen, med $x = a$ satt inn.

  Hvorfor er det lov å forkorte? Grenseverdien handler om $x$ nær $a$, ikke om $x = a$. For alle slike $x$ er $x - a \neq 0$, så brøken kan forkortes som vanlig.

  Eksempel:

  $$\lim_{x \to 2} \frac{x^2 - 4}{x^2 - 5x + 6} = \lim_{x \to 2} \frac{(x - 2)(x + 2)}{(x - 2)(x - 3)} = \lim_{x \to 2} \frac{x + 2}{x - 3} = \frac{4}{-1} = -4$$

  Vanlig feil: å tro at $\frac{0}{0}$ er 1, er 0, eller betyr at grenseverdien ikke eksisterer. $\frac{0}{0}$ sier ingenting ennå. Det er bare et tegn på at du må faktorisere.
- **Når $x \to \infty$** (del på høyeste potens i nevneren): $$\lim_{x \to \infty} \frac{ax^2 + bx + c}{dx^2 + ex + f} = \frac{a}{d}$$

  Når $x$ blir veldig stor, er det leddene med høyest potens som bestemmer verdien. Del alle ledd i teller og nevner på $x^2$. Da får du

  $$\frac{a + \frac{b}{x} + \frac{c}{x^2}}{d + \frac{e}{x} + \frac{f}{x^2}}$$

  Alle brøkene med $x$ i nevneren går mot 0. Igjen står $\frac{a}{d}$.

  Samme metode virker for andre grader. Del på den høyeste potensen i nevneren. Har telleren lavere grad enn nevneren, går brøken mot 0. Har telleren høyere grad, vokser brøken over alle grenser.

  Eksempel: En bedrift har kostnaden $K(x) = 20x + 5000$ for $x$ enheter. Enhetskostnaden er

  $$\lim_{x \to \infty} \frac{20x + 5000}{x} = \lim_{x \to \infty} \left(20 + \frac{5000}{x}\right) = 20$$

  De faste kostnadene fordeles på stadig flere enheter. Enhetskostnaden nærmer seg derfor 20 kr.

  Vanlig feil: å sette inn $\infty$ og skrive $\frac{\infty}{\infty} = 1$. $\infty$ er ikke et tall du kan regne med.
- **Eksponentialfunksjoner** ($k > 0$): $$\lim_{x \to \infty} e^{-kx} = 0, \qquad \lim_{x \to -\infty} e^{kx} = 0$$

  $e^{-kx}$ er det samme som $\frac{1}{e^{kx}}$. Når $x$ vokser, blir $e^{kx}$ enormt stor. Én delt på et enormt tall er nesten 0. Derfor går $e^{-kx}$ mot 0. På samme måte går $e^{kx}$ mot 0 når $x \to -\infty$, fordi eksponenten da blir et stort negativt tall.

  Bruk dette til å finne langtidsverdien i modeller med en eksponentialfunksjon.

  Eksempel: Salget av en vare er $S(t) = 200 - 150e^{-0{,}3t}$ enheter per uke, der $t$ er uker. Når $t \to \infty$, går $e^{-0{,}3t}$ mot 0, så

  $$\lim_{t \to \infty} S(t) = 200 - 150 \cdot 0 = 200$$

  På lang sikt nærmer salget seg 200 enheter per uke.

  Vanlig feil: å tro at $e^{-kx}$ går mot $-\infty$. Potensen er alltid positiv, og den går mot 0. Pass også på motsatt retning: $e^{kx}$ vokser over alle grenser når $x \to \infty$. Da eksisterer ikke grenseverdien.

## Nøkkelpunkter
- Start alltid med å sette inn. Tall delt på 0 (ikke 0) betyr at grenseverdien ikke eksisterer. Funksjonen går mot $\pm\infty$ fra hver side.

  Innsetting tar noen sekunder og forteller hva du må gjøre videre. Det finnes tre utfall:

  1. Et tall delt på et tall som ikke er 0: da er det svaret.
  2. $\frac{0}{0}$: faktoriser og forkort.
  3. Et tall som ikke er 0, delt på 0: grenseverdien eksisterer ikke.

  Hvorfor eksisterer den ikke i tilfelle 3? Telleren er nær et fast tall, mens nevneren blir svært liten. Da blir brøken svært stor. Fortegnet avhenger av hvilken side du kommer fra.

  Eksempel: $\lim_{x \to 2} \frac{2\left(x^2 - 1\right)}{x - 2}$. Telleren går mot 6, og nevneren mot 0. Med $x = 2{,}01$ blir brøken omtrent 608. Med $x = 1{,}99$ blir den omtrent $-592$. Brøken går mot $+\infty$ fra høyre og mot $-\infty$ fra venstre, så grenseverdien eksisterer ikke.

  Vanlig feil: å skrive at $\frac{6}{0}$ er 0. Det er det motsatte: brøken vokser over alle grenser.
- $\frac{0}{0}$ betyr at $x - a$ er en faktor i både teller og nevner. Faktoriser med kvadratsetningene eller polynomdivisjon.

  Er et polynom 0 i $x = a$, så er $x - a$ en faktor i polynomet. Det er faktorteoremet. Gir innsetting $\frac{0}{0}$, vet du derfor at både teller og nevner har faktoren $x - a$. Du vet altså hva du leter etter.

  Fremgangsmåte for å faktorisere:

  1. Kvadratsetningene, for eksempel $x^2 - 9 = (x - 3)(x + 3)$.
  2. Andregradsuttrykk: finn nullpunktene $x_1$ og $x_2$, og skriv $a(x - x_1)(x - x_2)$.
  3. Tredjegradsuttrykk: polynomdivisjon med $x - a$.

  Eksempel: $\lim_{x \to 1} \frac{x^3 - 1}{x^2 + x - 2}$. Innsetting gir $\frac{0}{0}$. Polynomdivisjon gir $x^3 - 1 = (x - 1)\left(x^2 + x + 1\right)$, og $x^2 + x - 2 = (x - 1)(x + 2)$. Da er

  $$\lim_{x \to 1} \frac{x^2 + x + 1}{x + 2} = \frac{3}{3} = 1$$

  Vanlig feil: å stryke ledd i stedet for faktorer. I $\frac{x^2 - 9}{x - 3}$ kan du ikke stryke $x$ mot $x^2$. Faktoriser først, og forkort hele faktorer.
- Med kvadratrot: bruk $x - 9 = (\sqrt{x} - 3)(\sqrt{x} + 3)$ og forkort.

  Kvadratroten passer ikke inn i vanlig polynomfaktorisering. Men $x = \left(\sqrt{x}\right)^2$ for $x \ge 0$. Da kan du bruke konjugatsetningen $(u - v)(u + v) = u^2 - v^2$ med $u = \sqrt{x}$:

  $$(\sqrt{x} - 3)(\sqrt{x} + 3) = x - 9$$

  Fremgangsmåte: se etter et ledd som $x - 9$ eller $x - 4$. Skriv det som et produkt der den ene faktoren er lik uttrykket med rot. Forkort, og sett inn.

  Eksempel: $\lim_{x \to 4} \frac{x - 4}{\sqrt{x} - 2}$. Innsetting gir $\frac{0}{0}$. Skriv $x - 4 = (\sqrt{x} - 2)(\sqrt{x} + 2)$:

  $$\lim_{x \to 4} \frac{(\sqrt{x} - 2)(\sqrt{x} + 2)}{\sqrt{x} - 2} = \lim_{x \to 4} \left(\sqrt{x} + 2\right) = 4$$

  Vanlig feil: å skrive $\sqrt{x - 9} = \sqrt{x} - 3$. Roten kan ikke deles opp over en differanse.
- Skriv «grenseverdien eksisterer ikke» med en begrunnelse, ikke bare $\infty$.

  En grenseverdi eksisterer bare når $f(x)$ nærmer seg ett bestemt tall. $\infty$ er ikke et tall. Når uttrykket vokser over alle grenser, er svaret derfor at grenseverdien ikke eksisterer. Begrunnelsen viser at du har forstått hvorfor.

  Fremgangsmåte: vis hva telleren og nevneren går mot. Forklar så med ord hva som skjer med brøken. Avslutt med setningen «grenseverdien eksisterer ikke».

  Eksempel: $\lim_{x \to 1} \frac{x + 2}{x - 1}$. Skriv slik: «Telleren går mot 3 og nevneren mot 0. Brøken vokser over alle grenser, mot $+\infty$ fra høyre og $-\infty$ fra venstre. Grenseverdien eksisterer ikke.»

  Det samme gjelder når $x \to \infty$. $\lim_{x \to \infty} e^{2x}$ eksisterer ikke, fordi $e^{2x}$ vokser over alle grenser.

  Vanlig feil: å skrive bare $= \infty$ eller $= \frac{3}{0}$. Det er ikke et fullstendig svar.
- Grenseverdier når $x \to \pm\infty$ gir horisontale asymptoter og langtidsverdier i modeller.

  Hvis $\lim_{x \to \infty} f(x) = L$, nærmer grafen seg den vannrette linjen $y = L$ når $x$ blir stor. Linjen er en horisontal asymptote. I en modell er $L$ langtidsverdien: verdien størrelsen stabiliserer seg på over tid.

  Fremgangsmåte: regn ut grenseverdien med reglene over. Tolk svaret i sammenhengen, med riktig enhet.

  Eksempel: Ukesalget av en ny vare er $S(t) = \frac{800t}{t + 4}$ enheter, der $t$ er uker. Del teller og nevner på $t$:

  $$\lim_{t \to \infty} \frac{800}{1 + \frac{4}{t}} = \frac{800}{1 + 0} = 800$$

  Grafen har den horisontale asymptoten $y = 800$. Salget nærmer seg 800 enheter per uke, men når aldri helt opp.

  Vanlig feil: å gi bare tallet uten tolkning. Når oppgaven har en sammenheng, skal svaret si hva tallet betyr.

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
- regel: sett-inn, typen-frac-0-0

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

##### Svar
uttrykk: 1/6

### eksamen-2: Faktoriser tredjegradsuttrykk
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING
- regel: typen-frac-0-0

#### a)
Bestem grenseverdien $$\lim_{x \to 3} \frac{x^3 - 27}{x^2 - 9}$$

##### Hint
Innsetting gir $\frac{0}{0}$. Del $x^3 - 27$ på $x - 3$.

##### Løsning
$$x^3 - 27 = (x - 3)(x^2 + 3x + 9), \qquad x^2 - 9 = (x - 3)(x + 3)$$
$$\lim_{x \to 3} \frac{x^2 + 3x + 9}{x + 3} = \frac{27}{6} = \frac{9}{2}$$

##### Svar
tall: 4,5

### eksamen-3: Grenseverdi når x går mot uendelig
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING
- regel: nar-x-to-infty

#### a)
Finn grenseverdien hvis den eksisterer: $$\lim_{x \to \infty} \frac{3x^2 - 2x + 5}{6x^2 + x}$$

##### Hint
Del teller og nevner på $x^2$.

##### Løsning
$$\frac{3 - \frac{2}{x} + \frac{5}{x^2}}{6 + \frac{1}{x}} \;\to\; \frac{3}{6} = \frac{1}{2}$$

##### Svar
tall: 0,5

### eksamen-4: Grenseverdier for en eksponentialfunksjon
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING
- regel: eksponentialfunksjoner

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
- regel: sett-inn

#### a)
Bestem $\lim_{x \to 1} \left(x^2 + 3x\right)$.

##### Hint
Funksjonen er et polynom. Sett inn $x = 1$.

##### Løsning
$$\lim_{x \to 1} \left(x^2 + 3x\right) = 1 + 3 = 4$$

##### Svar
tall: 4

### oving-2: Faktoriser og forkort
- nivå: middels
- regel: typen-frac-0-0

#### a)
Bestem $$\lim_{x \to -2} \frac{x^2 + 5x + 6}{x + 2}$$

##### Hint
Faktoriser telleren. Én faktor er $x + 2$.

##### Løsning
$$\frac{(x + 2)(x + 3)}{x + 2} = x + 3 \;\to\; 1$$

##### Svar
tall: 1

### oving-3: Langtidsverdi i en modell
- nivå: vanskelig
- regel: nar-x-to-infty, eksponentialfunksjoner

#### a)
Antall brukere av en tjeneste (i tusen) er $N(t) = \frac{5 \cdot 2^t}{2^t + 3}$ etter $t$ måneder. Bestem $\lim_{t \to \infty} N(t)$, og tolk svaret.

##### Hint
Del teller og nevner på $2^t$.

##### Løsning
$$N(t) = \frac{5}{1 + \frac{3}{2^t}} \;\to\; \frac{5}{1 + 0} = 5$$
På lang sikt nærmer antallet brukere seg 5000. Det er et tak modellen aldri går over.

##### Svar
tall: 5

## Flervalg
### flervalg-1
- regel: sett-inn

Bestem $\lim_{x \to -1} \left(x^2 + 4x\right)$.

- [x] $-3$
  Riktig. Polynomet er kontinuerlig, så du setter inn: $(-1)^2 + 4 \cdot (-1) = 1 - 4 = -3$.
- [ ] $-5$
  Du har regnet $(-1)^2 = -1$. Med parentes blir kvadratet positivt: $(-1)^2 = 1$.
- [ ] $5$
  Du har mistet fortegnet i $4x$. Med $x = -1$ er $4x = -4$.
- [ ] Grenseverdien eksisterer ikke.
  Et polynom er kontinuerlig overalt, også for negative $x$. Sett inn $x = -1$.

### flervalg-2
- regel: sett-inn

Bestem $\lim_{x \to 1} \frac{x + 5}{x - 1}$ dersom den eksisterer.

- [x] Grenseverdien eksisterer ikke.
  Riktig. Telleren går mot 6 og nevneren mot 0. Brøken går mot $+\infty$ fra høyre og mot $-\infty$ fra venstre.
- [ ] $0$
  Du har regnet $\frac{6}{0} = 0$. Det er det motsatte: når nevneren går mot 0 og telleren ikke gjør det, vokser brøken over alle grenser.
- [ ] $6$
  Du har sett bort fra nevneren. Den går mot 0, så du kan ikke bare sette inn i telleren.
- [ ] $-5$
  Du har strøket $x$ mot $x$. Det er ledd, ikke faktorer, og ledd kan ikke strykes i en brøk.

### flervalg-3
- regel: typen-frac-0-0

Bestem $\lim_{x \to 3} \frac{x^2 - 9}{x - 3}$.

- [x] $6$
  Riktig. $\frac{(x - 3)(x + 3)}{x - 3} = x + 3$, som går mot $3 + 3 = 6$.
- [ ] $1$
  $\frac{0}{0}$ er ikke 1. Det er et tegn på at du må faktorisere og forkorte før du setter inn.
- [ ] $0$
  Telleren går mot 0, men det gjør nevneren også. $\frac{0}{0}$ sier ingenting ennå. Faktoriser telleren.
- [ ] Grenseverdien eksisterer ikke.
  $\frac{0}{0}$ betyr ikke at grenseverdien mangler. Faktoriser: $x^2 - 9 = (x - 3)(x + 3)$, og forkort.

### flervalg-4
- regel: typen-frac-0-0

Bestem $\lim_{x \to 2} \frac{x^2 - x - 2}{x^2 - 4}$.

- [x] $\frac{3}{4}$
  Riktig. $\frac{(x - 2)(x + 1)}{(x - 2)(x + 2)} = \frac{x + 1}{x + 2}$, som går mot $\frac{3}{4}$.
- [ ] $\frac{1}{4}$
  Faktoriseringen av telleren er feil. $(x - 2)(x - 1) = x^2 - 3x + 2$. Riktig er $x^2 - x - 2 = (x - 2)(x + 1)$.
- [ ] $1$
  Du har strøket $x^2$ mot $x^2$. Det er ledd, ikke faktorer. Faktoriser teller og nevner først, og forkort hele faktorer.
- [ ] Grenseverdien eksisterer ikke.
  Innsetting gir $\frac{0}{0}$, som betyr at $x - 2$ er en faktor oppe og nede. Faktoriser og forkort.

### flervalg-5
- regel: nar-x-to-infty

Bestem $\lim_{x \to \infty} \frac{4x^2 + x}{2x^2 - 3}$.

- [x] $2$
  Riktig. Del på $x^2$: $\frac{4 + \frac{1}{x}}{2 - \frac{3}{x^2}} \to \frac{4}{2} = 2$.
- [ ] $1$
  Du har skrevet $\frac{\infty}{\infty} = 1$. $\infty$ er ikke et tall. Del teller og nevner på $x^2$.
- [ ] $4$
  Du har glemt koeffisienten i nevneren. Forholdet mellom de ledende koeffisientene er $\frac{4}{2}$.
- [ ] Grenseverdien eksisterer ikke.
  Både teller og nevner vokser, men like fort. Del på $x^2$, så ser du at brøken går mot $\frac{4}{2}$.

### flervalg-6
- regel: nar-x-to-infty

Bestem $\lim_{x \to \infty} \frac{3x + 1}{x^2 + 2}$.

- [x] $0$
  Riktig. Del på $x^2$: $\frac{\frac{3}{x} + \frac{1}{x^2}}{1 + \frac{2}{x^2}} \to \frac{0}{1} = 0$. Nevneren vokser raskest.
- [ ] $3$
  Du har delt de første koeffisientene, men potensene er ulike. Del på høyeste potens i nevneren, $x^2$.
- [ ] $\frac{1}{2}$
  Du har satt inn $x = 0$. Når $x \to \infty$, er det leddene med høyest potens som bestemmer.
- [ ] Grenseverdien eksisterer ikke.
  Telleren vokser, men nevneren vokser raskere. Brøken går derfor mot 0.

### flervalg-7
- regel: eksponentialfunksjoner

Bestem $\lim_{x \to \infty} \left(4 + 2e^{-3x}\right)$.

- [x] $4$
  Riktig. $e^{-3x} \to 0$ når $x \to \infty$, så uttrykket går mot $4 + 0 = 4$.
- [ ] $6$
  Du har brukt $e^{-3x} \to 1$. Det gjelder bare når $x \to 0$. Når $x \to \infty$, går $e^{-3x}$ mot 0.
- [ ] Grenseverdien eksisterer ikke, uttrykket går mot $-\infty$.
  $e^{-3x}$ er alltid positiv. Den går mot 0, ikke mot $-\infty$.
- [ ] Grenseverdien eksisterer ikke, uttrykket vokser over alle grenser.
  Du har oversett minuset i eksponenten. $e^{3x}$ vokser, men $e^{-3x} = \frac{1}{e^{3x}}$ går mot 0.

### flervalg-8
- regel: eksponentialfunksjoner

Bestem $\lim_{x \to -\infty} \frac{6}{2 + e^x}$.

- [x] $3$
  Riktig. $e^x \to 0$ når $x \to -\infty$, så brøken går mot $\frac{6}{2 + 0} = 3$.
- [ ] $2$
  Du har brukt $e^x \to 1$. Når $x \to -\infty$, går $e^x$ mot 0.
- [ ] $0$
  Det er grenseverdien når $x \to \infty$. Her går $x$ mot $-\infty$, og da går $e^x$ mot 0.
- [ ] Grenseverdien eksisterer ikke.
  Nevneren går mot $2 + 0 = 2$, ikke mot 0. Brøken har derfor en grenseverdi.

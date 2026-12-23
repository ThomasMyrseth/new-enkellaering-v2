---
tittel: Funksjonsdrøfting
rekkefølge: 2
---
Fortegnet til $f'$ forteller hvor grafen stiger og synker, og fortegnet til $f''$ forteller hvor grafen krummer opp eller ned. Topp- og bunnpunkter finner vi der $f'$ skifter fortegn, og vendepunkter der $f''$ skifter fortegn.

## Regler
- **Monotoni**: $$f'(x) > 0 \Rightarrow f \text{ stiger}, \qquad f'(x) < 0 \Rightarrow f \text{ synker}$$

  $f'(x)$ er stigningstallet til tangenten i punktet $x$. Er det positivt, går grafen oppover når du leser fra venstre mot høyre. Er det negativt, går grafen nedover. Monotoniegenskapene sier altså hvor $f$ stiger og hvor $f$ synker.

  Slik gjør du det: deriver, faktoriser $f'(x)$ og lag en fortegnslinje. Oppgi svaret med intervaller.

  Eksempel: $f(x) = x^3 - 3x$ gir

  $$f'(x) = 3x^2 - 3 = 3(x + 1)(x - 1)$$

  Fortegnslinja viser at $f'$ er positiv for $x < -1$ og $x > 1$, og negativ mellom. Altså stiger $f$ i $\langle \leftarrow, -1]$ og $[1, \rightarrow\rangle$, og synker i $[-1, 1]$.

  I økonomi betyr $O'(x) > 0$ at overskuddet øker når produksjonen øker litt.

  Vanlig feil: å se på fortegnet til $f(x)$ i stedet for $f'(x)$. En funksjon kan være negativ og likevel stige.
- **Topp- eller bunnpunkt** ($f'$ skifter fortegn i $x_0$): $$f'(x_0) = 0$$

  I et toppunkt eller bunnpunkt er tangenten vannrett, så $f'(x_0) = 0$. Men det holder ikke: $f'$ må også skifte fortegn. Går $f'$ fra $+$ til $-$, er det et toppunkt. Går $f'$ fra $-$ til $+$, er det et bunnpunkt.

  Hvorfor: rett før et toppunkt stiger grafen, og rett etter synker den. Da må stigningstallet gå fra positivt til negativt og passere $0$ på veien.

  Eksempel: for $f(x) = x^3 - 3x$ er $f'(x) = 3(x + 1)(x - 1)$. I $x = -1$ går $f'$ fra $+$ til $-$, så $(-1, f(-1)) = (-1, 2)$ er et toppunkt. I $x = 1$ går $f'$ fra $-$ til $+$, så $(1, -2)$ er et bunnpunkt.

  Har funksjonen et lukket definisjonsområde, må du også sjekke endepunktene. Den største verdien kan ligge i et endepunkt.

  Vanlig feil: å kalle alle nullpunkter for $f'$ topp- eller bunnpunkter. $f(x) = x^3$ har $f'(0) = 0$, men stiger på begge sider. Det er et terrassepunkt.
- **Vendepunkt** ($f''$ skifter fortegn i $x_0$): $$f''(x_0) = 0$$

  Et vendepunkt er der grafen bytter krumning, fra hul side opp til hul side ned eller omvendt. Der er $f''(x_0) = 0$, og $f''$ skifter fortegn.

  Hvorfor: $f''$ er den deriverte av $f'$. Skifter $f''$ fortegn, har $f'$ et toppunkt eller bunnpunkt. Stigningen er da størst eller minst i vendepunktet.

  Slik gjør du det: finn $f''(x)$, løs $f''(x) = 0$, lag fortegnslinje for $f''$ og regn ut $f(x_0)$.

  Eksempel: $f(x) = x^3 - 3x$ har $f''(x) = 6x$. Den er negativ for $x < 0$ og positiv for $x > 0$. Vendepunktet er $(0, 0)$. Der er stigningen $f'(0) = -3$, den minste stigningen grafen har.

  Vanlig feil: å godta $f''(x_0) = 0$ uten å sjekke fortegnsskiftet. $f(x) = x^4$ har $f''(0) = 0$, men $f''(x) = 12x^2$ er aldri negativ. Grafen har derfor ikke vendepunkt i $x = 0$.
- **Krumning**: $$f''(x) > 0 \Rightarrow \text{hul side opp}, \qquad f''(x) < 0 \Rightarrow \text{hul side ned}$$

  $f''$ forteller hvordan stigningen endrer seg. Er $f''(x) > 0$, øker stigningen, og grafen bøyer seg oppover som en skål. Den har hul side opp. Er $f''(x) < 0$, avtar stigningen, og grafen har hul side ned.

  Bruk krumningen til å beskrive grafen og til å tolke modeller. I økonomi betyr $K''(x) > 0$ at grensekostnaden øker. Hver ekstra enhet koster da litt mer enn den forrige.

  Eksempel: $K(x) = 0{,}01x^2 + 20x + 5000$ har $K'(x) = 0{,}02x + 20$ og $K''(x) = 0{,}02 > 0$. Grafen har hul side opp overalt. Grensekostnaden er $22$ ved $x = 100$ og $24$ ved $x = 200$.

  For $f(x) = x^3 - 3x$ er $f''(x) = 6x$. Grafen har hul side ned i $\langle \leftarrow, 0]$ og hul side opp i $[0, \rightarrow\rangle$.

  Vanlig feil: å blande krumning med stigning. $e^{-x}$ synker hele tiden, men har likevel hul side opp fordi $\left(e^{-x}\right)'' = e^{-x} > 0$.

## Nøkkelpunkter
- $f'(x_0) = 0$ er ikke nok. Lag fortegnslinje og sjekk at $f'$ faktisk skifter fortegn.

  At $f'(x_0) = 0$ betyr bare at tangenten er vannrett. Punktet kan være et toppunkt, et bunnpunkt eller et terrassepunkt. Bare fortegnslinja avgjør hva det er.

  Slik gjør du det:

  1. Deriver og faktoriser $f'(x)$.
  2. Lag én linje for hver faktor og én linje for $f'$.
  3. Les av om $f'$ skifter fortegn i hvert nullpunkt.

  Eksempel: $f(x) = x^4 - 4x^3$ gir

  $$f'(x) = 4x^3 - 12x^2 = 4x^2(x - 3)$$

  Faktoren $4x^2$ er aldri negativ. Fortegnet bestemmes derfor av $x - 3$. $f'$ er negativ på begge sider av $x = 0$, så $x = 0$ er et terrassepunkt. I $x = 3$ går $f'$ fra $-$ til $+$. Det gir bunnpunktet $(3, -27)$.

  Vanlig feil: å konkludere med toppunkt eller bunnpunkt rett fra $f'(x) = 0$, uten fortegnslinje.
- $e^{kx}$ er alltid positiv, så fortegnet til $\left(2 - x\right)e^{-x}$ bestemmes av $2 - x$.

  En potens av $e$ er alltid positiv, uansett hva som står i eksponenten. $e^{-x}$ er for eksempel $\frac{1}{e^x}$, og det er et positivt tall. Derfor kan en slik faktor aldri bli null og aldri skifte fortegn.

  Slik gjør du det: faktoriser den deriverte slik at $e$-faktoren står for seg. Da trenger du bare fortegnslinjer for de andre faktorene. Likningen $e^{-x} = 0$ har ingen løsning.

  Eksempel: $f(x) = (x - 1)e^{-x}$ har

  $$f'(x) = e^{-x} - (x - 1)e^{-x} = (2 - x)e^{-x}$$

  $f'$ er positiv for $x < 2$ og negativ for $x > 2$, akkurat som $2 - x$. Toppunktet er $\left(2, e^{-2}\right) \approx (2;\ 0{,}14)$.

  Vanlig feil: å tro at $e^{-x}$ er negativ på grunn av minustegnet. Minustegnet står i eksponenten og gjør bare tallet mindre enn $1$ når $x > 0$.
- I et vendepunkt er vekstfarten størst eller minst. Det brukes mye i vekstmodeller.

  Vekstfarten er $f'$. Der $f''$ skifter fortegn, har $f'$ et toppunkt eller bunnpunkt. Derfor er vendepunktet stedet der funksjonen vokser raskest eller langsomst.

  Slik gjør du det: finn vendepunktet med $f''(x) = 0$ og fortegnslinje. Regn så ut $f'$ i vendepunktet for å finne den største eller minste vekstfarten.

  Eksempel: antall brukere av en app er $N(t) = -t^3 + 12t^2$ tusen etter $t$ måneder, $0 \le t \le 8$. Da er

  $$N'(t) = -3t^2 + 24t \qquad N''(t) = -6t + 24$$

  $N''$ skifter fra $+$ til $-$ i $t = 4$. Brukertallet vokser raskest etter 4 måneder, med $N'(4) = 48$ tusen brukere per måned.

  I logistisk vekst ligger vendepunktet der modellen er halvveis til bæreevnen. Der er veksten størst.

  Vanlig feil: å svare med funksjonsverdien $N(4) = 128$ når oppgaven spør etter den største vekstfarten. Vekstfarten er $N'(4)$.
- Oppgi både $x$-verdien og funksjonsverdien når oppgaven spør etter et punkt.

  Et punkt på grafen har to koordinater, $\left(x, f(x)\right)$. Spør oppgaven etter et toppunkt, bunnpunkt eller vendepunkt, er ikke $x$-verdien alene et fullstendig svar.

  Slik gjør du det:

  1. Finn $x_0$ fra $f'(x) = 0$ eller $f''(x) = 0$ og fortegnslinja.
  2. Sett $x_0$ inn i den opprinnelige funksjonen $f$.
  3. Skriv svaret som et punkt: $\left(x_0, f(x_0)\right)$.

  Eksempel: $f(x) = x\,e^{-\frac{x}{2}}$ har toppunkt for $x = 2$. Da er $f(2) = 2e^{-1} = \frac{2}{e} \approx 0{,}74$. Toppunktet er $\left(2, \frac{2}{e}\right)$.

  Les spørsmålet nøye. «Toppunkt» er et punkt, men «største verdi» er bare $y$-verdien, her $\frac{2}{e}$.

  Vanlig feil: å sette $x_0$ inn i $f'$ i stedet for $f$. Da får du $0$, som ikke er funksjonsverdien.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Toppunkt og vendepunkt
- nivå: vanskelig
- regel: topp-eller-bunnpunkt, vendepunkt, monotoni

#### a)
Funksjonen $f$ er gitt ved $f(x) = x\,e^{-\frac{x}{2}}$, $x \geq 0$. Bestem toppunktet på grafen.

##### Hint
Bruk produktregelen og faktoriser ut $e^{-\frac{x}{2}}$. Fortegnet bestemmes av den andre faktoren.

##### Løsning
$$f'(x) = e^{-\frac{x}{2}} + x \cdot \left(-\frac{1}{2}\right)e^{-\frac{x}{2}} = \left(1 - \frac{x}{2}\right)e^{-\frac{x}{2}}$$
$f'(x) > 0$ for $x < 2$ og $f'(x) < 0$ for $x > 2$. Toppunktet er
$$\left(2, f(2)\right) = \left(2, \frac{2}{e}\right) \approx (2;\ 0{,}74)$$

##### Svar
[x] tall: 2
[y] uttrykk: 2/e

#### b)
Bestem vendepunktet på grafen.

##### Hint
Deriver $f'(x) = \left(1 - \frac{x}{2}\right)e^{-\frac{x}{2}}$ én gang til med produktregelen.

##### Løsning
$$f''(x) = -\frac{1}{2}e^{-\frac{x}{2}} + \left(1 - \frac{x}{2}\right)\left(-\frac{1}{2}\right)e^{-\frac{x}{2}} = \left(\frac{x}{4} - 1\right)e^{-\frac{x}{2}}$$
$f''$ skifter fortegn i $x = 4$. Vendepunktet er
$$\left(4, \frac{4}{e^2}\right) \approx (4;\ 0{,}54)$$

##### Svar
[x] tall: 4
[y] uttrykk: 4/e^2

## Flervalg
### flervalg-1
- regel: monotoni

Funksjonen $f(x) = x^3 - 12x$ har $f'(x) = 3(x + 2)(x - 2)$. Hvor synker $f$?

- [x] I $[-2, 2]$
  Riktig. Fortegnslinja viser at $f'(x) < 0$ mellom nullpunktene $-2$ og $2$, så $f$ synker der.
- [ ] I $\langle \leftarrow, -2]$ og $[2, \rightarrow\rangle$
  Der er $f'(x) > 0$, så der stiger $f$. Du har byttet om fortegnene på fortegnslinja.
- [ ] I $\langle \leftarrow, 0]$
  Der er $f''(x) = 6x$ negativ, så grafen har hul side ned. Det sier noe om krumningen, ikke om hvor $f$ synker.
- [ ] I $\left[-2\sqrt{3}, 2\sqrt{3}\right]$
  Du har brukt nullpunktene til $f$, ikke til $f'$. Løs $3x^2 - 12 = 0$, som gir $x^2 = 4$ og $x = \pm 2$.

### flervalg-2
- regel: topp-eller-bunnpunkt

Funksjonen $f(x) = x^3 - 3x^2$ har $f'(x) = 3x(x - 2)$. Hva er toppunktet på grafen?

- [x] $(0, 0)$
  Riktig. $f'$ går fra $+$ til $-$ i $x = 0$, og $f(0) = 0$.
- [ ] $(2, -4)$
  I $x = 2$ går $f'$ fra $-$ til $+$. Det er et bunnpunkt. Et toppunkt har $f'$ fra $+$ til $-$.
- [ ] $(1, -2)$
  Det er vendepunktet, der $f''(x) = 6x - 6 = 0$. Toppunktet finner du der $f'$ skifter fra $+$ til $-$.
- [ ] $(2, 0)$
  Du har satt $x = 2$ inn i $f'$ og fått $0$. Funksjonsverdien finner du i $f$, og $x = 2$ gir et bunnpunkt.

### flervalg-3
- regel: topp-eller-bunnpunkt

En funksjon har $f'(x) = (x - 1)^2(x + 2)$. Hva kan du si om punktet på grafen der $x = 1$?

- [x] Det er verken et toppunkt eller et bunnpunkt.
  Riktig. $(x - 1)^2 \geq 0$, så $f'$ har samme fortegn som $x + 2$. Det er positivt på begge sider av $x = 1$. $f'$ skifter ikke fortegn, så punktet er et terrassepunkt.
- [ ] Det er et toppunkt, fordi $f'(1) = 0$.
  $f'(x_0) = 0$ er ikke nok. Et toppunkt krever at $f'$ går fra $+$ til $-$, men her er $f'$ positiv på begge sider.
- [ ] Det er et bunnpunkt.
  $f'$ går ikke fra $-$ til $+$ i $x = 1$. Bunnpunktet ligger i $x = -2$, der $f'$ skifter fra $-$ til $+$.
- [ ] Det kan ikke avgjøres uten å regne ut $f(1)$.
  Funksjonsverdien sier hvor punktet ligger, ikke hva slags punkt det er. Det avgjør fortegnslinja til $f'$.

### flervalg-4
- regel: vendepunkt

Funksjonen $f(x) = x^3 - 6x^2 + 5$ har $f''(x) = 6x - 12$. Hva er vendepunktet på grafen?

- [x] $(2, -11)$
  Riktig. $f''$ skifter fortegn i $x = 2$, og $f(2) = 8 - 24 + 5 = -11$.
- [ ] $(0, 5)$
  Det er toppunktet, der $f'(x) = 3x(x - 4)$ skifter fra $+$ til $-$. Vendepunktet finner du med $f''(x) = 0$.
- [ ] $(4, -27)$
  Det er bunnpunktet, der $f'$ skifter fra $-$ til $+$. Vendepunktet finner du med $f''(x) = 0$.
- [ ] $(2, 0)$
  Du har satt $x = 2$ inn i $f''$. Funksjonsverdien finner du i $f$: $f(2) = -11$.

### flervalg-5
- regel: vendepunkt

Har grafen til $f(x) = x^4$ et vendepunkt i $x = 0$?

- [x] Nei, fordi $f''(x) = 12x^2$ ikke skifter fortegn.
  Riktig. $f''(0) = 0$, men $12x^2 \geq 0$ på begge sider. Grafen har hul side opp hele tiden.
- [ ] Ja, fordi $f''(0) = 0$.
  $f''(x_0) = 0$ er ikke nok. $f''$ må også skifte fortegn, og det gjør ikke $12x^2$.
- [ ] Ja, fordi $f'(0) = 0$.
  $f'(0) = 0$ betyr at tangenten er vannrett. Vendepunkt handler om at krumningen skifter, altså fortegnet til $f''$.
- [ ] Nei, fordi $x = 0$ er et toppunkt.
  $f'(x) = 4x^3$ går fra $-$ til $+$ i $x = 0$, så det er et bunnpunkt. Svaret «nei» er riktig, men grunnen er at $f''$ ikke skifter fortegn.

### flervalg-6
- regel: krumning

Funksjonen $f(x) = x^3 - 3x^2$ har $f''(x) = 6x - 6$. Hvor har grafen hul side opp?

- [x] I $[1, \rightarrow\rangle$
  Riktig. $f''(x) = 6x - 6 > 0$ når $x > 1$.
- [ ] I $\langle \leftarrow, 1]$
  Der er $f''(x) < 0$, så der har grafen hul side ned. Du har byttet om fortegnene.
- [ ] I $\langle \leftarrow, 0]$ og $[2, \rightarrow\rangle$
  Der er $f'(x) > 0$, så der stiger grafen. Krumningen avgjøres av fortegnet til $f''$, ikke $f'$.
- [ ] I $[3, \rightarrow\rangle$
  Der er $f(x) = x^2(x - 3) > 0$. Krumningen avgjøres av fortegnet til $f''$, ikke $f$.

### flervalg-7
- regel: krumning, monotoni

Hvilket utsagn stemmer om grafen til $f(x) = e^{-x}$?

- [x] Den synker og har hul side opp.
  Riktig. $f'(x) = -e^{-x} < 0$, så $f$ synker. $f''(x) = e^{-x} > 0$, så grafen har hul side opp.
- [ ] Den synker og har hul side ned.
  At grafen synker, sier ingenting om krumningen. $f''(x) = e^{-x} > 0$, så grafen har hul side opp.
- [ ] Den stiger og har hul side opp.
  $e^{-x}$ er positiv, men det er fortegnet til $f'(x) = -e^{-x}$ som avgjør. Det er negativt, så $f$ synker.
- [ ] Den stiger og har hul side ned.
  Begge deler er feil. $f'(x) = -e^{-x} < 0$ gir at $f$ synker, og $f''(x) = e^{-x} > 0$ gir hul side opp.

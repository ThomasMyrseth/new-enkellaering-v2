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

#### a)
Funksjonen $f$ er gitt ved $f(x) = x\,e^{-\frac{x}{2}}$, $x \geq 0$. Bestem toppunktet på grafen.

##### Hint
Bruk produktregelen og faktoriser ut $e^{-\frac{x}{2}}$. Fortegnet bestemmes av den andre faktoren.

##### Løsning
$$f'(x) = e^{-\frac{x}{2}} + x \cdot \left(-\frac{1}{2}\right)e^{-\frac{x}{2}} = \left(1 - \frac{x}{2}\right)e^{-\frac{x}{2}}$$
$f'(x) > 0$ for $x < 2$ og $f'(x) < 0$ for $x > 2$. Toppunktet er
$$\left(2, f(2)\right) = \left(2, \frac{2}{e}\right) \approx (2;\ 0{,}74)$$

#### b)
Bestem vendepunktet på grafen.

##### Hint
Deriver $f'(x) = \left(1 - \frac{x}{2}\right)e^{-\frac{x}{2}}$ én gang til med produktregelen.

##### Løsning
$$f''(x) = -\frac{1}{2}e^{-\frac{x}{2}} + \left(1 - \frac{x}{2}\right)\left(-\frac{1}{2}\right)e^{-\frac{x}{2}} = \left(\frac{x}{4} - 1\right)e^{-\frac{x}{2}}$$
$f''$ skifter fortegn i $x = 4$. Vendepunktet er
$$\left(4, \frac{4}{e^2}\right) \approx (4;\ 0{,}54)$$

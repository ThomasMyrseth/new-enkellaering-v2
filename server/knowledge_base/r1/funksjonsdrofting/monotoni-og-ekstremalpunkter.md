---
tittel: Monotoni og ekstremalpunkter
rekkefølge: 1
---
Fortegnet til $f'(x)$ forteller om grafen stiger eller synker. Der $f'$ skifter fortegn, har grafen et topp- eller bunnpunkt.

## Regler
- **Monotoni**: $$f'(x) > 0 \Rightarrow f \text{ vokser} \qquad f'(x) < 0 \Rightarrow f \text{ avtar}$$

  $f'(x)$ er stigningstallet til tangenten i $x$. Er det positivt, peker tangenten oppover, og grafen stiger når du går mot høyre. Er det negativt, synker grafen. Monotoni betyr hvor funksjonen vokser og hvor den avtar.

  Bruk en fortegnslinje for $f'$ når oppgaven spør hvor $f$ vokser eller avtar.

  Eksempel: $f(x) = x^3 - 3x$ gir $f'(x) = 3x^2 - 3 = 3(x + 1)(x - 1)$. Fortegnet er $+$ for $x < -1$, $-$ for $-1 < x < 1$ og $+$ for $x > 1$. Altså vokser $f$ for $x < -1$ og for $x > 1$, og avtar for $-1 < x < 1$.

  Vanlig feil: å se på fortegnet til $f(x)$ i stedet for $f'(x)$. At $f(x) > 0$ betyr at grafen ligger over $x$-aksen, ikke at den stiger.
- **Toppunkt og bunnpunkt** ($f'(a) = 0$): $$f' \text{ skifter fra } + \text{ til } - \Rightarrow \text{toppunkt} \qquad f' \text{ skifter fra } - \text{ til } + \Rightarrow \text{bunnpunkt}$$

  Der $f'(a) = 0$ er tangenten vannrett. Stiger grafen før $a$ og synker etter, er $a$ på toppen av en bakke: et toppunkt. Synker den før og stiger etter, er det et bunnpunkt. Skifter ikke $f'$ fortegn, er punktet et terrassepunkt, som $x^3$ i $x = 0$.

  Slik gjør du det: løs $f'(x) = 0$, lag fortegnslinje for $f'$, og regn ut $f(a)$.

  Eksempel: $f(x) = x^3 - 3x$ har $f'$ med fortegn $+$, $-$, $+$ og nullpunkter i $-1$ og $1$. Med $f(-1) = -1 + 3 = 2$ og $f(1) = 1 - 3 = -2$ er toppunktet $(-1, 2)$ og bunnpunktet $(1, -2)$.

  Vanlig feil: å tro at hvert nullpunkt for $f'$ gir et ekstremalpunkt. Uten fortegnsskifte er det ikke det.
- **Andrederiverttesten** ($f'(a) = 0$): $$f''(a) < 0 \Rightarrow \text{toppunkt} \qquad f''(a) > 0 \Rightarrow \text{bunnpunkt}$$

  I et punkt med vannrett tangent forteller krumningen hva slags punkt det er. $f''(a) < 0$ betyr hul side ned. Grafen bøyer seg nedover som en kuppel, og punktet er et toppunkt. $f''(a) > 0$ betyr hul side opp, som en skål, og punktet er et bunnpunkt.

  Bruk testen når $f''$ er lett å regne ut. Da slipper du fortegnslinjen.

  Eksempel: $f(x) = x^3 - 3x$ har $f'(\pm 1) = 0$ og $f''(x) = 6x$. $f''(-1) = -6 < 0$, så $x = -1$ gir toppunkt. $f''(1) = 6 > 0$, så $x = 1$ gir bunnpunkt.

  Vanlig feil: å konkludere når $f''(a) = 0$. Da sier testen ingenting. $f(x) = x^4$ har $f''(0) = 0$, men bunnpunkt i 0. Bruk fortegnslinjen for $f'$ i stedet.

## Nøkkelpunkter
- Faktoriser $f'(x)$ og lag en fortegnslinje for hver faktor. $e^x > 0$ for alle $x$, så den faktoren påvirker ikke fortegnet.

  Fortegnet til et produkt er produktet av fortegnene til faktorene. En lineær faktor som $x - 3$ er lett: negativ til venstre for 3 og positiv til høyre. En faktor som alltid er positiv, som $e^x$, $e^{2x}$ eller $x^2 + 1$, endrer aldri fortegn. Den kan du se bort fra.

  Slik gjør du det: faktoriser, finn nullpunktet til hver faktor, tegn én linje per faktor, og gang sammen fortegnene i hvert intervall.

  Eksempel: $f'(x) = (x + 1)(x - 3)e^x$. Nullpunktene er $-1$ og $3$. For $x < -1$ er begge parentesene negative, så $f' > 0$. Mellom $-1$ og $3$ er $f' < 0$, og for $x > 3$ er $f' > 0$. Altså toppunkt i $x = -1$ og bunnpunkt i $x = 3$.

  Vanlig feil: å prøve å løse $e^x = 0$. Den likningen har ingen løsning.
- Et punkt har to koordinater. Regn ut $f(a)$ også.

  Når oppgaven spør etter et toppunkt eller bunnpunkt, vil den ha punktet $(a, f(a))$, ikke bare $x$-verdien. Sett $a$ inn i den opprinnelige funksjonen $f$. Skriv eksakte svar på del 1.

  Eksempel: $f(x) = 2x^3 - 6x + 1$ har $f'(x) = 6(x - 1)(x + 1)$, med toppunkt i $x = -1$ og bunnpunkt i $x = 1$:

  $$f(-1) = -2 + 6 + 1 = 5 \qquad f(1) = 2 - 6 + 1 = -3$$

  Svaret er toppunkt $(-1, 5)$ og bunnpunkt $(1, -3)$.

  Tips: er $a = \ln 2$, bruk $e^{\ln 2} = 2$ for å få en eksakt $y$-verdi.

  Vanlig feil: å sette $a$ inn i $f'$. Da får du 0 hver gang.
- «Vis at $f'(x) = \dots$»: deriver $f$ og omform til det oppgitte uttrykket. Ikke start med svaret.

  Svaret er gitt, så poengene ligger i veien dit. Sensor vil se at du deriverer $f$ med riktige regler, og at du omformer steg for steg til nøyaktig det oppgitte uttrykket.

  Slik gjør du det: deriver $f$, sett felles faktorer utenfor, og faktoriser resten til uttrykket står der.

  Eksempel: Vis at $f(x) = (x^2 - 3)e^x$ har $f'(x) = (x + 3)(x - 1)e^x$.

  $$f'(x) = 2x e^x + (x^2 - 3)e^x = e^x(x^2 + 2x - 3) = (x + 3)(x - 1)e^x$$

  Vanlig feil: å skrive av det oppgitte uttrykket, eller å gange det ut og si at det «stemmer». Det kan du gjøre som kontroll, men ikke som bevis. Får du det ikke til, bruk likevel det oppgitte uttrykket i neste deloppgave.
- I en avgrenset definisjonsmengde må endepunktene også undersøkes.

  Når $D_f$ er et intervall, kan største eller minste verdi ligge i et endepunkt, selv om $f'$ ikke er 0 der. Kandidatene er derfor punktene der $f'(x) = 0$ inne i intervallet, og endepunktene som er med.

  Slik gjør du det: finn nullpunktene til $f'$ som ligger i $D_f$. Regn ut $f$ i dem og i endepunktene, og sammenlign.

  Eksempel: $f(x) = x^3 - 3x$ med $D_f = [0, 3]$. $f'(x) = 0$ for $x = 1$ (og $x = -1$, som er utenfor).

  $$f(0) = 0 \qquad f(1) = -2 \qquad f(3) = 27 - 9 = 18$$

  Minste verdi er $-2$ og største verdi er $18$, i endepunktet $x = 3$.

  Vanlig feil: å glemme endepunktene. Pass også på åpne endepunkter: i $[0, 3\rangle$ er $x = 3$ ikke med, og da finnes det ingen største verdi.

## Eksamensoppgaver
### eksamen-1: Drøfting av en eksponentialfunksjon
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING
- regel: monotoni, toppunkt-og-bunnpunkt

#### a)
En funksjon er gitt ved $f(x) = e^x\left(4 - e^x\right)$. Bestem eventuelle nullpunkter til $f$.

##### Hint
Et produkt er null når en av faktorene er null. Kan $e^x$ være null?

##### Løsning
$e^x > 0$, så $f(x) = 0$ bare når
$$4 - e^x = 0 \quad\Rightarrow\quad e^x = 4 \quad\Rightarrow\quad x = \ln 4$$

##### Svar
løsninger: ln(4)

#### b)
Vis at $f'(x) = 2e^x\left(2 - e^x\right)$.

##### Hint
Gang ut først: $f(x) = 4e^x - e^{2x}$.

##### Løsning
$$f'(x) = 4e^x - 2e^{2x} = 2e^x\left(2 - e^x\right)$$

#### c)
Bestem koordinatene til eventuelle topp- eller bunnpunkter, og avgjør hva slags punkter det er.

##### Hint
Bare faktoren $2 - e^x$ kan skifte fortegn.

##### Løsning
$$2 - e^x = 0 \quad\Rightarrow\quad x = \ln 2$$
For $x < \ln 2$ er $2 - e^x > 0$, og for $x > \ln 2$ er $2 - e^x < 0$. $f'$ skifter fra $+$ til $-$, så det er et toppunkt.
$$f(\ln 2) = 2(4 - 2) = 4$$
Toppunktet er $(\ln 2, 4)$.

##### Svar
[toppunkt x] uttrykk: ln(2)
[toppunkt y] tall: 4

### eksamen-2: Produkt av eksponentialfunksjon og kvadrat
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: monotoni, toppunkt-og-bunnpunkt

#### a)
En funksjon er gitt ved $g(x) = e^x (x - 2)^2$. Bestem eventuelle nullpunkter til $g$.

##### Hint
$e^x$ er aldri null.

##### Løsning
$$(x - 2)^2 = 0 \quad\Rightarrow\quad x = 2$$

##### Svar
løsninger: 2

#### b)
Vis at $g'(x) = x(x - 2)e^x$.

##### Hint
Bruk produktregelen og sett $e^x(x - 2)$ utenfor.

##### Løsning
$$g'(x) = e^x(x - 2)^2 + e^x \cdot 2(x - 2) = e^x(x - 2)\big((x - 2) + 2\big) = x(x - 2)e^x$$

#### c)
Finn koordinatene til eventuelle topp- og bunnpunkter på grafen til $g$.

##### Hint
Lag fortegnslinje for $x$ og $x - 2$.

##### Løsning
$g'(x) = 0$ for $x = 0$ og $x = 2$.

- $x < 0$: $g'(x) > 0$
- $0 < x < 2$: $g'(x) < 0$
- $x > 2$: $g'(x) > 0$

$$g(0) = e^0 \cdot 4 = 4 \qquad g(2) = 0$$
Toppunkt $(0, 4)$ og bunnpunkt $(2, 0)$.

##### Svar
[toppunkt x] tall: 0
[toppunkt y] tall: 4
[bunnpunkt x] tall: 2
[bunnpunkt y] tall: 0

## Øvingsoppgaver
### oving-1: Bunnpunkt for en andregradsfunksjon
- nivå: lett
- regel: monotoni, toppunkt-og-bunnpunkt

#### a)
Finn hvor $f(x) = x^2 - 4x + 1$ vokser og avtar, og finn bunnpunktet.

##### Hint
$f'(x) = 2x - 4$.

##### Løsning
$f'(x) = 2(x - 2)$ er negativ for $x < 2$ og positiv for $x > 2$. $f$ avtar for $x < 2$ og vokser for $x > 2$.
$$f(2) = 4 - 8 + 1 = -3$$
Bunnpunktet er $(2, -3)$.

##### Svar
[bunnpunkt x] tall: 2
[bunnpunkt y] tall: -3

## Flervalg
### flervalg-1
- regel: monotoni

Hvor avtar $f(x) = x^3 - 3x$?

- [x] For $-1 < x < 1$
  Riktig. $f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$, som er negativ mellom $-1$ og $1$.
- [ ] For $x < -1$ og for $x > 1$
  Der er $f'(x) > 0$, så der vokser $f$. Du har byttet om vokser og avtar.
- [ ] For $x < -\sqrt{3}$ og for $0 < x < \sqrt{3}$
  Der er $f(x) < 0$, altså under $x$-aksen. Monotoni avgjøres av fortegnet til $f'(x)$, ikke $f(x)$.
- [ ] For $x < 1$
  Du har glemt faktoren $x + 1$ i fortegnslinjen. For $x < -1$ er begge faktorene negative, og $f'(x) > 0$.

### flervalg-2
- regel: toppunkt-og-bunnpunkt

En funksjon har $f'(x) = (x - 1)^2(x + 2)$. Hvilke ekstremalpunkter har $f$?

- [x] Bare et bunnpunkt i $x = -2$
  Riktig. $(x - 1)^2 \geq 0$, så fortegnet bestemmes av $x + 2$. $f'$ skifter fra $-$ til $+$ i $x = -2$, men skifter ikke fortegn i $x = 1$.
- [ ] Et bunnpunkt i $x = -2$ og et toppunkt i $x = 1$
  Du har tatt med hvert nullpunkt for $f'$. I $x = 1$ er $f' \geq 0$ på begge sider, så der er det ikke noe ekstremalpunkt.
- [ ] Bare et toppunkt i $x = -2$
  Du har byttet om. $f'$ går fra $-$ til $+$ i $x = -2$, og det gir et bunnpunkt.
- [ ] Ingen ekstremalpunkter
  $f'$ skifter fortegn i $x = -2$, fra negativ til positiv. Der er det et bunnpunkt.

### flervalg-3
- regel: toppunkt-og-bunnpunkt

Finn bunnpunktet til $f(x) = x^2 - 6x + 5$.

- [x] $(3, -4)$
  Riktig. $f'(x) = 2x - 6 = 0$ gir $x = 3$, og $f(3) = 9 - 18 + 5 = -4$.
- [ ] $(3, 0)$
  Du har satt $x = 3$ inn i $f'$. Da får du 0 hver gang. $y$-koordinaten er $f(3) = -4$.
- [ ] $(-3, 32)$
  Fortegnsfeil. $2x - 6 = 0$ gir $x = 3$, ikke $x = -3$.
- [ ] $(-4, 3)$
  Du har byttet om koordinatene. $x$-koordinaten står først: $(3, -4)$.

### flervalg-4
- regel: andrederiverttesten

$f(x) = x^3 - 12x$ har $f'(2) = 0$. Hva sier andrederiverttesten om $x = 2$?

- [x] Bunnpunkt, fordi $f''(2) = 12 > 0$
  Riktig. $f''(x) = 6x$, så $f''(2) = 12 > 0$. Grafen krummer opp, og da er det et bunnpunkt.
- [ ] Toppunkt, fordi $f''(2) > 0$
  Du har snudd testen. $f''(a) > 0$ betyr at grafen krummer opp, som i bunnen av en dal.
- [ ] Ingenting, fordi $f'(2) = 0$
  $f'(2) = 0$ er kravet for å bruke testen. Testen sier ingenting bare når $f''(a) = 0$.
- [ ] Toppunkt, fordi $f(2) = -16 < 0$
  Testen bruker fortegnet til $f''(2)$, ikke til $f(2)$.

### flervalg-5
- regel: andrederiverttesten

$f(x) = x^4 + 1$ har $f'(0) = 0$ og $f''(0) = 0$. Hva gjelder i $x = 0$?

- [x] Testen sier ingenting, men fortegnslinjen for $f'$ viser et bunnpunkt.
  Riktig. $f'(x) = 4x^3$ skifter fra $-$ til $+$ i 0. Når $f''(a) = 0$, må du bruke fortegnslinjen.
- [ ] Det er et vendepunkt, fordi $f''(0) = 0$.
  $f''(0) = 0$ er ikke nok for et vendepunkt. $f''(x) = 12x^2 \geq 0$ skifter ikke fortegn.
- [ ] Det er et toppunkt.
  $f'(x) = 4x^3$ er negativ til venstre og positiv til høyre for 0. Det gir et bunnpunkt.
- [ ] Det er ikke et ekstremalpunkt, fordi $f''(0) = 0$.
  Når $f''(a) = 0$, sier testen ingenting, verken ja eller nei. Fortegnslinjen for $f'$ viser at det er et bunnpunkt.

### flervalg-6
- regel: toppunkt-og-bunnpunkt

Hva er den største verdien til $f(x) = x^2$ når $D_f = [-1, 3]$?

- [x] $9$
  Riktig. Bunnpunktet er $(0, 0)$, og endepunktene gir $f(-1) = 1$ og $f(3) = 9$. Den største er 9.
- [ ] $1$
  Du har bare sjekket det venstre endepunktet. Begge endepunktene må undersøkes: $f(3) = 9$.
- [ ] $0$
  $0$ er den minste verdien, i bunnpunktet $x = 0$.
- [ ] Ingen største verdi
  $f$ har ikke noe toppunkt, men i en lukket definisjonsmengde kan endepunktene gi største verdi. Her er $x = 3$ med.

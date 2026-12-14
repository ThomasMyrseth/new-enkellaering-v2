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

#### a)
En funksjon er gitt ved $f(x) = e^x\left(4 - e^x\right)$. Bestem eventuelle nullpunkter til $f$.

##### Hint
Et produkt er null når en av faktorene er null. Kan $e^x$ være null?

##### Løsning
$e^x > 0$, så $f(x) = 0$ bare når
$$4 - e^x = 0 \quad\Rightarrow\quad e^x = 4 \quad\Rightarrow\quad x = \ln 4$$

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

### eksamen-2: Produkt av eksponentialfunksjon og kvadrat
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
En funksjon er gitt ved $g(x) = e^x (x - 2)^2$. Bestem eventuelle nullpunkter til $g$.

##### Hint
$e^x$ er aldri null.

##### Løsning
$$(x - 2)^2 = 0 \quad\Rightarrow\quad x = 2$$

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

## Øvingsoppgaver
### oving-1: Bunnpunkt for en andregradsfunksjon
- nivå: lett

#### a)
Finn hvor $f(x) = x^2 - 4x + 1$ vokser og avtar, og finn bunnpunktet.

##### Hint
$f'(x) = 2x - 4$.

##### Løsning
$f'(x) = 2(x - 2)$ er negativ for $x < 2$ og positiv for $x > 2$. $f$ avtar for $x < 2$ og vokser for $x > 2$.
$$f(2) = 4 - 8 + 1 = -3$$
Bunnpunktet er $(2, -3)$.

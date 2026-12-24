---
tittel: Topp- og bunnpunkter med derivasjon
rekkefølge: 3
video-voksende-og-avtagende: https://www.youtube.com/watch?v=G5G3m7GlGy4
---
Fortegnet til $f'$ forteller om $f$ vokser eller avtar. Der $f'$ skifter fortegn, har grafen et topp- eller bunnpunkt.

## Regler
- **Voksende og avtagende**: $$f'(x) > 0 \Rightarrow f \text{ vokser}, \qquad f'(x) < 0 \Rightarrow f \text{ avtar}$$

  $f'(x)$ er stigningstallet til tangenten. Er det positivt, heller tangenten oppover, og grafen stiger når du går mot høyre. Da vokser $f$. Er det negativt, heller tangenten nedover, og $f$ avtar. Fortegnet til $f'$ er altså alt du trenger for å avgjøre hvor $f$ vokser og avtar.

  Fremgangsmåte:

  1. Deriver, og faktoriser $f'(x)$.
  2. Lag fortegnslinje for $f'$.
  3. Les av intervallene der $f'$ er positiv og negativ.

  Eksempel: $f(x) = x^2 - 6x$ gir $f'(x) = 2x - 6 = 2(x - 3)$. $f'$ er negativ for $x < 3$ og positiv for $x > 3$. Altså avtar $f$ for $x < 3$ og vokser for $x > 3$.

  Vanlig feil: å se på fortegnet til $f(x)$ i stedet for $f'(x)$. Her er $f(4) = -8$, men $f'(4) = 2 > 0$, så funksjonen vokser selv om den er negativ.
- **Toppunkt i $x = a$**: $$f'(a) = 0 \text{ og } f' \text{ skifter fra } + \text{ til } -$$

  I et toppunkt slutter grafen å stige og begynner å synke. Til venstre for $a$ er $f' > 0$, og til høyre er $f' < 0$. I selve punktet er tangenten vannrett, så $f'(a) = 0$. Det er fortegnsskiftet fra $+$ til $-$ som gjør punktet til et toppunkt.

  Fremgangsmåte:

  1. Løs $f'(x) = 0$.
  2. Lag fortegnslinje, og sjekk at $f'$ går fra $+$ til $-$.
  3. Regn ut $f(a)$, og oppgi punktet $(a, f(a))$.

  Eksempel: $f(x) = -x^2 + 4x + 1$ gir $f'(x) = -2x + 4$, og $f'(x) = 0$ gir $x = 2$. Siden $f'(1) = 2 > 0$ og $f'(3) = -2 < 0$, er det et toppunkt. $f(2) = -4 + 8 + 1 = 5$, så toppunktet er $(2, 5)$.

  Vanlig feil: å bare sjekke at $f'(a) = 0$. Uten fortegnsskifte er det ikke noe toppunkt.
- **Bunnpunkt i $x = a$**: $$f'(a) = 0 \text{ og } f' \text{ skifter fra } - \text{ til } +$$

  I et bunnpunkt slutter grafen å synke og begynner å stige. $f'$ går fra negativ til positiv, og i selve punktet er $f'(a) = 0$. Funksjonsverdien $f(a)$ er da lavere enn verdiene rett ved siden av.

  Eksempel: $f(x) = x^3 - 3x$ gir $f'(x) = 3x^2 - 3 = 3(x + 1)(x - 1)$.

  | | $x < -1$ | $-1 < x < 1$ | $x > 1$ |
  |---|---|---|---|
  | $f'(x)$ | $+$ | $-$ | $+$ |

  I $x = 1$ skifter $f'$ fra $-$ til $+$, så det er et bunnpunkt. $f(1) = 1 - 3 = -2$, så bunnpunktet er $(1, -2)$. I $x = -1$ er det et toppunkt, $(-1, 2)$.

  Vanlig feil: å tro at bunnpunktet er funksjonens minste verdi. Et bunnpunkt er bare lavest i nærheten. Langt til venstre har $f$ mye lavere verdier, for eksempel $f(-3) = -18$.
- **Terrassepunkt**: $$f'(a) = 0 \text{ uten fortegnsskifte}$$

  I et terrassepunkt er tangenten vannrett, men grafen fortsetter i samme retning etterpå. $f'$ er null i punktet, men har samme fortegn på begge sider. Det skjer ofte når $f'$ har en dobbel faktor, som $x^2$ eller $(x - a)^2$.

  Eksempel: $f(x) = x^3 - 3x^2 + 3x$ gir

  $$f'(x) = 3x^2 - 6x + 3 = 3(x - 1)^2$$

  $f'(1) = 0$, men $f'(x) > 0$ på begge sider av $x = 1$. Grafen stiger, flater ut i $(1, 1)$ og stiger videre. $(1, 1)$ er altså et terrassepunkt.

  Vanlig feil: å kalle et punkt med $f'(a) = 0$ et toppunkt eller bunnpunkt uten å sjekke fortegnet på begge sider.

## Nøkkelpunkter
- Lag alltid fortegnslinje for $f'$. Det er ikke nok at $f'(a) = 0$: $f(x) = x^3$ har $f'(0) = 0$, men ikke noe ekstremalpunkt.

  $f'(a) = 0$ sier bare at tangenten er vannrett. Punktet kan være et toppunkt, et bunnpunkt eller et terrassepunkt. Bare fortegnet til $f'$ på hver side avgjør hva det er. Fortegnslinjen viser dette for alle punktene på én gang.

  Fremgangsmåte:

  1. Faktoriser $f'(x)$.
  2. Lag én linje for hver faktor og én for $f'$.
  3. Skriv «topp», «bunn» eller «terrasse» ved hvert nullpunkt.

  Eksempel: $f(x) = x^3$ har $f'(x) = 3x^2$ og $f'(0) = 0$. Men $3x^2 > 0$ på begge sider av 0, så grafen stiger hele tiden. $(0, 0)$ er et terrassepunkt, ikke et ekstremalpunkt.

  Tips: Du kan også regne ut $f'$ i ett punkt på hver side. Her er $f'(-1) = 3$ og $f'(1) = 3$, altså samme fortegn.

  Vanlig feil: å løse $f'(x) = 0$ og kalle alle løsningene ekstremalpunkter.
- Oppgi punkter med begge koordinatene: $(a, f(a))$.

  Et punkt på grafen har en $x$-koordinat og en $y$-koordinat. Løsningen av $f'(x) = 0$ gir bare $x$-koordinaten. $y$-koordinaten finner du ved å sette $x$ inn i $f$, ikke i $f'$. Spør oppgaven etter koordinatene, skal begge være med.

  Fremgangsmåte: Når du har funnet $x = a$, regner du ut $f(a)$ og skriver $(a, f(a))$.

  Eksempel: $f(x) = x^3 - 12x + 5$ har $f'(x) = 3x^2 - 12 = 3(x + 2)(x - 2)$. Ekstremalpunktene har $x = -2$ og $x = 2$:

  $$f(-2) = -8 + 24 + 5 = 21, \qquad f(2) = 8 - 24 + 5 = -11$$

  Toppunktet er $(-2, 21)$, og bunnpunktet er $(2, -11)$.

  Vanlig feil: å sette $x = 2$ inn i $f'$. Da får du 0, som er stigningstallet, ikke $y$-koordinaten.
- Opplysninger om et polynom kan oversettes til likninger: «går gjennom $(1, 2)$» gir $f(1) = 2$, «toppunkt i $x = -1$» gir $f'(-1) = 0$, «tangent med stigningstall 9 i $x = 2$» gir $f'(2) = 9$.

  Hver opplysning om grafen sier noe om $f$ eller $f'$ for en bestemt $x$. Skriver du den som en likning, får du en likning i de ukjente koeffisientene.

  Slik oversetter du:

  1. «Grafen går gjennom $(p, q)$» gir $f(p) = q$.
  2. «Topp- eller bunnpunkt i $x = p$» gir $f'(p) = 0$.
  3. «Toppunktet $(p, q)$» gir to likninger: $f(p) = q$ og $f'(p) = 0$.
  4. «Tangenten i $x = p$ har stigningstall $m$» gir $f'(p) = m$.
  5. «Skjærer $y$-aksen i $q$» gir $f(0) = q$.

  Eksempel: $f(x) = ax^2 + bx + c$ har bunnpunktet $(1, 3)$ og skjærer $y$-aksen i 5. Det gir $c = 5$, $f'(1) = 2a + b = 0$ og $f(1) = a + b + c = 3$. Altså er $a + b = -2$ og $b = -2a$, så $a = 2$ og $b = -4$:

  $$f(x) = 2x^2 - 4x + 5$$

  Vanlig feil: å bruke bare én likning for et toppunkt. Punktet gir både $f(p) = q$ og $f'(p) = 0$.
- Fire ukjente koeffisienter i et tredjegradspolynom krever fire likninger. Løs dem med CAS på del 2.

  Et tredjegradspolynom $ax^3 + bx^2 + cx + d$ har fire ukjente koeffisienter. Hver likning låser én av dem, så du trenger fire likninger for å finne alle. Med færre likninger finnes det uendelig mange polynomer som passer.

  Fremgangsmåte:

  1. Skriv $f(x)$ og $f'(x) = 3ax^2 + 2bx + c$.
  2. Oversett hver opplysning til en likning.
  3. Skriv likningene inn i CAS, for eksempel med `Løs({likning1, likning2, likning3, likning4}, {a, b, c, d})`.
  4. Sett svaret inn, og sjekk opplysningene. Sjekk også fortegnsskiftet for et toppunkt eller bunnpunkt.

  Eksempel: «Grafen går gjennom origo og $(-1, 2)$, og den har et bunnpunkt i $(1, -2)$.» Det gir

  $$d = 0, \quad -a + b - c + d = 2, \quad a + b + c + d = -2, \quad 3a + 2b + c = 0$$

  CAS gir $a = 1$, $b = 0$, $c = -3$ og $d = 0$, så $f(x) = x^3 - 3x$.

  Vanlig feil: å telle et toppunkt eller bunnpunkt som bare én likning. Det gir to.

## Eksamensoppgaver
### eksamen-3: Topp- og bunnpunkt og en elevs «regel»
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING
- regel: toppunkt-i-x-a, bunnpunkt-i-x-a, terrassepunkt

#### a)
Funksjonen $f$ er gitt ved $f(x) = x^3 + 3x^2 - 4$. Bestem koordinatene til eventuelle topp- og bunnpunkter på grafen til $f$.

##### Hint
Deriver, faktoriser $f'(x)$ og lag fortegnslinje.

##### Løsning
$$f'(x) = 3x^2 + 6x = 3x(x + 2)$$
$f'$ er positiv for $x < -2$, negativ for $-2 < x < 0$ og positiv for $x > 0$.
$$f(-2) = -8 + 12 - 4 = 0, \qquad f(0) = -4$$
Toppunkt $(-2, 0)$ og bunnpunkt $(0, -4)$.

##### Svar
tekst

#### b)
Lina påstår: «Når en tredjegradsfunksjon ikke har noe førstegradsledd, har grafen alltid et topp- eller bunnpunkt på $y$-aksen.» Undersøk påstanden.

##### Hint
Skriv $f(x) = ax^3 + bx^2 + d$ og deriver. Hva skjer når også $b = 0$?

##### Løsning
Med $f(x) = ax^3 + bx^2 + d$ er
$$f'(x) = 3ax^2 + 2bx = x(3ax + 2b)$$
Da er $f'(0) = 0$, så tangenten i $x = 0$ er vannrett. Når $b \neq 0$, skifter $f'$ fortegn i $x = 0$, og grafen har et ekstremalpunkt på $y$-aksen. Når $b = 0$, er $f'(x) = 3ax^2$, som ikke skifter fortegn. Da er $(0, d)$ et terrassepunkt, for eksempel for $f(x) = x^3$. Regelen gjelder altså bare når funksjonen har et andregradsledd.

##### Svar
tekst

### eksamen-4: Bestem et tredjegradspolynom
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 5
- poeng: 3
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING
- regel: toppunkt-i-x-a

#### a)
Funksjonen $f(x) = ax^3 + bx^2 + cx + d$ oppfyller dette:
- Grafen går gjennom $(1, 2)$.
- Punktet $(-1, 6)$ er et toppunkt.
- Tangenten i $x = 2$ har stigningstall 9.

Bestem $a$, $b$, $c$ og $d$.

##### Hint
Sett opp fire likninger: $f(1) = 2$, $f(-1) = 6$, $f'(-1) = 0$ og $f'(2) = 9$. Løs dem med CAS.

##### Løsning
Med $f'(x) = 3ax^2 + 2bx + c$:
$$a + b + c + d = 2, \qquad -a + b - c + d = 6$$
$$3a - 2b + c = 0, \qquad 12a + 4b + c = 9$$
CAS gir $a = 1$, $b = 0$, $c = -3$ og $d = 4$, altså $f(x) = x^3 - 3x + 4$.

Kontroll: $f'(x) = 3x^2 - 3 = 3(x + 1)(x - 1)$ skifter fra positiv til negativ i $x = -1$, så $(-1, 6)$ er virkelig et toppunkt.

##### Svar
[a] tall: 1
[b] tall: 0
[c] tall: -3
[d] tall: 4

## Øvingsoppgaver
### oving-4: Drøft en tredjegradsfunksjon
- nivå: middels
- regel: voksende-og-avtagende, toppunkt-i-x-a, bunnpunkt-i-x-a

#### a)
Finn topp- og bunnpunktene til $f(x) = x^3 - 6x^2 + 9x + 1$, og avgjør hvor $f$ vokser.

##### Hint
Faktoriser $f'(x)$ etter at du har satt 3 utenfor.

##### Løsning
$$f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)$$
$f'$ er positiv for $x < 1$ og $x > 3$, og negativ mellom.
$$f(1) = 5, \qquad f(3) = 27 - 54 + 27 + 1 = 1$$
Toppunkt $(1, 5)$ og bunnpunkt $(3, 1)$. $f$ vokser for $x < 1$ og for $x > 3$.

##### Svar
tekst

### oving-5: Bestem en konstant ut fra et bunnpunkt
- nivå: vanskelig
- regel: bunnpunkt-i-x-a

#### a)
Funksjonen $f(x) = x^3 - kx$ har et bunnpunkt for $x = 2$. Bestem $k$ og koordinatene til bunnpunktet.

##### Hint
Et bunnpunkt i $x = 2$ gir $f'(2) = 0$. Sjekk fortegnsskiftet etterpå.

##### Løsning
$$f'(x) = 3x^2 - k, \qquad f'(2) = 12 - k = 0 \quad\Rightarrow\quad k = 12$$
$f'(x) = 3(x - 2)(x + 2)$ skifter fra negativ til positiv i $x = 2$, så det er et bunnpunkt.
$$f(2) = 8 - 24 = -16$$
Bunnpunktet er $(2, -16)$.

##### Svar
tekst

## Flervalg
### flervalg-1
- regel: voksende-og-avtagende

Hvor vokser $f(x) = x^2 - 8x$?

- [x] For $x > 4$
  Riktig. $f'(x) = 2x - 8 = 2(x - 4)$ er positiv når $x > 4$.
- [ ] For $x < 0$ og for $x > 8$
  Du har sett på fortegnet til $f(x) = x(x - 8)$. Om $f$ vokser, avgjøres av fortegnet til $f'(x) = 2(x - 4)$.
- [ ] For $x < 4$
  Du har byttet om fortegnene. For $x < 4$ er $f'(x) < 0$, så der avtar $f$.
- [ ] For $x > -4$
  Fortegnsfeil når du løser $2x - 8 = 0$. Det gir $x = 4$, ikke $x = -4$.

### flervalg-2
- regel: voksende-og-avtagende

I hvilket intervall avtar $f(x) = x^3 - 3x$?

- [x] For $-1 < x < 1$
  Riktig. $f'(x) = 3x^2 - 3 = 3(x + 1)(x - 1)$ er negativ mellom nullpunktene $-1$ og $1$.
- [ ] For $x < -1$ og for $x > 1$
  Du har byttet om fortegnene. Der er $f'(x) > 0$, så der vokser $f$.
- [ ] For $x < -\sqrt{3}$ og for $0 < x < \sqrt{3}$
  Du har funnet hvor $f(x) < 0$. Om $f$ avtar, avgjøres av fortegnet til $f'(x)$, ikke $f(x)$.
- [ ] For $x < 1$
  Du har bare sett på faktoren $x - 1$. Lag fortegnslinje for begge faktorene: $f'$ er positiv igjen for $x < -1$.

### flervalg-3
- regel: toppunkt-i-x-a

Hva er toppunktet eller bunnpunktet til $f(x) = -x^2 + 6x - 5$?

- [x] Toppunkt $(3, 4)$
  Riktig. $f'(x) = -2x + 6 = 0$ gir $x = 3$. $f'$ går fra $+$ til $-$, og $f(3) = -9 + 18 - 5 = 4$.
- [ ] Toppunkt $(3, 0)$
  Du har satt $x = 3$ inn i $f'$. Da får du stigningstallet 0. $y$-koordinaten er $f(3) = 4$.
- [ ] Bunnpunkt $(3, 4)$
  $f'(2) = 2 > 0$ og $f'(4) = -2 < 0$. $f'$ går fra $+$ til $-$, så det er et toppunkt.
- [ ] Toppunkt $(-3, -32)$
  Fortegnsfeil når du løser $-2x + 6 = 0$. Det gir $x = 3$, ikke $x = -3$.

### flervalg-4
- regel: bunnpunkt-i-x-a

Hva er bunnpunktet til $f(x) = x^3 - 12x$?

- [x] $(2, -16)$
  Riktig. $f'(x) = 3x^2 - 12 = 3(x + 2)(x - 2)$ går fra $-$ til $+$ i $x = 2$, og $f(2) = 8 - 24 = -16$.
- [ ] $(-2, 16)$
  Det er toppunktet. I $x = -2$ går $f'$ fra $+$ til $-$.
- [ ] $(2, 0)$
  Du har satt $x = 2$ inn i $f'$. $y$-koordinaten er $f(2) = -16$.
- [ ] $(2\sqrt{3}, 0)$
  Du har løst $f(x) = 0$. Topp- og bunnpunkter finner du der $f'(x) = 0$ og $f'$ skifter fortegn.

### flervalg-5
- regel: terrassepunkt

Hva slags punkt har grafen til $f(x) = x^3 + 3x^2 + 3x$ i $x = -1$?

- [x] Et terrassepunkt
  Riktig. $f'(x) = 3x^2 + 6x + 3 = 3(x + 1)^2$. $f'(-1) = 0$, men $f' > 0$ på begge sider, så grafen stiger videre.
- [ ] Et toppunkt
  $f'(-1) = 0$ er ikke nok. For et toppunkt må $f'$ gå fra $+$ til $-$, men $3(x + 1)^2$ er aldri negativ.
- [ ] Et bunnpunkt
  For et bunnpunkt må $f'$ gå fra $-$ til $+$. Men $f'(-2) = 3$ og $f'(0) = 3$, så $f'$ har samme fortegn på begge sider.
- [ ] Ingen vannrett tangent
  $f'(-1) = 3 - 6 + 3 = 0$, så tangenten er vannrett i $x = -1$.

### flervalg-6
- regel: toppunkt-i-x-a, bunnpunkt-i-x-a, terrassepunkt

$f'(x) = (x - 1)^2(x + 2)$. Hvilke punkter har grafen til $f$?

- [x] Et bunnpunkt i $x = -2$ og et terrassepunkt i $x = 1$
  Riktig. $(x - 1)^2 \geq 0$, så fortegnet til $f'$ følger $x + 2$: $-$ for $x < -2$ og $+$ for $x > -2$, også på begge sider av $x = 1$.
- [ ] Et bunnpunkt i $x = -2$ og et toppunkt i $x = 1$
  $f'$ er positiv på begge sider av $x = 1$, fordi $(x - 1)^2$ aldri er negativ. Uten fortegnsskifte er det et terrassepunkt.
- [ ] Et toppunkt i $x = -2$ og et terrassepunkt i $x = 1$
  Du har byttet om fortegnene. $f'(-3) = -16 < 0$ og $f'(0) = 2 > 0$, så $f'$ går fra $-$ til $+$ i $x = -2$.
- [ ] Et bunnpunkt i $x = 2$ og et terrassepunkt i $x = -1$
  Fortegnsfeil i nullpunktene. $x - 1 = 0$ gir $x = 1$, og $x + 2 = 0$ gir $x = -2$.

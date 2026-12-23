---
tittel: Andregradslikninger
rekkefølge: 1
video-abc-formelen: https://www.youtube.com/watch?v=kdEDtamOt5g
video-diskriminanten: https://www.youtube.com/watch?v=59yK07xz_mQ
---
En andregradslikning kan skrives $ax^2 + bx + c = 0$ med $a \neq 0$. Løsningene er nullpunktene til andregradsfunksjonen $f(x) = ax^2 + bx + c$.

## Regler
- **abc-formelen** ($a \neq 0$): $$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

  abc-formelen gir løsningene av $ax^2 + bx + c = 0$ direkte fra koeffisientene. Tegnet $\pm$ betyr at du får to løsninger, én med pluss og én med minus foran rota.

  Hvorfor: Formelen kommer fra fullstendig kvadrat. Del likningen på $a$, og fullfør kvadratet. Da får du

  $$\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$$

  Ta kvadratroten på begge sider, og trekk fra $\frac{b}{2a}$. Da står formelen der.

  Bruk den når likningen ikke lett lar seg faktorisere.

  Eksempel: $x^2 - 4x + 1 = 0$ har $a = 1$, $b = -4$ og $c = 1$:

  $$x = \frac{4 \pm \sqrt{16 - 4}}{2} = \frac{4 \pm 2\sqrt{3}}{2} = 2 \pm \sqrt{3}$$

  Vanlig feil: å regne $b^2$ feil når $b$ er negativ. Med $b = -4$ er $b^2 = (-4)^2 = 16$, ikke $-16$. En annen feil er å dele bare rota på $2a$, ikke hele telleren.
- **Diskriminanten** avgjør antall løsninger: $$D = b^2 - 4ac$$

  Diskriminanten er uttrykket under rottegnet i abc-formelen. Fortegnet til $D$ avgjør hvor mange reelle løsninger likningen har, før du regner dem ut. Grafisk forteller $D$ hvor mange ganger parabelen $y = ax^2 + bx + c$ treffer $x$-aksen.

  Bruk $D$ når oppgaven spør om antall løsninger, eller når en konstant skal velges slik at likningen får et bestemt antall løsninger.

  Eksempel: $x^2 + 3x - 4 = 0$ har

  $$D = 3^2 - 4 \cdot 1 \cdot (-4) = 9 + 16 = 25 > 0$$

  Likningen har to løsninger. $3x^2 + 2x + 1 = 0$ har $D = 4 - 12 = -8 < 0$ og ingen reelle løsninger.

  Vanlig feil: å miste fortegnet til $c$. Med $c = -4$ blir $-4ac = +16$, så $D = 9 + 16$, ikke $9 - 16$.
- **Produktregelen for null**: $$p \cdot q = 0 \quad\Leftrightarrow\quad p = 0 \text{ eller } q = 0$$

  Et produkt er null hvis og bare hvis minst én av faktorene er null. Er både $p \neq 0$ og $q \neq 0$, kan ikke $p \cdot q$ være 0. Regelen gjør én vanskelig likning om til to enkle.

  Bruk den når den ene siden av likningen er 0 og den andre er faktorisert.

  Eksempel:

  $$(2x - 1)(x + 4) = 0 \;\Leftrightarrow\; 2x - 1 = 0 \text{ eller } x + 4 = 0 \;\Leftrightarrow\; x = \frac{1}{2} \text{ eller } x = -4$$

  Vanlig feil: å bruke regelen når høyre side ikke er 0. $(x - 1)(x - 2) = 6$ betyr ikke at $x - 1 = 6$ eller $x - 2 = 6$. Multipliser ut og flytt 6 over. Da får du $x^2 - 3x - 4 = 0$, altså $(x - 4)(x + 1) = 0$. Løsningene er $x = 4$ og $x = -1$.
- **Faktorisering med nullpunktene** ($x_1$ og $x_2$ er løsningene): $$ax^2 + bx + c = a(x - x_1)(x - x_2)$$

  Kjenner du løsningene $x_1$ og $x_2$ av $ax^2 + bx + c = 0$, kan du faktorisere uttrykket direkte. Høyre side er null nettopp for $x = x_1$ og $x = x_2$, og den har samme $x^2$-koeffisient $a$. To andregradsuttrykk med samme nullpunkter og samme $a$ er like.

  Bruk dette når du skal faktorisere et uttrykk som ikke passer med kvadratsetningene, eller forkorte en brøk.

  Eksempel: $2x^2 + 3x - 2 = 0$ har løsningene $x = \frac{1}{2}$ og $x = -2$. Derfor er

  $$2x^2 + 3x - 2 = 2\left(x - \frac{1}{2}\right)(x + 2) = (2x - 1)(x + 2)$$

  Tips: Når $a = 1$, finner du ofte to tall $m$ og $n$ med $m \cdot n = c$ og $m + n = b$. Da er $x^2 + bx + c = (x + m)(x + n)$.

  Vanlig feil: å glemme faktoren $a$. $\left(x - \frac{1}{2}\right)(x + 2)$ er bare halvparten av uttrykket.

## Nøkkelpunkter
- $D > 0$ gir to løsninger, $D = 0$ én løsning og $D < 0$ ingen reelle løsninger.

  Under rottegnet i abc-formelen står $D$. Er $D > 0$, gir $+\sqrt{D}$ og $-\sqrt{D}$ to ulike løsninger. Er $D = 0$, er $\sqrt{D} = 0$, og begge gir samme løsning, $x = -\frac{b}{2a}$. Er $D < 0$, finnes ingen reell kvadratrot, og likningen har ingen reelle løsninger.

  Grafisk betyr det at parabelen skjærer $x$-aksen to ganger, berører den én gang eller ikke treffer den i det hele tatt.

  Eksempel: For hvilke $k$ har $x^2 + kx + 4 = 0$ nøyaktig én løsning?

  $$D = k^2 - 4 \cdot 1 \cdot 4 = k^2 - 16 = 0 \;\Leftrightarrow\; k = 4 \text{ eller } k = -4$$

  Vanlig feil: å regne ut hele abc-formelen når oppgaven bare spør om antall løsninger. Da holder det med $D$.
- Uten konstantledd: sett $x$ utenfor parentes. Uten førstegradsledd: løs for $x^2$ direkte.

  To typer andregradslikninger løses raskere uten abc-formelen.

  Uten konstantledd, $ax^2 + bx = 0$: Begge leddene har $x$ som faktor. Sett $x$ utenfor parentes, og bruk produktregelen. Den ene løsningen er alltid $x = 0$.

  $$3x^2 - 12x = 0 \;\Leftrightarrow\; 3x(x - 4) = 0 \;\Leftrightarrow\; x = 0 \text{ eller } x = 4$$

  Uten førstegradsledd, $ax^2 + c = 0$: Isoler $x^2$, og ta kvadratroten. Husk både pluss og minus.

  $$2x^2 - 18 = 0 \;\Leftrightarrow\; x^2 = 9 \;\Leftrightarrow\; x = 3 \text{ eller } x = -3$$

  Får du $x^2$ lik et negativt tall, for eksempel $x^2 = -4$, har likningen ingen løsning.

  Vanlig feil: å bare ta med den positive roten, $x = 3$.
- Del aldri på $x$ i en likning, da mister du løsningen $x = 0$.

  Å dele på $x$ er bare lov når $x \neq 0$. Men $x = 0$ kan være en løsning. Deler du på $x$, antar du i det stille at $x \neq 0$, og da forsvinner den løsningen.

  Fremgangsmåte: Flytt alt over på én side, og sett $x$ utenfor parentes i stedet for å dele. Da tar produktregelen vare på alle løsningene.

  Eksempel: $x^2 = 5x$. Deler du på $x$, får du bare $x = 5$. Riktig er

  $$x^2 - 5x = 0 \;\Leftrightarrow\; x(x - 5) = 0 \;\Leftrightarrow\; x = 0 \text{ eller } x = 5$$

  Kontroll: $0^2 = 5 \cdot 0$ stemmer, så $x = 0$ er en løsning.

  Det samme gjelder alle uttrykk som kan være null. Del heller ikke på $(x - 2)$ uten å sjekke om $x = 2$ er en løsning.
- Sjekk løsningene ved å sette dem inn i likningen.

  En løsning er en verdi som gjør venstre og høyre side like. Setter du den inn og får samme tall på begge sider, er den riktig. Kontrollen fanger fortegnsfeil og regnefeil i abc-formelen.

  Fremgangsmåte: Sett hver løsning inn i den opprinnelige likningen. Regn ut hver side for seg, og sammenlign.

  Eksempel: $x^2 + 2x - 15 = 0$ har løsningene $x = -5$ og $x = 3$:

  $$(-5)^2 + 2 \cdot (-5) - 15 = 25 - 10 - 15 = 0$$

  $$3^2 + 2 \cdot 3 - 15 = 9 + 6 - 15 = 0$$

  Begge stemmer.

  Vanlig feil: å sette inn i en omskrevet likning der feilen allerede er gjort. Bruk likningen slik den står i oppgaven. Husk parentes rundt negative tall.
- Skjæringspunkter med $x$-aksen oppgis som punkter, for eksempel $(3, 0)$.

  Et punkt i planet har to koordinater. På $x$-aksen er $y$-koordinaten alltid 0. Når oppgaven spør etter skjæringspunktene med $x$-aksen, svarer du derfor med punktene $(x_1, 0)$ og $(x_2, 0)$, ikke bare med tallene.

  Spør oppgaven om nullpunktene, er svaret $x$-verdiene. Spør den om punktene, er svaret koordinatpar. Les spørsmålet nøye.

  Eksempel: $f(x) = x^2 - x - 6 = (x - 3)(x + 2)$. Nullpunktene er $x = 3$ og $x = -2$. Grafen skjærer $x$-aksen i punktene $(3, 0)$ og $(-2, 0)$. Skjæringen med $y$-aksen er også et punkt: $(0, f(0)) = (0, -6)$.

  Vanlig feil: å bytte om koordinatene og skrive $(0, 3)$. Det punktet ligger på $y$-aksen.

## Eksamensoppgaver
### eksamen-1: Skjæringspunkter med x-aksen
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 1
- oppgave: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING
- regel: produktregelen-for-null, faktorisering-med-nullpunktene

#### a)
Funksjonen $f$ er gitt ved $f(x) = x^2 + 2x - 15$. I hvilke punkter skjærer grafen til $f$ $x$-aksen?

##### Hint
Løs $f(x) = 0$. Finn to tall med produkt $-15$ og sum $2$, eller bruk abc-formelen.

##### Løsning
$$x^2 + 2x - 15 = (x + 5)(x - 3) = 0 \quad\Rightarrow\quad x = -5 \text{ eller } x = 3$$
Grafen skjærer $x$-aksen i punktene $(-5, 0)$ og $(3, 0)$.

##### Svar
løsninger: -5; 3

## Øvingsoppgaver
### oving-1: Løs ved faktorisering
- nivå: lett
- regel: produktregelen-for-null, faktorisering-med-nullpunktene

#### a)
Løs likningen $x^2 - 5x + 6 = 0$.

##### Hint
Finn to tall med produkt $6$ og sum $-5$.

##### Løsning
$$x^2 - 5x + 6 = (x - 2)(x - 3) = 0 \quad\Rightarrow\quad x = 2 \text{ eller } x = 3$$

##### Svar
løsninger: 2; 3

### oving-2: abc-formelen og diskriminanten
- nivå: middels
- regel: abc-formelen, diskriminanten

#### a)
Løs likningen $2x^2 + 3x - 2 = 0$.

##### Hint
Bruk abc-formelen med $a = 2$, $b = 3$ og $c = -2$.

##### Løsning
$$x = \frac{-3 \pm \sqrt{9 + 16}}{4} = \frac{-3 \pm 5}{4}$$
$$x = \frac{1}{2} \quad\text{eller}\quad x = -2$$

##### Svar
løsninger: 1/2; -2

#### b)
Hvor mange løsninger har likningen $x^2 - 4x + 7 = 0$?

##### Hint
Regn ut diskriminanten.

##### Løsning
$$D = (-4)^2 - 4 \cdot 1 \cdot 7 = 16 - 28 = -12 < 0$$
Likningen har ingen reelle løsninger. Grafen til $x^2 - 4x + 7$ ligger helt over $x$-aksen.

##### Svar
tall: 0

## Flervalg
### flervalg-1
- regel: abc-formelen

Løs likningen $x^2 - 6x + 7 = 0$.

- [x] $x = 3 \pm \sqrt{2}$
  Riktig. $a = 1$, $b = -6$ og $c = 7$ gir $x = \frac{6 \pm \sqrt{36 - 28}}{2} = \frac{6 \pm 2\sqrt{2}}{2} = 3 \pm \sqrt{2}$.
- [ ] $x = 6 \pm \sqrt{2}$
  Du har delt bare rota på $2a$. Hele telleren skal deles: $\frac{6 \pm 2\sqrt{2}}{2} = 3 \pm \sqrt{2}$.
- [ ] $x = -3 \pm \sqrt{2}$
  Telleren starter med $-b$. Med $b = -6$ er $-b = 6$, ikke $-6$.
- [ ] Likningen har ingen reelle løsninger.
  Du har regnet $b^2 = -36$. Men $(-6)^2 = 36$, så tallet under rota er $36 - 28 = 8 > 0$.

### flervalg-2
- regel: diskriminanten

Hva er diskriminanten til $2x^2 + 5x - 3 = 0$?

- [x] $D = 49$
  Riktig. $D = 5^2 - 4 \cdot 2 \cdot (-3) = 25 + 24 = 49$.
- [ ] $D = 1$
  Du har mistet fortegnet til $c$. Med $c = -3$ blir $-4ac = +24$, så $D = 25 + 24$.
- [ ] $D = 29$
  Du har brukt $b$ i stedet for $b^2$. Det første leddet er $5^2 = 25$.
- [ ] $D = 37$
  Du har glemt $a$ i $4ac$. Det skal være $4 \cdot 2 \cdot (-3) = -24$, ikke $4 \cdot (-3) = -12$.

### flervalg-3
- regel: diskriminanten

For hvilke verdier av $k$ har $x^2 + kx + 9 = 0$ nøyaktig én løsning?

- [x] $k = -6$ eller $k = 6$
  Riktig. Én løsning betyr $D = 0$: $k^2 - 4 \cdot 1 \cdot 9 = k^2 - 36 = 0$, så $k = \pm 6$.
- [ ] Bare $k = 6$
  $k^2 = 36$ har to løsninger. Også $k = -6$ gir $D = 0$, for $(-6)^2 = 36$.
- [ ] $k = -3$ eller $k = 3$
  Du har glemt $4a$ i diskriminanten. Den er $k^2 - 4 \cdot 1 \cdot 9 = k^2 - 36$, ikke $k^2 - 9$.
- [ ] $k = 36$
  Du har funnet $k^2 = 36$, men ikke tatt kvadratroten. Da er $D = 36^2 - 36 > 0$, og likningen har to løsninger.

### flervalg-4
- regel: produktregelen-for-null

Løs likningen $(x - 2)(x - 5) = 4$.

- [x] $x = 1$ eller $x = 6$
  Riktig. Multipliser ut og flytt 4 over: $x^2 - 7x + 6 = 0$, altså $(x - 1)(x - 6) = 0$.
- [ ] $x = 6$ eller $x = 9$
  Du har satt hver faktor lik 4. Produktregelen gjelder bare når høyre side er 0. Sjekk: $(9 - 2)(9 - 5) = 28$, ikke 4.
- [ ] $x = 2$ eller $x = 5$
  Det er løsningene av $(x - 2)(x - 5) = 0$. Her er høyre side 4, så du må flytte den over først.
- [ ] $x = -1$ eller $x = -6$
  Fortegnsfeil i faktoriseringen. $x^2 - 7x + 6 = (x - 1)(x - 6)$, som er null for $x = 1$ og $x = 6$.

### flervalg-5
- regel: produktregelen-for-null

Løs likningen $3x^2 = 12x$.

- [x] $x = 0$ eller $x = 4$
  Riktig. $3x^2 - 12x = 0$ gir $3x(x - 4) = 0$, så $x = 0$ eller $x = 4$.
- [ ] $x = 4$
  Du har delt på $x$ og mistet løsningen $x = 0$. Sjekk: $3 \cdot 0^2 = 12 \cdot 0$ stemmer.
- [ ] $x = -2$ eller $x = 2$
  Det er løsningene av $x^2 = 4$. Likningen har $12x$ på høyre side, ikke 12. Flytt alt over og sett $3x$ utenfor parentes.
- [ ] $x = 0$ eller $x = -4$
  Fortegnsfeil. $3x(x - 4) = 0$ gir $x - 4 = 0$, altså $x = 4$. Sjekk: $3 \cdot (-4)^2 = 48$, mens $12 \cdot (-4) = -48$.

### flervalg-6
- regel: faktorisering-med-nullpunktene

Faktoriser $2x^2 - 2x - 12$. Nullpunktene til uttrykket er $x = 3$ og $x = -2$.

- [x] $2(x - 3)(x + 2)$
  Riktig. $a(x - x_1)(x - x_2)$ med $a = 2$, $x_1 = 3$ og $x_2 = -2$.
- [ ] $(x - 3)(x + 2)$
  Du har glemt faktoren $a = 2$. $(x - 3)(x + 2) = x^2 - x - 6$, som bare er halvparten av uttrykket.
- [ ] $2(x + 3)(x - 2)$
  Fortegnene er byttet. Nullpunktet $x = 3$ gir faktoren $(x - 3)$, ikke $(x + 3)$.
- [ ] $(2x - 3)(x + 2)$
  Faktoren 2 hører til hele uttrykket, ikke bare $x$. Multipliser ut: $(2x - 3)(x + 2) = 2x^2 + x - 6$.

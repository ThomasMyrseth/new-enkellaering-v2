---
tittel: Andregradsfunksjoner
rekkefølge: 2
---
En andregradsfunksjon har en parabel som graf. Parabelen har enten et bunnpunkt eller et toppunkt, og den er symmetrisk om en loddrett linje gjennom dette punktet.

## Regler
- **Andregradsfunksjon** ($a \neq 0$): $$f(x) = ax^2 + bx + c$$

  En andregradsfunksjon har et ledd med $x^2$. Tallene $a$, $b$ og $c$ bestemmer hvordan grafen ser ut. $a$ står foran $x^2$, $b$ står foran $x$, og $c$ står alene. Kravet $a \neq 0$ betyr at $a$ ikke kan være null. Da ville $x^2$-leddet forsvunnet, og funksjonen ville blitt lineær.

  Grafen er en buet kurve som kalles en parabel. Den blir buet fordi $x^2$ vokser raskere og raskere når $x$ blir større.

  Eksempel: $f(x) = x^2 - 4x + 3$ har $a = 1$, $b = -4$ og $c = 3$.

  $$f(2) = 2^2 - 4 \cdot 2 + 3 = 4 - 8 + 3 = -1$$

  Vanlig feil: å glemme fortegnet. I $x^2 - 4x + 3$ er $b = -4$, ikke $4$. En annen feil er å regne $(-3)^2$ som $-9$. Det riktige er $9$, så bruk parentes på kalkulatoren når du setter inn negative tall.
- **Bunnpunkt eller toppunkt**: $$a > 0 \Rightarrow \text{bunnpunkt}, \qquad a < 0 \Rightarrow \text{toppunkt}$$

  Fortegnet til $a$ bestemmer om parabelen åpner seg oppover eller nedover. Er $a$ positiv, ser grafen ut som en U eller et smilefjes, og den har et laveste punkt. Det kalles bunnpunkt. Er $a$ negativ, er grafen en snudd U, og den har et høyeste punkt. Det kalles toppunkt.

  Hvorfor? Når $x$ er langt fra null, er $x^2$ et stort positivt tall. Er $a$ positiv, blir $ax^2$ stort og positivt i begge ender, så grafen går opp på begge sider. Er $a$ negativ, går grafen ned på begge sider.

  Eksempel: $f(x) = -2x^2 + 8x$ har $a = -2$, så grafen har et toppunkt. Høyden til en ball som kastes opp, har også negativ $a$, fordi ballen når en største høyde og faller ned igjen.

  Vanlig feil: å se på $b$ eller $c$ for å avgjøre dette. Det er bare fortegnet til $a$ som teller.
- **Symmetrilinjen**: $$x = -\frac{b}{2a}$$

  Symmetrilinjen er en loddrett linje som deler parabelen i to like halvdeler. Den ene siden er et speilbilde av den andre. Bunnpunktet eller toppunktet ligger alltid på denne linjen.

  Formelen gir $x$-verdien til bunnpunktet eller toppunktet. For å finne $y$-verdien setter du denne $x$-verdien inn i funksjonen.

  Eksempel: $f(x) = x^2 - 4x + 3$ har $a = 1$ og $b = -4$.

  $$x = -\frac{-4}{2 \cdot 1} = 2$$

  $f(2) = -1$, så bunnpunktet er $(2, -1)$.

  Eksempel med negativ $a$: $g(x) = -2x^2 + 8x - 3$ gir $x = -\frac{8}{2 \cdot (-2)} = 2$, og $g(2) = -8 + 16 - 3 = 5$. Toppunktet er $(2, 5)$.

  Vanlig feil: å glemme minus foran brøken, eller fortegnet til $b$. Med $b = -4$ blir $-\frac{-4}{2} = 2$, ikke $-2$. Husk også å dele på $2a$, ikke bare på $2$.
- **Skjæring med $y$-aksen**: $$f(0) = c$$

  Grafen skjærer $y$-aksen der $x = 0$. Setter du inn $x = 0$, blir både $ax^2$ og $bx$ null. Bare $c$ er igjen. Derfor skjærer grafen $y$-aksen i punktet $(0, c)$.

  Du kan altså lese av skjæringspunktet direkte fra funksjonsuttrykket, uten å regne.

  Eksempel: $f(x) = 2x^2 - 3x - 5$ skjærer $y$-aksen i $(0, -5)$.

  I praktiske oppgaver er $c$ ofte startverdien. Er $h(t)$ høyden til en ball etter $t$ sekunder, er $c$ høyden ballen ble kastet fra.

  Vanlig feil: å blande skjæringen med $y$-aksen og nullpunktene. Nullpunktene er der grafen skjærer $x$-aksen, altså der $f(x) = 0$. De finner du ikke ved å lese av $c$.

## Nøkkelpunkter
- I GeoGebra finner du nullpunktene med Nullpunkt(f) og toppunkt eller bunnpunkt med Ekstremalpunkt(f).

  På del 2 av eksamen kan du bruke GeoGebra til å finne viktige punkter på grafen. Nullpunktene er der grafen skjærer $x$-aksen, altså der $f(x) = 0$. Et ekstremalpunkt er et toppunkt eller et bunnpunkt.

  Slik gjør du det:

  1. Skriv funksjonen i algebrafeltet, for eksempel `f(x) = x^2 - 4x + 3`.
  2. Skriv `Nullpunkt(f)`. GeoGebra viser punktene der grafen skjærer $x$-aksen.
  3. Skriv `Ekstremalpunkt(f)`. GeoGebra viser toppunktet eller bunnpunktet.

  Eksempel: for $f(x) = x^2 - 4x + 3$ gir `Nullpunkt(f)` punktene $(1, 0)$ og $(3, 0)$. `Ekstremalpunkt(f)` gir bunnpunktet $(2, -1)$.

  Skriv i svaret hvilke kommandoer du brukte, og forklar hva punktene betyr i oppgaven. For en ball kan et nullpunkt bety tidspunktet da ballen treffer bakken.

  Vanlig feil: å bare skrive av koordinatene uten å svare på det oppgaven spør om.
- Nullpunktene ligger like langt fra symmetrilinjen på hver sin side.

  Parabelen er symmetrisk om symmetrilinjen. Derfor ligger de to nullpunktene like langt fra linjen, ett på hver side. Symmetrilinjen ligger midt mellom nullpunktene.

  Det kan du bruke på to måter. Kjenner du begge nullpunktene, finner du symmetrilinjen som gjennomsnittet av dem. Kjenner du ett nullpunkt og symmetrilinjen, finner du det andre nullpunktet ved å gå like langt på den andre siden.

  Eksempel 1: nullpunktene er $x = 1$ og $x = 3$. Symmetrilinjen er $x = \frac{1 + 3}{2} = 2$.

  Eksempel 2: symmetrilinjen er $x = 4$, og ett nullpunkt er $x = 1$. Det ligger $3$ til venstre for linjen. Det andre nullpunktet ligger $3$ til høyre, altså i $x = 7$. Sjekk med $f(x) = x^2 - 8x + 7$: $f(7) = 49 - 56 + 7 = 0$.

  Vanlig feil: å regne feil med negative tall. Nullpunktene $-2$ og $6$ gir symmetrilinjen $x = \frac{-2 + 6}{2} = 2$.
- Andregradsfunksjoner beskriver for eksempel høyden til en ball over tid, eller arealet av et rektangel som funksjon av en sidelengde.

  Andregradsfunksjoner passer når noe først øker og så minker, eller først minker og så øker. Da har grafen et toppunkt eller et bunnpunkt, og det er ofte det oppgaven spør etter.

  En ball som kastes opp, stiger først fort, så saktere, og faller så ned igjen. Høyden som funksjon av tid blir en parabel med toppunkt. Toppunktet gir når ballen er høyest, og hvor høy den er.

  Arealet av et rektangel kan også bli en andregradsfunksjon. Eksempel: et rektangel har omkrets $20$ m. Er den ene siden $x$, er den andre $10 - x$. Arealet er

  $$A(x) = x(10 - x) = -x^2 + 10x$$

  Symmetrilinjen er $x = -\frac{10}{2 \cdot (-1)} = 5$. Det største arealet er $A(5) = 25 \text{ m}^2$. Da er rektangelet et kvadrat.

  Vanlig feil: å bruke verdier som ikke gir mening. Tid kan ikke være negativ, og en side kan ikke være negativ. Her må $x$ ligge mellom $0$ og $10$.
- Lag en verditabell med $x$-verdier på begge sider av symmetrilinjen når du tegner for hånd.

  Når du skal tegne en parabel for hånd, trenger du punkter på begge sider av bunnpunktet eller toppunktet. Ellers får du bare med halve grafen.

  Slik gjør du det:

  1. Finn symmetrilinjen med $x = -\frac{b}{2a}$.
  2. Velg $x$-verdien på symmetrilinjen, og to eller tre verdier på hver side.
  3. Regn ut $f(x)$ for hver verdi og sett punktene inn i koordinatsystemet.
  4. Tegn en jevn, buet kurve gjennom punktene.

  Eksempel: $f(x) = x^2 - 4x + 3$ har symmetrilinjen $x = 2$.

  | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
  |---|---|---|---|---|---|
  | $f(x)$ | $3$ | $0$ | $-1$ | $0$ | $3$ |

  Tabellen viser symmetrien: $x = 1$ og $x = 3$ gir samme verdi, og det gjør $x = 0$ og $x = 4$ også.

  Vanlig feil: å trekke rette streker mellom punktene. En parabel er rund, også nær bunnpunktet.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Undersøk en parabel
- nivå: middels
- regel: symmetrilinjen, bunnpunkt-eller-toppunkt, skjaering-med-y-aksen

#### a)
Funksjonen $f$ er gitt ved $f(x) = x^2 - 6x + 5$. Finn symmetrilinjen, bunnpunktet, nullpunktene og skjæringspunktet med $y$-aksen.

##### Hint
Symmetrilinjen er $x = -\frac{b}{2a}$. For nullpunktene: finn to tall med produkt 5 og sum $-6$.

##### Løsning
Symmetrilinjen: $x = -\frac{-6}{2 \cdot 1} = 3$. Bunnpunktet er $(3, f(3)) = (3, -4)$.
Nullpunkter: $x^2 - 6x + 5 = (x - 1)(x - 5) = 0$ gir $x = 1$ og $x = 5$.
Skjæring med $y$-aksen: $f(0) = 5$, altså punktet $(0, 5)$.

##### Svar
[symmetrilinjen x =] tall: 3
[bunnpunkt, x] tall: 3
[bunnpunkt, y] tall: -4
[nullpunkter] løsninger: 1; 5
[skjæring med y-aksen, y] tall: 5

### oving-4: Ballkast
- nivå: vanskelig
- regel: symmetrilinjen, bunnpunkt-eller-toppunkt, skjaering-med-y-aksen

#### a)
Høyden til en ball er $h(t) = -5t^2 + 20t + 1{,}5$ meter, der $t$ er antall sekunder etter kastet. Når er ballen høyest, og hvor høyt er den da?

##### Hint
Toppunktet ligger på symmetrilinjen $t = -\frac{b}{2a}$.

##### Løsning
$$t = -\frac{20}{2 \cdot (-5)} = 2$$
$$h(2) = -5 \cdot 4 + 20 \cdot 2 + 1{,}5 = 21{,}5$$
Ballen er høyest etter 2 sekunder, 21,5 m over bakken.

##### Svar
[tid (s)] tall: 2
[høyde (m)] tall: 21,5

#### b)
Når er ballen tilbake i samme høyde som den ble kastet fra?

##### Hint
Ballen ble kastet fra høyden $h(0) = 1{,}5$. Løs $h(t) = 1{,}5$.

##### Løsning
$$-5t^2 + 20t + 1{,}5 = 1{,}5 \quad\Rightarrow\quad -5t(t - 4) = 0$$
$t = 0$ er kastøyeblikket, så ballen er tilbake i samme høyde etter 4 sekunder. Det stemmer med symmetrien: 2 sekunder opp og 2 sekunder ned.

##### Svar
[tid (s)] tall: 4

## Flervalg
### flervalg-1
- regel: andregradsfunksjon

Funksjonen er $f(x) = x^2 - 3x + 2$. Regn ut $f(-2)$.

- [x] $12$
  Riktig. $f(-2) = (-2)^2 - 3 \cdot (-2) + 2 = 4 + 6 + 2 = 12$.
- [ ] $4$
  Du har regnet $(-2)^2$ som $-4$. Minus ganger minus gir pluss: $(-2)^2 = 4$.
- [ ] $0$
  Du har regnet $-3 \cdot (-2)$ som $-6$. Det gir $+6$.
- [ ] $-8$
  Du har gjort to fortegnsfeil: $(-2)^2 = 4$ og $-3 \cdot (-2) = 6$. Bruk parentes rundt $-2$ på kalkulatoren.

### flervalg-2
- regel: andregradsfunksjon

Hva er $b$ i $f(x) = 2x^2 - 5x + 1$?

- [x] $b = -5$
  Riktig. $b$ er tallet foran $x$, med fortegn. Her står det $-5x$.
- [ ] $b = 5$
  Du har glemt fortegnet. Leddet er $-5x$, så $b = -5$.
- [ ] $b = 2$
  $2$ står foran $x^2$. Det er $a$.
- [ ] $b = 1$
  $1$ står alene. Det er $c$.

### flervalg-3
- regel: bunnpunkt-eller-toppunkt

Har grafen til $f(x) = -x^2 + 4x + 5$ et bunnpunkt eller et toppunkt?

- [x] Et toppunkt, fordi $a = -1 < 0$
  Riktig. Bare fortegnet til $a$ avgjør. Negativ $a$ gir en parabel som åpner seg nedover.
- [ ] Et bunnpunkt, fordi $c = 5 > 0$
  $c$ sier bare hvor grafen skjærer $y$-aksen. Det er fortegnet til $a$ som teller, og $a = -1$.
- [ ] Et bunnpunkt, fordi $b = 4 > 0$
  $b$ avgjør ikke om parabelen åpner seg opp eller ned. Se på $a = -1$, som er negativ.
- [ ] Både et bunnpunkt og et toppunkt
  En parabel har bare ett av dem. Med $a < 0$ har den et toppunkt.

### flervalg-4
- regel: symmetrilinjen

Finn symmetrilinjen til $f(x) = x^2 - 6x + 8$.

- [x] $x = 3$
  Riktig. $x = -\frac{b}{2a} = -\frac{-6}{2 \cdot 1} = 3$.
- [ ] $x = -3$
  Du har mistet et fortegn. Med $b = -6$ blir $-\frac{-6}{2} = +3$.
- [ ] $x = 6$
  Du har glemt å dele på $2a$. $-\frac{-6}{2 \cdot 1} = 3$.
- [ ] $x = 4$
  Du har brukt $c = 8$ i stedet for $b$. Symmetrilinjen bruker $b$ og $a$.

### flervalg-5
- regel: symmetrilinjen, bunnpunkt-eller-toppunkt

Finn toppunktet til $h(x) = -x^2 + 6x - 5$.

- [x] $(3, 4)$
  Riktig. $x = -\frac{6}{2 \cdot (-1)} = 3$ og $h(3) = -9 + 18 - 5 = 4$.
- [ ] $(-3, -32)$
  Du har glemt fortegnet til $a$. $2a = -2$, så $x = -\frac{6}{-2} = 3$.
- [ ] $(3, 22)$
  Du har regnet $-3^2$ som $+9$. Potensen regnes før minus: $-3^2 = -9$, og $h(3) = 4$.
- [ ] $(6, -5)$
  Du har glemt å dele på $2$. $x = -\frac{b}{2a} = 3$, ikke $6$.

### flervalg-6
- regel: symmetrilinjen

En parabel har nullpunktene $x = -2$ og $x = 6$. Hvor ligger symmetrilinjen?

- [x] $x = 2$
  Riktig. Symmetrilinjen ligger midt mellom nullpunktene: $x = \frac{-2 + 6}{2} = 2$.
- [ ] $x = 4$
  $4$ er halve avstanden mellom nullpunktene. Linjen ligger $4$ til høyre for $-2$, altså i $x = 2$.
- [ ] $x = 3$
  Du har bare delt $6$ på $2$. Ta med begge nullpunktene: $\frac{-2 + 6}{2} = 2$.
- [ ] $x = -4$
  Du har regnet $\frac{-2 - 6}{2}$. Legg sammen nullpunktene: $\frac{-2 + 6}{2} = 2$.

### flervalg-7
- regel: skjaering-med-y-aksen

Hvor skjærer grafen til $f(x) = 2x^2 - 3x - 5$ $y$-aksen?

- [x] $(0, -5)$
  Riktig. På $y$-aksen er $x = 0$, og $f(0) = c = -5$.
- [ ] $(-1, 0)$
  Det er et nullpunkt, der grafen skjærer $x$-aksen: $f(-1) = 2 + 3 - 5 = 0$. På $y$-aksen er $x = 0$.
- [ ] $(0, 2)$
  $2$ er $a$. Setter du inn $x = 0$, blir både $2x^2$ og $-3x$ null, og bare $c = -5$ er igjen.
- [ ] $(0, 5)$
  Du har mistet fortegnet. $c = -5$.

### flervalg-8
- regel: symmetrilinjen, bunnpunkt-eller-toppunkt

En ball har høyden $h(t) = -5t^2 + 10t + 2$ meter etter $t$ sekunder. Hvor høyt kommer ballen?

- [x] $7$ m
  Riktig. $t = -\frac{10}{2 \cdot (-5)} = 1$ og $h(1) = -5 + 10 + 2 = 7$ m.
- [ ] $2$ m
  $2$ m er høyden ballen kastes fra, $h(0)$. Den høyeste høyden er i toppunktet.
- [ ] $1$ m
  $t = 1$ er tidspunktet da ballen er høyest. Høyden finner du ved å regne ut $h(1) = 7$.
- [ ] $17$ m
  Du har brukt $+5$ i stedet for $-5$: $5 + 10 + 2$. Leddet er $-5t^2$, så $h(1) = 7$.

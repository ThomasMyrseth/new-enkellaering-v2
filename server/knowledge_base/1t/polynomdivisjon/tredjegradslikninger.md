---
tittel: Tredjegradslikninger
rekkefølge: 2
---
En tredjegradslikning løser vi uten hjelpemidler ved å gjette én løsning, dele med polynomdivisjon og løse andregradslikningen som blir igjen.

## Regler
- **Heltallige løsninger** ($P(x) = x^3 + bx^2 + cx + d$ med heltallige koeffisienter): $$P(a) = 0 \text{ og } a \text{ heltall} \quad\Rightarrow\quad a \text{ går opp i } d$$

  Er $a$ en heltallig løsning, er $a^3 + ba^2 + ca + d = 0$. Flytt $d$ over, og sett $a$ utenfor parentes:

  $$d = -a(a^2 + ba + c)$$

  Parentesen er et helt tall, så $d$ er $a$ ganger et helt tall. Altså går $a$ opp i $d$. Det gir en kort liste med kandidater.

  Fremgangsmåte: List opp alle hele tall som går opp i $d$, både positive og negative. Sett dem inn i $P(x)$ til du finner en som gir 0.

  Eksempel: $x^3 + 2x^2 - 5x - 6 = 0$. Kandidatene er $\pm 1$, $\pm 2$, $\pm 3$ og $\pm 6$. Prøv $x = -1$:

  $$P(-1) = -1 + 2 + 5 - 6 = 0$$

  Vanlig feil: å glemme de negative kandidatene. Husk også at regelen krever at koeffisienten foran $x^3$ er 1.
- **Faktorisering etter én løsning** ($P(a) = 0$): $$P(x) = (x - a) \cdot Q(x), \quad Q \text{ av andre grad}$$

  Når du har funnet én løsning $a$, sier faktorsetningen at $x - a$ er en faktor. Polynomdivisjon gir den andre faktoren $Q(x)$. Den har grad 2, så du løser $Q(x) = 0$ med abc-formelen eller faktorisering. Produktregelen gir da alle løsningene.

  Fremgangsmåte:

  1. Finn $a$ med $P(a) = 0$.
  2. Regn ut $P(x) : (x - a) = Q(x)$.
  3. Løs $Q(x) = 0$.
  4. Svar med alle løsningene: $a$ og løsningene av $Q(x) = 0$.

  Eksempel: $x^3 + 2x^2 - 5x - 6 = 0$ har løsningen $x = -1$.

  $$(x^3 + 2x^2 - 5x - 6) : (x + 1) = x^2 + x - 6 = (x + 3)(x - 2)$$

  Løsningene er $x = -3$, $x = -1$ og $x = 2$.

  Vanlig feil: å glemme den første løsningen $a$ i svaret og bare oppgi løsningene av $Q(x) = 0$.
- **Fullstendig faktorisering** (løsninger $x_1, x_2, x_3$): $$ax^3 + bx^2 + cx + d = a(x - x_1)(x - x_2)(x - x_3)$$

  Har et tredjegradspolynom tre nullpunkter, kan det skrives som et produkt av tre førstegradsfaktorer. Hver faktor $x - x_i$ er null i sitt nullpunkt. Tallet $a$ foran er koeffisienten til $x^3$. Den må være med, slik at leddet med høyest grad blir riktig.

  Bruk formen til å løse ulikheter, til å skissere grafen og til å lage et polynom med gitte nullpunkter.

  Eksempel: $2x^3 - 3x^2 - 11x + 6 = 0$ har løsningene $x = 3$, $x = \frac{1}{2}$ og $x = -2$. Derfor er

  $$2x^3 - 3x^2 - 11x + 6 = 2(x - 3)\left(x - \frac{1}{2}\right)(x + 2) = (x - 3)(2x - 1)(x + 2)$$

  Ikke alle tredjegradspolynomer har tre nullpunkter. Da blir en andregradsfaktor uten nullpunkter stående.

  Vanlig feil: å glemme $a$. $(x - 3)\left(x - \frac{1}{2}\right)(x + 2)$ har riktige nullpunkter, men er bare halvparten av polynomet.

## Nøkkelpunkter
- Prøv små tall først: $\pm 1$, $\pm 2$, $\pm 3$. Når ledende koeffisient ikke er 1, kan også brøker som $\frac{1}{2}$ være løsninger.

  Oppgaver uten hjelpemidler er laget slik at en løsning er lett å finne. Den er nesten alltid et lite helt tall. Prøv $\pm 1$ først. $P(1)$ er summen av koeffisientene, så den går raskt å regne ut.

  Når koeffisienten foran $x^3$ ikke er 1, kan en løsning også være en brøk. Da går telleren opp i konstantleddet, og nevneren går opp i koeffisienten foran $x^3$.

  Eksempel: $2x^3 + x^2 - 5x + 2 = 0$. $P(1) = 2 + 1 - 5 + 2 = 0$, så $x = 1$ er en løsning. Divisjon gir

  $$(2x^3 + x^2 - 5x + 2) : (x - 1) = 2x^2 + 3x - 2 = (2x - 1)(x + 2)$$

  Løsningene er $x = 1$, $x = \frac{1}{2}$ og $x = -2$. Her er $\frac{1}{2}$ en brøkløsning.

  Vanlig feil: å gi opp når ingen hele tall virker. Prøv brøker som $\pm\frac{1}{2}$ når koeffisienten foran $x^3$ er 2.
- En tredjegradsfunksjon med positiv ledende koeffisient går fra $-\infty$ til $+\infty$. Den har minst ett nullpunkt.

  For store verdier av $x$ er det $x^3$-leddet som bestemmer. Med positiv koeffisient er $ax^3$ svært negativt når $x$ er stor og negativ, og svært positivt når $x$ er stor og positiv. Grafen kommer altså nedenfra til venstre og går opp til høyre. Da må den krysse $x$-aksen minst én gang. Med negativ koeffisient er det omvendt, og konklusjonen er den samme.

  En tredjegradslikning har derfor alltid minst én og høyst tre reelle løsninger.

  Eksempel: $P(x) = x^3 + x - 5$ har $P(1) = -3 < 0$ og $P(2) = 5 > 0$. Grafen krysser $x$-aksen mellom 1 og 2. Løsningen er ikke et helt tall, men den finnes, og du kan finne den med halveringsmetoden.

  Vanlig feil: å skrive at en tredjegradslikning ikke har løsning fordi ingen små hele tall virker.
- Skjæringen med $y$-aksen er konstantleddet $d$. Kombinert med nullpunktene og fortegnet på $x^3$-leddet kan du skissere grafen.

  Setter du inn $x = 0$, blir alle ledd med $x$ null, og bare $d$ står igjen. Grafen skjærer derfor $y$-aksen i $(0, d)$. Sammen med nullpunktene og fortegnet til $x^3$-leddet har du nok til en skisse.

  Fremgangsmåte:

  1. Marker nullpunktene på $x$-aksen.
  2. Marker $(0, d)$ på $y$-aksen.
  3. Start fra venstre: nedenfra hvis $x^3$-leddet er positivt, ovenfra hvis det er negativt.
  4. Kryss aksen i hvert nullpunkt, og gå gjennom $(0, d)$.

  Eksempel: $f(x) = x^3 + 2x^2 - 5x - 6 = (x + 3)(x + 1)(x - 2)$. Grafen kommer nedenfra, krysser i $-3$, går over aksen og krysser i $-1$. Så går den gjennom $(0, -6)$, krysser i $2$ og går opp.

  Du kan bruke det samme til å avgjøre om en gitt graf kan høre til funksjonen.

  Vanlig feil: å tegne grafen gjennom origo fordi du glemmer konstantleddet.
- På del 2 kan du løse likningen med CAS, men vis hvilken kommando du bruker.

  Med CAS kan du løse tredjegradslikninger direkte, også når løsningene ikke er hele tall. Du må likevel vise hva du har gjort, slik at sensor kan følge løsningen.

  Fremgangsmåte:

  1. Skriv likningen inn i CAS.
  2. Bruk `Løs(<likning>)`.
  3. Ta med et skjermbilde, eller skriv av linjen.
  4. Skriv svaret i en setning, med alle løsningene.

  Eksempel: `Løs(x^3 - 7x + 6 = 0)` gir $x = -3$, $x = 1$ og $x = 2$. Svar: «Likningen har løsningene $x = -3$, $x = 1$ og $x = 2$.»

  Vanlig feil: å bare skrive svaret uten kommandoen. Da ser ikke sensor hvordan du fant det.

## Eksamensoppgaver
### eksamen-2: Tredjegradslikning med en brøkløsning
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 3
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING
- regel: faktorisering-etter-en-losning

#### a)
Løs likningen $$2x^3 - 3x^2 - 11x + 6 = 0$$

##### Hint
Prøv $x = 3$. Del så med $x - 3$.

##### Løsning
$P(3) = 54 - 27 - 33 + 6 = 0$, så $x - 3$ er en faktor.
$$(2x^3 - 3x^2 - 11x + 6) : (x - 3) = 2x^2 + 3x - 2$$
$$2x^2 + 3x - 2 = 0 \quad\Rightarrow\quad x = \frac{-3 \pm 5}{4}$$
Løsningene er $x = 3$, $x = \frac{1}{2}$ og $x = -2$.

##### Svar
løsninger: 3; 1/2; -2

### eksamen-3: Løs likningen og beskriv grafen
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: heltallige-losninger, faktorisering-etter-en-losning

#### a)
Løs likningen $$x^3 - 4x^2 - 11x + 30 = 0$$

##### Hint
Løsningene er heltall som går opp i 30. Prøv $x = 2$.

##### Løsning
$P(2) = 8 - 16 - 22 + 30 = 0$.
$$(x^3 - 4x^2 - 11x + 30) : (x - 2) = x^2 - 2x - 15 = (x - 5)(x + 3)$$
Løsningene er $x = -3$, $x = 2$ og $x = 5$.

##### Svar
løsninger: -3; 2; 5

#### b)
Funksjonen $f$ er gitt ved $f(x) = x^3 - 4x^2 - 11x + 30$. Hvilke kjennetegn må grafen til $f$ ha? Begrunn svaret.

##### Hint
Bruk nullpunktene fra a), konstantleddet og fortegnet foran $x^3$.

##### Løsning
- Grafen skjærer $x$-aksen i $x = -3$, $x = 2$ og $x = 5$.
- Grafen skjærer $y$-aksen i $(0, 30)$.
- Leddet $x^3$ har positiv koeffisient, så grafen kommer nedenfra til venstre og går opp til høyre.

En graf som mangler ett av disse kjennetegnene, kan ikke være grafen til $f$.

##### Svar
tekst

## Øvingsoppgaver
### oving-3: Tre heltallige løsninger
- nivå: middels
- regel: heltallige-losninger, faktorisering-etter-en-losning

#### a)
Løs likningen $x^3 - 6x^2 + 11x - 6 = 0$.

##### Hint
Summen av koeffisientene er 0. Hva betyr det for $P(1)$?

##### Løsning
$P(1) = 1 - 6 + 11 - 6 = 0$, så $x - 1$ er en faktor.
$$(x^3 - 6x^2 + 11x - 6) : (x - 1) = x^2 - 5x + 6 = (x - 2)(x - 3)$$
Løsningene er $x = 1$, $x = 2$ og $x = 3$.

##### Svar
løsninger: 1; 2; 3

## Flervalg
### flervalg-1
- regel: heltallige-losninger

Hvilken liste inneholder alle mulige heltallige løsninger av $x^3 - 4x^2 + x + 6 = 0$?

- [x] $\pm 1$, $\pm 2$, $\pm 3$ og $\pm 6$
  Riktig. En heltallig løsning går opp i konstantleddet $d = 6$, og den kan være negativ. (Løsningene er $-1$, $2$ og $3$.)
- [ ] $1$, $2$, $3$ og $6$
  Du har glemt de negative kandidatene. Her er $x = -1$ en løsning: $-1 - 4 - 1 + 6 = 0$.
- [ ] $\pm 1$, $\pm 2$ og $\pm 4$
  Du har brukt tallene som går opp i $4$, koeffisienten foran $x^2$. Kandidatene går opp i konstantleddet $6$.
- [ ] $\pm 1$ og $\pm 6$
  Du har glemt $\pm 2$ og $\pm 3$. Alle hele tall som går opp i 6, er kandidater.

### flervalg-2
- regel: faktorisering-etter-en-losning

$x = -1$ er en løsning av $x^3 - x^2 - 10x - 8 = 0$. Hva er alle løsningene?

- [x] $x = -2$, $x = -1$ og $x = 4$
  Riktig. $(x^3 - x^2 - 10x - 8) : (x + 1) = x^2 - 2x - 8 = (x - 4)(x + 2)$.
- [ ] $x = -2$ og $x = 4$
  Du har glemt den første løsningen $x = -1$. Den hører med i svaret.
- [ ] $x = -4$, $x = -1$ og $x = 2$
  Fortegnsfeil i faktoriseringen. $x^2 - 2x - 8 = (x - 4)(x + 2)$, som er null for $x = 4$ og $x = -2$.
- [ ] $x = -2$, $x = 1$ og $x = 4$
  Faktoren for løsningen $x = -1$ er $x + 1$, men løsningen er fortsatt $x = -1$. Sjekk: $P(1) = 1 - 1 - 10 - 8 = -18$.

### flervalg-3
- regel: fullstendig-faktorisering

Nullpunktene til $3x^3 - 3x^2 - 12x + 12$ er $x = -2$, $x = 1$ og $x = 2$. Hva er den fullstendige faktoriseringen?

- [x] $3(x + 2)(x - 1)(x - 2)$
  Riktig. $a(x - x_1)(x - x_2)(x - x_3)$ med $a = 3$.
- [ ] $(x + 2)(x - 1)(x - 2)$
  Du har glemt $a = 3$. Dette produktet er $x^3 - x^2 - 4x + 4$, en tredjedel av polynomet.
- [ ] $3(x - 2)(x + 1)(x + 2)$
  Fortegnene er feil. Nullpunktet $x = 1$ gir faktoren $(x - 1)$, ikke $(x + 1)$.
- [ ] $(3x + 2)(x - 1)(x - 2)$
  Faktoren 3 hører til hele produktet, ikke bare $x$ i første parentes. $(3x + 2)$ er null for $x = -\frac{2}{3}$, ikke for $x = -2$.

### flervalg-4
- regel: faktorisering-etter-en-losning

$x = 1$ er en løsning av $2x^3 - 5x^2 + x + 2 = 0$. Hva er alle løsningene?

- [x] $x = -\frac{1}{2}$, $x = 1$ og $x = 2$
  Riktig. $(2x^3 - 5x^2 + x + 2) : (x - 1) = 2x^2 - 3x - 2 = (2x + 1)(x - 2)$.
- [ ] $x = 1$ og $x = 2$
  Du har bare lett etter heltall. Når koeffisienten foran $x^3$ er 2, kan en løsning være en brøk. $2x + 1 = 0$ gir $x = -\frac{1}{2}$.
- [ ] $x = -2$, $x = \frac{1}{2}$ og $x = 1$
  Fortegnsfeil i faktoriseringen. $(2x - 1)(x + 2) = 2x^2 + 3x - 2$, ikke $2x^2 - 3x - 2$.
- [ ] $x = -2$, $x = -1$ og $x = \frac{1}{2}$
  Du har byttet fortegn på alle løsningene. Sjekk: $P(-1) = -2 - 5 - 1 + 2 = -6 \neq 0$.

### flervalg-5
- regel: heltallige-losninger, faktorisering-etter-en-losning

Løs likningen $x^3 + 3x^2 - 4 = 0$.

- [x] $x = -2$ og $x = 1$
  Riktig. $P(1) = 1 + 3 - 4 = 0$, og $(x^3 + 3x^2 - 4) : (x - 1) = x^2 + 4x + 4 = (x + 2)^2$. Løsningen $x = -2$ er dobbel.
- [ ] $x = 1$
  Du har glemt løsningene av andregradslikningen. $x^2 + 4x + 4 = 0$ gir $x = -2$.
- [ ] $x = -2$, $x = 1$ og $x = 2$
  $x^2 + 4x + 4 = (x + 2)^2$ har bare løsningen $x = -2$. Sjekk: $P(2) = 8 + 12 - 4 = 16$.
- [ ] $x = -1$ og $x = 2$
  Du har byttet fortegn på løsningene. Sjekk: $P(-1) = -1 + 3 - 4 = -2 \neq 0$.

### flervalg-6
- regel: heltallige-losninger

Ingen hele tall er løsninger av $x^3 + x - 5 = 0$. Hva kan du si om likningen?

- [x] Den har minst én løsning, og den ligger mellom 1 og 2.
  Riktig. $P(1) = -3 < 0$ og $P(2) = 5 > 0$. En tredjegradsfunksjon er sammenhengende, så grafen krysser $x$-aksen mellom 1 og 2.
- [ ] Den har ingen løsning.
  En tredjegradslikning har alltid minst én reell løsning. Den trenger ikke å være et helt tall.
- [ ] Den har nøyaktig tre løsninger.
  En tredjegradslikning har høyst tre løsninger, men kan ha færre. Her er $P(x)$ voksende, så den har bare én.
- [ ] Den har en løsning mellom 0 og 1.
  $P(0) = -5$ og $P(1) = -3$ er begge negative, så grafen trenger ikke å krysse aksen der. Fortegnsskiftet er mellom 1 og 2.

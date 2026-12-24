---
tittel: Polynomdivisjon og faktorsetningen
rekkefølge: 1
---
Når vi deler et polynom $P(x)$ på $x - a$, får vi en kvotient og en rest. Er resten 0, er $x - a$ en faktor i $P(x)$.

## Regler
- **Divisjon med rest**: $$P(x) = (x - a) \cdot Q(x) + R$$

  Å dele $P(x)$ på $x - a$ betyr å finne hvor mange ganger $x - a$ går opp i $P(x)$. Svaret er en kvotient $Q(x)$, og det som er til overs, er resten $R$. Kvotienten har én grad lavere enn $P$. Når du deler på et førstegradsuttrykk, er resten alltid et tall.

  Det er det samme som med tall: $17 = 5 \cdot 3 + 2$, der 3 er kvotienten og 2 er resten.

  Eksempel:

  $$x^2 + 3x + 5 = (x - 1)(x + 4) + 9$$

  Her er $Q(x) = x + 4$ og $R = 9$. Kontroll: $(x - 1)(x + 4) = x^2 + 3x - 4$, og $-4 + 9 = 5$.

  Bruk formen når du skal kontrollere en divisjon, og når du skal vise at noe er en faktor. Da er $R = 0$.

  Vanlig feil: å tro at resten kan inneholde $x$. Ved divisjon med $x - a$ er resten et tall. Har «resten» et $x$-ledd, er divisjonen ikke ferdig.
- **Restsetningen**: $$R = P(a)$$

  Resten når du deler $P(x)$ på $x - a$, er funksjonsverdien $P(a)$. Du trenger altså ikke dividere for å finne resten.

  Hvorfor: Sett $x = a$ i $P(x) = (x - a) \cdot Q(x) + R$. Da er $x - a = 0$, og hele produktet forsvinner:

  $$P(a) = 0 \cdot Q(a) + R = R$$

  Eksempel: Finn resten når $P(x) = x^3 - 3x + 4$ deles på $x + 1$. Her er $a = -1$, fordi $x + 1 = x - (-1)$:

  $$P(-1) = -1 + 3 + 4 = 6$$

  Resten er 6.

  Vanlig feil: å bruke feil fortegn på $a$. Ved divisjon med $x + 1$ setter du inn $x = -1$, ikke $x = 1$.
- **Faktorsetningen**: $$P(a) = 0 \quad\Leftrightarrow\quad x - a \text{ er en faktor i } P(x)$$

  Faktorsetningen er restsetningen med rest 0. Er $P(a) = 0$, er resten 0, og divisjonen går opp. Da er $P(x) = (x - a) \cdot Q(x)$, så $x - a$ er en faktor. Det gjelder også motsatt vei: er $x - a$ en faktor, blir produktet 0 når $x = a$.

  Bruk setningen til å finne faktorer ved å prøve verdier, og til å bestemme en ukjent konstant slik at $x - a$ blir en faktor.

  Eksempel: $P(x) = x^3 - 7x + 6$. Prøv $x = 2$:

  $$P(2) = 8 - 14 + 6 = 0$$

  Altså er $x - 2$ en faktor. Med en konstant: Skal $x - 1$ være en faktor i $x^3 + kx - 4$, må $1 + k - 4 = 0$, så $k = 3$.

  Vanlig feil: å konkludere at $x + 2$ er en faktor fordi $P(2) = 0$. Nullpunktet $x = 2$ gir faktoren $x - 2$.
- **Omskriving av en brøk**: $$\frac{P(x)}{x - a} = Q(x) + \frac{R}{x - a}$$

  Del $P(x) = (x - a) \cdot Q(x) + R$ på $x - a$ på begge sider. Da får du brøken skrevet som et polynom pluss en brøk med bare et tall i telleren. Det er det samme som å skrive $\frac{17}{5} = 3 + \frac{2}{5}$.

  Formen viser hvordan grafen oppfører seg. Når $x$ blir stor, går $\frac{R}{x - a}$ mot 0. Da ligner $\frac{P(x)}{x - a}$ mer og mer på $Q(x)$.

  Eksempel:

  $$\frac{x^2 + 3x + 5}{x - 1} = x + 4 + \frac{9}{x - 1}$$

  For store $x$ ligger grafen nær linjen $y = x + 4$.

  Vanlig feil: å skrive resten som $+9$ i stedet for $+\frac{9}{x - 1}$. Resten må også deles på divisoren.

## Nøkkelpunkter
- Still opp som vanlig divisjon: del leddet med høyest grad, multipliser tilbake, trekk fra, og fortsett.

  Polynomdivisjon følger samme oppskrift som lang divisjon med tall. I hvert steg ser du bare på leddet med høyest grad.

  Fremgangsmåte:

  1. Del leddet med høyest grad i $P$ på leddet med høyest grad i divisoren. Det gir neste ledd i kvotienten.
  2. Multipliser dette leddet med hele divisoren, og skriv produktet under.
  3. Trekk fra. Leddet med høyest grad faller da bort.
  4. Gjenta med det som er igjen, til graden er lavere enn graden til divisoren.

  Eksempel: $(x^2 + 5x + 6) : (x + 2)$.

  Steg 1: $x^2 : x = x$. Multipliser: $x(x + 2) = x^2 + 2x$. Trekk fra: $(x^2 + 5x) - (x^2 + 2x) = 3x$. Ta ned $+6$.

  Steg 2: $3x : x = 3$. Multipliser: $3(x + 2) = 3x + 6$. Trekk fra: $(3x + 6) - (3x + 6) = 0$.

  Svaret er $x + 3$ med rest 0.

  Vanlig feil: å glemme å bytte fortegn på alle leddene når du trekker fra. $-(x^2 + 2x)$ er $-x^2 - 2x$.
- Ta med ledd med koeffisient 0 hvis en potens mangler, for eksempel $x^3 + 0x^2 - 4x + 1$.

  I polynomdivisjon trekker du fra ledd med samme potens under hverandre. Mangler en potens i $P(x)$, havner ledd lett i feil kolonne. Skriver du $0x^2$ i hullet, får hver potens sin plass. Det er som nullen i 405 når du deler tall.

  Eksempel: $(x^3 - 4x + 1) : (x - 2)$. Skriv $P(x) = x^3 + 0x^2 - 4x + 1$.

  Steg 1: $x^3 : x = x^2$, og $x^2(x - 2) = x^3 - 2x^2$. Trekk fra: $0x^2 - (-2x^2) = 2x^2$.

  Steg 2: $2x^2 : x = 2x$, og $2x(x - 2) = 2x^2 - 4x$. Trekk fra: $-4x - (-4x) = 0$. Bare $1$ er igjen, og det er resten.

  $$\frac{x^3 + 0x^2 - 4x + 1}{x - 2} = x^2 + 2x + \frac{1}{x - 2}$$

  Kontroll med restsetningen: $P(2) = 8 - 8 + 1 = 1$.

  Vanlig feil: å trekke $-2x^2$ fra $-4x$ fordi $x^2$-kolonnen mangler. Da blir alt etterpå feil.
- Sjekk svaret ved å multiplisere kvotienten med divisoren og legge til resten.

  Divisjon og multiplikasjon er motsatte operasjoner. Ganger du kvotienten med divisoren og legger til resten, skal du få det opprinnelige polynomet. Det følger av $P(x) = (x - a) \cdot Q(x) + R$.

  Fremgangsmåte: Multipliser ut $(x - a) \cdot Q(x)$, legg til $R$, og sammenlign med $P(x)$ ledd for ledd.

  Eksempel: Du har funnet $(2x^3 - 5x^2 + x + 2) : (x - 2) = 2x^2 - x - 1$. Sjekk:

  $$(x - 2)(2x^2 - x - 1) = 2x^3 - x^2 - x - 4x^2 + 2x + 2 = 2x^3 - 5x^2 + x + 2$$

  Det stemmer, og resten er 0.

  Vanlig feil: å glemme resten i kontrollen. Når det er en rest $R$, får du $P(x)$ først når du legger til $R$.
- Restsetningen er en rask kontroll: $P(a)$ gir resten uten å dividere.

  Etter en lang divisjon kan du kontrollere resten på noen sekunder. Regn ut $P(a)$, og sammenlign med resten du fikk. Er de ulike, har du regnet feil et sted. Skal du bare vite om divisjonen går opp, trenger du ikke dividere i det hele tatt.

  Eksempel: Går $(x^3 + 2x^2 - 5x - 6) : (x + 1)$ opp?

  $$P(-1) = -1 + 2 + 5 - 6 = 0$$

  Ja, resten er 0, så $x + 1$ er en faktor. Går divisjonen med $x - 1$ opp? $P(1) = 1 + 2 - 5 - 6 = -8$. Nei, resten er $-8$.

  Vanlig feil: å sette inn $x = 1$ når du deler på $x + 1$. Løs $x + 1 = 0$ for å finne riktig verdi.
- Når $P(x) = A(x) \cdot B(x)$, kan du dele på enten $A(x)$ eller $B(x)$. Begge divisjonene går opp og viser samme faktorisering.

  Er $P(x) = A(x) \cdot B(x)$, går divisjonen med begge faktorene opp. Deler du på $A(x)$, blir kvotienten $B(x)$ og resten 0. Deler du på $B(x)$, blir kvotienten $A(x)$. Begge divisjonene viser altså den samme faktoriseringen. Det er som med tall: $12 = 3 \cdot 4$, så $12 : 3 = 4$ og $12 : 4 = 3$.

  Bruk dette når en oppgave ber deg vise en faktorisering med polynomdivisjon. Det holder å dele på én av faktorene og få rest 0.

  Eksempel: Vis at $x^3 - x^2 - 4x + 4 = (x - 1)(x^2 - 4)$. Del på $x - 1$:

  $$(x^3 - x^2 - 4x + 4) : (x - 1) = x^2 - 4$$

  Resten er 0, så faktoriseringen stemmer. Du kunne også delt på $x^2 - 4$ og fått $x - 1$.

  Vanlig feil: å få rest 0 uten å skrive hva det betyr. Avslutt med «Altså er $x^3 - x^2 - 4x + 4 = (x - 1)(x^2 - 4)$».

## Eksamensoppgaver
### eksamen-1: To divisjoner som viser samme faktorisering
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 2
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING
- regel: divisjon-med-rest, faktorsetningen

#### a)
Jonas påstår at to ulike polynomdivisjoner begge viser at
$$2x^3 - x^2 - 13x - 6 = (2x^2 + 5x + 2)(x - 3)$$
Hvilke to divisjoner kan han ha utført? Utfør dem, og forklar hvorfor hver av dem viser at faktoriseringen er riktig.

##### Hint
Del venstre side på hver av de to faktorene. Hvilken rest må du få?

##### Løsning
Divisjon på $x - 3$:
$$\begin{aligned} &(2x^3 - x^2 - 13x - 6) : (x - 3) = 2x^2 + 5x + 2 \\ &\underline{-(2x^3 - 6x^2)} \\ &\qquad\;\; 5x^2 - 13x \\ &\qquad\;\; \underline{-(5x^2 - 15x)} \\ &\qquad\qquad\qquad 2x - 6 \\ &\qquad\qquad\qquad \underline{-(2x - 6)} \\ &\qquad\qquad\qquad\qquad 0 \end{aligned}$$
Divisjon på $2x^2 + 5x + 2$ gir på samme måte kvotienten $x - 3$ og rest 0.

Når divisjonen går opp med rest 0, er $P(x) = \text{divisor} \cdot \text{kvotient}$. Begge divisjonene gir derfor $2x^3 - x^2 - 13x - 6 = (2x^2 + 5x + 2)(x - 3)$.

##### Svar
tekst

## Øvingsoppgaver
### oving-1: Divisjon som går opp
- nivå: lett
- regel: divisjon-med-rest

#### a)
Utfør polynomdivisjonen $$(x^3 + x^2 - 10x + 8) : (x - 1)$$

##### Hint
Start med $x^3 : x = x^2$. Multipliser $x^2$ med $x - 1$ og trekk fra.

##### Løsning
$$(x^3 + x^2 - 10x + 8) : (x - 1) = x^2 + 2x - 8$$
Kontroll: $(x - 1)(x^2 + 2x - 8) = x^3 + 2x^2 - 8x - x^2 - 2x + 8 = x^3 + x^2 - 10x + 8$.

##### Svar
uttrykk: x^2 + 2x - 8

### oving-2: Divisjon med rest
- nivå: middels
- regel: divisjon-med-rest, restsetningen, omskriving-av-en-brok

#### a)
Utfør divisjonen $(2x^3 + x^2 - 4x + 5) : (x + 2)$, og skriv svaret på formen $Q(x) + \frac{R}{x + 2}$.

##### Hint
Kontroller resten med restsetningen: regn ut $P(-2)$.

##### Løsning
$$(2x^3 + x^2 - 4x + 5) : (x + 2) = 2x^2 - 3x + 2 + \frac{1}{x + 2}$$
Restsetningen: $P(-2) = -16 + 4 + 8 + 5 = 1$, som stemmer med resten.

##### Svar
uttrykk: 2x^2 - 3x + 2 + 1/(x + 2)

## Flervalg
### flervalg-1
- regel: restsetningen

Hva er resten når $P(x) = 2x^3 - x^2 + 3x - 4$ deles på $x + 1$?

- [x] $-10$
  Riktig. $x + 1 = x - (-1)$, så resten er $P(-1) = -2 - 1 - 3 - 4 = -10$.
- [ ] $0$
  Du har regnet ut $P(1) = 2 - 1 + 3 - 4 = 0$. Ved divisjon med $x + 1$ setter du inn $x = -1$.
- [ ] $-4$
  $-4$ er konstantleddet. Resten er $P(-1)$, og da bidrar alle leddene.
- [ ] $-8$
  Du har regnet $(-1)^2 = -1$. Men $(-1)^2 = 1$, så $-(-1)^2 = -1$, og $P(-1) = -2 - 1 - 3 - 4 = -10$.

### flervalg-2
- regel: faktorsetningen

Bestem $k$ slik at $x + 2$ er en faktor i $P(x) = x^3 + kx^2 - 4$.

- [x] $k = 3$
  Riktig. Faktoren $x + 2$ gir $P(-2) = 0$: $-8 + 4k - 4 = 0$, så $4k = 12$ og $k = 3$.
- [ ] $k = -1$
  Du har satt inn $x = 2$: $8 + 4k - 4 = 0$. Faktoren $x + 2$ er null for $x = -2$.
- [ ] $k = -3$
  Du har regnet $(-2)^2 = -4$. Men $(-2)^2 = 4$, så leddet blir $4k$.
- [ ] $k = 1$
  Du har mistet minustegnet foran 4: $-8 + 4k + 4 = 0$. Riktig er $-8 + 4k - 4 = 0$.

### flervalg-3
- regel: divisjon-med-rest

Utfør divisjonen $(x^2 + 5x + 9) : (x + 2)$. Hva er kvotienten $Q(x)$ og resten $R$?

- [x] $Q(x) = x + 3$ og $R = 3$
  Riktig. $x^2 + 5x - (x^2 + 2x) = 3x$, og $3x + 9 - (3x + 6) = 3$. Kontroll: $(x + 2)(x + 3) + 3 = x^2 + 5x + 9$.
- [ ] $Q(x) = x + 7$ og $R = -5$
  Du har glemt å bytte fortegn når du trakk fra $x^2 + 2x$. $5x - 2x = 3x$, ikke $7x$.
- [ ] $Q(x) = x + 3$ og $R = 0$
  Divisjonen går ikke opp. Restsetningen gir $P(-2) = 4 - 10 + 9 = 3$.
- [ ] $Q(x) = x + 3$ og $R = -3$
  Du har trukket fra i feil rekkefølge. Det er $9 - 6 = 3$ som blir igjen.

### flervalg-4
- regel: divisjon-med-rest

Utfør divisjonen $(x^3 - 5x + 3) : (x - 1)$.

- [x] $Q(x) = x^2 + x - 4$ og $R = -1$
  Riktig. Skriv $x^3 + 0x^2 - 5x + 3$. Kontroll: $(x - 1)(x^2 + x - 4) - 1 = x^3 - 5x + 3$, og $P(1) = 1 - 5 + 3 = -1$.
- [ ] $Q(x) = x^2 - 4$ og $R = -1$
  Du har trukket $-x^2$ fra $-5x$ fordi $x^2$-kolonnen mangler. Skriv $0x^2$, så blir $0x^2 - (-x^2) = x^2$, og neste ledd i kvotienten er $x$.
- [ ] $Q(x) = x^2 - x - 4$ og $R = 7$
  Det er divisjonen med $x + 1$. Med $x - 1$ er resten $P(1) = -1$.
- [ ] $Q(x) = x^2 + x - 4$ og $R = 0$
  Kvotienten er riktig, men divisjonen går ikke opp. $P(1) = -1$, så resten er $-1$.

### flervalg-5
- regel: omskriving-av-en-brok

Skriv $\frac{x^2 - x + 4}{x - 2}$ på formen $Q(x) + \frac{R}{x - 2}$.

- [x] $x + 1 + \frac{6}{x - 2}$
  Riktig. $x^2 - x + 4 = (x - 2)(x + 1) + 6$. Del begge sider på $x - 2$.
- [ ] $x + 1 + 6$
  Resten må også deles på divisoren. Riktig er $+\frac{6}{x - 2}$.
- [ ] $x - 3 - \frac{2}{x - 2}$
  Fortegnsfeil i første subtraksjon. $-x - (-2x) = x$, ikke $-3x$.
- [ ] $x + 1$
  Du har glemt resten. $(x - 2)(x + 1) = x^2 - x - 2$, så det mangler $6$.

### flervalg-6
- regel: restsetningen, faktorsetningen

Går divisjonen $(x^3 - 3x^2 + 4) : (x - 2)$ opp?

- [x] Ja, resten er 0.
  Riktig. $P(2) = 8 - 12 + 4 = 0$, så $x - 2$ er en faktor.
- [ ] Nei, resten er $-16$.
  Du har satt inn $x = -2$. Ved divisjon med $x - 2$ er resten $P(2)$.
- [ ] Nei, resten er 4.
  4 er konstantleddet. Resten er $P(2) = 0$.
- [ ] Det kan vi ikke vite uten å dividere.
  Restsetningen gir resten direkte: $R = P(2) = 0$.

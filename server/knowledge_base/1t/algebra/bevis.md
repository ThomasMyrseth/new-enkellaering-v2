---
tittel: Matematiske bevis
rekkefølge: 3
---
Et bevis viser at en påstand alltid er sann, ikke bare i eksemplene vi har prøvd. Ett moteksempel er nok til å vise at en påstand er usann.

## Regler
- **Partall og oddetall** ($n$ er et helt tall): $$\text{partall} = 2n, \qquad \text{oddetall} = 2n + 1$$

  Et partall kan deles i to like store hele deler. Derfor kan det alltid skrives som $2n$, der $n$ er et helt tall. Et oddetall er ett mer enn et partall, altså $2n + 1$. Med denne skrivemåten regner du med alle partall eller alle oddetall på én gang, i stedet for å prøve noen få eksempler.

  Bruk den når en påstand handler om partall, oddetall eller summer og produkter av dem.

  Eksempel: Vis at summen av to oddetall er et partall. Skriv tallene som $2n + 1$ og $2m + 1$:

  $$(2n + 1) + (2m + 1) = 2n + 2m + 2 = 2(n + m + 1)$$

  $n + m + 1$ er et helt tall, så summen er et partall.

  Vanlig feil: å skrive begge oddetallene som $2n + 1$. Da har du bare vist påstanden for to like oddetall. Bruk ulike bokstaver for tall som kan være ulike.
- **Påfølgende hele tall**: $$n, \quad n + 1, \quad n + 2$$

  Påfølgende tall kommer rett etter hverandre på tallinjen. Hvert tall er 1 større enn det forrige. Starter du med et helt tall $n$, er de neste $n + 1$ og $n + 2$. Da trenger du bare én variabel for alle tallene, og det gjør algebraen enkel. Påfølgende partall eller oddetall øker med 2, for eksempel $2n$, $2n + 2$ og $2n + 4$.

  Eksempel: Vis at summen av tre påfølgende hele tall er delelig med 3.

  $$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$$

  Summen er 3 ganger det hele tallet $n + 1$. Altså er den delelig med 3.

  Nyttig å vite: av to påfølgende hele tall er alltid ett et partall. Derfor er $n(n + 1)$ alltid et partall. Det brukes i mange bevis.

  Vanlig feil: å kalle tre påfølgende tall $n$, $m$ og $k$. Da mister du sammenhengen mellom dem.
- **Delelighet** ($k$ er et helt tall): $$a \text{ er delelig med } m \quad\Leftrightarrow\quad a = m \cdot k$$

  At $a$ er delelig med $m$ betyr at divisjonen går opp. Da finnes et helt tall $k$ slik at $a = m \cdot k$. For å vise delelighet skriver du uttrykket om til $m$ ganger noe. Så sjekker du at dette «noe» er et helt tall.

  Pilen går begge veier. Vet du at $a$ er delelig med $m$, kan du altså skrive $a = m \cdot k$ og regne videre med det.

  Eksempel: Er $6n + 15$ delelig med 3 for alle hele tall $n$?

  $$6n + 15 = 3(2n + 5)$$

  $2n + 5$ er et helt tall når $n$ er et helt tall. Altså er $6n + 15$ alltid delelig med 3.

  Vanlig feil: å faktorisere ut tallet uten å sjekke det som står igjen. For eksempel er $3n + 1 = 3\left(n + \frac{1}{3}\right)$, men $n + \frac{1}{3}$ er ikke et helt tall. $3n + 1$ er altså ikke delelig med 3.
- **Direkte bevis**: $$\text{antakelse} \;\Rightarrow\; \text{algebra} \;\Rightarrow\; \text{konklusjon}$$

  Et direkte bevis starter med det du vet (antakelsen) og ender med det du skal vise (konklusjonen). I midten står algebra der hvert steg følger av det forrige. Da gjelder konklusjonen i alle tilfeller der antakelsen gjelder.

  Fremgangsmåte:

  1. Skriv antakelsen med variabler, for eksempel «tallene er $2n$ og $2m$».
  2. Sett inn i uttrykket og forenkle.
  3. Skriv om til den formen konklusjonen krever, for eksempel $4 \cdot (\text{helt tall})$.
  4. Avslutt med en setning som sier hva du har vist.

  Eksempel: Vis at produktet av to partall er delelig med 4. La tallene være $2n$ og $2m$:

  $$2n \cdot 2m = 4nm$$

  $nm$ er et helt tall. Altså er produktet delelig med 4.

  Vanlig feil: å starte med konklusjonen og regne seg frem til noe som er sant, som $0 = 0$. Det beviser ingenting, fordi du har gått feil vei.

## Nøkkelpunkter
- Eksempler er ikke bevis. Bruk en variabel som $n$ for å vise at noe gjelder for alle tall.

  En påstand kan stemme for 10 eller 1000 tall og likevel være feil for det neste. Et bevis må dekke alle tilfeller. Det klarer du når du regner med en variabel, fordi $n$ står for et vilkårlig helt tall.

  Fremgangsmåte: Prøv gjerne noen tall først, så du ser mønsteret. Skriv så tallene med $n$, og vis mønsteret med algebra.

  Eksempel: Påstand: «Summen av to påfølgende oddetall er delelig med 4.» Eksemplene $1 + 3 = 4$, $3 + 5 = 8$ og $5 + 7 = 12$ stemmer, men de er ikke et bevis. Skriv oddetallene som $2n + 1$ og $2n + 3$:

  $$(2n + 1) + (2n + 3) = 4n + 4 = 4(n + 1)$$

  $n + 1$ er et helt tall. Altså er summen alltid delelig med 4.

  Vanlig feil: å skrive «det stemmer for alle tallene jeg prøvde, altså stemmer det alltid».
- For å motbevise en påstand holder det med ett moteksempel.

  En påstand som sier «alltid» eller «for alle», må gjelde i hvert eneste tilfelle. Finner du ett tilfelle der den ikke gjelder, er den usann. Da trenger du ingen algebra, bare ett konkret tall som du regner ut.

  Fremgangsmåte: Prøv tall der påstander ofte svikter: $0$, $1$, negative tall og brøker mellom $0$ og $1$. Vis utregningen, og skriv at påstanden er usann.

  Eksempel: Påstand: «$n^2 + n + 41$ er et primtall for alle naturlige tall $n$.» Den stemmer for $n = 1, 2, 3, \dots, 39$. Men for $n = 40$ får du

  $$40^2 + 40 + 41 = 1681 = 41 \cdot 41$$

  1681 er ikke et primtall, så påstanden er usann.

  Merk: et moteksempel kan bare motbevise. Det kan aldri bevise at en påstand er sann.

  Vanlig feil: å bare skrive at påstanden «ikke alltid stemmer». Du må vise et konkret moteksempel med utregning.
- Avslutt beviset med en setning som sier hva du har vist, for eksempel «Altså er tallet alltid delelig med 4.»

  Algebraen viser at noe er sant, men leseren må forstå hva den viser. Den siste setningen knytter regningen til påstanden. Den viser også sensor at du forstår hvorfor regningen er et bevis. Uten den kan du miste poeng, selv om regningen er riktig.

  Fremgangsmåte: Pek på formen du har kommet frem til. Si hva den betyr. Gjenta så påstanden med «altså».

  Eksempel: Du har vist at $(n + 1)^2 - (n - 1)^2 = 4n$. Skriv da: «$4n$ er 4 ganger et helt tall. Altså er $(n + 1)^2 - (n - 1)^2$ alltid delelig med 4.»

  Vanlig feil: å stoppe ved $4n$ uten å si hvorfor det er delelig med 4. En annen feil er en konklusjon som ikke svarer på det oppgaven spurte om.
- Geometriske bevis er også bevis: arealfigurer for kvadratsetningene og høyden i en trekant for [arealsetningen](kb:1t/trigonometri/sinus-cosinus-og-arealsetningen).

  Et bevis trenger ikke være ren algebra. En figur der du regner ut det samme arealet på to måter er også et bevis. Kravet er at figuren gjelder for alle verdier av variablene, ikke bare for ett tilfelle.

  Første kvadratsetning: Tegn et kvadrat med side $a + b$. Del hver side i en bit $a$ og en bit $b$. Kvadratet deles da i et kvadrat $a^2$, et kvadrat $b^2$ og to rektangler $ab$. Hele arealet er $(a + b)^2$, og summen av delene er $a^2 + 2ab + b^2$.

  Arealsetningen: I trekant $ABC$ er høyden fra $C$ ned på siden $c$ lik $h = b \cdot \sin A$. Da er arealet

  $$T = \frac{1}{2} \cdot c \cdot h = \frac{1}{2} \cdot b \cdot c \cdot \sin A$$

  Eksempel: Med $a = 3$ og $b = 2$ er hele kvadratet $5^2 = 25$. Delene gir $9 + 4 + 2 \cdot 6 = 25$.

  Vanlig feil: å tegne figuren uten å forklare den. Skriv arealet inn i hver del, og vis at summen blir det samme som hele arealet.
- Eksamen ber ofte om å «argumentere for» eller «vise at». Da må hvert steg begrunnes.

  «Vis at» betyr at svaret allerede står i oppgaven. Poengene får du for veien dit, ikke for svaret. Derfor må hvert steg være riktig og begrunnet. «Argumenter for» betyr det samme, men du kan bruke flere ord og mindre algebra.

  Fremgangsmåte:

  1. Skriv hva du vet, og hva du skal vise.
  2. Skriv regnestegene på hver sin linje. Si hvilken regel du bruker når det ikke er opplagt, for eksempel «første kvadratsetning».
  3. Avslutt med en setning som sier hva du har vist.

  Eksempel: «Vis at $(2n + 1)^2 - 1$ er delelig med 4 for alle hele tall $n$.» Første kvadratsetning gir

  $$(2n + 1)^2 - 1 = 4n^2 + 4n + 1 - 1 = 4(n^2 + n)$$

  $n^2 + n$ er et helt tall. Altså er uttrykket delelig med 4.

  Vanlig feil: å bare sette inn noen tall. Det er eksempler, ikke et bevis.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Finn et moteksempel
- nivå: lett

#### a)
Siri påstår at $x^2 > x$ for alle reelle tall $x$. Vis at påstanden er usann.

##### Hint
Prøv et tall mellom 0 og 1.

##### Løsning
Velg $x = \frac{1}{2}$. Da er $x^2 = \frac{1}{4}$, som er mindre enn $\frac{1}{2}$. Ett moteksempel er nok, så påstanden er usann.

##### Svar
tekst

### oving-6: Differansen mellom to kvadrater
- nivå: middels
- regel: delelighet, direkte-bevis

#### a)
Vis at $(n + 1)^2 - (n - 1)^2$ er delelig med 4 for alle hele tall $n$.

##### Hint
Multipliser ut begge kvadratene og trekk fra.

##### Løsning
$$(n + 1)^2 - (n - 1)^2 = (n^2 + 2n + 1) - (n^2 - 2n + 1) = 4n$$
$4n$ er 4 ganger et helt tall. Altså er uttrykket alltid delelig med 4.

##### Svar
tekst

### oving-7: Kvadratet av et oddetall
- nivå: vanskelig
- regel: partall-og-oddetall, pafolgende-hele-tall, delelighet

#### a)
Vis at kvadratet av et oddetall alltid er 1 mer enn et tall som er delelig med 8.

##### Hint
Skriv oddetallet som $2n + 1$. Bruk at enten $n$ eller $n + 1$ er et partall.

##### Løsning
$$(2n + 1)^2 = 4n^2 + 4n + 1 = 4n(n + 1) + 1$$
Av to påfølgende hele tall $n$ og $n + 1$ er ett et partall, så $n(n + 1) = 2k$ for et helt tall $k$. Da er
$$(2n + 1)^2 = 4 \cdot 2k + 1 = 8k + 1$$
Altså er kvadratet av et oddetall alltid 1 mer enn et tall som er delelig med 8.

##### Svar
tekst

## Flervalg
### flervalg-1
- regel: partall-og-oddetall

Lise skal vise at summen av to oddetall alltid er et partall. Hvilket oppsett gir et bevis?

- [x] $(2n + 1) + (2m + 1) = 2(n + m + 1)$, der $n$ og $m$ er hele tall
  Riktig. Med to ulike bokstaver dekker du alle par av oddetall. $2n + 2m + 2 = 2(n + m + 1)$, og $n + m + 1$ er et helt tall.
- [ ] $(2n + 1) + (2n + 1) = 2(2n + 1)$
  Med samme bokstav i begge har du bare vist påstanden for to like oddetall, som $3 + 3$. Bruk ulike bokstaver for tall som kan være ulike.
- [ ] $(2n + 1) + (2n + 3) = 4(n + 1)$
  $2n + 1$ og $2n + 3$ er to påfølgende oddetall. Det dekker ikke for eksempel $1 + 7$. Bruk $2n + 1$ og $2m + 1$.
- [ ] $1 + 3 = 4$, $5 + 7 = 12$ og $9 + 11 = 20$
  Eksempler er ikke bevis. De viser bare at påstanden stemmer for tallene du har prøvd.

### flervalg-2
- regel: pafolgende-hele-tall

Hvilket uttrykk er et partall for alle hele tall $n$?

- [x] $n(n + 1)$
  Riktig. $n$ og $n + 1$ er to påfølgende hele tall, og ett av dem er et partall. Da er produktet også et partall.
- [ ] $n + (n + 1)$
  Summen er $2n + 1$, som er et oddetall for alle $n$. For eksempel er $3 + 4 = 7$.
- [ ] $n^2 + 1$
  Det stemmer for $n = 1$, men $n = 2$ gir $5$. Ett moteksempel er nok.
- [ ] $3n$
  $n = 1$ gir $3$, som er et oddetall. $3n$ er et partall bare når $n$ er et partall.

### flervalg-3
- regel: pafolgende-hele-tall, delelighet

Hva kan du si om summen av fire påfølgende hele tall?

- [x] Den er alltid et partall, men aldri delelig med 4.
  Riktig. $n + (n + 1) + (n + 2) + (n + 3) = 4n + 6 = 2(2n + 3)$, så summen er et partall. $4n + 6 = 4(n + 1) + 2$, så divisjonen med 4 gir alltid rest 2.
- [ ] Den er alltid delelig med 4.
  Fire ledd betyr ikke at summen er delelig med 4. $1 + 2 + 3 + 4 = 10$, som ikke er delelig med 4.
- [ ] Den er alltid et oddetall.
  $4n + 6 = 2(2n + 3)$ er 2 ganger et helt tall, altså et partall. Sjekk: $1 + 2 + 3 + 4 = 10$.
- [ ] Den er delelig med 4 når $n$ er et partall.
  $4n + 6 = 4(n + 1) + 2$ gir rest 2 for alle $n$. Med $n = 2$ er summen $2 + 3 + 4 + 5 = 14$, som ikke er delelig med 4.

### flervalg-4
- regel: delelighet

Hvilket av uttrykkene er delelig med 3 for alle hele tall $n$?

- [x] $9n + 12$
  Riktig. $9n + 12 = 3(3n + 4)$, og $3n + 4$ er et helt tall når $n$ er et helt tall.
- [ ] $3n + 1$
  Du kan skrive $3n + 1 = 3\left(n + \frac{1}{3}\right)$, men $n + \frac{1}{3}$ er ikke et helt tall. Med $n = 1$ er $3n + 1 = 4$.
- [ ] $6n + 4$
  $6n + 4 = 3\left(2n + \frac{4}{3}\right)$, og $2n + \frac{4}{3}$ er ikke et helt tall. Med $n = 1$ får du $10$.
- [ ] $n^2 + 3$
  Det er sant for $n = 3$, men $n = 1$ gir $4$. Bare $3$ i det ene leddet er ikke nok.

### flervalg-5
- regel: direkte-bevis

Hvilket av disse er et bevis for at produktet av to partall er delelig med 4?

- [x] La tallene være $2n$ og $2m$. Da er $2n \cdot 2m = 4nm$, og $nm$ er et helt tall. Altså er produktet delelig med 4.
  Riktig. Beviset starter med antakelsen, bruker algebra og ender med konklusjonen i en setning.
- [ ] Anta at $2n \cdot 2m = 4k$. Del på 4: $nm = k$. Det er et helt tall, så påstanden stemmer.
  Du har startet med konklusjonen og regnet deg frem til noe sant. Det beviser ingenting, fordi du har gått feil vei.
- [ ] $2 \cdot 4 = 8$, $4 \cdot 6 = 24$ og $6 \cdot 8 = 48$ er delelige med 4.
  Eksempler er ikke bevis. Et bevis må gjelde for alle partall, og det klarer du med variabler.
- [ ] La tallene være $2n$ og $2n$. Da er $2n \cdot 2n = 4n^2$, som er delelig med 4.
  Med samme bokstav har du bare vist det for to like partall. Bruk $2n$ og $2m$.

### flervalg-6
- regel: partall-og-oddetall, direkte-bevis

Hva viser omskrivingen av produktet av to oddetall $(2n + 1)(2m + 1)$?

- [x] Produktet er $2(2nm + n + m) + 1$, altså alltid et oddetall.
  Riktig. $(2n + 1)(2m + 1) = 4nm + 2n + 2m + 1 = 2(2nm + n + m) + 1$. Det er 2 ganger et helt tall pluss 1.
- [ ] Produktet er $4nm + 1$, altså alltid 1 mer enn et tall som er delelig med 4.
  Du har glemt leddene $2n$ og $2m$ når du multipliserte ut. Moteksempel: $1 \cdot 3 = 3$, og $3 - 1 = 2$ er ikke delelig med 4.
- [ ] Produktet er $2(2nm + n + m + 1)$, altså alltid et partall.
  Det siste leddet er $1$, ikke $2$. Sjekk: $3 \cdot 5 = 15$ er et oddetall.
- [ ] Produktet kan være både partall og oddetall.
  Begge faktorene er oddetall. $4nm + 2n + 2m + 1 = 2(2nm + n + m) + 1$ er et oddetall for alle hele tall $n$ og $m$.

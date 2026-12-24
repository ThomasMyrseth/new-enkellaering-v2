---
tittel: Grafisk løsning av likningssett
rekkefølge: 3
---
Hver likning i et lineært likningssett er en rett linje. Løsningen er punktet der linjene skjærer hverandre, fordi det punktet ligger på begge linjene.

## Regler
- **Løsningen er skjæringspunktet**: $$\begin{cases} y = a_1 x + b_1 \\ y = a_2 x + b_2 \end{cases} \;\Rightarrow\; a_1 x + b_1 = a_2 x + b_2$$

  Et likningssett er to likninger med to ukjente, $x$ og $y$. Hver likning er en rett linje. Et punkt som ligger på begge linjene, passer i begge likningene. Det er skjæringspunktet, og det er løsningen.

  I skjæringspunktet har de to linjene samme $y$-verdi. Derfor kan du sette de to uttrykkene for $y$ lik hverandre og regne ut $x$. Så finner du $y$ ved å sette $x$ inn i en av likningene.

  Eksempel: $y = 2x + 1$ og $y = -x + 7$.

  $$2x + 1 = -x + 7 \quad\Rightarrow\quad 3x = 6 \quad\Rightarrow\quad x = 2$$

  $y = 2 \cdot 2 + 1 = 5$. Linjene skjærer hverandre i $(2, 5)$. Sjekk i den andre likningen: $-2 + 7 = 5$.

  Vanlig feil: å bare oppgi $x = 2$. Løsningen av et likningssett er både $x$ og $y$.
- **Ingen løsning** (parallelle linjer): $$a_1 = a_2 \text{ og } b_1 \neq b_2$$

  To linjer med samme stigningstall er like bratte. De er parallelle. Har de i tillegg ulikt konstantledd, ligger de ved siden av hverandre og møtes aldri. Da finnes det ikke noe skjæringspunkt, og likningssettet har ingen løsning.

  Prøver du å regne, forsvinner $x$, og du står igjen med noe som er usant.

  Eksempel: $y = 3x + 1$ og $y = 3x - 2$.

  $$3x + 1 = 3x - 2 \quad\Rightarrow\quad 1 = -2$$

  Det er aldri sant, så det finnes ingen løsning.

  I hverdagen: to mobilabonnement har samme pris per GB, men ulik fastpris. Da blir de aldri like dyre. Det med lavest fastpris er alltid billigst.

  Vanlig feil: å tro at du har regnet feil, eller å svare $x = 0$. Svaret er «ingen løsning».
- **Uendelig mange løsninger** (samme linje): $$a_1 = a_2 \text{ og } b_1 = b_2$$

  Har to likninger samme stigningstall og samme konstantledd, er de den samme linjen. Linjene ligger oppå hverandre i hele sin lengde. Da er alle punktene på linjen løsninger, altså uendelig mange.

  Det kan være vanskelig å se når likningene er skrevet på ulike måter. Skriv begge på formen $y = ax + b$ og sammenlign.

  Eksempel: $y = 2x + 4$ og $2y = 4x + 8$. Del den andre likningen på $2$, så får du $y = 2x + 4$. Det er den samme linjen.

  Prøver du å regne, forsvinner både $x$ og tallene:

  $$2x + 4 = 2x + 4 \quad\Rightarrow\quad 0 = 0$$

  Det er alltid sant, så alle $x$ gir en løsning.

  Vanlig feil: å svare med ett punkt, for eksempel $(0, 4)$. Det er en løsning, men ikke den eneste.

## Nøkkelpunkter
- Skriv begge likningene på formen $y = ax + b$ før du tegner.

  På formen $y = ax + b$ kan du lese av $a$ og $b$ direkte. Da tegner du linjen raskt: start i $(0, b)$ på $y$-aksen, og gå ett steg til høyre og $a$ steg opp eller ned. Du ser også med en gang om linjene er parallelle.

  Slik gjør du det: få $y$ alene på venstre side. Flytt $x$-leddet over, og del på tallet foran $y$ hvis det trengs.

  Eksempel: $2x + y = 6$ gir $y = -2x + 6$. Og $x - 2y = -2$ gir $-2y = -x - 2$. Del alle ledd på $-2$:

  $$y = 0{,}5x + 1$$

  Den første linjen starter i $(0, 6)$ og går ned $2$ per steg. Den andre starter i $(0, 1)$ og går opp $0{,}5$ per steg. De skjærer hverandre i $(2, 2)$.

  Vanlig feil: å dele bare ett av leddene på $-2$, eller å glemme at fortegnene skifter når du deler på et negativt tall.
- I GeoGebra skriver du inn begge likningene og bruker kommandoen Skjæring(⟨objekt⟩, ⟨objekt⟩).

  GeoGebra tegner linjene for deg og finner skjæringspunktet nøyaktig. Det er en god metode på del 2 av eksamen.

  Slik gjør du det:

  1. Skriv den første likningen i algebrafeltet. Gi den gjerne et navn, for eksempel `l: 2x + y = 6`.
  2. Skriv den andre likningen, for eksempel `m: x - 2y = -2`.
  3. Skriv `Skjæring(l, m)`. GeoGebra viser skjæringspunktet.

  Du trenger ikke skrive om likningene til $y = ax + b$ først. GeoGebra godtar dem slik de står.

  Eksempel: kommandoene over gir punktet $(2, 2)$. Løsningen er $x = 2$ og $y = 2$.

  Vanlig feil: å bare skrive punktet. Skriv også hvilke kommandoer du brukte, og hva svaret betyr i oppgaven.
- Les av skjæringspunktet og sett prøve. Avlesning fra en håndtegnet graf kan være unøyaktig.

  Når du tegner for hånd, blir linjene sjelden helt nøyaktige. Skjæringspunktet kan da se ut til å ligge et annet sted enn det gjør. Derfor setter du prøve: sett $x$ og $y$ inn i begge de opprinnelige likningene.

  Stemmer begge, er svaret riktig. Stemmer de ikke, regner du ut skjæringspunktet ved regning i stedet.

  Eksempel: $y = x + 2$ og $y = -2x + 6$. Fra en tegning leser du av omtrent $(1{,}3;\ 3{,}3)$. Prøve: $1{,}3 + 2 = 3{,}3$ stemmer, men $-2 \cdot 1{,}3 + 6 = 3{,}4$ stemmer ikke helt. Regn ut:

  $$x + 2 = -2x + 6 \quad\Rightarrow\quad 3x = 4 \quad\Rightarrow\quad x = \frac{4}{3}$$

  Da er $y = \frac{4}{3} + 2 = \frac{10}{3}$. Det nøyaktige punktet er $\left(\frac{4}{3}, \frac{10}{3}\right)$.

  Vanlig feil: å sette prøve i bare én av likningene. Punktet må passe i begge.
- I praktiske oppgaver er skjæringspunktet der to tilbud koster like mye. Det brukes mye i modellering.

  Mange hverdagsvalg kan beskrives med to lineære funksjoner, for eksempel to abonnement eller to tilbud. Skjæringspunktet er der de koster like mye. På hver side av punktet er det ene tilbudet billigst.

  Eksempel: treningssenter A koster $300$ kr i innmelding og $250$ kr per måned. Treningssenter B har ingen innmelding og koster $300$ kr per måned. Etter $x$ måneder har du betalt

  $$A(x) = 250x + 300 \qquad B(x) = 300x$$

  Sett dem like: $250x + 300 = 300x$ gir $50x = 300$, altså $x = 6$. Etter $6$ måneder har du betalt $1800$ kr begge steder.

  Tolk svaret: trener du kortere enn $6$ måneder, er B billigst. Trener du lenger, er A billigst.

  Vanlig feil: å bare skrive $x = 6$. Oppgaven spør som regel hvilket tilbud som lønner seg, og da må du svare med ord.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Finn skjæringspunktet
- nivå: lett
- regel: losningen-er-skjaeringspunktet

#### a)
Løs likningssettet grafisk, og kontroller ved regning: $$\begin{cases} y = x + 1 \\ y = -x + 5 \end{cases}$$

##### Hint
Tegn begge linjene i samme koordinatsystem. Den første går gjennom $(0, 1)$, den andre gjennom $(0, 5)$.

##### Løsning
Linjene skjærer hverandre i $(2, 3)$.
Kontroll: $x + 1 = -x + 5$ gir $2x = 4$, så $x = 2$ og $y = 3$.

##### Svar
[x] tall: 2
[y] tall: 3

### oving-6: Når har likningssettet ingen løsning?
- nivå: vanskelig
- regel: ingen-losning

#### a)
For hvilken verdi av $k$ har likningssettet ingen løsning? $$\begin{cases} 2x + y = 4 \\ kx + 3y = 7 \end{cases}$$

##### Hint
Skriv begge likningene på formen $y = ax + b$. Når er linjene parallelle?

##### Løsning
$$y = -2x + 4 \qquad\text{og}\qquad y = -\frac{k}{3}x + \frac{7}{3}$$
Linjene er parallelle når stigningstallene er like:
$$-\frac{k}{3} = -2 \quad\Rightarrow\quad k = 6$$
Da er konstantleddene ulike ($4 \neq \frac{7}{3}$), så linjene skjærer aldri hverandre. Likningssettet har ingen løsning når $k = 6$.

##### Svar
[k] tall: 6

## Flervalg
### flervalg-1
- regel: losningen-er-skjaeringspunktet

Løs likningssettet $$\begin{cases} y = 3x - 2 \\ y = x + 4 \end{cases}$$

- [x] $x = 3$ og $y = 7$
  Riktig. $3x - 2 = x + 4$ gir $2x = 6$ og $x = 3$. Da er $y = 3 + 4 = 7$. Sjekk: $3 \cdot 3 - 2 = 7$.
- [ ] Bare $x = 3$
  $x = 3$ er riktig, men løsningen av et likningssett er både $x$ og $y$. Sett inn: $y = 3 + 4 = 7$.
- [ ] $x = 1{,}5$ og $y = 5{,}5$
  Du har lagt til $x$ i stedet for å trekke fra og fått $4x = 6$. Sjekk: $3 \cdot 1{,}5 - 2 = 2{,}5$, ikke $5{,}5$.
- [ ] $x = 7$ og $y = 3$
  Du har byttet om $x$ og $y$. Sjekk: $3 \cdot 7 - 2 = 19$, ikke $3$.

### flervalg-2
- regel: losningen-er-skjaeringspunktet

Hvilket punkt ligger på begge linjene $y = 2x + 1$ og $y = -x + 7$?

- [x] $(2, 5)$
  Riktig. $2 \cdot 2 + 1 = 5$ og $-2 + 7 = 5$. Punktet passer i begge likningene, så det er skjæringspunktet.
- [ ] $(0, 1)$
  Punktet ligger på $y = 2x + 1$, men $-0 + 7 = 7$, ikke $1$. Det må passe i begge.
- [ ] $(0, 7)$
  Punktet ligger på $y = -x + 7$, men $2 \cdot 0 + 1 = 1$, ikke $7$.
- [ ] $(3, 7)$
  $2 \cdot 3 + 1 = 7$ stemmer, men $-3 + 7 = 4$, ikke $7$. Punktet ligger bare på den første linjen.

### flervalg-3
- regel: ingen-losning

Hvilket likningssett har ingen løsning?

- [x] $y = 2x + 1$ og $y = 2x - 3$
  Riktig. Samme stigningstall og ulikt konstantledd gir parallelle linjer. De møtes aldri.
- [ ] $y = 2x + 1$ og $y = -2x + 1$
  Stigningstallene er ulike, så linjene skjærer hverandre. Her i $(0, 1)$.
- [ ] $y = 2x + 1$ og $2y = 4x + 2$
  Del den andre likningen på $2$: $y = 2x + 1$. Det er den samme linjen, så det er uendelig mange løsninger.
- [ ] $y = x + 1$ og $y = 2x + 1$
  Stigningstallene er ulike, så linjene skjærer hverandre i $(0, 1)$.

### flervalg-4
- regel: ingen-losning

Du løser $y = 3x + 1$ og $y = 3x - 2$ ved regning og får $1 = -2$. Hva betyr det?

- [x] Likningssettet har ingen løsning
  Riktig. $x$ forsvant, og det som er igjen, er aldri sant. Linjene er parallelle.
- [ ] Løsningen er $x = 0$
  Setter du inn $x = 0$, får du $y = 1$ og $y = -2$. Det går ikke. Svaret er «ingen løsning».
- [ ] Likningssettet har uendelig mange løsninger
  Da ville du fått noe som alltid er sant, som $0 = 0$. $1 = -2$ er aldri sant.
- [ ] Du har regnet feil
  Utregningen er riktig. Når $x$ forsvinner og resten er usant, har likningssettet ingen løsning.

### flervalg-5
- regel: uendelig-mange-losninger

Hvor mange løsninger har likningssettet $y = 2x + 4$ og $2y = 4x + 8$?

- [x] Uendelig mange
  Riktig. Del den andre likningen på $2$: $y = 2x + 4$. Det er den samme linjen, så alle punktene på linjen er løsninger.
- [ ] Ingen
  Linjene har samme stigningstall, men også samme konstantledd når du skriver om. De ligger oppå hverandre.
- [ ] Én, punktet $(0, 4)$
  $(0, 4)$ er en løsning, men ikke den eneste. Også $(1, 6)$ og $(2, 8)$ passer i begge.
- [ ] To
  To rette linjer kan ikke skjære hverandre i nøyaktig to punkter. Her er linjene like.

### flervalg-6
- regel: ingen-losning

For hvilken verdi av $k$ er linjene $y = kx + 1$ og $y = 3x - 5$ parallelle, slik at likningssettet har ingen løsning?

- [x] $k = 3$
  Riktig. Parallelle linjer har samme stigningstall. Konstantleddene $1$ og $-5$ er ulike, så linjene møtes aldri.
- [ ] $k = -3$
  Med $k = -3$ er stigningstallene ulike, og linjene skjærer hverandre. Parallelle linjer har likt stigningstall.
- [ ] $k = 1$
  $1$ er konstantleddet. Parallelle linjer har samme stigningstall, altså $k = 3$.
- [ ] $k = -5$
  $-5$ er konstantleddet i den andre linjen. Det er stigningstallene som skal være like.

### flervalg-7
- regel: uendelig-mange-losninger

For hvilken verdi av $k$ har likningssettet $y = kx + 3$ og $y = 4x + 3$ uendelig mange løsninger?

- [x] $k = 4$
  Riktig. Da har linjene samme stigningstall og samme konstantledd. Det er den samme linjen.
- [ ] $k = 3$
  Med $k = 3$ har linjene ulike stigningstall. De skjærer hverandre i $(0, 3)$.
- [ ] $k = -4$
  Linjene skjærer hverandre i $(0, 3)$. For at de skal være like, må stigningstallene være like.
- [ ] $k = 0$
  Da er $y = 3$ en vannrett linje, som skjærer $y = 4x + 3$ i ett punkt.

### flervalg-8
- regel: losningen-er-skjaeringspunktet

Treningssenter A koster $A(x) = 250x + 300$ kroner og B koster $B(x) = 300x$ kroner for $x$ måneder. Etter hvor mange måneder koster de like mye?

- [x] $6$ måneder
  Riktig. $250x + 300 = 300x$ gir $300 = 50x$ og $x = 6$. Da koster begge $1800$ kr.
- [ ] $1800$ måneder
  $1800$ er hva begge koster i skjæringspunktet, altså $y$-verdien. Spørsmålet er antall måneder, $x = 6$.
- [ ] $-6$ måneder
  Du har fått fortegnsfeil når du flyttet leddene. $250x - 300x = -50x = -300$ gir $x = 6$.
- [ ] $1{,}2$ måneder
  Du har delt $300$ på $250$. Sett uttrykkene like og samle $x$-leddene: $50x = 300$.

---
tittel: Regneregler og algebraiske uttrykk
rekkefølge: 1
---
Med regnereglene kan vi gange ut parenteser, trekke sammen like ledd og faktorisere. Det trengs når vi lager uttrykk for areal og omkrets av figurer med ukjente sider.

## Regler
- **Distributiv lov**: $$a(b + c) = ab + ac$$

  Tallet eller bokstaven foran parentesen skal ganges med hvert ledd inne i parentesen. Her er $a$ faktoren utenfor, og $b$ og $c$ er leddene inni.

  Tenk på et rektangel med bredde $a$ og lengde $b + c$. Del det i to mindre rektangler med lengdene $b$ og $c$. Det ene har arealet $ab$, det andre $ac$. Til sammen blir det $ab + ac$, altså det samme som $a(b + c)$.

  Bruk regelen når du skal gange ut en parentes, for eksempel før du trekker sammen like ledd.

  Eksempel: $3(x + 4) = 3x + 12$. Med minus foran: $-2(x - 5) = -2x + 10$.

  Vanlig feil: å gange bare med det første leddet, slik at $3(x + 4)$ blir $3x + 4$. Sett inn $x = 2$ og se: $3 \cdot 6 = 18$, men $3 \cdot 2 + 4 = 10$.
- **Gange to parenteser**: $$(a + b)(c + d) = ac + ad + bc + bd$$

  Når du ganger to parenteser, skal hvert ledd i den første parentesen ganges med hvert ledd i den andre. To ledd ganger to ledd gir fire produkter, som du legger sammen.

  Tenk på et rektangel med sidene $a + b$ og $c + d$. Del det opp i fire små rektangler. Arealene deres er $ac$, $ad$, $bc$ og $bd$. Summen er arealet av hele rektangelet.

  Gå systematisk fram: først $a$ ganger begge leddene i den andre parentesen, så $b$ ganger begge. Til slutt trekker du sammen like ledd.

  Eksempel:

  $$(x + 2)(x + 3) = x^2 + 3x + 2x + 6 = x^2 + 5x + 6$$

  Kontroll med $x = 2$: $4 \cdot 5 = 20$ og $4 + 10 + 6 = 20$.

  Vanlig feil: å bare gange de første og de siste leddene, slik at svaret blir $x^2 + 6$. Da mangler de to midterste leddene. Pass også på fortegnene: $(x - 1)(x + 5) = x^2 + 5x - x - 5 = x^2 + 4x - 5$.
- **Faktorisere ut en felles faktor**: $$ab + ac = a(b + c)$$

  Å faktorisere er det motsatte av å gange ut. Du finner en faktor som finnes i alle leddene, og setter den utenfor en parentes. Inne i parentesen står det som er igjen av hvert ledd.

  Regelen er den distributive loven lest baklengs. Derfor kan du alltid sjekke svaret ved å gange ut parentesen igjen.

  Bruk faktorisering når du vil forkorte en brøk, når du skal løse en likning, eller når oppgaven ber deg skrive et uttrykk så enkelt som mulig.

  Eksempel: $6x + 9 = 3(2x + 3)$, fordi både $6$ og $9$ er delelige med $3$. Og $4x^2 + 6x = 2x(2x + 3)$, fordi begge leddene inneholder både $2$ og $x$.

  Vanlig feil: å glemme $1$ når et helt ledd settes utenfor. $3x + 3$ er $3(x + 1)$, ikke $3(x)$. Gang ut for å sjekke: $3(x + 1) = 3x + 3$.
- **Potensregler**: $$a^m \cdot a^n = a^{m + n}, \qquad \frac{a^m}{a^n} = a^{m - n}, \qquad \left(a^m\right)^n = a^{m \cdot n}$$

  Potensreglene gjelder når grunntallet $a$ er det samme. Eksponentene $m$ og $n$ sier hvor mange ganger $a$ er ganget med seg selv.

  Du ser reglene ved å skrive potensene ut. $a^3 \cdot a^2 = (a \cdot a \cdot a) \cdot (a \cdot a)$, som er fem faktorer, altså $a^5$. Ved deling forkorter du: $\frac{a^5}{a^2}$ har to $a$-er i nevneren som stryker to av de fem i telleren, så $a^3$ er igjen. Og $\left(a^2\right)^3 = a^2 \cdot a^2 \cdot a^2 = a^6$.

  Kort sagt: gange gir pluss i eksponenten, dele gir minus, og potens av potens gir gange.

  Eksempel: $2^3 \cdot 2^2 = 2^5 = 32$. Sjekk: $8 \cdot 4 = 32$.

  Vanlig feil: å gange eksponentene når potensene ganges, slik at $a^3 \cdot a^2$ blir $a^6$. En annen feil er å gange grunntallene: $2^3 \cdot 2^2$ er ikke $4^5$.
- **Regnerekkefølge** (parenteser, potenser, ganging og deling, pluss og minus): $$2 + 3 \cdot 4^2 = 2 + 3 \cdot 16 = 50$$

  Regnerekkefølgen er en avtale som gjør at alle får samme svar på samme regnestykke. Først regner du ut parenteser, så potenser, så ganging og deling, og til slutt pluss og minus.

  I eksemplet regner du først potensen $4^2 = 16$. Så ganger du: $3 \cdot 16 = 48$. Til slutt legger du til: $2 + 48 = 50$. Kalkulatoren følger den samme rekkefølgen.

  Vil du at noe skal regnes først, setter du parentes rundt det. Da blir $(2 + 3) \cdot 4^2 = 5 \cdot 16 = 80$.

  Vanlig feil: å regne fra venstre mot høyre uten å tenke på rekkefølgen, slik at du starter med $2 + 3 = 5$. Pass også på minus og potens: $-3^2 = -9$, fordi potensen regnes før minus. Men $(-3)^2 = 9$.

## Nøkkelpunkter
- Minus foran en parentes skifter fortegn på alle leddene inne i parentesen.

  Et minus foran en parentes betyr at hele parentesen trekkes fra. Det er det samme som å gange hvert ledd i parentesen med $-1$. Derfor skifter alle leddene fortegn når du tar bort parentesen.

  Slik gjør du det steg for steg:

  1. Skriv av det som står foran parentesen.
  2. Skriv hvert ledd i parentesen med motsatt fortegn.
  3. Trekk sammen like ledd.

  Eksempel:

  $$5x - (2x - 3) = 5x - 2x + 3 = 3x + 3$$

  Kontroll med $x = 1$: $5 - (2 - 3) = 5 + 1 = 6$, og $3 + 3 = 6$.

  Står det et tall foran, som i $-2(x - 5)$, ganger du hvert ledd med $-2$ og får $-2x + 10$.

  Vanlig feil: å bare skifte fortegn på det første leddet, slik at du får $5x - 2x - 3$. Det siste leddet må også skifte fortegn.
- Bare like ledd kan trekkes sammen: $3x + 2x^2$ kan ikke skrives enklere.

  Like ledd har samme bokstav med samme eksponent. $3x$ og $2x$ er like ledd, og $3x + 2x = 5x$. Men $3x$ og $2x^2$ er ikke like ledd, fordi $x$ og $x^2$ er forskjellige størrelser.

  Tenk på $x$ som en lengde og $x^2$ som et areal. Du kan ikke legge sammen meter og kvadratmeter til én størrelse. Det er som å legge sammen epler og pærer. Derfor må $3x + 2x^2$ stå som det står.

  Slik trekker du sammen: samle leddene med $x^2$ for seg, leddene med $x$ for seg og tallene for seg.

  Eksempel:

  $$4x + 3x^2 - x + 2x^2 + 5 = 5x^2 + 3x + 5$$

  Vanlig feil: å skrive $3x + 2x^2 = 5x^3$ eller $5x^2$. Sett inn $x = 2$: $3 \cdot 2 + 2 \cdot 4 = 14$, mens $5 \cdot 2^2 = 20$. Svarene er ulike, så omskrivingen er feil.
- Sjekk et forenklet uttrykk ved å sette inn et tall, for eksempel $x = 2$, i både det opprinnelige og det forenklede uttrykket.

  Et forenklet uttrykk skal ha samme verdi som det opprinnelige for alle tall du setter inn for $x$. Derfor kan du teste svaret ditt: sett inn et tall i begge uttrykkene. Får du ulike svar, har du gjort en feil.

  Velg et tall som $x = 2$ eller $x = 3$. Unngå $0$ og $1$. Med $x = 0$ forsvinner mange ledd, og med $x = 1$ er $x^2$ og $x$ like store. Da kan feil skjule seg.

  Eksempel: du har forenklet $(2x + 3)(x - 4)$ til $2x^2 - 5x - 12$. Sett inn $x = 2$:

  $$(2 \cdot 2 + 3)(2 - 4) = 7 \cdot (-2) = -14$$

  $$2 \cdot 4 - 5 \cdot 2 - 12 = 8 - 10 - 12 = -14$$

  Svarene er like, så forenklingen er trolig riktig. Hadde du skrevet $2x^2 - 12$, ville du fått $8 - 12 = -4$, og feilen ville vist seg.

  Husk: like svar er et godt tegn, men ulike svar beviser at noe er galt.
- Uttrykk for areal: del figuren i rektangler og trekanter, eller bruk en kjent arealformel, og forenkle til slutt.

  Når en figur har sider med ukjente lengder, kan du lage et uttrykk for arealet. Svaret blir et uttrykk med $x$ i stedet for et tall.

  Slik gjør du det steg for steg:

  1. Skriv lengden av hver side med $x$.
  2. Del figuren i rektangler og trekanter, eller bruk en kjent formel, for eksempel for trapes.
  3. Skriv arealet av hver del, og sett parentes rundt sider som $x + 1$.
  4. Legg sammen og forenkle.

  Eksempel: en figur består av et kvadrat med side $x$ og et rektangel med sidene $x$ og $4$ ved siden av. Arealet er $x^2 + 4x$. Hele figuren er også et rektangel med sidene $x$ og $x + 4$, og $x(x + 4) = x^2 + 4x$. To metoder gir samme svar, så det stemmer.

  Vanlig feil: å glemme å dele på $2$ for en trekant, eller å glemme parentesen, slik at $(x + 1) \cdot x$ blir $x + 1 \cdot x$.

## Eksamensoppgaver
### eksamen-1: Lag et uttrykk for arealet av et trapes
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 1
- oppgave: 11
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del1.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_26
- regel: gange-to-parenteser

#### a)
Trapeset $ABCD$ har grunnlinje $AB$ og toppside $CD$, som er parallelle. Høyden i trapeset er $x + 1$. Når vi feller ned normaler fra $C$ og $D$ på $AB$, blir $AB$ delt i tre stykker med lengdene $3$, $x + 1$ og $3$. Toppsiden $CD$ er like lang som det midterste stykket.

Lag et uttrykk for arealet av trapeset, og skriv det så enkelt som mulig.

##### Hint
Finn lengden av $AB$ og $CD$ uttrykt med $x$. Bruk formelen for areal av trapes, eller del figuren i et rektangel og to trekanter.

##### Løsning
$AB = 3 + (x + 1) + 3 = x + 7$ og $CD = x + 1$.
$$A = \frac{(AB + CD) \cdot h}{2} = \frac{(x + 7 + x + 1)(x + 1)}{2} = \frac{(2x + 8)(x + 1)}{2} = (x + 4)(x + 1) = x^2 + 5x + 4$$
Kontroll med et rektangel og to trekanter:
$$(x + 1)^2 + 2 \cdot \frac{3(x + 1)}{2} = x^2 + 2x + 1 + 3x + 3 = x^2 + 5x + 4$$

##### Svar
uttrykk: x^2 + 5x + 4

## Øvingsoppgaver
### oving-1: Trekk sammen
- nivå: lett
- regel: distributiv-lov

#### a)
Forenkle uttrykket $3(2x - 4) - 2(x - 5)$.

##### Hint
Gang ut begge parentesene. Husk at minus foran 2 skifter fortegn inne i den andre parentesen.

##### Løsning
$$3(2x - 4) - 2(x - 5) = 6x - 12 - 2x + 10 = 4x - 2$$

##### Svar
uttrykk: 4x - 2

### oving-2: Gang ut og bruk potensregler
- nivå: middels
- regel: gange-to-parenteser, potensregler

#### a)
Gang ut og forenkle $(2x + 3)(x - 4)$.

##### Hint
Gang hvert ledd i den første parentesen med hvert ledd i den andre.

##### Løsning
$$(2x + 3)(x - 4) = 2x^2 - 8x + 3x - 12 = 2x^2 - 5x - 12$$

##### Svar
uttrykk: 2x^2 - 5x - 12

#### b)
Skriv så enkelt som mulig: $$\frac{a^5 \cdot a^2}{a^4}$$

##### Hint
Legg sammen eksponentene i telleren, og trekk så fra eksponenten i nevneren.

##### Løsning
$$\frac{a^5 \cdot a^2}{a^4} = \frac{a^7}{a^4} = a^{7 - 4} = a^3$$

##### Svar
uttrykk: a^3

## Flervalg
### flervalg-1
- regel: distributiv-lov

Gang ut parentesen: $4(x - 3)$.

- [x] $4x - 12$
  Riktig. Tallet foran parentesen ganges med begge leddene: $4 \cdot x = 4x$ og $4 \cdot (-3) = -12$.
- [ ] $4x - 3$
  Du har bare ganget det første leddet med $4$. Også $-3$ skal ganges med $4$, og det gir $-12$.
- [ ] $4x + 12$
  Fortegnet er feil. $4 \cdot (-3) = -12$, ikke $+12$.
- [ ] $x - 12$
  Du har glemt å gange $x$ med $4$. Begge leddene i parentesen skal ganges: $4x - 12$.

### flervalg-2
- regel: distributiv-lov

Forenkle uttrykket $6x - (2x - 5)$.

- [x] $4x + 5$
  Riktig. Minus foran parentesen skifter fortegn på begge leddene: $6x - 2x + 5 = 4x + 5$.
- [ ] $4x - 5$
  Du har bare skiftet fortegn på det første leddet. Også $-5$ skal skifte fortegn og bli $+5$.
- [ ] $8x + 5$
  Du har skrevet $+2x$. Minus foran parentesen gjør $2x$ til $-2x$, så det blir $6x - 2x = 4x$.
- [ ] $9x$
  Du har trukket sammen $x$-ledd og tall. Bare like ledd kan trekkes sammen: $4x + 5$ kan ikke skrives enklere.

### flervalg-3
- regel: gange-to-parenteser

Gang ut og forenkle $(x + 4)(x - 2)$.

- [x] $x^2 + 2x - 8$
  Riktig. $x \cdot x + x \cdot (-2) + 4 \cdot x + 4 \cdot (-2) = x^2 - 2x + 4x - 8 = x^2 + 2x - 8$.
- [ ] $x^2 - 8$
  Du har bare ganget de første og de siste leddene. De to midterste produktene, $-2x$ og $4x$, mangler.
- [ ] $x^2 + 6x - 8$
  Du har regnet $-2x + 4x$ som $6x$. Med fortegn blir det $-2x + 4x = 2x$.
- [ ] $x^2 + 2x + 8$
  Fortegnet på det siste leddet er feil. $4 \cdot (-2) = -8$.

### flervalg-4
- regel: faktorisere-ut-en-felles-faktor

Sett den største felles faktoren utenfor en parentes: $6x^2 + 3x$.

- [x] $3x(2x + 1)$
  Riktig. Begge leddene inneholder $3$ og $x$. $6x^2 = 3x \cdot 2x$ og $3x = 3x \cdot 1$. Sjekk: $3x(2x + 1) = 6x^2 + 3x$.
- [ ] $3x(2x)$
  Du har glemt $1$ for leddet $3x$. Gang ut og sjekk: $3x \cdot 2x = 6x^2$. Da mangler $+3x$.
- [ ] $3(2x^2 + x)$
  Dette er riktig utregnet, men $x$ er også felles for begge leddene. Den største felles faktoren er $3x$.
- [ ] $3x(2x + 3)$
  Du har ikke delt $3x$ på $3x$. Gang ut og sjekk: $3x(2x + 3) = 6x^2 + 9x$, ikke $6x^2 + 3x$.

### flervalg-5
- regel: potensregler

Regn ut $2^3 \cdot 2^4$ og skriv svaret som én potens.

- [x] $2^7$
  Riktig. Samme grunntall, og ganging gir pluss i eksponenten: $2^{3 + 4} = 2^7 = 128$.
- [ ] $2^{12}$
  Du har ganget eksponentene. Ved ganging av potenser med samme grunntall legger du sammen eksponentene: $3 + 4 = 7$.
- [ ] $4^7$
  Du har ganget grunntallene. Grunntallet $2$ skal stå uendret: $2^3 \cdot 2^4 = 2^7$.
- [ ] $4^{12}$
  Du har ganget både grunntallene og eksponentene. Riktig er å beholde grunntallet og legge sammen eksponentene: $2^7$.

### flervalg-6
- regel: potensregler

Skriv så enkelt som mulig: $$\frac{x^8}{x^2}$$

- [x] $x^6$
  Riktig. Deling gir minus i eksponenten: $x^{8 - 2} = x^6$.
- [ ] $x^4$
  Du har delt eksponentene. Ved deling trekker du fra: $8 - 2 = 6$.
- [ ] $x^{10}$
  Du har lagt sammen eksponentene. Det gjør du ved ganging. Ved deling trekker du fra: $x^6$.
- [ ] $x^{16}$
  Du har ganget eksponentene. Det gjelder potens av potens. Ved deling trekker du fra: $x^6$.

### flervalg-7
- regel: regnerekkefolge

Regn ut $5 + 2 \cdot 3^2$.

- [x] $23$
  Riktig. Potensen først: $3^2 = 9$. Så ganging: $2 \cdot 9 = 18$. Til slutt pluss: $5 + 18 = 23$.
- [ ] $63$
  Du har regnet $5 + 2 = 7$ først. Ganging og potens kommer før pluss, så $7 \cdot 9$ er feil.
- [ ] $41$
  Du har regnet $(2 \cdot 3)^2 = 36$. Potensen gjelder bare $3$, så det blir $2 \cdot 9 = 18$.
- [ ] $121$
  Du har regnet hele $5 + 2 \cdot 3 = 11$ før du opphøyde. Potensen regnes først, og bare $3$ skal opphøyes.

---
tittel: Regresjon og valg av modell
rekkefølge: 1
---
Regresjon gir den funksjonen av valgt type som passer best til dataene. Valget av type skal begrunnes ut fra hvordan dataene utvikler seg og hva vi vet om situasjonen.

## Regler
- **Lineær modell** (fast økning per år): $$f(x) = ax + b$$

  En lineær modell vokser like mye hvert år. Stigningstallet $a$ er økningen per år, og konstantleddet $b$ er verdien når $x = 0$, altså i startåret. Grafen er en rett linje.

  Bruk modellen når dataene øker med omtrent like mange enheter for hvert år. Lineær regresjon i regnearket finner den linjen som passer best.

  Eksempel: En skole har 520 elever i 2020, og elevtallet øker med 15 per år. Med $x$ som år etter 2020 er

  $$f(x) = 15x + 520$$

  I 2026 er $x = 6$, og modellen gir $f(6) = 90 + 520 = 610$ elever.

  Er $a$ negativ, synker størrelsen like mye hvert år.

  Vanlig feil: å tolke $a$ som en prosent. $a = 15$ betyr 15 elever mer per år, ikke 15 % mer. En fast prosentvis økning gir en eksponentiell modell.
- **Eksponentiell modell** (fast prosentvis vekst per år): $$f(x) = a \cdot b^x, \qquad p = (b - 1) \cdot 100$$

  En eksponentiell modell vokser med samme prosent hvert år. $a$ er startverdien, altså verdien når $x = 0$. $b$ er vekstfaktoren: hvert år ganges verdien med $b$. Den prosentvise endringen per år er $p = (b - 1) \cdot 100$.

  Er $b > 1$, vokser størrelsen. Er $0 < b < 1$, synker den, og $p$ blir negativ.

  Eksempel: $f(x) = 2500 \cdot 1{,}06^x$ starter på 2500 og vokser med $(1{,}06 - 1) \cdot 100 = 6$ % per år. Etter 5 år er

  $$f(5) = 2500 \cdot 1{,}06^5 \approx 3346$$

  En modell med $b = 0{,}92$ synker med 8 % per år, fordi $(0{,}92 - 1) \cdot 100 = -8$.

  Vanlig feil: å lese $b = 1{,}06$ som en vekst på 106 %, eller $b = 0{,}92$ som en nedgang på 92 %. Trekk alltid fra 1 først.
- **Potensmodell**: $$f(x) = a \cdot x^b$$

  I en potensmodell står variabelen $x$ i grunntallet, og eksponenten $b$ er et fast tall. Det er motsatt av en eksponentiell modell. Kjennetegnet er at en dobling av $x$ alltid ganger funksjonsverdien med det samme tallet, $2^b$.

  Er $0 < b < 1$, vokser funksjonen stadig langsommere. Det passer for avtagende utbytte, for eksempel at hver ekstra krone i reklame gir mindre ekstra salg. Er $b > 1$, vokser den stadig raskere.

  Eksempel: Salget er $S(x) = 50 \cdot x^{0{,}5}$, der $x$ er reklamebudsjettet i 1000 kr. $S(4) = 50 \cdot 2 = 100$ og $S(16) = 50 \cdot 4 = 200$. Fire ganger så mye reklame gir bare dobbelt så mye salg.

  Potensregresjon krever at alle $x$-verdiene er positive.

  Vanlig feil: å blande $a \cdot x^b$ og $a \cdot b^x$. Spør deg selv: står variabelen nede i grunntallet eller oppe i eksponenten?
- **Gjennomsnittlig årlig vekstfaktor** fra $V_0$ til $V_n$ over $n$ år: $$b = \left(\frac{V_n}{V_0}\right)^{\frac{1}{n}}$$

  I en eksponentiell modell er $V_n = V_0 \cdot b^n$. Løser du for $b$, får du formelen. Del først på $V_0$, så du får $b^n = \frac{V_n}{V_0}$. Ta så $n$-te rot, det vil si opphøy i $\frac{1}{n}$.

  Tallet $b$ er den faste årlige vekstfaktoren som ville gitt samme sluttverdi. Den gjennomsnittlige prosentvise veksten er $(b - 1) \cdot 100$.

  Eksempel: En bolig stiger fra 2,0 til 2,6 millioner kroner på 5 år.

  $$b = \left(\frac{2{,}6}{2{,}0}\right)^{\frac{1}{5}} = 1{,}3^{\frac{1}{5}} \approx 1{,}0539$$

  Prisen har i gjennomsnitt steget med omtrent 5,4 % per år.

  Vanlig feil: å telle antall år feil. Fra 2012 til 2024 er det $2024 - 2012 = 12$ år, ikke 13. Tell avstanden mellom årene, ikke antall årstall i tabellen.

## Nøkkelpunkter
- Velg $x$ som år etter et startår, ikke selve årstallet. Ellers blir tallene i modellen uhåndterlige.

  Bruker du selve årstallet som $x$, blir tallene i modellen ekstreme. I en eksponentiell modell blir $b^{2024}$ et enormt tall, og $a$ blir tilsvarende lite. Små avrundinger gir da store feil. I en lineær modell blir konstantleddet verdien i år 0, som ikke betyr noe.

  Med $x$ som år etter et startår blir $a$ verdien i startåret. Den er lett å tolke og kontrollere.

  Fremgangsmåte: velg det første året i tabellen som startår. Regn ut $x = \text{år} - \text{startår}$ for hvert år. For 2012, 2014 og 2017 blir det $x = 0$, $x = 2$ og $x = 5$.

  Eksempel: Leia er 4200 kr i 2012 og øker med 150 kr per år. Med årstallet som $x$ blir modellen $f(x) = 150x - 297\,600$. Konstantleddet sier at leia var $-297\,600$ kr i år 0. Med $x$ som år etter 2012 blir modellen $f(x) = 150x + 4200$.

  Vanlig feil: å glemme å regne om tilbake. Spør oppgaven om 2030, er $x = 2030 - 2012 = 18$.
- Lineær vekst: like store økninger. Eksponentiell vekst: like store prosentvise økninger. Se på differanser og forhold i tabellen.

  Lineær vekst betyr at det legges til like mye hvert år. Da er differansene mellom påfølgende verdier like. Eksponentiell vekst betyr at verdien ganges med like mye hvert år. Da er forholdene mellom påfølgende verdier like.

  Fremgangsmåte: når $x$ øker i like store steg, regner du ut differansene $f(x + 1) - f(x)$ og forholdene $\frac{f(x + 1)}{f(x)}$. Se hvilke av dem som er omtrent konstante.

  Eksempel: En tabell har verdiene 200, 220, 242 og 266,2 for fire år på rad. Differansene er 20, 22 og 24,2, som vokser. Forholdene er

  $$\frac{220}{200} = 1{,}1, \qquad \frac{242}{220} = 1{,}1, \qquad \frac{266{,}2}{242} = 1{,}1$$

  Veksten er eksponentiell, med 10 % per år.

  Vanlig feil: å sammenligne differanser når årene i tabellen ikke ligger like langt fra hverandre. Regn da om til endring per år, eller bruk regresjon og se hvilken modell som passer best.
- Gjennomsnittlig årlig prosentvis vekst regnes med vekstfaktor, ikke ved å dele den samlede prosenten på antall år.

  Prosentvis vekst gir renters rente. Hvert år regnes prosenten av en større verdi enn året før. Derfor gir 10 % per år i 5 år mer enn 50 % til sammen. Den årlige prosenten er altså mindre enn den samlede prosenten delt på antall år.

  Fremgangsmåte:

  1. Finn den samlede vekstfaktoren. En økning på 50 % gir faktoren 1,5.
  2. Ta $n$-te rot: $b = 1{,}5^{\frac{1}{n}}$.
  3. Gjør om til prosent med $(b - 1) \cdot 100$.

  Eksempel: En aksje stiger 50 % på 5 år. $b = 1{,}5^{\frac{1}{5}} \approx 1{,}0845$, altså omtrent 8,4 % per år.

  Kontroll: 10 % per år ville gitt $1{,}1^5 \approx 1{,}61$, som er en økning på 61 %. Det er for mye.

  Vanlig feil: å svare $\frac{50}{5} = 10$ %. Det regner som om veksten var lineær.
- Et selvstendig arbeid med reelle data følger fem steg: still et spørsmål, hent data (for eksempel fra SSB), velg og lag modell, analyser med derivasjon og vekstfart, og presenter funnene med en vurdering av gyldigheten.

  Fem steg gir et arbeid med rød tråd.

  1. Still et konkret spørsmål som kan besvares med tall, for eksempel «Hvor raskt vokser antall elbiler i kommunen?»
  2. Hent data fra en pålitelig kilde, som SSB, og oppgi kilden.
  3. Velg modelltype ut fra hvordan dataene utvikler seg, og lag modellen med regresjon. Begrunn valget.
  4. Analyser: bruk funksjonsverdier, gjennomsnittlig vekstfart og den deriverte til å svare på spørsmålet.
  5. Presenter funnene, og vurder hvor godt modellen passer og hvor langt fram den kan brukes.

  Eksempel på steg 4: Tenk deg at modellen er $E(x) = 12 \cdot 1{,}25^x$ tusen elbiler, $x$ år etter 2016. Da er $E'(4) = 12 \cdot 1{,}25^4 \cdot \ln 1{,}25 \approx 6{,}5$. I 2020 økte antallet med omtrent 6500 elbiler per år.

  Vanlig feil: å bruke modellen langt utenfor dataene uten å kommentere det. En eksponentiell modell kan ikke vokse for alltid, og det hører med i vurderingen.

## Eksamensoppgaver
### eksamen-1: Leieprisen på en hybel
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING
- regel: gjennomsnittlig-arlig-vekstfaktor, eksponentiell-modell

#### a)
Tabellen viser månedsleia for en hybel noen år.

| År | 2012 | 2014 | 2017 | 2019 | 2022 | 2024 |
|---|---|---|---|---|---|---|
| Leie (kr) | 4200 | 4450 | 4900 | 5150 | 5700 | 6050 |

Hva har den gjennomsnittlige årlige prosentvise økningen i leia vært fra 2012 til 2024?

##### Hint
Det er 12 år. Bruk $b = \left(\frac{6050}{4200}\right)^{\frac{1}{12}}$.

##### Løsning
$$b = \left(\frac{6050}{4200}\right)^{\frac{1}{12}} \approx 1{,}0309$$
Leia har i gjennomsnitt økt med omtrent 3,1 % per år.

##### Svar
tall: 3,1 ± 0,05

#### b)
Bruk tabellen til å lage en eksponentiell modell $g$ for leia $x$ år etter 2012.

##### Hint
Legg inn $x = 0, 2, 5, 7, 10, 12$ og leia i regnearket, og bruk eksponentiell regresjon.

##### Løsning
Eksponentiell regresjon gir
$$g(x) \approx 4193 \cdot 1{,}031^x$$

#### c)
En leietakerforening krever at leia i 2030 ikke skal være høyere enn 6800 kr. Hvor stor årlig prosentvis økning kan leia høyst ha fra 2024 for at kravet skal oppfylles?

##### Hint
Fra 2024 til 2030 er det 6 år. Løs $6050 \cdot b^6 = 6800$.

##### Løsning
$$b = \left(\frac{6800}{6050}\right)^{\frac{1}{6}} \approx 1{,}0197$$
Leia kan øke med høyst omtrent 2,0 % per år.

##### Svar
tall: 2,0 ± 0,05

## Øvingsoppgaver
### oving-1: Tolk en modell med nedgang
- nivå: lett
- regel: eksponentiell-modell

#### a)
Antall abonnenter på et ukeblad er $N(t) = 1200 \cdot 0{,}92^t$, der $t$ er år etter 2020. Hva betyr tallene 1200 og 0,92? Hvor mange abonnenter er det i 2025 ifølge modellen?

##### Hint
$N(0)$ er startverdien. En vekstfaktor under 1 betyr nedgang.

##### Løsning
1200 er antall abonnenter i 2020. Vekstfaktoren 0,92 betyr at antallet synker med 8 % per år.
$$N(5) = 1200 \cdot 0{,}92^5 \approx 791$$

##### Svar
[Nedgang per år (%)] tall: 8
[Abonnenter i 2025] tall: 791 ± 1

### oving-2: Lineær eller eksponentiell prognose
- nivå: middels
- regel: lineaer-modell, eksponentiell-modell

#### a)
En kommune har 3000 innbyggere over 80 år. Én prognose sier at tallet øker med 150 per år, en annen at det øker med 5 % per år. Sammenlign prognosene om 10 år, og forklar hvorfor de spriker mer jo lenger fram vi ser.

##### Hint
Lineær modell: $3000 + 150t$. Eksponentiell modell: $3000 \cdot 1{,}05^t$.

##### Løsning
$$3000 + 150 \cdot 10 = 4500, \qquad 3000 \cdot 1{,}05^{10} \approx 4887$$
Det første året gir begge en økning på 150. Den eksponentielle modellen øker med 5 % av et stadig større tall, så økningen per år vokser, mens den lineære holder seg på 150.

##### Svar
[Lineær prognose] tall: 4500
[Eksponentiell prognose] tall: 4887 ± 1

## Flervalg
### flervalg-1
- regel: lineaer-modell

Antall elever på en skole er $f(x) = 15x + 320$, der $x$ er år etter 2020. Hva betyr tallet 15?

- [x] Antallet øker med 15 elever per år.
  Riktig. I en lineær modell er $a$ den faste økningen per år.
- [ ] Antallet øker med 15 % per år.
  $a = 15$ er en fast økning i antall, ikke en prosent. Fast prosentvis økning gir en eksponentiell modell.
- [ ] Skolen hadde 15 elever i 2020.
  Antallet i 2020 er $f(0) = 320$. Det er konstantleddet $b$.
- [ ] Skolen får 320 elever etter 15 år.
  15 er ikke et antall år. $f(15) = 15 \cdot 15 + 320 = 545$.

### flervalg-2
- regel: eksponentiell-modell

Antall abonnenter er $N(t) = 1500 \cdot 0{,}92^t$. Hva forteller vekstfaktoren 0,92?

- [x] Antallet synker med 8 % per år.
  Riktig. $p = (0{,}92 - 1) \cdot 100 = -8$, altså en nedgang på 8 %.
- [ ] Antallet synker med 92 % per år.
  Du har glemt å trekke fra 1. Med 92 % nedgang ville vekstfaktoren vært 0,08.
- [ ] Antallet synker med 0,92 % per år.
  0,92 er en vekstfaktor, ikke en prosent. Trekk fra 1, og gang med 100.
- [ ] Antallet øker med 92 % per år.
  En vekstfaktor under 1 betyr nedgang. Økning på 92 % ville gitt vekstfaktoren 1,92.

### flervalg-3
- regel: eksponentiell-modell

En by har 5000 innbyggere, og folketallet øker med 4 % per år. Hvilken modell gir folketallet $x$ år senere?

- [x] $f(x) = 5000 \cdot 1{,}04^x$
  Riktig. Fast prosentvis vekst gir en eksponentiell modell med vekstfaktor $1 + \frac{4}{100} = 1{,}04$.
- [ ] $f(x) = 5000 \cdot 0{,}04^x$
  Du har brukt prosenten som vekstfaktor. Vekstfaktoren er $1 + 0{,}04$. Med $0{,}04^x$ ville folketallet nesten forsvunnet etter ett år.
- [ ] $f(x) = 5000 \cdot 1{,}4^x$
  $1{,}4$ betyr 40 % vekst. 4 % gir vekstfaktoren $1{,}04$.
- [ ] $f(x) = 5000 + 200x$
  Det er en lineær modell med 200 flere hvert år. Med fast prosent blir økningen større for hvert år.

### flervalg-4
- regel: potensmodell

Hvilken av funksjonene er en potensmodell?

- [x] $f(x) = 3 \cdot x^{1{,}5}$
  Riktig. Variabelen står i grunntallet, og eksponenten er et fast tall: $a \cdot x^b$.
- [ ] $f(x) = 3 \cdot 1{,}5^x$
  Her står variabelen i eksponenten. Det er en eksponentiell modell, $a \cdot b^x$.
- [ ] $f(x) = 1{,}5x + 3$
  Det er en lineær modell.
- [ ] $f(x) = 3 \cdot e^{1{,}5x}$
  Variabelen står i eksponenten, så det er en eksponentiell modell.

### flervalg-5
- regel: gjennomsnittlig-arlig-vekstfaktor

Et tall økte fra 800 i 2015 til 1200 i 2020. Hva var den gjennomsnittlige årlige prosentvise økningen?

- [x] Omtrent 8,4 %
  Riktig. $b = \left(\frac{1200}{800}\right)^{\frac{1}{5}} = 1{,}5^{\frac{1}{5}} \approx 1{,}084$.
- [ ] 10 %
  Du har delt 50 % på 5 år. Det regner som om veksten var lineær. Bruk vekstfaktoren $1{,}5^{\frac{1}{5}}$.
- [ ] 50 %
  Det er den samlede økningen over fem år, ikke per år.
- [ ] Omtrent 7,0 %
  Du har talt seks år. Fra 2015 til 2020 er det $2020 - 2015 = 5$ år.

### flervalg-6
- regel: eksponentiell-modell

Leia er modellert ved $g(x) = 4193 \cdot 1{,}031^x$, der $x$ er år etter 2012. Hvilket uttrykk gir leia i 2030 ifølge modellen?

- [x] $g(18)$
  Riktig. $x$ er år etter 2012, så 2030 gir $x = 2030 - 2012 = 18$.
- [ ] $g(2030)$
  $x$ er ikke årstallet. Regn om: $x = 2030 - 2012$.
- [ ] $g(19)$
  Du har talt årstallene. Avstanden fra 2012 til 2030 er 18 år.
- [ ] $g(30)$
  Startåret er 2012, ikke 2000. $x = 2030 - 2012 = 18$.

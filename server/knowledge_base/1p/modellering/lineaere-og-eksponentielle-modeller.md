---
tittel: Lineære og eksponentielle modeller
rekkefølge: 1
---
Øker en størrelse med like mye hver gang, passer en lineær modell. Øker den med like mange prosent hver gang, passer en eksponentiell modell. Med regresjon finner du modellen som passer best til en tabell med data.

## Regler
- **Lineær modell** (fast økning $a$ per tidsenhet): $$f(x) = ax + b$$

  I en lineær modell øker eller minker størrelsen med det samme tallet $a$ per tidsenhet. $b$ er verdien ved start, altså når $x = 0$. Modellen passer når endringen er et fast antall, ikke en fast prosent.

  Eksempel: Et lager har 2400 esker og sender ut 150 esker per dag.

  $$f(x) = -150x + 2400$$

  Etter 10 dager er det $f(10) = -1500 + 2400 = 900$ esker igjen.

  Finner du modellen fra to målinger, er $a$ endringen delt på antall tidsenheter mellom målingene.

  Vanlig feil: å bruke en lineær modell for renter eller annen vekst i prosent. Da passer en eksponentiell modell bedre.
- **Eksponentiell modell** (fast prosentvis endring): $$g(x) = a \cdot b^x, \quad b = 1 + \frac{p}{100}$$

  I en eksponentiell modell endres størrelsen med samme prosent $p$ per tidsenhet. $a$ er startverdien, og $b$ er vekstfaktoren. Ved økning er $p$ positiv og $b > 1$. Ved nedgang er $p$ negativ og $b < 1$. For eksempel gir $p = -10$ at $b = 0{,}9$.

  Eksempel: En bakteriekultur har 500 bakterier og øker med 30 % per time.

  $$g(x) = 500 \cdot 1{,}3^x$$

  Etter 4 timer er det $g(4) \approx 1428$ bakterier.

  Vanlig feil: å skrive $b = 30$ eller $b = 0{,}3$. Med 30 % økning er $b = 1{,}3$.
- **Vekstfaktor fra to målinger** som ligger $n$ tidsenheter fra hverandre: $$b = \left(\frac{\text{sluttverdi}}{\text{startverdi}}\right)^{\frac{1}{n}}$$

  Mellom de to målingene er startverdien ganget med vekstfaktoren $n$ ganger. Altså er sluttverdien lik startverdien ganget med $b^n$. Deler du på startverdien, får du $b^n$. For å finne $b$ opphøyer du i $\frac{1}{n}$. Det er det samme som å ta den $n$-te roten.

  Eksempel: En by hadde 8000 innbyggere for 5 år siden og har 9200 nå.

  $$b = \left(\frac{9200}{8000}\right)^{\frac{1}{5}} = 1{,}15^{\frac{1}{5}} \approx 1{,}028$$

  Folketallet har økt med omtrent 2,8 % per år. Du kan også løse likningen $8000 \cdot b^5 = 9200$ i CAS.

  Vanlig feil: å dele den samlede økningen på antall år. 15 % på 5 år er ikke 3 % per år, fordi det blir renters rente: $1{,}03^5 \approx 1{,}159$.
- **Regresjon** (GeoGebra, liste med punkter): $$\text{RegLin}(\text{liste}) \qquad \text{RegEksp}(\text{liste}) \qquad \text{RegPot}(\text{liste})$$

  Regresjon betyr å finne den funksjonen av en bestemt type som passer best til en samling punkter. Du legger punktene inn i en liste i GeoGebra. RegLin gir den beste rette linjen, RegEksp den beste eksponentielle funksjonen og RegPot den beste potensfunksjonen.

  Kommandoen du velger, bestemmer funksjonstypen. Tenk derfor først på situasjonen: er det en fast økning, en fast prosent eller noe annet?

  Eksempel: Et treningssenter har 120, 135, 148 og 165 medlemmer i år 0, 1, 2 og 3. Økningen er omtrent like stor hvert år, så du velger RegLin. Den gir

  $$y = 14{,}8x + 119{,}8$$

  Medlemstallet øker med omtrent 15 per år.

  Vanlig feil: å velge den modellen som ser best ut på skjermen uten å tenke på situasjonen. Sjekk også at modellen gir mening utenfor punktene.

## Nøkkelpunkter
- Lineær vekst: like stor økning hver gang. Eksponentiell vekst: like stor prosentvis økning hver gang.

  Ved lineær vekst kommer det til et fast antall hver gang. Ved eksponentiell vekst kommer det til en fast prosent av det som er der fra før. Det som er der, blir større og større. Derfor blir den eksponentielle økningen større og større i antall.

  Slik avgjør du det fra en tabell med like steg: Regn ut differansene. Er de like, er veksten lineær. Del så hver verdi på den forrige. Er forholdene like, er veksten eksponentiell.

  Eksempel: Tallene er 200, 240, 288 og $345{,}6$. Differansene er 40, 48 og $57{,}6$, så veksten er ikke lineær.

  $$\frac{240}{200} = 1{,}2 \qquad \frac{288}{240} = 1{,}2 \qquad \frac{345{,}6}{288} = 1{,}2$$

  Veksten er eksponentiell med 20 % per steg.

  Vanlig feil: å se at tallene øker raskt og kalle det eksponentielt uten å regne ut forholdene.
- «Vis at modellen er god»: tegn punktene og grafen i samme koordinatsystem, eller gjør regresjon og sammenlign tallene med modellen.

  Det finnes to vanlige måter å vise dette på. Den første er å tegne punktene fra tabellen og grafen til modellen i samme koordinatsystem. Ligger punktene nær grafen, er modellen god. Den andre er å gjøre regresjon på punktene og sammenligne tallene med tallene i modellen.

  Slik gjør du det i GeoGebra: Skriv punktene inn i regnearket, og lag en liste med punkter. Skriv inn modellen. Se om grafen går nær punktene. Ta skjermbilde, og skriv en setning om hva du ser.

  Eksempel: Modellen $f(x) = 50x + 300$ skal passe til målingene $(0, 305)$, $(2, 398)$ og $(4, 502)$. Modellen gir 300, 400 og 500. Avvikene er bare 5, 2 og 2, så modellen er god.

  Vanlig feil: å bare skrive «grafen passer». Begrunn med tall eller med et skjermbilde.
- Tolk $b$ i $a \cdot b^x$ som prosent: $b = 1{,}2$ betyr 20 % økning per tidsenhet.

  Vekstfaktoren er 1 pluss endringen skrevet som desimaltall. Trekker du fra 1 og ganger med 100, får du prosenten. Er svaret positivt, er det vekst. Er det negativt, er det nedgang.

  $$b = 1{,}2 \quad\Rightarrow\quad 1{,}2 - 1 = 0{,}2 = 20\,\%$$

  Eksempel: $b = 0{,}85$ gir $0{,}85 - 1 = -0{,}15$. Det er 15 % nedgang per tidsenhet. $b = 1{,}035$ gir 3,5 % økning.

  Skriv tolkningen med tidsenheten: «Antallet øker med 20 % per måned.»

  Vanlig feil: å lese $b = 1{,}2$ som 1,2 % eller 120 % økning.
- Stigningstallet mellom to punkter på en eksponentiell graf er den gjennomsnittlige økningen per tidsenhet i den perioden.

  En eksponentiell graf er krum, så økningen per tidsenhet er ikke lik hele tiden. Stigningstallet til linjen gjennom to punkter gir likevel den gjennomsnittlige økningen per tidsenhet mellom punktene. Det er den samme formelen som for gjennomsnittlig vekstfart.

  Slik gjør du det: Regn ut funksjonsverdiene i de to punktene. Trekk fra, og del på avstanden i $x$. Skriv tolkningen med enheter.

  Eksempel: $g(x) = 500 \cdot 1{,}3^x$ er antall bakterier etter $x$ timer. Da er $g(1) = 650$ og $g(4) \approx 1428$.

  $$\frac{g(4) - g(1)}{4 - 1} \approx \frac{1428 - 650}{3} \approx 259$$

  Fra time 1 til time 4 økte antallet i gjennomsnitt med omtrent 259 bakterier per time.

  Vanlig feil: å tolke svaret som en prosent. Stigningstallet er et antall per tidsenhet.
- Se figuren [Lineær og eksponentiell vekst](kb:1p/modellering/figur/lineaer-og-eksponentiell-vekst). Eksponentiell vekst starter sakte, men går alltid forbi lineær vekst til slutt.

  Figuren viser en lineær og en eksponentiell størrelse som begge starter på 1000. Med glidebryterne velger du den faste økningen per år og prosenten per år. Under grafen ser du verdiene etter 20 år og når den eksponentielle går forbi.

  Eksponentiell vekst starter sakte fordi prosenten først regnes av et lite tall. Men økningen blir større hvert år, mens den lineære økningen er lik. Før eller siden blir den eksponentielle økningen per år størst, og da tar den igjen forspranget.

  Eksempel: Med 100 per år og 7 % går den eksponentielle forbi etter omtrent 11 år. Sett prosenten til 10. Da er økningen det første året 100 for begge, og etterpå vokser den eksponentielle raskest hele tiden.

  Vanlig feil: å konkludere ut fra en kort periode. Med 100 per år og 5 % ligger den lineære øverst i alle de 20 årene figuren viser. Regner du videre, går den eksponentielle forbi etter omtrent 27 år.

## Eksamensoppgaver
### eksamen-1: Brukere av en app
- eksamen: 1P vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V25_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/1P_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: eksponentiell-modell, regresjon

#### a)
Tabellen viser antall nye brukere av en app i noen måneder. $x$ er antall måneder etter desember 2023, så $x = 1$ er januar 2024.

| $x$ | 1 | 4 | 7 | 10 | 13 |
|---|---|---|---|---|---|
| Nye brukere | 470 | 840 | 1420 | 2490 | 4300 |

Vis at funksjonen $A(x) = 400 \cdot 1{,}2^x$ er en god modell for antall nye brukere.

##### Hint
Legg punktene inn i en liste og gjør eksponentiell regresjon, eller tegn punktene og grafen til $A$ i samme koordinatsystem.

##### Løsning
Eksponentiell regresjon på punktene gir omtrent
$$y = 395 \cdot 1{,}20^x$$
som er svært nær $A(x) = 400 \cdot 1{,}2^x$. Modellverdiene $A(1) = 480$, $A(4) \approx 829$, $A(7) \approx 1433$, $A(10) \approx 2477$ og $A(13) \approx 4280$ ligger nær tallene i tabellen. Modellen er god.

#### b)
Gi en praktisk tolkning av tallet $1{,}2$ i modellen.

##### Hint
$1{,}2$ er en vekstfaktor.

##### Løsning
Antall nye brukere øker med 20 % hver måned.

#### c)
Bestem stigningstallet til linja gjennom $(3, A(3))$ og $(12, A(12))$. Gi en praktisk tolkning av svaret.

##### Hint
Regn ut $A(3)$ og $A(12)$ med CAS.

##### Løsning
$$\frac{A(12) - A(3)}{12 - 3} = \frac{400 \cdot 1{,}2^{12} - 400 \cdot 1{,}2^3}{9} \approx \frac{3566{,}4 - 691{,}2}{9} \approx 319$$
Fra mars 2024 til desember 2024 økte antall nye brukere i gjennomsnitt med omtrent 319 per måned.

##### Svar
tall: 319 ± 1

#### d)
Hvor mange nye brukere får appen i juni 2025, ifølge modellen?

##### Hint
Juni 2025 er 18 måneder etter desember 2023.

##### Løsning
$$A(18) = 400 \cdot 1{,}2^{18} \approx 10\,649$$
Modellen gir omtrent 10 600 nye brukere i juni 2025.

##### Svar
tall: 10649 ± 50

### eksamen-2: Lineær eller eksponentiell vekst?
- eksamen: 1P høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://www.matematikk.net/res/eksamen/1P/eks/LK20/1P_H24_LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/1P_2024_h%C3%B8st_LK20_L%C3%98SNING
- regel: lineaer-modell, eksponentiell-modell, vekstfaktor-fra-to-malinger

#### a)
For 6 måneder siden hadde en nettavis 12 000 abonnenter. I dag har den 15 000.

Sett opp et uttrykk for en funksjon $f$ som beskriver utviklingen dersom antallet abonnenter har økt med like mange hver måned. La $x$ være antall måneder etter det første tidspunktet.

##### Hint
Like mange hver måned gir en lineær funksjon. Del økningen på 6.

##### Løsning
Økningen er $15\,000 - 12\,000 = 3000$ på 6 måneder, altså $\frac{3000}{6} = 500$ per måned.
$$f(x) = 500x + 12\,000$$

##### Svar
uttrykk: 500x + 12000

#### b)
Sett opp et uttrykk for en funksjon $g$ som beskriver utviklingen dersom antallet har økt med like mange prosent hver måned.

##### Hint
Samme prosent hver måned gir en eksponentiell funksjon. Finn vekstfaktoren $b$ fra $12\,000 \cdot b^6 = 15\,000$.

##### Løsning
$$b = \left(\frac{15\,000}{12\,000}\right)^{\frac{1}{6}} = 1{,}25^{\frac{1}{6}} \approx 1{,}038$$
$$g(x) = 12\,000 \cdot 1{,}038^x$$
Antallet har da økt med omtrent 3,8 % per måned.

##### Svar
[vekstfaktor] tall: 1,038 ± 0,001

## Øvingsoppgaver
### oving-1: Verdien av en bil
- nivå: lett
- regel: eksponentiell-modell

#### a)
Verdien av en bil er gitt ved $V(t) = 300\,000 \cdot 0{,}85^t$ kroner, der $t$ er antall år etter kjøpet. Tolk tallene $300\,000$ og $0{,}85$, og finn verdien etter 4 år.

##### Hint
$300\,000$ er verdien når $t = 0$. Vekstfaktoren $0{,}85$ svarer til en nedgang i prosent.

##### Løsning
Bilen kostet 300 000 kroner, og verdien synker med 15 % per år.
$$V(4) = 300\,000 \cdot 0{,}85^4 \approx 156\,602$$
Etter 4 år er bilen verdt omtrent 156 600 kroner.

##### Svar
[verdi etter 4 år] tall: 156602 ± 5

## Flervalg
### flervalg-1
- regel: eksponentiell-modell

En bakteriekultur har 500 bakterier og øker med 30 % hver time. Hvilken modell passer?

- [x] $g(x) = 500 \cdot 1{,}3^x$
  Riktig. Fast prosentvis økning gir en eksponentiell modell med $b = 1 + \frac{30}{100} = 1{,}3$.
- [ ] $g(x) = 500 \cdot 0{,}3^x$
  $b = 0{,}3$ betyr at bare 30 % blir igjen hver time. Med 30 % økning er $b = 1{,}3$.
- [ ] $g(x) = 500 \cdot 30^x$
  $b = 30$ betyr at antallet blir tretti ganger så stort hver time. Gjør prosenten om til vekstfaktor: $1{,}3$.
- [ ] $g(x) = 150x + 500$
  Det er en lineær modell med 150 nye bakterier hver time. Økning i prosent gir en eksponentiell modell.

### flervalg-2
- regel: lineaer-modell

Et gavekort er verdt 2400 kroner. Ida bruker 150 kroner av det hver måned. Hvilken modell gir verdien etter $x$ måneder?

- [x] $f(x) = -150x + 2400$
  Riktig. Verdien minker med like mye hver måned, så modellen er lineær med $a = -150$ og $b = 2400$.
- [ ] $f(x) = 150x + 2400$
  Verdien minker, så stigningstallet må være negativt.
- [ ] $f(x) = 2400 \cdot 0{,}85^x$
  Det er en eksponentiell modell der verdien synker med 15 % per måned. Her minker verdien med et fast beløp.
- [ ] $f(x) = 2400x - 150$
  Du har byttet om tallene. Endringen per måned ganges med $x$, og startverdien står alene.

### flervalg-3
- regel: eksponentiell-modell

I modellen $A(x) = 400 \cdot 1{,}2^x$ er $x$ antall måneder. Hva betyr tallet $1{,}2$?

- [x] Antallet øker med 20 % per måned.
  Riktig. $1{,}2 - 1 = 0{,}2 = 20$ %.
- [ ] Antallet øker med $1{,}2$ % per måned.
  $1{,}2$ er vekstfaktoren, ikke prosenten. Trekk fra 1: $0{,}2$ er 20 %.
- [ ] Antallet øker med 120 % per måned.
  Det ville gitt $b = 2{,}2$. Ny verdi er 120 % av den gamle, så økningen er 20 %.
- [ ] Antallet øker med $1{,}2$ hver måned.
  Det ville vært en lineær modell. I $a \cdot b^x$ ganges antallet med $1{,}2$ hver måned.

### flervalg-4
- regel: vekstfaktor-fra-to-malinger

En verdi øker fra 8000 til 9200 på 5 år, med like mange prosent hvert år. Hva er den årlige vekstfaktoren?

- [x] $b \approx 1{,}028$
  Riktig. $b = \left(\frac{9200}{8000}\right)^{\frac{1}{5}} = 1{,}15^{\frac{1}{5}} \approx 1{,}028$.
- [ ] $b = 1{,}03$
  Du har delt 15 % på 5 år. Det blir renters rente: $1{,}03^5 \approx 1{,}159$, som er mer enn $1{,}15$.
- [ ] $b = 1{,}15$
  $1{,}15$ er vekstfaktoren for alle 5 årene. Ta femte rot for å få vekstfaktoren per år.
- [ ] $b \approx 0{,}972$
  Du har byttet om start og slutt. Verdien øker, så $b$ må være større enn 1.

### flervalg-5
- regel: lineaer-modell, eksponentiell-modell

En tabell viser verdiene 200, 240, 288 og $345{,}6$ med like lange steg. Hvilken modell passer?

- [x] Eksponentiell, med 20 % økning per steg
  Riktig. $\frac{240}{200} = \frac{288}{240} = \frac{345{,}6}{288} = 1{,}2$.
- [ ] Lineær, med 40 mer per steg
  Bare den første økningen er 40. Deretter øker verdien med 48 og $57{,}6$.
- [ ] Eksponentiell, med 40 % økning per steg
  Du har brukt økningen i det første steget, 40, som prosent. Den er 20 % av 200.
- [ ] Lineær, fordi tallene øker hver gang
  Tallene øker, men ikke med like mye. Regn ut forholdene før du velger modell.

### flervalg-6
- regel: regresjon

Du har en liste med målepunkter som øker med omtrent samme prosent hver gang. Hvilken GeoGebra-kommando bruker du for å finne en modell?

- [x] $\text{RegEksp}(\text{liste})$
  Riktig. RegEksp tilpasser en eksponentiell funksjon til punktene.
- [ ] $\text{RegLin}(\text{liste})$
  RegLin gir en rett linje. Den passer når punktene øker med like mye hver gang.
- [ ] $\text{RegPot}(\text{liste})$
  RegPot gir en potensfunksjon $a \cdot x^b$. Fast prosentvis økning gir en eksponentiell modell.
- [ ] $\text{Ekstremalpunkt}(\text{liste})$
  Ekstremalpunkt finner toppunkt eller bunnpunkt på en graf. Den lager ingen modell fra punkter.

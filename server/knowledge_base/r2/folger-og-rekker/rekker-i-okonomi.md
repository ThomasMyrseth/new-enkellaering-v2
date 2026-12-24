---
tittel: Rekker i økonomi
rekkefølge: 2
---
Sparing med faste innskudd og lån med faste terminbeløp gir geometriske rekker. Nøkkelen er å skrive opp hvor mange renteår hvert beløp får.

## Regler
- **Sluttverdi av faste innskudd** (innskudd $P$ i begynnelsen av hvert av $n$ år, rentefaktor $q = 1 + r$): $$S = P q + P q^2 + \dots + P q^n = P q \cdot \frac{q^n - 1}{q - 1}$$

  Sluttverdien $S$ er hvor mye du har på kontoen etter at rentene for siste år er lagt til. Her er $P$ innskuddet, $r$ renten som desimaltall og $q = 1 + r$ rentefaktoren. Hvert renteår ganger et beløp med $q$. Det første innskuddet står i $n$ år og blir $P q^n$. Det siste står i ett år og blir $P q$.

  Leddene $P q, P q^2, \dots, P q^n$ danner en geometrisk rekke med $a_1 = P q$, kvotient $q$ og $n$ ledd. Sumformelen for geometriske rekker gir uttrykket til høyre.

  Eksempel: Du setter inn 10 000 kroner i begynnelsen av hvert år i 5 år. Renten er 4 %, så $q = 1{,}04$:

  $$S = 10\,000 \cdot 1{,}04 \cdot \frac{1{,}04^5 - 1}{0{,}04} \approx 56\,330$$

  Du har omtrent 56 330 kroner etter 5 år.

  Vanlig feil: å glemme faktoren $q$ foran brøken. Den hører med fordi også det siste innskuddet får ett års renter.
- **Nåverdi av faste terminbeløp** ($n$ terminer $T$, første etter ett år): $$L = \frac{T}{q} + \frac{T}{q^2} + \dots + \frac{T}{q^n} = \frac{T}{q} \cdot \frac{1 - q^{-n}}{1 - q^{-1}}$$

  Nåverdien er hva fremtidige beløp er verdt i dag. Et beløp $T$ som betales om $k$ år, er verdt $\frac{T}{q^k}$ i dag. Grunnen er at $\frac{T}{q^k}$ satt i banken i dag vokser til nettopp $T$ etter $k$ år. Å dele på $q^k$ kalles å diskontere.

  For et lån er summen av nåverdiene til alle terminbeløpene lik lånebeløpet $L$. Leddene danner en geometrisk rekke med $a_1 = \frac{T}{q}$ og kvotient $q^{-1} = \frac{1}{q}$. Sumformelen gir uttrykket til høyre.

  Eksempel: Hvor mye kan du låne hvis du betaler 20 000 kroner ved slutten av hvert av de neste 4 årene, og renten er 5 %?

  $$L = \frac{20\,000}{1{,}05} \cdot \frac{1 - 1{,}05^{-4}}{1 - 1{,}05^{-1}} \approx 70\,919$$

  Vanlig feil: å gange med $q^k$ i stedet for å dele. Nåverdien skal alltid være mindre enn beløpet som betales senere.
- **Annuitetslån** (lån $L$, rente $r$, $n$ terminer): $$T = \frac{L \cdot r}{1 - (1 + r)^{-n}}$$

  I et annuitetslån er terminbeløpet $T$ like stort hver gang. Det dekker både renter og avdrag. Formelen gir $T$ når du kjenner lånet $L$, renten $r$ som desimaltall og antall terminer $n$. Første termin betales én periode etter at lånet er tatt opp.

  Formelen kommer fra nåverdiformelen. Der er $1 - q^{-1} = \frac{q - 1}{q} = \frac{r}{q}$, så

  $$L = \frac{T}{q} \cdot \frac{q}{r} \cdot \left(1 - q^{-n}\right) = \frac{T \left(1 - q^{-n}\right)}{r}$$

  Løser du for $T$ og bytter $q$ med $1 + r$, får du regelen.

  Eksempel: Et lån på 200 000 kroner med 5 % rente skal betales med 5 årlige terminer:

  $$T = \frac{200\,000 \cdot 0{,}05}{1 - 1{,}05^{-5}} \approx 46\,195$$

  Til sammen betaler du omtrent $5 \cdot 46\,195 = 230\,975$ kroner, så rentene blir omtrent 30 975 kroner.

  Vanlig feil: å sette inn $r = 5$ i stedet for $r = 0{,}05$. Renten skal alltid være et desimaltall i formelen.

## Nøkkelpunkter
- Tegn en tidslinje og tell renteår for hvert beløp før du summerer.

  De fleste feil i sparing og lån kommer av at et beløp får ett renteår for mye eller for lite. En tidslinje viser nøyaktig hvor lenge hvert beløp står. Da ser du eksponentene direkte, og du ser om rekken starter på $q^0$, $q^1$ eller noe annet.

  Slik gjør du det:
  1. Tegn en linje med ett merke per år.
  2. Marker hvert innskudd eller terminbeløp, og marker tidspunktet du skal finne verdien ved.
  3. Tell antall år fra hvert beløp til dette tidspunktet. Det er eksponenten til $q$.

  Eksempel: Du setter inn 5000 kroner 1. januar 2027, 2028 og 2029. Renten er 3 %. Etter at rentene for 2029 er lagt til, har innskuddene stått i 3, 2 og 1 år:

  $$5000 \cdot 1{,}03^3 + 5000 \cdot 1{,}03^2 + 5000 \cdot 1{,}03 \approx 15\,918$$

  Spør oppgaven om verdien rett etter innskuddet 1. januar 2029, blir eksponentene 2, 1 og 0. Da er svaret omtrent 15 455 kroner.
- Innskudd i starten av året får renter samme år. Det gir faktoren $q$ foran.

  Setter du inn pengene 1. januar, står de hele året og får renter. Selv det siste innskuddet får da ett renteår. Derfor er minste potens $q^1$, og hele summen får faktoren $q$ foran. Setter du inn pengene 31. desember, får det siste innskuddet ingen renter. Da starter rekken på $q^0 = 1$, og sluttverdien blir

  $$S = P \cdot \frac{q^n - 1}{q - 1}$$

  Les derfor oppgaven nøye: står det «i begynnelsen av året» eller «ved slutten av året»?

  Eksempel: 10 000 kroner hvert år i 3 år med 5 % rente. Innskudd i starten av året gir

  $$10\,000 \cdot 1{,}05 \cdot \frac{1{,}05^3 - 1}{0{,}05} = 33\,101{,}25$$

  Innskudd ved slutten av året gir $10\,000 \cdot \frac{1{,}05^3 - 1}{0{,}05} = 31\,525$. Forskjellen er nøyaktig én faktor $1{,}05$.

  Vanlig feil: å bruke samme formel for begge tilfeller uten å tenke på når pengene settes inn.
- Nåverdi: hvert terminbeløp diskonteres tilbake til tidspunktet lånet tas opp.

  Penger på ulike tidspunkter kan ikke legges rett sammen, fordi de har ulik verdi. Når du skal sammenligne terminbeløpene med lånet, flytter du alle beløpene til samme tidspunkt: dagen lånet tas opp. Et beløp som betales $k$ år senere, deler du på $q^k$. Summen av disse nåverdiene skal være lik lånet.

  Slik gjør du det:
  1. Tell hvor mange år etter låneopptaket hver termin betales.
  2. Del hvert terminbeløp på $q$ opphøyd i dette antallet.
  3. Summer, og sett summen lik lånebeløpet.

  Eksempel: Et lån betales med 50 000 kroner etter 1, 2 og 3 år. Renten er 6 %:

  $$L = \frac{50\,000}{1{,}06} + \frac{50\,000}{1{,}06^2} + \frac{50\,000}{1{,}06^3} \approx 133\,651$$

  Lånet var altså på omtrent 133 651 kroner, selv om du betaler 150 000 kroner til sammen. Forskjellen er rentene.

  Vanlig feil: å bruke $q^0$ for første termin. Den betales etter ett år og skal deles på $q^1$.
- Ukjent rentesats løses med CAS: sett opp likningen og bruk «Løs».

  Når renten er ukjent, står $r$ i mange potenser, for eksempel $(1 + r)^{-1}$ til $(1 + r)^{-25}$. En slik likning kan du ikke løse for hånd. Derfor er dette en oppgave for Del 2. Din jobb er å sette opp riktig likning. CAS gjør resten.

  Slik gjør du det:
  1. Sett opp likningen med $r$ som ukjent: summen av nåverdiene er lik lånet, eller sluttverdien er lik målet.
  2. Skriv likningen i CAS og bruk «Løs» med $r$ som ukjent.
  3. Får du flere løsninger, velger du den positive. Skriv svaret i prosent.

  Eksempel: Et lån på 100 000 kroner betales med 23 000 kroner etter hvert av de 5 neste årene. Likningen er

  $$\frac{23\,000 \left(1 - (1 + r)^{-5}\right)}{r} = 100\,000$$

  CAS gir $r \approx 0{,}0485$. Rentesatsen er omtrent 4,85 %.

  Tips: sett svaret inn i likningen igjen for å kontrollere det. Vanlig feil: å regne med feil antall terminer når første og siste betaling er gitt som datoer.

## Eksamensoppgaver
### eksamen-2: Sparing og lån
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING
- regel: sluttverdi-av-faste-innskudd, naverdi-av-faste-terminbelop

#### a)
Emil setter inn et fast beløp på en konto 1. januar hvert år fra 2027 til og med 2046. Han vil ha 1 500 000 kroner på kontoen etter at rentene for 2046 er lagt til. Den årlige renten er 3 %. Hvor stort må det årlige beløpet være?

##### Hint
Det er 20 innskudd. Det første får 20 renteår, det siste 1 renteår.

##### Løsning
$$P \cdot 1{,}03 \cdot \frac{1{,}03^{20} - 1}{0{,}03} = 1\,500\,000 \quad\Rightarrow\quad P \approx 54\,198$$
Emil må sette inn omtrent 54 200 kroner hvert år.

##### Svar
tall: 54198 ± 5

#### b)
Emil tar opp et lån på 2 000 000 kroner 1. januar 2027. Han betaler 120 000 kroner hvert år, første gang 1. januar 2028 og siste gang 1. januar 2052. Hvilken årlig rentesats har han regnet med?

##### Hint
Det er 25 terminer. Summen av nåverdiene av terminbeløpene skal være lik lånet.

##### Løsning
$$\sum_{k=1}^{25} \frac{120\,000}{(1 + r)^k} = 2\,000\,000$$
CAS gir $r \approx 0{,}034$. Emil har regnet med en rentesats på omtrent 3,4 %.

##### Svar
[rentesats (%)] tall: 3,4 ± 0,05

## Øvingsoppgaver
### oving-3: Terminbeløp på et annuitetslån
- nivå: middels
- regel: annuitetslan

#### a)
Et annuitetslån på 500 000 kroner skal betales tilbake med 10 årlige terminer. Renten er 4 % per år, og første termin betales ett år etter at lånet er tatt opp. Finn terminbeløpet.

##### Hint
Bruk formelen for annuitetslån med $r = 0{,}04$ og $n = 10$.

##### Løsning
$$T = \frac{500\,000 \cdot 0{,}04}{1 - 1{,}04^{-10}} \approx 61\,645$$
Terminbeløpet er omtrent 61 645 kroner.

##### Svar
tall: 61645 ± 1

## Flervalg
### flervalg-1
- regel: sluttverdi-av-faste-innskudd

Du setter inn 8000 kroner 1. januar hvert år i 6 år. Renten er 3 %. Hvilket uttrykk gir beløpet på kontoen etter at rentene for det siste året er lagt til?

- [x] $8000 \cdot 1{,}03 \cdot \frac{1{,}03^6 - 1}{0{,}03}$
  Riktig. Innskuddene får 6, 5, …, 1 renteår. Rekken $8000 \cdot 1{,}03 + \dots + 8000 \cdot 1{,}03^6$ har $a_1 = 8000 \cdot 1{,}03$, $k = 1{,}03$ og 6 ledd.
- [ ] $8000 \cdot \frac{1{,}03^6 - 1}{0{,}03}$
  Du har glemt faktoren $q = 1{,}03$ foran. Det gjelder innskudd ved slutten av året. Her får også det siste innskuddet ett års renter.
- [ ] $6 \cdot 8000 \cdot 1{,}03^6$
  Du har gitt alle innskuddene 6 renteår. Bare det første står i 6 år, det siste står i 1 år.
- [ ] $8000 \cdot 1{,}03 \cdot \frac{1{,}03^5 - 1}{0{,}03}$
  Du har brukt $n - 1$ i eksponenten. Det er 6 innskudd, så sumformelen skal ha $q^6$.

### flervalg-2
- regel: sluttverdi-av-faste-innskudd

Du setter inn 5000 kroner 1. januar 2027, 2028 og 2029. Renten er 2 %. Hvor mye står på kontoen rett etter innskuddet 1. januar 2029?

- [x] 15 302 kroner
  Riktig. Innskuddene har stått i 2, 1 og 0 år: $5000 \left(1{,}02^2 + 1{,}02 + 1\right) = 15\,302$.
- [ ] 15 608,04 kroner
  Du har tatt med rentene for 2029. Rett etter siste innskudd har det stått i 0 år, så eksponentene er 2, 1 og 0.
- [ ] 15 000 kroner
  Du har ikke tatt med noen renter. De to første innskuddene har stått i 2 og 1 år.
- [ ] 15 606 kroner
  Du har gitt alle innskuddene 2 renteår. Tell år for hvert beløp på en tidslinje.

### flervalg-3
- regel: naverdi-av-faste-terminbelop

Et beløp på 10 000 kroner skal betales om 2 år. Renten er 5 %. Hva er nåverdien av beløpet?

- [x] Omtrent 9070 kroner
  Riktig. $\frac{10\,000}{1{,}05^2} \approx 9070{,}29$.
- [ ] 11 025 kroner
  Du har ganget med $1{,}05^2$. Nåverdien finner du ved å dele, og den skal være mindre enn 10 000.
- [ ] Omtrent 9524 kroner
  Du har bare diskontert ett år. Beløpet betales om 2 år, så du deler på $1{,}05^2$.
- [ ] 9025 kroner
  Du har trukket fra 5 % hvert år, $10\,000 \cdot 0{,}95^2$. Å diskontere er å dele på $1{,}05$, og det er ikke det samme.

### flervalg-4
- regel: naverdi-av-faste-terminbelop

Et lån betales med 30 000 kroner etter 1, 2 og 3 år. Renten er 4 %. Hvilket uttrykk gir lånebeløpet?

- [x] $\frac{30\,000}{1{,}04} + \frac{30\,000}{1{,}04^2} + \frac{30\,000}{1{,}04^3}$
  Riktig. Hver termin deles på $1{,}04$ opphøyd i antall år etter låneopptaket.
- [ ] $30\,000 + \frac{30\,000}{1{,}04} + \frac{30\,000}{1{,}04^2}$
  Du har brukt $q^0$ for første termin. Den betales etter ett år og skal deles på $1{,}04$.
- [ ] $30\,000 \cdot 1{,}04 + 30\,000 \cdot 1{,}04^2 + 30\,000 \cdot 1{,}04^3$
  Du har ganget i stedet for å dele. Nåverdien av et senere beløp er mindre enn beløpet.
- [ ] $3 \cdot 30\,000$
  Du har ikke diskontert. Penger på ulike tidspunkter kan ikke legges rett sammen.

### flervalg-5
- regel: annuitetslan

Et annuitetslån på 100 000 kroner har 6 % rente og 10 årlige terminer. Hvilket uttrykk gir terminbeløpet?

- [x] $\frac{100\,000 \cdot 0{,}06}{1 - 1{,}06^{-10}}$
  Riktig. $T = \frac{L \cdot r}{1 - (1 + r)^{-n}}$ med $L = 100\,000$, $r = 0{,}06$ og $n = 10$.
- [ ] $\frac{100\,000 \cdot 6}{1 - 1{,}06^{-10}}$
  Du har satt inn $r = 6$. Renten skal være et desimaltall, $r = 0{,}06$.
- [ ] $\frac{100\,000}{10} + 100\,000 \cdot 0{,}06$
  Det er første termin i et serielån. I et annuitetslån er alle terminene like, og de er mindre enn dette.
- [ ] $\frac{100\,000 \cdot 0{,}06}{1 - 1{,}06^{10}}$
  Du har mistet minustegnet i eksponenten. Da blir nevneren negativ, og terminbeløpet også.

### flervalg-6
- regel: annuitetslan

Et annuitetslån på 200 000 kroner med 5 % rente har 5 årlige terminer på 46 195 kroner. Hvor mye betaler du i renter til sammen?

- [x] 30 975 kroner
  Riktig. Du betaler $5 \cdot 46\,195 = 230\,975$ kroner. Rentene er det som overstiger lånet: $230\,975 - 200\,000 = 30\,975$.
- [ ] 230 975 kroner
  Det er alt du betaler, både renter og avdrag. Trekk fra lånebeløpet for å finne rentene.
- [ ] 50 000 kroner
  Du har regnet 5 % av hele lånet hvert år. Lånet blir mindre etter hver termin, så rentene blir også mindre.
- [ ] 10 000 kroner
  Det er bare rentene for det første året, $200\,000 \cdot 0{,}05$. Spørsmålet gjelder alle fem årene.

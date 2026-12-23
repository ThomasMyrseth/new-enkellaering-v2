---
tittel: Sparing og annuitetslån
rekkefølge: 4
---
Faste innskudd på en konto med rente og faste terminbeløp på et lån gir geometriske rekker. Sluttverdien av sparing er en sum av framtidige verdier, og et lån er summen av nåverdiene av terminbeløpene.

## Regler
- **Sparing** (beløp $B$ ved starten av hver periode, rentefaktor $k = 1 + \frac{p}{100}$, verdien like etter innskudd nummer $n$): $$S_n = B + Bk + Bk^2 + \dots + Bk^{n - 1} = B \cdot \frac{k^n - 1}{k - 1}$$

  Du setter inn det samme beløpet $B$ ved starten av hver periode, og banken gir rente. Formelen gir hvor mye som står på kontoen like etter innskudd nummer $n$.

  Hvorfor: det siste innskuddet er nettopp satt inn og har ikke fått rente. Det er verdt $B$. Det nest siste har fått rente i én periode og er verdt $Bk$. Det første har fått rente i $n - 1$ perioder og er verdt $Bk^{n - 1}$. Summen er en geometrisk rekke med $a_1 = B$ og kvotient $k$.

  Eksempel: Ole setter inn $20\,000$ kroner i begynnelsen av hvert år, og renten er $5\,\%$. Like etter det åttende innskuddet har han

  $$S_8 = 20\,000 \cdot \frac{1{,}05^8 - 1}{1{,}05 - 1} \approx 190\,982$$

  kroner.

  Vanlig feil: å gi det siste innskuddet rente. Formelen gjelder akkurat når det siste innskuddet er satt inn. Skal verdien regnes ut senere, må du gange med $k$ for hver periode etterpå.
- **Annuitetslån** (lån $L$, terminbeløp $T$, $n$ terminer, første termin etter én periode): $$L = \frac{T}{k} + \frac{T}{k^2} + \dots + \frac{T}{k^n} = T \cdot \frac{1 - k^{-n}}{k - 1}$$

  Et annuitetslån betales ned med like store terminbeløp $T$. Hver termin dekker både renter og avdrag. Formelen knytter sammen lånet $L$, terminbeløpet $T$, renten og antall terminer $n$.

  Hvorfor: banken skal få tilbake like mye verdi som den låner ut. Et beløp $T$ som betales om $j$ perioder, er verdt $\frac{T}{k^j}$ i dag. Det kalles nåverdien. Lånet er summen av nåverdiene. Den summen er en geometrisk rekke med første ledd $\frac{T}{k}$ og kvotient $\frac{1}{k}$.

  Bruk formelen til å finne terminbeløpet, eller hvor mye du kan låne med et gitt terminbeløp.

  Eksempel: et billån på $200\,000$ kroner med $5\,\%$ rente skal betales med 5 årlige terminer:

  $$200\,000 = T \cdot \frac{1 - 1{,}05^{-5}}{0{,}05} \;\Rightarrow\; T \approx 46\,195$$

  Vanlig feil: å bruke sparingsformelen. Ved sparing regner du verdien fram i tid. Ved lån regner du nåverdien tilbake til lånedatoen.
- **Restlån** etter $m$ av $n$ terminer (nåverdien av terminene som er igjen): $$R_m = T \cdot \frac{1 - k^{-(n - m)}}{k - 1}$$

  Restlånet er hva du skylder banken rett etter at du har betalt $m$ av de $n$ terminene. Det er nåverdien av de $n - m$ terminene som er igjen. Formelen er derfor lånformelen med $n - m$ i stedet for $n$.

  Hvorfor: banken bryr seg bare om betalingene som gjenstår. Verdien av dem i dag er akkurat det du skylder.

  Bruk formelen når lånet skal endres underveis, for eksempel når du vil låne mer eller betale ned ekstra.

  Eksempel: billånet over har $T \approx 46\,195$ kroner. Etter 2 av 5 terminer er det 3 igjen:

  $$R_2 = 46\,195 \cdot \frac{1 - 1{,}05^{-3}}{0{,}05} \approx 125\,800$$

  kroner. Du kan kontrollere ved å legge til rente og trekke fra terminbeløpet to ganger, med utgangspunkt i $200\,000$.

  Vanlig feil: å regne $L - m \cdot T = 200\,000 - 2 \cdot 46\,195$. Det gir om lag $107\,610$ kroner, og det overser at en del av hver termin går til renter.

## Nøkkelpunkter
- Tegn en tidslinje. Marker når pengene settes inn eller betales, og når verdien skal regnes ut.

  I sparing og lån er det avgjørende når hvert beløp betales, og når verdien skal regnes ut. En tidslinje viser det med en gang. Da ser du hvor mange perioder hvert beløp får rente, og det er eksponenten.

  Slik gjør du det:

  1. Tegn en tallinje med periodene $0, 1, 2, 3, \dots$
  2. Sett en pil for hvert innskudd eller terminbeløp.
  3. Marker tidspunktet der verdien skal regnes ut.
  4. Tell perioder fra hver pil til det tidspunktet.

  Eksempel: du setter inn $10\,000$ kroner i år 0, 1, 2 og 3, med $4\,\%$ rente. Verdien i år 3, like etter siste innskudd, er

  $$10\,000\left(1 + 1{,}04 + 1{,}04^2 + 1{,}04^3\right) \approx 42\,465$$

  kroner. Verdien i år 5 får to perioder rente til: $42\,465 \cdot 1{,}04^2 \approx 45\,930$ kroner.

  Vanlig feil: å telle innskuddene i stedet for periodene. Fire innskudd fra år 0 til år 3 gir bare tre perioder fra første til siste.
- «Like etter siste innskudd» og «ett år etter siste innskudd» gir svar som skiller seg med en faktor $k$.

  Like etter siste innskudd har det siste beløpet ikke fått noen rente. Ett år senere har alle innskuddene fått ett år ekstra rente. Da er hele summen ganget med $k$. Nye innskudd kommer ikke til.

  Slik gjør du det: regn ut verdien like etter siste innskudd med sparingsformelen. Gang så med $k$ for hvert år etterpå.

  Eksempel: Ole setter inn $20\,000$ kroner i begynnelsen av hvert år i 8 år, med $5\,\%$ rente. Like etter det åttende innskuddet har han om lag $190\,982$ kroner. Ett år etter siste innskudd har han

  $$190\,982 \cdot 1{,}05 \approx 200\,531$$

  kroner.

  Les oppgaveteksten nøye. «Ved slutten av året», «ett år etter» og «når han tar ut pengene» kan alle bety at det har gått en periode til.

  Vanlig feil: å legge til et ekstra innskudd ett år etter. Det skjer bare hvis oppgaven sier at han fortsetter å spare.
- For lån: diskonter hvert terminbeløp tilbake til lånedatoen med $\frac{1}{k}$, $\frac{1}{k^2}$, …

  Å diskontere er å regne et framtidig beløp om til hva det er verdt i dag. Med rentefaktor $k$ er $T$ kroner om ett år verdt $\frac{T}{k}$ i dag. Om to år er det verdt $\frac{T}{k^2}$, og så videre.

  Hvorfor: setter du $\frac{T}{k}$ i banken i dag, vokser det til $T$ på ett år. Derfor har de to beløpene samme verdi.

  Slik gjør du det: del hvert terminbeløp på $k$ opphøyd i antall perioder fra lånedatoen. Legg sammen og sett summen lik lånet.

  Eksempel: et lån på $200\,000$ kroner med $5\,\%$ rente skal betales med 3 årlige terminer. Da er

  $$200\,000 = \frac{T}{1{,}05} + \frac{T}{1{,}05^2} + \frac{T}{1{,}05^3} \approx 2{,}7232\,T$$

  Det gir $T \approx 73\,442$ kroner.

  Vanlig feil: å gange med $k$ i stedet for å dele. Da regner du verdien fram i tid, ikke tilbake.
- Når nedbetalingstiden eller renten er ukjent, løser du likningen med CAS. Rund antall terminer oppover og forklar at den siste terminen blir mindre.

  Er antall terminer ukjent, står $n$ i en eksponent. Den likningen kan du løse med logaritmer eller CAS. Er renten ukjent, finnes det ingen enkel formel. Da må du bruke CAS.

  Svaret for $n$ blir sjelden et helt tall. Du runder oppover, fordi lånet ikke er nedbetalt etter færre terminer. Den siste terminen blir da mindre enn de andre.

  Eksempel: du låner $200\,000$ kroner med $5\,\%$ rente og betaler $30\,000$ kroner per år:

  $$200\,000 = 30\,000 \cdot \frac{1 - 1{,}05^{-n}}{0{,}05} \;\Rightarrow\; 1{,}05^{-n} = \frac{2}{3} \;\Rightarrow\; n = \frac{\ln 1{,}5}{\ln 1{,}05} \approx 8{,}3$$

  Det trengs 8 hele terminer og en mindre niende termin.

  Vanlig feil: å runde ned til 8 terminer. Da er det fortsatt litt lån igjen.
- På eksamen må eleven vise rekken eller formelen, ikke bare et svar fra en finanskalkulator.

  En finanskalkulator gir et tall, men ingen framgangsmåte. Sensor må se hvordan du har tenkt. Skriv derfor opp rekken eller formelen med tallene satt inn, og bruk CAS eller kalkulator bare til utregningen.

  Slik gjør du det:

  1. Skriv rekken med de første og siste leddene, for eksempel $20\,000 + 20\,000 \cdot 1{,}05 + \dots + 20\,000 \cdot 1{,}05^7$.
  2. Skriv summeformelen med tallene satt inn.
  3. Regn ut og skriv svaret med enhet.

  Eksempel: for Oles sparing skriver du

  $$S_8 = 20\,000 + 20\,000 \cdot 1{,}05 + \dots + 20\,000 \cdot 1{,}05^7 = 20\,000 \cdot \frac{1{,}05^8 - 1}{0{,}05} \approx 190\,982$$

  Da ser sensor både rekken, antall ledd og renten.

  Vanlig feil: å bare skrive «finanskalkulatoren gir 190 982 kroner». Da kan ingen se om du har forstått når innskuddene får rente.

## Eksamensoppgaver
### eksamen-3: Annuitetslån som utvides
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING
- regel: annuitetslan, restlan

#### a)
Siri tar opp et annuitetslån på 3 000 000 kroner med årlige terminer og 20 års nedbetalingstid. Første terminbeløp betales om ett år, og renten er 4,8 % per år. Hvor store blir terminbeløpene?

##### Hint
Lånet er lik summen av nåverdiene av de 20 terminbeløpene. Bruk $k = 1{,}048$.

##### Løsning
$$3\,000\,000 = \frac{T}{1{,}048} + \frac{T}{1{,}048^2} + \dots + \frac{T}{1{,}048^{20}} = T \cdot \frac{1 - 1{,}048^{-20}}{0{,}048}$$
CAS gir $T \approx 236\,662$. Terminbeløpene blir omtrent 236 662 kroner.

##### Svar
tall: 236662 ± 1

#### b)
Rett etter at Siri har betalt termin nummer 4, låner hun 400 000 kroner ekstra til samme rente. Lånet skal fortsatt være nedbetalt etter de opprinnelige 20 årene. Hvor store blir de nye terminbeløpene?

##### Hint
Finn restlånet etter 4 terminer, altså nåverdien av de 16 terminene som er igjen. Legg til 400 000 kroner, og regn ut et nytt terminbeløp over 16 år.

##### Løsning
$$R_4 = 236\,662 \cdot \frac{1 - 1{,}048^{-16}}{0{,}048} \approx 2\,601\,799$$
Nytt lån: $2\,601\,799 + 400\,000 = 3\,001\,799$ kroner.
$$3\,001\,799 = T_2 \cdot \frac{1 - 1{,}048^{-16}}{0{,}048} \quad\Rightarrow\quad T_2 \approx 273\,047$$
De nye terminbeløpene blir omtrent 273 047 kroner.

##### Svar
tall: 273047 ± 5

#### c)
Siri vil heller betale 250 000 kroner per termin etter utvidelsen. Hvor lang blir nedbetalingstiden da?

##### Hint
Løs $3\,001\,799 = 250\,000 \cdot \frac{1 - 1{,}048^{-n}}{0{,}048}$ med CAS. Husk de 4 årene som alt er betalt.

##### Løsning
$$3\,001\,799 = 250\,000 \cdot \frac{1 - 1{,}048^{-n}}{0{,}048} \quad\Rightarrow\quad n \approx 18{,}3$$
Hun trenger 18 fulle terminer og en mindre siste termin etter utvidelsen. Samlet nedbetalingstid blir omtrent $4 + 18{,}3 \approx 22{,}3$ år, altså 23 årlige terminer der den siste er mindre.

### eksamen-4: Sparing med faste og økende innskudd
- eksamen: S2 høst 2023
- dato: 2023-11-20
- del: 2
- oppgave: 2
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H23_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/S2_2023_h%C3%B8st_L%C3%98SNING
- regel: sparing

#### a)
Jonas setter inn 25 000 kroner på en konto i begynnelsen av hvert år. Den årlige renten er fast 4 %. Vis at han har omtrent 500 590 kroner på kontoen like etter innskudd nummer 15.

##### Hint
Det siste innskuddet har ikke fått rente, det nest siste har fått rente ett år, og det første har fått rente i 14 år.

##### Løsning
$$S_{15} = 25\,000 + 25\,000 \cdot 1{,}04 + \dots + 25\,000 \cdot 1{,}04^{14} = 25\,000 \cdot \frac{1{,}04^{15} - 1}{0{,}04} \approx 500\,590$$

#### b)
Lina sparer på samme måte og til samme rente, men med et annet fast beløp. Like etter innskudd nummer 15 har hun 700 826 kroner. Hvor mye setter hun inn hvert år?

##### Hint
Sett opp samme rekke med et ukjent beløp $B$ og løs likningen.

##### Løsning
$$B \cdot \frac{1{,}04^{15} - 1}{0{,}04} = 700\,826 \quad\Rightarrow\quad B \approx 35\,000$$
Lina setter inn 35 000 kroner hvert år.

##### Svar
tall: 35000 ± 1

#### c)
Jonas vil heller ha 600 000 kroner på kontoen like etter innskudd nummer 15. Det første innskuddet skal fortsatt være 25 000 kroner, men han øker innskuddet med et fast beløp $h$ hvert år. Bestem $h$.

##### Hint
Innskudd nummer $i$ er $25\,000 + (i - 1)h$ og får rente i $15 - i$ år. Summer alle bidragene og løs med CAS.

##### Løsning
$$\sum_{i=1}^{15} \big(25\,000 + (i - 1)h\big) \cdot 1{,}04^{15 - i} = 600\,000$$
CAS gir $h \approx 791{,}5$. Han må øke innskuddet med omtrent 792 kroner hvert år.

##### Svar
tall: 791,5 ± 1

## Øvingsoppgaver
### oving-5: Sparing i ti år
- nivå: middels
- regel: sparing

#### a)
Mia setter inn 10 000 kroner i begynnelsen av hvert år i 10 år. Renten er 3 % per år. Hvor mye har hun på kontoen like etter det tiende innskuddet, og hvor mye har hun ett år senere?

##### Hint
Bruk sparingsformelen med $B = 10\,000$, $k = 1{,}03$ og $n = 10$. Ett år senere har alt fått ett år ekstra rente.

##### Løsning
$$S_{10} = 10\,000 \cdot \frac{1{,}03^{10} - 1}{0{,}03} \approx 114\,639$$
Ett år senere: $114\,639 \cdot 1{,}03 \approx 118\,078$ kroner.

##### Svar
[like etter innskudd 10] tall: 114639 ± 1
[ett år senere] tall: 118078 ± 1

## Flervalg
### flervalg-1
- regel: sparing

Du setter inn $10\,000$ kroner i begynnelsen av hvert år, og renten er $4\,\%$. Omtrent hvor mye står på kontoen like etter det fjerde innskuddet?

- [x] Omtrent $42\,465$ kroner
  Riktig. $S_4 = 10\,000 \cdot \frac{1{,}04^4 - 1}{0{,}04} \approx 42\,465$. Det siste innskuddet har ikke fått rente ennå.
- [ ] Omtrent $44\,163$ kroner
  Du har gitt det siste innskuddet rente, altså ganget med $1{,}04$ én gang for mye. Like etter innskuddet har det ikke fått rente.
- [ ] $40\,000$ kroner
  Du har bare lagt sammen innskuddene. De tre første har fått rente i ett, to og tre år.
- [ ] Omtrent $54\,163$ kroner
  Du har brukt $n = 5$. Det er fire innskudd, så $n = 4$.

### flervalg-2
- regel: sparing

Like etter det åttende innskuddet har Ole $190\,982$ kroner på en konto med $5\,\%$ rente. Han setter ikke inn mer. Omtrent hvor mye har han ett år etter det siste innskuddet?

- [x] Omtrent $200\,531$ kroner
  Riktig. Alt beløpet får ett år ekstra rente: $190\,982 \cdot 1{,}05 \approx 200\,531$.
- [ ] $190\,982$ kroner
  Det er verdien like etter siste innskudd. Ett år senere har hele beløpet fått ett år rente til.
- [ ] Omtrent $220\,531$ kroner
  Du har lagt til et nytt innskudd på $20\,000$ kroner. Ole setter ikke inn mer.
- [ ] $191\,982$ kroner
  Du har bare gitt rente til det siste innskuddet. Hele beløpet på kontoen får $5\,\%$ rente.

### flervalg-3
- regel: annuitetslan

Et lån på $200\,000$ kroner med $5\,\%$ rente skal betales med 3 like årlige terminbeløp $T$. Første termin betales om ett år. Hvilken likning gir $T$?

- [x] $200\,000 = \frac{T}{1{,}05} + \frac{T}{1{,}05^2} + \frac{T}{1{,}05^3}$
  Riktig. Lånet er lik nåverdien av de tre terminbeløpene. Hver termin diskonteres tilbake til lånedatoen.
- [ ] $200\,000 = T + T \cdot 1{,}05 + T \cdot 1{,}05^2$
  Du har ganget med $k$ i stedet for å dele. Det regner verdien fram i tid, slik som ved sparing.
- [ ] $200\,000 = \frac{T}{1{,}05} + \frac{T}{1{,}05^2}$
  Det er bare to terminer. Lånet skal betales med tre.
- [ ] $200\,000 = 3T$
  Da har du sett bort fra renten. Banken vil ha rente, så terminbeløpene må til sammen være mer enn lånet.

### flervalg-4
- regel: annuitetslan

Et lån på $100\,000$ kroner med $5\,\%$ rente skal betales med 2 like årlige terminer. Første termin betales om ett år. Omtrent hvor stort blir terminbeløpet?

- [x] Omtrent $53\,780$ kroner
  Riktig. $100\,000 = \frac{T}{1{,}05} + \frac{T}{1{,}05^2}$ gir $T \approx 53\,780$.
- [ ] $50\,000$ kroner
  Da har du sett bort fra renten. Hvert terminbeløp må også dekke renter.
- [ ] Omtrent $48\,780$ kroner
  Du har brukt sparingsformelen, $100\,000 = T + T \cdot 1{,}05$. Ved lån diskonterer du terminene tilbake til lånedatoen.
- [ ] $55\,125$ kroner
  Du har lagt rente på hele lånet i to år og delt på $2$. Etter første termin er lånet mindre, så det blir mindre rente det andre året.

### flervalg-5
- regel: restlan

Et lån på $200\,000$ kroner med $5\,\%$ rente betales med 5 årlige terminer på $46\,195$ kroner. Omtrent hvor stort er restlånet rett etter at 2 terminer er betalt?

- [x] Omtrent $125\,800$ kroner
  Riktig. Det er nåverdien av de 3 terminene som er igjen: $46\,195 \cdot \frac{1 - 1{,}05^{-3}}{0{,}05} \approx 125\,800$.
- [ ] $107\,610$ kroner
  Du har regnet $200\,000 - 2 \cdot 46\,195$. Det overser at en del av hver termin går til renter, ikke til avdrag.
- [ ] Omtrent $85\,895$ kroner
  Det er nåverdien av de 2 terminene som er betalt. Restlånet er nåverdien av de $5 - 2 = 3$ terminene som er igjen.
- [ ] $138\,585$ kroner
  Du har lagt sammen de 3 terminene som er igjen uten å diskontere dem. De skal betales i framtiden, så de må deles på $1{,}05$, $1{,}05^2$ og $1{,}05^3$.

### flervalg-6
- regel: restlan

Etter 2 av 5 terminer på et annuitetslån er restlånet større enn lånet minus to terminbeløp. Hvorfor?

- [x] En del av hvert terminbeløp går til renter, så avdraget er mindre enn terminbeløpet.
  Riktig. Bare avdragsdelen av terminen reduserer lånet. Renten er betaling for å låne pengene.
- [ ] Banken legger et gebyr på restlånet.
  Formlene har ingen gebyrer. Forskjellen kommer av at en del av hver termin går til renter.
- [ ] Terminbeløpene blir større for hvert år.
  I et annuitetslån er alle terminbeløpene like store. Det er fordelingen mellom renter og avdrag som endrer seg.
- [ ] Restlånet er alltid lik lånet minus terminbeløpene som er betalt.
  Det ville bare stemt uten rente. Med rente går en del av hver termin til renter, så lånet synker mindre.

---
tittel: Lån og kredittkort
rekkefølge: 3
---
Når du låner penger, betaler du renter i tillegg til selve lånet. Med serielån betaler du like store avdrag, mens ubetalt kredittkortgjeld vokser eksponentielt.

## Regler
- **Avdrag på serielån**: $$\text{avdrag} = \frac{\text{lånebeløp}}{\text{antall terminer}}$$

  Et terminbeløp består av avdrag og renter. Avdraget er den delen som betaler ned selve lånet. I et serielån er alle avdragene like store. Du finner avdraget ved å dele lånebeløpet på antall terminer. En termin er en betalingsperiode, for eksempel en måned eller et år.

  Eksempel: Et serielån på 240 000 kroner skal betales ned med månedlige terminer over 10 år. Det er $10 \cdot 12 = 120$ terminer.

  $$\text{avdrag} = \frac{240\,000}{120} = 2000$$

  Avdraget er 2000 kroner hver måned.

  Vanlig feil: å dele på antall år når terminene er månedlige.
- **Renter for en termin**: $$\text{renter} = \text{restgjeld} \cdot \frac{p}{100}$$

  Rentene er det du betaler for å låne penger. De regnes av restgjelden, altså det du skylder ved starten av terminen. $p$ er renten i prosent for én termin. Med årlige terminer bruker du årsrenten.

  Eksempel: Restgjelden er 80 000 kroner, og renten er 5 % per år. Terminene er årlige.

  $$\text{renter} = 80\,000 \cdot \frac{5}{100} = 4000$$

  Rentene for året er 4000 kroner.

  Restgjelden blir mindre etter hvert avdrag. Derfor blir rentene mindre for hver termin.

  Vanlig feil: å regne rentene av det opprinnelige lånebeløpet hver gang. De skal regnes av restgjelden.
- **Terminbeløp**: $$\text{terminbeløp} = \text{avdrag} + \text{renter}$$

  Terminbeløpet er det du faktisk betaler hver termin. Det er summen av avdraget og rentene. I et serielån er avdraget fast, men rentene synker. Derfor synker terminbeløpet.

  Eksempel: Et serielån på 60 000 kroner betales med 3 årlige avdrag på 20 000 kroner. Renten er 5 % per år.

  $$\text{år 1: } 20\,000 + 60\,000 \cdot 0{,}05 = 20\,000 + 3000 = 23\,000$$

  $$\text{år 2: } 20\,000 + 40\,000 \cdot 0{,}05 = 20\,000 + 2000 = 22\,000$$

  År 3 blir terminbeløpet $20\,000 + 1000 = 21\,000$ kroner. Lag gjerne en tabell eller et regneark med én rad per termin.

  Vanlig feil: å glemme å trekke avdraget fra restgjelden før du regner ut rentene for neste termin.
- **Gjeld med fast månedsrente** $r$ % i $n$ måneder: $$G_n = G_0 \cdot \left(1 + \frac{r}{100}\right)^n$$

  Betaler du ikke ned gjelden, legges rentene til gjelden hver måned. Neste måned regnes renten av den nye, større gjelden. Gjelden øker altså med en fast prosent hver måned, og det er eksponentiell vekst. $G_0$ er gjelden ved start, $r$ er månedsrenten i prosent og $n$ er antall måneder.

  Eksempel: Du har 8000 kroner i kredittkortgjeld med 2 % månedsrente og betaler ingenting i 6 måneder.

  $$G_6 = 8000 \cdot 1{,}02^6 \approx 9009$$

  Gjelden har økt med omtrent 1009 kroner på et halvt år.

  Vanlig feil: å regne $8000 \cdot 1{,}12$ fordi $6 \cdot 2 = 12$. Det gir 8960 kroner, som er for lite.
- **Effektiv årsrente fra månedsrente**: $$\left(1 + \frac{r}{100}\right)^{12} - 1$$

  Den effektive årsrenten er hvor mye gjelden faktisk øker i løpet av et år. Med månedsrente $r$ blir gjelden ganget med $1 + \frac{r}{100}$ tolv ganger. Den samlede vekstfaktoren for året er da $\left(1 + \frac{r}{100}\right)^{12}$. Trekker du fra 1, får du økningen som desimaltall. Gang med 100 for å få prosent.

  Eksempel: Månedsrenten er 1,5 %.

  $$1{,}015^{12} - 1 \approx 0{,}196$$

  Den effektive årsrenten er omtrent 19,6 %. Det er mer enn $12 \cdot 1{,}5 = 18$ %, fordi rentene får renter.

  Vanlig feil: å gange månedsrenten med 12. Da kommer ikke renters rente med. Glem heller ikke å trekke fra 1.

## Nøkkelpunkter
- Serielån: terminbeløpet synker fordi rentene regnes av en restgjeld som blir mindre. Annuitetslån: like store terminbeløp hele tiden.

  I et serielån er avdraget fast. Rentene regnes av restgjelden, og den blir mindre for hver termin. Derfor blir rentene og terminbeløpet mindre over tid, og det første terminbeløpet er det største.

  I et annuitetslån er terminbeløpet like stort hele tiden. I starten går mest til renter og lite til avdrag. Etter hvert snur det. Annuitetslån gir jevnere utgifter, men du betaler litt mer i renter totalt, fordi gjelden går saktere ned.

  Eksempel: Et serielån på 100 000 kroner over 4 år med 5 % rente har avdrag på 25 000 kroner. Terminbeløpene blir 30 000, 28 750, 27 500 og 26 250 kroner. De synker med 1250 kroner hvert år, fordi rentene av et avdrag på 25 000 kroner er

  $$25\,000 \cdot 0{,}05 = 1250$$

  Vanlig feil: å tro at terminbeløpet er likt i et serielån. Det er avdraget som er likt.
- Kredittkort har høy rente. En liten månedsrente blir en stor årsrente fordi det blir renters rente.

  Kredittkortrenten oppgis ofte per måned, og da ser den liten ut. Men renten legges til gjelden hver måned, og neste måned får du renter av rentene. Over et år blir det tolv runder med renters rente. Derfor blir årsrenten mer enn tolv ganger månedsrenten.

  Slik gjør du det: Finn vekstfaktoren per måned. Opphøy den i 12. Trekk fra 1, og gang med 100.

  Eksempel: Månedsrenten er 2 %.

  $$1{,}02^{12} - 1 \approx 0{,}268$$

  Årsrenten er omtrent 26,8 %. Har du 10 000 kroner i gjeld i ett år uten å betale, øker gjelden med omtrent 2682 kroner.

  Vanlig feil: å regne $12 \cdot 2 = 24$ %. Det er for lavt, fordi renters rente ikke er med.
- Effektiv rente tar med gebyrer og renters rente. Bruk den når du sammenligner lån.

  Den nominelle renten er renten banken oppgir. Den sier ikke alt om hva lånet koster, for mange lån har også gebyrer. Effektiv rente regner om alle kostnadene til én prosent per år, med renters rente. Derfor kan du sammenligne lån med ulike gebyrer og betalingsplaner.

  Slik gjør du det: Finn den effektive renten for hvert lån. Velg lånet med lavest effektiv rente hvis alt annet er likt.

  Eksempel: Du låner 10 000 kroner og betaler alt tilbake etter ett år. Lån A har 10 % rente og 600 kroner i gebyr. Lån B har 15 % rente og ingen gebyrer.

  $$\text{A: } \frac{1000 + 600}{10\,000} \cdot 100 = 16 \qquad \text{B: } \frac{1500}{10\,000} \cdot 100 = 15$$

  A koster 16 % og B koster 15 % av lånet. B er billigst, selv om den nominelle renten er høyere.

  Vanlig feil: å sammenligne bare den nominelle renten.
- Drøft konsekvensene, ikke bare tallet: hva skjer hvis du ikke klarer å betale ned gjelden?

  I oppgaver om lån og kreditt holder det ofte ikke med et tall. Du bør også si hva tallet betyr for den som har lånt. Ubetalt gjeld vokser eksponentielt, og det kan komme gebyrer og inkasso i tillegg. Det kan gjøre det vanskelig å få lån senere.

  Slik gjør du det: Regn ut hvor stor gjelden blir over tid. Sammenlign med inntekten. Foreslå tiltak, for eksempel å betale ned den dyreste gjelden først eller å flytte gjelden til et billigere lån.

  Eksempel: 10 000 kroner i gjeld med 2 % månedsrente blir etter to år

  $$10\,000 \cdot 1{,}02^{24} \approx 16\,084$$

  Gjelden har økt med over 60 %. For en elev med deltidsjobb er det mye penger. Et godt svar sier dette og foreslår å betale ned gjelden så raskt som mulig.

  Vanlig feil: å stoppe etter utregningen uten å si hva den betyr.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-4: Serielån
- nivå: middels
- regel: avdrag-pa-serielan, renter-for-en-termin, terminbelop

#### a)
Et serielån på 120 000 kroner skal betales ned med like store årlige avdrag over 5 år. Renten er 6 % per år. Hva blir terminbeløpet det første og det andre året?

##### Hint
Finn avdraget. Rentene regnes av restgjelden ved starten av hvert år.

##### Løsning
$$\text{avdrag} = \frac{120\,000}{5} = 24\,000$$
År 1: renter $120\,000 \cdot 0{,}06 = 7200$, terminbeløp $24\,000 + 7200 = 31\,200$ kroner.

År 2: restgjeld $96\,000$, renter $96\,000 \cdot 0{,}06 = 5760$, terminbeløp $24\,000 + 5760 = 29\,760$ kroner.

##### Svar
[år 1] tall: 31200
[år 2] tall: 29760

### oving-5: Ubetalt kredittkortgjeld
- nivå: vanskelig
- regel: gjeld-med-fast-manedsrente, effektiv-arsrente-fra-manedsrente

#### a)
Siri har 15 000 kroner i kredittkortgjeld. Månedsrenten er 1,9 %. Hvor stor er gjelden etter ett år hvis hun ikke betaler noe?

##### Hint
Vekstfaktoren per måned er $1{,}019$. Den brukes 12 ganger.

##### Løsning
$$G_{12} = 15\,000 \cdot 1{,}019^{12} \approx 18\,801$$
Gjelden er omtrent 18 800 kroner.

##### Svar
tall: 18801 ± 5

#### b)
Hva er den effektive årsrenten? Sammenlign med et forbrukslån med 14 % effektiv rente.

##### Hint
Bruk regelen for effektiv årsrente fra månedsrente.

##### Løsning
$$1{,}019^{12} - 1 \approx 0{,}253$$
Den effektive årsrenten er omtrent 25,3 %, nesten dobbelt så høy som forbrukslånet. Gjelden bør betales ned så raskt som mulig, eller flyttes til et billigere lån.

##### Svar
tall: 25,3 ± 0,1

## Flervalg
### flervalg-1
- regel: avdrag-pa-serielan

Et serielån på 180 000 kroner skal betales ned med månedlige terminer over 5 år. Hvor stort er hvert avdrag?

- [x] 3000 kroner
  Riktig. Det er $5 \cdot 12 = 60$ terminer, og $\frac{180\,000}{60} = 3000$.
- [ ] 36 000 kroner
  Du har delt på antall år. Terminene er månedlige, så du må dele på 60 terminer.
- [ ] 15 000 kroner
  Du har delt på 12. Lånet går over 5 år, altså $5 \cdot 12 = 60$ måneder.
- [ ] Det kan ikke bestemmes uten renten.
  Avdraget i et serielån avhenger ikke av renten. Det er bare rentedelen av terminbeløpet som gjør det.

### flervalg-2
- regel: renter-for-en-termin

Et serielån på 80 000 kroner har årlige avdrag på 20 000 kroner. Renten er 4 % per år. Hvor mye er rentene i år 2?

- [x] 2400 kroner
  Riktig. Etter første avdrag er restgjelden $60\,000$ kroner, og $60\,000 \cdot 0{,}04 = 2400$.
- [ ] 3200 kroner
  Du har regnet rentene av det opprinnelige lånet. Rentene regnes av restgjelden, som nå er $60\,000$ kroner.
- [ ] 800 kroner
  Du har regnet rentene av avdraget. Rentene regnes av hele restgjelden.
- [ ] 22 400 kroner
  Det er terminbeløpet, avdrag pluss renter. Spørsmålet gjelder bare rentene.

### flervalg-3
- regel: terminbelop

Et serielån på 80 000 kroner har årlige avdrag på 20 000 kroner og 4 % rente per år. Hva blir terminbeløpet det første året?

- [x] 23 200 kroner
  Riktig. Rentene er $80\,000 \cdot 0{,}04 = 3200$, og terminbeløpet er $20\,000 + 3200 = 23\,200$.
- [ ] 3200 kroner
  Det er bare rentene. Terminbeløpet er avdrag pluss renter.
- [ ] 20 000 kroner
  Det er bare avdraget. Rentene kommer i tillegg.
- [ ] 20 800 kroner
  Du har regnet rentene av avdraget. Det første året regnes rentene av hele lånet, $80\,000$ kroner.

### flervalg-4
- regel: terminbelop

Hvorfor blir terminbeløpet i et serielån mindre for hver termin?

- [x] Rentene regnes av en restgjeld som blir mindre.
  Riktig. Avdraget er fast, men restgjelden går ned, så rentene og dermed terminbeløpet synker.
- [ ] Avdraget blir mindre for hver termin.
  I et serielån er alle avdragene like store. Det er rentene som synker.
- [ ] Renten i prosent går ned for hver termin.
  Renteprosenten kan være den samme hele tiden. Rentene i kroner synker fordi restgjelden blir mindre.
- [ ] Terminbeløpet er like stort hver gang i et serielån.
  Det gjelder et annuitetslån. I et serielån er det avdraget som er likt.

### flervalg-5
- regel: gjeld-med-fast-manedsrente

Du har 5000 kroner i kredittkortgjeld med 2 % månedsrente og betaler ingenting i 6 måneder. Omtrent hvor stor er gjelden da?

- [x] 5631 kroner
  Riktig. $5000 \cdot 1{,}02^6 \approx 5631$.
- [ ] 5600 kroner
  Du har regnet $6 \cdot 2 = 12$ % og ganget med $1{,}12$. Da kommer ikke renters rente med. Bruk $1{,}02^6$.
- [ ] 14 930 kroner
  Du har brukt vekstfaktoren $1{,}2$, som er 20 %. 2 % gir $1{,}02$.
- [ ] 5100 kroner
  Det er gjelden etter én måned. Etter 6 måneder brukes vekstfaktoren seks ganger.

### flervalg-6
- regel: effektiv-arsrente-fra-manedsrente

Månedsrenten på et kredittkort er 1 %. Omtrent hvor stor er den effektive årsrenten?

- [x] $12{,}7$ %
  Riktig. $1{,}01^{12} - 1 \approx 0{,}127$, som er $12{,}7$ %.
- [ ] 12 %
  Du har ganget månedsrenten med 12. Da kommer ikke renters rente med.
- [ ] $112{,}7$ %
  Du har glemt å trekke fra 1. $1{,}01^{12} \approx 1{,}127$ er vekstfaktoren, ikke renten.
- [ ] $0{,}13$ %
  Du har glemt å gange med 100. $0{,}127$ som prosent er $12{,}7$ %.

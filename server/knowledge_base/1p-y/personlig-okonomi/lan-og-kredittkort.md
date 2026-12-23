---
tittel: Lån og kredittkort
rekkefølge: 3
---
Et lån gir deg penger nå, men koster renter. Kredittkort og forbrukslån har høy rente, så det er viktig å regne ut hva lånet koster før du tar det opp.

## Regler
- **Avdrag på serielån**: $$\text{avdrag} = \frac{\text{lånebeløp}}{\text{antall terminer}}$$

  Avdraget er den delen av innbetalingen som betaler ned selve lånet. En termin er én innbetaling, for eksempel én gang i måneden eller én gang i året. På et serielån er avdraget like stort hver termin. Derfor deler du lånebeløpet likt på alle terminene.

  Eksempel: Du låner 120 000 kroner som et serielån over 5 år med månedlige terminer. Det er $5 \cdot 12 = 60$ terminer.

  $$\text{avdrag} = \frac{120\,000}{60} = 2000$$

  Du betaler ned 2000 kroner på lånet hver måned.

  Vanlig feil: å dele på antall år når du betaler hver måned.
- **Renter for en termin**: $$\text{renter} = \text{restgjeld} \cdot \frac{p}{100}$$

  Renten er det du betaler banken for å låne penger. Restgjelden er det du skylder ved starten av terminen. Her er $p$ renten i prosent for én termin. Renten regnes alltid av det du skylder nå, ikke av det du lånte først. Når du betaler ned, blir rentene derfor mindre.

  Eksempel: Restgjelden er 90 000 kroner, og renten er 6 % per år, med én termin i året.

  $$\text{renter} = 90\,000 \cdot \frac{6}{100} = 5400$$

  Du betaler 5400 kroner i renter denne terminen.

  Vanlig feil: å regne renter av det opprinnelige lånebeløpet hvert år.
- **Terminbeløp**: $$\text{terminbeløp} = \text{avdrag} + \text{renter}$$

  Terminbeløpet er hele beløpet du betaler banken hver termin. Det består av avdraget, som minsker gjelden, og rentene, som er prisen for å låne. Et regneark med en kolonne for restgjeld, avdrag, renter og terminbeløp gjør det lett å følge lånet.

  Eksempel: Et serielån på 60 000 kroner betales ned over 3 år med ett avdrag per år. Renten er 10 %. Avdraget er 20 000 kroner.
  - År 1: $20\,000 + 60\,000 \cdot 0{,}10 = 26\,000$ kroner.
  - År 2: $20\,000 + 40\,000 \cdot 0{,}10 = 24\,000$ kroner.
  - År 3: $20\,000 + 20\,000 \cdot 0{,}10 = 22\,000$ kroner.

  Til sammen betaler du $72\,000$ kroner, altså $12\,000$ kroner i renter.
- **Ubetalt gjeld med månedsrente** $r$ % i $n$ måneder: $$G_n = G_0 \cdot \left(1 + \frac{r}{100}\right)^n$$

  Betaler du ikke ned gjelden, legges rentene til gjelden hver måned. Neste måned betaler du renter også av rentene. Det kalles renters rente. Gjelden $G_0$ ganges da med vekstfaktoren $1 + \frac{r}{100}$ én gang for hver måned. Etter $n$ måneder er gjelden $G_n$.

  Eksempel: Du har 8000 kroner i gjeld på et kredittkort med 1,8 % rente per måned. Du betaler ingenting på ett år.

  $$G_{12} = 8000 \cdot 1{,}018^{12} \approx 9910$$

  Gjelden har vokst til omtrent 9910 kroner.

  Vanlig feil: å regne $8000 \cdot (1 + 12 \cdot 0{,}018) = 9728$. Det tar ikke med renter på rentene, og gir for lav gjeld.

## Nøkkelpunkter
- Serielån: like store avdrag, så terminbeløpet synker. Annuitetslån: like store terminbeløp.

  På et serielån er avdraget fast. Restgjelden synker, så rentene synker, og terminbeløpet blir mindre for hver termin. På et annuitetslån er terminbeløpet fast. I starten går det meste til renter. Etter hvert går mer og mer til avdrag.

  Serielån gir litt lavere renter til sammen, fordi gjelden går raskere ned. Annuitetslån gir lavere terminbeløp i starten og er lett å budsjettere med.

  Eksempel: Et lån på 60 000 kroner over 3 år med 10 % rente.
  - Serielån: terminbeløpene blir 26 000, 24 000 og 22 000 kroner. Rentene blir 12 000 kroner til sammen.
  - Annuitetslån: tre like terminbeløp på omtrent 24 127 kroner. Rentene blir omtrent 12 381 kroner til sammen.
- Kredittkort er rentefritt bare hvis du betaler hele regningen innen fristen. Ellers vokser gjelden med renters rente.

  Et kredittkort lar deg handle nå og betale senere. Betaler du hele regningen innen fristen, koster det ingen renter. Betaler du bare en del, begynner rentene å løpe. Kredittkort har høy rente, og rentene legges til gjelden hver måned.

  Slik regner du ut hva det koster:
  - Finn månedsrenten $r$ og antall måneder $n$.
  - Regn ut $G_n = G_0 \cdot \left(1 + \frac{r}{100}\right)^n$.
  - Trekk fra det du handlet for. Differansen er rentekostnaden.

  Eksempel: Du handler for 5000 kroner med 2 % rente per måned og betaler alt etter 12 måneder.

  $$5000 \cdot 1{,}02^{12} \approx 6341$$

  Handelen kostet omtrent 1341 kroner ekstra. Hadde du betalt innen fristen, hadde den kostet 5000 kroner.
- Sammenlign lån med effektiv rente. Den tar med gebyrer.

  Den nominelle renten er renten banken reklamerer med. Men mange lån har også gebyrer, for eksempel et etableringsgebyr når du tar opp lånet. Den effektive renten regner med både renter og gebyrer. Den viser hva lånet faktisk koster per år. Derfor er effektiv rente det rette tallet å sammenligne.

  Eksempel: Du låner 10 000 kroner i ett år og betaler alt tilbake samtidig.
  - Lån A: 10 % rente og 500 kroner i gebyr. Det koster $1000 + 500 = 1500$ kroner, altså 15 % av lånet.
  - Lån B: 12 % rente og ingen gebyrer. Det koster 1200 kroner, altså 12 %.

  Lån A har lavest nominell rente, men lån B er billigst.
- Refleksjon: hva skjer om inntekten faller? Ubetalte regninger kan gi betalingsanmerkning og gjøre det vanskelig å få lån senere.

  Et lån må betales hver termin, også når du tjener mindre. Du kan miste jobben, bli syk eller få færre vakter. Før du låner, bør du derfor sjekke at du klarer betalingene også om inntekten faller.

  Slik vurderer du det:
  - Lag et budsjett med faste utgifter som husleie, mat og transport.
  - Se hvor mye som er igjen, og om terminbeløpet får plass.
  - Regn på hva som skjer hvis inntekten blir lavere.

  Eksempel: Du tjener 25 000 kroner netto og har faste utgifter på 19 000 kroner. Et terminbeløp på 3000 kroner går greit. Faller inntekten til 21 000 kroner, har du bare 2000 kroner igjen, og da klarer du ikke betalingen.

  Ubetalte regninger kan gå til inkasso med ekstra gebyrer. Til slutt kan du få en betalingsanmerkning. Kontakt banken tidlig hvis du ser at du ikke kan betale.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Kredittkort eller forbrukslån?
- nivå: vanskelig
- regel: ubetalt-gjeld-med-manedsrente

#### a)
Jonas vil kjøpe verktøy for 20 000 kroner. Han kan bruke kredittkort med 2 % rente per måned og betale alt etter 12 måneder. Eller han kan ta opp et forbrukslån og betale 14 % rente for ett år. Hva koster hvert alternativ til sammen etter ett år?

##### Hint
Kredittkort: vekstfaktor $1{,}02$ tolv ganger. Forbrukslån: vekstfaktor $1{,}14$ én gang.

##### Løsning
$$\text{kredittkort: } 20\,000 \cdot 1{,}02^{12} \approx 25\,365$$
$$\text{forbrukslån: } 20\,000 \cdot 1{,}14 = 22\,800$$
Kredittkortet koster omtrent 2565 kroner mer.

##### Svar
[kredittkort] tall: 25365 ± 1
[forbrukslån] tall: 22800

#### b)
Hvilke andre forhold bør Jonas tenke på før han låner?

##### Hint
Tenk på om han har råd til å betale, og om han kan spare i stedet.

##### Løsning
Han bør sjekke at han har råd til nedbetalingen hver måned, og om han kan spare opp pengene eller kjøpe brukt i stedet. Klarer han ikke å betale, vokser gjelden videre og kan gi betalingsanmerkning.

### oving-6: Renter på et serielån
- nivå: middels
- regel: avdrag-pa-serielan, renter-for-en-termin, terminbelop

#### a)
Et serielån på 50 000 kroner skal betales ned over 4 år med ett avdrag per år. Renten er 8 % per år. Hva blir terminbeløpet det første året, og hvor mye betaler du i renter til sammen?

##### Hint
Restgjelden er 50 000, 37 500, 25 000 og 12 500 kroner ved starten av hvert år.

##### Løsning
$$\text{avdrag} = \frac{50\,000}{4} = 12\,500$$
År 1: $12\,500 + 50\,000 \cdot 0{,}08 = 12\,500 + 4000 = 16\,500$ kroner.
$$\text{renter til sammen} = 4000 + 3000 + 2000 + 1000 = 10\,000$$

##### Svar
[terminbeløp år 1] tall: 16500
[renter til sammen] tall: 10000

## Flervalg
### flervalg-1
- regel: avdrag-pa-serielan

Du låner 180 000 kroner til en bil som et serielån over 3 år med månedlige terminer. Hvor stort er avdraget hver måned?

- [x] 5000 kroner
  Riktig. Det er $3 \cdot 12 = 36$ terminer, og $\frac{180\,000}{36} = 5000$.
- [ ] 60 000 kroner
  Du har delt på antall år. Du betaler hver måned, så det er 36 terminer.
- [ ] 15 000 kroner
  Du har delt på 12 måneder. Lånet går over 3 år, altså $3 \cdot 12 = 36$ måneder.
- [ ] 6 480 000 kroner
  Du har ganget med antall terminer. Avdraget er lånebeløpet delt på antall terminer.

### flervalg-2
- regel: renter-for-en-termin

Restgjelden på et lån er 75 000 kroner, og renten er 4 % per år med én termin i året. Hvor mye betaler du i renter denne terminen?

- [x] 3000 kroner
  Riktig. $75\,000 \cdot \frac{4}{100} = 3000$.
- [ ] 300 000 kroner
  Du har ganget med 4 i stedet for 0,04. 4 % er $\frac{4}{100} = 0{,}04$.
- [ ] 78 000 kroner
  Det er restgjelden pluss rentene. Rentene alene er $75\,000 \cdot 0{,}04 = 3000$.
- [ ] 18 750 kroner
  Du har delt restgjelden på 4. 4 % betyr fire hundredeler, så du ganger med 0,04.

### flervalg-3
- regel: renter-for-en-termin

Et serielån på 100 000 kroner har avdrag på 25 000 kroner per år og 6 % rente. Hvor mye betaler du i renter det tredje året?

- [x] 3000 kroner
  Riktig. Etter to avdrag er restgjelden $100\,000 - 2 \cdot 25\,000 = 50\,000$, og $50\,000 \cdot 0{,}06 = 3000$.
- [ ] 6000 kroner
  Du har regnet renter av det opprinnelige lånet. Renten regnes av restgjelden, som er 50 000 kroner ved starten av år 3.
- [ ] 4500 kroner
  Du har brukt restgjelden i år 2, 75 000 kroner. Ved starten av år 3 er det betalt to avdrag.
- [ ] 1500 kroner
  Du har brukt restgjelden i år 4, 25 000 kroner. Ved starten av år 3 er restgjelden 50 000 kroner.

### flervalg-4
- regel: terminbelop

Et serielån på 80 000 kroner betales ned over 4 år med ett avdrag per år. Renten er 5 %. Hva blir terminbeløpet det andre året?

- [x] 23 000 kroner
  Riktig. Avdraget er $\frac{80\,000}{4} = 20\,000$. Restgjelden i år 2 er 60 000, så rentene er $60\,000 \cdot 0{,}05 = 3000$. Terminbeløpet er $20\,000 + 3000 = 23\,000$.
- [ ] 24 000 kroner
  Du har regnet renter av det opprinnelige lånet. Det er terminbeløpet i år 1. I år 2 er restgjelden 60 000 kroner.
- [ ] 20 000 kroner
  Det er bare avdraget. Terminbeløpet er avdrag pluss renter.
- [ ] 3000 kroner
  Det er bare rentene. Terminbeløpet er avdrag pluss renter.

### flervalg-5
- regel: terminbelop, renter-for-en-termin

Et serielån på 30 000 kroner betales ned over 3 år med ett avdrag per år. Renten er 10 %. Hvor mye betaler du i renter til sammen?

- [x] 6000 kroner
  Riktig. Restgjelden er 30 000, 20 000 og 10 000 kroner. Rentene blir $3000 + 2000 + 1000 = 6000$.
- [ ] 9000 kroner
  Du har regnet renter av hele lånet hvert år. Restgjelden minker etter hvert avdrag.
- [ ] 3000 kroner
  Det er bare rentene det første året. Legg sammen rentene for alle tre årene.
- [ ] 36 000 kroner
  Det er alt du betaler, avdrag og renter. Rentene alene er $36\,000 - 30\,000 = 6000$.

### flervalg-6
- regel: ubetalt-gjeld-med-manedsrente

Du har 5000 kroner i gjeld på et kredittkort med 2 % rente per måned. Du betaler ingenting i 6 måneder. Hvor stor er gjelden da, omtrent?

- [x] 5631 kroner
  Riktig. $G_6 = 5000 \cdot 1{,}02^6 \approx 5631$.
- [ ] 5600 kroner
  Du har regnet $5000 \cdot (1 + 6 \cdot 0{,}02)$. Det tar ikke med renter på rentene. Gang med 1,02 seks ganger.
- [ ] 5100 kroner
  Det er gjelden etter én måned. Etter 6 måneder er den $5000 \cdot 1{,}02^6$.
- [ ] 14 930 kroner
  Du har brukt 1,2 som vekstfaktor. 2 % gir vekstfaktoren 1,02.

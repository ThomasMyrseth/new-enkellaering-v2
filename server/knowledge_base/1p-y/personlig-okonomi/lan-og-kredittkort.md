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

#### a)
Jonas vil kjøpe verktøy for 20 000 kroner. Han kan bruke kredittkort med 2 % rente per måned og betale alt etter 12 måneder. Eller han kan ta opp et forbrukslån og betale 14 % rente for ett år. Hva koster hvert alternativ til sammen etter ett år?

##### Hint
Kredittkort: vekstfaktor $1{,}02$ tolv ganger. Forbrukslån: vekstfaktor $1{,}14$ én gang.

##### Løsning
$$\text{kredittkort: } 20\,000 \cdot 1{,}02^{12} \approx 25\,365$$
$$\text{forbrukslån: } 20\,000 \cdot 1{,}14 = 22\,800$$
Kredittkortet koster omtrent 2565 kroner mer.

#### b)
Hvilke andre forhold bør Jonas tenke på før han låner?

##### Hint
Tenk på om han har råd til å betale, og om han kan spare i stedet.

##### Løsning
Han bør sjekke at han har råd til nedbetalingen hver måned, og om han kan spare opp pengene eller kjøpe brukt i stedet. Klarer han ikke å betale, vokser gjelden videre og kan gi betalingsanmerkning.

### oving-6: Renter på et serielån
- nivå: middels

#### a)
Et serielån på 50 000 kroner skal betales ned over 4 år med ett avdrag per år. Renten er 8 % per år. Hva blir terminbeløpet det første året, og hvor mye betaler du i renter til sammen?

##### Hint
Restgjelden er 50 000, 37 500, 25 000 og 12 500 kroner ved starten av hvert år.

##### Løsning
$$\text{avdrag} = \frac{50\,000}{4} = 12\,500$$
År 1: $12\,500 + 50\,000 \cdot 0{,}08 = 12\,500 + 4000 = 16\,500$ kroner.
$$\text{renter til sammen} = 4000 + 3000 + 2000 + 1000 = 10\,000$$

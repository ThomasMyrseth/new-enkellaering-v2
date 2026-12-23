---
tittel: Serielån og annuitetslån
rekkefølge: 2
---
Et terminbeløp består av avdrag og renter. I et serielån er avdraget likt hver termin, så terminbeløpet synker. I et annuitetslån er terminbeløpet likt hver termin, så avdraget vokser mens rentene synker.

## Regler
- **Terminbeløp**: $$\text{terminbeløp} = \text{avdrag} + \text{renter}$$

  Terminbeløpet er det du betaler til banken hver termin, for eksempel hver måned eller hvert år. Det består av to deler. Avdraget er den delen som betaler ned selve lånet, så restgjelden blir mindre. Rentene er prisen du betaler for å låne pengene. De gjør ikke gjelden mindre.

  Bruk regelen til å finne en av de tre størrelsene når du kjenner de to andre. Den gjelder for alle lånetyper.

  Eksempel: i én termin er avdraget 4 000 kroner og rentene 1 250 kroner.

  $$\text{terminbeløp} = 4000 + 1250 = 5250 \text{ kroner}$$

  Gjelden går bare ned med 4 000 kroner, selv om du betaler 5 250 kroner.

  Vanlig feil: å trekke hele terminbeløpet fra restgjelden. Bare avdraget reduserer gjelden.
- **Renter i en termin** ($r$ = rentesats per termin): $$\text{renter} = \text{restgjeld} \cdot r$$

  Rentene i en termin regnes av restgjelden, altså det du skylder før du betaler. $r$ er rentesatsen per termin, skrevet som desimaltall. Er det én termin per år, er $r$ den årlige renten. Er det månedlige terminer, er $r$ den månedlige renten.

  Siden restgjelden blir mindre etter hvert avdrag, blir også rentene mindre for hver termin. I første termin er restgjelden lik hele lånebeløpet.

  Eksempel: restgjelden er 150 000 kroner, og renten er 4 % per år med én termin per år.

  $$\text{renter} = 150\,000 \cdot 0{,}04 = 6000 \text{ kroner}$$

  Vanlig feil: å regne rentene av det opprinnelige lånebeløpet i alle terminene. Etter første termin skal du bruke restgjelden.
- **Avdrag i et serielån** ($L$ = lånebeløp, $n$ = antall terminer): $$\text{avdrag} = \frac{L}{n}$$

  I et serielån er avdraget likt i hver termin. $L$ er lånebeløpet, og $n$ er antall terminer. Lånet deles opp i $n$ like store biter, og én bit betales hver termin. Rentene regnes av restgjelden, så de synker for hver termin. Derfor synker også terminbeløpet.

  Bruk regelen til å finne avdraget, og deretter renter og terminbeløp for hver termin.

  Eksempel: et lån på 240 000 kroner skal betales ned som serielån over 12 år med én termin per år og 5 % rente.

  $$\text{avdrag} = \frac{240\,000}{12} = 20\,000 \text{ kroner}$$

  Første år er rentene $240\,000 \cdot 0{,}05 = 12\,000$ kroner, så terminbeløpet er 32 000 kroner. Andre år er restgjelden 220 000 kroner, rentene 11 000 kroner og terminbeløpet 31 000 kroner.

  Vanlig feil: å dele på antall år når det er månedlige terminer. Da må $n$ være antall måneder.
- **Terminbeløp i et annuitetslån** (beregnes vanligvis med regneark eller lånekalkulator): $$T = L \cdot \frac{r}{1 - (1 + r)^{-n}}$$

  I et annuitetslån er terminbeløpet $T$ likt hver termin. $L$ er lånebeløpet, $r$ er renten per termin og $n$ er antall terminer. Formelen finner det faste beløpet som betaler ned hele lånet med renter på nøyaktig $n$ terminer. I 2P bruker du som regel regneark eller en lånekalkulator i stedet for å regne med formelen.

  Fordi $T$ er fast, og rentene synker etter hvert, vokser avdraget fra termin til termin.

  Eksempel: et lån på 100 000 kroner med 5 % rente og én termin per år i 10 år.

  $$T = 100\,000 \cdot \frac{0{,}05}{1 - 1{,}05^{-10}} \approx 12\,950 \text{ kroner}$$

  Første år er rentene 5 000 kroner, så avdraget er omtrent 7 950 kroner. Andre år er rentene omtrent 4 602 kroner og avdraget omtrent 8 348 kroner.

  Vanlig feil: å bruke årlig rente og antall år når lånet har månedlige terminer. Da må både $r$ og $n$ gjelde per måned.
- **Månedlig rente som svarer til en årlig rente** ($r_{\text{år}}$ per år, $r_m$ per måned): $$(1 + r_m)^{12} = 1 + r_{\text{år}}$$

  Rentene legges til gjelden hver måned. Over et år blir det 12 ganger. Vekstfaktoren for ett år er da $(1 + r_m)^{12}$. Den skal være lik vekstfaktoren for den årlige renten, $1 + r_{\text{år}}$. Løser du likningen for $r_m$, får du den månedlige renten.

  $$r_m = (1 + r_{\text{år}})^{\frac{1}{12}} - 1$$

  Bruk regelen når oppgaven gir en effektiv årlig rente og lånet har månedlige terminer. Oppgir banken en nominell rente, er månedsrenten den nominelle renten delt på 12. På del 2 kan du løse likningen med CAS.

  Eksempel: den årlige renten er 6 %.

  $$r_m = 1{,}06^{\frac{1}{12}} - 1 \approx 0{,}00487$$

  Den månedlige renten er omtrent 0,487 %.

  Vanlig feil: å dele en effektiv årlig rente på 12, altså $\frac{6\,\%}{12} = 0{,}5\,\%$. Det gir $1{,}005^{12} \approx 1{,}0617$, som er mer enn 6 % per år.

## Nøkkelpunkter
- Kjenn igjen lånetypen: like søyler med avdrag betyr serielån, like høye søyler totalt betyr annuitetslån.

  I et søylediagram for et lån viser hver søyle ett terminbeløp, delt i avdrag og renter. Formen på søylene avslører lånetypen. I et serielån er avdraget likt, så den delen av søylene er like høy, og søylene blir lavere totalt. I et annuitetslån er terminbeløpet likt, så søylene er like høye totalt.

  Slik avgjør du lånetypen ut fra en tabell:
  1. Se om avdraget er likt hver termin. Da er det et serielån.
  2. Se om terminbeløpet, avdrag pluss renter, er likt hver termin. Da er det et annuitetslån.
  3. Begrunn svaret med tallene.

  Eksempel: en tabell viser avdrag 7 950 og 8 348 kroner, og renter 5 000 og 4 602 kroner. Avdraget vokser, men summen er 12 950 kroner begge gangene. Det er et annuitetslån.

  Vanlig feil: å tro at et lån er et serielån fordi rentene synker. Rentene synker i begge lånetypene.
- Serielånet er billigst totalt, fordi gjelden betales ned raskere. Annuitetslånet gir lavere terminbeløp i starten.

  I et serielån betaler du ned like mye hver termin fra starten av. I et annuitetslån er avdragene små i starten. Restgjelden er derfor høyere i annuitetslånet i nesten hele lånetiden. Rentene regnes av restgjelden, så annuitetslånet gir mer renter til sammen. Til gjengjeld er terminbeløpet i et annuitetslån lavere i starten. Det kan gjøre det lettere å få budsjettet til å gå opp.

  Slik sammenligner du:
  1. Regn ut eller les av første terminbeløp for begge lånene.
  2. Regn ut summen av rentene for begge lånene.
  3. Vurder hva som er viktigst: lavt terminbeløp nå eller lav totalkostnad.

  Eksempel: et lån på 100 000 kroner over 10 år med 5 % rente og én termin per år. Serielånet har første terminbeløp 15 000 kroner og 27 500 kroner i renter til sammen. Annuitetslånet har terminbeløp omtrent 12 950 kroner og omtrent 29 505 kroner i renter. Annuitetslånet koster omtrent 2 005 kroner mer.

  Vanlig feil: å tro at annuitetslånet er billigst fordi første terminbeløp er lavest.
- Boliglån krever minst 15 % egenkapital, og at du tåler en renteøkning på 3 prosentpoeng.

  Egenkapital er den delen av boligprisen du betaler med egne penger. Banken kan bare låne deg resten. Kravet om egenkapital skal hindre at folk låner mer enn de klarer å betale tilbake. I tillegg må banken sjekke at du tåler at renten øker med 3 prosentpoeng.

  Kravet på 15 % er det gamle. Fra 1. januar 2025 er kravet 10 % egenkapital, så lånet kan være høyst 90 % av prisen. Eldre oppgaver bruker 15 %. Står kravet i oppgaven, bruker du alltid tallet oppgaven gir.

  Slik gjør du det:
  1. Med 10 % egenkapital kan lånet høyst være 90 % av prisen. Gang prisen med $0{,}90$.
  2. For renteøkningen: regn ut renteutgiftene med en rente som er 3 prosentpoeng høyere.
  3. Sjekk om budsjettet tåler de høyere utgiftene.

  Eksempel: en bolig koster 4 000 000 kroner. Med kravet fra 2025 må du ha minst $4\,000\,000 \cdot 0{,}10 = 400\,000$ kroner i egenkapital, og kan høyst låne 3 600 000 kroner. Øker renten med 3 prosentpoeng, øker renteutgiftene med omtrent

  $$3\,600\,000 \cdot 0{,}03 = 108\,000 \text{ kroner per år}$$

  Det er 9 000 kroner per måned.

  Vanlig feil: å gange prisen med 0,10 og tro at det er lånet. Det er egenkapitalen.
- I starten av et langt annuitetslån er det meste av terminbeløpet renter.

  Rentene regnes av restgjelden. I starten er restgjelden nesten like stor som hele lånet, så rentene blir store. Terminbeløpet er fast, og avdraget er det som blir igjen etter rentene. Derfor blir avdraget lite i starten. Etter hvert som gjelden går ned, synker rentene og avdraget vokser. Mot slutten er det meste av terminbeløpet avdrag.

  Slik finner du fordelingen i første termin:
  1. Regn ut rentene: lånebeløpet ganget med renten per termin.
  2. Avdraget er terminbeløpet minus rentene.
  3. Del rentene på terminbeløpet for å få andelen i prosent.

  Eksempel: et boliglån på 3 000 000 kroner over 25 år med 0,4 % rente per måned har terminbeløp omtrent 17 190 kroner. Første måned er rentene $3\,000\,000 \cdot 0{,}004 = 12\,000$ kroner, og avdraget er omtrent 5 190 kroner.

  $$\frac{12\,000}{17\,190} \approx 0{,}70$$

  Omtrent 70 % av det første terminbeløpet er renter.

  Vanlig feil: å tro at avdraget og rentene er like store hele tiden.
- En nedbetalingsplan lages lettest i regneark eller med et program: renter, avdrag og ny restgjeld for hver termin.

  En nedbetalingsplan viser for hver termin hvor mye som er renter, hvor mye som er avdrag, og hva restgjelden blir. Utregningen er den samme hver termin, bare med ny restgjeld. Derfor passer et regneark eller et program godt. Du lager én rad og kopierer den nedover.

  Slik lager du planen i regneark for et serielån på 100 000 kroner over 4 år med 5 % rente:
  1. Kolonne A er termin, B er restgjeld før, C er renter, D er avdrag, E er terminbeløp og F er restgjeld etter.
  2. Skriv 100000 i B2, `=B2*0,05` i C2, `=100000/4` i D2, `=C2+D2` i E2 og `=B2-D2` i F2.
  3. Skriv `=F2` i B3, og kopier formlene nedover.

  Eksempel: første rad gir renter 5 000, avdrag 25 000, terminbeløp 30 000 og restgjeld 75 000 kroner. Andre rad gir renter 3 750 og terminbeløp 28 750 kroner. I et annuitetslån skriver du i stedet terminbeløpet som et fast tall, og regner avdraget som terminbeløp minus renter.

  Vanlig feil: å skrive tallene inn for hånd i hver rad. Bruk formler, så blir planen riktig også når renten endres.
- Se figuren [Serielån og annuitetslån](kb:2p/personlig-okonomi/figur/annuitet-og-serielan) for hvordan renter og avdrag fordeler seg.

  Figuren viser et lån på 100 000 kroner med én termin per år. Hver søyle er ett terminbeløp, delt i avdrag nederst og renter øverst. Du velger serielån eller annuitetslån med knappene, og stiller inn renten og antall år med glidebryterne. Under diagrammet står første terminbeløp og rentene til sammen.

  Slik bruker du figuren:
  1. Velg serielån, 5 % og 10 år. Avdragsdelen er like høy i alle søylene, og søylene blir lavere. Første terminbeløp er 15 000 kroner.
  2. Bytt til annuitetslån. Nå er søylene like høye, men avdragsdelen vokser. Første terminbeløp er omtrent 12 950 kroner.
  3. Les teksten som sier hvor mye mer annuitetslånet koster i renter. Med 5 % og 10 år er det omtrent 2 005 kroner.

  Prøv så å øke renten til 10 %. Da koster annuitetslånet omtrent 7 745 kroner mer i renter enn serielånet. Høyere rente gir altså større forskjell mellom lånetypene. Det samme skjer når du øker antall år.

## Eksamensoppgaver
### eksamen-1: Les av nedbetalingsplanen
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING
- regel: avdrag-i-et-serielan, renter-i-en-termin

#### a)
Martine har et lån med fast årlig rente og én termin per år. Lånet skal betales ned på 8 år. Tabellen viser de tre første terminene.

| Termin | Avdrag | Renter |
|---|---|---|
| 1 | 15 000 | 6 000 |
| 2 | 15 000 | 5 250 |
| 3 | 15 000 | 4 500 |

Hvor stort lån har Martine tatt opp?

##### Hint
Avdragene skal til sammen betale hele lånet.

##### Løsning
$$8 \cdot 15\,000 = 120\,000$$
Martine har lånt 120 000 kroner.

##### Svar
tall: 120000

#### b)
Er dette et serielån eller et annuitetslån? Begrunn svaret, og finn renten.

##### Hint
Se på avdraget og terminbeløpet fra termin til termin. Rentene i første termin regnes av hele lånet.

##### Løsning
Avdraget er likt hver termin, og terminbeløpet synker ($21\,000$, $20\,250$, $19\,500$). Det er et serielån.
$$r = \frac{6\,000}{120\,000} = 0{,}05$$
Renten er 5 % per år.

### eksamen-2: Nedbetalingsplan for et forbrukslån
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: renter-i-en-termin, terminbelop

#### a)
Amir tar opp et forbrukslån på 60 000 kroner med en rentesats på 1,2 % per måned. Terminbeløpet er 2 900 kroner per måned. Lag en nedbetalingsplan som viser renter, avdrag og restgjeld. Hvor mange måneder tar det å betale ned lånet?

##### Hint
Hver måned: renter = restgjeld · 0,012, avdrag = 2 900 − renter, ny restgjeld = restgjeld − avdrag. Lag planen i regneark eller med et program.

##### Løsning
De første månedene:

| Måned | Renter | Avdrag | Restgjeld |
|---|---|---|---|
| 1 | 720,00 | 2 180,00 | 57 820,00 |
| 2 | 693,84 | 2 206,16 | 55 613,84 |
| 3 | 667,37 | 2 232,63 | 53 381,21 |

Regnearket fortsetter på samme måte. Restgjelden er betalt etter 24 måneder. Det siste terminbeløpet blir litt mindre, omtrent 2 682 kroner.

##### Svar
[antall måneder] tall: 24

### eksamen-3: Boliglån og månedlig rente
- eksamen: 2P vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 6
- poeng: 8
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V24_LK20.pdf
- side: 24
- løsningsforslag: https://matematikk.net/side/2P_2024_V%C3%A5r_L%C3%98SNING
- regel: manedlig-rente-som-svarer-til-en-arlig-rente, renter-i-en-termin, terminbelop

#### a)
Lina vil kjøpe en leilighet til 3 200 000 kroner. Banken krever minst 15 % egenkapital. Hvor mye kan hun høyst låne?

##### Hint
Lånet kan høyst være 85 % av prisen.

##### Løsning
$$3\,200\,000 \cdot 0{,}85 = 2\,720\,000$$
Hun kan høyst låne 2 720 000 kroner.

##### Svar
tall: 2720000

#### b)
Renten er 6,2 % per år. Banken regner med månedlige terminer. Hvor stor månedlig rente svarer til 6,2 % per år?

##### Hint
Tolv måneder med vekstfaktoren $1 + r_m$ skal gi vekstfaktoren $1{,}062$ for ett år. Løs likningen med CAS.

##### Løsning
$$(1 + r_m)^{12} = 1{,}062 \quad\Rightarrow\quad r_m = 1{,}062^{\frac{1}{12}} - 1 \approx 0{,}005025$$
Den månedlige renten er omtrent 0,503 %.

##### Svar
[månedlig rente (%)] tall: 0,503 ± 0,001

#### c)
Lina låner 2 720 000 kroner som annuitetslån over 25 år. Terminbeløpet blir omtrent 17 576 kroner per måned. Omtrent hvor stor del av det første terminbeløpet er renter, og hvor stor del er avdrag?

##### Hint
Rentene i første termin regnes av hele lånebeløpet.

##### Løsning
$$\text{renter} = 2\,720\,000 \cdot 0{,}005025 \approx 13\,669$$
$$\text{avdrag} = 17\,576 - 13\,669 = 3\,907$$
Omtrent 78 % av det første terminbeløpet er renter og 22 % er avdrag.

##### Svar
[renter (%)] tall: 78 ± 0,5
[avdrag (%)] tall: 22 ± 0,5

## Øvingsoppgaver
### oving-3: Hva koster lånet totalt?
- nivå: vanskelig
- regel: avdrag-i-et-serielan, renter-i-en-termin, terminbelop

#### a)
Et lån på 200 000 kroner skal betales ned som serielån over 4 år med én termin per år og 6 % rente. Lag en nedbetalingsplan, og finn hvor mye som betales i renter til sammen.

##### Hint
Avdraget er $\frac{200\,000}{4}$. Rentene regnes av restgjelden før hver termin.

##### Løsning
Avdraget er 50 000 kroner hver termin.

| Termin | Restgjeld før | Renter | Terminbeløp |
|---|---|---|---|
| 1 | 200 000 | 12 000 | 62 000 |
| 2 | 150 000 | 9 000 | 59 000 |
| 3 | 100 000 | 6 000 | 56 000 |
| 4 | 50 000 | 3 000 | 53 000 |

Rentene til sammen blir $12\,000 + 9\,000 + 6\,000 + 3\,000 = 30\,000$ kroner.

##### Svar
[renter til sammen (kr)] tall: 30000

## Flervalg
### flervalg-1
- regel: terminbelop

Terminbeløpet på et lån er 6 000 kroner. Av dette er 1 500 kroner renter. Hvor mye går restgjelden ned med?

- [x] 4 500 kroner
  Riktig. Bare avdraget reduserer gjelden: $\text{avdrag} = 6000 - 1500 = 4500$.
- [ ] 6 000 kroner
  Du har trukket hele terminbeløpet fra gjelden. Rentene er prisen for lånet og gjør ikke gjelden mindre.
- [ ] 7 500 kroner
  Du har lagt sammen terminbeløpet og rentene. Rentene er allerede en del av terminbeløpet.
- [ ] 1 500 kroner
  1 500 kroner er rentene. Gjelden går ned med avdraget, som er resten av terminbeløpet.

### flervalg-2
- regel: renter-i-en-termin

Et serielån på 200 000 kroner har 5 % rente per år, én termin per år og et avdrag på 50 000 kroner. Hvor store er rentene i termin 2?

- [x] 7 500 kroner
  Riktig. Restgjelden før termin 2 er $200\,000 - 50\,000 = 150\,000$, og $150\,000 \cdot 0{,}05 = 7500$.
- [ ] 10 000 kroner
  Du har regnet rentene av hele lånebeløpet. Etter første termin skal du bruke restgjelden.
- [ ] 2 500 kroner
  Du har regnet rentene av avdraget. Rentene regnes av restgjelden.
- [ ] 57 500 kroner
  57 500 kroner er hele terminbeløpet, avdrag pluss renter. Spørsmålet spør bare etter rentene.

### flervalg-3
- regel: avdrag-i-et-serielan

Et serielån på 240 000 kroner skal betales ned over 10 år med månedlige terminer. Hvor stort er avdraget hver måned?

- [x] 2 000 kroner
  Riktig. Det er $10 \cdot 12 = 120$ terminer, og $\frac{240\,000}{120} = 2000$.
- [ ] 24 000 kroner
  Du har delt på antall år. Med månedlige terminer må $n$ være antall måneder.
- [ ] 20 000 kroner
  Du har delt på 12. Lånet går over 10 år, så det er 120 terminer.
- [ ] Det kommer an på renten.
  I et serielån er avdraget $\frac{L}{n}$. Det avhenger ikke av renten. Det er rentene og terminbeløpet som gjør det.

### flervalg-4
- regel: avdrag-i-et-serielan, terminbelop, renter-i-en-termin

Et serielån på 240 000 kroner skal betales ned over 12 år med én termin per år og 5 % rente. Hva er det første terminbeløpet?

- [x] 32 000 kroner
  Riktig. Avdraget er $\frac{240\,000}{12} = 20\,000$, og rentene er $240\,000 \cdot 0{,}05 = 12\,000$. Til sammen blir det 32 000 kroner.
- [ ] 20 000 kroner
  20 000 kroner er bare avdraget. Terminbeløpet er avdrag pluss renter.
- [ ] 12 000 kroner
  12 000 kroner er bare rentene. Terminbeløpet er avdrag pluss renter.
- [ ] 21 000 kroner
  Du har regnet rentene av avdraget, $20\,000 \cdot 0{,}05$. Rentene regnes av restgjelden, som er hele lånet i første termin.

### flervalg-5
- regel: terminbelop-i-et-annuitetslan

Hva skjer fra termin til termin i et annuitetslån?

- [x] Terminbeløpet er likt, rentene synker og avdraget øker.
  Riktig. Rentene regnes av en restgjeld som blir mindre. Siden terminbeløpet er fast, blir avdraget større.
- [ ] Avdraget er likt, og terminbeløpet synker.
  Det beskriver et serielån. I et annuitetslån er det terminbeløpet som er likt.
- [ ] Terminbeløpet er likt, og rentene og avdraget er like store hele tiden.
  Rentene regnes av restgjelden, som blir mindre. Derfor endrer fordelingen seg fra termin til termin.
- [ ] Terminbeløpet er likt, rentene øker og avdraget synker.
  Det er motsatt. Restgjelden synker, så rentene synker og avdraget øker.

### flervalg-6
- regel: terminbelop-i-et-annuitetslan, renter-i-en-termin

Et annuitetslån på 100 000 kroner har 5 % rente, én termin per år og terminbeløp omtrent 12 950 kroner. Hvor stort er avdraget i første termin?

- [x] Omtrent 7 950 kroner
  Riktig. Rentene er $100\,000 \cdot 0{,}05 = 5000$ kroner, så avdraget er $12\,950 - 5000 = 7950$ kroner.
- [ ] 10 000 kroner
  Du har delt lånet på 10 terminer. Det gjelder et serielån. I et annuitetslån er avdraget terminbeløpet minus rentene.
- [ ] Omtrent 12 950 kroner
  12 950 kroner er hele terminbeløpet. En del av det går til renter.
- [ ] 5 000 kroner
  5 000 kroner er rentene. Avdraget er resten av terminbeløpet.

### flervalg-7
- regel: manedlig-rente-som-svarer-til-en-arlig-rente

Et lån har en effektiv årlig rente på 6 % og månedlige terminer. Omtrent hvor stor er den månedlige renten?

- [x] 0,487 %
  Riktig. $r_m = 1{,}06^{\frac{1}{12}} - 1 \approx 0{,}00487$, altså omtrent 0,487 %.
- [ ] 0,5 %
  Du har delt den effektive årsrenten på 12. Det gir $1{,}005^{12} \approx 1{,}0617$, som er mer enn 6 % per år.
- [ ] 72 %
  Du har ganget med 12. Den månedlige renten må være mye mindre enn årsrenten.
- [ ] 101,2 %
  Du har regnet $1{,}06^{12} - 1$. Eksponenten skal være $\frac{1}{12}$, ikke 12.

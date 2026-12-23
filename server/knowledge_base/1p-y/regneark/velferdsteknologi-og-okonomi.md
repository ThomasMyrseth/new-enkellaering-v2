---
tittel: Velferdsteknologi og økonomi
rekkefølge: 3
---
Velferdsteknologi er for eksempel medisindispensere, trygghetsalarmer og digitalt tilsyn. Kommunen må vurdere om innkjøpet lønner seg sammenlignet med vanlige hjemmebesøk.

## Regler
- **Kostnad over tid**: $$\text{kostnad} = \text{innkjøp} + \text{daglig kostnad} \cdot \text{antall dager}$$

  Mange løsninger har en engangskostnad og en løpende kostnad. Innkjøpet betaler du én gang, i starten. Den daglige kostnaden betaler du hver dag, så den vokser jo lenger tid som går. Den totale kostnaden er en lineær funksjon av antall dager. Innkjøpet er startverdien, og den daglige kostnaden er stigningstallet.

  Eksempel: En trygghetsalarm koster 3500 kroner å kjøpe og 8 kroner per dag i drift. Etter ett år, 365 dager, er kostnaden

  $$3500 + 8 \cdot 365 = 6420$$

  Alarmen har kostet 6420 kroner det første året.

  Vanlig feil: å gange innkjøpet med antall dager. Innkjøpet betales bare én gang.
- **Når lønner det seg?** (to kostnader blir like): $$\text{innkjøp} + a \cdot x = b \cdot x \quad\Rightarrow\quad x = \frac{\text{innkjøp}}{b - a}$$

  Her er $a$ den daglige kostnaden med teknologien, og $b$ den daglige kostnaden uten. $x$ er antall dager. Teknologien koster mer i starten på grunn av innkjøpet, men mindre per dag. Den lønner seg fra den dagen de to totalkostnadene er like. Trekk $a \cdot x$ fra begge sider, så står det $\text{innkjøp} = (b - a) \cdot x$. Del så på $b - a$.

  Eksempel: Digitalt tilsyn koster 6000 kroner å kjøpe og 20 kroner per dag. Uten det trengs et nattbesøk til 140 kroner per dag.

  $$x = \frac{6000}{140 - 20} = \frac{6000}{120} = 50$$

  Etter 50 dager har tilsynet betalt seg. Blir svaret et desimaltall, runder du opp til neste hele dag.

  Vanlig feil: å dele innkjøpet på $b$ i stedet for på $b - a$.
- **Innsparing per dag**: $$b - a$$

  Innsparingen per dag er hvor mye mindre det koster per dag med teknologien enn uten. Det er denne innsparingen som betaler ned innkjøpet litt for hver dag. Jo større innsparing per dag, jo raskere lønner innkjøpet seg.

  Eksempel: Med tallene over er innsparingen $140 - 20 = 120$ kroner per dag. På ett år blir det $120 \cdot 365 = 43\,800$ kroner. Trekker du fra innkjøpet, sparer kommunen $43\,800 - 6000 = 37\,800$ kroner det første året.

  Vanlig feil: å glemme driftskostnaden $a$ og bare bruke $b$ som innsparing. Teknologien koster også noe hver dag.

## Nøkkelpunkter
- Sett opp kostnaden for hvert alternativ som en funksjon av tiden, i regneark eller som lineære funksjoner.

  Når du skriver kostnaden som en funksjon av antall dager $x$, kan du regne ut kostnaden for hvilken som helst tid. Du kan også sammenligne alternativene i en tabell eller en graf.

  Eksempel: Uten tilsyn er kostnaden $f(x) = 140x$. Med tilsyn er den $g(x) = 6000 + 20x$. I et regneark lager du én kolonne for dager og én kolonne for hvert alternativ.

  | Dager | Uten tilsyn | Med tilsyn |
  |---|---|---|
  | 0 | 0 | 6000 |
  | 30 | 4200 | 6600 |
  | 60 | 8400 | 7200 |

  Tabellen viser at tilsynet blir billigst et sted mellom 30 og 60 dager. Skriv innkjøp og daglige kostnader i egne celler, så kan du endre dem senere.
- Skjæringspunktet mellom grafene viser når teknologien har betalt seg.

  Tegner du de to kostnadsfunksjonene i samme koordinatsystem, krysser grafene hverandre der kostnadene er like. Før skjæringspunktet er det billigst uten teknologien. Etter skjæringspunktet er det billigst med den. $x$-verdien sier hvor mange dager det tar. $y$-verdien er den samlede kostnaden da.

  Slik gjør du det i GeoGebra:
  - Skriv inn $f(x) = 140x$ og $g(x) = 6000 + 20x$.
  - Bruk kommandoen Skjæring(f, g).
  - Les av punktet.

  Eksempel: Skjæringspunktet er $(50, 7000)$. Etter 50 dager har begge alternativene kostet 7000 kroner.

  Vanlig feil: å svare med $y$-verdien, 7000, når oppgaven spør etter antall dager.
- Ta med flere faktorer i vurderingen: tid de ansatte sparer, trygghet for brukeren og hva som skjer hvis utstyret svikter.

  Regnestykket viser bare penger. En god vurdering tar også med det som ikke står i kroner. Oppgaver om velferdsteknologi spør ofte om du kan drøfte slike sider.

  Slik gjør du det:
  - Skriv opp fordeler, for eksempel at ansatte får tid til andre brukere, og at brukeren kan bo hjemme lenger.
  - Skriv opp ulemper og risiko, for eksempel mindre kontakt med mennesker, personvern og strømbrudd eller feil på utstyret.
  - Vei dem mot hverandre og konkluder.

  Eksempel: En medisindispenser sparer to besøk om dagen og lønner seg etter noen uker. Men brukeren mister to daglige samtaler. Svikter dispenseren, kan brukeren gå glipp av medisiner. Kommunen bør derfor ha en plan for hva som skjer da.
- Endre ett tall om gangen i regnearket og se hvor følsomt resultatet er.

  Tallene i en kostnadsberegning er ofte usikre. Prisen på et besøk eller på utstyret kan endre seg. Endrer du ett tall om gangen, ser du hvilket tall som påvirker svaret mest. Endrer du flere samtidig, vet du ikke hvilken endring som gjorde utslaget.

  Eksempel: Digitalt tilsyn lønner seg etter 50 dager med innkjøp 6000 kroner og innsparing 120 kroner per dag.
  - Innkjøpet øker til 9000 kroner: $\frac{9000}{120} = 75$ dager.
  - Besøket koster 120 kroner i stedet for 140, så innsparingen blir 100 kroner: $\frac{6000}{100} = 60$ dager.

  Begge endringene gjør at det tar lengre tid før tilsynet lønner seg.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-4: Lønner en medisindispenser seg?
- nivå: vanskelig
- regel: kostnad-over-tid, nar-lonner-det-seg, innsparing-per-dag

#### a)
En bruker får hjelp med medisiner tre ganger om dagen. Hvert besøk koster kommunen 150 kroner. En elektronisk medisindispenser koster 12 000 kroner å kjøpe og 10 kroner per dag i drift. Med dispenseren trengs bare ett besøk per dag. Etter hvor mange dager har dispenseren lønt seg?

##### Hint
Uten dispenser: 450 kroner per dag. Med dispenser: $150 + 10$ kroner per dag pluss innkjøpet. Sett kostnadene like.

##### Løsning
$$12\,000 + 160x = 450x \quad\Rightarrow\quad 290x = 12\,000 \quad\Rightarrow\quad x \approx 41{,}4$$
Dispenseren har lønt seg etter 42 dager.

##### Svar
tall: 42

#### b)
Hva skjer med svaret hvis et besøk i stedet koster 120 kroner?

##### Hint
Regn ut ny daglig innsparing.

##### Løsning
Uten dispenser: $3 \cdot 120 = 360$ kroner per dag. Med dispenser: $120 + 10 = 130$ kroner per dag.
$$\frac{12\,000}{360 - 130} = \frac{12\,000}{230} \approx 52{,}2$$
Det tar nå 53 dager. Billigere besøk gir lavere innsparing per dag, så det tar lengre tid før dispenseren lønner seg.

## Flervalg
### flervalg-1
- regel: kostnad-over-tid

En trygghetsalarm koster 4000 kroner å kjøpe og 6 kroner per dag i drift. Hva har den kostet etter 200 dager?

- [x] 5200 kroner
  Riktig. $4000 + 6 \cdot 200 = 4000 + 1200 = 5200$.
- [ ] 801 200 kroner
  Du har ganget innkjøpet med antall dager, $(4000 + 6) \cdot 200$. Innkjøpet betales bare én gang.
- [ ] 1200 kroner
  Du har glemt innkjøpet. Det kommer i tillegg til driften.
- [ ] 4006 kroner
  Du har tatt med driften for bare én dag. Gang den daglige kostnaden med 200.

### flervalg-2
- regel: kostnad-over-tid

En medisindispenser koster 2500 kroner å kjøpe og 12 kroner per dag i drift. Hva koster den det første året, med 365 dager?

- [x] 6880 kroner
  Riktig. $2500 + 12 \cdot 365 = 2500 + 4380 = 6880$.
- [ ] 4380 kroner
  Det er bare driften. Legg til innkjøpet på 2500 kroner.
- [ ] 6820 kroner
  Du har regnet året som 360 dager. Et år har 365 dager.
- [ ] 916 880 kroner
  Du har ganget både innkjøpet og driften med 365. Innkjøpet betales bare én gang.

### flervalg-3
- regel: nar-lonner-det-seg

Digitalt tilsyn koster 9000 kroner å kjøpe og 25 kroner per dag. Uten det trengs et nattbesøk til 175 kroner per dag. Etter hvor mange dager har tilsynet betalt seg?

- [x] 60 dager
  Riktig. $x = \frac{9000}{175 - 25} = \frac{9000}{150} = 60$.
- [ ] 51,4 dager
  Du har delt innkjøpet på 175. Tilsynet koster også 25 kroner per dag, så innsparingen er $175 - 25 = 150$ kroner.
- [ ] 360 dager
  Du har delt innkjøpet på driftskostnaden, 25. Del på innsparingen per dag, $175 - 25$.
- [ ] 45 dager
  Du har lagt sammen de daglige kostnadene. Del på differansen, $175 - 25 = 150$.

### flervalg-4
- regel: nar-lonner-det-seg

En sensor koster 5000 kroner å kjøpe og 15 kroner per dag. Uten den koster tilsynet 105 kroner per dag. Etter hvor mange hele dager har sensoren lønt seg?

- [x] 56 dager
  Riktig. $\frac{5000}{105 - 15} = \frac{5000}{90} \approx 55{,}6$. Du runder opp til neste hele dag.
- [ ] 55 dager
  Du har rundet ned. Etter 55 dager er sensoren ikke helt betalt ned ennå, så rund opp.
- [ ] 48 dager
  Du har delt på 105. Sensoren koster også 15 kroner per dag, så del på $105 - 15 = 90$.
- [ ] 334 dager
  Du har delt på 15. Del på innsparingen per dag, $105 - 15 = 90$.

### flervalg-5
- regel: innsparing-per-dag

Et digitalt tilsyn koster 8000 kroner å kjøpe og 30 kroner per dag. Uten det koster tilsynet 180 kroner per dag. Hvor mye sparer kommunen det første året, med 365 dager?

- [x] 46 750 kroner
  Riktig. Innsparingen er $180 - 30 = 150$ kroner per dag. $150 \cdot 365 - 8000 = 54\,750 - 8000 = 46\,750$.
- [ ] 54 750 kroner
  Du har glemt å trekke fra innkjøpet på 8000 kroner.
- [ ] 57 700 kroner
  Du har glemt driftskostnaden og brukt 180 kroner som innsparing per dag. Teknologien koster også 30 kroner per dag.
- [ ] 62 750 kroner
  Du har lagt til innkjøpet. Innkjøpet er en utgift, så det skal trekkes fra innsparingen.

### flervalg-6
- regel: innsparing-per-dag

En bruker får to hjemmebesøk om dagen til 160 kroner per besøk. Med en ny løsning trengs bare ett besøk, og løsningen koster 15 kroner per dag i drift. Hva er innsparingen per dag?

- [x] 145 kroner
  Riktig. Uten: $2 \cdot 160 = 320$ kroner. Med: $160 + 15 = 175$ kroner. Innsparingen er $320 - 175 = 145$ kroner.
- [ ] 160 kroner
  Du har glemt driftskostnaden. Løsningen koster 15 kroner per dag, så innsparingen er $160 - 15$.
- [ ] 305 kroner
  Du har glemt at ett besøk fortsatt trengs. Med løsningen koster det $160 + 15 = 175$ kroner per dag.
- [ ] 175 kroner
  Det er den daglige kostnaden med løsningen. Innsparingen er differansen, $320 - 175$.

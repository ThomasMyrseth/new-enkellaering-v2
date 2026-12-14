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

#### a)
En bruker får hjelp med medisiner tre ganger om dagen. Hvert besøk koster kommunen 150 kroner. En elektronisk medisindispenser koster 12 000 kroner å kjøpe og 10 kroner per dag i drift. Med dispenseren trengs bare ett besøk per dag. Etter hvor mange dager har dispenseren lønt seg?

##### Hint
Uten dispenser: 450 kroner per dag. Med dispenser: $150 + 10$ kroner per dag pluss innkjøpet. Sett kostnadene like.

##### Løsning
$$12\,000 + 160x = 450x \quad\Rightarrow\quad 290x = 12\,000 \quad\Rightarrow\quad x \approx 41{,}4$$
Dispenseren har lønt seg etter 42 dager.

#### b)
Hva skjer med svaret hvis et besøk i stedet koster 120 kroner?

##### Hint
Regn ut ny daglig innsparing.

##### Løsning
Uten dispenser: $3 \cdot 120 = 360$ kroner per dag. Med dispenser: $120 + 10 = 130$ kroner per dag.
$$\frac{12\,000}{360 - 130} = \frac{12\,000}{230} \approx 52{,}2$$
Det tar nå 53 dager. Billigere besøk gir lavere innsparing per dag, så det tar lengre tid før dispenseren lønner seg.

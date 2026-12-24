---
tittel: Anbud og kostnadsberegning
rekkefølge: 2
---
Et anbud er et pristilbud på en jobb. Det består av materialer, arbeid og påslag, og til slutt legges merverdiavgiften til. Et regneark gjør det lett å se hvordan prisen endres når en faktor endres.

## Regler
- **Materialer med påslag** ($p$ %): $$\text{materialer} \cdot \left(1 + \frac{p}{100}\right)$$

  Bedriften kjøper inn materialene, men tar en høyere pris av kunden. Påslaget skal dekke innkjøp, transport, lager og svinn, og gi litt fortjeneste. Påslag på $p$ % betyr at du ganger innkjøpsprisen med vekstfaktoren $1 + \frac{p}{100}$.

  Eksempel: Materialene til en baderomsjobb koster 9600 kroner, og bedriften har 20 % påslag.

  $$9600 \cdot 1{,}20 = 11\,520$$

  Kunden betaler 11 520 kroner for materialene, før mva.

  Vanlig feil: å legge til mva her. Mva kommer til slutt, på hele summen.
- **Arbeid**: $$\text{timer} \cdot \text{timepris}$$

  Arbeidskostnaden er antall timer jobben tar, ganget med timeprisen. Timeprisen er det bedriften tar betalt per time. Den er høyere enn timelønnen til den ansatte, fordi den også skal dekke blant annet verktøy, bil, forsikring og overskudd. Antall timer er et anslag, så det må være realistisk.

  Eksempel: Jobben tar 14 timer, og timeprisen er 590 kroner.

  $$14 \cdot 590 = 8260$$

  Arbeidet koster 8260 kroner uten mva.

  Vanlig feil: å bruke timelønnen til den ansatte i stedet for bedriftens timepris.
- **Sum uten mva**: $$\text{materialer med påslag} + \text{arbeid}$$

  Når materialer og arbeid er regnet ut hver for seg, legger du dem sammen. Summen er prisen bedriften tar for jobben, før staten får sin del. Har jobben flere poster, som leie av utstyr eller kjøring, tar du dem med her.

  Eksempel: Med tallene over blir summen

  $$11\,520 + 8260 = 19\,780$$

  Sum uten mva er 19 780 kroner.

  Vanlig feil: å bruke materialprisen uten påslag i summen. Sjekk at det er tallet med påslag som står her.
- **Pris med mva** (25 %): $$\text{sum uten mva} \cdot 1{,}25$$

  Til slutt legger du til 25 % merverdiavgift. Det er det samme som å gange med 1,25. Mva-beløpet er differansen mellom prisen med og uten mva. Det beløpet går videre til staten.

  Eksempel: Sum uten mva er 19 780 kroner.

  $$19\,780 \cdot 1{,}25 = 24\,725$$

  Anbudet blir 24 725 kroner med mva. Av dette er $24\,725 - 19\,780 = 4945$ kroner mva.

  Vanlig feil: å legge mva på hver post og så én gang til på summen. Da blir mva regnet to ganger.

## Nøkkelpunkter
- Sett opp anbudet i regneark med én rad per post og en egen celle for påslag og mva.

  I et regneark ser du alle postene samlet, og summen regnes ut automatisk. Satsene for påslag og mva bør stå i egne celler. Da kan du endre en sats ett sted, og hele anbudet oppdateres.

  Eksempel: Påslaget står i F1 (20 %), og mva-satsen i F2 (25 %).
  - B2: materialer, 9600.
  - B3: påslag, `=B2*F1`.
  - B4: arbeid, `=C4*D4`, med timer i C4 og timepris i D4.
  - B5: sum uten mva, `=SUMMER(B2:B4)`.
  - B6: mva, `=B5*F2`.
  - B7: pris med mva, `=B5+B6`.

  Regnearket gir 19 780 kroner i B5 og 24 725 kroner i B7, det samme som når du regner for hånd.
- Vurder faktorene: hva skjer med prisen hvis jobben tar flere timer, eller materialprisen øker?

  Et anbud bygger på anslag. Jobben kan ta lengre tid, og materialene kan bli dyrere. Det er lurt å vite hvor mye prisen endrer seg når en faktor endres. Da kan du vurdere om anbudet har nok margin.

  Eksempel: I anbudet over er timeprisen 590 kroner og påslaget 20 %.
  - Tar jobben 4 timer mer, øker prisen med $4 \cdot 590 \cdot 1{,}25 = 2950$ kroner med mva.
  - Øker materialprisen med 10 %, øker prisen med $960 \cdot 1{,}20 \cdot 1{,}25 = 1440$ kroner med mva.

  I et regneark endrer du bare tallet i én celle og ser den nye prisen med en gang.
- Til bedriftskunder oppgis prisen ofte uten mva. Til privatkunder skal prisen oppgis med mva.

  En bedrift som er registrert for mva, får trukket fra mva på det den kjøper. For den er prisen uten mva den virkelige kostnaden. En privatperson betaler hele prisen med mva og får ingenting tilbake. Derfor skal en privatkunde få se den totale prisen.

  Eksempel: Jobben over koster 19 780 kroner uten mva. Til en bedrift kan du skrive «19 780 kroner eks. mva». Til en privatkunde skriver du «24 725 kroner inkl. mva».

  Vanlig feil: å gi en privatkunde en pris uten mva. Når regningen kommer, er den 25 % høyere enn kunden ventet.
- Rund av til hele kroner til slutt, ikke underveis.

  Hver gang du runder av, gjør du en liten feil. Runder du av mange ganger underveis, kan feilene hope seg opp. Bruk derfor alle desimalene i mellomregningene, og rund av bare det endelige svaret. I regneark skjer dette av seg selv, så lenge du bruker cellereferanser.

  Eksempel: En kabel koster 12,46 kroner per meter, og du trenger 350 meter.

  $$12{,}46 \cdot 350 = 4361$$

  Runder du meterprisen til 12 kroner først, får du $12 \cdot 350 = 4200$ kroner. Det er 161 kroner for lite.

  Vanlig feil: å runde av vekstfaktorer eller enhetspriser. Små avrundinger blir store når de ganges med store tall.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Anbud på en jobb
- nivå: middels
- regel: materialer-med-paslag, arbeid, sum-uten-mva, pris-med-mva

#### a)
En bedrift skal gi anbud på en jobb. Materialene koster 18 400 kroner, og bedriften legger på 15 % påslag. Jobben tar 26 timer med en timepris på 520 kroner. Hva blir anbudet med 25 % mva?

##### Hint
Regn ut materialer med påslag og arbeid hver for seg. Legg sammen og gang med $1{,}25$.

##### Løsning
$$18\,400 \cdot 1{,}15 = 21\,160 \qquad 26 \cdot 520 = 13\,520$$
$$21\,160 + 13\,520 = 34\,680 \qquad 34\,680 \cdot 1{,}25 = 43\,350$$
Anbudet blir 43 350 kroner med mva. Av dette er 8670 kroner merverdiavgift.

##### Svar
tall: 43350

## Flervalg
### flervalg-1
- regel: materialer-med-paslag

Materialene til en jobb koster 12 500 kroner i innkjøp, og bedriften har 20 % påslag. Hva betaler kunden for materialene, uten mva?

- [x] 15 000 kroner
  Riktig. $12\,500 \cdot 1{,}20 = 15\,000$.
- [ ] 2500 kroner
  Det er bare påslaget. Kunden betaler innkjøpsprisen pluss påslaget: $12\,500 \cdot 1{,}20$.
- [ ] 15 625 kroner
  Du har brukt 25 %, som er mva-satsen. Påslaget er 20 %, og mva kommer først til slutt.
- [ ] 12 520 kroner
  Du har lagt til 20 kroner i stedet for 20 %. Gang med vekstfaktoren 1,20.

### flervalg-2
- regel: arbeid

En jobb tar 18 timer. Bedriftens timepris er 620 kroner, og den ansatte har timelønn 250 kroner. Hva koster arbeidet uten mva?

- [x] 11 160 kroner
  Riktig. $18 \cdot 620 = 11\,160$.
- [ ] 4500 kroner
  Du har brukt timelønnen til den ansatte. Kunden betaler bedriftens timepris, 620 kroner.
- [ ] 638 kroner
  Du har lagt sammen timene og timeprisen. Arbeid er timer ganget med timepris.
- [ ] 34,44 kroner
  Du har delt timeprisen på antall timer. Arbeid er timer ganget med timepris.

### flervalg-3
- regel: sum-uten-mva, materialer-med-paslag

Materialene koster 8000 kroner i innkjøp, og påslaget er 25 %. Jobben tar 12 timer med timepris 600 kroner. Hva er summen uten mva?

- [x] 17 200 kroner
  Riktig. Materialer: $8000 \cdot 1{,}25 = 10\,000$. Arbeid: $12 \cdot 600 = 7200$. Sum: $10\,000 + 7200 = 17\,200$.
- [ ] 15 200 kroner
  Du har brukt materialprisen uten påslag. Med påslag er materialene 10 000 kroner.
- [ ] 21 500 kroner
  Det er prisen med mva, $17\,200 \cdot 1{,}25$. Spørsmålet gjelder summen uten mva.
- [ ] 10 000 kroner
  Det er bare materialene med påslag. Legg til arbeidet, $12 \cdot 600 = 7200$.

### flervalg-4
- regel: pris-med-mva

Summen uten mva for en jobb er 24 000 kroner. Hva blir prisen med 25 % mva?

- [x] 30 000 kroner
  Riktig. $24\,000 \cdot 1{,}25 = 30\,000$.
- [ ] 6000 kroner
  Det er bare mva-beløpet. Prisen med mva er $24\,000 + 6000$.
- [ ] 37 500 kroner
  Du har lagt på mva to ganger, $24\,000 \cdot 1{,}25 \cdot 1{,}25$. Mva legges til én gang, på summen.
- [ ] 32 000 kroner
  Du har delt på 0,75. Å legge til 25 % er å gange med 1,25.

### flervalg-5
- regel: pris-med-mva

Et anbud er på 43 750 kroner med 25 % mva. Hvor mye av prisen er mva?

- [x] 8750 kroner
  Riktig. Uten mva er prisen $\frac{43\,750}{1{,}25} = 35\,000$. Mva er $43\,750 - 35\,000 = 8750$.
- [ ] 10 937,50 kroner
  Du har regnet 25 % av prisen med mva. Mva er 25 % av prisen uten mva, så del på 1,25 først.
- [ ] 35 000 kroner
  Det er prisen uten mva. Mva-beløpet er differansen, $43\,750 - 35\,000$.
- [ ] 54 687,50 kroner
  Du har lagt mva på en pris som allerede har mva. Del på 1,25 for å finne prisen uten mva.

### flervalg-6
- regel: arbeid, pris-med-mva

En jobb tar 4 timer mer enn planlagt. Timeprisen er 550 kroner. Hvor mye øker prisen til en privatkunde, med 25 % mva?

- [x] 2750 kroner
  Riktig. Ekstra arbeid er $4 \cdot 550 = 2200$ kroner, og med mva blir det $2200 \cdot 1{,}25 = 2750$.
- [ ] 2200 kroner
  Det er økningen uten mva. En privatkunde betaler prisen med mva.
- [ ] 550 kroner
  Det er bare én time. Jobben tar 4 timer mer.
- [ ] 3437,50 kroner
  Du har lagt på mva to ganger. $2200 \cdot 1{,}25 = 2750$.

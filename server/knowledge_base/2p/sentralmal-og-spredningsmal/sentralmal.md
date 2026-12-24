---
tittel: Gjennomsnitt, median og typetall
rekkefølge: 1
---
De tre sentralmålene svarer på spørsmålet «hva er typisk?» på hver sin måte. Hvilket som passer best, avhenger av om datamaterialet har ekstreme verdier.

## Regler
- **Gjennomsnitt** ($n$ observasjoner): $$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n}$$

  Gjennomsnittet $\bar{x}$ finner du ved å legge sammen alle observasjonene og dele på hvor mange de er. $x_1, x_2, \ldots, x_n$ er observasjonene, og $n$ er antallet. Du kan tenke på gjennomsnittet som det alle ville fått hvis summen ble delt likt på alle.

  Bruk gjennomsnittet når du vil ha ett tall som representerer hele datasettet, og det ikke er noen ekstreme verdier.

  Eksempel: temperaturen fem dager på rad var 3, 7, 5, 9 og 6 grader.

  $$\bar{x} = \frac{3 + 7 + 5 + 9 + 6}{5} = \frac{30}{5} = 6$$

  Gjennomsnittstemperaturen var 6 grader.

  Vanlig feil: å ta med en verdi som forekommer flere ganger, bare én gang. Alle observasjonene skal med i summen, og $n$ er antall observasjoner.
- **Median** (verdiene sortert): den midterste verdien når $n$ er oddetall, og gjennomsnittet av de to midterste når $n$ er partall. Plassen til medianen er $$\frac{n + 1}{2}$$

  Medianen er tallet i midten når observasjonene er sortert fra minst til størst. Halvparten av observasjonene er like store eller mindre, og halvparten er like store eller større. Brøken $\frac{n + 1}{2}$ gir plassen til medianen i den sorterte rekken. Er $n$ et partall, havner plassen midt mellom to tall. Da tar du gjennomsnittet av de to.

  Eksempel med oddetall: 12, 15, 9, 20, 11, 14, 30. Sortert er det 9, 11, 12, 14, 15, 20, 30. Med $n = 7$ er plassen $\frac{7 + 1}{2} = 4$, så medianen er 14.

  Eksempel med partall: legg til 18. Sortert er det 9, 11, 12, 14, 15, 18, 20, 30. Plassen er $\frac{8 + 1}{2} = 4{,}5$, altså mellom tall nummer 4 og 5:

  $$\text{median} = \frac{14 + 15}{2} = 14{,}5$$

  Vanlig feil: å svare med plassen, 4, i stedet for verdien på plassen, 14.
- **Typetall**: verdien som forekommer flest ganger.

  Typetallet er den verdien som forekommer flest ganger. Det er det eneste sentralmålet du ikke trenger å regne ut. Du teller bare. Et datasett kan ha flere typetall hvis flere verdier forekommer like mange ganger. Forekommer alle verdiene like ofte, finnes det ikke noe typetall.

  Typetallet er nyttig når du vil vite hva som er mest vanlig. En butikk vil for eksempel vite hvilken skostørrelse den bør bestille flest av.

  Eksempel: sju personer bruker skostørrelse 38, 40, 39, 40, 42, 40 og 38. Størrelse 40 forekommer tre ganger, oftere enn noen annen. Typetallet er 40.

  Vanlig feil: å svare med frekvensen, 3, i stedet for verdien, 40. Typetallet er alltid en av verdiene i datasettet.
- **Variasjonsbredde**: $$\text{største verdi} - \text{minste verdi}$$

  Variasjonsbredden er avstanden mellom den største og den minste verdien. Den er et enkelt spredningsmål. Den sier hvor langt dataene strekker seg, men ingenting om hvordan verdiene ligger mellom ytterpunktene.

  Bruk variasjonsbredden som et raskt mål på spredning. Husk at den bare bygger på to verdier, så én ekstrem verdi kan gjøre den mye større.

  Eksempel: i datasettet 9, 11, 12, 14, 15, 20, 30 er den største verdien 30 og den minste 9.

  $$\text{variasjonsbredde} = 30 - 9 = 21$$

  Vanlig feil: å svare «fra 9 til 30». Variasjonsbredden er ett tall, differansen mellom dem.

## Nøkkelpunkter
- Sorter alltid tallene før du finner medianen.

  Medianen er definert som tallet i midten av den sorterte rekken. Tar du tallet i midten av en usortert liste, får du et tilfeldig tall. Det kan være hvilket som helst av tallene.

  Slik gjør du det:
  1. Skriv tallene i rekkefølge fra minst til størst. Stryk ut hvert tall etter hvert som du skriver det.
  2. Tell at du har like mange tall som før.
  3. Finn plassen $\frac{n + 1}{2}$, og les av medianen.

  Eksempel: tallene 5, 1, 8, 3, 6. Midt i den usorterte lista står 8. Sortert er det 1, 3, 5, 6, 8. Plassen er $\frac{5 + 1}{2} = 3$, og medianen er 5.

  Vanlig feil: å miste et tall når du sorterer. Da blir $n$ feil, og medianen havner på feil plass.
- Gjennomsnittet påvirkes mye av ekstreme verdier. Medianen gjør det ikke. Ved lønn og boligpriser er medianen ofte best.

  Gjennomsnittet bruker størrelsen til hver eneste verdi. Én veldig stor eller veldig liten verdi kan derfor trekke det langt opp eller ned. Medianen bryr seg bare om hvilken verdi som står i midten. Hvor store de ytterste verdiene er, spiller ingen rolle. Lønn og boligpriser har ofte noen få svært høye verdier. Da gir medianen et bedre bilde av hva som er typisk.

  Slik velger du sentralmål:
  1. Se etter verdier som skiller seg mye ut.
  2. Finnes det slike verdier, bruk medianen.
  3. Er dataene jevne, kan du bruke gjennomsnittet.

  Eksempel: fem boliger ble solgt for 3,1, 3,4, 3,6, 3,8 og 12 millioner kroner.

  $$\bar{x} = \frac{3{,}1 + 3{,}4 + 3{,}6 + 3{,}8 + 12}{5} = 5{,}18$$

  Gjennomsnittet er 5,18 millioner, men fire av fem boliger kostet under 4 millioner. Medianen er 3,6 millioner og beskriver en typisk bolig bedre.

  Vanlig feil: å bruke gjennomsnittet uten å se etter ekstreme verdier.
- Ved kategorier (farge, parti) kan bare typetallet brukes.

  Noen data er ikke tall, men kategorier, for eksempel farger, partier eller sporter. Kategorier som disse kan du ikke legge sammen, og de har ingen naturlig rekkefølge. Da kan du verken regne ut gjennomsnitt eller finne median. Du kan bare telle hvilken kategori som forekommer oftest. Det er typetallet.

  Slik gjør du det:
  1. Tell hvor mange som har valgt hver kategori.
  2. Typetallet er kategorien med flest.
  3. Vis gjerne fordelingen i et søylediagram eller sektordiagram.

  Eksempel: 17 elever oppgir favorittfarge: 8 sier blå, 5 sier rød og 4 sier grønn. Typetallet er blå. Et gjennomsnitt av blå, rød og grønn gir ingen mening.

  Vanlig feil: å gi kategoriene tall, for eksempel blå = 1 og rød = 2, og så regne ut et gjennomsnitt. Tallene er bare navnelapper.
- Når én ny verdi legges til, kan du finne den nye verdien ut fra ønsket gjennomsnitt: ny sum minus gammel sum.

  Gjennomsnittet er summen delt på antallet. Snur du det om, er summen gjennomsnittet ganget med antallet. Vet du hvilket gjennomsnitt du ønsker, kan du derfor regne ut hvilken sum du trenger. Den nye verdien må være forskjellen mellom den nye og den gamle summen.

  Slik gjør du det:
  1. Gammel sum = gammelt gjennomsnitt ganget med gammelt antall.
  2. Ny sum = ønsket gjennomsnitt ganget med nytt antall.
  3. Ny verdi = ny sum minus gammel sum.

  Eksempel: du har fått fire karakterer med gjennomsnitt 4,5. Hvilken karakter trenger du på neste prøve for å få gjennomsnitt 4,6?

  $$\text{gammel sum} = 4{,}5 \cdot 4 = 18 \qquad \text{ny sum} = 4{,}6 \cdot 5 = 23$$

  Du trenger $23 - 18 = 5$ på neste prøve.

  Vanlig feil: å bruke det gamle antallet når du regner ut den nye summen. Med én ny verdi blir antallet én større.
- Dokumenter bruk av regneark eller programmering på del 2, for eksempel `sum(L)/len(L)` i Python.

  På del 2 kan du bruke regneark, GeoGebra eller Python til å regne ut sentralmål. Sensor må kunne se hvordan du kom fram til svaret. Derfor må du vise hva du har gjort, ikke bare skrive svaret.

  Slik dokumenterer du:
  1. Vis formelen eller koden du brukte, for eksempel med et skjermbilde.
  2. Vis resultatet.
  3. Skriv svaret med ord, med enhet.

  Eksempel i Python:

  ```python
  L = [2, 7, 4, 25, 4, 8, 2, 4, 18, 6]
  print(sum(L) / len(L))
  print(sorted(L))
  ```

  Programmet skriver ut `8.0` og den sorterte lista. Gjennomsnittet er 8. Den sorterte lista gjør det lett å finne medianen. I et regneark kan du bruke `=GJENNOMSNITT(B2:B11)` og `=MEDIAN(B2:B11)`.

  Vanlig feil: å skrive bare «gjennomsnittet er 8» uten å vise hvordan du fant det.

## Eksamensoppgaver
### eksamen-1: Personer i bilene
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: median, gjennomsnitt, variasjonsbredde, typetall

#### a)
Henrik teller hvor mange personer som sitter i hver bil som passerer en bom. Resultatene ser du nedenfor.
$$2 \quad 7 \quad 4 \quad 25 \quad 4 \quad 8 \quad 2 \quad 4 \quad 18 \quad 6$$
Bestem medianen, gjennomsnittet, variasjonsbredden og typetallet.

##### Hint
Sorter tallene først. Det er 10 tall, så medianen ligger mellom tall nummer 5 og 6.

##### Løsning
Sortert: $2, 2, 4, 4, 4, 6, 7, 8, 18, 25$.
$$\text{median} = \frac{4 + 6}{2} = 5 \qquad \bar{x} = \frac{80}{10} = 8$$
Variasjonsbredden er $25 - 2 = 23$, og typetallet er 4.

##### Svar
[median] tall: 5
[gjennomsnitt] tall: 8
[variasjonsbredde] tall: 23
[typetall] tall: 4

#### b)
Bestem den relative frekvensen for verdien 4. Gi en praktisk tolkning.

##### Hint
Relativ frekvens er antall ganger verdien forekommer delt på antall observasjoner.

##### Løsning
$$\frac{3}{10} = 0{,}3$$
30 % av bilene hadde 4 personer.

### eksamen-2: Når en ny person kommer inn
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 2
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING
- regel: median, gjennomsnitt

#### a)
I et venterom er det 10 personer med disse aldrene:
$$6 \quad 9 \quad 33 \quad 37 \quad 66 \quad 60 \quad 4 \quad 4 \quad 22 \quad 26$$
Påstand: «Hvis en ny person kommer inn, vil medianalderen endres.» Er påstanden riktig?

##### Hint
Finn medianen nå. Hva blir medianen med 11 personer hvis den nye personen er akkurat så gammel?

##### Løsning
Sortert: $4, 4, 6, 9, 22, 26, 33, 37, 60, 66$. Medianen er $\frac{22 + 26}{2} = 24$ år.

Med 11 personer er medianen alder nummer 6. Er den nye personen 24 år, blir den sorterte rekken $\ldots, 22, 24, 26, \ldots$ og medianen er fortsatt 24. Påstanden er ikke alltid riktig.

#### b)
Påstand: «Hvis en ny person kommer inn, kan gjennomsnittsalderen bli 25 år.» Er påstanden riktig?

##### Hint
Hvor stor må summen av aldrene være for at gjennomsnittet av 11 personer skal bli 25?

##### Løsning
Summen nå er 267. Med 11 personer og gjennomsnitt 25 må summen være $11 \cdot 25 = 275$. Den nye personen må da være $275 - 267 = 8$ år. Det er mulig, så påstanden er riktig.

## Øvingsoppgaver
### oving-1: Hvilket sentralmål passer?
- nivå: lett
- regel: gjennomsnitt, median

#### a)
Fem ansatte tjener 32 000, 34 000, 35 000, 36 000 og 150 000 kroner per måned. Regn ut gjennomsnittet og medianen. Hvilket sentralmål beskriver en typisk lønn best?

##### Hint
Se hva den høyeste lønnen gjør med gjennomsnittet.

##### Løsning
$$\bar{x} = \frac{32\,000 + 34\,000 + 35\,000 + 36\,000 + 150\,000}{5} = 57\,400$$
Medianen er 35 000 kroner. Fire av fem tjener langt under gjennomsnittet, så medianen beskriver en typisk lønn best.

## Flervalg
### flervalg-1
- regel: gjennomsnitt

Fem elever leste 2, 4, 4, 5 og 10 bøker i fjor. Hva er gjennomsnittet?

- [x] 5 bøker
  Riktig. $\bar{x} = \frac{2 + 4 + 4 + 5 + 10}{5} = \frac{25}{5} = 5$.
- [ ] $6{,}25$ bøker
  Du har delt på 4. Det er 5 observasjoner, så $n = 5$.
- [ ] 4 bøker
  4 er både medianen og typetallet. Gjennomsnittet er summen delt på antallet.
- [ ] 25 bøker
  25 er summen. Du må dele på antall observasjoner, 5.

### flervalg-2
- regel: gjennomsnitt

Fire elever trente 2, 2, 2 og 8 timer en uke. Hva er gjennomsnittet?

- [x] $3{,}5$ timer
  Riktig. $\bar{x} = \frac{2 + 2 + 2 + 8}{4} = \frac{14}{4} = 3{,}5$.
- [ ] 5 timer
  Du har tatt med verdien 2 bare én gang, $\frac{2 + 8}{2}$. Alle observasjonene skal med i summen.
- [ ] 14 timer
  14 er summen. Du må dele på antall elever, 4.
- [ ] 2 timer
  2 er typetallet, verdien som forekommer flest ganger. Gjennomsnittet er summen delt på antallet.

### flervalg-3
- regel: median

Finn medianen av tallene 12, 15, 9, 20, 11, 14 og 30.

- [x] 14
  Riktig. Sortert: 9, 11, 12, 14, 15, 20, 30. Plassen er $\frac{7 + 1}{2} = 4$, og tall nummer 4 er 14.
- [ ] 20
  20 står i midten av den usorterte lista. Sorter tallene først.
- [ ] 4
  4 er plassen til medianen. Medianen er verdien på den plassen.
- [ ] Omtrent $15{,}9$
  Det er gjennomsnittet, $\frac{111}{7}$. Medianen er tallet i midten av den sorterte rekken.

### flervalg-4
- regel: median

Finn medianen av tallene 9, 11, 12, 14, 15, 18, 20 og 30.

- [x] $14{,}5$
  Riktig. $n = 8$ gir plassen $4{,}5$, midt mellom tall nummer 4 og 5: $\frac{14 + 15}{2} = 14{,}5$.
- [ ] $4{,}5$
  $4{,}5$ er plassen til medianen. Medianen er gjennomsnittet av tallene på plass 4 og 5.
- [ ] 14
  Du har bare tatt tall nummer 4. Med et partall antall observasjoner tar du gjennomsnittet av de to midterste.
- [ ] Omtrent $16{,}1$
  Det er gjennomsnittet, $\frac{129}{8}$. Medianen er verdien i midten.

### flervalg-5
- regel: typetall

Sju personer bruker skostørrelse 38, 40, 39, 40, 42, 40 og 38. Hva er typetallet?

- [x] 40
  Riktig. Størrelse 40 forekommer tre ganger, oftere enn noen annen størrelse.
- [ ] 3
  3 er frekvensen, altså hvor mange ganger 40 forekommer. Typetallet er selve verdien.
- [ ] 38
  38 forekommer to ganger, men 40 forekommer tre ganger.
- [ ] Omtrent $39{,}6$
  Det er gjennomsnittet. Typetallet er den verdien som forekommer flest ganger.

### flervalg-6
- regel: typetall

17 elever oppgir favorittfargen sin: 8 sier blå, 5 sier rød og 4 sier grønn. Hvilket sentralmål kan du bruke?

- [x] Bare typetallet, som er blå
  Riktig. Farger er kategorier. Du kan bare telle hvilken kategori som forekommer oftest.
- [ ] Gjennomsnittet
  Du kan ikke legge sammen farger. Gir du fargene tall, er tallene bare navnelapper.
- [ ] Medianen
  Farger har ingen naturlig rekkefølge, så du kan ikke sortere dem og finne den midterste.
- [ ] Alle tre sentralmålene
  Gjennomsnitt og median krever tall som kan regnes med eller sorteres. For kategorier fungerer bare typetallet.

### flervalg-7
- regel: variasjonsbredde

Finn variasjonsbredden for tallene 12, 15, 9, 20, 11, 14 og 30.

- [x] 21
  Riktig. Den største verdien er 30 og den minste er 9, så $30 - 9 = 21$.
- [ ] 18
  Du har brukt den første og den siste verdien i den usorterte lista, $30 - 12$. Finn den største og den minste verdien.
- [ ] 39
  Du har lagt sammen den største og den minste verdien. Variasjonsbredden er differansen.
- [ ] Fra 9 til 30
  Variasjonsbredden er ett tall, differansen mellom største og minste verdi.

### flervalg-8
- regel: median, gjennomsnitt

Fem boliger ble solgt for 3,1, 3,4, 3,6, 3,8 og 12 millioner kroner. Hvilket mål beskriver en typisk boligpris best?

- [x] Medianen, 3,6 millioner kroner
  Riktig. Medianen påvirkes ikke av den ene svært dyre boligen. Fire av fem boliger kostet under 4 millioner.
- [ ] Gjennomsnittet, 5,18 millioner kroner
  Gjennomsnittet trekkes opp av boligen til 12 millioner. Fire av fem boliger kostet mye mindre.
- [ ] Variasjonsbredden, 8,9 millioner kroner
  Variasjonsbredden er et spredningsmål. Den sier hvor langt prisene strekker seg, ikke hva som er typisk.
- [ ] Typetallet
  Alle prisene er ulike, så det finnes ikke noe typetall her.

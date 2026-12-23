---
tittel: Spredningsmål
rekkefølge: 2
---
To datamaterialer kan ha samme gjennomsnitt og likevel være svært ulike. Spredningsmålene viser hvor mye verdiene varierer: variasjonsbredde, kvartilbredde og standardavvik.

## Regler
- **Variasjonsbredde**: $$\text{største verdi} - \text{minste verdi}$$

  Variasjonsbredden er forskjellen mellom den største og den minste verdien i datamaterialet. Den er det enkleste spredningsmålet. Den viser hvor langt dataene strekker seg fra ytterpunkt til ytterpunkt.

  Bruk variasjonsbredden når du raskt vil si noe om spredningen, og når det ikke er ekstreme verdier i datamaterialet.

  Eksempel: de høyeste temperaturene en uke var 12, 15, 14, 9, 18, 16 og 13 grader.

  $$\text{variasjonsbredde} = 18 - 9 = 9$$

  Temperaturen varierte med 9 grader i løpet av uka. En annen by med variasjonsbredde 3 grader hadde et mye jevnere vær.

  Vanlig feil: å bruke den første og den siste verdien i en usortert liste. Finn den største og den minste verdien, uansett hvor de står.
- **Kvartilbredde** ($Q_1$ er medianen av nedre halvdel, $Q_3$ av øvre halvdel): $$Q_3 - Q_1$$

  Kvartilene deler det sorterte datamaterialet i fire like store deler. Medianen deler det i en nedre og en øvre halvdel. $Q_1$ er medianen av den nedre halvdelen, og $Q_3$ er medianen av den øvre. Kvartilbredden $Q_3 - Q_1$ er bredden på området der de midterste 50 % av verdiene ligger.

  Fordi kvartilbredden ser bort fra den laveste og den høyeste firedelen, påvirkes den lite av ekstreme verdier.

  Eksempel: de ti tallene 2, 4, 5, 7, 8, 10, 12, 13, 15, 20 er allerede sortert. Den nedre halvdelen er 2, 4, 5, 7, 8, så $Q_1 = 5$. Den øvre halvdelen er 10, 12, 13, 15, 20, så $Q_3 = 13$.

  $$Q_3 - Q_1 = 13 - 5 = 8$$

  De midterste halvparten av verdiene ligger innenfor et område som er 8 bredt.

  Vanlig feil: å glemme å sortere tallene før du deler dem i halvdeler.
- **Standardavvik** (hele populasjonen, $n$ observasjoner): $$s = \sqrt{\frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \cdots + (x_n - \bar{x})^2}{n}}$$

  Standardavviket $s$ måler hvor langt verdiene i snitt ligger fra gjennomsnittet $\bar{x}$. For hver observasjon $x_i$ regner du ut avviket $x_i - \bar{x}$. Du kvadrerer avvikene, finner gjennomsnittet av kvadratene og tar kvadratroten til slutt.

  Hvorfor kvadrerer vi? Avvikene over og under gjennomsnittet har motsatt fortegn. Summen av dem er alltid null. Kvadratene er alltid positive, så de kan ikke oppheve hverandre. Kvadratroten gir oss tilbake den opprinnelige enheten.

  Eksempel: tallene 3, 5, 7, 9 og 11 har gjennomsnitt 7. Avvikene er $-4, -2, 0, 2, 4$, og kvadratene er $16, 4, 0, 4, 16$:

  $$s = \sqrt{\frac{16 + 4 + 0 + 4 + 16}{5}} = \sqrt{8} \approx 2{,}83$$

  Vanlig feil: å glemme kvadratroten til slutt. Da får du variansen, 8, og ikke standardavviket.
- **Kumulativ frekvens** for verdien $a$: antall observasjoner som er mindre enn eller lik $a$.

  Den kumulative frekvensen for en verdi $a$ er antall observasjoner som er lik $a$ eller mindre. Du finner den ved å legge sammen frekvensene for alle verdier opp til og med $a$. Den kumulative frekvensen kan bare øke eller stå stille når $a$ øker.

  Bruk kumulativ frekvens for å svare på spørsmål som «hvor mange hadde 2 eller færre fraværsdager?».

  Eksempel: åtte personer hadde 0, 0, 1, 2, 2, 3, 5 og 7 fraværsdager. Den kumulative frekvensen for 2 dager er antall verdier som er 2 eller mindre:

  $$2 + 1 + 2 = 5$$

  Det betyr at 5 av de 8 personene hadde 2 eller færre fraværsdager.

  Vanlig feil: å telle bare de som har akkurat verdien $a$. Den kumulative frekvensen tar med alle verdiene under også.

## Nøkkelpunkter
- Standardavviket er omtrent hvor langt en typisk verdi ligger fra gjennomsnittet. Stort standardavvik betyr stor spredning.

  Standardavviket er en slags gjennomsnittlig avstand fra gjennomsnittet. Er standardavviket lite, ligger de fleste verdiene tett rundt gjennomsnittet. Er det stort, er verdiene spredt utover. Standardavviket har samme enhet som dataene, for eksempel dager, kroner eller minutter.

  Slik tolker du standardavviket:
  1. Skriv gjennomsnittet med enhet.
  2. Skriv at en typisk verdi ligger omtrent $s$ fra gjennomsnittet.
  3. Sammenlign med standardavviket i en annen gruppe hvis du har det.

  Eksempel: to klasser har begge 4 i snittkarakter. Klasse A har standardavvik 0,5, og klasse B har standardavvik 1,5. I klasse A ligger de fleste karakterene nær 4. I klasse B er det mange som har mye høyere eller mye lavere karakterer.

  Vanlig feil: å tro at et stort standardavvik betyr at gjennomsnittet er høyt. Standardavviket sier bare noe om spredningen.
- Variasjonsbredden bruker bare to verdier og påvirkes mye av ekstreme verdier. Kvartilbredden gjør det ikke.

  Variasjonsbredden bygger bare på den største og den minste verdien. Er én av dem ekstrem, blir variasjonsbredden stor, selv om resten av dataene ligger tett. Kvartilbredden bygger på de midterste 50 % av verdiene. Ekstreme verdier ligger utenfor dette området og påvirker den nesten ikke.

  Slik velger du spredningsmål:
  1. Se etter verdier som skiller seg mye ut.
  2. Finnes det slike verdier, bruk kvartilbredden.
  3. Kommenter gjerne begge målene og hvorfor de er ulike.

  Eksempel: tallene 2, 4, 5, 7, 8, 10, 12, 13, 15, 20 har variasjonsbredde 18 og kvartilbredde 8. Bytt ut 20 med 60. Nå er variasjonsbredden $60 - 2 = 58$. Kvartilbredden er fortsatt $13 - 5 = 8$, fordi $Q_1$ og $Q_3$ ikke endrer seg.

  Vanlig feil: å konkludere med stor spredning fra variasjonsbredden alene, når bare én verdi skiller seg ut.
- Standardavviket regnes med digitale verktøy på del 2. I GeoGebra gir `SD` populasjonsstandardavviket og `stdev` utvalgsstandardavviket. Begge godtas når du skriver hva du har brukt.

  Å regne ut standardavviket for hånd tar lang tid når det er mange tall. På del 2 bruker du derfor et digitalt verktøy. Det finnes to varianter. Populasjonsstandardavviket deler på $n$, slik som formelen i regelen. Utvalgsstandardavviket deler på $n - 1$ og blir litt større. Begge godtas når du skriver hva du har brukt.

  Slik gjør du det i GeoGebra:
  1. Lag en liste, for eksempel `L = {3, 5, 7, 9, 11}`.
  2. Skriv `SD(L)` for populasjonsstandardavviket, eller `stdev(L)` for utvalgsstandardavviket.
  3. Skriv i svaret hvilken kommando du brukte.

  Eksempel: for lista over gir `SD(L)` omtrent 2,83, og `stdev(L)` gir

  $$\sqrt{\frac{40}{4}} = \sqrt{10} \approx 3{,}16$$

  Vanlig feil: å bytte mellom de to variantene i samme oppgave. Velg én, og bruk den hele veien når du sammenligner grupper.
- Sammenlign to grupper med både sentralmål og spredningsmål, og skriv hva tallene betyr i praksis.

  Et sentralmål sier hva som er typisk. Et spredningsmål sier hvor mye verdiene varierer. To grupper kan ha samme gjennomsnitt og likevel være svært ulike. Derfor trenger du begge typer mål for å sammenligne grupper. Til slutt må du forklare hva forskjellen betyr i praksis.

  Slik gjør du det:
  1. Regn ut et sentralmål for hver gruppe, for eksempel gjennomsnitt eller median.
  2. Regn ut et spredningsmål for hver gruppe, for eksempel standardavvik.
  3. Skriv én setning om hvert mål og hva det betyr i situasjonen.

  Eksempel: to busslinjer har begge 3 minutters forsinkelse i snitt. Linje A har standardavvik 1 minutt, og linje B har standardavvik 6 minutter. Bussene er like forsinket i snitt, men linje B er mye mindre forutsigbar. Må du rekke noe, er linje A det tryggeste valget.

  Vanlig feil: å bare skrive tallene uten å si hva de betyr.
- Lavere standardavvik betyr ikke automatisk høyere kumulativ frekvens. Finn et moteksempel hvis du skal avvise en slik påstand.

  Standardavviket måler hvor spredt verdiene er rundt gjennomsnittet. Den kumulative frekvensen for en verdi teller hvor mange som ligger på eller under den verdien. Det er to ulike ting. Derfor kan en gruppe ha lavere standardavvik og likevel lavere kumulativ frekvens. For å vise at en påstand ikke alltid stemmer, er det nok med ett moteksempel.

  Slik lager du et moteksempel:
  1. Skriv opp alle kravene i oppgaven, for eksempel likt gjennomsnitt og lavere standardavvik.
  2. Lag et lite datasett som oppfyller kravene.
  3. Vis at påstanden ikke stemmer for dette datasettet.

  Eksempel: gruppe A har verdiene 0, 0, 6, 6. Gruppe B har 4, 4, 4, 0. Begge har gjennomsnitt 3. A har standardavvik 3, og B har omtrent 1,73. Den kumulative frekvensen for verdien 2 er 2 i A, men bare 1 i B. B har altså lavere standardavvik, men også lavere kumulativ frekvens.

  Vanlig feil: å prøve å avvise påstanden med en generell forklaring alene. Et konkret moteksempel er det sterkeste argumentet.

## Eksamensoppgaver
### eksamen-3: Fraværsdager i to bedrifter
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 2
- poeng: 7
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: standardavvik, kumulativ-frekvens

#### a)
Her er antall fraværsdager for de 15 ansatte i bedrift A i fjor:
$$1 \quad 0 \quad 3 \quad 0 \quad 6 \quad 2 \quad 1 \quad 14 \quad 10 \quad 0 \quad 1 \quad 2 \quad 0 \quad 1 \quad 4$$
Bestem gjennomsnittet, medianen og standardavviket.

##### Hint
Bruk regneark, CAS eller et program. Medianen er verdi nummer 8 når tallene er sortert.

##### Løsning
Sortert: $0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 4, 6, 10, 14$.
$$\bar{x} = \frac{45}{15} = 3 \qquad \text{median} = 1 \qquad s \approx 3{,}95$$
(Med utvalgsstandardavvik blir $s \approx 4{,}09$.)

##### Svar
[gjennomsnitt] tall: 3
[median] tall: 1
[standardavvik] tall: 3,95 ± 0,15

#### b)
Bestem den kumulative frekvensen for 4 fraværsdager. Gi en praktisk tolkning.

##### Hint
Tell hvor mange som hadde 4 dager eller færre.

##### Løsning
Den kumulative frekvensen er 12. Det betyr at 12 av de 15 ansatte hadde 4 eller færre fraværsdager.

#### c)
Bedrift B har også 15 ansatte. Gjennomsnittet er det samme som i A, medianen er høyere og standardavviket er lavere. Hva forteller dette om fraværet i B sammenlignet med A?

##### Hint
Tolk hvert mål for seg.

##### Løsning
De ansatte i B har like mange fraværsdager i snitt. Den høyere medianen viser at en typisk ansatt i B har mer fravær enn en typisk ansatt i A. Det lavere standardavviket viser at fraværet i B er jevnere fordelt. I A skyldes mye av fraværet noen få ansatte med svært mange fraværsdager.

#### d)
Kari påstår at den kumulative frekvensen for 4 fraværsdager må være høyere i B enn i A. Er påstanden riktig?

##### Hint
Prøv å finne et datasett for B som passer med opplysningene, men der den kumulative frekvensen for 4 ikke er høyere enn 12.

##### Løsning
Påstanden er ikke riktig. Et moteksempel er at elleve ansatte i B har 2 fraværsdager, tre har 5 og én har 8. Da er summen 45, så gjennomsnittet er 3. Medianen er 2, som er høyere enn 1, og standardavviket er omtrent 1,79, som er lavere enn 3,95. Den kumulative frekvensen for 4 dager er bare 11.

## Øvingsoppgaver
### oving-2: Standardavvik for hånd
- nivå: middels
- regel: standardavvik

#### a)
Regn ut standardavviket for tallene $4, 6, 6, 8, 11$.

##### Hint
Finn gjennomsnittet, så kvadratet av avviket for hvert tall.

##### Løsning
$\bar{x} = \frac{35}{5} = 7$. Avvikene er $-3, -1, -1, 1, 4$, og kvadratene er $9, 1, 1, 1, 16$.
$$s = \sqrt{\frac{9 + 1 + 1 + 1 + 16}{5}} = \sqrt{5{,}6} \approx 2{,}37$$

##### Svar
tall: 2,37 ± 0,01

### oving-3: Kvartilbredde
- nivå: middels
- regel: kvartilbredde

#### a)
Finn kvartilbredden for $3, 5, 6, 8, 9, 11, 14, 15$.

##### Hint
Del tallene i en nedre og en øvre halvdel med fire tall i hver. Finn medianen i hver halvdel.

##### Løsning
$$Q_1 = \frac{5 + 6}{2} = 5{,}5 \qquad Q_3 = \frac{11 + 14}{2} = 12{,}5$$
$$Q_3 - Q_1 = 12{,}5 - 5{,}5 = 7$$

##### Svar
tall: 7

## Flervalg
### flervalg-1
- regel: variasjonsbredde

Den høyeste temperaturen hver dag en uke var 12, 15, 14, 9, 18, 16 og 13 grader. Hva er variasjonsbredden?

- [x] 9 grader
  Riktig. Den største verdien er 18 og den minste er 9, så $18 - 9 = 9$.
- [ ] 1 grad
  Du har brukt den første og den siste verdien i lista, $13 - 12$. Finn den største og den minste verdien.
- [ ] 27 grader
  Du har lagt sammen den største og den minste verdien. Variasjonsbredden er differansen.
- [ ] Fra 9 til 18 grader
  Variasjonsbredden er ett tall, differansen mellom største og minste verdi.

### flervalg-2
- regel: kvartilbredde, variasjonsbredde

Datamaterialet 2, 4, 5, 7, 8, 10, 12, 13, 15, 60 har én verdi som skiller seg mye ut. Hvilket spredningsmål påvirkes minst av den?

- [x] Kvartilbredden
  Riktig. Kvartilbredden bygger på de midterste 50 % av verdiene. Her er den $13 - 5 = 8$, akkurat som om 60 hadde vært 20.
- [ ] Variasjonsbredden
  Variasjonsbredden bruker den største verdien direkte. Her blir den $60 - 2 = 58$.
- [ ] Standardavviket
  Standardavviket bruker avviket til hver eneste verdi, og avviket til 60 blir stort når det kvadreres.
- [ ] Alle påvirkes like mye
  Variasjonsbredden og standardavviket påvirkes mye. Kvartilbredden ser bort fra den høyeste firedelen.

### flervalg-3
- regel: kvartilbredde

Finn kvartilbredden for tallene 2, 4, 5, 7, 8, 10, 12, 13, 15 og 20.

- [x] 8
  Riktig. Nedre halvdel 2, 4, 5, 7, 8 gir $Q_1 = 5$. Øvre halvdel 10, 12, 13, 15, 20 gir $Q_3 = 13$. $13 - 5 = 8$.
- [ ] 18
  18 er variasjonsbredden, $20 - 2$. Kvartilbredden er $Q_3 - Q_1$.
- [ ] 13
  13 er $Q_3$. Du må trekke fra $Q_1 = 5$.
- [ ] 9
  9 er medianen, $\frac{8 + 10}{2}$. Kvartilbredden er avstanden mellom $Q_1$ og $Q_3$.

### flervalg-4
- regel: kvartilbredde

Finn kvartilbredden for tallene 9, 3, 14, 6, 11, 5, 15 og 8.

- [x] 7
  Riktig. Sortert: 3, 5, 6, 8, 9, 11, 14, 15. $Q_1 = \frac{5 + 6}{2} = 5{,}5$ og $Q_3 = \frac{11 + 14}{2} = 12{,}5$, så $12{,}5 - 5{,}5 = 7$.
- [ ] $1{,}5$
  Du har delt lista i halvdeler uten å sortere først. Sorter tallene før du finner kvartilene.
- [ ] 12
  12 er variasjonsbredden, $15 - 3$. Kvartilbredden er $Q_3 - Q_1$.
- [ ] 6
  Du har brukt tall nummer 2 i hver halvdel, $11 - 5$. Med fire tall i en halvdel er kvartilen gjennomsnittet av de to midterste.

### flervalg-5
- regel: standardavvik

Finn standardavviket for tallene 3, 5, 7, 9 og 11.

- [x] Omtrent $2{,}83$
  Riktig. $\bar{x} = 7$, og kvadratene av avvikene er 16, 4, 0, 4, 16. $s = \sqrt{\frac{40}{5}} = \sqrt{8} \approx 2{,}83$.
- [ ] 8
  8 er variansen. Du har glemt kvadratroten til slutt.
- [ ] 0
  Du har lagt sammen avvikene uten å kvadrere dem. Avvikene over og under gjennomsnittet opphever hverandre, derfor kvadrerer vi.
- [ ] Omtrent $6{,}32$
  Du har regnet $\sqrt{40}$ og glemt å dele på antall observasjoner, 5.

### flervalg-6
- regel: standardavvik

To busslinjer har begge 3 minutters forsinkelse i snitt. Linje A har standardavvik 1 minutt, og linje B har standardavvik 6 minutter. Hvilken påstand er riktig?

- [x] Linje A er mer forutsigbar enn linje B.
  Riktig. Med lite standardavvik ligger forsinkelsene tett rundt 3 minutter.
- [ ] Linje B er mer forsinket enn linje A i snitt.
  Gjennomsnittet er likt. Standardavviket sier noe om spredningen, ikke om nivået.
- [ ] Linje B er mest forutsigbar fordi standardavviket er størst.
  Stort standardavvik betyr stor spredning. Da varierer forsinkelsen mye fra tur til tur.
- [ ] Linjene er like forutsigbare fordi gjennomsnittet er likt.
  Likt gjennomsnitt sier ikke noe om spredningen. Standardavvikene viser at linje B varierer mye mer.

### flervalg-7
- regel: kumulativ-frekvens

Åtte personer hadde 0, 0, 1, 2, 2, 3, 5 og 7 fraværsdager. Hva er den kumulative frekvensen for 2 dager?

- [x] 5
  Riktig. 5 personer hadde 2 eller færre dager: to med 0, én med 1 og to med 2.
- [ ] 2
  Du har bare telt dem som har akkurat 2 dager. Den kumulative frekvensen tar med alle verdiene under også.
- [ ] 3
  Du har bare telt dem som har færre enn 2 dager. Verdien 2 skal også med.
- [ ] $0{,}625$
  $0{,}625 = \frac{5}{8}$ er den kumulative relative frekvensen. Den kumulative frekvensen er antallet, 5.

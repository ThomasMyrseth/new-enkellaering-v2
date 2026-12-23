---
tittel: Sentralmål
rekkefølge: 1
---
Sentralmålene gjennomsnitt, median og typetall sier noe om hva som er typisk i et datasett. Hvilket sentralmål som passer best, avhenger av dataene.

## Regler
- **Gjennomsnitt**: $$\bar{x} = \frac{\text{summen av alle observasjonene}}{\text{antall observasjoner}}$$

  $\bar{x}$ leses «x strek» og betyr gjennomsnittet. Du legger sammen alle observasjonene og deler på hvor mange de er. Gjennomsnittet er det hver ville fått hvis alt ble delt likt.

  Eksempel: Fem venner har 20, 50, 30, 60 og 40 kr.

  $$\bar{x} = \frac{20 + 50 + 30 + 60 + 40}{5} = \frac{200}{5} = 40$$

  Deler de pengene likt, får hver 40 kr.

  Bruk gjennomsnittet når verdiene ligger nokså samlet, uten noen få verdier som er mye større eller mindre enn resten.

  Vanlig feil: å glemme observasjoner som er 0. En elev som leste 0 bøker, er også en observasjon og skal telles med i antallet.
- **Median** (sorterte data, $n$ observasjoner): den midterste verdien, eller gjennomsnittet av de to midterste når $n$ er et partall. Den står på plass nummer $$\frac{n + 1}{2}$$

  Medianen er tallet i midten når dataene står sortert fra minst til størst. Halvparten av verdiene ligger under den, og halvparten over. $n$ er antall observasjoner, og $\frac{n + 1}{2}$ forteller hvilken plass medianen står på.

  Er $n$ et oddetall, er det ett tall i midten. Er $n$ et partall, havner plassen midt mellom to tall. Da tar du gjennomsnittet av de to.

  Eksempel: 12, 3, 8, 5 og 10. Sortert: 3, 5, 8, 10, 12. Plassen er $\frac{5 + 1}{2} = 3$, så medianen er 8.

  Eksempel: 2, 4, 7, 9, 11 og 15. Plassen er $\frac{6 + 1}{2} = 3{,}5$, altså mellom tall nummer 3 og 4:

  $$\text{median} = \frac{7 + 9}{2} = 8$$

  Vanlig feil: å svare med plassnummeret, 3, i stedet for tallet som står der.
- **Typetall**: $$\text{typetall} = \text{verdien som forekommer flest ganger}$$

  Typetallet er den verdien som kommer flest ganger i datasettet. Et datasett kan ha flere typetall hvis flere verdier kommer like mange ganger. Kommer alle verdiene bare én gang, er det ikke noe typetall.

  Bruk typetallet når du vil vite hva som er vanligst. En skobutikk vil for eksempel vite hvilken størrelse de bør ha flest av.

  Eksempel: Sju elever har skostørrelsene 38, 39, 39, 40, 41, 39 og 42. Størrelse 39 kommer tre ganger, oftere enn noen annen.

  $$\text{typetall} = 39$$

  Vanlig feil: å svare med hvor mange ganger verdien kommer, altså 3. Typetallet er selve verdien, 39.
- **Gjennomsnitt fra en frekvenstabell** (verdi $x_i$ med frekvens $f_i$): $$\bar{x} = \frac{x_1 f_1 + x_2 f_2 + \dots + x_k f_k}{f_1 + f_2 + \dots + f_k}$$

  En frekvenstabell viser hver verdi $x_i$ og hvor mange ganger den forekommer, frekvensen $f_i$. I stedet for å skrive den samme verdien mange ganger, ganger du verdien med frekvensen. Summen over brøkstreken er da summen av alle observasjonene. Summen under brøkstreken er antall observasjoner.

  Eksempel: 20 elever ble spurt hvor mange søsken de har.

  | Søsken $x_i$ | Antall elever $f_i$ |
  |---|---|
  | 0 | 4 |
  | 1 | 10 |
  | 2 | 5 |
  | 3 | 1 |

  $$\bar{x} = \frac{0 \cdot 4 + 1 \cdot 10 + 2 \cdot 5 + 3 \cdot 1}{4 + 10 + 5 + 1} = \frac{23}{20} = 1{,}15$$

  Vanlig feil: å dele på antall rader i tabellen, 4. Du skal dele på antall elever, 20.

## Nøkkelpunkter
- Sorter dataene før du finner medianen.

  Medianen er tallet i midten av dataene sortert etter størrelse. Står tallene hulter til bulter, har midten ingen betydning. Da får du et tilfeldig tall.

  Slik gjør du det:

  1. Skriv tallene fra minst til størst.
  2. Tell at du har med alle tallene.
  3. Finn plassen i midten.

  Eksempel: 9, 2, 7, 4 og 5. Tallet i midten av lista er 7, men det er feil. Sortert blir det 2, 4, 5, 7, 9, og medianen er 5.

  Tips: Stryk ut det minste og det største tallet, ett par om gangen, til du står igjen med ett eller to tall i midten.
- Ekstreme verdier drar gjennomsnittet, men påvirker nesten ikke medianen. Velg medianen når noen få verdier er mye større eller mindre enn resten, for eksempel lønn eller boligpriser.

  Gjennomsnittet bruker størrelsen på alle verdiene. Én svært stor verdi drar derfor gjennomsnittet opp. Medianen ser bare på rekkefølgen. Det spiller ingen rolle hvor stor den største verdien er, bare at den er størst.

  Eksempel: Fem personer har disse månedslønnene i tusen kroner: 40, 42, 45, 48 og 400.

  $$\bar{x} = \frac{40 + 42 + 45 + 48 + 400}{5} = \frac{575}{5} = 115$$

  Medianen er 45. Fire av fem tjener under 50 000 kr, så gjennomsnittet på 115 000 kr gir et feil bilde av hva som er vanlig. Medianen på 45 000 kr beskriver det typiske bedre.

  Vanlig feil: å alltid bruke gjennomsnitt. Se på dataene først. Er det noen få ekstreme verdier, velger du medianen.
- Typetall er det eneste sentralmålet som kan brukes på kategorier, som favorittfarge eller transportmiddel.

  Kategorier er svar som ikke er tall, for eksempel farger eller transportmidler. Du kan ikke legge sammen «buss» og «sykkel», så det finnes ikke noe gjennomsnitt. Du kan heller ikke sortere farger fra minst til størst, så det finnes ikke noen median. Men du kan telle hvor mange som svarte hva. Derfor fungerer typetallet.

  Eksempel: 30 elever svarte på hvordan de kommer seg til skolen: gå 12, sykkel 9, buss 5 og bil 4.

  $$\text{typetall} = \text{gå}$$

  Det er det vanligste svaret.

  Vanlig feil: å regne gjennomsnittet av antallene, $\frac{12 + 9 + 5 + 4}{4}$. Det svarer ikke på hva som er typisk.
- Begrunn alltid valget av sentralmål ut fra dataene. Det spørres det ofte etter.

  De tre sentralmålene passer til ulike data. Du må forklare hvorfor du valgte det du valgte, med utgangspunkt i dataene du har.

  Slik velger du:

  1. Er dataene kategorier? Bruk typetall.
  2. Er det noen få verdier som er mye større eller mindre enn resten? Bruk median.
  3. Ligger verdiene jevnt fordelt? Bruk gjennomsnitt, fordi det tar med alle verdiene.

  Skriv valget i en hel setning med en begrunnelse.

  Eksempel: Fem boliger i en gate er solgt for 3,1, 3,4, 3,6, 3,8 og 12 millioner kroner. Gjennomsnittet er 5,18 millioner, og medianen er 3,6 millioner.

  Begrunnelse: «Jeg velger medianen, 3,6 millioner, fordi én bolig er mye dyrere enn de andre og trekker gjennomsnittet opp.»
- Summen av alle observasjonene er gjennomsnittet ganget med antallet. Det er nyttig når en verdi mangler.

  Gjennomsnittet er summen delt på antallet. Ganger du begge sider med antallet, får du summen tilbake:

  $$\text{summen av alle observasjonene} = \bar{x} \cdot \text{antall}$$

  Det er nyttig når du kjenner gjennomsnittet, men mangler én av verdiene.

  Slik gjør du det:

  1. Finn summen: gjennomsnitt ganger antall.
  2. Legg sammen verdiene du kjenner.
  3. Trekk fra. Det som mangler, er den ukjente verdien.

  Eksempel: Fire venner har i gjennomsnitt 35 kr. Tre av dem har 20, 40 og 30 kr. Summen er $4 \cdot 35 = 140$ kr. De tre har til sammen 90 kr. Den fjerde har

  $$140 - 90 = 50 \text{ kr}$$

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Gjennomsnitt, median og typetall
- nivå: lett
- regel: gjennomsnitt, median, typetall

#### a)
Åtte elever ble spurt hvor mange timer de sov natt til mandag: 4, 7, 7, 3, 9, 7, 5 og 6. Finn gjennomsnitt, median og typetall.

##### Hint
Sorter tallene først. Med åtte tall er medianen gjennomsnittet av tall nummer 4 og 5.

##### Løsning
$$\bar{x} = \frac{4 + 7 + 7 + 3 + 9 + 7 + 5 + 6}{8} = \frac{48}{8} = 6$$
Sortert: 3, 4, 5, 6, 7, 7, 7, 9. Medianen er $\frac{6 + 7}{2} = 6{,}5$. Typetallet er 7.

##### Svar
[gjennomsnitt] tall: 6
[median] tall: 6,5
[typetall] tall: 7

### oving-2: Den manglende karakteren
- nivå: middels
- regel: gjennomsnitt

#### a)
Jonas hadde gjennomsnitt 4,2 etter fem prøver. Etter den sjette prøven er gjennomsnittet 4,5. Hvilken karakter fikk han på den sjette prøven?

##### Hint
Regn ut summen av karakterene før og etter den sjette prøven.

##### Løsning
$$\text{sum etter 5 prøver} = 5 \cdot 4{,}2 = 21, \qquad \text{sum etter 6 prøver} = 6 \cdot 4{,}5 = 27$$
Den sjette karakteren er $27 - 21 = 6$.

##### Svar
tall: 6

## Flervalg
### flervalg-1
- regel: gjennomsnitt

Seks elever leste 3, 0, 5, 2, 0 og 4 bøker i sommer. Hva er gjennomsnittet?

- [x] 2,33
  Riktig. $\bar{x} = \frac{3 + 0 + 5 + 2 + 0 + 4}{6} = \frac{14}{6} \approx 2{,}33$.
- [ ] 3,5
  Du har delt på 4 og glemt elevene som leste 0 bøker. De er også observasjoner.
- [ ] 2,5
  Det er medianen. Sortert er dataene 0, 0, 2, 3, 4, 5, og $\frac{2 + 3}{2} = 2{,}5$.
- [ ] 14
  14 er summen. Del på antall observasjoner, 6.

### flervalg-2
- regel: median

Hva er medianen til 7, 3, 9, 4 og 8?

- [x] 7
  Riktig. Sortert: 3, 4, 7, 8, 9. Plass nummer $\frac{5 + 1}{2} = 3$ er 7.
- [ ] 3
  3 er plassnummeret. Medianen er tallet som står på plass 3 i den sorterte lista.
- [ ] 9
  9 står i midten av lista slik den er gitt. Sorter dataene først.
- [ ] 6,2
  Det er gjennomsnittet, $\frac{31}{5}$. Medianen er den midterste verdien.

### flervalg-3
- regel: median

Hva er medianen til 2, 8, 4, 6, 10 og 12?

- [x] 7
  Riktig. Sortert: 2, 4, 6, 8, 10, 12. De to midterste er 6 og 8, og $\frac{6 + 8}{2} = 7$.
- [ ] 3,5
  3,5 er plassnummeret, $\frac{6 + 1}{2}$. Medianen er gjennomsnittet av tall nummer 3 og 4 i den sorterte lista.
- [ ] 5
  Du har brukt de to midterste i lista slik den er gitt, 4 og 6. Sorter dataene først.
- [ ] 6
  Med et partall observasjoner er det to tall i midten. Ta gjennomsnittet av 6 og 8.

### flervalg-4
- regel: typetall

Sju elever har skostørrelsene 37, 38, 38, 40, 38, 41 og 37. Hva er typetallet?

- [x] 38
  Riktig. Størrelse 38 kommer tre ganger, oftere enn noen annen.
- [ ] 3
  3 er hvor mange ganger 38 kommer. Typetallet er selve verdien, 38.
- [ ] 38,4
  Det er gjennomsnittet, $\frac{269}{7}$. Typetallet er verdien som kommer flest ganger.
- [ ] 41
  41 er den største verdien. Typetallet er verdien som kommer flest ganger.

### flervalg-5
- regel: gjennomsnitt-fra-en-frekvenstabell

Tabellen viser hvor mange mål et lag scoret i 20 kamper. Hva er gjennomsnittlig antall mål per kamp?

| Mål | Antall kamper |
|---|---|
| 0 | 5 |
| 1 | 7 |
| 2 | 6 |
| 3 | 2 |

- [x] 1,25
  Riktig. $\bar{x} = \frac{0 \cdot 5 + 1 \cdot 7 + 2 \cdot 6 + 3 \cdot 2}{20} = \frac{25}{20} = 1{,}25$.
- [ ] 6,25
  Du har delt på antall rader i tabellen, 4. Du skal dele på antall kamper, 20.
- [ ] 1,5
  Du har tatt gjennomsnittet av 0, 1, 2 og 3 uten å bruke frekvensene. Hver verdi må ganges med antall kamper.
- [ ] 5
  Du har tatt gjennomsnittet av frekvensene, $\frac{20}{4}$. Det sier ingenting om antall mål per kamp.

### flervalg-6
- regel: gjennomsnitt

Lina hadde gjennomsnitt 4 etter fire prøver. Etter den femte prøven er gjennomsnittet 4,2. Hvilken karakter fikk hun på den femte prøven?

- [x] 5
  Riktig. Summen var $4 \cdot 4 = 16$ og er nå $5 \cdot 4{,}2 = 21$. Den femte karakteren er $21 - 16 = 5$.
- [ ] 4,4
  Du har lagt økningen 0,2 til 4,2. Regn med summene i stedet: $21 - 16 = 5$.
- [ ] 4,1
  Du har tatt gjennomsnittet av 4 og 4,2. Regn ut summen før og etter.
- [ ] 21
  21 er summen av alle fem karakterene. Trekk fra summen av de fire første, 16.

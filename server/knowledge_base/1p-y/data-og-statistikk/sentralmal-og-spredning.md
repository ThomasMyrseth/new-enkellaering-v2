---
tittel: Sentralmål og spredning
rekkefølge: 3
---
Sentralmål beskriver hva som er typisk i et datasett. Spredningsmål beskriver hvor mye dataene varierer. I regneark finner du dem med egne funksjoner.

## Regler
- **Gjennomsnitt**: $$\bar{x} = \frac{x_1 + x_2 + \ldots + x_n}{n}$$

  Gjennomsnittet finner du ved å legge sammen alle verdiene og dele på hvor mange verdier det er. Her er $x_1, x_2, \ldots, x_n$ verdiene, og $n$ er antall verdier. Symbolet $\bar{x}$ leses «x strek» og betyr gjennomsnittet.

  Tenk deg at du fordeler totalen helt likt. Gjennomsnittet er det hver verdi ville blitt da. Bruk det når du vil vite hva som er typisk, og dataene ikke har ekstreme verdier.

  Eksempel: En frisør hadde 12, 15, 9, 14 og 10 kunder fem dager på rad.

  $$\bar{x} = \frac{12 + 15 + 9 + 14 + 10}{5} = \frac{60}{5} = 12$$

  Frisøren hadde i gjennomsnitt 12 kunder per dag.

  Vanlig feil: å dele på feil antall. Tell verdiene nøye, også de som er like.
- **Gjennomsnitt fra en frekvenstabell**: $$\bar{x} = \frac{\text{summen av verdi ganget med frekvens}}{\text{totalt antall}}$$

  I en frekvenstabell står hver verdi bare én gang, sammen med hvor mange ganger den forekommer. Det tallet kalles frekvensen. I stedet for å skrive verdien mange ganger, ganger du verdien med frekvensen. Så legger du sammen produktene og deler på totalt antall observasjoner.

  Eksempel: Et verksted telte feil på 20 biler ved EU-kontroll.

  | Antall feil | 0 | 1 | 2 | 3 |
  |---|---|---|---|---|
  | Antall biler | 5 | 8 | 4 | 3 |

  $$\bar{x} = \frac{0 \cdot 5 + 1 \cdot 8 + 2 \cdot 4 + 3 \cdot 3}{20} = \frac{25}{20} = 1{,}25$$

  Bilene hadde i gjennomsnitt 1,25 feil.

  Vanlig feil: å dele på antall kolonner (4) i stedet for antall biler (20). Del alltid på summen av frekvensene.
- **Median**: den midterste verdien når dataene er sortert. Med et partall antall verdier tar du gjennomsnittet av de to midterste: $$\text{median} = \frac{x_{\frac{n}{2}} + x_{\frac{n}{2} + 1}}{2}$$

  Medianen deler dataene i to like store halvdeler. Halvparten av verdiene er mindre enn eller lik medianen, og halvparten er større eller lik. Først sorterer du verdiene fra minst til størst. Er antallet $n$ et oddetall, er medianen verdien midt i rekka. Er $n$ et partall, er det ingen verdi i midten. Da tar du gjennomsnittet av verdi nummer $\frac{n}{2}$ og verdi nummer $\frac{n}{2} + 1$.

  Eksempel: Temperaturen i et kjølerom ble målt seks ganger: 3, 5, 4, 6, 2 og 5 grader. Sortert blir det 2, 3, 4, 5, 5, 6. Med $n = 6$ er de midterste verdi nummer 3 og 4:

  $$\text{median} = \frac{4 + 5}{2} = 4{,}5$$

  Vanlig feil: å ta den midterste verdien uten å sortere først.
- **Variasjonsbredde**: $$\text{største verdi} - \text{minste verdi}$$

  Variasjonsbredden er et spredningsmål. Den sier hvor langt det er fra den minste til den største verdien. En liten variasjonsbredde betyr at verdiene ligger tett. En stor variasjonsbredde betyr at de varierer mye.

  Eksempel: Et budfirma målte leveringstider på 25, 40, 18, 33 og 52 minutter.

  $$52 - 18 = 34$$

  Leveringstiden varierte med 34 minutter.

  Husk at variasjonsbredden bare bruker to verdier. Én uvanlig verdi kan derfor gjøre den mye større. Svaret er ett tall med enhet, ikke et intervall som «fra 18 til 52».

## Nøkkelpunkter
- Typetall er verdien som forekommer flest ganger.

  Typetallet er det vanligste svaret. Du finner det ved å telle hvor mange ganger hver verdi forekommer. Et datasett kan ha flere typetall hvis flere verdier forekommer like mange ganger. Typetall passer godt når du vil vite hva som er mest populært. Et eksempel er hvilken størrelse en butikk bør ha flest av på lager.

  Eksempel: En skobutikk solgte sko i størrelse 42, 43, 42, 44, 41, 42 og 43. Størrelse 42 forekommer tre ganger, oftere enn noen annen. Typetallet er 42.

  Vanlig feil: å svare med frekvensen (3) i stedet for verdien (42). I en frekvenstabell er typetallet verdien i kolonnen med høyest frekvens.
- Én ekstrem verdi trekker gjennomsnittet, men påvirker medianen lite. Velg medianen når det finnes uteliggere, for eksempel ved lønn eller boligpriser.

  En uteligger er en verdi som er mye større eller mye mindre enn resten. Gjennomsnittet bruker alle verdiene, så én stor verdi drar det opp. Medianen bryr seg bare om hvilken verdi som står i midten. Derfor endrer den seg lite.

  Eksempel: Et lite firma har fem ansatte. Fire tjener 450 000, 470 000, 480 000 og 500 000 kroner i året. Eieren tjener 2 000 000 kroner. Regnet i tusen kroner:

  $$\bar{x} = \frac{450 + 470 + 480 + 500 + 2000}{5} = 780$$

  Gjennomsnittet er 780 000 kroner, men ingen av de fire andre tjener så mye. Medianen er 480 000 kroner, og den beskriver en typisk ansatt mye bedre.

  Tips: begrunn alltid valget av sentralmål. Skriv for eksempel at medianen er best fordi én verdi skiller seg ut.
- Regneark: GJENNOMSNITT, MEDIAN, MODUS, STØRST og MINST.

  I regneark slipper du å regne for hånd. Skriv dataene i en kolonne, og bruk en funksjon på hele området. MODUS gir typetallet. STØRST og MINST gir største og minste verdi, så variasjonsbredden får du som differansen mellom dem.

  Eksempel: Omsetningen i en kiosk de sju dagene i en uke står i cellene B2 til B8. Da skriver du:
  - `=GJENNOMSNITT(B2:B8)` gir 4500.
  - `=MEDIAN(B2:B8)` gir 4200.
  - `=MODUS(B2:B8)` gir 3800.
  - `=STØRST(B2:B8)-MINST(B2:B8)` gir variasjonsbredden 3700.

  Vanlig feil: å velge feil celleområde, for eksempel med overskriften. Sjekk også svaret med et overslag. MODUS viser bare ett typetall, selv om det finnes flere.
- Tolk svaret i situasjonen: «En typisk dag selger butikken for omtrent 4200 kroner.»

  Et tall alene er ikke et fullstendig svar. Den som leser, vil vite hva tallet betyr i praksis. Skriv derfor en hel setning med enhet, og bruk ordene fra oppgaven.

  Slik gjør du det:
  - Si hva tallet beskriver, for eksempel omsetning per dag.
  - Ta med enheten, for eksempel kroner eller netter.
  - Rund av til et fornuftig antall sifre.

  Eksempel: Et hotell fant at gjestene i gjennomsnitt overnattet 1,87 netter. En god tolkning er: «En gjest overnatter i gjennomsnitt knapt to netter.» For en variasjonsbredde på 3700 kroner kan du skrive: «Omsetningen varierte med 3700 kroner fra den dårligste til den beste dagen.»

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Dagsomsetning i en kiosk
- nivå: middels
- regel: gjennomsnitt, median, variasjonsbredde

#### a)
En kiosk hadde denne omsetningen i kroner de sju dagene i en uke:

4200, 3800, 5100, 3800, 6900, 4500, 3200

Finn gjennomsnitt, median, typetall og variasjonsbredde.

##### Hint
Sorter tallene først for å finne medianen.

##### Løsning
$$\bar{x} = \frac{31\,500}{7} = 4500$$
Sortert: 3200, 3800, 3800, 4200, 4500, 5100, 6900. Medianen er 4200, typetallet er 3800, og variasjonsbredden er $6900 - 3200 = 3700$ kroner.

##### Svar
[gjennomsnitt] tall: 4500
[median] tall: 4200
[typetall] tall: 3800
[variasjonsbredde] tall: 3700

### oving-4: Overnattinger på et hotell
- nivå: vanskelig
- regel: gjennomsnitt-fra-en-frekvenstabell, median

#### a)
Et hotell registrerte hvor mange netter hver gjest overnattet en måned.

| Antall netter | 1 | 2 | 3 | 5 |
|---|---|---|---|---|
| Antall gjester | 120 | 85 | 40 | 15 |

Finn gjennomsnittlig antall netter per gjest og medianen.

##### Hint
Gang antall netter med antall gjester i hver kolonne og legg sammen. Medianen er verdien til gjest nummer 130 og 131 i sortert rekkefølge.

##### Løsning
Antall gjester: $120 + 85 + 40 + 15 = 260$.
$$\bar{x} = \frac{1 \cdot 120 + 2 \cdot 85 + 3 \cdot 40 + 5 \cdot 15}{260} = \frac{485}{260} \approx 1{,}87$$
De 120 første gjestene har 1 natt, og gjest 121 til 205 har 2 netter. Gjest 130 og 131 har begge 2 netter, så medianen er 2.

##### Svar
[gjennomsnitt] tall: 1,87 ± 0,01
[median] tall: 2

#### b)
Hvor stor andel av gjestene overnattet bare én natt?

##### Hint
Del antall gjester med én natt på totalt antall gjester.

##### Løsning
$$\frac{120}{260} \approx 0{,}462$$
Omtrent 46 % av gjestene overnattet én natt.

## Flervalg
### flervalg-1
- regel: gjennomsnitt

En verkstedlærling skiftet 8, 12, 10, 14 og 6 dekk fem dager på rad. Hvor mange dekk skiftet han i gjennomsnitt per dag?

- [x] 10
  Riktig. $\frac{8 + 12 + 10 + 14 + 6}{5} = \frac{50}{5} = 10$.
- [ ] 12,5
  Du har delt på 4. Det er 5 verdier, så du deler på 5.
- [ ] 50
  Det er summen. Gjennomsnittet er summen delt på antall verdier.
- [ ] 8
  Det er variasjonsbredden, $14 - 6$. Gjennomsnittet er summen delt på antall verdier.

### flervalg-2
- regel: gjennomsnitt

En frisør hadde 5, 7, 7, 9, 7 og 13 kunder seks dager på rad. Hva er gjennomsnittet?

- [x] 8
  Riktig. $\frac{5 + 7 + 7 + 9 + 7 + 13}{6} = \frac{48}{6} = 8$.
- [ ] 8,5
  Du har tatt med 7 bare én gang. Alle verdiene skal med, også de like: summen er 48, og det er 6 verdier.
- [ ] 9,6
  Du har delt på 5. Det er 6 verdier, så $\frac{48}{6} = 8$.
- [ ] 7
  7 er typetallet og medianen. Gjennomsnittet er summen delt på antall verdier.

### flervalg-3
- regel: gjennomsnitt-fra-en-frekvenstabell

Et verksted telte feil på 20 biler ved EU-kontroll. 4 biler hadde 0 feil, 6 hadde 1 feil, 7 hadde 2 feil og 3 hadde 3 feil. Hvor mange feil hadde bilene i gjennomsnitt?

- [x] 1,45
  Riktig. $\frac{0 \cdot 4 + 1 \cdot 6 + 2 \cdot 7 + 3 \cdot 3}{20} = \frac{29}{20} = 1{,}45$.
- [ ] 7,25
  Du har delt på antall kolonner, 4. Del på summen av frekvensene, altså 20 biler.
- [ ] 1,5
  Du har tatt gjennomsnittet av verdiene 0, 1, 2 og 3 uten frekvensene. Gang hver verdi med antall biler først.
- [ ] 5
  Du har tatt gjennomsnittet av frekvensene, $\frac{20}{4}$. Gang hver verdi med frekvensen, legg sammen og del på 20.

### flervalg-4
- regel: median

Leveringstidene for fem pakker var 14, 9, 21, 11 og 17 minutter. Hva er medianen?

- [x] 14 minutter
  Riktig. Sortert: 9, 11, 14, 17, 21. Den midterste verdien er 14.
- [ ] 21 minutter
  Du har tatt den midterste verdien uten å sortere først. Sorter fra minst til størst.
- [ ] 14,4 minutter
  Det er gjennomsnittet, $\frac{72}{5}$. Medianen er den midterste verdien i sortert rekkefølge.
- [ ] 12 minutter
  Det er variasjonsbredden, $21 - 9$. Medianen er den midterste verdien.

### flervalg-5
- regel: median

Temperaturen i et kjølerom ble målt seks ganger: 3, 8, 5, 10, 6 og 4 grader. Hva er medianen?

- [x] 5,5 grader
  Riktig. Sortert: 3, 4, 5, 6, 8, 10. Med $n = 6$ er de midterste verdi nummer 3 og 4: $\frac{5 + 6}{2} = 5{,}5$.
- [ ] 7,5 grader
  Du har tatt de to midterste uten å sortere, $\frac{5 + 10}{2}$. Sorter først.
- [ ] 6 grader
  Det er gjennomsnittet, $\frac{36}{6}$. Medianen er gjennomsnittet av de to midterste verdiene i sortert rekkefølge.
- [ ] 5 grader
  Du har tatt bare den ene av de to midterste verdiene. Med et partall antall verdier tar du gjennomsnittet av begge, 5 og 6.

### flervalg-6
- regel: variasjonsbredde

Et budfirma målte leveringstider på 35, 22, 48, 30 og 15 minutter. Hva er variasjonsbredden?

- [x] 33 minutter
  Riktig. $48 - 15 = 33$ minutter.
- [ ] 63 minutter
  Du har lagt sammen største og minste verdi. Variasjonsbredden er største minus minste.
- [ ] 20 minutter
  Du har brukt den første verdien, 35, som største verdi. Finn den største og den minste verdien først: 48 og 15.
- [ ] 30 minutter
  Det er medianen. Variasjonsbredden er største verdi minus minste verdi.

### flervalg-7
- regel: median, gjennomsnitt

Fem ansatte i en liten bedrift tjener 400 000, 420 000, 430 000, 450 000 og 1 800 000 kroner i året. Hvilket tall beskriver best hva en typisk ansatt tjener?

- [x] Medianen, 430 000 kroner
  Riktig. Den ene høye lønnen trekker gjennomsnittet opp, men påvirker medianen lite. Fire av fem tjener mellom 400 000 og 450 000 kroner.
- [ ] Gjennomsnittet, 700 000 kroner
  Gjennomsnittet er $\frac{3\,500\,000}{5} = 700\,000$, men det trekkes opp av én ekstrem verdi. Fire av fem tjener mye mindre. Bruk medianen når det finnes uteliggere.
- [ ] Variasjonsbredden, 1 400 000 kroner
  Variasjonsbredden er et spredningsmål. Den sier hvor mye lønningene varierer, ikke hva som er typisk.
- [ ] Den største lønnen, 1 800 000 kroner
  Bare én ansatt tjener så mye. En typisk lønn ligger midt i dataene, og medianen er 430 000 kroner.

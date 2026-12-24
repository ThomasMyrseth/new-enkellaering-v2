---
tittel: Omvendt proporsjonale størrelser
rekkefølge: 2
---
To størrelser $x$ og $y$ er omvendt proporsjonale når produktet $x \cdot y$ alltid er det samme tallet $k$. Når den ene dobles, halveres den andre.

## Regler
- **Omvendt proporsjonale størrelser** (produktet er konstant): $$x \cdot y = k \quad\Leftrightarrow\quad y = \frac{k}{x}$$

  To størrelser er omvendt proporsjonale når produktet av dem alltid er det samme. Øker den ene, minker den andre så mye at produktet holder seg fast. Dobles $x$, halveres $y$. Tredobles $x$, blir $y$ en tredel så stor.

  Du finner $k$ ved å gange $x$ og $y$ for et kjent par. Så finner du $y$ for andre verdier med $y = \frac{k}{x}$.

  Eksempel: En kjøretur tar 3 timer når farten er 80 km/h. Strekningen er fast, så fart ganger tid er konstant.

  $$k = 80 \cdot 3 = 240 \qquad \text{tid} = \frac{240}{\text{fart}}$$

  Med farten 60 km/h tar turen $\frac{240}{60} = 4$ timer.

  Vanlig feil: å regne som om størrelsene var proporsjonale, slik at lavere fart gir kortere tid. Spør deg selv om den ene skal bli større eller mindre når den andre øker.
- **Graf** (omvendt proporsjonale størrelser, $x > 0$): $$y = \frac{k}{x} \text{ er en hyperbel som aldri treffer aksene}$$

  Grafen til $y = \frac{k}{x}$ er en krum kurve som kalles en hyperbel. Den synker raskt når $x$ er lite, og flater så ut. Den treffer aldri $x$-aksen, fordi $\frac{k}{x}$ aldri blir 0. Den treffer heller aldri $y$-aksen, fordi du ikke kan dele på $x = 0$.

  Tenk på en hytteleie som deles. Jo flere som deler, jo mindre betaler hver, men prisen blir aldri null. Og null personer kan ikke dele leien.

  Eksempel: Grafen til $y = \frac{12}{x}$ går gjennom $(1, 12)$, $(2, 6)$, $(3, 4)$, $(4, 3)$ og $(6, 2)$. Fra $x = 1$ til $x = 2$ faller den 6. Fra $x = 4$ til $x = 6$ faller den bare 1.

  Vanlig feil: å tegne rette streker mellom punktene eller la grafen treffe aksene.

## Nøkkelpunkter
- Test en tabell: regn ut $x \cdot y$ for alle par. Er produktet likt, er størrelsene omvendt proporsjonale.

  Regn ut $x \cdot y$ for hvert par i tabellen. Er produktet det samme hver gang, er størrelsene omvendt proporsjonale. Da er $k$ dette produktet, og sammenhengen er $y = \frac{k}{x}$.

  Slik gjør du det: Gang $x$ og $y$ for alle parene, og sammenlign. Er produktet ikke fast, regner du også ut $\frac{y}{x}$. Da kan det være proporsjonalitet i stedet, eller ingen av delene.

  Eksempel: Parene er $(3, 20)$, $(6, 10)$ og $(10, 6)$.

  $$3 \cdot 20 = 60 \qquad 6 \cdot 10 = 60 \qquad 10 \cdot 6 = 60$$

  Produktet er fast, så $y = \frac{60}{x}$.

  Vanlig feil: å tro at alle tabeller der $y$ synker, viser omvendt proporsjonalitet. Parene $(1, 10)$, $(2, 8)$ og $(3, 6)$ synker, men produktene er 10, 16 og 18.
- Typiske eksempler: en fast leie delt på antall personer, fart og tid på en fast strekning, og antall arbeidere og tid for en fast jobb.

  Alle eksemplene har én ting felles: noe er fast. Leien, strekningen eller jobben er like stor uansett. Det faste tallet er $k$, og de to størrelsene deler det mellom seg.

  $$\text{pris per person} = \frac{\text{leie}}{\text{antall personer}} \qquad \text{tid} = \frac{\text{strekning}}{\text{fart}}$$

  For en fast jobb er antall arbeidere ganger antall dager lik et fast antall dagsverk.

  Eksempel: 4 personer maler et hus på 6 dager. Jobben er $4 \cdot 6 = 24$ dagsverk. Med 3 personer tar det $\frac{24}{3} = 8$ dager.

  Vanlig feil: å glemme forutsetningen. Med arbeidere må alle jobbe like fort, og de må ikke gå i veien for hverandre. Ellers stemmer modellen dårlig.
- Tegn grafen ved å regne ut flere punkter og trekke en jevn kurve, ikke rette streker mellom punktene.

  Grafen til $y = \frac{k}{x}$ er krum. Mellom to punkter i tabellen ligger kurven under en rett strek mellom dem. Trekker du rette streker, blir grafen feil, og verdier du leser av mellom punktene, blir for store.

  Slik gjør du det: Lag en tabell med mange verdier, gjerne tett der grafen er bratt. Merk punktene. Trekk en jevn kurve gjennom dem. I GeoGebra kan du skrive inn funksjonen direkte og la programmet tegne.

  Eksempel: For $y = \frac{12}{x}$ har du punktene $(2, 6)$ og $(4, 3)$. En rett strek mellom dem gir $y = 4{,}5$ ved $x = 3$. Den riktige verdien er $\frac{12}{3} = 4$.

  Vanlig feil: å starte grafen i $x = 0$. Start ved den minste verdien som gir mening, for eksempel 1 person eller 1 treningsøkt.
- «Når lønner det seg?» Tegn den vannrette linja for den andre prisen og finn skjæringspunktet med hyperbelen.

  Spørsmålet sammenligner to priser. Den ene er en fast pris per gang, for eksempel en enkeltbillett. Den er lik uansett antall ganger, så grafen er en vannrett linje. Den andre er en fast sum delt på antall ganger. Grafen er en hyperbel. Der grafene skjærer hverandre, koster begge like mye.

  Slik gjør du det: Tegn hyperbelen $y = \frac{k}{x}$ og linja $y = c$ i samme koordinatsystem. Finn skjæringspunktet grafisk eller ved regning, for $\frac{k}{x} = c$ gir $x = \frac{k}{c}$. Til høyre for skjæringspunktet ligger hyperbelen under linja. Der lønner den faste summen seg.

  Eksempel: Et sesongkort i alpinbakken koster 3600 kroner, og et dagskort koster 450 kroner.

  $$\frac{3600}{x} = 450 \quad\Rightarrow\quad x = \frac{3600}{450} = 8$$

  Ved 8 dager koster det det samme. Står du på ski 9 dager eller mer, lønner sesongkortet seg.

  Vanlig feil: å svare med skjæringspunktet når oppgaven spør når det lønner seg. Ved nøyaktig 8 dager er prisene like. Det lønner seg først fra 9 dager.
- Se figuren [Omvendt proporsjonalitet](kb:1p/proporsjonalitet/figur/omvendt-proporsjonalitet): rektangelet har fast areal, så bredde og høyde er omvendt proporsjonale.

  Figuren viser et rektangel med arealet 24. Bredden er $x$ og høyden er $y$, så $x \cdot y = 24$. Når du drar i glidebryteren, endres bredden. Høyden endrer seg slik at arealet blir det samme. Til høyre flytter et punkt seg langs grafen til $y = \frac{24}{x}$.

  Prøv selv: Sett bredden til 4. Da er høyden $\frac{24}{4} = 6$. Sett bredden til 8. Da halveres høyden til 3. Dobling av den ene gir halvering av den andre.

  Legg merke til formen. Med bredde 2 er rektangelet høyt og smalt, med høyde 12. Med bredde 12 er det lavt og bredt, med høyde 2. Derfor nærmer grafen seg aksene uten å treffe dem.

  Det faste arealet spiller samme rolle som en fast leie eller en fast strekning i andre oppgaver.

## Eksamensoppgaver
### eksamen-2: Månedskort på treningssenteret
- eksamen: 1P høst 2025
- dato: 2025-11-28
- del: 1
- oppgave: 6
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_H25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1P_2025_H%C3%B8st_LK20_L%C3%98SNING
- regel: omvendt-proporsjonale-storrelser, graf

#### a)
Et månedskort på et treningssenter koster 600 kroner. Med kortet kan du trene så mange ganger du vil den måneden.

Lag en tabell som viser prisen per treningsøkt når kortet brukes 5, 10, 15 og 20 ganger.

##### Hint
Del prisen for kortet på antall økter.

##### Løsning
| Antall økter | 5 | 10 | 15 | 20 |
|---|---|---|---|---|
| Pris per økt (kr) | 120 | 60 | 40 | 30 |

$$\frac{600}{5} = 120 \qquad \frac{600}{10} = 60 \qquad \frac{600}{15} = 40 \qquad \frac{600}{20} = 30$$

##### Svar
[5 økter] tall: 120
[10 økter] tall: 60
[15 økter] tall: 40
[20 økter] tall: 30

#### b)
Tegn en graf som viser sammenhengen mellom antall økter og prisen per økt.

##### Hint
Sammenhengen er $y = \frac{600}{x}$. Bruk punktene fra tabellen og noen flere.

##### Løsning
Grafen til $y = \frac{600}{x}$ går gjennom $(5, 120)$, $(10, 60)$, $(15, 40)$ og $(20, 30)$. Den synker raskt i starten og flater ut. Trekk en jevn kurve, ikke rette streker mellom punktene.

#### c)
En enkeltbillett koster 75 kroner. Vis grafisk hvor mange ganger du må trene for at det skal lønne seg å kjøpe månedskort.

##### Hint
Tegn linja $y = 75$ i samme koordinatsystem og finn skjæringspunktet.

##### Løsning
Linja $y = 75$ skjærer grafen der
$$\frac{600}{x} = 75 \quad\Rightarrow\quad x = \frac{600}{75} = 8$$
Ved 8 økter koster det det samme. Trener du 9 ganger eller mer, ligger grafen under 75, og månedskortet lønner seg.

##### Svar
tall: 9

### eksamen-3: Hvilken sammenheng er det?
- eksamen: 1P høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1P/eks/LK20/1P_H24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1P_2024_h%C3%B8st_LK20_L%C3%98SNING
- regel: omvendt-proporsjonale-storrelser

#### a)
Avgjør om størrelsene er proporsjonale, omvendt proporsjonale eller verken proporsjonale eller omvendt proporsjonale. Begrunn svarene.

- A: Det koster 3000 kroner å leie en hytte for en helg. Antall personer som deler leien, og prisen per person.
- B: En taxi koster 60 kroner i startpris og 15 kroner per kilometer. Antall kilometer og den totale prisen.
- C: Bensin koster en fast pris per liter. Antall liter du fyller, og prisen du betaler.

##### Hint
Se etter om produktet er fast (omvendt proporsjonale), om forholdet er fast (proporsjonale), eller om det finnes et fast tillegg (verken eller).

##### Løsning
- A: Omvendt proporsjonale. Antall personer ganger pris per person er alltid 3000.
- B: Verken eller. Prisen er $60 + 15x$. Startprisen gjør at forholdet mellom pris og kilometer ikke er fast, og 0 km koster 60 kroner.
- C: Proporsjonale. Prisen er literprisen ganget med antall liter, og 0 liter koster 0 kroner.

## Øvingsoppgaver
### oving-2: Flere arbeidere
- nivå: middels
- regel: omvendt-proporsjonale-storrelser

#### a)
12 arbeidere bruker 10 dager på en jobb. Hvor mange dager bruker 15 arbeidere på den samme jobben, når alle arbeider like fort?

##### Hint
Antall arbeidere ganger antall dager er fast.

##### Løsning
$$k = 12 \cdot 10 = 120 \qquad \frac{120}{15} = 8$$
15 arbeidere bruker 8 dager.

##### Svar
tall: 8

### oving-3: Finn sammenhengen i en tabell
- nivå: vanskelig
- regel: omvendt-proporsjonale-storrelser

#### a)
Tabellen viser sammenhørende verdier av $x$ og $y$.

| $x$ | 2 | 4 | 5 | 8 |
|---|---|---|---|---|
| $y$ | 20 | 10 | 8 | 5 |

Avgjør hva slags sammenheng dette er, og finn et uttrykk for $y$.

##### Hint
Regn ut både $\frac{y}{x}$ og $x \cdot y$ for hvert par.

##### Løsning
$$2 \cdot 20 = 4 \cdot 10 = 5 \cdot 8 = 8 \cdot 5 = 40$$
Produktet er fast, så $x$ og $y$ er omvendt proporsjonale:
$$y = \frac{40}{x}$$

##### Svar
uttrykk: 40/x

#### b)
Finn $y$ når $x = 16$, og finn $x$ når $y = 16$.

##### Hint
Sett inn i uttrykket fra a). Husk at $x \cdot y = 40$.

##### Løsning
$$y = \frac{40}{16} = 2{,}5 \qquad x = \frac{40}{16} = 2{,}5$$

##### Svar
[y] tall: 2,5
[x] tall: 2,5

## Flervalg
### flervalg-1
- regel: omvendt-proporsjonale-storrelser

Fire venner deler leien av en hytte og betaler 600 kroner hver. Hva betaler hver person hvis de er seks venner som deler den samme leien?

- [x] 400 kroner
  Riktig. Leien er $4 \cdot 600 = 2400$ kroner, og $\frac{2400}{6} = 400$.
- [ ] 900 kroner
  Du har regnet som om størrelsene var proporsjonale. Flere personer gir lavere pris per person.
- [ ] 2400 kroner
  Det er hele leien. Den skal deles på seks personer.
- [ ] 3600 kroner
  Du har ganget 600 med 6. Produktet $4 \cdot 600 = 2400$ er fast, så del 2400 på 6.

### flervalg-2
- regel: omvendt-proporsjonale-storrelser

En biltur tar 3 timer med farten 80 km/h. Hvor lang tid tar den samme turen med farten 60 km/h?

- [x] 4 timer
  Riktig. Strekningen er $80 \cdot 3 = 240$ km, og $\frac{240}{60} = 4$.
- [ ] $2{,}25$ timer
  Du har regnet som om tid og fart var proporsjonale. Lavere fart gir lengre tid, ikke kortere.
- [ ] 240 timer
  240 er strekningen i km. Tiden er strekningen delt på farten.
- [ ] Omtrent $1{,}33$ timer
  Du har bare delt fartene på hverandre, $\frac{80}{60}$. Finn strekningen først, og del den på den nye farten.

### flervalg-3
- regel: omvendt-proporsjonale-storrelser

Hvilken tabell viser omvendt proporsjonale størrelser $x$ og $y$?

- [x] $(1, 12)$, $(2, 6)$, $(3, 4)$
  Riktig. $x \cdot y = 12$ for alle parene, så $y = \frac{12}{x}$.
- [ ] $(1, 10)$, $(2, 8)$, $(3, 6)$
  $y$ synker, men produktene er 10, 16 og 18. Produktet må være likt for alle parene.
- [ ] $(1, 4)$, $(2, 8)$, $(3, 12)$
  Her er forholdet $\frac{y}{x} = 4$ fast. Da er størrelsene proporsjonale, ikke omvendt proporsjonale.
- [ ] $(1, 12)$, $(2, 7)$, $(3, 2)$
  $y$ synker med 5 for hver gang $x$ øker med 1. Det er en lineær sammenheng, og produktene er 12, 14 og 6.

### flervalg-4
- regel: graf

Hvordan ser grafen til $y = \frac{240}{x}$ ut for $x > 0$?

- [x] En hyperbel som synker og aldri treffer aksene
  Riktig. $y$ blir mindre når $x$ øker, men aldri 0. Og $x = 0$ er ikke tillatt.
- [ ] En rett linje gjennom origo
  Det er grafen til proporsjonale størrelser, $y = kx$.
- [ ] En rett, synkende linje som treffer $x$-aksen i $x = 240$
  Grafen er ikke rett, og $\frac{240}{x}$ blir aldri 0. Regn ut flere punkter og trekk en jevn kurve.
- [ ] En kurve som starter i punktet $(0, 240)$
  Du kan ikke dele på 0, så grafen har ikke noe punkt der $x = 0$. Den treffer ikke $y$-aksen.

### flervalg-5
- regel: omvendt-proporsjonale-storrelser

6 malere bruker 8 dager på å male et hus. Hvor mange dager bruker 4 malere, når alle arbeider like fort?

- [x] 12 dager
  Riktig. $k = 6 \cdot 8 = 48$ maler-dager, og $\frac{48}{4} = 12$.
- [ ] Omtrent $5{,}3$ dager
  Du har regnet som om størrelsene var proporsjonale. Færre malere gir lengre tid.
- [ ] 6 dager
  Du har trukket fra 2 dager fordi det er 2 færre malere. Produktet $6 \cdot 8$ er fast.
- [ ] 48 dager
  48 er antall maler-dager. Del på antall malere for å få antall dager.

### flervalg-6
- regel: omvendt-proporsjonale-storrelser, graf

Et månedskort på svømmehallen koster 450 kroner, og en enkeltbillett koster 50 kroner. Hvor mange ganger må du svømme for at månedskortet skal lønne seg?

- [x] 10 ganger eller mer
  Riktig. $\frac{450}{x} = 50$ gir $x = 9$. Ved 9 ganger koster det det samme, så kortet lønner seg fra 10 ganger.
- [ ] 9 ganger eller mer
  Ved 9 ganger koster det like mye, 450 kroner. Det lønner seg først når prisen per gang er under 50 kroner.
- [ ] 22 500 ganger eller mer
  Du har ganget 450 med 50. Sett $\frac{450}{x} = 50$, og løs for $x$.
- [ ] 1 gang eller mer
  Én tur koster 450 kroner med månedskort og 50 kroner med enkeltbillett. Kortet lønner seg først når det brukes mange ganger.

---
tittel: Todimensjonale figurer
rekkefølge: 1
---
Areal og omkrets av trekanter, firkanter og sirkler, og vinkelsummen i mangekanter. Sammensatte figurer deles opp i enkle figurer.

## Regler
- **Rektangel** (lengde $l$, bredde $b$): $$A = l \cdot b, \qquad O = 2l + 2b$$

  Arealet $A$ forteller hvor mange ruter på $1 \cdot 1$ som får plass inne i figuren. I et rektangel får du $b$ rader med $l$ ruter i hver, altså $l \cdot b$ ruter. Omkretsen $O$ er hvor langt det er rundt hele kanten. Du går to lengder og to bredder, derfor $2l + 2b$.

  Bruk arealet når du skal dekke en flate, for eksempel med fliser eller maling. Bruk omkretsen når du skal gå rundt kanten, for eksempel med gjerde eller list.

  Eksempel: Et rom er 5 m langt og 4 m bredt.

  $$A = 5 \cdot 4 = 20 \text{ m}^2, \qquad O = 2 \cdot 5 + 2 \cdot 4 = 18 \text{ m}$$

  Vanlig feil: å regne $l + b = 9$ m som omkrets. Det er bare halve veien rundt.
- **Trekant** (grunnlinje $g$, høyde $h$): $$A = \frac{g \cdot h}{2}$$

  $g$ er grunnlinjen, altså siden trekanten står på. $h$ er høyden, den rette avstanden fra grunnlinjen opp til hjørnet på toppen.

  Tenk deg et rektangel med samme grunnlinje og samme høyde som trekanten. Trekanten fyller nøyaktig halve rektangelet. Derfor ganger du grunnlinjen med høyden og deler på 2.

  Eksempel: En trekant har grunnlinje 8 cm og høyde 5 cm.

  $$A = \frac{8 \cdot 5}{2} = \frac{40}{2} = 20 \text{ cm}^2$$

  Vanlig feil: å glemme å dele på 2. Da får du arealet av hele rektangelet, 40 cm², som er dobbelt så mye som svaret.
- **Parallellogram**: $$A = g \cdot h$$

  Et parallellogram er en firkant der de motstående sidene er parallelle. $g$ er grunnlinjen, og $h$ er høyden: den rette avstanden mellom grunnlinjen og siden rett overfor.

  Hvorfor stemmer formelen? Klipp av en trekant på den ene skrå siden og flytt den over til den andre siden. Da får du et rektangel med lengde $g$ og bredde $h$. Arealet er det samme, altså $g \cdot h$.

  Eksempel: Et parallellogram har grunnlinje 7 cm, skrå sider på 5 cm og høyde 4 cm.

  $$A = 7 \cdot 4 = 28 \text{ cm}^2$$

  Vanlig feil: å gange med den skrå siden, $7 \cdot 5 = 35$ cm². Den skrå siden er lengre enn høyden og gir for stort svar.
- **Trapes** (parallelle sider $a$ og $b$): $$A = \frac{(a + b) \cdot h}{2}$$

  Et trapes er en firkant med to parallelle sider, $a$ og $b$. Høyden $h$ er den rette avstanden mellom de to parallelle sidene.

  Du kan tenke på det slik: $\frac{a + b}{2}$ er gjennomsnittet av de to parallelle sidene. Trapeset har samme areal som et rektangel med denne bredden og høyden $h$. En annen måte å se det på: Legg to like trapeser sammen, det ene opp ned. Da får du et parallellogram med grunnlinje $a + b$ og høyde $h$. Trapeset er halvparten av det.

  Eksempel: De parallelle sidene er 6 cm og 10 cm, og høyden er 4 cm.

  $$A = \frac{(6 + 10) \cdot 4}{2} = \frac{16 \cdot 4}{2} = 32 \text{ cm}^2$$

  Vanlig feil: å glemme parentesen og regne $6 + 10 \cdot 4$ først. Legg alltid sammen $a + b$ før du ganger med høyden.
- **Sirkel** (radius $r$): $$A = \pi r^2, \qquad O = 2\pi r$$

  $r$ er radius, avstanden fra sentrum ut til kanten. Tallet $\pi \approx 3{,}14$ er hvor mange ganger omkretsen er større enn diameteren, for alle sirkler. Diameteren er $2r$, så omkretsen blir $O = \pi \cdot 2r = 2\pi r$.

  For arealet kan du tenke deg at du skjærer sirkelen i mange tynne pizzabiter. Legg dem annenhver vei ved siden av hverandre. Da blir det nesten et rektangel med høyde $r$ og lengde lik halve omkretsen, $\pi r$. Arealet blir $\pi r \cdot r = \pi r^2$.

  Eksempel: En sirkel har radius 5 cm.

  $$A = \pi \cdot 5^2 = 25\pi \approx 78{,}5 \text{ cm}^2, \qquad O = 2\pi \cdot 5 = 10\pi \approx 31{,}4 \text{ cm}$$

  Vanlig feil: å kvadrere hele $\pi r$. Det er bare $r$ som skal opphøyes i andre: regn $r^2$ først, og gang så med $\pi$.
- **Vinkelsum i en mangekant** ($n$ hjørner): $$S = (n - 2) \cdot 180^\circ$$

  $S$ er summen av alle vinklene inne i en mangekant, og $n$ er antall hjørner. En trekant har vinkelsum $180^\circ$.

  Hvorfor stemmer formelen? Velg ett hjørne og tegn linjer derfra til alle de andre hjørnene. Da deler du mangekanten i $n - 2$ trekanter. Hver trekant har vinkelsum $180^\circ$, så til sammen blir det $(n - 2) \cdot 180^\circ$. En firkant deles i to trekanter og har vinkelsum $360^\circ$.

  Eksempel: En sekskant har $n = 6$.

  $$S = (6 - 2) \cdot 180^\circ = 4 \cdot 180^\circ = 720^\circ$$

  Er sekskanten regulær, med alle vinkler like store, er hver vinkel $\frac{720^\circ}{6} = 120^\circ$.

  Vanlig feil: å regne $n \cdot 180^\circ$ og glemme å trekke fra 2.

## Nøkkelpunkter
- Høyden står alltid vinkelrett på grunnlinjen. En skrå side er ikke høyden.

  Høyden er den korteste avstanden fra toppen ned til grunnlinjen. Den står alltid i $90^\circ$ på grunnlinjen. En skrå side går på skrå og er derfor lengre enn høyden.

  Slik finner du høyden:

  1. Velg hvilken side som er grunnlinjen.
  2. Finn hjørnet rett overfor grunnlinjen.
  3. Tenk deg en loddrett linje fra dette hjørnet ned til grunnlinjen, i rett vinkel. Det er høyden.

  I en stumpvinklet trekant kan høyden havne utenfor trekanten. Da forlenger du grunnlinjen med en stiplet linje.

  Eksempel: En trekant har grunnlinje 6 cm, en skrå side på 5 cm og høyde 4 cm. Arealet er $\frac{6 \cdot 4}{2} = 12$ cm². Bruker du den skrå siden, får du feil svar: $\frac{6 \cdot 5}{2} = 15$ cm².
- Del sammensatte figurer i rektangler, trekanter og halvsirkler, og legg sammen arealene.

  Det finnes ikke én formel for alle figurer. En sammensatt figur er bygd av enkle figurer du allerede kan regne ut. Del den opp, finn arealet av hver del, og legg sammen.

  Slik gjør du det:

  1. Tegn hjelpelinjer som deler figuren i rektangler, trekanter og halvsirkler.
  2. Finn målene for hver del. Noen mål må du regne ut fra de andre.
  3. Regn ut arealet av hver del.
  4. Legg sammen arealene.

  Eksempel: Gavlveggen på et hus er et rektangel på 6 m ganger 4 m med en trekant på toppen. Trekanten har grunnlinje 6 m og høyde 2 m.

  $$A = 6 \cdot 4 + \frac{6 \cdot 2}{2} = 24 + 6 = 30 \text{ m}^2$$

  Tips: Noen ganger er det lettere å trekke fra. En L-formet figur kan være et rektangel på 8 m ganger 6 m der et hjørne på 5 m ganger 3 m mangler. Da er arealet $48 - 15 = 33$ m².
- Radius er halve diameteren. Uten kalkulator kan du bruke $\pi \approx 3{,}14$.

  Diameteren $d$ er avstanden tvers over sirkelen gjennom sentrum. Radius $r$ går bare fra sentrum ut til kanten, så $r = \frac{d}{2}$. Formlene for sirkel bruker radius. Står det diameter i oppgaven, deler du på 2 først.

  $\pi$ er et tall med uendelig mange desimaler: $3{,}14159\ldots$ Uten kalkulator bruker du $\pi \approx 3{,}14$. Med kalkulator bruker du $\pi$-knappen. Svarene blir litt ulike. Skriv $\approx$ for å vise at du har rundet av.

  Eksempel: En sirkel har diameter 10 cm. Da er $r = 5$ cm, og

  $$A \approx 3{,}14 \cdot 5^2 = 3{,}14 \cdot 25 = 78{,}5 \text{ cm}^2$$

  Vanlig feil: å sette diameteren inn i $\pi r^2$. Da får du $3{,}14 \cdot 10^2 = 314$ cm², som er fire ganger for mye.
- Areal har kvadratiske enheter (cm², m²), omkrets har vanlige lengdeenheter (cm, m).

  1 cm² er arealet av et lite kvadrat der hver side er 1 cm. Når du regner areal, teller du hvor mange slike kvadrater som får plass. Derfor har areal kvadratiske enheter. Omkrets er en lengde, altså hvor langt det er rundt. Den måles i cm eller m.

  Eksempel: Et rektangel er 3 cm langt og 2 cm bredt. Det har plass til 6 små kvadrater, så $A = 6$ cm². Kanten rundt er $O = 3 + 2 + 3 + 2 = 10$ cm.

  Tips: Sjekk enheten i svaret. Har du ganget to lengder, skal svaret ha enheten i andre. Har du lagt sammen lengder, skal svaret ha vanlig lengdeenhet.

  Vanlig feil: å tro at 1 m² er 100 cm². En kvadratmeter er 100 cm ganger 100 cm, altså $100 \cdot 100 = 10\,000$ cm².
- Omkrets av en sammensatt figur: gå rundt kanten og ta bare med linjene som ligger ytterst.

  Omkretsen er lengden av kanten rundt hele figuren. Når du deler en figur i biter for å finne arealet, tegner du hjelpelinjer inni figuren. De linjene er ikke en del av kanten, så de skal ikke med i omkretsen.

  Slik gjør du det:

  1. Sett fingeren på et hjørne og følg kanten hele veien rundt.
  2. Skriv opp lengden av hver bit du passerer.
  3. Legg sammen. Hopp over linjer som ligger inne i figuren.

  Eksempel: Et rektangel på 8 m ganger 4 m har en halvsirkel på den ene kortsiden. Halvsirkelen har diameter 4 m, altså radius 2 m. Kanten består av to langsider, én kortside og en halv sirkelbue:

  $$O = 8 + 8 + 4 + \frac{2\pi \cdot 2}{2} = 20 + 2\pi \approx 26{,}3 \text{ m}$$

  Vanlig feil: å ta med kortsiden der halvsirkelen sitter, eller å bruke hele sirkelomkretsen i stedet for halve.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Areal av et trapes
- nivå: lett
- regel: trapes

#### a)
Et trapes har parallelle sider på 8 cm og 12 cm. Høyden er 5 cm. Finn arealet.

##### Hint
Bruk formelen for areal av trapes: summen av de parallelle sidene, ganget med høyden, delt på 2.

##### Løsning
$$A = \frac{(8 + 12) \cdot 5}{2} \text{ cm}^2 = \frac{100}{2} \text{ cm}^2 = 50 \text{ cm}^2$$

##### Svar
tall: 50

### oving-2: Rektangel med halvsirkel
- nivå: middels
- regel: rektangel, sirkel

#### a)
En terrasse har form som et rektangel på 10 m ganger 6 m, med en halvsirkel på den ene kortsiden. Halvsirkelen har diameter 6 m. Finn arealet av terrassen.

##### Hint
Radius i halvsirkelen er 3 m. Arealet av en halvsirkel er $\frac{\pi r^2}{2}$.

##### Løsning
$$A = 10 \cdot 6 + \frac{\pi \cdot 3^2}{2} = 60 + 4{,}5\pi \approx 60 + 14{,}1 = 74{,}1 \text{ m}^2$$

##### Svar
tall: 74,1 ± 0,1

#### b)
Finn omkretsen av terrassen.

##### Hint
Kortsiden der halvsirkelen sitter, er ikke en del av kanten. Buen er halve omkretsen av en sirkel med radius 3 m.

##### Løsning
Kanten består av to langsider, én kortside og en halv sirkelbue:
$$O = 10 + 10 + 6 + \frac{2\pi \cdot 3}{2} = 26 + 3\pi \approx 35{,}4 \text{ m}$$

##### Svar
tall: 35,4 ± 0,1

## Flervalg
### flervalg-1
- regel: rektangel

Et rom er 7 m langt og 3 m bredt. Hva er omkretsen?

- [x] 20 m
  Riktig. $O = 2 \cdot 7 + 2 \cdot 3 = 14 + 6 = 20$ m.
- [ ] 10 m
  $7 + 3 = 10$ m er bare halve veien rundt. Du må ta med alle fire sidene.
- [ ] 21 m
  Det er arealet, $7 \cdot 3 = 21$ m². Omkretsen er veien rundt.
- [ ] 17 m
  Du har tatt med begge langsidene, men bare én kortside: $2 \cdot 7 + 3$.

### flervalg-2
- regel: trekant

En trekant har grunnlinje 12 cm og høyde 7 cm. Hva er arealet?

- [x] 42 cm²
  Riktig. $A = \frac{12 \cdot 7}{2} = \frac{84}{2} = 42$ cm².
- [ ] 84 cm²
  Du har glemt å dele på 2. 84 cm² er arealet av hele rektangelet rundt trekanten.
- [ ] 19 cm²
  Du har lagt sammen grunnlinjen og høyden. Arealet er $\frac{g \cdot h}{2}$.
- [ ] 9,5 cm²
  Du har lagt sammen og delt på 2, $\frac{12 + 7}{2}$. Grunnlinjen og høyden skal ganges.

### flervalg-3
- regel: parallellogram

Et parallellogram har grunnlinje 9 cm og høyde 6 cm. De skrå sidene er 8 cm. Hva er arealet?

- [x] 54 cm²
  Riktig. $A = g \cdot h = 9 \cdot 6 = 54$ cm².
- [ ] 72 cm²
  Du har ganget med den skrå siden, $9 \cdot 8$. Bruk høyden, som står vinkelrett på grunnlinjen.
- [ ] 27 cm²
  Du har delt på 2. Det gjør du for en trekant. Parallellogrammet er $g \cdot h$.
- [ ] 48 cm²
  Du har ganget høyden med den skrå siden. Arealet er grunnlinje ganger høyde.

### flervalg-4
- regel: trapes

Et trapes har parallelle sider på 5 cm og 9 cm. Høyden er 6 cm. Hva er arealet?

- [x] 42 cm²
  Riktig. $A = \frac{(5 + 9) \cdot 6}{2} = \frac{84}{2} = 42$ cm².
- [ ] 29,5 cm²
  Du har glemt parentesen og regnet $\frac{5 + 9 \cdot 6}{2}$. Legg sammen $a + b$ før du ganger med høyden.
- [ ] 84 cm²
  Du har glemt å dele på 2.
- [ ] 54 cm²
  Du har brukt bare den lengste siden, $9 \cdot 6$. Begge de parallelle sidene skal være med.

### flervalg-5
- regel: sirkel

En sirkel har radius 4 cm. Hva er arealet? Bruk $\pi \approx 3{,}14$.

- [x] 50,24 cm²
  Riktig. $A = 3{,}14 \cdot 4^2 = 3{,}14 \cdot 16 = 50{,}24$ cm².
- [ ] 157,75 cm²
  Du har kvadrert hele $\pi r$, $(3{,}14 \cdot 4)^2$. Bare $r$ skal opphøyes i andre.
- [ ] 25,12 cm²
  Det er omkretsen, $2 \cdot 3{,}14 \cdot 4$. Arealet er $\pi r^2$.
- [ ] 200,96 cm²
  Du har satt diameteren 8 cm inn i $\pi r^2$. Bruk radius, 4 cm.

### flervalg-6
- regel: sirkel

Et rundt bord har diameter 1,2 m. Hva er omkretsen? Bruk $\pi \approx 3{,}14$.

- [x] 3,77 m
  Riktig. $r = 0{,}6$ m, og $O = 2 \cdot 3{,}14 \cdot 0{,}6 \approx 3{,}77$ m.
- [ ] 7,54 m
  Du har brukt diameteren som radius. Radius er halve diameteren, 0,6 m.
- [ ] 1,13 m²
  Det er arealet, $3{,}14 \cdot 0{,}6^2$. Omkretsen er $2\pi r$.
- [ ] 1,88 m
  Du har glemt 2-tallet og regnet $3{,}14 \cdot 0{,}6$. Omkretsen er $2\pi r$.

### flervalg-7
- regel: vinkelsum-i-en-mangekant

Hva er vinkelsummen i en femkant?

- [x] $540^\circ$
  Riktig. $S = (5 - 2) \cdot 180^\circ = 3 \cdot 180^\circ = 540^\circ$.
- [ ] $900^\circ$
  Du har regnet $5 \cdot 180^\circ$ og glemt å trekke fra 2.
- [ ] $360^\circ$
  $360^\circ$ er vinkelsummen i en firkant. Vinkelsummen øker med $180^\circ$ for hvert nytt hjørne.
- [ ] $720^\circ$
  Du har trukket fra 1 i stedet for 2. Riktig er $(5 - 2) \cdot 180^\circ$.

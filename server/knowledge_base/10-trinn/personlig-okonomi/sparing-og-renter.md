---
tittel: Sparing og renter
rekkefølge: 2
---
Penger i banken gir rente. Når renten legges til hvert år og selv gir rente året etter, kalles det rentes rente, og beløpet vokser eksponentielt.

## Regler
- **Rente for ett år** (rentesats $p$ %): $$\text{rente} = \text{beløp} \cdot \frac{p}{100}$$

  Renten er det banken betaler deg for å ha pengene dine. Rentesatsen $p$ sier hvor mange prosent av beløpet du får i rente per år. Prosent betyr hundredeler, så du deler $p$ på $100$ og ganger med beløpet.

  Eksempel: du har $5000$ kr på en konto med $2{,}5$ prosent rente.

  $$5000 \cdot \frac{2{,}5}{100} = 125$$

  Du får $125$ kr i rente etter ett år, og saldoen blir $5125$ kr.

  Formelen gjelder for ett år. Står pengene lenger, legges renten til, og neste år får du rente av et større beløp.

  Vanlig feil: å glemme å dele på $100$. Da blir svaret $5000 \cdot 2{,}5 = 12\,500$ kr, som er helt urimelig. Gjør et overslag: $1$ prosent av $5000$ er $50$, så $2{,}5$ prosent må være litt over $100$.
- **Saldo etter $n$ år med rentes rente**: $$K_n = K_0 \cdot \left(1 + \frac{p}{100}\right)^n$$

  $K_0$ er beløpet du setter inn, og $K_n$ er saldoen etter $n$ år. Tallet i parentesen er vekstfaktoren. Hvert år ganges saldoen med vekstfaktoren. Etter $n$ år har du ganget med den $n$ ganger, og det skrives som en potens.

  Eksempel: du setter inn $10\,000$ kr med $5$ prosent rente i $3$ år. Vekstfaktoren er $1{,}05$.

  $$K_3 = 10\,000 \cdot 1{,}05^3 = 11\,576{,}25$$

  Du kan sjekke år for år: $10\,500$ kr, så $11\,025$ kr, så $11\,576{,}25$ kr.

  Bruk formelen når du skal finne saldoen etter mange år uten å regne hvert år for seg.

  Vanlig feil: å regne $10\,000 \cdot 1{,}15 = 11\,500$, altså $5$ prosent tre ganger av startbeløpet. Det tar ikke med rentes rente. En annen feil er å bruke $1{,}5$ som vekstfaktor. $5$ prosent gir $1{,}05$.
- **Fast sparing uten rente**: $$\text{sum} = \text{beløp per måned} \cdot \text{antall måneder}$$

  Sparer du det samme beløpet hver måned uten rente, er summen beløpet per måned ganget med antall måneder. Det er det samme som å legge sammen beløpet mange ganger.

  Formelen passer for sparing i en sparegris eller på en konto med svært lav rente. Den gir også et godt overslag før du tar med renter. Med rente får du litt mer.

  Eksempel: du sparer $400$ kr i måneden i $2$ år. Det er $24$ måneder.

  $$400 \cdot 24 = 9600$$

  Du har spart $9600$ kr.

  Du kan også bruke formelen baklengs. Vil du ha $6000$ kr om $10$ måneder, må du spare $\frac{6000}{10} = 600$ kr i måneden.

  Vanlig feil: å gange med antall år i stedet for antall måneder. $400 \cdot 2 = 800$ kr er altfor lite.

## Nøkkelpunkter
- Rentes rente: renten legges til saldoen og gir selv rente neste år. Det gir eksponentiell vekst.

  Med rentes rente legges renten til på kontoen hvert år. Året etter får du rente av et større beløp. Da blir renten litt større hvert år. Saldoen vokser derfor raskere og raskere. Det er eksponentiell vekst, slik som i en eksponentialfunksjon.

  Eksempel: $10\,000$ kr med $5$ prosent rente. Første år får du $500$ kr i rente. Andre år får du $5$ prosent av $10\,500$, altså $525$ kr. Tredje år får du $551{,}25$ kr.

  Over lang tid blir forskjellen stor. Etter $30$ år har du

  $$10\,000 \cdot 1{,}05^{30} \approx 43\,219$$

  Uten rentes rente, med $500$ kr hvert år, ville du hatt $25\,000$ kr.

  Derfor lønner det seg å begynne å spare tidlig.

  Vanlig feil: å regne renten av startbeløpet hvert år. Det gir lineær vekst og et for lavt svar.
- Sammenlign renten med prisstigningen. Stiger prisene mer enn renten, kan du kjøpe mindre for pengene selv om beløpet vokser.

  Prisstigning betyr at varer blir dyrere med tiden. Selv om du har flere kroner på kontoen, er det ikke sikkert du kan kjøpe mer. Det avgjørende er om pengene dine vokser raskere enn prisene.

  Er renten høyere enn prisstigningen, kan du kjøpe mer for pengene etter ett år. Er den lavere, kan du kjøpe mindre.

  Eksempel: du har $10\,000$ kr med $3$ prosent rente. Etter ett år har du $10\,300$ kr. Men prisene har steget med $5$ prosent, så det som kostet $10\,000$ kr, koster nå $10\,500$ kr. Du har ikke lenger nok penger til å kjøpe det samme.

  Bruk dette når du skal vurdere om sparing i banken tar vare på verdien av pengene.

  Vanlig feil: å tro at du alltid blir rikere når beløpet på kontoen vokser.
- Bruk regneark for sparing over mange år: én rad per år og en formel som ganger forrige saldo med vekstfaktoren.

  Et regneark regner ut saldoen år for år. Da slipper du å gjøre det samme regnestykket mange ganger. Hver rad er ett år. Formelen tar saldoen i raden over og ganger med vekstfaktoren.

  Slik gjør du det:

  1. Skriv årstallene i kolonne A, fra $0$ og nedover.
  2. Skriv startbeløpet i B2, for eksempel $10\,000$.
  3. Skriv `=B2*1,05` i B3 for $5$ prosent rente. Noen regneark bruker punktum: `=B2*1.05`.
  4. Kopier formelen nedover. Hver rad bruker da raden rett over.

  Setter du inn $2000$ kr hvert år, skriver du `=B2*1,05+2000`. Med $10\,000$ kr i start blir saldoen $12\,500$ kr etter ett år og $15\,125$ kr etter to år.

  Vanlig feil: å skrive `=B2*5%`. Det gir bare renten, ikke den nye saldoen.
- Effektiv rente er den reelle årlige renten når gebyrer og hvor ofte renten legges til, er tatt med.

  Effektiv rente er den renten du egentlig får eller betaler per år. Den tar med gebyrer og hvor ofte renten legges til. Den oppgitte renten, som kalles nominell rente, gjør ikke det.

  Legges renten til hver måned, får du rentes rente allerede i løpet av året. Da blir den effektive renten høyere enn den nominelle. Gebyrer på et lån gjør også den effektive renten høyere.

  Eksempel: et lån har $12$ prosent nominell rente, og renten legges til hver måned. Det er $1$ prosent per måned.

  $$1{,}01^{12} \approx 1{,}1268$$

  Den effektive renten er omtrent $12{,}7$ prosent. Har lånet gebyrer i tillegg, blir den enda høyere.

  Bruk den effektive renten når du sammenligner lån eller sparekontoer.

  Vanlig feil: å sammenligne bare den nominelle renten når tilbudene har ulike gebyrer.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Rente for ett år
- nivå: lett
- regel: rente-for-ett-ar

#### a)
Mira har 8 000 kroner på en konto med 3 % rente per år. Hvor mye får hun i rente etter ett år?

##### Hint
3 % av 8 000 er $8000 \cdot 0{,}03$.

##### Løsning
$$8000 \cdot \frac{3}{100} = 240$$
Mira får 240 kroner i rente.

##### Svar
[rente (kr)] tall: 240

### oving-4: Rentes rente over fem år
- nivå: middels
- regel: saldo-etter-n-ar-med-rentes-rente

#### a)
Amir setter inn 25 000 kroner med 4 % rente per år. Hvor mye har han etter 5 år, og hvor mye av dette er renter?

##### Hint
Vekstfaktoren er 1,04. Gang startbeløpet med $1{,}04^5$.

##### Løsning
$$25\,000 \cdot 1{,}04^5 \approx 30\,416{,}32$$
Amir har 30 416,32 kroner. Rentene er $30\,416{,}32 - 25\,000 = 5416{,}32$ kroner. Med enkel rente, uten rentes rente, ville han bare fått $5 \cdot 1000 = 5000$ kroner.

##### Svar
[saldo (kr)] tall: 30416,32 ± 0,5
[renter (kr)] tall: 5416,32 ± 0,5

## Flervalg
### flervalg-1
- regel: rente-for-ett-ar

Du har $6000$ kr på en konto med $3{,}5$ % rente per år. Hvor mye får du i rente etter ett år?

- [x] $210$ kr
  Riktig. $6000 \cdot \frac{3{,}5}{100} = 210$ kr.
- [ ] $21\,000$ kr
  Du har glemt å dele på $100$: $6000 \cdot 3{,}5$. Overslag: $1$ % av $6000$ er $60$, så $3{,}5$ % er litt over $200$.
- [ ] $6210$ kr
  $6210$ kr er saldoen etter ett år. Renten alene er $210$ kr.
- [ ] $2100$ kr
  Du har brukt $0{,}35$ i stedet for $0{,}035$. $3{,}5$ % er $\frac{3{,}5}{100} = 0{,}035$.

### flervalg-2
- regel: saldo-etter-n-ar-med-rentes-rente

Du setter inn $20\,000$ kr med $5$ % rente per år. Hva er saldoen etter $2$ år med rentes rente?

- [x] $22\,050$ kr
  Riktig. $20\,000 \cdot 1{,}05^2 = 20\,000 \cdot 1{,}1025 = 22\,050$ kr.
- [ ] $22\,000$ kr
  Du har regnet $5$ % av startbeløpet to ganger. Det andre året får du rente av $21\,000$ kr, altså $1050$ kr.
- [ ] $45\,000$ kr
  Du har brukt $1{,}5$ som vekstfaktor. $5$ % gir $1{,}05$.
- [ ] $2050$ kr
  $2050$ kr er bare rentene. Saldoen er $20\,000 + 2050 = 22\,050$ kr.

### flervalg-3
- regel: saldo-etter-n-ar-med-rentes-rente

Du setter inn $8000$ kr med $4$ % rente per år. Hvilket uttrykk gir saldoen etter $10$ år?

- [x] $8000 \cdot 1{,}04^{10}$
  Riktig. Saldoen ganges med vekstfaktoren $1{,}04$ hvert år, altså $10$ ganger.
- [ ] $8000 \cdot 1{,}4^{10}$
  $1{,}4$ betyr $40$ % rente. $4$ % gir vekstfaktoren $1{,}04$.
- [ ] $8000 \cdot 1{,}04 \cdot 10$
  Du har ganget med $10$ i stedet for å opphøye i $10$. Vekstfaktoren skal opphøyes i antall år.
- [ ] $(8000 \cdot 1{,}04)^{10}$
  Parentesen gjør at også $8000$ blir opphøyd. Bare vekstfaktoren skal opphøyes.

### flervalg-4
- regel: saldo-etter-n-ar-med-rentes-rente

Du har $10\,000$ kr med $5$ % rente og rentes rente. Hvor mye får du i rente det andre året?

- [x] $525$ kr
  Riktig. Etter første år er saldoen $10\,500$ kr. Det andre året får du $5$ % av $10\,500$, altså $525$ kr.
- [ ] $500$ kr
  $500$ kr er renten av startbeløpet. Med rentes rente får du rente av den nye saldoen, $10\,500$ kr.
- [ ] $1025$ kr
  $1025$ kr er rentene for begge årene til sammen. Spørsmålet gjelder bare det andre året.
- [ ] $11\,025$ kr
  $11\,025$ kr er saldoen etter to år. Renten det andre året er $525$ kr.

### flervalg-5
- regel: fast-sparing-uten-rente

Du sparer $350$ kr i måneden i $3$ år uten rente. Hvor mye har du spart?

- [x] $12\,600$ kr
  Riktig. $3$ år er $36$ måneder, og $350 \cdot 36 = 12\,600$ kr.
- [ ] $1050$ kr
  Du har ganget med antall år. Beløpet er per måned, så du må gange med $36$ måneder.
- [ ] $4200$ kr
  $4200$ kr er det du sparer på ett år. Det er $3$ år, altså $36$ måneder.
- [ ] $8400$ kr
  Du har regnet med $24$ måneder. $3$ år er $36$ måneder.

### flervalg-6
- regel: fast-sparing-uten-rente

Du vil ha $9000$ kr om $1{,}5$ år. Hvor mye må du spare i måneden?

- [x] $500$ kr
  Riktig. $1{,}5$ år er $18$ måneder, og $\frac{9000}{18} = 500$ kr.
- [ ] $6000$ kr
  Du har delt på $1{,}5$ år. Du sparer hver måned, så du må dele på $18$ måneder.
- [ ] $750$ kr
  Du har delt på $12$. Det gir sparing over ett år, men her er det $18$ måneder.
- [ ] $600$ kr
  Du har lest $1{,}5$ år som $15$ måneder. Et halvt år er $6$ måneder, så $1{,}5$ år er $18$ måneder.

### flervalg-7
- regel: rente-for-ett-ar

Du har $10\,000$ kr med $2$ % rente. Samme år stiger prisene med $4$ %. Kan du kjøpe mer for pengene etter ett år?

- [x] Nei. Du har $10\,200$ kr, men det som kostet $10\,000$ kr, koster nå $10\,400$ kr
  Riktig. Prisene stiger mer enn renten, så du kan kjøpe mindre selv om beløpet har vokst.
- [ ] Ja, fordi beløpet på kontoen har vokst
  Beløpet har vokst med $200$ kr, men varene har blitt $400$ kr dyrere. Du må sammenligne renten med prisstigningen.
- [ ] Ja. Du har $10\,400$ kr etter ett år
  $2$ % rente gir $10\,200$ kr, ikke $10\,400$ kr. Det er prisene som har steget med $4$ %.
- [ ] Det er likt, fordi både renten og prisene øker
  Renten er $2$ % og prisstigningen $4$ %. De er ikke like, og prisene vinner.

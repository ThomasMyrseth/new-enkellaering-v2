---
tittel: Logaritmer og logaritmeregler
rekkefølge: 2
---
Logaritmen svarer på spørsmålet «hvilken eksponent?». $\lg x$ er den eksponenten 10 må opphøyes i for å gi $x$, og $\ln x$ er den eksponenten $e$ må opphøyes i.

## Regler
- **Definisjon** ($x > 0$): $$10^{\lg x} = x, \qquad e^{\ln x} = x$$

  $\lg x$ er eksponenten 10 må opphøyes i for å gi $x$. Opphøyer du 10 i nettopp denne eksponenten, får du derfor $x$ tilbake. På samme måte er $\ln x$ eksponenten til $e \approx 2{,}718$. Potens og logaritme opphever hverandre. Det gjelder begge veier, så også $\lg 10^a = a$.

  Kravet $x > 0$ kommer av at $10^y$ alltid er positiv. Det finnes ingen eksponent som gir 0 eller et negativt tall.

  Eksempel: $\lg 1000 = 3$, fordi $10^3 = 1000$. Og $\lg 0{,}01 = -2$, fordi $10^{-2} = 0{,}01$.

  Bruk definisjonen når du skal løse en likning der $\lg x$ er isolert. $\lg I = -2$ gir $I = 10^{-2} = 0{,}01$, slik som i desibeloppgaven.

  Vanlig feil: å regne med $\lg 0$ eller $\lg(-5)$. De finnes ikke. Får du det som svar, er det en feil i utregningen.
- **Produkt** ($a, b > 0$): $$\lg(a \cdot b) = \lg a + \lg b$$

  Logaritmen av et produkt er summen av logaritmene. Regelen kommer fra produktregelen for potenser. Vi skriver $a = 10^{\lg a}$ og $b = 10^{\lg b}$. Da er

  $$a \cdot b = 10^{\lg a} \cdot 10^{\lg b} = 10^{\lg a + \lg b}$$

  Eksponenten er $\lg a + \lg b$, og det er per definisjon $\lg(a \cdot b)$. Regelen gjelder også for $\ln$.

  Eksempel: $\lg 20 = \lg(10 \cdot 2) = \lg 10 + \lg 2 = 1 + \lg 2 \approx 1{,}301$.

  Bruk regelen til å dele opp en logaritme, som $\lg(1000b) = 3 + \lg b$. Den virker også motsatt vei, når du skal samle flere logaritmer til én.

  Vanlig feil: å skrive $\lg(a \cdot b) = \lg a \cdot \lg b$. Produktet inni blir en sum utenfor, ikke et produkt.
- **Brøk** ($a, b > 0$): $$\lg\frac{a}{b} = \lg a - \lg b$$

  Logaritmen av en brøk er logaritmen av telleren minus logaritmen av nevneren. Begrunnelsen er den samme som for produktregelen, bare med brøkregelen for potenser:

  $$\frac{a}{b} = \frac{10^{\lg a}}{10^{\lg b}} = 10^{\lg a - \lg b}$$

  Eksempel: $\lg 0{,}5 = \lg\frac{1}{2} = \lg 1 - \lg 2 = -\lg 2 \approx -0{,}301$.

  Bruk regelen sammen med potensregelen når nevneren har en eksponent: $\lg\frac{a}{b^2} = \lg a - 2\lg b$.

  Vanlig feil: å skrive $\lg\frac{a}{b} = \frac{\lg a}{\lg b}$. En annen feil er fortegnet når det står minus foran en hel logaritme. Sett parentes rundt det du deler opp:

  $$-\lg\frac{a}{b^2} = -\left(\lg a - 2\lg b\right) = -\lg a + 2\lg b$$
- **Potens** ($a > 0$): $$\lg a^n = n \cdot \lg a$$

  En eksponent inni logaritmen kan flyttes ned som en faktor foran. Det kommer av regelen for potens av en potens. Med $a = 10^{\lg a}$ blir $a^n = 10^{n \cdot \lg a}$, og eksponenten $n \cdot \lg a$ er da $\lg a^n$.

  Eksempel: $\lg 8 = \lg 2^3 = 3\lg 2 \approx 0{,}903$.

  Dette er den viktigste regelen når du løser eksponentiallikninger. Den ukjente står i eksponenten, og regelen henter den ned. Med 5 % rente dobles et beløp når $1{,}05^x = 2$:

  $$x \cdot \lg 1{,}05 = \lg 2 \quad\Rightarrow\quad x = \frac{\lg 2}{\lg 1{,}05} \approx 14{,}2$$

  Beløpet dobles altså på litt over 14 år.

  Vanlig feil: å blande $\lg a^n$ og $(\lg a)^n$. For eksempel er $\lg 10^2 = 2$, mens $(\lg 10)^2 = 1^2 = 1$. Regelen gjelder bare når eksponenten står på tallet inni logaritmen.
- **Logaritme med annet grunntall** ($a > 0$, $a \neq 1$): $$\log_a x = \frac{\lg x}{\lg a}$$

  $\log_a x$ er eksponenten grunntallet $a$ må opphøyes i for å gi $x$. Kalkulatoren har bare $\lg$ og $\ln$, så vi gjør om. Sett $y = \log_a x$. Da er $a^y = x$. Ta $\lg$ på begge sider og bruk potensregelen:

  $$y \cdot \lg a = \lg x \quad\Rightarrow\quad y = \frac{\lg x}{\lg a}$$

  Kravet $a \neq 1$ trengs fordi $\lg 1 = 0$, og vi kan ikke dele på null. Formelen virker også med $\ln$ i teller og nevner.

  Eksempel: $\log_3 9 = \frac{\lg 9}{\lg 3} = \frac{2\lg 3}{\lg 3} = 2$. Det stemmer, fordi $3^2 = 9$. Og $\log_2 10 = \frac{1}{\lg 2} \approx 3{,}32$.

  Ofte er det raskest å tenke direkte: hvilken eksponent gir $x$? Formelen trenger du når svaret ikke er et pent tall.

  Vanlig feil: å skrive $\frac{\lg x}{\lg a}$ som $\lg\frac{x}{a}$. Det er ulike tall: $\lg\frac{9}{3} = \lg 3 \approx 0{,}477$, men $\log_3 9 = 2$.

## Nøkkelpunkter
- $\lg 1 = \ln 1 = 0$, $\lg 10 = 1$ og $\ln e = 1$. Bruk dem til å regne ut uten hjelpemidler.

  Disse verdiene følger direkte av definisjonen. $10^0 = 1$ og $e^0 = 1$, så $\lg 1 = \ln 1 = 0$. $10^1 = 10$ gir $\lg 10 = 1$, og $e^1 = e$ gir $\ln e = 1$.

  Sammen med logaritmereglene kan du regne ut mange uttrykk uten kalkulator. Fremgangsmåte: skriv tallet som en potens av 10 (for $\lg$) eller av $e$ (for $\ln$). Flytt eksponenten ned med potensregelen.

  Eksempel: $\lg 0{,}001 = \lg 10^{-3} = -3 \cdot \lg 10 = -3$. Og $\ln e^4 = 4 \cdot \ln e = 4$.

  I eksamensoppgaven er $e^{2\ln 1} = e^{2 \cdot 0} = e^0 = 1$.

  Vanlig feil: å tro at $\lg 1 = 1$. Husk at det er $\lg 10$ som er 1. En annen feil er å regne med $\ln 0$. Den finnes ikke, fordi $e^y$ aldri blir 0.
- Logaritmen av en sum kan ikke deles opp: $\lg(a + b) \neq \lg a + \lg b$.

  Logaritmereglene kommer fra potensreglene, og de handler om produkter, brøker og potenser. Det finnes ingen potensregel for summer. Derfor finnes det heller ingen regel for $\lg(a + b)$.

  Et tall viser at det ikke stemmer:

  $$\lg(10 + 10) = \lg 20 \approx 1{,}30, \qquad \lg 10 + \lg 10 = 2$$

  Hva gjør du da? Behandle $\lg(a + b)$ som én enhet. Står den alene på én side av en likning, bruker du definisjonen.

  Eksempel: $\lg(x + 1) = 2$ gir $x + 1 = 10^2 = 100$, så $x = 99$.

  Vanlig feil: å skrive $\lg(x + 1) = \lg x + \lg 1 = \lg x$. Husk at regelen går motsatt vei: $\lg a + \lg b = \lg(a \cdot b)$. En sum av logaritmer kan samles, men logaritmen av en sum kan ikke deles.
- For å sammenligne tall uten kalkulator: plasser dem mellom kjente verdier. For eksempel er $\lg 20 = 1 + \lg 2$ og $0 < \lg 2 < 0{,}5$ fordi $2 < \sqrt{10}$.

  $\lg x$ er voksende. Et større tall har derfor en større logaritme. Da kan du sammenligne logaritmer ved å sammenligne tallene inni dem.

  Fremgangsmåte:

  1. Regn ut eksakt det som går, for eksempel $\log_3 9 = 2$.
  2. Finn hvilke hele tall hver verdi ligger mellom. $10 < 20 < 100$ gir $1 < \lg 20 < 2$.
  3. Ligger to verdier mellom de samme hele tallene, sammenligner du begge med et midtpunkt som $1{,}5$.

  Grunnen til at $\lg 2 < 0{,}5$ er at $0{,}5 = \lg 10^{\frac{1}{2}} = \lg\sqrt{10}$. Siden $\sqrt{10} \approx 3{,}16$ er større enn 2, er $\lg 2 < 0{,}5$.

  Eksempel: Er $\lg 50$ større eller mindre enn $1{,}5$? Skriv $\lg 50 = \lg\frac{100}{2} = 2 - \lg 2$. Siden $\lg 2 < 0{,}5$, er $\lg 50 > 1{,}5$. Kalkulatoren gir $\lg 50 \approx 1{,}70$.

  Vanlig feil: å skrive bare svaret. Oppgaven ber om en begrunnelse, så vis hvilke kjente verdier du sammenligner med.
- Logaritmeskalaer gjør store forhold til små differanser. Desibelskalaen: $L = 10 \cdot \lg\left(\frac{I}{I_0}\right)$. pH: $\text{pH} = -\lg c$.

  På en logaritmeskala blir det å gange med 10 det samme som å legge til et fast tall. Det følger av produktregelen. Ganges $I$ med 10, øker $\lg\left(\frac{I}{I_0}\right)$ med $\lg 10 = 1$, og lydstyrken $L$ øker med 10 dB. Skalaen gjør dermed enorme forhold om til små, oversiktlige tall.

  Eksempel: Lydstyrken øker fra 60 dB til 80 dB. Da øker $\lg\left(\frac{I}{I_0}\right)$ med 2, så intensiteten blir $10^2 = 100$ ganger så stor.

  En dobling av intensiteten gir en økning på $10 \cdot \lg 2 \approx 3$ dB. Derfor betyr 3 dB mer nesten dobbelt så stor intensitet.

  pH virker på samme måte, men med minus foran. Blir $c$ 10 ganger så stor, synker pH med 1.

  Vanlig feil: å tro at 80 dB bare er litt sterkere enn 60 dB. Skalaen er ikke lineær. Hver økning på 10 dB betyr ti ganger så stor intensitet.

## Eksamensoppgaver
### eksamen-2: Sorter tall og forenkle et logaritmeuttrykk
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: definisjon, produkt, brok, potens, logaritme-med-annet-grunntall

#### a)
Sorter tallene i stigende rekkefølge, og begrunn svaret: $$\log_3 9, \qquad e^{2\ln 1}, \qquad \lg 20, \qquad \sqrt{3}$$

##### Hint
Regn ut de to første eksakt. Plasser $\lg 20$ og $\sqrt{3}$ mellom 1 og 2, og sammenlign dem med $1{,}5$.

##### Løsning
- $\log_3 9 = 2$, fordi $3^2 = 9$.
- $e^{2\ln 1} = e^0 = 1$.
- $\lg 20 = \lg 10 + \lg 2 = 1 + \lg 2$. Siden $2 < \sqrt{10}$, er $\lg 2 < 0{,}5$, så $1 < \lg 20 < 1{,}5$.
- $1{,}5^2 = 2{,}25 < 3 < 4$, så $1{,}5 < \sqrt{3} < 2$.

Rekkefølgen er $$e^{2\ln 1} < \lg 20 < \sqrt{3} < \log_3 9$$

#### b)
Skriv så enkelt som mulig $$\lg\left(a^2b\right) - \lg\frac{a}{b^2} + \lg(1000b)$$

##### Hint
Del opp hver logaritme med produkt-, brøk- og potensregelen. $\lg 1000 = 3$.

##### Løsning
$$\big(2\lg a + \lg b\big) - \big(\lg a - 2\lg b\big) + \big(3 + \lg b\big) = \lg a + 4\lg b + 3$$

##### Svar
uttrykk: lg(a) + 4lg(b) + 3

### eksamen-3: Lydstyrke i desibel
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING
- regel: definisjon, potens, brok

#### a)
Lydstyrken $L$ (dB) og lydintensiteten $I$ (W per m²) henger sammen ved $$L = 120 + 10 \cdot \lg I$$ Bestem lydintensiteten når lydstyrken er 100 dB.

##### Hint
Løs for $\lg I$, og bruk at $10^{\lg I} = I$.

##### Løsning
$$120 + 10\lg I = 100 \quad\Rightarrow\quad \lg I = -2 \quad\Rightarrow\quad I = 10^{-2} = 0{,}01$$
Lydintensiteten er 0,01 W per m².

##### Svar
tall: 0,01

#### b)
Hvor mange prosent øker lydintensiteten når lydstyrken øker med 3 dB?

##### Hint
Når $L$ øker med 3, øker $\lg I$ med $0{,}3$. Hva skjer da med $I$?

##### Løsning
$\lg I$ øker med $0{,}3$, så $I$ multipliseres med $10^{0{,}3} \approx 1{,}995$. Lydintensiteten øker med omtrent 99,5 %, altså nesten en dobling.

##### Svar
tall: 99,5 ± 0,1

#### c)
Lydintensiteten fra en høyttaler avtar med avstanden $r$ slik at $I = \frac{E}{4\pi r^2}$, der $E$ er en konstant. Lydstyrken er 120 dB i avstanden 20 m. Bestem den minste avstanden der lydstyrken er lavere enn 100 dB.

##### Hint
Når $r$ multipliseres med $k$, deles $I$ på $k^2$, og $L$ synker med $10 \cdot \lg k^2 = 20\lg k$.

##### Løsning
$$L(r) = 120 - 20\lg\left(\frac{r}{20}\right) < 100 \quad\Rightarrow\quad \lg\left(\frac{r}{20}\right) > 1 \quad\Rightarrow\quad r > 200$$
Lydstyrken er under 100 dB når avstanden er mer enn 200 m.

##### Svar
tall: 200

## Øvingsoppgaver
### oving-2: Logaritmeregler og pH
- nivå: middels
- regel: potens, produkt, definisjon

#### a)
Skriv som én logaritme: $2\ln x + \ln\left(x^2\right) - \ln\left(x^3\right)$, der $x > 0$.

##### Hint
Bruk potensregelen på hvert ledd først.

##### Løsning
$$2\ln x + 2\ln x - 3\ln x = \ln x$$

##### Svar
uttrykk: ln(x)

#### b)
pH i en løsning er $\text{pH} = -\lg c$, der $c$ er konsentrasjonen av hydrogenioner. Finn pH når $c = 0{,}001$, og forklar hva som skjer med pH når $c$ blir 100 ganger så stor.

##### Hint
$0{,}001 = 10^{-3}$. Bruk produktregelen på $\lg(100c)$.

##### Løsning
$$\text{pH} = -\lg 10^{-3} = 3$$
$$-\lg(100c) = -\lg 100 - \lg c = -2 - \lg c$$
pH synker med 2 når konsentrasjonen blir 100 ganger så stor. Løsningen blir surere.

##### Svar
[pH] tall: 3
[Endring i pH] tall: -2

## Flervalg
### flervalg-1
- regel: definisjon

Hva er $\lg 0{,}001$?

- [x] $-3$
  Riktig. $0{,}001 = 10^{-3}$, og $\lg x$ er eksponenten du må opphøye 10 i for å få $x$.
- [ ] $3$
  Du har glemt fortegnet. $10^3 = 1000$, mens $0{,}001 = \frac{1}{1000} = 10^{-3}$.
- [ ] $-2$
  Du har talt nullene etter kommaet. Tell heller plassene: $0{,}001 = 10^{-3}$, så $\lg 0{,}001 = -3$.
- [ ] Logaritmen finnes ikke.
  Det er bare $\lg 0$ og logaritmen av negative tall som ikke finnes. $0{,}001 > 0$, så $\lg 0{,}001 = -3$.

### flervalg-2
- regel: definisjon

Regn ut $e^{\ln 5} + \ln 1$.

- [x] $5$
  Riktig. $e^{\ln 5} = 5$ etter definisjonen, og $\ln 1 = 0$ fordi $e^0 = 1$.
- [ ] $6$
  Du har brukt $\ln 1 = 1$. Men $e^0 = 1$, så $\ln 1 = 0$. Det er $\ln e$ som er 1.
- [ ] $\ln 5$
  $e$ og $\ln$ opphever hverandre: $e^{\ln 5} = 5$. Du trenger ikke ta logaritmen en gang til.
- [ ] $e^5$
  Du har byttet om. $e^{\ln 5}$ er tallet som $\ln$ ble tatt av, altså 5, ikke $e^5$.

### flervalg-3
- regel: produkt

Regn ut $\lg 2 + \lg 50$ uten hjelpemidler.

- [x] $2$
  Riktig. $\lg 2 + \lg 50 = \lg(2 \cdot 50) = \lg 100 = 2$.
- [ ] $\lg 52$
  En sum av logaritmer blir logaritmen av et produkt, ikke av en sum: $\lg 2 + \lg 50 = \lg(2 \cdot 50)$.
- [ ] $100$
  Du har funnet $\lg 100$, men stoppet før du regnet den ut. $\lg 100 = 2$ fordi $10^2 = 100$.
- [ ] $\lg 2 \cdot \lg 50$
  Produktregelen gjør et produkt inni til en sum utenfor. Den gjør ikke en sum av logaritmer til et produkt av logaritmer.

### flervalg-4
- regel: brok

Regn ut $\lg 500 - \lg 5$ uten hjelpemidler.

- [x] $2$
  Riktig. $\lg 500 - \lg 5 = \lg\frac{500}{5} = \lg 100 = 2$.
- [ ] $\lg 495$
  En differanse av logaritmer blir logaritmen av en brøk, ikke av en differanse: $\lg\frac{500}{5}$.
- [ ] $\frac{\lg 500}{\lg 5}$
  Du har delt logaritmene på hverandre. Brøkregelen sier $\lg\frac{a}{b} = \lg a - \lg b$, så differansen er $\lg\frac{500}{5}$.
- [ ] $100$
  Du har funnet $\lg 100$, men ikke regnet den ut. $\lg 100 = 2$.

### flervalg-5
- regel: potens

Regn ut $\lg 100^3$.

- [x] $6$
  Riktig. $\lg 100^3 = 3 \cdot \lg 100 = 3 \cdot 2 = 6$.
- [ ] $8$
  Du har regnet $(\lg 100)^3 = 2^3$. Eksponenten står på tallet inni logaritmen, så den flyttes ned foran: $3 \cdot \lg 100$.
- [ ] $3$
  Du har brukt $\lg 100 = 1$. Det er $\lg 10$ som er 1. $\lg 100 = 2$, så svaret er $3 \cdot 2$.
- [ ] $300$
  Du har ganget 3 med 100 i stedet for med $\lg 100$. Regelen er $\lg a^n = n \cdot \lg a$.

### flervalg-6
- regel: logaritme-med-annet-grunntall

Hva er $\log_3 81 = \frac{\lg 81}{\lg 3}$?

- [x] $4$
  Riktig. $3^4 = 81$, så $\log_3 81 = 4$. Kalkulatoren gir det samme: $\frac{\lg 81}{\lg 3} = 4$.
- [ ] $\lg 27$
  Du har skrevet $\frac{\lg 81}{\lg 3}$ som $\lg\frac{81}{3}$. Det er ulike tall: $\lg 27 \approx 1{,}43$.
- [ ] $27$
  Du har delt 81 på 3. $\log_3 81$ spør hvilken eksponent som gir 81, og $3^4 = 81$.
- [ ] $3$
  $3^3 = 27$, ikke 81. Du trenger én faktor 3 til: $3^4 = 81$.

### flervalg-7
- regel: produkt, brok

Hvilken likhet gjelder for alle $x > 0$?

- [x] $\lg x + \lg 2 = \lg(2x)$
  Riktig. En sum av logaritmer kan samles til logaritmen av et produkt.
- [ ] $\lg(x + 2) = \lg x + \lg 2$
  Logaritmen av en sum kan ikke deles opp. Sjekk med $x = 3$: $\lg 5 \approx 0{,}70$, men $\lg 3 + \lg 2 = \lg 6 \approx 0{,}78$.
- [ ] $\lg(2x) = \lg 2 \cdot \lg x$
  Produktet inni blir en sum utenfor, ikke et produkt: $\lg(2x) = \lg 2 + \lg x$.
- [ ] $\lg\frac{x}{2} = \frac{\lg x}{\lg 2}$
  En brøk inni blir en differanse utenfor: $\lg\frac{x}{2} = \lg x - \lg 2$.

---
tittel: Logistisk vekst
rekkefølge: 2
---
Logistisk vekst starter nesten eksponentielt og flater ut mot en øvre grense $C$, bæreevnen. Veksten er raskest når halvparten av bæreevnen er nådd.

## Regler
- **Logistisk modell** ($C, a, k > 0$): $$N(t) = \frac{C}{1 + a\,e^{-kt}}$$

  $C$ er bæreevnen, den øvre grensen. $a$ bestemmer startverdien, og $k$ bestemmer hvor raskt veksten går. Når $t$ er liten, er $a\,e^{-kt}$ stor, og $N(t)$ er omtrent $\frac{C}{a}e^{kt}$. Da vokser modellen nesten eksponentielt. Når $t$ blir stor, går $e^{-kt}$ mot 0, nevneren går mot 1, og $N(t)$ flater ut mot $C$.

  Eksempel: En fiskebestand følger $N(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$, der $t$ er år. Etter 4 år er

  $$N(4) = \frac{1000}{1 + 9e^{-2}} \approx 451$$

  Vanlig feil: å skrive $e^{kt}$ med positiv eksponent i nevneren. Da avtar modellen mot 0 i stedet for å vokse mot $C$.
- **Startverdi og bæreevne**: $$N(0) = \frac{C}{1 + a} \qquad \lim_{t \to \infty} N(t) = C$$

  Ved $t = 0$ er $e^0 = 1$, så nevneren blir $1 + a$. Når $t \to \infty$, går $e^{-kt} \to 0$, og nevneren går mot 1. Kjenner du $C$ og startverdien, finner du $a$ ved å løse $\frac{C}{1 + a} = N(0)$, altså $a = \frac{C}{N(0)} - 1$.

  Eksempel: Fiskebestanden $N(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$ starter med $N(0) = \frac{1000}{10} = 100$ fisk og nærmer seg 1000. En modell med $C = 500$ og startverdi 20 får

  $$a = \frac{500}{20} - 1 = 24$$

  Vanlig feil: å tro at $a$ er startverdien, eller at $N(0) = \frac{C}{a}$.
- **Størst vekstfart** (vendepunktet på grafen): $$t = \frac{\ln a}{k} \qquad N = \frac{C}{2} \qquad N'(t) = \frac{kC}{4}$$

  Når $t = \frac{\ln a}{k}$, er $a\,e^{-kt} = a \cdot \frac{1}{a} = 1$. Da er nevneren 2, og $N = \frac{C}{2}$. Setter du $N = \frac{C}{2}$ inn i $N' = kN\left(1 - \frac{N}{C}\right)$, får du $k \cdot \frac{C}{2} \cdot \frac{1}{2} = \frac{kC}{4}$. Dette er vendepunktet på grafen, der kurven er brattest.

  Eksempel: For $N(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$ er

  $$t = \frac{\ln 9}{0{,}5} \approx 4{,}4 \qquad N = 500 \qquad N' = \frac{0{,}5 \cdot 1000}{4} = 125$$

  Bestanden vokser raskest etter omtrent $4{,}4$ år, med 125 fisk per år.

  Vanlig feil: å svare $N = \frac{C}{2}$ når oppgaven spør etter tidspunktet.
- **Vekstfarten uttrykt ved N**: $$N'(t) = k\,N\left(1 - \frac{N}{C}\right)$$

  Formelen har to faktorer. $kN$ er vanlig eksponentiell vekst. $1 - \frac{N}{C}$ er en brems: andelen av bæreevnen som er ledig. Når $N$ er liten, er bremsen nesten 1, og veksten er nesten eksponentiell. Når $N$ nærmer seg $C$, går bremsen mot 0. Som funksjon av $N$ er uttrykket en andregradsfunksjon med toppunkt i $N = \frac{C}{2}$.

  Eksempel: Med $k = 0{,}5$ og $C = 1000$:

  $$N = 200: \; N' = 0{,}5 \cdot 200 \cdot 0{,}8 = 80 \qquad N = 900: \; N' = 0{,}5 \cdot 900 \cdot 0{,}1 = 45$$

  Vanlig feil: å sette inn en verdi for $t$. Formelen tar imot antallet $N$, ikke tiden.

## Nøkkelpunkter
- $y = C$ og $y = 0$ er horisontale asymptoter. $C$ er det største antallet modellen tillater.

  Når $t \to \infty$, går $e^{-kt} \to 0$ og $N(t) \to C$. Når $t \to -\infty$, vokser $e^{-kt}$ over alle grenser, og $N(t) \to 0$. Grafen nærmer seg $y = C$ uten å nå den. Asymptoten $y = 0$ har sjelden praktisk betydning, fordi modellen bare brukes for $t \geq 0$.

  Eksempel: $N(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$ har asymptotene $y = 1000$ og $y = 0$. Spør oppgaven når bestanden er 1000, er svaret aldri. Spør den når bestanden er 990, løser du $N(t) = 990$.

  Vanlig feil: å si at bestanden når $C$ etter en viss tid. Likningen $N(t) = C$ har ingen løsning.
- Tidspunktet med størst vekst finner du som vendepunktet ($N'' = 0$) med CAS, eller med formelen $t = \frac{\ln a}{k}$.

  Størst vekst betyr at $N'(t)$ har et toppunkt. Da er $N''(t) = 0$, og grafen til $N$ har vendepunkt. Med CAS definerer du $N(t)$ og løser $N''(t) = 0$. Formelen gir det samme svaret uten CAS.

  Slik gjør du det: finn $t$ med CAS eller formelen, og regn ut $N'(t)$ hvis oppgaven spør hvor rask veksten er.

  Eksempel: For $N(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$ gir både CAS og formelen

  $$t = \frac{\ln 9}{0{,}5} \approx 4{,}4$$

  Vanlig feil: å løse $N'(t) = 0$. $N'$ er aldri 0 i en logistisk modell, så likningen har ingen løsning.
- Lag en modell fra opplysninger: $C$ fra bæreevnen, $a$ fra startverdien og $k$ fra tidspunktet med størst vekst.

  De tre konstantene hører til hver sin opplysning. Rekkefølgen er viktig, fordi du trenger $a$ for å finne $k$.

  Slik gjør du det: sett $C$ lik bæreevnen. Finn $a = \frac{C}{N(0)} - 1$. Løs $\frac{\ln a}{k} = t_v$ for $k$, der $t_v$ er tidspunktet med størst vekst.

  Eksempel: Et vann har plass til 2000 fisk. Det settes ut 50, og veksten er størst etter 6 år. Da er $C = 2000$ og $a = \frac{2000}{50} - 1 = 39$:

  $$k = \frac{\ln 39}{6} \approx 0{,}611 \qquad N(t) = \frac{2000}{1 + 39e^{-0{,}611t}}$$

  Vanlig feil: å bruke $N(0) = \frac{C}{a}$ og få $a = 40$.
- Spørsmål som «når smittes flest per dag» handler om $N'(t)$, ikke om $N(t)$.

  $N(t)$ er hvor mange som er smittet til sammen. $N'(t)$ er hvor mange nye som smittes per dag. «Flest per dag» spør altså etter toppunktet til $N'(t)$, som er vendepunktet til $N(t)$. Les nøye: «hvor mange er smittet» handler om $N$, «hvor mange smittes per dag» handler om $N'$.

  Eksempel: Med $N(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$ og $t$ i dager smittes flest per dag etter omtrent $4{,}4$ dager. Da smittes omtrent 125 per dag. Det totale antallet smittede nærmer seg derimot 1000.

  Vanlig feil: å svare med bæreevnen $C$ når oppgaven spør når flest smittes per dag.
- Se figuren [Logistisk vekst](kb:r1/vekstmodeller/figur/logistisk-vekst) for hvordan $C$, $a$ og $k$ påvirker grafen.

  Figuren har en glidebryter for hver av $C$, $a$ og $k$. Den viser grafen, asymptoten $y = C$ som en stiplet linje og vendepunktet som en gul prikk. Under grafen står startverdien $N(0)$ og tidspunktet med størst vekst.

  Slik bruker du den: endre én konstant om gangen, og si hva du tror skjer før du drar. Større $C$ strekker grafen i høyden, men flytter ikke vendepunktet sidelengs. Større $a$ gir lavere startverdi og flytter hele kurven mot høyre. Større $k$ gjør kurven brattere, og vendepunktet kommer tidligere.

  Eksempel: Startoppsettet $C = 600$, $a = 39$ og $k = 0{,}25$ gir $N(0) = \frac{600}{40} = 15$ og størst vekst ved $t \approx 14{,}7$. Setter du $k = 0{,}5$, kommer vendepunktet ved

  $$t = \frac{\ln 39}{0{,}5} \approx 7{,}3$$

## Eksamensoppgaver
### eksamen-1: Smittespredning på en skole
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING
- regel: logistisk-modell, storst-vekstfart, startverdi-og-baereevne

#### a)
Et virus sprer seg på en skole med 1200 elever. Antallet smittede elever etter $t$ dager er tilnærmet
$$S(t) = \frac{600}{1 + 39e^{-0{,}25t}}$$
Hvor lang tid tar det før 200 elever er smittet?

##### Hint
Løs $S(t) = 200$ med CAS, eller isoler $e^{-0{,}25t}$.

##### Løsning
$$1 + 39e^{-0{,}25t} = 3 \quad\Rightarrow\quad e^{-0{,}25t} = \frac{2}{39} \quad\Rightarrow\quad t = 4\ln\frac{39}{2} \approx 11{,}9$$
Det tar omtrent 12 dager.

##### Svar
tall: 11,9 ± 0,15

#### b)
Når sprer smitten seg raskest, og hvor mange blir smittet per dag da?

##### Hint
Finn toppunktet til $S'(t)$, eller bruk formelen for vendepunktet i en logistisk modell.

##### Løsning
$$t = \frac{\ln 39}{0{,}25} \approx 14{,}7 \qquad S'(t) = \frac{kC}{4} = \frac{0{,}25 \cdot 600}{4} = 37{,}5$$
Smitten sprer seg raskest etter omtrent 14,7 dager. Da blir omtrent 37 til 38 nye elever smittet per dag.

##### Svar
[tidspunkt (dager)] tall: 14,7 ± 0,1
[smittet per dag] tall: 37,5 ± 0,5

#### c)
Undersøk om $S$ har asymptoter, og forklar hva de betyr i praksis.

##### Hint
Se på $S(t)$ når $t \to \infty$ og når $t \to -\infty$.

##### Løsning
$$\lim_{t \to \infty} S(t) = \frac{600}{1 + 0} = 600 \qquad \lim_{t \to -\infty} S(t) = 0$$
$y = 600$ og $y = 0$ er horisontale asymptoter. I praksis betyr $y = 600$ at modellen sier at høyst 600 elever blir smittet. Asymptoten $y = 0$ har ingen praktisk betydning, fordi modellen bare gjelder for $t \geq 0$.

### eksamen-2: Lag en logistisk modell ut fra antakelser
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 1c
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: startverdi-og-baereevne, storst-vekstfart

#### a)
Et selskap lanserer en ny strømmetjeneste og antar at

- de totalt vil få 800 000 kunder
- 400 har tjenesten når den lanseres
- flest nye kunder kommer til i uke 50.

Finn en logistisk modell $F(t)$ for antallet kunder etter $t$ uker.

##### Hint
Bruk $F(t) = \frac{C}{1 + a\,e^{-kt}}$. Finn $C$, så $a$ fra $F(0)$, så $k$ fra tidspunktet med størst vekst.

##### Løsning
$C = 800\,000$. Startverdien gir
$$\frac{800\,000}{1 + a} = 400 \quad\Rightarrow\quad a = 1999$$
Størst vekst ved $t = \frac{\ln a}{k} = 50$:
$$k = \frac{\ln 1999}{50} \approx 0{,}152$$
$$F(t) = \frac{800\,000}{1 + 1999e^{-0{,}152t}}$$

##### Svar
[C] tall: 800000
[a] tall: 1999
[k] tall: 0,152 ± 0,001

## Øvingsoppgaver
### oving-3: Vekstfarten i en logistisk modell
- nivå: vanskelig
- regel: vekstfarten-uttrykt-ved-n, storst-vekstfart

#### a)
Vis at $N(t) = \frac{C}{1 + a\,e^{-kt}}$ oppfyller $$N'(t) = k\,N\left(1 - \frac{N}{C}\right)$$ og bruk dette til å forklare hvorfor veksten er størst når $N = \frac{C}{2}$.

##### Hint
Deriver med kjerneregelen. Skriv så $1 - \frac{N}{C}$ som én brøk.

##### Løsning
$$N'(t) = \frac{C \cdot a k e^{-kt}}{\left(1 + a e^{-kt}\right)^2}$$
Videre er
$$1 - \frac{N}{C} = 1 - \frac{1}{1 + a e^{-kt}} = \frac{a e^{-kt}}{1 + a e^{-kt}}$$
så
$$k N\left(1 - \frac{N}{C}\right) = k \cdot \frac{C}{1 + a e^{-kt}} \cdot \frac{a e^{-kt}}{1 + a e^{-kt}} = N'(t)$$
Som funksjon av $N$ er $kN\left(1 - \frac{N}{C}\right)$ en andregradsfunksjon med nullpunkter i $N = 0$ og $N = C$. Toppunktet ligger midt mellom, i $N = \frac{C}{2}$.

## Flervalg
### flervalg-1
- regel: startverdi-og-baereevne

En bestand følger $N(t) = \frac{600}{1 + 5e^{-0{,}3t}}$. Hva er startverdien $N(0)$?

- [x] $100$
  Riktig. $e^0 = 1$, så $N(0) = \frac{600}{1 + 5} = 100$.
- [ ] $120$
  Du har brukt $N(0) = \frac{C}{a}$. Nevneren er $1 + a$, fordi $e^0 = 1$: $N(0) = \frac{600}{1 + 5}$.
- [ ] $5$
  $a = 5$ er ikke startverdien. Startverdien er $\frac{C}{1 + a}$.
- [ ] $600$
  $600$ er bæreevnen, verdien modellen nærmer seg når $t \to \infty$. Ved $t = 0$ er $N = \frac{600}{6}$.

### flervalg-2
- regel: startverdi-og-baereevne

En logistisk modell $N(t) = \frac{500}{1 + a\,e^{-kt}}$ har startverdi 20. Hva er $a$?

- [x] $a = 24$
  Riktig. $\frac{500}{1 + a} = 20$ gir $1 + a = 25$, så $a = 24$.
- [ ] $a = 25$
  Du har brukt $N(0) = \frac{C}{a}$. Nevneren er $1 + a = 25$, så $a = 24$.
- [ ] $a = 20$
  $a$ er ikke startverdien. Startverdien er $\frac{C}{1 + a}$.
- [ ] $a = 480$
  Du har trukket startverdien fra bæreevnen. Løs $\frac{500}{1 + a} = 20$ i stedet.

### flervalg-3
- regel: startverdi-og-baereevne

Hva skjer med $N(t) = \frac{2000}{1 + 4e^{-0{,}1t}}$ når $t \to \infty$?

- [x] $N(t)$ nærmer seg 2000.
  Riktig. $e^{-0{,}1t} \to 0$, så $N(t) \to \frac{2000}{1 + 0} = 2000$. Det er bæreevnen $C$.
- [ ] $N(t)$ nærmer seg 400.
  $400 = \frac{2000}{1 + 4}$ er startverdien $N(0)$, ikke grenseverdien.
- [ ] $N(t)$ nærmer seg 500.
  Du har regnet $\frac{C}{a}$. Når $t \to \infty$, går $a\,e^{-0{,}1t}$ mot 0, så $a$ forsvinner.
- [ ] $N(t)$ vokser uten grense.
  Det gjelder eksponentiell vekst. Den logistiske modellen flater ut mot bæreevnen $C = 2000$.

### flervalg-4
- regel: storst-vekstfart

Når er vekstfarten størst for $N(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$?

- [x] $t = \frac{\ln 9}{0{,}5} \approx 4{,}39$
  Riktig. Vendepunktet ligger ved $t = \frac{\ln a}{k} = \frac{\ln 9}{0{,}5} = 2\ln 9 \approx 4{,}39$.
- [ ] $t = 500$
  $500 = \frac{C}{2}$ er antallet $N$ når veksten er størst, ikke tidspunktet.
- [ ] $t = 18$
  Du har glemt logaritmen og regnet $\frac{a}{k} = \frac{9}{0{,}5}$. Tidspunktet er $\frac{\ln a}{k}$.
- [ ] $t = 0{,}5\ln 9 \approx 1{,}10$
  Du har ganget med $k$. Formelen deler på $k$: $t = \frac{\ln a}{k}$.

### flervalg-5
- regel: storst-vekstfart

Hva er den største vekstfarten til $N(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$?

- [x] $125$ per tidsenhet
  Riktig. Største vekstfart er $\frac{kC}{4} = \frac{0{,}5 \cdot 1000}{4} = 125$.
- [ ] $500$ per tidsenhet
  $500 = \frac{C}{2}$ er antallet når veksten er størst, ikke vekstfarten.
- [ ] $250$ per tidsenhet
  Du har regnet $\frac{kC}{2}$. Med $N = \frac{C}{2}$ gir $kN\left(1 - \frac{N}{C}\right) = k \cdot \frac{C}{2} \cdot \frac{1}{2} = \frac{kC}{4}$.
- [ ] $4{,}39$ per tidsenhet
  $4{,}39$ er tidspunktet $t = \frac{\ln 9}{0{,}5}$ der veksten er størst, ikke vekstfarten.

### flervalg-6
- regel: vekstfarten-uttrykt-ved-n

En bestand følger en logistisk modell med $k = 0{,}2$ og $C = 800$. Hva er vekstfarten når $N = 200$?

- [x] $30$ per tidsenhet
  Riktig. $N' = kN\left(1 - \frac{N}{C}\right) = 0{,}2 \cdot 200 \cdot \left(1 - \frac{200}{800}\right) = 40 \cdot 0{,}75 = 30$.
- [ ] $40$ per tidsenhet
  Du har glemt faktoren $1 - \frac{N}{C}$. Uten den er modellen eksponentiell.
- [ ] $10$ per tidsenhet
  Du har brukt $\frac{N}{C}$ i stedet for $1 - \frac{N}{C}$. Det er $1 - \frac{200}{800} = 0{,}75$ som skal med.
- [ ] $120$ per tidsenhet
  Du har satt inn $C$ i stedet for $N$ foran parentesen. Formelen er $kN\left(1 - \frac{N}{C}\right)$ med $N = 200$.

### flervalg-7
- regel: logistisk-modell

En bestand vokser fra 100 og flater ut mot 800. Hvilken modell kan beskrive den?

- [x] $N(t) = \frac{800}{1 + 7e^{-0{,}4t}}$
  Riktig. Den har formen $\frac{C}{1 + a\,e^{-kt}}$ med $C = 800$. $N(0) = \frac{800}{8} = 100$, og $N(t) \to 800$ når $t \to \infty$.
- [ ] $N(t) = \frac{800}{1 + 7e^{0{,}4t}}$
  Eksponenten i nevneren skal være negativ. Med $e^{0{,}4t}$ vokser nevneren, og modellen avtar mot 0.
- [ ] $N(t) = 100e^{0{,}4t}$
  Det er eksponentiell vekst. Den vokser uten grense og flater ikke ut mot 800.
- [ ] $N(t) = 800 - 7e^{-0{,}4t}$
  Den nærmer seg 800, men starter i 793, ikke i 100. Veksten er også størst helt i starten, så grafen er ikke S-formet.

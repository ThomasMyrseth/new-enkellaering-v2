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

#### a)
Et virus sprer seg på en skole med 1200 elever. Antallet smittede elever etter $t$ dager er tilnærmet
$$S(t) = \frac{600}{1 + 39e^{-0{,}25t}}$$
Hvor lang tid tar det før 200 elever er smittet?

##### Hint
Løs $S(t) = 200$ med CAS, eller isoler $e^{-0{,}25t}$.

##### Løsning
$$1 + 39e^{-0{,}25t} = 3 \quad\Rightarrow\quad e^{-0{,}25t} = \frac{2}{39} \quad\Rightarrow\quad t = 4\ln\frac{39}{2} \approx 11{,}9$$
Det tar omtrent 12 dager.

#### b)
Når sprer smitten seg raskest, og hvor mange blir smittet per dag da?

##### Hint
Finn toppunktet til $S'(t)$, eller bruk formelen for vendepunktet i en logistisk modell.

##### Løsning
$$t = \frac{\ln 39}{0{,}25} \approx 14{,}7 \qquad S'(t) = \frac{kC}{4} = \frac{0{,}25 \cdot 600}{4} = 37{,}5$$
Smitten sprer seg raskest etter omtrent 14,7 dager. Da blir omtrent 37 til 38 nye elever smittet per dag.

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

## Øvingsoppgaver
### oving-3: Vekstfarten i en logistisk modell
- nivå: vanskelig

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

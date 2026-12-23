---
tittel: Modeller fra data
rekkefølge: 3
---
På del 2 lager eleven modeller fra tabeller med regresjon i CAS eller regneark. Det viktige er å velge riktig modelltype, begrunne valget og vurdere hvor lenge modellen gjelder.

## Regler
- **Eksponentiell regresjon** (fast prosentvis vekst): $$f(t) = a \cdot b^t$$

  Regresjon finner den kurven av en valgt type som passer best til punktene i en tabell. Eksponentiell regresjon gir en modell der størrelsen ganges med den samme faktoren $b$ for hver tidsenhet.

  Når passer den: når forholdet mellom verdier med like lang avstand i tid er omtrent det samme. Da er veksten en fast prosent.

  Slik gjør du det: legg $t$ og verdiene inn i regnearket, velg eksponentiell modell i regresjonsanalysen og les av $a$ og $b$. Får du modellen på formen $a\,e^{kt}$, finner du vekstfaktoren med $b = e^k$.

  Eksempel: utlån av bysykler, i tusen, er $50$, $62$, $77$ og $95$ ved $t = 0$, $2$, $4$ og $6$ år. Forholdene $\frac{62}{50}$, $\frac{77}{62}$ og $\frac{95}{77}$ er alle om lag $1{,}24$. Regresjon gir

  $$f(t) \approx 50{,}0 \cdot 1{,}113^t$$

  Utlånet øker med om lag $11\,\%$ per år.

  Vanlig feil: å tolke $b = 1{,}113$ som $1{,}113\,\%$ vekst. Det betyr $11{,}3\,\%$ vekst per år.
- **Logistisk regresjon** (vekst som flater ut): $$f(t) = \frac{B}{1 + a\,e^{-kt}}$$

  Logistisk regresjon gir en modell som vokser raskt først og så flater ut mot en øvre grense $B$. Den passer når dataene har en S-form.

  Kjennetegn i en tabell: økningen fra ett tidspunkt til det neste blir først større og så mindre. Verdiene nærmer seg et tak, for eksempel $100\,\%$ eller hele markedet.

  Slik gjør du det: legg dataene inn i regnearket og velg logistisk modell i regresjonsanalysen. Les av $B$, $a$ og $k$, og tegn kurven sammen med punktene.

  Eksempel: andelen husstander med fiber, i prosent, er $10$, $23$, $45$, $69$, $86$ og $94$ ved $t = 0, 2, 4, 6, 8, 10$. Økningene er $13$, $22$, $24$, $17$ og $8$. De vokser først og avtar så. Regresjon gir om lag

  $$f(t) = \frac{100}{1 + 9e^{-0{,}5t}}$$

  Bæreevnen er om lag $100\,\%$, som passer med at andelen ikke kan bli større.

  Vanlig feil: å velge eksponentiell modell fordi de første punktene vokser raskt. Se på hele datasettet før du velger.
- **Modell gjennom to punkter** $(0, y_0)$ og $(t_1, y_1)$: $$b = \left(\frac{y_1}{y_0}\right)^{\frac{1}{t_1}}$$

  Med bare to målinger kan du likevel lage en eksponentiell modell. Den første målingen ved $t = 0$ gir startverdien $a = y_0$. Den andre gir vekstfaktoren $b$.

  Hvorfor: modellen skal gå gjennom $(t_1, y_1)$, så $y_0 \cdot b^{t_1} = y_1$. Det gir $b^{t_1} = \frac{y_1}{y_0}$. Du tar så $t_1$-te rot på begge sider, altså opphøyer i $\frac{1}{t_1}$.

  Bruk formelen når oppgaven gir to verdier og ber om en eksponentiell modell.

  Eksempel: en vare kostet 30 kroner i 2018 og 39 kroner i 2024. Med $t = 0$ i 2018 er $t_1 = 6$, og

  $$b = \left(\frac{39}{30}\right)^{\frac{1}{6}} = 1{,}3^{\frac{1}{6}} \approx 1{,}0447$$

  Prisen har økt med om lag $4{,}5\,\%$ per år, og modellen er $f(t) = 30 \cdot 1{,}0447^t$.

  Vanlig feil: å dele $\frac{39}{30}$ på $6$ i stedet for å ta sjette rot. Det gir om lag $0{,}22$, som ville betydd at prisen synker kraftig.
- **Gjennomsnittsverdi** av $f$ på $[a, b]$: $$\bar f = \frac{1}{b - a}\int_a^b f(t)\,dt$$

  Gjennomsnittsverdien er den konstante verdien som gir samme integral over intervallet som $f$. Grafisk er integralet arealet under grafen. Gjennomsnittet er høyden på et rektangel med samme areal og bredde $b - a$.

  Bruk formelen når oppgaven spør etter gjennomsnittlig mengde, temperatur, salg eller pris over en periode, og $f$ er en kontinuerlig modell.

  Eksempel: $f(t) = 100\,e^{0{,}1t}$ på $[0, 10]$. Da er

  $$\bar f = \frac{1}{10}\int_0^{10} 100\,e^{0{,}1t}\,dt = \frac{1}{10}\Big[1000\,e^{0{,}1t}\Big]_0^{10} = 100(e - 1) \approx 171{,}8$$

  Gjennomsnittet av endepunktene, $\frac{f(0) + f(10)}{2} \approx 185{,}9$, er for høyt. Grafen krummer, så det er ikke det samme.

  Vanlig feil: å glemme å dele på lengden $b - a$. Da får du den samlede mengden, ikke gjennomsnittet.

## Nøkkelpunkter
- Velg $t$ slik oppgaven sier, for eksempel $t = 0$ i 2016. Feil nullpunkt gir feil $a$.

  Startpunktet for $t$ bestemmer hva $a$ betyr. $a$ er modellens verdi når $t = 0$. Velger du et annet nullpunkt enn oppgaven, får du en annen $a$, og tolkningen blir feil.

  Slik gjør du det:

  1. Les hvilket år eller tidspunkt som skal være $t = 0$.
  2. Regn om alle årstallene til $t$-verdier før du legger dem inn.
  3. Kontroller at $a$ ligger nær den første målingen.

  Eksempel: plastmengden er $120$ tonn i 2016 og øker med $6\,\%$ per år. Med $t = 0$ i 2016 blir årene 2016, 2019, 2022 og 2025 til $t = 0$, $3$, $6$ og $9$, og $a \approx 120$. Med $t = 0$ i 2015 blir $a \approx \frac{120}{1{,}06} \approx 113$. Det er mengden i 2015, ikke i 2016.

  Vanlig feil: å legge inn årstallene direkte. Da blir $t = 0$ år 0, og $a$ blir et meningsløst tall.
- Begrunn modellvalget: fast prosentvis vekst gir eksponentiell modell. Vekst som flater ut mot et tak gir logistisk modell.

  Oppgaven vil vite hvorfor du velger en modell, ikke bare at den passer. Begrunnelsen skal bygge på mønsteret i dataene og på situasjonen.

  Slik gjør du det:

  1. Regn ut differansene mellom verdier med like lang avstand. Er de omtrent like, passer en lineær modell.
  2. Regn ut forholdene. Er de omtrent like, passer en eksponentiell modell.
  3. Øker differansene først og avtar så, og finnes det et naturlig tak, passer en logistisk modell.

  Eksempel: bysykkeldataene $50$, $62$, $77$, $95$ har forhold om lag $1{,}24$ hver gang. Det er fast prosentvis vekst, så eksponentiell modell passer. Fiberdataene har et tak på $100\,\%$ og økninger som først vokser og så avtar. Da passer logistisk modell.

  Vanlig feil: å velge modell bare fordi den passer best på punktene. En eksponentiell modell kan passe godt på de første årene, men gi over $100\,\%$ senere.
- Gyldighetsområde: modellen gjelder i og like utenfor perioden vi har data for. Lange framskrivinger må diskuteres.

  En modell fra data er bare testet der det finnes data. Innenfor dette området og litt utenfor er den ofte god. Langt utenfor kan forholdene endre seg, og da kan modellen bomme kraftig.

  Slik diskuterer du gyldighetsområdet:

  1. Si hvilken periode dataene dekker.
  2. Si hvor langt fram prognosen går, sammenlignet med datagrunnlaget.
  3. Nevn konkrete forhold som kan endre utviklingen.

  Eksempel: plastmodellen $120 \cdot 1{,}06^t$ bygger på data fra 2016 til 2025. Den gir om lag $1558$ tonn i 2060, nesten 13 ganger så mye som i 2016. Det forutsetter at folketall, forbruk og innsamlingsvaner utvikler seg som før i 35 år. Det er lite sannsynlig, så prognosen er svært usikker.

  Vanlig feil: å skrive bare «modellen gjelder ikke langt fram». Gi en grunn som passer til situasjonen.
- En sum $\sum f(i)$ og et integral $\int f(t)\,dt$ over samme periode gir ikke samme svar. Summen bruker bare heltallsverdiene, integralet tar med alt imellom.

  Summen $\sum f(i)$ legger sammen funksjonsverdiene i heltallene, for eksempel én verdi for hvert år. Integralet $\int f(t)\,dt$ legger sammen alle verdiene i hele intervallet. For en voksende funksjon er verdiene inne i hvert år større enn verdien i starten av året. Da blir integralet større.

  Slik velger du:

  - Er $f(i)$ mengden i år $i$, bruk summen.
  - Er $f(t)$ en rate som endrer seg kontinuerlig, for eksempel tonn per år, bruk integralet.

  Eksempel: $f(t) = 100 \cdot 1{,}1^t$. Summen over tre år er $f(0) + f(1) + f(2) = 100 + 110 + 121 = 331$. Integralet over de samme tre årene er

  $$\int_0^3 100 \cdot 1{,}1^t\,dt = \frac{100\left(1{,}1^3 - 1\right)}{\ln 1{,}1} \approx 347{,}3$$

  Merk at summen fra $i = 0$ til $i = 2$ svarer til integralet fra $0$ til $3$. Hvert ledd dekker ett helt år.

  Vanlig feil: å tro at summen og integralet alltid gir samme svar. Forskjellen er størst når funksjonen endrer seg mye innenfor hvert år.

## Eksamensoppgaver
### eksamen-1: Eksponentiell modell, sum og integral
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING
- regel: eksponentiell-regresjon, gjennomsnittsverdi

#### a)
Tabellen viser hvor mange tonn plast en kommune samlet inn per år.

| År | 2016 | 2019 | 2022 | 2025 |
|---|---|---|---|---|
| Tonn per år | 120,0 | 142,9 | 170,2 | 202,7 |

Bruk en modell $N(t) = A_0 \cdot k^t$, der $t$ er antall år etter 2016. Bestem $A_0$ og $k$, og gi en praktisk tolkning av begge.

##### Hint
Legg inn $t = 0, 3, 6, 9$ og bruk eksponentiell regresjon.

##### Løsning
Regresjon gir $A_0 \approx 120$ og $k \approx 1{,}06$, så $N(t) = 120 \cdot 1{,}06^t$.

$A_0 = 120$: kommunen samlet inn omtrent 120 tonn plast i 2016. $k = 1{,}06$: mengden økte med omtrent 6 % per år.

#### b)
Regn ut $$S = \sum_{x=0}^{4} N(x) \qquad\text{og}\qquad I = \int_0^5 N(t)\,dt$$ Forklar hvorfor de to uttrykkene gir ulike svar.

##### Hint
Bruk CAS. Tenk på hvilke verdier av $N$ som er med i summen, og hvilke som er med i integralet.

##### Løsning
$$S = N(0) + N(1) + \dots + N(4) \approx 676{,}5 \qquad I \approx 696{,}5$$
Summen legger sammen fem verdier, én for hvert helt år fra 2016 til 2020. Integralet tar med alle verdiene mellom $t = 0$ og $t = 5$. Siden $N$ vokser, er verdiene inne i hvert år større enn verdien i starten av året, så $I > S$.

#### c)
Bruk integrasjon til å bestemme gjennomsnittlig innsamlet mengde per år i perioden fra og med 2016 til og med 2025.

##### Hint
Perioden er 10 år, altså fra $t = 0$ til $t = 10$. Del integralet på lengden av intervallet.

##### Løsning
$$\frac{1}{10}\int_0^{10} 120 \cdot 1{,}06^t\,dt \approx 162{,}9$$
I gjennomsnitt samlet kommunen inn omtrent 163 tonn plast per år.

##### Svar
tall: 162,9 ± 0,5

## Øvingsoppgaver
### oving-4: Eksponentiell modell gjennom to punkter
- nivå: middels
- regel: modell-gjennom-to-punkter

#### a)
En by hadde 2400 elbiler i 2020 og 3100 elbiler i 2025. Lag en eksponentiell modell $N(t) = a \cdot b^t$, der $t$ er antall år etter 2020. Hva sier modellen om antallet i 2032, og hvor mye stoler du på svaret?

##### Hint
$a = 2400$. Bruk $N(5) = 3100$ til å finne $b$.

##### Løsning
$$2400 \cdot b^5 = 3100 \quad\Rightarrow\quad b = \left(\frac{3100}{2400}\right)^{\frac{1}{5}} \approx 1{,}0525$$
$$N(t) = 2400 \cdot 1{,}0525^t \qquad N(12) \approx 4436$$
Modellen gir omtrent 4400 elbiler i 2032, en vekst på omtrent 5,3 % per år. Svaret bygger på bare to datapunkter og en framskriving på 7 år. Politikk og priser kan endre veksten, så svaret er usikkert.

## Flervalg
### flervalg-1
- regel: eksponentiell-regresjon

Eksponentiell regresjon gir modellen $f(t) = 50 \cdot 1{,}113^t$ for antall utlån, i tusen, $t$ år etter start. Hva betyr tallet $1{,}113$?

- [x] Utlånet øker med om lag $11{,}3\,\%$ per år.
  Riktig. Vekstfaktoren $1{,}113$ gir $(1{,}113 - 1) \cdot 100 = 11{,}3\,\%$ vekst per år.
- [ ] Utlånet øker med om lag $1{,}113\,\%$ per år.
  Du har lest vekstfaktoren som en prosent. Veksten er den delen som er over $1$: $0{,}113 = 11{,}3\,\%$.
- [ ] Utlånet øker med om lag $111{,}3\,\%$ per år.
  $1{,}113$ betyr at utlånet hvert år er $111{,}3\,\%$ av året før. Økningen er $11{,}3\,\%$.
- [ ] Utlånet øker med om lag $1113$ per år.
  $b$ er en faktor du ganger med, ikke et antall som legges til. Økningen er $11{,}3\,\%$ per år.

### flervalg-2
- regel: eksponentiell-regresjon

En størrelse måles hvert år og er $40$, $48$, $57{,}6$ og $69{,}12$. Hvilken modell passer best, og hvorfor?

- [x] Eksponentiell, fordi forholdet mellom to påfølgende verdier er $1{,}2$ hver gang.
  Riktig. $\frac{48}{40} = \frac{57{,}6}{48} = \frac{69{,}12}{57{,}6} = 1{,}2$. Fast forhold betyr fast prosentvis vekst, her $20\,\%$ per år.
- [ ] Lineær, fordi verdiene øker hvert år.
  En lineær modell krever at differansene er like. Her er de $8$, $9{,}6$ og $11{,}52$, så de vokser.
- [ ] Logistisk, fordi verdiene øker raskt.
  En logistisk modell krever at økningene først blir større og så mindre mot et tak. Her blir økningene stadig større.
- [ ] Eksponentiell, fordi differansene er like.
  Modellen er riktig, men grunnen er feil. Differansene er $8$, $9{,}6$ og $11{,}52$. Det er forholdene som er like.

### flervalg-3
- regel: logistisk-regresjon

Andelen husstander med en tjeneste, i prosent, er $5$, $12$, $26$, $45$, $60$ og $68$ ved $t = 0, 1, 2, 3, 4, 5$. Hvilken modell passer best?

- [x] Logistisk, fordi økningene først blir større og så mindre.
  Riktig. Økningene er $7$, $14$, $19$, $15$ og $8$. De vokser og avtar så, og en andel har et naturlig tak.
- [ ] Eksponentiell, fordi verdiene vokser raskt i starten.
  Se på hele datasettet. De siste økningene avtar, og en eksponentiell modell ville gitt over $100\,\%$ etter hvert.
- [ ] Lineær, fordi verdiene øker hvert år.
  En lineær modell krever like økninger. Her varierer økningene fra $7$ til $19$.
- [ ] Eksponentiell, fordi andelen ikke kan bli større enn $100\,\%$.
  Et tak er nettopp grunnen til å velge en logistisk modell. En eksponentiell modell vokser uten grense.

### flervalg-4
- regel: modell-gjennom-to-punkter

En størrelse er $500$ i 2020 og $800$ i 2028. Du lager modellen $f(t) = 500 \cdot b^t$ med $t$ = antall år etter 2020. Hva er $b$?

- [x] $b = \left(\frac{800}{500}\right)^{\frac{1}{8}} \approx 1{,}061$
  Riktig. $500 \cdot b^8 = 800$ gir $b^8 = 1{,}6$, og åttende rot gir $b = 1{,}6^{\frac{1}{8}} \approx 1{,}061$.
- [ ] $b = \frac{1{,}6}{8} = 0{,}2$
  Du har delt på $8$ i stedet for å ta åttende rot. $b = 0{,}2$ ville betydd at størrelsen synker kraftig.
- [ ] $b = 1{,}6^8 \approx 42{,}9$
  Du har opphøyd i $8$. Du skal opphøye i $\frac{1}{8}$, altså ta åttende rot.
- [ ] $b = 1{,}075$
  Du har delt den samlede økningen på $60\,\%$ jevnt på 8 år. Det er lineær tenkning. Ved eksponentiell vekst er $b = 1{,}6^{\frac{1}{8}} \approx 1{,}061$.

### flervalg-5
- regel: gjennomsnittsverdi

Hva er gjennomsnittsverdien til $f(t) = 3t^2 + 2$ på intervallet $[0, 4]$?

- [x] $18$
  Riktig. $\int_0^4 \left(3t^2 + 2\right)dt = \Big[t^3 + 2t\Big]_0^4 = 72$, og $\frac{72}{4} = 18$.
- [ ] $72$
  Det er integralet. Du må dele på lengden av intervallet, $4 - 0 = 4$.
- [ ] $26$
  Det er gjennomsnittet av endepunktene, $\frac{f(0) + f(4)}{2} = \frac{2 + 50}{2}$. Grafen krummer, så du må bruke integralet.
- [ ] $14$
  Det er verdien i midtpunktet, $f(2)$. Grafen krummer, så den er ikke lik gjennomsnittsverdien. Bruk integralet.

### flervalg-6
- regel: gjennomsnittsverdi

En temperatur er $f(t) = 200e^{0{,}05t}$ grader. Omtrent hva er gjennomsnittsverdien på $[0, 10]$?

- [x] Omtrent $259{,}5$
  Riktig. $\frac{1}{10}\int_0^{10} 200e^{0{,}05t}\,dt = \frac{1}{10}\Big[4000e^{0{,}05t}\Big]_0^{10} = 400\left(e^{0{,}5} - 1\right) \approx 259{,}5$.
- [ ] Omtrent $2595$
  Det er integralet. Du har glemt å dele på lengden av intervallet, $10$.
- [ ] Omtrent $264{,}9$
  Det er gjennomsnittet av endepunktene, $\frac{f(0) + f(10)}{2}$. Grafen krummer, så det blir for høyt.
- [ ] Omtrent $256{,}8$
  Det er verdien i midtpunktet, $f(5)$. Grafen krummer, så det er ikke gjennomsnittsverdien.

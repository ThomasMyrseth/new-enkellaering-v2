---
tittel: Logistisk vekst
rekkefølge: 2
---
Logistisk vekst starter nesten eksponentielt, men flater ut mot en øvre grense $B$, bæreevnen. Veksten er størst når størrelsen er halvveis til bæreevnen. Det er vendepunktet på grafen.

## Regler
- **Logistisk modell** (bæreevne $B$, $a > 0$, $k > 0$): $$f(t) = \frac{B}{1 + a\,e^{-kt}}$$

  En logistisk modell beskriver vekst som har en øvre grense. $B$ er bæreevnen, den største verdien modellen kan nå. $a$ bestemmer hvor langt under $B$ vi starter. $k$ bestemmer hvor fort veksten går.

  Hvorfor grafen flater ut: når $t$ blir stor, går $e^{-kt}$ mot $0$. Da går nevneren mot $1$, og $f(t)$ nærmer seg $B$. I starten er $a\,e^{-kt}$ stor, og veksten ligner eksponentiell vekst.

  Bruk modellen når noe vokser raskt først og så bremses av en grense, for eksempel salg av et nytt produkt, brukere av en app eller en dyrebestand.

  Eksempel: en app har $f(t) = \frac{600}{1 + 29e^{-0{,}25t}}$ tusen brukere etter $t$ uker. Etter 10 uker er

  $$f(10) = \frac{600}{1 + 29e^{-2{,}5}} \approx 177$$

  tusen brukere. På lang sikt nærmer antallet seg $600$ tusen.

  Vanlig feil: å tro at $B$ er startverdien. $B$ er grenseverdien når $t$ blir stor.
- **Startverdi**: $$f(0) = \frac{B}{1 + a}$$

  Startverdien er verdien når $t = 0$. Siden $e^0 = 1$, blir nevneren $1 + a$.

  Bruk formelen til å lese av startverdien, eller til å finne $a$ når startverdien er kjent. Løst for $a$ gir den $a = \frac{B}{f(0)} - 1$.

  Eksempel: appen med $f(t) = \frac{600}{1 + 29e^{-0{,}25t}}$ starter med

  $$f(0) = \frac{600}{1 + 29} = 20$$

  tusen brukere. Motsatt: har en modell $B = 800$ og startverdi $40$, er $a = \frac{800}{40} - 1 = 19$.

  Vanlig feil: å skrive $f(0) = \frac{B}{a}$. Husk $1$-tallet i nevneren. $\frac{600}{29}$ er om lag $20{,}7$, ikke $20$.
- **Størst vekstfart** (vendepunktet, der $f(t) = \frac{B}{2}$): $$t = \frac{\ln a}{k}$$

  Den logistiske grafen har ett vendepunkt. Der er vekstfarten størst, og der er $f(t)$ akkurat halvparten av bæreevnen. Formelen gir tidspunktet for vendepunktet.

  Hvorfor: sett $f(t) = \frac{B}{2}$. Da er $1 + a\,e^{-kt} = 2$, altså $a\,e^{-kt} = 1$. Det gir $e^{kt} = a$ og $t = \frac{\ln a}{k}$.

  Bruk formelen når oppgaven spør når veksten er størst. Du slipper å derivere to ganger.

  Eksempel: for appen er $a = 29$ og $k = 0{,}25$:

  $$t = \frac{\ln 29}{0{,}25} \approx 13{,}5$$

  Brukertallet vokser raskest etter om lag 13,5 uker. Da har appen $300$ tusen brukere.

  Vanlig feil: å regne ut $\ln\left(\frac{a}{k}\right)$. Det er $\ln a$ som skal deles på $k$.
- **Den største vekstfarten**: $$f'\left(\frac{\ln a}{k}\right) = \frac{kB}{4}$$

  Den største vekstfarten er $\frac{kB}{4}$. Det er stigningstallet til grafen i vendepunktet.

  Hvorfor: i vendepunktet er $f = \frac{B}{2}$. Setter du det inn i $f' = k \cdot f\left(1 - \frac{f}{B}\right)$, får du $k \cdot \frac{B}{2} \cdot \frac{1}{2} = \frac{kB}{4}$.

  Bruk formelen når oppgaven spør hvor raskt størrelsen vokser når veksten er størst.

  Eksempel: for appen er

  $$f'\left(\frac{\ln 29}{0{,}25}\right) = \frac{0{,}25 \cdot 600}{4} = 37{,}5$$

  Tolkning: når veksten er størst, får appen om lag $37{,}5$ tusen nye brukere per uke.

  Vanlig feil: å svare med $f(t)$ i vendepunktet, altså $\frac{B}{2} = 300$. Det er antallet brukere, ikke hvor fort antallet øker.
- **Vekstfarten uttrykt ved $f$**: $$f'(t) = k \cdot f(t)\left(1 - \frac{f(t)}{B}\right)$$

  Formelen sier at vekstfarten er produktet av to faktorer. $k \cdot f(t)$ betyr at mange gir rask vekst, som ved eksponentiell vekst. $1 - \frac{f(t)}{B}$ er andelen av bæreevnen som er ledig. Den bremser veksten når $f$ nærmer seg $B$.

  Når $f$ er liten, er $1 - \frac{f}{B} \approx 1$, og veksten er nesten eksponentiell. Når $f$ er nær $B$, er den andre faktoren nær $0$, og veksten stopper nesten opp.

  Bruk formelen når du kjenner størrelsen, men ikke tidspunktet.

  Eksempel: appen har $k = 0{,}25$ og $B = 600$. Med $150$ tusen brukere er

  $$f' = 0{,}25 \cdot 150 \cdot \left(1 - \frac{150}{600}\right) \approx 28{,}1$$

  tusen nye brukere per uke. Med $300$ tusen er det $37{,}5$, og med $540$ tusen bare $13{,}5$.

  Vanlig feil: å sette inn tiden $t$ der det skal stå funksjonsverdien $f(t)$.

## Nøkkelpunkter
- Les av modellen: $B$ er grenseverdien når $t \to \infty$, og $\frac{B}{1 + a}$ er startverdien.

  Du kan lese av de viktigste egenskapene direkte fra formelen, uten å regne. Det gir et raskt overblikk og en kontroll på svarene senere.

  Slik gjør du det:

  1. Bæreevnen $B$ er telleren. Den er grenseverdien når $t \to \infty$.
  2. Startverdien er $\frac{B}{1 + a}$.
  3. Tallet $k$ står i eksponenten med minus foran. Stor $k$ gir rask vekst.

  Eksempel: $f(t) = \frac{5000}{1 + 99e^{-0{,}3t}}$ har bæreevne $5000$ og startverdi $\frac{5000}{100} = 50$. Vendepunktet kommer ved $f = 2500$.

  Bruk avlesningen til å svare på spørsmål som «hva skjer på lang sikt?». Svaret er at $f(t)$ nærmer seg $B$, men aldri når den.

  Vanlig feil: å si at $f(t)$ blir lik $B$ etter en stund. $a\,e^{-kt}$ er alltid positiv, så $f(t)$ er alltid mindre enn $B$.
- «Når økte salget raskest?» betyr vendepunktet. Finn det med $f''(t) = 0$ i CAS, eller med $t = \frac{\ln a}{k}$.

  Spørsmålet gjelder vekstfarten, altså $f'$. Den er størst der $f'$ har toppunkt. Det er der $f''$ skifter fortegn, i vendepunktet til $f$.

  Slik gjør du det:

  1. På del 2: definer $f$ i CAS og løs $f''(t) = 0$. Eller bruk $t = \frac{\ln a}{k}$ direkte.
  2. Spør oppgaven også hvor raskt, regn ut $f'$ i dette tidspunktet, eller bruk $\frac{kB}{4}$.
  3. Svar med tid og enhet, og eventuelt vekstfart med enhet.

  Eksempel: appen har $f(t) = \frac{600}{1 + 29e^{-0{,}25t}}$ tusen brukere etter $t$ uker. Det gir $t = \frac{\ln 29}{0{,}25} \approx 13{,}5$ og $f'(13{,}5) \approx 37{,}5$. Svar: «Brukertallet økte raskest etter om lag 13,5 uker. Da økte det med om lag 37,5 tusen brukere per uke.»

  Vanlig feil: å løse $f'(t) = 0$. Den logistiske funksjonen vokser hele tiden, så $f'$ er aldri null.
- Når $f(t)$ er en rate (enheter per uke), er det samlede salget $\int_0^x f(t)\,dt$.

  Les enheten nøye. Er $f(t)$ antall solgte enheter per uke, er det en rate. Da sier $f(t)$ hvor mye som selges akkurat i uke $t$, ikke hvor mye som er solgt til sammen. Det samlede salget finner du ved å integrere raten.

  Slik gjør du det: sett opp $\int_0^x f(t)\,dt$ og regn ut med CAS. Skal du finne når det samlede salget passerer en grense, løser du $\int_0^x f(t)\,dt = G$ for $x$.

  Eksempel: salget er $f(t) = \frac{600}{1 + 29e^{-0{,}25t}}$ enheter per uke. De første 10 ukene selges

  $$\int_0^{10} \frac{600}{1 + 29e^{-0{,}25t}}\,dt \approx 760$$

  enheter.

  Vanlig feil: å svare med $f(10) \approx 177$. Det er salget per uke i uke 10, ikke det samlede salget.
- Lager du en ny modell fra opplysninger, bruk $B$, startverdien og tidspunktet for størst vekst til å finne $a$ og $k$.

  En logistisk modell har tre konstanter: $B$, $a$ og $k$. Tre opplysninger er nok til å bestemme dem. Den vanligste kombinasjonen er bæreevnen, startverdien og tidspunktet for størst vekst.

  Slik gjør du det:

  1. $B$ er den øvre grensen fra teksten.
  2. Startverdien gir $a$: $\frac{B}{1 + a} = f(0)$, altså $a = \frac{B}{f(0)} - 1$.
  3. Tidspunktet $t_v$ for størst vekst gir $k$: $\frac{\ln a}{k} = t_v$, altså $k = \frac{\ln a}{t_v}$.

  Eksempel: en bestand har bæreevne $2000$, starter på $50$ og vokser raskest etter 8 år. Da er $a = \frac{2000}{50} - 1 = 39$ og $k = \frac{\ln 39}{8} \approx 0{,}458$:

  $$f(t) = \frac{2000}{1 + 39e^{-0{,}458t}}$$

  Vanlig feil: å finne $k$ før $a$. Du trenger $a$ for å regne ut $k$.
- Se figuren [Logistisk vekst](kb:s2/vekstmodeller/figur/logistisk-vekst) for hvordan $B$, $a$ og $k$ endrer grafen.

  Figuren viser grafen til $f(t) = \frac{B}{1 + a\,e^{-kt}}$ for $t$ fra $0$ til $60$. Med tre glidere endrer du $B$ fra 200 til 1000, $a$ fra 2 til 200 og $k$ fra $0{,}05$ til $0{,}6$. Det oransje punktet er vendepunktet. Under grafen står tidspunktet $\frac{\ln a}{k}$ og den største vekstfarten $\frac{kB}{4}$.

  Slik bruker du den:

  1. Start med $B = 1000$, $a = 50$ og $k = 0{,}20$. Vendepunktet er ved $t \approx 19{,}6$, og den største vekstfarten er $50{,}0$.
  2. Endre $B$. Grafen flater ut på et annet nivå, men vendepunktet kommer til samme tid. $B$ finnes ikke i $\frac{\ln a}{k}$.
  3. Sett $a = 200$. Startverdien blir lavere, og vendepunktet flytter seg til $t \approx 26{,}5$.
  4. Sett $B = 1000$, $a = 50$ og $k = 0{,}40$. Grafen blir brattere, vendepunktet kommer ved $t \approx 9{,}8$, og den største vekstfarten blir $100$.

  Ligger vendepunktet etter $t = 60$, vises ikke punktet. Det skjer for eksempel med $a = 200$ og $k = 0{,}05$.

  Vanlig feil: å tro at større $B$ gir senere vendepunkt. Det er bare $a$ og $k$ som bestemmer når vendepunktet kommer.

## Eksamensoppgaver
### eksamen-2: Salg av et nytt produkt
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING
- regel: storst-vekstfart, den-storste-vekstfarten, logistisk-modell

#### a)
En nettbutikk startet å selge en ny vare. Antall solgte enheter per uke $t$ uker etter salgsstart er modellert ved $$f(t) = \frac{900}{1 + 30e^{-0{,}15t}}$$ Når økte salget raskest ifølge modellen, og hvor raskt økte det da?

##### Hint
Salget øker raskest i vendepunktet. Bruk $t = \frac{\ln a}{k}$, eller løs $f''(t) = 0$ i CAS.

##### Løsning
$$t = \frac{\ln 30}{0{,}15} \approx 22{,}7 \qquad f'(22{,}7) = \frac{0{,}15 \cdot 900}{4} = 33{,}75$$
Etter omtrent 22,7 uker økte salget raskest, med omtrent 34 enheter per uke per uke.

##### Svar
[t (uker)] tall: 22,7 ± 0,1
[vekstfart] tall: 33,75 ± 0,5

#### b)
Hvor lang tid gikk det før det samlede salget passerte 3000 enheter?

##### Hint
Samlet salg de første $x$ ukene er $\int_0^x f(t)\,dt$. Løs likningen med CAS.

##### Løsning
$$\int_0^x \frac{900}{1 + 30e^{-0{,}15t}}\,dt = 3000 \quad\Rightarrow\quad x \approx 20{,}3$$
Det samlede salget passerte 3000 enheter etter omtrent 20 uker.

##### Svar
tall: 20,3 ± 0,3

#### c)
Det første året (52 uker) var inntekten fra varen 1 500 000 kroner. Hvilken pris solgte butikken varen for?

##### Hint
Finn hvor mange enheter som ble solgt de første 52 ukene, og del inntekten på antallet.

##### Løsning
$$\int_0^{52} f(t)\,dt \approx 26\,269$$
$$\text{pris} = \frac{1\,500\,000}{26\,269} \approx 57$$
Butikken solgte varen for omtrent 57 kroner per enhet.

##### Svar
tall: 57 ± 0,5

### eksamen-3: Lansering av et alarmsystem
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2025_v%C3%A5r_L%C3%98SNING
- regel: logistisk-modell, startverdi, storst-vekstfart

#### a)
Et firma lanserer et nytt alarmsystem i en region med 1 500 000 husstander. Antall husstander med systemet $t$ uker etter lanseringen er modellert ved $$B(t) = \frac{1\,200\,000}{1 + 400e^{-0{,}06t}}$$ Hvor lang tid tar det før halvparten av husstandene har systemet?

##### Hint
Halvparten av husstandene er 750 000. Løs $B(t) = 750\,000$.

##### Løsning
$$\frac{1\,200\,000}{1 + 400e^{-0{,}06t}} = 750\,000 \quad\Rightarrow\quad 400e^{-0{,}06t} = 0{,}6 \quad\Rightarrow\quad t = \frac{\ln \frac{400}{0{,}6}}{0{,}06} \approx 108{,}4$$
Det tar omtrent 108 uker.

##### Svar
tall: 108,4 ± 0,5

#### b)
Bestem $B'(40)$, og gi en praktisk tolkning av svaret.

##### Hint
Deriver med CAS. Enheten er husstander per uke.

##### Løsning
CAS gir $B'(40) \approx 1879$. Etter 40 uker får omtrent 1900 nye husstander systemet per uke.

#### c)
En konkurrent lanserer samtidig. Firmaet antar nå at

- de totalt får solgt systemet til 800 000 husstander
- 5 000 husstander har systemet ved lanseringen
- flest nye husstander kjøper systemet i uke 70.

Lag en ny logistisk modell $F$ for antall husstander med systemet etter $t$ uker.

##### Hint
$B = 800\,000$. Bruk $F(0) = \frac{B}{1 + a}$ til å finne $a$, og $\frac{\ln a}{k} = 70$ til å finne $k$.

##### Løsning
$$\frac{800\,000}{1 + a} = 5000 \quad\Rightarrow\quad a = 159$$
$$\frac{\ln 159}{k} = 70 \quad\Rightarrow\quad k = \frac{\ln 159}{70} \approx 0{,}0724$$
$$F(t) = \frac{800\,000}{1 + 159e^{-0{,}0724t}}$$

##### Svar
[a] tall: 159
[k] tall: 0,0724 ± 0,0001

## Øvingsoppgaver
### oving-2: Når passerer bestanden 1500?
- nivå: middels
- regel: startverdi, logistisk-modell

#### a)
En bestand er modellert ved $f(t) = \frac{2000}{1 + 19e^{-0{,}4t}}$, der $t$ er antall år. Bestem startverdien og bæreevnen, og finn når bestanden passerer 1500.

##### Hint
Sett inn $t = 0$. Bæreevnen er telleren. Løs $f(t) = 1500$ ved å isolere $e^{-0{,}4t}$.

##### Løsning
$f(0) = \frac{2000}{20} = 100$, og bæreevnen er 2000.
$$\frac{2000}{1 + 19e^{-0{,}4t}} = 1500 \quad\Rightarrow\quad 1 + 19e^{-0{,}4t} = \frac{4}{3} \quad\Rightarrow\quad e^{-0{,}4t} = \frac{1}{57}$$
$$t = \frac{\ln 57}{0{,}4} \approx 10{,}1$$
Bestanden passerer 1500 etter omtrent 10 år.

##### Svar
[startverdi] tall: 100
[bæreevne] tall: 2000
[t (år)] tall: 10,1 ± 0,1

### oving-3: Vis formelen for vekstfarten
- nivå: vanskelig
- regel: vekstfarten-uttrykt-ved-f, den-storste-vekstfarten, storst-vekstfart

#### a)
Vis at $f(t) = \frac{B}{1 + a\,e^{-kt}}$ oppfyller $$f'(t) = k \cdot f(t)\left(1 - \frac{f(t)}{B}\right)$$

##### Hint
Deriver $f(t) = B\left(1 + a\,e^{-kt}\right)^{-1}$ med kjerneregelen. Skriv så $1 - \frac{f}{B}$ som én brøk.

##### Løsning
$$f'(t) = -B\left(1 + a\,e^{-kt}\right)^{-2} \cdot \left(-ak\,e^{-kt}\right) = \frac{Bak\,e^{-kt}}{\left(1 + a\,e^{-kt}\right)^2}$$
$$1 - \frac{f(t)}{B} = 1 - \frac{1}{1 + a\,e^{-kt}} = \frac{a\,e^{-kt}}{1 + a\,e^{-kt}}$$
$$k \cdot f(t)\left(1 - \frac{f(t)}{B}\right) = k \cdot \frac{B}{1 + a\,e^{-kt}} \cdot \frac{a\,e^{-kt}}{1 + a\,e^{-kt}} = f'(t)$$

#### b)
Bruk resultatet til å forklare at vekstfarten er størst når $f(t) = \frac{B}{2}$, og at den største vekstfarten er $\frac{kB}{4}$.

##### Hint
Se på $g(y) = k\,y\left(1 - \frac{y}{B}\right)$ som en funksjon av $y = f(t)$. Hvor har en slik andregradsfunksjon toppunkt?

##### Løsning
$g(y) = ky - \frac{k}{B}y^2$ er en andregradsfunksjon med toppunkt der
$$g'(y) = k - \frac{2k}{B}y = 0 \quad\Rightarrow\quad y = \frac{B}{2}$$
$$g\left(\frac{B}{2}\right) = k \cdot \frac{B}{2} \cdot \frac{1}{2} = \frac{kB}{4}$$

## Flervalg
### flervalg-1
- regel: logistisk-modell

En bestand er modellert ved $f(t) = \frac{5000}{1 + 99e^{-0{,}3t}}$. Hva skjer med bestanden på lang sikt ifølge modellen?

- [x] Den nærmer seg 5000, men når aldri helt opp.
  Riktig. $e^{-0{,}3t} \to 0$, så nevneren går mot $1$ og $f(t) \to 5000$. Siden $99e^{-0{,}3t} > 0$, er $f(t)$ alltid litt mindre enn 5000.
- [ ] Den blir lik 5000 etter en stund og holder seg der.
  $99e^{-0{,}3t}$ blir aldri null, så nevneren er alltid større enn $1$. $f(t)$ nærmer seg 5000, men når aldri helt opp.
- [ ] Den vokser uten grense.
  Det gjelder eksponentiell vekst. I en logistisk modell er telleren $B = 5000$ en øvre grense.
- [ ] Den nærmer seg 50.
  50 er startverdien, $f(0) = \frac{5000}{1 + 99}$. På lang sikt nærmer bestanden seg bæreevnen $B = 5000$.

### flervalg-2
- regel: startverdi

En app har $f(t) = \frac{600}{1 + 29e^{-0{,}25t}}$ tusen brukere etter $t$ uker. Hvor mange brukere har appen ved start?

- [x] $20$ tusen
  Riktig. $e^0 = 1$, så $f(0) = \frac{600}{1 + 29} = 20$.
- [ ] Omtrent $20{,}7$ tusen
  Du har regnet $\frac{600}{29}$ og glemt $1$-tallet i nevneren. $f(0) = \frac{B}{1 + a}$.
- [ ] $600$ tusen
  600 er bæreevnen, grenseverdien når $t$ blir stor. Startverdien er $f(0)$.
- [ ] $300$ tusen
  300 er halve bæreevnen. Det er antallet i vendepunktet, ikke ved start.

### flervalg-3
- regel: startverdi

En logistisk modell $f(t) = \frac{800}{1 + a\,e^{-kt}}$ har startverdi $40$. Hva er $a$?

- [x] $a = 19$
  Riktig. $\frac{800}{1 + a} = 40$ gir $1 + a = 20$, så $a = 19$.
- [ ] $a = 20$
  $20$ er hele nevneren $1 + a$. Du må trekke fra $1$: $a = \frac{800}{40} - 1 = 19$.
- [ ] $a = \frac{1}{20}$
  Du har snudd brøken. $1 + a = \frac{800}{40} = 20$, ikke $\frac{40}{800}$.
- [ ] $a = 760$
  Du har regnet $800 - 40$. Startverdien er $\frac{B}{1 + a}$, så du må dele: $1 + a = \frac{800}{40}$.

### flervalg-4
- regel: storst-vekstfart

Salget er $f(t) = \frac{900}{1 + 30e^{-0{,}15t}}$ enheter per uke. Når øker salget raskest?

- [x] Etter omtrent $22{,}7$ uker
  Riktig. $t = \frac{\ln a}{k} = \frac{\ln 30}{0{,}15} \approx 22{,}7$.
- [ ] Etter omtrent $5{,}3$ uker
  Du har regnet $\ln\left(\frac{30}{0{,}15}\right) = \ln 200$. Det er $\ln a$ som skal deles på $k$.
- [ ] Etter $200$ uker
  Du har glemt logaritmen og regnet $\frac{30}{0{,}15}$. Riktig er $\frac{\ln 30}{0{,}15}$.
- [ ] Etter omtrent $0{,}51$ uker
  Du har ganget $\ln 30$ med $k$. Du skal dele: $\frac{\ln 30}{0{,}15}$.

### flervalg-5
- regel: den-storste-vekstfarten

En app har $f(t) = \frac{600}{1 + 29e^{-0{,}25t}}$ tusen brukere etter $t$ uker. Hva er den største vekstfarten?

- [x] $37{,}5$ tusen brukere per uke
  Riktig. $\frac{kB}{4} = \frac{0{,}25 \cdot 600}{4} = 37{,}5$.
- [ ] $300$ tusen brukere per uke
  $\frac{B}{2} = 300$ er antallet brukere i vendepunktet, ikke hvor fort antallet øker.
- [ ] $150$ tusen brukere per uke
  Du har glemt å dele på $4$. Den største vekstfarten er $\frac{kB}{4}$.
- [ ] $75$ tusen brukere per uke
  Du har delt på $2$. I vendepunktet er $f = \frac{B}{2}$ og $1 - \frac{f}{B} = \frac{1}{2}$, så vekstfarten blir $k \cdot \frac{B}{2} \cdot \frac{1}{2} = \frac{kB}{4}$.

### flervalg-6
- regel: vekstfarten-uttrykt-ved-f

En logistisk modell har $k = 0{,}25$ og $B = 600$. Hvor fort vokser den når $f(t) = 150$?

- [x] Omtrent $28{,}1$ per tidsenhet
  Riktig. $f' = 0{,}25 \cdot 150 \cdot \left(1 - \frac{150}{600}\right) = 37{,}5 \cdot 0{,}75 \approx 28{,}1$.
- [ ] $37{,}5$ per tidsenhet
  Du har bare regnet $k \cdot f = 0{,}25 \cdot 150$. Du må også gange med bremsefaktoren $1 - \frac{f}{B} = 0{,}75$.
- [ ] Omtrent $9{,}4$ per tidsenhet
  Du har ganget med $\frac{f}{B} = 0{,}25$. Bremsefaktoren er $1 - \frac{f}{B} = 0{,}75$.
- [ ] $112{,}5$ per tidsenhet
  Du har satt inn $B = 600$ der det skal stå $f(t) = 150$ i den første faktoren. Riktig er $k \cdot f(t) \cdot \left(1 - \frac{f(t)}{B}\right)$.

### flervalg-7
- regel: storst-vekstfart

I modellen $f(t) = \frac{B}{1 + a\,e^{-kt}}$ dobles bæreevnen $B$, mens $a$ og $k$ er uendret. Hva skjer med tidspunktet der veksten er størst?

- [x] Det er uendret.
  Riktig. Tidspunktet er $t = \frac{\ln a}{k}$, og $B$ er ikke med i formelen.
- [ ] Det kommer dobbelt så sent.
  $B$ finnes ikke i $t = \frac{\ln a}{k}$. Bare $a$ og $k$ bestemmer når vendepunktet kommer.
- [ ] Det kommer halvparten så sent.
  $B$ finnes ikke i $t = \frac{\ln a}{k}$. Det som endrer seg, er den største vekstfarten $\frac{kB}{4}$, som dobles.
- [ ] Det kommer tidligere, fordi startverdien blir større.
  Startverdien $\frac{B}{1 + a}$ dobles, men det gjør også grensen. Tidspunktet $\frac{\ln a}{k}$ er det samme.

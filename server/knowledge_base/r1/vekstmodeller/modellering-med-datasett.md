---
tittel: Modellering med reelle datasett
rekkefølge: 3
---
Å modellere betyr å velge en funksjonstype som passer dataene og situasjonen, tilpasse den med regresjon og så bruke modellen til å svare på spørsmål. Derivasjon gir vekstfarten i modellen.

## Regler
- **Lineær modell** (fast endring per tidsenhet): $$f(x) = ax + b$$

  $a$ er stigningstallet, altså hvor mye størrelsen endrer seg per tidsenhet. $b$ er verdien ved $x = 0$. Grafen er en rett linje. Du kjenner igjen lineære data på at differansen mellom påfølgende verdier er den samme, når $x$ øker med like store steg.

  Eksempel: Et lys er 20 cm og brenner ned $1{,}5$ cm per time. Da er $f(x) = -1{,}5x + 20$. Lyset er brent ned når $f(x) = 0$:

  $$x = \frac{20}{1{,}5} \approx 13{,}3 \text{ timer}$$

  Vanlig feil: å glemme at stegene i tabellen kan være ulike, som $0, 10, 20, 40$. Da må du dele differansen på steglengden før du sammenligner.
- **Eksponentiell modell** (fast prosentvis endring): $$f(x) = a \cdot b^{x}$$

  Ved fast prosentvis endring blir størrelsen ganget med samme faktor $b$ hver tidsenhet. Forholdet mellom påfølgende verdier er da konstant. Grafen krummer: den blir brattere og brattere ved vekst, og flater ut mot 0 ved nedgang. Med regresjon i GeoGebra finner du $a$ og $b$ fra dataene.

  Eksempel: En bakteriekultur måles til 500, 600, 720 og 864 én time etter hverandre. Forholdet er $1{,}2$ hver gang, så

  $$f(x) = 500 \cdot 1{,}2^x$$

  Veksten er 20 % per time.

  Vanlig feil: å se på differansene og velge lineær modell fordi tallene øker jevnt i starten.
- **Logistisk modell** (vekst som flater ut mot en øvre grense): $$f(x) = \frac{C}{1 + a\,e^{-kx}}$$

  Bruk denne når veksten først tar seg opp og så avtar, fordi det finnes en naturlig øvre grense. I dataene ser du det på at differansene først blir større og så mindre igjen. Logistisk regresjon gir $C$, $a$ og $k$. Sjekk at $C$ passer med situasjonen.

  Eksempel: Dataene 10, 30, 80, 150, 190 og 198 har differansene 20, 50, 70, 40 og 8. Veksten øker og avtar igjen, og verdiene ser ut til å flate ut litt over 200. En logistisk modell passer.

  Vanlig feil: å godta en $C$ som er urimelig, for eksempel flere brukere enn det finnes mennesker i målgruppen.
- **Vekstfarten i modellen**: $$f'(x) \text{ er endringen per enhet på } x\text{-aksen}$$

  Den deriverte er den momentane vekstfarten. Enheten er enheten på $y$-aksen per enhet på $x$-aksen. Tolk alltid svaret med enheter og i sammenhengen, og pass på om $y$ er målt i tusen eller millioner.

  Eksempel: Bilverdien $f(x) = 300\,000 \cdot 0{,}85^x$ har $f'(x) = 300\,000 \cdot \ln 0{,}85 \cdot 0{,}85^x$. Etter 2 år er

  $$f'(2) = 216\,750 \cdot \ln 0{,}85 \approx -35\,200$$

  Verdien synker da med omtrent 35 200 kr per år.

  Vanlig feil: å tolke $f'(x)$ som den totale endringen siden start, eller å glemme at $y$ er målt i tusen.

## Nøkkelpunkter
- Velg modell ut fra formen på dataene og situasjonen, ikke bare ut fra $R^2$.

  $R^2$ måler hvor nær kurven går punktene. En modell med flere konstanter, som et tredjegradspolynom, får ofte høyest $R^2$. Men den kan oppføre seg urimelig like utenfor dataene. Situasjonen forteller hvilken type vekst som er rimelig.

  Slik gjør du det: plott punktene, se på formen, tenk på situasjonen, gjør regresjon, og bruk $R^2$ bare til å sammenligne modeller av rimelig type.

  Eksempel: For brukere av en ny app kan et tredjegradspolynom gi $R^2 = 0{,}99$, men begynne å synke etter siste måling. Det betyr at brukere forsvinner, noe dataene ikke tyder på. En logistisk modell, som flater ut, er mer rimelig.

  Vanlig feil: å velge modellen med høyest $R^2$ uten å begrunne valget.
- Test eksponentiell vekst: er forholdet mellom to påfølgende verdier omtrent det samme?

  Eksponentiell vekst betyr at verdien ganges med samme faktor for hver tidsenhet. Da er forholdet mellom to påfølgende verdier, med like store steg, omtrent konstant.

  Slik gjør du det: del hver verdi på den forrige. Er stegene ulike, finner du faktoren per tidsenhet ved å ta roten.

  Eksempel: 500, 600, 720, 864 gir forholdet $1{,}2$ hver gang. Er en verdi 1000 i 2020 og 1210 i 2022, er forholdet $1{,}21$ over to år. Faktoren per år er da

  $$b = \sqrt{1{,}21} = 1{,}1$$

  Vanlig feil: å bare regne differanser. Like differanser betyr lineær vekst, like forhold betyr eksponentiell vekst.
- Kommenter gyldigheten: en modell laget av data fra et tidsrom blir usikker langt utenfor det.

  Regresjon tilpasser modellen til dataene du har. Utenfor tidsrommet vet du ikke om forholdene er de samme. Modellen kan også gi umulige verdier. Når du bruker modellen til å spå framover, må du kommentere dette.

  Eksempel: En fiskebestand følger $f(x) = 5000 - 300x$ i noen år. Modellen gir negativ bestand etter

  $$x = \frac{5000}{300} \approx 16{,}7 \text{ år}$$

  Det er umulig, så modellen kan ikke gjelde så langt fram.

  Vanlig feil: å skrive at modellen er god «fordi $R^2$ er høy», uten å si noe om hvor lenge den gjelder.
- Bruk derivasjon til tolkning: $f'$ er vekstfarten, og toppunktet til $f'$ viser når veksten er størst.

  Når du har en modell, kan du derivere den for å finne hvor raskt størrelsen endrer seg. Toppunktet til $f'$ er der $f''(x) = 0$, altså vendepunktet til $f$. Det er tidspunktet med størst vekst.

  Slik gjør du det: deriver modellen, gjerne med CAS. Løs $f''(x) = 0$, eller les av toppunktet på grafen til $f'$. Tolk svaret med enheter.

  Eksempel: Salget av en vare følger $f(x) = -x^3 + 9x^2 + 20x + 100$ i månedene $0 \leq x \leq 8$. Da er $f'(x) = -3x^2 + 18x + 20$ og $f''(x) = -6x + 18$. $f''(x) = 0$ gir $x = 3$, og

  $$f'(3) = -27 + 54 + 20 = 47$$

  Salget øker raskest etter 3 måneder, med 47 enheter per måned.
- Et selvstendig arbeid følger de samme stegene: still et spørsmål, hent reelle data (for eksempel fra SSB), lag og vurder en modell, og presenter funnene.

  Spørsmålet må kunne besvares med data. SSB har statistikk over befolkning, priser, bilpark og mye mer. Oppgi alltid kilden og når du hentet dataene.

  Slik gjør du det: still spørsmålet, hent og plott dataene, velg modelltype med begrunnelse, gjør regresjon, og sammenlign modellen med dataene. Bruk derivasjon til å tolke vekstfarten. Drøft gyldigheten, og presenter funnene med grafer og en klar konklusjon.

  Eksempel: «Hvor raskt vokser antallet elbiler i Norge, og når flater veksten ut?» Hent tall for bilparken fra SSB, prøv en logistisk modell, og finn når veksten er størst.

  Vanlig feil: å lage en modell uten å vurdere den. Vurderingen er en viktig del av arbeidet.

## Eksamensoppgaver
### eksamen-3: Brukere av en ny app
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING
- regel: logistisk-modell, vekstfarten-i-modellen

#### a)
Tabellen viser antall brukere (i tusen) av en ny app $t$ dager etter lanseringen.

| $t$ (dager) | 0 | 10 | 20 | 40 | 60 | 80 | 120 | 160 |
|---|---|---|---|---|---|---|---|---|
| Brukere (tusen) | 8,1 | 13,0 | 20,8 | 49,4 | 100,3 | 161,3 | 232,7 | 247,5 |

Lag en modell på formen $B(t) = \frac{C}{1 + a\,e^{-kt}}$ for antall tusen brukere etter $t$ dager.

##### Hint
Legg dataene inn i regnearket i GeoGebra og bruk logistisk regresjon.

##### Løsning
Logistisk regresjon gir omtrent
$$B(t) = \frac{250}{1 + 30e^{-0{,}05t}}$$

##### Svar
[C] tall: 250 ± 2
[a] tall: 30 ± 1
[k] tall: 0,05 ± 0,002

#### b)
Hvor lang tid tar det før appen har 100 000 brukere?

##### Hint
100 000 brukere er $B(t) = 100$.

##### Løsning
$$B(t) = 100 \quad\Rightarrow\quad t \approx 59{,}9$$
Det tar omtrent 60 dager.

##### Svar
tall: 59,9 ± 0,5

#### c)
Når øker antallet brukere raskest, og hvor stor er økningen da?

##### Hint
Finn toppunktet til $B'(t)$.

##### Løsning
$$t = \frac{\ln 30}{0{,}05} \approx 68{,}0 \qquad B'(68{,}0) = \frac{0{,}05 \cdot 250}{4} = 3{,}125$$
Etter omtrent 68 dager øker antallet raskest, med omtrent 3100 nye brukere per dag.

##### Svar
[tidspunkt (dager)] tall: 68,0 ± 0,5
[økning (tusen brukere per dag)] tall: 3,125 ± 0,03

#### d)
Hvor lenge øker antallet brukere med mer enn 2000 per dag?

##### Hint
Løs $B'(t) = 2$ med CAS. Du får to løsninger.

##### Løsning
$$B'(t) = 2 \quad\Rightarrow\quad t \approx 40{,}3 \;\text{eller}\; t \approx 95{,}7$$
$$95{,}7 - 40{,}3 = 55{,}4$$
Antallet øker med mer enn 2000 per dag i omtrent 55 dager.

##### Svar
tall: 55,4 ± 0,5

## Øvingsoppgaver
### oving-4: Velg modell for verdien av en bil
- nivå: middels
- regel: lineaer-modell, eksponentiell-modell

#### a)
Tabellen viser verdien av en bil $x$ år etter at den ble kjøpt.

| $x$ (år) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Verdi (kr) | 300 000 | 255 000 | 216 750 | 184 238 |

Avgjør om en lineær eller en eksponentiell modell passer best, og lag modellen.

##### Hint
Regn ut differansene og forholdene mellom påfølgende verdier.

##### Løsning
Differansene er $45\,000$, $38\,250$ og $32\,512$, så de er ikke like. Forholdene er
$$\frac{255\,000}{300\,000} = \frac{216\,750}{255\,000} = 0{,}85 \qquad \frac{184\,238}{216\,750} \approx 0{,}85$$
Verdien synker med 15 % per år, så en eksponentiell modell passer:
$$f(x) = 300\,000 \cdot 0{,}85^{x}$$

##### Svar
uttrykk: 300000 * 0,85^x

## Flervalg
### flervalg-1
- regel: eksponentiell-modell

En størrelse måles til 200, 240, 288 og $345{,}6$ med ett års mellomrom. Hvilken modell passer for $x$ år etter første måling?

- [x] $f(x) = 200 \cdot 1{,}2^{x}$
  Riktig. Forholdet er $\frac{240}{200} = \frac{288}{240} = \frac{345{,}6}{288} = 1{,}2$ hver gang. Like forhold betyr eksponentiell vekst.
- [ ] $f(x) = 40x + 200$
  Du har bare sett på den første differansen. Differansene er 40, 48 og $57{,}6$, så de er ikke like. Forholdene er like.
- [ ] $f(x) = 200 \cdot 0{,}2^{x}$
  $0{,}2$ er vekstraten, ikke vekstfaktoren. En økning på 20 % gir $b = 1 + 0{,}2 = 1{,}2$.
- [ ] $f(x) = 1{,}2 \cdot 200^{x}$
  Du har byttet om $a$ og $b$. $a = 200$ er startverdien, og $b = 1{,}2$ er vekstfaktoren i eksponenten.

### flervalg-2
- regel: lineaer-modell

Tabellen viser $x = 0, 2, 6, 10$ og $y = 50, 56, 68, 80$. Hvilken modell passer?

- [x] $f(x) = 3x + 50$
  Riktig. Stegene er ulike, så del differansen på steglengden: $\frac{6}{2} = \frac{12}{4} = \frac{12}{4} = 3$. Endringen er 3 per enhet, og $f(0) = 50$.
- [ ] $f(x) = 6x + 50$
  6 er endringen over to enheter, fra $x = 0$ til $x = 2$. Del på steglengden: $\frac{6}{2} = 3$ per enhet.
- [ ] Ingen lineær modell passer, fordi differansene er 6, 12 og 12.
  Du har glemt at stegene i tabellen er ulike. Delt på steglengdene 2, 4 og 4 er alle endringene 3 per enhet.
- [ ] $f(x) = 50x + 3$
  Du har byttet om $a$ og $b$. Stigningstallet er endringen per enhet, 3, og konstantleddet er $f(0) = 50$.

### flervalg-3
- regel: logistisk-modell

Antall registrerte brukere av en tjeneste er 5, 12, 28, 55, 80, 92 og 97 (i tusen), målt én gang i måneden. Hvilken modell passer best?

- [x] En logistisk modell
  Riktig. Økningene er 7, 16, 27, 25, 12 og 5. Veksten øker først og avtar så, og verdiene flater ut mot omtrent 100.
- [ ] En eksponentiell modell
  Starten ser eksponentiell ut, men en eksponentiell modell vokser stadig raskere. Her blir økningene mindre mot slutten.
- [ ] En lineær modell
  En lineær modell har like økninger. Her varierer økningene fra 5 til 27.
- [ ] En andregradsmodell
  En parabel snur og synker igjen etter toppunktet. Dataene flater ut mot en øvre grense, og det beskriver en logistisk modell.

### flervalg-4
- regel: logistisk-modell

En kommune har 20 000 innbyggere. Logistisk regresjon på antall brukere av en lokal app gir $C = 35\,000$ og $R^2 = 0{,}99$. Hva er den beste vurderingen?

- [x] Modellen er urimelig på lang sikt, fordi den gir flere brukere enn det bor folk i kommunen.
  Riktig. $C$ er antallet modellen nærmer seg. Det kan ikke være større enn målgruppen, uansett hvor høy $R^2$ er.
- [ ] Modellen er god, fordi $R^2$ er nesten 1.
  $R^2$ sier bare at modellen passer godt med dataene vi har. Den sier ingenting om hva som er rimelig langt fram i tid.
- [ ] Modellen er god, fordi $C$ alltid er større enn de målte verdiene.
  At $C$ er større enn de målte verdiene, er ikke nok. $C$ må også passe med situasjonen.
- [ ] En eksponentiell modell ville vært bedre.
  En eksponentiell modell vokser uten grense og bryter enda mer med at det bare bor 20 000 folk i kommunen.

### flervalg-5
- regel: vekstfarten-i-modellen

Verdien av en bil er $f(x) = 300\,000 \cdot 0{,}85^{x}$ kroner etter $x$ år. Hva er $f'(2)$, avrundet?

- [x] Omtrent $-35\,200$ kr per år
  Riktig. $f'(x) = 300\,000 \cdot \ln 0{,}85 \cdot 0{,}85^{x}$, så $f'(2) = 216\,750 \cdot \ln 0{,}85 \approx -35\,200$.
- [ ] $-83\,250$ kr
  Det er den totale endringen fra $x = 0$ til $x = 2$, $f(2) - f(0)$. $f'(2)$ er endringen per år akkurat ved $x = 2$.
- [ ] $216\,750$ kr
  Det er verdien $f(2)$, ikke vekstfarten. Deriver først, og sett så inn $x = 2$.
- [ ] Omtrent $-32\,500$ kr per år
  Du har brukt $-0{,}15$ i stedet for $\ln 0{,}85 \approx -0{,}163$. Den deriverte av $b^x$ er $\ln b \cdot b^x$.

### flervalg-6
- regel: vekstfarten-i-modellen

$B(t)$ er antall brukere i tusen etter $t$ dager, og $B'(10) = 1{,}5$. Hva betyr det?

- [x] Ved dag 10 øker antallet med omtrent 1500 brukere per dag.
  Riktig. $B'$ er endringen per dag, og $y$ er målt i tusen, så $1{,}5$ betyr 1500 brukere per dag.
- [ ] Ved dag 10 øker antallet med omtrent $1{,}5$ brukere per dag.
  Du har glemt at $B$ er målt i tusen brukere. $1{,}5$ tusen er 1500.
- [ ] Antallet har økt med 1500 brukere de første 10 dagene.
  $B'(10)$ er vekstfarten akkurat ved dag 10, ikke den totale endringen siden start. Den totale endringen er $B(10) - B(0)$.
- [ ] Antallet øker med $1{,}5$ % per dag ved dag 10.
  $B'$ er en endring i antall per dag, ikke i prosent. Enheten er tusen brukere per dag.

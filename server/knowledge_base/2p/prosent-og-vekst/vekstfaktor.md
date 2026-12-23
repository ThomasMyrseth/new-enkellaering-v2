---
tittel: Vekstfaktor
rekkefølge: 2
---
Vekstfaktoren er tallet du ganger med for å få den nye verdien etter en prosentvis endring. Med vekstfaktor kan du regne flere endringer etter hverandre i ett regnestykke, og du kan regne baklengs til verdien før endringen.

## Regler
- **Vekstfaktor ved økning** ($p\,\%$ økning): $$V = 1 + \frac{p}{100}$$

  Vekstfaktoren $V$ er tallet du ganger med for å gå rett fra gammel til ny verdi. Den gamle verdien er $100\,\%$, altså 1. Øker verdien med $p\,\%$, har du $100\,\% + p\,\%$ etterpå. Det er derfor vi skriver $1 + \frac{p}{100}$.

  Bruk vekstfaktor i stedet for å regne ut økningen og legge den til. Det sparer et steg, og det gjør det lett å regne flere endringer etter hverandre.

  Eksempel: en sykkel koster 8 000 kroner, og prisen øker med 15 %. Da er $V = 1 + \frac{15}{100} = 1{,}15$, og

  $$8000 \cdot 1{,}15 = 9200 \text{ kroner}$$

  Vanlig feil: å skrive $V = 1{,}25$ for en økning på 2,5 %. Riktig er $V = 1 + \frac{2{,}5}{100} = 1{,}025$.
- **Vekstfaktor ved nedgang** ($p\,\%$ nedgang): $$V = 1 - \frac{p}{100}$$

  Ved en nedgang på $p\,\%$ har du igjen $100\,\% - p\,\%$ av den gamle verdien. Som desimaltall er det $1 - \frac{p}{100}$. Vekstfaktoren er da mindre enn 1, men større enn 0.

  Bruk regelen ved salg og rabatter, verditap på bil og andre ting som synker i verdi, og når folketallet går ned.

  Eksempel: en bil er verdt 250 000 kroner og taper 30 % av verdien. Vekstfaktoren er $V = 1 - \frac{30}{100} = 0{,}70$:

  $$250\,000 \cdot 0{,}70 = 175\,000 \text{ kroner}$$

  Vanlig feil: å gange med $0{,}30$. Da finner du hvor mye bilen har tapt i verdi, ikke hva den er verdt etterpå. Et annet typisk feilsvar er $V = 0{,}6$ for en nedgang på 4 %. Riktig er $V = 1 - 0{,}04 = 0{,}96$.
- **Ny verdi**: $$\text{ny verdi} = \text{gammel verdi} \cdot V$$

  Når du kjenner vekstfaktoren, finner du den nye verdien med én multiplikasjon. Regelen gjelder både for økning og nedgang. Det er bare $V$ som er ulik.

  Tenk på det slik: ganger du med 1, endrer ingenting seg. Ganger du med litt mer enn 1, blir tallet litt større. Ganger du med litt mindre enn 1, blir tallet litt mindre.

  Eksempel: en lønn på 420 000 kroner øker med 3,5 %. Da er $V = 1{,}035$, og

  $$420\,000 \cdot 1{,}035 = 434\,700 \text{ kroner}$$

  Kontroller med overslag: 1 % av lønnen er 4 200 kroner, så 3,5 % er litt under $15\,000$ kroner. Den nye lønnen skal da være litt under $435\,000$ kroner. Det stemmer.

  Vanlig feil: å gange med 3,5 eller 0,035. Da finner du ikke den nye lønnen.
- **Verdien før endringen**: $$\text{gammel verdi} = \frac{\text{ny verdi}}{V}$$

  Her går du baklengs. Du kjenner den nye verdien og vekstfaktoren, og vil finne verdien før endringen. Siden ny verdi er gammel verdi ganget med $V$, må du dele på $V$ for å komme tilbake.

  Bruk regelen når oppgaven gir prisen etter et salg eller etter en prisøkning, og spør hva det kostet før.

  Eksempel: en vare koster 960 kroner etter at prisen økte med 20 %. Vekstfaktoren er $1{,}20$:

  $$\text{gammel verdi} = \frac{960}{1{,}20} = 800 \text{ kroner}$$

  Kontroller: $800 \cdot 1{,}20 = 960$. Det stemmer.

  Vanlig feil: å trekke fra 20 % av 960, altså $960 \cdot 0{,}80 = 768$. Det blir feil, fordi økningen på 20 % ble regnet av den gamle prisen, ikke av 960 kroner.
- **Flere endringer etter hverandre**: $$\text{ny verdi} = \text{gammel verdi} \cdot V_1 \cdot V_2 \cdots V_n$$

  Hver endring har sin egen vekstfaktor. Den nye verdien etter første endring blir grunnlaget for den neste. Derfor kan du gange alle vekstfaktorene etter hverandre. $V_1$ er vekstfaktoren for første endring, $V_2$ for den andre, og så videre opp til $V_n$.

  Produktet av vekstfaktorene er den samlede vekstfaktoren. Den forteller hvor stor den samlede endringen er.

  Eksempel: et fond på 5 000 kroner øker med 8 %, synker med 5 % og øker så med 3 %.

  $$5000 \cdot 1{,}08 \cdot 0{,}95 \cdot 1{,}03 \approx 5284 \text{ kroner}$$

  Den samlede vekstfaktoren er $1{,}08 \cdot 0{,}95 \cdot 1{,}03 \approx 1{,}057$. Det er en samlet økning på omtrent 5,7 %.

  Er alle endringene like, kan du bruke potens: fem økninger på 4 % gir $V = 1{,}04^5$.

  Vanlig feil: å legge sammen prosentene, $8 - 5 + 3 = 6\,\%$. Det gir feil svar, fordi hver endring har sitt eget grunnlag.

## Nøkkelpunkter
- $V > 1$ betyr økning og $V < 1$ betyr nedgang. $V = 0{,}72$ betyr 28 % nedgang, ikke 72 %.

  Vekstfaktoren viser både retningen og størrelsen på endringen. Er $V$ større enn 1, øker verdien. Er $V$ mindre enn 1, synker den. Er $V = 1$, er det ingen endring.

  Slik finner du prosenten fra vekstfaktoren:
  1. Regn ut $V - 1$.
  2. Gang med $100\,\%$.
  3. Positivt svar er økning, negativt svar er nedgang.

  Eksempel:

  $$V = 0{,}72: \quad (0{,}72 - 1) \cdot 100\,\% = -28\,\%$$

  Det er en nedgang på 28 %. Verdien er 72 % av det den var, så den har mistet 28 %. På samme måte gir $V = 1{,}035$ en økning på 3,5 %, og $V = 2$ gir en økning på 100 %, altså en dobling.

  Vanlig feil: å lese $V = 0{,}72$ som en nedgang på 72 %. De 72 % er det som er igjen, ikke det som forsvant.
- 10 % ned og så 10 % opp gir ikke tilbake startverdien: $0{,}9 \cdot 1{,}1 = 0{,}99$.

  De to endringene har ulikt grunnlag. Nedgangen regnes av startverdien. Økningen regnes av den nye, lavere verdien. Derfor er økningen i kroner mindre enn nedgangen.

  Slik ser du det med vekstfaktorer:
  1. Skriv opp begge vekstfaktorene: $0{,}9$ og $1{,}1$.
  2. Gang dem sammen for å få den samlede vekstfaktoren.
  3. Les av den samlede endringen.

  $$0{,}9 \cdot 1{,}1 = 0{,}99$$

  Det betyr at verdien ender på 99 % av startverdien. Den har altså sunket med 1 %. Rekkefølgen spiller ingen rolle: $1{,}1 \cdot 0{,}9$ gir også $0{,}99$.

  Eksempel: en aksje koster 500 kroner og faller 10 % til 450 kroner. Så stiger den 10 %. Økningen er 10 % av 450, altså 45 kroner. Aksjen ender på 495 kroner, ikke på 500.

  Vanlig feil: å tro at de to endringene opphever hverandre fordi prosenttallet er likt.
- Lik økning i kroner hvert år gir minkende prosentvis økning. Lik prosentvis økning gir voksende økning i kroner.

  Dette er forskjellen mellom lineær og eksponentiell vekst. Ved lineær vekst øker verdien med det samme beløpet hvert år. Ved eksponentiell vekst øker den med den samme prosenten hvert år.

  Ved lik økning i kroner blir grunnlaget større for hvert år. Det samme kronebeløpet utgjør da en stadig mindre prosent. Ved lik prosentvis økning er det motsatt. Prosenten regnes av en stadig større verdi, så økningen i kroner vokser.

  Eksempel: start med 10 000 kroner.

  Lineær vekst med 1 000 kroner per år: 10 000, 11 000, 12 000. Økningen er først $\frac{1000}{10\,000} = 10\,\%$, så $\frac{1000}{11\,000} \approx 9{,}1\,\%$, så $\frac{1000}{12\,000} \approx 8{,}3\,\%$.

  Eksponentiell vekst med 10 % per år: 10 000, 11 000, 12 100, 13 310. Økningen i kroner er 1 000, så 1 100, så 1 210.

  Bruk dette til å avgjøre om en tabell viser lineær eller eksponentiell vekst. Se på differansene og på forholdet mellom tallene som følger etter hverandre.
- Eksamen spør ofte hva et uttrykk som $\frac{30\,000}{1{,}08 \cdot 0{,}95^2}$ forteller. Les hver faktor som én prosentvis endring.

  Slike oppgaver tester om du kan lese et regnestykke baklengs. Hvert tall i uttrykket har en betydning. Tallet over brøkstreken er verdien etter endringene. Hver faktor under brøkstreken er en vekstfaktor. Å dele på vekstfaktorer betyr å regne tilbake til verdien før.

  Slik leser du uttrykket:
  1. Telleren, 30 000, er verdien i dag.
  2. $1{,}08$ er én økning på 8 %.
  3. $0{,}95^2 = 0{,}95 \cdot 0{,}95$ er to nedganger på 5 %.
  4. Siden vi deler, er svaret verdien før de tre endringene.

  Eksempel:

  $$\frac{30\,000}{1{,}08 \cdot 0{,}95^2} = \frac{30\,000}{0{,}9747} \approx 30\,779$$

  Verdien var omtrent 30 779 kroner før prisen gikk opp 8 % én gang og ned 5 % to ganger.

  Vanlig feil: å tro at $0{,}95^2$ betyr én nedgang på 10 %. To nedganger på 5 % gir den samlede faktoren $0{,}9025$, altså en nedgang på 9,75 %. Et annet feilsvar er å si at uttrykket gir verdien etter endringene. Når vi deler, går vi bakover.
- Se figuren [Vekstfaktor og vekst over tid](kb:2p/prosent-og-vekst/figur/vekstfaktor-graf) for hvordan $V$ styrer veksten.

  Figuren starter med verdien 1 000 og viser grafen til $1000 \cdot V^x$, der $x$ er antall år. Du velger prosentvis endring per år og antall år $n$ med glidebrytere. Figuren viser vekstfaktoren $V$, og den gule søylen viser verdien etter $n$ år.

  Slik bruker du figuren:
  1. Sett endringen til +5 % og $n = 10$. Da er $V = 1{,}05$, og verdien blir omtrent 1 629.
  2. Sett endringen til −5 %. Da er $V = 0{,}95$, og grafen synker. Etter 10 år er verdien omtrent 599.
  3. Sett endringen til 0 %. Da er $V = 1$, og grafen er en vannrett linje.

  Legg merke til at grafen med $V > 1$ blir brattere og brattere. Det er fordi økningen hvert år regnes av en stadig større verdi.

  Eksempel: sammenlign +5 % og +10 % etter 15 år.

  $$1000 \cdot 1{,}05^{15} \approx 2079 \qquad 1000 \cdot 1{,}10^{15} \approx 4177$$

  Dobbelt så høy prosent gir altså mer enn dobbelt så stor økning over tid.

## Eksamensoppgaver
### eksamen-3: Fyll ut tabellen med vekstfaktorer
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: vekstfaktor-ved-okning, vekstfaktor-ved-nedgang

#### a)
Fyll inn verdiene som mangler.

| Vekstfaktor | Prosentvis endring |
|---|---|
| 1,08 | +8 % |
| 1,3 | |
| | +12,5 % |
| | −35 % |
| 0,72 | |
| 3 | |

##### Hint
Bruk $V = 1 + \frac{p}{100}$ ved økning og $V = 1 - \frac{p}{100}$ ved nedgang. Når $V$ er gitt, er endringen $(V - 1) \cdot 100\,\%$.

##### Løsning
| Vekstfaktor | Prosentvis endring |
|---|---|
| 1,08 | +8 % |
| 1,3 | +30 % |
| 1,125 | +12,5 % |
| 0,65 | −35 % |
| 0,72 | −28 % |
| 3 | +200 % |

For eksempel er $V = 3$ en endring på $(3 - 1) \cdot 100\,\% = 200\,\%$.

##### Svar
[% ved V = 1,3] tall: 30
[V ved +12,5 %] tall: 1,125
[V ved −35 %] tall: 0,65
[% ved V = 0,72] tall: -28
[% ved V = 3] tall: 200

### eksamen-4: Opp og ned med samme prosent
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 4
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: flere-endringer-etter-hverandre

#### a)
Prisen for en vare settes opp med 25 %. Senere settes den ned med 25 %. Koster varen nå mer enn, mindre enn eller det samme som før de to endringene? Begrunn svaret.

##### Hint
Gang sammen de to vekstfaktorene.

##### Løsning
$$1{,}25 \cdot 0{,}75 = 0{,}9375$$
Varen koster nå 93,75 % av den opprinnelige prisen, altså mindre enn før. Nedgangen på 25 % regnes av en høyere pris enn økningen.

### eksamen-5: Hva forteller uttrykket?
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: verdien-for-endringen, flere-endringer-etter-hverandre

#### a)
Prisen for en vare har endret seg tre ganger det siste året. Uttrykket nedenfor viser prisen før de tre endringene.
$$\frac{24\,000}{1{,}10 \cdot 0{,}90^2}$$
Hva forteller uttrykket om prisendringene?

##### Hint
Hvilken verdi deler du med vekstfaktoren for å finne verdien før endringene? Les hver vekstfaktor for seg.

##### Løsning
Prisen i dag er 24 000 kroner. Vi deler på vekstfaktorene for å regne baklengs. Faktoren $1{,}10$ er én økning på 10 %, og $0{,}90^2$ er to nedganger på 10 %. Prisen er altså satt opp med 10 % én gang og ned med 10 % to ganger. Prisen før endringene var
$$\frac{24\,000}{1{,}10 \cdot 0{,}81} \approx 26\,936 \text{ kroner}$$

## Øvingsoppgaver
### oving-3: Tre økninger på rad
- nivå: middels
- regel: flere-endringer-etter-hverandre

#### a)
Prisen for et månedskort økte med 4 % tre år på rad. Hvor mange prosent økte prisen med til sammen?

##### Hint
Bruk vekstfaktoren tre ganger. Tre økninger på 4 % er ikke det samme som 12 %.

##### Løsning
$$1{,}04^3 = 1{,}124864$$
Prisen økte med omtrent 12,5 % til sammen.

##### Svar
tall: 12,5 ± 0,1

### oving-4: Finn prisen før salget
- nivå: lett
- regel: verdien-for-endringen, vekstfaktor-ved-nedgang

#### a)
En jakke koster 1 360 kroner etter at prisen er satt ned med 15 %. Hva kostet jakka før salget?

##### Hint
Vekstfaktoren er $0{,}85$. Del den nye prisen på vekstfaktoren.

##### Løsning
$$\frac{1\,360}{0{,}85} = 1\,600$$
Jakka kostet 1 600 kroner før salget.

##### Svar
tall: 1600

## Flervalg
### flervalg-1
- regel: vekstfaktor-ved-okning

Hva er vekstfaktoren ved en økning på 4 %?

- [x] $1{,}04$
  Riktig. $V = 1 + \frac{4}{100} = 1{,}04$.
- [ ] $1{,}4$
  $1{,}4$ er vekstfaktoren ved en økning på 40 %. Ved 4 % er $\frac{4}{100} = 0{,}04$.
- [ ] $0{,}04$
  $0{,}04$ er bare økningen. Vekstfaktoren tar med den gamle verdien også: $1 + 0{,}04$.
- [ ] $0{,}96$
  $0{,}96$ er vekstfaktoren ved en nedgang på 4 %. Ved økning legger du til, $1 + 0{,}04$.

### flervalg-2
- regel: vekstfaktor-ved-nedgang

En bil taper 30 % av verdien. Hva er vekstfaktoren?

- [x] $0{,}70$
  Riktig. $V = 1 - \frac{30}{100} = 0{,}70$. Bilen har 70 % av verdien igjen.
- [ ] $0{,}30$
  $0{,}30$ er den delen bilen har tapt. Vekstfaktoren er det som er igjen, $1 - 0{,}30$.
- [ ] $1{,}30$
  $1{,}30$ er vekstfaktoren ved en økning på 30 %. Ved nedgang trekker du fra.
- [ ] $0{,}97$
  $0{,}97$ er vekstfaktoren ved en nedgang på 3 %. 30 % er $0{,}30$, så $V = 1 - 0{,}30$.

### flervalg-3
- regel: vekstfaktor-ved-nedgang

Hva betyr vekstfaktoren $V = 0{,}85$?

- [x] En nedgang på 15 %
  Riktig. $(0{,}85 - 1) \cdot 100\,\% = -15\,\%$. Verdien har 85 % igjen og har mistet 15 %.
- [ ] En nedgang på 85 %
  85 % er det som er igjen, ikke det som forsvant. Nedgangen er $100\,\% - 85\,\% = 15\,\%$.
- [ ] En økning på 15 %
  En økning på 15 % gir $V = 1{,}15$. Når $V < 1$, er det en nedgang.
- [ ] En økning på $0{,}85$ %
  Du har lest vekstfaktoren som en prosent. $V < 1$ betyr nedgang, og nedgangen er $(1 - 0{,}85) \cdot 100\,\%$.

### flervalg-4
- regel: ny-verdi, vekstfaktor-ved-okning

En lønn på 400 000 kroner øker med 2,5 %. Hva blir den nye lønnen?

- [x] 410 000 kroner
  Riktig. $V = 1{,}025$, og $400\,000 \cdot 1{,}025 = 410\,000$.
- [ ] 500 000 kroner
  Du har brukt $V = 1{,}25$, som er 25 %. Ved 2,5 % er $V = 1 + \frac{2{,}5}{100} = 1{,}025$.
- [ ] 10 000 kroner
  10 000 kroner er bare økningen. Gang med hele vekstfaktoren $1{,}025$ for å få den nye lønnen.
- [ ] 390 000 kroner
  Du har brukt vekstfaktoren for nedgang, $0{,}975$. Lønnen øker, så $V = 1{,}025$.

### flervalg-5
- regel: verdien-for-endringen

En vare koster 600 kroner etter at prisen økte med 20 %. Hva kostet varen før økningen?

- [x] 500 kroner
  Riktig. $\frac{600}{1{,}20} = 500$. Kontroll: $500 \cdot 1{,}20 = 600$.
- [ ] 480 kroner
  Du har trukket 20 % av 600 fra, $600 \cdot 0{,}80$. Økningen ble regnet av den gamle prisen, så du må dele på $1{,}20$.
- [ ] 720 kroner
  Du har økt prisen en gang til, $600 \cdot 1{,}20$. For å gå baklengs deler du på vekstfaktoren.
- [ ] 580 kroner
  Du har trukket fra 20 kroner. Prosent er ikke kroner. Del den nye prisen på $1{,}20$.

### flervalg-6
- regel: verdien-for-endringen, vekstfaktor-ved-nedgang

En jakke koster 450 kroner etter at prisen er satt ned med 25 %. Hva kostet jakka før salget?

- [x] 600 kroner
  Riktig. Vekstfaktoren er $0{,}75$, og $\frac{450}{0{,}75} = 600$.
- [ ] $562{,}50$ kroner
  Du har lagt til 25 % av 450, $450 \cdot 1{,}25$. Rabatten ble regnet av den gamle prisen, så del på $0{,}75$.
- [ ] $337{,}50$ kroner
  Du har satt ned prisen en gang til, $450 \cdot 0{,}75$. For å gå baklengs deler du på vekstfaktoren.
- [ ] 1800 kroner
  Du har delt på $0{,}25$, som er rabatten. Del på det som er igjen, $0{,}75$.

### flervalg-7
- regel: flere-endringer-etter-hverandre

Prisen på en vare øker med 20 % og settes deretter ned med 20 %. Hva er den samlede endringen?

- [x] En nedgang på 4 %
  Riktig. $1{,}20 \cdot 0{,}80 = 0{,}96$, og $(0{,}96 - 1) \cdot 100\,\% = -4\,\%$.
- [ ] Ingen endring
  Du har lagt sammen prosentene, $20 - 20 = 0$. Nedgangen regnes av en høyere pris, så den er større i kroner.
- [ ] En nedgang på 96 %
  $0{,}96$ betyr at 96 % er igjen. Nedgangen er $100\,\% - 96\,\% = 4\,\%$.
- [ ] En økning på 4 %
  Størrelsen er riktig, men retningen er feil. Den samlede vekstfaktoren $0{,}96$ er mindre enn 1, så det er en nedgang.

### flervalg-8
- regel: flere-endringer-etter-hverandre, ny-verdi

Du setter inn 1000 kroner på en konto med 5 % rente per år. Hvor mye står på kontoen etter 3 år?

- [x] Omtrent 1158 kroner
  Riktig. $1000 \cdot 1{,}05^3 = 1157{,}625 \approx 1158$.
- [ ] 1150 kroner
  Du har lagt sammen prosentene til 15 %. Renten regnes hvert år av et større beløp, så bruk $1{,}05^3$.
- [ ] 3150 kroner
  Du har ganget med 3 i stedet for å opphøye i 3. Tre like økninger gir $1{,}05 \cdot 1{,}05 \cdot 1{,}05$.
- [ ] 1050 kroner
  Det er beløpet etter bare ett år. Etter tre år må du gange med $1{,}05$ tre ganger.

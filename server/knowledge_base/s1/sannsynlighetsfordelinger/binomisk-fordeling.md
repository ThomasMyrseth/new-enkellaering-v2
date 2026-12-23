---
tittel: Binomisk fordeling
rekkefølge: 2
---
Den binomiske fordelingen gir sannsynligheten for $k$ suksesser i $n$ like og uavhengige forsøk, når sannsynligheten for suksess er $p$ hver gang.

## Regler
- **Vilkår**: $$n \text{ uavhengige forsøk, to utfall, fast } p$$

  Binomisk fordeling passer når tre vilkår er oppfylt. Du gjør $n$ forsøk som ikke påvirker hverandre. Hvert forsøk har bare to utfall: suksess eller ikke suksess. Og sannsynligheten $p$ for suksess er den samme i hvert forsøk. $X$ er da antall suksesser.

  «To utfall» betyr ikke at det bare finnes to mulige resultater. En terning har seks utfall, men «sekser» og «ikke sekser» er to.

  Eksempel: 20 kunder går inn i en butikk. Hver kunde kjøper noe med sannsynlighet $0{,}15$, uavhengig av de andre. Da er $X$, antall kunder som kjøper, binomisk fordelt med $n = 20$ og $p = 0{,}15$.

  Vanlig feil: å bruke binomisk fordeling når $p$ endrer seg fra forsøk til forsøk. Trekker du kort fra en liten bunke uten å legge tilbake, endres $p$ etter hvert trekk. Da er vilkårene ikke oppfylt.
- **Binomisk sannsynlighet**: $$P(X = k) = \binom{n}{k} \cdot p^k \cdot (1 - p)^{n - k}$$

  Formelen har tre deler. $p^k$ er sannsynligheten for $k$ suksesser, og $(1 - p)^{n - k}$ er sannsynligheten for de $n - k$ andre forsøkene som ikke er suksess. Produktet er sannsynligheten for én bestemt rekkefølge. $\binom{n}{k}$ er antall rekkefølger, altså antall måter å velge hvilke $k$ forsøk som blir suksess. Alle rekkefølgene er like sannsynlige, så du ganger.

  Eksempel: 10 kunder, og hver kjøper med sannsynlighet $0{,}2$. Sannsynligheten for at nøyaktig 3 kjøper, er

  $$P(X = 3) = \binom{10}{3} \cdot 0{,}2^3 \cdot 0{,}8^7 = 120 \cdot 0{,}008 \cdot 0{,}2097 \approx 0{,}201$$

  Vanlig feil: å glemme $\binom{n}{k}$. Da får du sannsynligheten for bare én rekkefølge, for eksempel at de tre første kjøper og de sju siste ikke kjøper.
- **Minst $k$**: $$P(X \geq k) = 1 - P(X \leq k - 1)$$

  $X \geq k$ og $X \leq k - 1$ er komplementære. Til sammen dekker de alle verdier fra 0 til $n$, og de overlapper ikke. Derfor er $P(X \geq k) = 1 - P(X \leq k - 1)$. Bruk regelen når det er færre ledd på den andre siden, eller når verktøyet ditt gir $P(X \leq \ldots)$.

  Eksempel: 10 kunder, og hver kjøper med sannsynlighet $0{,}2$. Hva er sannsynligheten for at minst 2 kjøper?

  $$P(X \geq 2) = 1 - P(X \leq 1) = 1 - \left(0{,}8^{10} + 10 \cdot 0{,}2 \cdot 0{,}8^9\right)$$

  $0{,}8^{10} \approx 0{,}1074$ og $10 \cdot 0{,}2 \cdot 0{,}8^9 \approx 0{,}2684$. Da er $P(X \geq 2) \approx 1 - 0{,}3758 = 0{,}624$.

  Vanlig feil: å skrive $1 - P(X \leq k)$. Da trekker du fra $P(X = k)$, som skulle vært med. Komplementet til «minst 2» er «høyst 1».
- **Minst én**: $$P(X \geq 1) = 1 - (1 - p)^n$$

  Ingen suksess betyr at alle $n$ forsøkene mislykkes. Hvert av dem mislykkes med sannsynlighet $1 - p$, og forsøkene er uavhengige. Derfor er $P(X = 0) = (1 - p)^n$. «Minst én» er komplementet til «ingen».

  Eksempel: En maskin stopper en gitt dag med sannsynlighet $0{,}02$. Sannsynligheten for minst én stopp i løpet av 30 dager er

  $$P(X \geq 1) = 1 - 0{,}98^{30} \approx 1 - 0{,}545 = 0{,}455$$

  Det er altså nesten 50 % sjanse for minst én stopp i løpet av en måned.

  Vanlig feil: å regne $n \cdot p = 30 \cdot 0{,}02 = 0{,}6$. Det er forventet antall stopp, ikke en sannsynlighet. Med flere dager ville $n \cdot p$ blitt større enn 1.

## Nøkkelpunkter
- Begrunn modellen: uavhengige forsøk, bare suksess eller ikke, og samme $p$ hver gang.

  Binomisk fordeling er en modell, og den gjelder bare når vilkårene er oppfylt. Begrunnelsen viser at du har tenkt over det. Skriv vilkårene med ord fra situasjonen, ikke bare generelt.

  Fremgangsmåte:

  1. Hva er ett forsøk, og hvor mange er det?
  2. Hva er suksess?
  3. Hvorfor er $p$ den samme hver gang?
  4. Hvorfor er forsøkene uavhengige?

  Eksempel: En selger ringer 15 kunder, og hver samtale fører til salg med sannsynlighet $0{,}1$. Begrunnelse: «Hver samtale er et forsøk, og det er 15 forsøk. Suksess er at kunden kjøper. Vi antar at sannsynligheten er 0,1 for hver kunde, og at kundene ikke påvirker hverandre. Da er antall salg binomisk fordelt med $n = 15$ og $p = 0{,}1$.»

  Vanlig feil: å skrive bare «binomisk fordelt» uten begrunnelse. Er en antakelse tvilsom, bør du også si det.
- Trekking uten tilbakelegging fra en stor populasjon er nesten binomisk. Fra en liten populasjon må du bruke [hypergeometrisk fordeling](kb:s1/sannsynlighetsfordelinger/hypergeometrisk-fordeling).

  Når du trekker uten tilbakelegging, endres $p$ litt for hvert trekk. Er populasjonen stor og utvalget lite, er endringen så liten at den ikke betyr noe. Da gir binomisk fordeling nesten samme svar. En vanlig tommelfingerregel er at utvalget bør være mindre enn omtrent 10 % av populasjonen.

  Eksempel: Blant 10 000 velgere støtter 40 % parti A. Etter at én A-velger er trukket, er andelen $\frac{3999}{9999} \approx 0{,}39994$. Det er praktisk talt $0{,}4$.

  I en klasse på 25 der 10 er for, blir andelen $\frac{9}{24} = 0{,}375$ etter ett trekk. Trekker du 5, gir hypergeometrisk fordeling $P(X = 2) \approx 0{,}385$. Binomisk fordeling med $p = 0{,}4$ gir $0{,}346$. Forskjellen er tydelig.

  Vanlig feil: å bruke binomisk fordeling på små grupper, som en klasse eller en skuff med sokker.
- På del 2: bruk sannsynlighetskalkulatoren i GeoGebra og skriv hvilke verdier du la inn for $n$, $p$ og intervallet.

  Sannsynlighetskalkulatoren regner raskt ut sannsynligheter som ville tatt lang tid for hånd. Men sensor ser ikke skjermen din. Derfor må du skrive hvilken fordeling og hvilke verdier du brukte, og hva du fikk.

  Fremgangsmåte:

  1. Velg binomisk fordeling.
  2. Legg inn $n$ og $p$.
  3. Velg riktig type intervall: venstre side for «høyst», høyre side for «minst».
  4. Skriv svaret slik: «Binomisk med $n = 20$ og $p = 0{,}15$ gir $P(X \leq 2) \approx 0{,}405$.»

  Vanlig feil: å bomme på grensen. «Minst 290» betyr $X \geq 290$, men «mer enn 290» betyr $X \geq 291$. «Færre enn 5» betyr $X \leq 4$. Skriv ulikheten med symboler før du legger den inn.
- «Hvor mange forsøk trengs» løses ved å prøve ulike $n$ eller ved å løse $1 - (1 - p)^n \geq q$ med logaritmer.

  Spørsmålet «hvor mange forsøk» gir en ulikhet der $n$ står i eksponenten. For «minst én» kan du løse den med logaritmer:

  $$1 - (1 - p)^n \geq q \quad\Rightarrow\quad (1 - p)^n \leq 1 - q \quad\Rightarrow\quad n \geq \frac{\ln(1 - q)}{\ln(1 - p)}$$

  Ulikheten snur i siste steg, fordi du deler på $\ln(1 - p)$, som er negativ.

  Eksempel: 2 % av varene har feil. Hvor mange må du teste for å finne minst én med feil med sannsynlighet minst 80 %?

  $$n \geq \frac{\ln 0{,}2}{\ln 0{,}98} \approx 79{,}7$$

  Du må teste minst 80 varer. Kontroll: $1 - 0{,}98^{80} \approx 0{,}801$ og $1 - 0{,}98^{79} \approx 0{,}797$.

  For «minst $k$» med $k > 1$ finnes ingen slik formel. Da prøver du ulike $n$ i sannsynlighetskalkulatoren.

  Vanlig feil: å glemme å snu ulikheten, eller å runde ned. Svaret skal alltid rundes opp.
- Se figuren [Binomisk fordeling](kb:s1/sannsynlighetsfordelinger/figur/binomisk-fordeling) for hvordan fordelingen endrer form med $n$ og $p$.

  Figuren viser et søylediagram med $P(X = k)$ for hver $k$. Du har tre glidebrytere: antall forsøk $n$, sannsynligheten $p$ og grensen $m$. De gule søylene er med i $P(X \geq m)$. Under diagrammet står $P(X \geq m)$ og komplementet $P(X \leq m - 1)$.

  Slik bruker du figuren:

  1. Hold $p$ fast og øk $n$. Fordelingen blir bredere, og toppen flytter seg mot høyre.
  2. Sett $p = 0{,}5$. Da blir fordelingen symmetrisk.
  3. Sett $p$ lav, for eksempel $0{,}1$. Da er de fleste søylene nær 0, og fordelingen har en lang hale mot høyre.

  Toppen ligger nær $n \cdot p$. Med startverdiene $n = 10$, $p = 0{,}3$ og $m = 4$ ligger toppen ved 3. Figuren viser da $P(X \geq 4) \approx 0{,}3504$.

  Du kan også kontrollere egne svar. Med $n = 10$, $p = 0{,}2$ og $m = 2$ skal figuren vise $P(X \geq 2) \approx 0{,}6242$.

## Eksamensoppgaver
### eksamen-3: Straffekast i basketball
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 5
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING
- regel: binomisk-sannsynlighet, vilkar

#### a)
En basketballspiller treffer på 70 % av straffekastene sine. Hun tar tre kast, og vi antar at kastene er uavhengige. Bestem sannsynligheten for at hun treffer på begge de to første kastene.

##### Hint
Bruk produktsetningen.

##### Løsning
$$P = 0{,}7 \cdot 0{,}7 = 0{,}49$$

##### Svar
tall: 0,49

#### b)
Bestem sannsynligheten for at hun treffer på nøyaktig to av de tre kastene.

##### Hint
Det er tre mulige plasser for bommen.

##### Løsning
$$P(X = 2) = 3 \cdot 0{,}7^2 \cdot 0{,}3 = 0{,}441$$

##### Svar
tall: 0,441

#### c)
Bestem sannsynligheten for at hun treffer på høyst ett av de tre kastene.

##### Hint
Høyst ett betyr null eller ett treff.

##### Løsning
$$P(X \leq 1) = 0{,}3^3 + 3 \cdot 0{,}7 \cdot 0{,}3^2 = 0{,}027 + 0{,}189 = 0{,}216$$

##### Svar
tall: 0,216

### eksamen-4: Hvor mange møter opp?
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING
- regel: minst-k, vilkar

#### a)
En arrangør vet at omtrent 60 % av dem som får en invitasjon, møter opp. Det sendes ut 500 invitasjoner. Bestem sannsynligheten for at minst 290 møter opp.

##### Hint
$X$ er binomisk fordelt med $n = 500$ og $p = 0{,}6$. Bruk sannsynlighetskalkulatoren.

##### Løsning
$$P(X \geq 290) \approx 0{,}831$$

##### Svar
tall: 0,831 ± 0,001

#### b)
Hvor mange invitasjoner må minst sendes ut for at sannsynligheten for at minst 290 møter opp, skal være over 95 %?

##### Hint
Øk $n$ til $P(X \geq 290)$ passerer 0,95.

##### Løsning
Med $n = 513$ er $P(X \geq 290) \approx 0{,}9500$, som ikke er over 95 %. Med $n = 514$ er $P(X \geq 290) \approx 0{,}955$. Arrangøren må sende ut minst 514 invitasjoner.

##### Svar
tall: 514

### eksamen-5: Gevinst i en pakke
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 4a
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING
- regel: minst-en, vilkar

#### a)
I én av 500 pakker med frokostblanding ligger et gavekort. Emma kjøper én pakke hver dag. Hvor mange dager tar det før sannsynligheten for at hun har vunnet minst ett gavekort, er minst 25 %? Begrunn valget av sannsynlighetsmodell.

##### Hint
Antall gevinster etter $n$ dager er binomisk fordelt. Løs $1 - 0{,}998^n \geq 0{,}25$.

##### Løsning
Hver pakke er et uavhengig forsøk med samme sannsynlighet $p = \frac{1}{500} = 0{,}002$, og det er bare to utfall. Da er antall gevinster binomisk fordelt.
$$1 - 0{,}998^n \geq 0{,}25 \quad\Rightarrow\quad n \geq \frac{\ln 0{,}75}{\ln 0{,}998} \approx 143{,}7$$
Etter 144 dager er sannsynligheten over 25 %.

##### Svar
tall: 144

## Øvingsoppgaver
### oving-2: Feil i en produksjon
- nivå: middels
- regel: binomisk-sannsynlighet

#### a)
10 % av produktene fra en maskin har feil. Vi tester 10 tilfeldige produkter. Bestem sannsynligheten for nøyaktig 2 med feil, og for høyst 1 med feil.

##### Hint
Binomisk med $n = 10$ og $p = 0{,}1$.

##### Løsning
$$P(X = 2) = \binom{10}{2} \cdot 0{,}1^2 \cdot 0{,}9^8 \approx 0{,}194$$
$$P(X \leq 1) = 0{,}9^{10} + 10 \cdot 0{,}1 \cdot 0{,}9^9 \approx 0{,}736$$

##### Svar
[P(X = 2)] tall: 0,194 ± 0,001
[P(X ≤ 1)] tall: 0,736 ± 0,001

### oving-3: Hvor mange må testes?
- nivå: vanskelig
- regel: minst-en

#### a)
5 % av en vare har feil. Hvor mange varer må vi minst teste for at sannsynligheten for å finne minst én med feil skal være minst 90 %?

##### Hint
Løs $1 - 0{,}95^n \geq 0{,}9$ med logaritmer. Husk at $\ln 0{,}95 < 0$ snur ulikheten.

##### Løsning
$$0{,}95^n \leq 0{,}1 \quad\Rightarrow\quad n \geq \frac{\ln 0{,}1}{\ln 0{,}95} \approx 44{,}9$$
Vi må teste minst 45 varer.

##### Svar
tall: 45

## Flervalg
### flervalg-1
- regel: vilkar

I hvilken situasjon er $X$ binomisk fordelt?

- [x] Du kaster en terning 20 ganger, og $X$ er antall seksere.
  Riktig. 20 uavhengige kast, to utfall (sekser eller ikke) og samme $p = \frac{1}{6}$ hver gang.
- [ ] Du trekker 5 kort fra en kortstokk uten å legge tilbake, og $X$ er antall hjerter.
  Uten tilbakelegging fra en liten bunke endres $p$ etter hvert trekk. Da er vilkåret om fast $p$ ikke oppfylt.
- [ ] Du kaster en terning til du får sekser, og $X$ er antall kast.
  Antall forsøk $n$ er ikke fastsatt på forhånd. En binomisk variabel teller suksesser i et fast antall forsøk.
- [ ] Du kaster én terning, og $X$ er antall øyne.
  Her er det seks mulige utfall, ikke to. $X$ teller ikke antall suksesser.

### flervalg-2
- regel: binomisk-sannsynlighet

Du kaster en mynt 5 ganger. Hva er sannsynligheten for nøyaktig 2 kron?

- [x] $\frac{10}{32}$
  Riktig. $\binom{5}{2} \cdot 0{,}5^2 \cdot 0{,}5^3 = 10 \cdot \frac{1}{32}$.
- [ ] $\frac{1}{32}$
  Du har glemt $\binom{5}{2}$. Da får du bare én rekkefølge, for eksempel KKMMM.
- [ ] $\frac{2}{5}$
  Du har delt antall kron på antall kast. Det er en andel, ikke en sannsynlighet. Bruk den binomiske formelen.
- [ ] $\frac{1}{4}$
  Du har bare regnet $0{,}5^2$ for de to kronene. De tre myntene og antall rekkefølger må også med.

### flervalg-3
- regel: binomisk-sannsynlighet

$X$ er binomisk fordelt med $n = 4$ og $p = 0{,}2$. Hva er $P(X = 1)$?

- [x] $0{,}4096$
  Riktig. $\binom{4}{1} \cdot 0{,}2 \cdot 0{,}8^3 = 4 \cdot 0{,}2 \cdot 0{,}512 = 0{,}4096$.
- [ ] $0{,}1024$
  Du har glemt $\binom{4}{1} = 4$. Suksessen kan komme i hvilket som helst av de fire forsøkene.
- [ ] $0{,}8$
  Du har regnet $n \cdot p = 4 \cdot 0{,}2$. Det er forventet antall suksesser, ikke en sannsynlighet.
- [ ] $0{,}64$
  Eksponenten på $1 - p$ skal være $n - k = 3$. Du har brukt $0{,}8^1$ i stedet for $0{,}8^3$.

### flervalg-4
- regel: minst-k

$X$ er binomisk fordelt. Hvilket uttrykk er lik $P(X \geq 3)$?

- [x] $1 - P(X \leq 2)$
  Riktig. Komplementet til «minst 3» er «høyst 2».
- [ ] $1 - P(X \leq 3)$
  Da trekker du også fra $P(X = 3)$, som skulle vært med.
- [ ] $1 - P(X = 0) - P(X = 1)$
  Du har glemt å trekke fra $P(X = 2)$. Det du har regnet ut, er $P(X \geq 2)$.
- [ ] $P(X \leq 2)$
  Det er komplementet. Du må trekke det fra 1.

### flervalg-5
- regel: minst-k

Du skal finne sannsynligheten for at «mer enn 290» av $X$ inntreffer. Hvilken ulikhet legger du inn i sannsynlighetskalkulatoren?

- [x] $X \geq 291$
  Riktig. «Mer enn 290» tar ikke med 290 selv.
- [ ] $X \geq 290$
  Det er «minst 290». «Mer enn 290» starter på 291.
- [ ] $X \leq 290$
  Det er komplementet, «høyst 290».
- [ ] $X \geq 292$
  Du har hoppet over 291. Det er det første heltallet som er større enn 290.

### flervalg-6
- regel: minst-en

10 % av en vare har feil. Du tester 10 varer. Hva er sannsynligheten for minst én med feil?

- [x] $1 - 0{,}9^{10} \approx 0{,}651$
  Riktig. $P(\text{ingen feil}) = 0{,}9^{10} \approx 0{,}349$, så $P(\text{minst én}) = 1 - 0{,}349$.
- [ ] $1$
  Du har regnet $n \cdot p = 10 \cdot 0{,}1$. Det er forventet antall feil, ikke en sannsynlighet.
- [ ] $0{,}9^{10} \approx 0{,}349$
  Det er sannsynligheten for ingen feil. Du må trekke den fra 1.
- [ ] $1 - 0{,}1^{10}$
  Du har brukt $p$ i stedet for $1 - p$. «Ingen feil» betyr at alle ti er feilfrie, med sannsynlighet $0{,}9$ hver.

### flervalg-7
- regel: minst-en

Sannsynligheten for gevinst i et spill er 0,1 hver gang. Hvor mange ganger må du minst spille for at sannsynligheten for minst én gevinst skal være minst 50 %?

- [x] $7$
  Riktig. $1 - 0{,}9^n \geq 0{,}5$ gir $n \geq \frac{\ln 0{,}5}{\ln 0{,}9} \approx 6{,}58$. Svaret rundes opp.
- [ ] $6$
  Du har rundet ned. Med $n = 6$ er $1 - 0{,}9^6 \approx 0{,}47$, som er under 50 %.
- [ ] $5$
  Du har regnet $\frac{0{,}5}{0{,}1}$, som om sannsynlighetene kunne legges sammen. Løs $1 - 0{,}9^n \geq 0{,}5$.
- [ ] Høyst 6
  Du har glemt å snu ulikheten. $\ln 0{,}9 < 0$, så du får $n \geq 6{,}58$ når du deler på den.

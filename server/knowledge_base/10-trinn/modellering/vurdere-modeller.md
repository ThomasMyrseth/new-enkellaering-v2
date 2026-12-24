---
tittel: Vurdere hvor gyldige modellene er
rekkefølge: 2
---
En modell er en forenkling av virkeligheten. Den gjelder ofte bare for noen verdier av $x$, og den kan gi meningsløse svar hvis vi bruker den langt utenfor dataene den bygger på.

## Regler
- **Definisjonsområde** (de $x$-verdiene modellen gjelder for), for eksempel: $$D_f = [0,\ 250]$$

  Definisjonsområdet er de verdiene av $x$ som modellen gjelder for. Det skrives $D_f$. $[0,\ 250]$ betyr alle tall fra $0$ til $250$. Hakeparentesene viser at begge endepunktene er med. Det samme kan skrives $0 \le x \le 250$.

  Situasjonen bestemmer grensene. Du kan ikke selge et negativt antall billetter, og du kan ikke selge flere billetter enn det er plasser.

  Eksempel: en kinosal har $120$ seter, og en billett koster $100$ kr. Inntekten er $I(x) = 100x$ med

  $$D_I = [0,\ 120]$$

  Den største inntekten er $I(120) = 12\,000$ kr.

  Vanlig feil: å lage modellen uten definisjonsområde. Da kan noen bruke den for $x = 500$, selv om salen bare har $120$ seter.
- **Ekstrapolering** (å bruke modellen utenfor dataene, største $x$ i dataene er $x_{\text{maks}}$): $$x > x_{\text{maks}}$$

  Å ekstrapolere er å bruke modellen for $x$-verdier utenfor dataene den er laget av. $x_{\text{maks}}$ er den største $x$-verdien du har data for. Bruker du modellen for større $x$, gjetter du på at mønsteret fortsetter. Det vet du ikke.

  Like etter de siste dataene er gjetningen ofte grei. Jo lenger ut du går, jo større er sjansen for at svaret blir feil.

  Eksempel: et barn vokser omtrent $6$ cm i året fra $6$ til $10$ år. Modellen er $H(x) = 6x + 115$, der $x$ er antall år etter fylte $6$ år, og $H$ er høyden i cm. Ved $10$ år gir den $139$ cm, som er rimelig. Ved $40$ år er $x = 34$, og modellen gir $319$ cm. Det er helt urimelig, fordi mennesker slutter å vokse.

  Vanlig feil: å presentere et ekstrapolert svar som et sikkert svar. Si heller at det er et anslag, og forklar hvorfor det er usikkert.
- **Avvik mellom data og modell**: $$\text{avvik} = \text{målt verdi} - \text{modellverdi}$$

  Avviket viser hvor langt modellen bommer for ett målepunkt. Du tar den målte verdien og trekker fra verdien modellen gir. Er avviket positivt, gir modellen for lav verdi. Er det negativt, gir modellen for høy verdi.

  Avvik hjelper deg å vurdere hvor godt modellen passer med dataene.

  Eksempel: en valp veier $M(x) = 0{,}5x + 2$ kg etter $x$ uker ifølge en modell. Etter $6$ uker veier den $4{,}8$ kg. Modellen gir $M(6) = 5{,}0$ kg.

  $$\text{avvik} = 4{,}8 - 5{,}0 = -0{,}2$$

  Avviket er $-0{,}2$ kg. Modellen gir en litt for høy verdi denne uken.

  Vanlig feil: å trekke fra i feil rekkefølge. Da får avviket feil fortegn, og du tolker det motsatt.

## Nøkkelpunkter
- Spør alltid: Gjelder modellen for alle $x$? Kan verdiene bli negative eller urimelig store?

  En modell er en forenkling, og ingen modell gjelder for alle tall. Derfor må du alltid sjekke om svarene gir mening i situasjonen.

  Slik sjekker du:

  1. Hva betyr $x$? Kan det være negativt, eller er det en øvre grense?
  2. Sett inn store verdier og verdier nær grensene.
  3. Spør: kan svaret bli negativt når det ikke kan være negativt? Blir det urimelig stort?

  Eksempel: batteriet på en mobil har $B(t) = 100 - 8t$ prosent strøm igjen etter $t$ timer. Med $t = 15$ gir modellen $100 - 120 = -20$ prosent. Det er umulig. Batteriet er tomt når $100 - 8t = 0$, altså etter $12{,}5$ timer. Modellen gjelder bare for $0 \le t \le 12{,}5$.

  Eksponentielle modeller kan gi urimelig store tall. En konto som får $30$ prosent flere følgere hver uke, kan ikke fortsette slik i flere år.
- Velg definisjonsområdet ut fra situasjonen: antall plasser i et lokale, antall timer, antall år med data.

  Definisjonsområdet skal passe med virkeligheten, ikke med hvordan grafen ser ut. Tenk på hva $x$ betyr, og finn den minste og den største verdien som gir mening.

  Slik gjør du det:

  1. Finn den minste verdien. Ofte er den $0$.
  2. Finn den største verdien. Det kan være antall plasser, antall timer i en arbeidsdag eller det siste året du har data for.
  3. Skriv definisjonsområdet som et intervall.

  Eksempel: en konsert i en sal med $200$ plasser gir $D = [0,\ 200]$. En arbeidsdag på høyst $8$ timer gir $D = [0,\ 8]$. Data fra 2015 til 2024, med $x$ som antall år etter 2015, gir $D = [0,\ 9]$.

  Vanlig feil: å velge grensene ut fra vinduet i GeoGebra, eller å la $x$ gå langt forbi det situasjonen tillater.
- En lineær nedgang kan ikke fortsette for alltid. Et antall kan ikke bli negativt.

  En lineær modell med negativt stigningstall synker like mye hvert år. Fortsetter den lenge nok, krysser grafen $x$-aksen. Etter det gir modellen negative tall. Et antall elever, medlemmer eller dyr kan aldri bli negativt. Derfor kan nedgangen ikke fortsette for alltid.

  I virkeligheten flater en nedgang ofte ut, eller den snur.

  Slik håndterer du det:

  1. Finn nullpunktet til modellen.
  2. Begrens definisjonsområdet slik at det slutter før nullpunktet, eller ved det siste året med data.
  3. Kommenter at nedgangen trolig ikke fortsetter likt.

  Eksempel: en skole har $300$ elever og mister $12$ elever per år. Modellen $E(x) = -12x + 300$ gir $0$ elever når $x = 25$. Å si at skolen er tom om $25$ år er urimelig. Nye elever flytter til, og nedgangen kan flate ut.

  Vanlig feil: å bruke nullpunktet som en sikker spådom.
- Små avvik mellom modell og data er normalt. Store eller systematiske avvik betyr at modellen bør endres.

  Ekte data følger aldri en modell helt nøyaktig. Det er alltid litt tilfeldig variasjon. Derfor er små avvik normalt. Men er avvikene store, eller følger de et mønster, beskriver modellen ikke situasjonen godt.

  Systematiske avvik betyr at avvikene har samme fortegn over flere punkter, eller at de vokser jevnt. Det tyder på at du har valgt feil type modell.

  Slik vurderer du:

  1. Regn ut avviket for hvert målepunkt.
  2. Se på hvor store avvikene er.
  3. Se etter et mønster i fortegn eller størrelse.

  Eksempel: dataene er $100, 120, 144, 173, 207$. Den lineære modellen $100 + 20x$ gir $100, 120, 140, 160, 180$. Avvikene er $0, 0, 4, 13, 27$. De vokser og er positive, så de er systematiske. Den eksponentielle modellen $100 \cdot 1{,}2^x$ gir $100, 120, 144, 172{,}8, 207{,}4$, og den passer mye bedre.
- Et råd som bygger på en modell, er bare så godt som modellen. Vurder både modellen og bruken av den.

  Når noen gir et råd ut fra en modell, kan rådet aldri bli bedre enn modellen. Passer modellen dårlig, eller brukes den utenfor dataene, kan rådet bli feil. Du må derfor vurdere både modellen og måten den brukes på.

  Slik vurderer du et råd:

  1. Passer modellen med dataene? Se på avvikene.
  2. Bygger rådet på $x$-verdier innenfor dataene, eller ekstrapolerer det?
  3. Gir svaret mening i virkeligheten?
  4. Konkluder: er rådet godt begrunnet?

  Eksempel: en kiosk har data for dager mellom $18$ og $26$ grader. Modellen $S(t) = 8t - 120$ gir antall solgte is ved $t$ grader. Kiosken vil bestille $S(35) = 160$ is til en dag med $35$ grader. Men $35$ grader er langt utenfor dataene. Kanskje er det for varmt til å gå ut. Rådet er derfor usikkert.

  Vanlig feil: å regne riktig med modellen, men ikke vurdere om det er riktig å bruke den.

## Eksamensoppgaver
### eksamen-3: Overskudd og definisjonsområde
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 2
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del2.pdf
- side: 7
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_26
- regel: definisjonsomrade

#### a)
Elevrådet arrangerer en konsert for å tjene penger til en skoletur. De bruker modellen
$$O(x) = 150x - 18\,000, \qquad 0 \leq x \leq 250$$
der $O(x)$ er overskuddet i kroner når $x$ personer kjøper billett. Hva blir overskuddet hvis 180 personer kommer?

##### Hint
Regn ut $O(180)$.

##### Løsning
$$O(180) = 150 \cdot 180 - 18\,000 = 27\,000 - 18\,000 = 9000$$
Overskuddet blir 9 000 kroner.

##### Svar
[overskudd (kr)] tall: 9000

#### b)
Det viser seg at lokalet bare har plass til 160 personer, og elevrådet trenger et overskudd på minst 15 000 kroner.

- Lise foreslår å øke billettprisen fra 150 til 210 kroner.
- Jonas foreslår å beholde prisen og heller leie et lokale med plass til 300 personer for 24 000 kroner. Han tror de kan selge 270 billetter.

Vurder forslagene. Lag en ny modell med definisjonsområde for forslaget du velger.

##### Hint
Lag én modell for hvert forslag, og finn hvor mange billetter som må selges for å få 15 000 kroner i overskudd.

##### Løsning
Lise: $O_L(x) = 210x - 18\,000$, $0 \leq x \leq 160$.
$$O_L(160) = 33\,600 - 18\,000 = 15\,600, \qquad 210x - 18\,000 \geq 15\,000 \;\Rightarrow\; x \geq 157{,}1$$
De må selge minst 158 av 160 billetter.

Jonas: $O_J(x) = 150x - 24\,000$, $0 \leq x \leq 300$.
$$O_J(270) = 16\,500, \qquad 150x - 24\,000 \geq 15\,000 \;\Rightarrow\; x \geq 260$$
De må selge minst 260 av 300 billetter.

Begge forslagene gir nok overskudd bare hvis nesten alle billettene blir solgt. Lise sitt forslag har lavere kostnader, så de taper mindre hvis få kommer: de går i null allerede ved 86 solgte billetter, mot 160 hos Jonas. Jeg velger Lise sitt forslag med modellen $O_L(x) = 210x - 18\,000$, $0 \leq x \leq 160$. Et annet valg kan også være riktig, så lenge det begrunnes med utregninger.

### eksamen-4: Gir modellen et gyldig råd?
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 2
- oppgave: 7b
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_25
- regel: avvik-mellom-data-og-modell, ekstrapolering

#### a)
Et skolekorps hadde 64 medlemmer i 2021, 58 i 2022, 53 i 2023 og 46 i 2024. Kari lager modellen
$$M(x) = -6x + 64$$
der $x$ er antall år etter 2021. Hun sier: «Om ti år har korpset ingen medlemmer, så det er ikke vits å kjøpe nye instrumenter.»

Hvor godt passer modellen med dataene?

##### Hint
Regn ut $M(0)$, $M(1)$, $M(2)$ og $M(3)$, og sammenlign med de målte tallene.

##### Løsning
$M(0) = 64$, $M(1) = 58$, $M(2) = 52$ og $M(3) = 46$. Modellen treffer tre av fire år nøyaktig og bommer med ett medlem i 2023. Den passer godt for årene 2021 til 2024.

#### b)
Vurder om rådet til Kari bygger på en gyldig bruk av modellen.

##### Hint
Når blir $M(x) = 0$? Hvor langt utenfor dataene er det?

##### Løsning
$$-6x + 64 = 0 \quad\Rightarrow\quad x = \frac{64}{6} \approx 10{,}7$$
Modellen gir null medlemmer rundt 2032. Det er langt utenfor de fire årene med data, så Kari ekstrapolerer. Nedgangen kan flate ut, for eksempel hvis korpset rekrutterer nye medlemmer. Et antall medlemmer kan heller ikke bli negativt, så modellen kan ikke gjelde for alle $x$. Rådet bygger derfor ikke på en gyldig bruk av modellen.

## Øvingsoppgaver
### oving-3: Velg definisjonsområde
- nivå: middels
- regel: definisjonsomrade

#### a)
Et basseng med 45 000 liter vann tømmes med 1 500 liter per minutt. Lag en modell for vannmengden $V(t)$ etter $t$ minutter, og bestem et passende definisjonsområde.

##### Hint
Når er bassenget tomt?

##### Løsning
$$V(t) = 45\,000 - 1500t$$
$$45\,000 - 1500t = 0 \quad\Rightarrow\quad t = 30$$
Definisjonsområdet er $0 \leq t \leq 30$. Etter 30 minutter er bassenget tomt, og modellen ville gitt negative verdier.

##### Svar
[V(t)] uttrykk: 45000 - 1500t
[tomt etter (minutter)] tall: 30

### oving-4: Følgere på nett
- nivå: vanskelig
- regel: ekstrapolering

#### a)
En ny konto på sosiale medier hadde 200 følgere i uke 0, 260 i uke 1, 338 i uke 2 og 439 i uke 3. Vis at en eksponentiell modell passer, og lag modellen.

##### Hint
Regn ut forholdet mellom antall følgere i to uker som kommer etter hverandre.

##### Løsning
$$\frac{260}{200} = 1{,}3, \qquad \frac{338}{260} = 1{,}3, \qquad \frac{439}{338} \approx 1{,}3$$
Antallet ganges med omtrent 1,3 hver uke, så en eksponentiell modell passer:
$$F(x) = 200 \cdot 1{,}3^x$$

##### Svar
uttrykk: 200 * 1,3^x

#### b)
Hva sier modellen om antall følgere etter 20 uker? Vurder om modellen er gyldig så langt fram.

##### Hint
Regn ut $F(20)$, og tenk på hvor mange som kan være interessert i kontoen.

##### Løsning
$$F(20) = 200 \cdot 1{,}3^{20} \approx 38\,000$$
Modellen bygger på bare fire uker med data. Vekst på 30 % hver uke kan ikke fortsette lenge, fordi antallet mulige følgere er begrenset og interessen ofte avtar. Modellen er neppe gyldig så langt fram, og svaret bør bare brukes som et grovt anslag.

##### Svar
[følgere etter 20 uker] tall: 38000 ± 100

## Flervalg
### flervalg-1
- regel: definisjonsomrade

En kinosal har $150$ seter, og en billett koster $120$ kr. Inntekten er $I(x) = 120x$ når $x$ billetter blir solgt. Hvilket definisjonsområde passer?

- [x] $[0,\ 150]$
  Riktig. Kinoen kan selge fra $0$ billetter og opp til antall seter.
- [ ] $[0,\ 120]$
  $120$ er billettprisen. Grensen for $x$ er antall seter, $150$.
- [ ] $[0,\ 18\,000]$
  $18\,000$ kr er den største inntekten, altså en $I$-verdi. Definisjonsområdet gjelder $x$, antall billetter.
- [ ] Alle tall
  Modellen gir ikke mening for negative $x$ eller for flere billetter enn det er seter.

### flervalg-2
- regel: definisjonsomrade

En mobil har $B(t) = 100 - 8t$ prosent strøm igjen etter $t$ timer. Modellen gjelder til batteriet er tomt. Hva er den største $t$ i definisjonsområdet?

- [x] $t = 12{,}5$
  Riktig. $100 - 8t = 0$ gir $t = \frac{100}{8} = 12{,}5$. Etter det ville modellen gitt negativ strøm.
- [ ] $t = 8$
  $8$ er hvor mange prosentpoeng batteriet taper per time. Finn når $B(t) = 0$.
- [ ] $t = 100$
  $100$ er startverdien i prosent. Med $t = 100$ gir modellen $-700$ prosent, som er umulig.
- [ ] $t = 0{,}08$
  Du har regnet $\frac{8}{100}$. Løs $100 - 8t = 0$, som gir $t = \frac{100}{8}$.

### flervalg-3
- regel: definisjonsomrade

En modell bygger på data fra 2016 til 2024, og $x$ er antall år etter 2016. Hvilket definisjonsområde passer med dataene?

- [x] $[0,\ 8]$
  Riktig. 2016 gir $x = 0$, og 2024 gir $x = 2024 - 2016 = 8$.
- [ ] $[0,\ 9]$
  Du har telt antall år med data, som er $9$. Men $x$ er antall år etter 2016, så 2024 gir $x = 8$.
- [ ] $[2016,\ 2024]$
  Det er årstallene. $x$ er antall år etter 2016, så den starter på $0$.
- [ ] $[1,\ 8]$
  2016 er selve startåret, og da er $x = 0$.

### flervalg-4
- regel: ekstrapolering

Modellen $H(x) = 6x + 115$ gir høyden i cm til et barn $x$ år etter fylte $6$ år. Den bygger på målinger fra $6$ til $10$ år, altså $0 \le x \le 4$. Hvilken utregning er en ekstrapolering?

- [x] $H(30)$
  Riktig. $x = 30$ ligger langt utenfor dataene. Modellen gir $295$ cm, som er urimelig, fordi mennesker slutter å vokse.
- [ ] $H(2)$
  $x = 2$ ligger innenfor dataene, mellom $0$ og $4$. Det er ikke ekstrapolering.
- [ ] $H(4)$
  $x = 4$ er den siste målingen. Å ekstrapolere er å gå utenfor dataene, altså $x > 4$.
- [ ] $H(0)$
  $x = 0$ er den første målingen og ligger innenfor dataene.

### flervalg-5
- regel: ekstrapolering

En skole har $E(x) = -15x + 300$ elever $x$ år fra nå, ifølge en modell laget av data fra de siste fire årene. Når gir modellen $0$ elever?

- [x] Om $20$ år
  Riktig. $-15x + 300 = 0$ gir $x = 20$. Det er langt utenfor dataene, så svaret er bare et usikkert anslag. Nedgangen kan flate ut.
- [ ] Om $285$ år
  Du har regnet $300 - 15$. Det er antall elever etter ett år. Løs $-15x + 300 = 0$.
- [ ] Om $4500$ år
  Du har ganget $300$ med $15$. Løs likningen: $15x = 300$ gir $x = 20$.
- [ ] Om $0{,}05$ år
  Du har regnet $\frac{15}{300}$. Det er $300$ som skal deles på $15$.

### flervalg-6
- regel: avvik-mellom-data-og-modell

Modellen $S(t) = 8t - 120$ gir antall solgte is en dag med $t$ grader. En dag med $22$ grader solgte kiosken $51$ is. Hva er avviket?

- [x] $-5$
  Riktig. $S(22) = 176 - 120 = 56$. Avviket er målt verdi minus modellverdi: $51 - 56 = -5$. Modellen ga litt for høy verdi.
- [ ] $5$
  Du har trukket fra i feil rekkefølge: $56 - 51$. Avvik er målt verdi minus modellverdi.
- [ ] $-125$
  Du har glemt $-120$ i modellen og brukt $8 \cdot 22 = 176$. Modellverdien er $176 - 120 = 56$.
- [ ] $107$
  Du har lagt sammen målt verdi og modellverdi. Avviket er differansen: $51 - 56$.

### flervalg-7
- regel: avvik-mellom-data-og-modell

Avvikene mellom data og en lineær modell er $0, 0, 4, 13$ og $27$. Hva tyder det på?

- [x] Avvikene er systematiske, så modellen bør endres
  Riktig. Avvikene har samme fortegn og vokser jevnt. Det tyder på feil type modell, for eksempel at en eksponentiell modell passer bedre.
- [ ] Modellen passer perfekt
  En perfekt modell ville gitt avvik nær $0$ hele veien. Her blir avvikene større og større.
- [ ] Avvikene er små og tilfeldige
  Tilfeldige avvik skifter fortegn og varierer uten mønster. Disse vokser jevnt.
- [ ] Modellen gir for høye verdier
  Positivt avvik betyr at målt verdi er større enn modellverdien. Modellen gir altså for lave verdier.

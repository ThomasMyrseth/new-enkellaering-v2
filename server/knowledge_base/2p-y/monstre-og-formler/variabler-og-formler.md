---
tittel: Variabler og formler
rekkefølge: 2
---
I praktiske situasjoner er det ofte én størrelse som varierer, for eksempel tid, antall eller avstand, og en annen som avhenger av den. Når du har funnet variablene, kan du lage en formel, bruke den og vurdere hvor langt den gjelder.

## Regler
- **Fast del pluss lik økning** (startverdi $b$, økning $a$ per enhet): $$y = a \cdot x + b$$

  Mange praktiske situasjoner har en fast del og en del som øker like mye for hver enhet. $b$ er den faste delen, eller startverdien. $a$ er økningen per enhet. $x$ er variabelen, for eksempel antall timer, kilometer eller måneder.

  Tenk på et treningssenter. Du betaler et fast innmeldingsgebyr én gang, og så like mye hver måned. Gebyret er $b$, og månedsprisen er $a$.

  Eksempel: innmeldingen koster 299 kroner, og hver måned koster 349 kroner. Prisen for $x$ måneder er

  $$y = 349x + 299$$

  Ett år koster $349 \cdot 12 + 299 = 4487$ kroner. Grafen er en rett linje som skjærer $y$-aksen i $b$ og har stigningstall $a$.

  Vanlig feil: å bytte om $a$ og $b$. Spør deg: hva betaler jeg uansett? Det er $b$. Hva betaler jeg for hver enhet? Det er $a$.
- **Økning per enhet** fra to verdier: $$a = \frac{y_2 - y_1}{x_2 - x_1}$$

  Kjenner du to verdier, kan du finne økningen per enhet. Du deler endringen i $y$ på endringen i $x$. $(x_1, y_1)$ og $(x_2, y_2)$ er de to parene du kjenner.

  Øker $y$ like mye for hver enhet, er den samlede økningen $a$ ganger antall enheter. Derfor finner du $a$ ved å dele den samlede økningen på antall enheter.

  Eksempel: en strømregning er 820 kroner når du bruker 400 kWh, og 1300 kroner når du bruker 700 kWh.

  $$a = \frac{1300 - 820}{700 - 400} = \frac{480}{300} = 1{,}6$$

  Strømmen koster $1{,}6$ kroner per kWh. Den faste delen finner du ved å sette inn ett av parene: $820 - 1{,}6 \cdot 400 = 180$ kroner.

  Vanlig feil: å trekke fra i ulik rekkefølge i teller og nevner. Starter du med $y_2$ i telleren, må du starte med $x_2$ i nevneren.
- **Løse for $x$**: $$a \cdot x + b = c \quad\Rightarrow\quad x = \frac{c - b}{a}$$

  Ofte kjenner du resultatet $c$ og vil finne hvor stor $x$ må være. Da trekker du fra den faste delen $b$ først. Det som er igjen, skyldes økningen. Det deler du på $a$ for å finne antall enheter.

  Det er samme tankegang som i hverdagen. Har du 500 kroner og må betale 100 kroner i fast avgift, har du 400 kroner igjen. Koster hver enhet 50 kroner, får du 8 enheter.

  Eksempel: et mobilabonnement koster 149 kroner per måned pluss 15 kroner per GB. Hvor mange GB kan du bruke for 374 kroner?

  $$15x + 149 = 374 \quad\Rightarrow\quad x = \frac{374 - 149}{15} = \frac{225}{15} = 15$$

  Du kan bruke 15 GB. Du kan også løse likningen grafisk i GeoGebra. Tegn linjen og $y = 374$, og finn skjæringspunktet.

  Vanlig feil: å dele før du trekker fra, slik at du regner $\frac{374}{15} - 149$. Trekk alltid fra $b$ først.

## Nøkkelpunkter
- Skriv hva hver variabel står for, med enhet: «$x$ er antall dager», «$L(x)$ er lengden i meter».

  En formel er bare tall og bokstaver hvis leseren ikke vet hva bokstavene betyr. Skriv derfor med ord hva hver variabel står for, og ta med enheten.

  Det hjelper deg selv også. Vet du at $x$ er antall dager, ser du at $x = 2{,}5$ betyr to og en halv dag. Du ser også om svaret skal være i meter eller i kroner.

  Slik gjør du det. Velg en bokstav for størrelsen som varierer, og skriv «$x$ er ...» med enhet. Gjør det samme for størrelsen som avhenger av den. Skriv så formelen.

  Eksempel: «$x$ er antall timer du jobber. $L(x)$ er lønnen i kroner.» Med en timelønn på 185 kroner blir formelen $L(x) = 185x$. Da er $L(7{,}5) = 1387{,}5$, altså 1387,50 kroner for en arbeidsdag på 7,5 timer.

  Vanlig feil: å skrive «$x$ er tid» uten enhet. Er det sekunder, timer eller år? Svaret kan bli helt feil hvis du blander enheter.
- Kontroller formelen mot opplysningene i teksten, for eksempel startverdien og målet.

  Når du har laget en formel, setter du inn verdiene fra teksten og ser om du får det teksten sier. Det tar kort tid og avslører mange feil.

  Sjekk særlig startverdien og målet. Startverdien finner du ved å sette inn $x = 0$. Målet finner du ved å sette inn den siste verdien av $x$.

  Eksempel: en sparegris har 200 kroner, og du legger inn 50 kroner hver uke. Målet er 1200 kroner etter 20 uker. Formelen er $S(x) = 50x + 200$.

  $$S(0) = 200 \qquad S(20) = 50 \cdot 20 + 200 = 1200$$

  Begge stemmer med teksten. Hadde du skrevet $S(x) = 200x + 50$, ville $S(0) = 50$ avslørt feilen med en gang.

  Vanlig feil: å hoppe over kontrollen fordi formelen ser riktig ut. En formel der $a$ og $b$ er byttet om, ser ofte like riktig ut.
- Tenk over definisjonsmengden. Et antall personer kan ikke være negativt eller et desimaltall.

  Definisjonsmengden er de verdiene av $x$ som gir mening i situasjonen. En formel kan regne ut svar for alle tall, men ikke alle svar betyr noe. Antall personer kan ikke være negativt eller et desimaltall.

  Tenk over to ting. Hvilke verdier er mulige? Og hvor lenge gjelder modellen? En plan for 16 dager sier ingenting om dag 30.

  Eksempel: en buss med 50 plasser koster 6000 kroner, og prisen deles likt. Prisen per person er $P(x) = \frac{6000}{x}$, der $x$ er et helt tall fra 1 til 50. $P(7) \approx 857{,}14$ gir mening. $P(2{,}5)$ gir ikke mening, for det finnes ingen halv person. $P(60)$ gir heller ikke mening, for bussen har bare 50 plasser.

  Skriv definisjonsmengden sammen med formelen, for eksempel $x \in \{1, 2, \dots, 50\}$ eller $0 \leq x \leq 16$.

  Vanlig feil: å svare «$7{,}4$ personer». Rund av til et helt tall, og tenk over om du skal runde opp eller ned.
- Generalisering betyr å gå fra noen eksempler til en formel som gjelder for alle $n$. Begrunn den med hvordan situasjonen er bygd opp.

  Å generalisere betyr å se et mønster i noen eksempler og lage en formel som gjelder for alle tilfeller. Formelen bruker en variabel, for eksempel $n$, i stedet for et bestemt tall.

  En god generalisering bygger på hvordan situasjonen er laget, ikke bare på tallene. Da kan du forklare hvorfor formelen gjelder for alle $n$, også dem du ikke har sjekket.

  Slik gjør du det. Regn ut noen tilfeller, for eksempel $n = 1, 2, 3$. Se hva som skjer hver gang $n$ øker med 1. Forklar det med ord, skriv det som en formel, og kontroller formelen mot eksemplene.

  Eksempel: et langbord lages av kvadratiske bord satt etter hverandre. Hvert bord har plass til én person på hver side. Med $n$ bord sitter det $n$ personer på hver langside og én person på hver ende. Altså er antall plasser

  $$P(n) = 2n + 2$$

  Sjekk: 1 bord gir 4 plasser, og 3 bord gir 8 plasser.

  Vanlig feil: å gjette en formel som passer for de tre første tilfellene, uten å begrunne den. Den kan svikte for større $n$.

## Eksamensoppgaver
### eksamen-3: Maling av et gjerde
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 5
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 25
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
En dugnadsgjeng maler et langt gjerde. I dag er 12 m malt. De vil male like mange meter hver dag, og målet er at 60 m skal være malt etter 16 dager. Sett opp en modell for hvor mange meter som er malt etter $x$ dager.

##### Hint
Hvor mange meter skal males på 16 dager? Del på antall dager.

##### Løsning
De skal male $60 - 12 = 48$ m på 16 dager, altså $\frac{48}{16} = 3$ m per dag.
$$L(x) = 3x + 12, \quad 0 \leq x \leq 16$$

#### b)
Hvor mange dager tar det før 33 m er malt ifølge modellen?

##### Hint
Løs $L(x) = 33$.

##### Løsning
$$3x + 12 = 33 \quad\Rightarrow\quad 3x = 21 \quad\Rightarrow\quad x = 7$$
Det tar 7 dager.

## Øvingsoppgaver
### oving-2: Taxiprisen
- nivå: middels

#### a)
En taxi har startpris 60 kroner og tar 18 kroner per kilometer. Lag en formel for prisen $P(x)$ for en tur på $x$ km. Hva koster 25 km, og hvor langt kan du kjøre for 600 kroner?

##### Hint
Startprisen er den faste delen. Prisen per kilometer er økningen.

##### Løsning
$$P(x) = 18x + 60$$
$$P(25) = 18 \cdot 25 + 60 = 510$$
$$18x + 60 = 600 \quad\Rightarrow\quad x = 30$$
25 km koster 510 kroner, og for 600 kroner kan du kjøre 30 km.

### oving-3: Håndhilsninger
- nivå: vanskelig

#### a)
På et møte hilser alle på alle én gang. Med 2 personer blir det 1 håndhilsning, med 3 blir det 3 og med 4 blir det 6. Lag en formel for antall håndhilsninger med $n$ personer, og bruk den for 10 personer.

##### Hint
Hver person hilser på $n - 1$ andre. Hvor mange ganger blir hver håndhilsning da telt?

##### Løsning
Hver av de $n$ personene hilser på $n - 1$ andre, men da er hver håndhilsning telt to ganger:
$$H(n) = \frac{n(n - 1)}{2}$$
Kontroll: $H(4) = \frac{4 \cdot 3}{2} = 6$. Med 10 personer:
$$H(10) = \frac{10 \cdot 9}{2} = 45$$

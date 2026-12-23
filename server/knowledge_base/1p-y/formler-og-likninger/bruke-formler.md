---
tittel: Bruke og snu formler
rekkefølge: 1
---
En formel viser sammenhengen mellom størrelser. Du setter inn det du vet, og regner ut det du skal finne. Står den ukjente ikke alene, snur du formelen først.

## Regler
- **Ohms lov** (spenning $U$ i volt, resistans $R$ i ohm, strøm $I$ i ampere): $$U = R \cdot I$$

  Ohms lov sier hvordan spenning, resistans og strøm henger sammen i en elektrisk krets. Spenningen $U$ er det som «presser» strømmen gjennom ledningen. Resistansen $R$ er hvor mye komponenten bremser strømmen. Strømmen $I$ er hvor mye elektrisitet som går gjennom.

  Tenk på vann i en slange. Mer trykk gir mer vann, og en trangere slange gir mindre vann. På samme måte gir høyere spenning mer strøm, og høyere resistans gir mindre strøm.

  Eksempel: Et varmeelement har resistansen $46\,\Omega$, og strømmen er 5 A.

  $$U = 46 \cdot 5 = 230$$

  Spenningen er 230 V.

  Vanlig feil: å blande bokstavene. $I$ er strøm og $U$ er spenning, selv om det er lett å tro noe annet.
- **Effekt** (effekt $P$ i watt): $$P = U \cdot I$$

  Effekten $P$ er hvor mye energi et apparat bruker per sekund. Den måles i watt (W). Formelen sier at effekten er spenningen ganget med strømmen. Høyere spenning eller mer strøm gir altså større effekt. Effekten står ofte på et merkeskilt under apparatet.

  Eksempel: En hårføner kobles til 230 V og trekker 8 A.

  $$P = 230 \cdot 8 = 1840$$

  Hårføneren har effekten 1840 W, altså 1,84 kW.

  Vanlig feil: å sette inn kilowatt direkte. En vannkoker på 2 kW har effekten 2000 W. Gjør om til watt før du regner med volt og ampere.
- **Malingsforbruk** (areal $A$, antall strøk $n$, dekkevne $d$ i m² per liter): $$\text{liter} = \frac{A \cdot n}{d}$$

  Dekkevnen $d$ sier hvor mange kvadratmeter én liter maling dekker. Den står på malingsspannet. Maler du to strøk, må du dekke hele arealet to ganger. Derfor ganger du arealet med antall strøk. Til slutt deler du på dekkevnen for å finne antall liter.

  Eksempel: Et tak på 24 m² skal ha to strøk, og malingen dekker 10 m² per liter.

  $$\text{liter} = \frac{24 \cdot 2}{10} = 4{,}8$$

  Du trenger 4,8 liter. Selges malingen i spann på 1 liter, må du kjøpe 5 spann.

  Vanlig feil: å gange med dekkevnen i stedet for å dele, eller å glemme antall strøk. Rund alltid opp når du skal kjøpe.
- **Snu en formel** (gjør det samme på begge sider): $$P = U \cdot I \quad\Rightarrow\quad I = \frac{P}{U}$$

  Å snu en formel betyr å skrive den om slik at en annen størrelse står alene. Du gjør det samme på begge sider av likhetstegnet, slik som når du løser en likning. I $P = U \cdot I$ er $I$ ganget med $U$. Deler du begge sider på $U$, står $I$ alene.

  På samme måte kan du snu Ohms lov. Deler du $U = R \cdot I$ på $I$, får du

  $$R = \frac{U}{I}$$

  Eksempel: En ovn kobles til 230 V, og strømmen er 10 A.

  $$R = \frac{230}{10} = 23$$

  Resistansen er $23\,\Omega$.

  Vanlig feil: å snu brøken feil vei, for eksempel $I = \frac{U}{P}$. Sjekk med tall du kjenner: $\frac{2300}{230} = 10$ A er rimelig for en vannkoker.

## Nøkkelpunkter
- Skriv formelen, sett inn tallene med enheter, og regn ut.

  Når du skriver formelen først, ser både du og sensor hva du gjør. Det gir poeng selv om du skulle regne feil til slutt. Enhetene viser at du har satt inn riktig tall på riktig plass.

  Slik gjør du det:
  - Skriv formelen med bokstaver.
  - Bytt ut bokstavene med tall og enheter.
  - Regn ut, og skriv svaret med enhet.

  Eksempel: En panelovn kobles til 230 V og trekker 4 A.

  $$P = U \cdot I = 230\text{ V} \cdot 4\text{ A} = 920\text{ W}$$

  Vanlig feil: å skrive bare svaret. Da kan ingen se hvor en eventuell feil oppstod.
- Sjekk at enhetene passer: W, V og A i elektroformlene, m² og liter i malingsformelen.

  Formlene gir bare riktig svar når tallene har enhetene formelen er laget for. Elektroformlene bruker watt, volt og ampere. Malingsformelen bruker kvadratmeter og liter. Er et tall oppgitt i kW eller cm, må du gjøre det om først.

  Eksempel: En varmeovn på 2,2 kW kobles til 230 V. Gjør om til 2200 W før du regner:

  $$I = \frac{2200}{230} \approx 9{,}6$$

  Strømmen er omtrent 9,6 A. Setter du inn 2,2 i stedet, får du 0,0096 A, som er altfor lite.

  Det samme gjelder maling. En vegg på 350 cm ganger 250 cm er $3{,}5\text{ m} \cdot 2{,}5\text{ m} = 8{,}75\text{ m}^2$.
- Snu formelen før du setter inn tall, så ser du lettere hva du gjør.

  Med bokstaver er det lettere å se hva som er ganget og hva som er delt. Med mange desimaltall blir det fort rot. Når formelen er snudd, setter du inn tallene i ett steg.

  Eksempel: Hvor mange kvadratmeter kan du male med 10 liter, to strøk og dekkevne 8 m² per liter? Du skal finne $A$, så snu malingsformelen:
  - Gang begge sider med $d$: $\text{liter} \cdot d = A \cdot n$.
  - Del begge sider på $n$: $A = \frac{\text{liter} \cdot d}{n}$.

  $$A = \frac{10 \cdot 8}{2} = 40$$

  Du kan male 40 m².
- Vurder svaret: er strømmen eller mengden maling rimelig for situasjonen?

  Til slutt bør du spørre deg selv om svaret gir mening. Du vet mye om hverdagen. En vannkoker eller panelovn trekker noen få ampere, sjelden over 16 A. Et vanlig rom trenger noen liter maling, ikke hundre. Et urimelig svar betyr ofte at du har snudd formelen feil eller glemt å gjøre om en enhet.

  Eksempel: En elev regner ut strømmen i en vannkoker på 2300 W og 230 V som $\frac{230}{2300} = 0{,}1$ A. Det er altfor lite til å koke vann. Brøken er snudd feil vei. Riktig er

  $$I = \frac{2300}{230} = 10$$

  Strømmen er 10 A, som er rimelig.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Ohms lov
- nivå: lett
- regel: ohms-lov

#### a)
En motstand på $12\,\Omega$ har en strøm på $0{,}5$ A gjennom seg. Hva er spenningen over motstanden?

##### Hint
Bruk $U = R \cdot I$.

##### Løsning
$$U = 12 \cdot 0{,}5 = 6$$
Spenningen er 6 V.

##### Svar
tall: 6

### oving-2: Strøm i en vannkoker
- nivå: middels
- regel: effekt, snu-en-formel

#### a)
En vannkoker har effekten 2300 W og kobles til 230 V. Hvor stor strøm går gjennom den?

##### Hint
Snu $P = U \cdot I$ slik at $I$ står alene.

##### Løsning
$$I = \frac{P}{U} = \frac{2300}{230} = 10$$
Strømmen er 10 A.

##### Svar
tall: 10

### oving-3: Hvor mye maling?
- nivå: middels
- regel: malingsforbruk

#### a)
En vegg på 36 m² skal males med to strøk. Malingen dekker 8 m² per liter. Hvor mange liter maling trengs?

##### Hint
Sett inn $A = 36$, $n = 2$ og $d = 8$ i malingsformelen.

##### Løsning
$$\frac{36 \cdot 2}{8} = \frac{72}{8} = 9$$
Det trengs 9 liter maling.

##### Svar
tall: 9

## Flervalg
### flervalg-1
- regel: ohms-lov

En motstand på $23\,\Omega$ har en strøm på 10 A gjennom seg. Hva er spenningen?

- [x] 230 V
  Riktig. $U = R \cdot I = 23 \cdot 10 = 230$ V.
- [ ] 2,3 V
  Du har delt $R$ på $I$. Ohms lov er $U = R \cdot I$, så du ganger.
- [ ] 0,43 V
  Du har delt $I$ på $R$. Spenningen er resistansen ganget med strømmen.
- [ ] 33 V
  Du har lagt sammen 23 og 10. Ohms lov er et produkt: $U = R \cdot I$.

### flervalg-2
- regel: effekt

En panelovn kobles til 230 V og trekker 6 A. Hva er effekten?

- [x] 1380 W
  Riktig. $P = U \cdot I = 230 \cdot 6 = 1380$ W.
- [ ] 38,3 W
  Du har delt spenningen på strømmen. Det gir resistansen i ohm, ikke effekten. Effekten er $P = U \cdot I$.
- [ ] 236 W
  Du har lagt sammen 230 og 6. Effekten er spenning ganget med strøm.
- [ ] 1,38 W
  Du har regnet ut effekten i kW, men skrevet W. 1,38 kW er 1380 W.

### flervalg-3
- regel: effekt, snu-en-formel

En vannkoker på 2 kW kobles til 230 V. Hvor stor er strømmen, omtrent?

- [x] 8,7 A
  Riktig. Gjør om til watt først: 2 kW er 2000 W. $I = \frac{P}{U} = \frac{2000}{230} \approx 8{,}7$ A.
- [ ] 0,0087 A
  Du har satt inn 2 i stedet for 2000 W. Gjør om kW til W før du regner med volt og ampere.
- [ ] 115 A
  Du har delt spenningen på 2 kW. Snu formelen riktig: $I = \frac{P}{U}$, med $P$ i watt.
- [ ] 460 000 A
  Du har ganget $P$ med $U$. Snu $P = U \cdot I$ ved å dele begge sider på $U$.

### flervalg-4
- regel: malingsforbruk

En vegg på 30 m² skal ha to strøk. Malingen dekker 10 m² per liter. Hvor mye maling trengs?

- [x] 6 L
  Riktig. $\text{liter} = \frac{A \cdot n}{d} = \frac{30 \cdot 2}{10} = 6$ L.
- [ ] 3 L
  Du har glemt de to strøkene. Hele arealet skal dekkes to ganger: $30 \cdot 2 = 60$ m².
- [ ] 600 L
  Du har ganget med dekkevnen. Dekkevnen er m² per liter, så du deler på den.
- [ ] 0,17 L
  Du har snudd brøken, $\frac{10}{30 \cdot 2}$. Arealet ganger antall strøk står i telleren, dekkevnen i nevneren.

### flervalg-5
- regel: malingsforbruk

Et tak på 45 m² skal ha to strøk. Malingen dekker 8 m² per liter og selges i spann på 3 liter. Hvor mange spann må du kjøpe?

- [x] 4 spann
  Riktig. $\frac{45 \cdot 2}{8} = 11{,}25$ L, og $\frac{11{,}25}{3} = 3{,}75$. Du må runde opp til 4 spann.
- [ ] 3 spann
  Du har rundet ned. 3 spann er bare 9 liter, og du trenger 11,25 liter. Rund alltid opp når du kjøper.
- [ ] 2 spann
  Du har glemt de to strøkene. Med to strøk trengs $\frac{45 \cdot 2}{8} = 11{,}25$ L.
- [ ] 12 spann
  Du har tatt antall liter som antall spann. Hvert spann rommer 3 liter, så del 11,25 på 3 og rund opp.

### flervalg-6
- regel: snu-en-formel

Hvilken formel får du når du snur Ohms lov $U = R \cdot I$ slik at $I$ står alene?

- [x] $I = \frac{U}{R}$
  Riktig. Del begge sider på $R$: $\frac{U}{R} = I$.
- [ ] $I = \frac{R}{U}$
  Brøken er snudd feil vei. Sjekk med tall: $U = 230$ og $R = 23$ gir $I = \frac{230}{23} = 10$ A.
- [ ] $I = U \cdot R$
  $I$ er ganget med $R$. For å få $I$ alene må du dele på $R$, ikke gange.
- [ ] $I = U - R$
  $R$ og $I$ er ganget sammen, ikke lagt sammen. Da må du dele på $R$.

### flervalg-7
- regel: snu-en-formel, malingsforbruk

Du har 12 liter maling som dekker 9 m² per liter. Du skal male to strøk. Hvor stort areal kan du male?

- [x] 54 m²
  Riktig. Snu formelen: $A = \frac{\text{liter} \cdot d}{n} = \frac{12 \cdot 9}{2} = 54$ m².
- [ ] 216 m²
  Du har ganget med antall strøk. To strøk betyr at malingen rekker over halvparten så stort areal, så du deler på 2.
- [ ] 108 m²
  Du har glemt de to strøkene. 12 liter dekker 108 m² én gang, altså 54 m² med to strøk.
- [ ] 2,7 m²
  Du har satt inn tallene på feil plass, $\frac{12 \cdot 2}{9}$. Snu formelen først: $A = \frac{\text{liter} \cdot d}{n}$.

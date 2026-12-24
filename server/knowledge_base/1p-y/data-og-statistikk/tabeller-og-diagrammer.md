---
tittel: Tabeller og diagrammer
rekkefølge: 2
---
Data presenteres i tabeller og diagrammer. Valget av diagram avhenger av hva du vil vise: sammenligning, andeler eller utvikling over tid.

## Regler
- **Relativ frekvens**: $$\text{relativ frekvens} = \frac{\text{frekvens}}{\text{totalt antall}}$$

  Frekvensen er hvor mange ganger noe forekommer. Den relative frekvensen er hvor stor andel det er av alle. Du får den ved å dele frekvensen på totalt antall. Svaret er et desimaltall mellom 0 og 1. Ganger du med 100, får du andelen i prosent.

  Relativ frekvens er nyttig når du vil sammenligne grupper av ulik størrelse. 30 av 50 er en større andel enn 40 av 100, selv om 40 er flere.

  Eksempel: Et bilverksted hadde 80 oppdrag en måned, og 25 av dem var dekkskift.

  $$\frac{25}{80} = 0{,}3125 \approx 31\ \%$$

  Omtrent 31 % av oppdragene var dekkskift.

  Sjekk: alle de relative frekvensene i en tabell skal til sammen bli 1, altså 100 %.
- **Vinkel i sektordiagram**: $$\text{vinkel} = \frac{\text{frekvens}}{\text{totalt antall}} \cdot 360^\circ$$

  Et sektordiagram er en sirkel delt i sektorer, ett «kakestykke» for hver kategori. Hele sirkelen er $360^\circ$ og svarer til alle observasjonene. Hver kategori får like stor del av sirkelen som den har av dataene. Derfor ganger du den relative frekvensen med $360^\circ$.

  Eksempel: En kafé solgte 60 varme drikker: 30 kaffe, 18 te og 12 kakao. Hver drikk svarer til $\frac{360^\circ}{60} = 6^\circ$.

  $$\text{kaffe: } \frac{30}{60} \cdot 360^\circ = 180^\circ \qquad \text{te: } \frac{18}{60} \cdot 360^\circ = 108^\circ \qquad \text{kakao: } \frac{12}{60} \cdot 360^\circ = 72^\circ$$

  Sjekk: $180^\circ + 108^\circ + 72^\circ = 360^\circ$.

  Vanlig feil: å gange med 100 i stedet for $360^\circ$. Da får du prosent, ikke grader.

## Nøkkelpunkter
- Søylediagram: sammenligne antall i ulike kategorier.

  I et søylediagram får hver kategori en søyle. Høyden på søylen viser antallet eller verdien. Øyet sammenligner høyder raskt, så du ser med en gang hvilken kategori som er størst og minst. Kategoriene kan være alt fra størrelser og farger til avdelinger i en bedrift.

  Eksempel: En klesbutikk solgte 14 jakker i S, 32 i M, 27 i L og 9 i XL. Lag én søyle per størrelse, med størrelse langs den vannrette aksen og antall jakker langs den loddrette. Diagrammet viser tydelig at M og L selger best.

  Tips: skal du sammenligne to perioder, for eksempel to år, kan du sette to søyler ved siden av hverandre for hver kategori.
- Sektordiagram: vise andeler av en helhet. Summen av vinklene skal bli $360^\circ$.

  Et sektordiagram passer når kategoriene til sammen utgjør hele datasettet, altså 100 %. Det viser godt hvor stor del hver kategori er av helheten. Det er dårlig til å sammenligne små forskjeller og til å vise utvikling over tid.

  Slik lager du det:
  - Regn ut vinkelen for hver kategori med $\frac{\text{frekvens}}{\text{totalt antall}} \cdot 360^\circ$.
  - Sjekk at vinklene til sammen blir $360^\circ$.
  - Tegn sektorene med gradskive, og skriv navn eller prosent på hver.

  Eksempel: 18 av 40 kunder betalte med kort. Det gir $\frac{18}{40} \cdot 360^\circ = 162^\circ$, som er 45 % av sirkelen.

  Vanlig feil: å runde av vinklene slik at summen blir $359^\circ$ eller $361^\circ$. Juster da den største sektoren litt.
- Linjediagram: vise utvikling over tid, for eksempel salg per måned.

  I et linjediagram står tiden langs den vannrette aksen. Hver måling blir et punkt, og punktene bindes sammen med linjer. Når linjen går oppover, øker verdien. Når den går nedover, minker den. Brattheten viser hvor raskt endringen skjer.

  Eksempel: En hagebutikk solgte for 40 000, 45 000, 60 000, 150 000, 210 000 og 180 000 kroner fra januar til juni. Linjen er nesten flat de tre første månedene. Fra mars til april stiger den bratt, med 90 000 kroner, fordi sesongen starter. I juni går den litt ned igjen.

  Vanlig feil: å bruke linjediagram for kategorier uten rekkefølge, som betalingsmåter. Linjen mellom punktene betyr da ingenting. Bruk heller søylediagram.
- Gi diagrammet tittel, navn på aksene og enheter. Start den loddrette aksen på 0, ellers kan forskjellene se større ut enn de er.

  Et diagram skal kunne leses uten ekstra forklaring. Tittelen sier hva diagrammet viser. Aksenavn og enheter sier hva tallene betyr, for eksempel «Salg (kroner)» eller «Måned».

  Starter den loddrette aksen høyere enn 0, blir søylene kuttet nederst. Da ser små forskjeller store ut. Slike diagrammer brukes noen ganger i reklame for å lure leseren.

  Eksempel: To butikker solgte for 980 og 1020 kroner. Forskjellen er bare omtrent 4 %. Starter aksen på 950, blir søylene 30 og 70 enheter høye. Da ser den ene ut til å selge over dobbelt så mye som den andre.
- Store datasett: bruk regneark til å telle opp (ANTALL.HVIS) og lage diagrammet.

  Med hundrevis av svar tar det lang tid å telle for hånd, og det er lett å telle feil. Funksjonen ANTALL.HVIS teller hvor mange celler i et område som oppfyller et kriterium. Den skrives `=ANTALL.HVIS(område; kriterium)`.

  Slik gjør du det:
  - Skriv alle svarene i én kolonne.
  - Lag en liten tabell med én rad per kategori, og tell med ANTALL.HVIS.
  - Merk tabellen og sett inn et diagram.

  Eksempel: 200 betalinger står i cellene B2 til B201. `=ANTALL.HVIS(B2:B201; "Kort")` gir antall kortbetalinger. Gjør det samme for «Vipps» og «Kontant».

  Vanlig feil: å skrive kriteriet litt annerledes enn i dataene, for eksempel «kort » med mellomrom. Da blir de ikke telt med. Sjekk at summen av tellingene blir 200.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-2: Betalingsmåter i et sektordiagram
- nivå: middels
- regel: vinkel-i-sektordiagram

#### a)
En butikk registrerte hvordan 40 kunder betalte: 18 med kort, 12 med Vipps og 10 kontant. Regn ut vinklene du trenger for å lage et sektordiagram.

##### Hint
Hver kunde svarer til $\frac{360^\circ}{40} = 9^\circ$.

##### Løsning
$$\text{kort: } \frac{18}{40} \cdot 360^\circ = 162^\circ \qquad \text{Vipps: } \frac{12}{40} \cdot 360^\circ = 108^\circ \qquad \text{kontant: } \frac{10}{40} \cdot 360^\circ = 90^\circ$$
Sjekk: $162^\circ + 108^\circ + 90^\circ = 360^\circ$.

##### Svar
[kort] tall: 162
[Vipps] tall: 108
[kontant] tall: 90

## Flervalg
### flervalg-1
- regel: relativ-frekvens

Et bilverksted hadde 120 oppdrag en måned, og 30 av dem var EU-kontroll. Hva er den relative frekvensen for EU-kontroll?

- [x] 0,25
  Riktig. $\frac{30}{120} = 0{,}25$, altså 25 % av oppdragene.
- [ ] 4
  Du har delt totalt antall på frekvensen. Relativ frekvens er frekvensen delt på totalt antall, og den ligger alltid mellom 0 og 1.
- [ ] 30
  Det er frekvensen, altså antall oppdrag. Den relative frekvensen er andelen: $\frac{30}{120}$.
- [ ] 0,3
  Du har delt på 100 i stedet for på totalt antall. Det var 120 oppdrag, så du deler på 120.

### flervalg-2
- regel: relativ-frekvens

På avdeling A jobber 18 av 60 ansatte deltid. På avdeling B jobber 24 av 120 ansatte deltid. Hvilken avdeling har størst andel deltidsansatte?

- [x] Avdeling A, med 30 %
  Riktig. A: $\frac{18}{60} = 0{,}30$. B: $\frac{24}{120} = 0{,}20$. A har størst andel, selv om B har flest deltidsansatte.
- [ ] Avdeling B, med 24 deltidsansatte
  Du har sammenlignet antall, ikke andel. Avdelingene er ulike store, så regn ut relativ frekvens for hver.
- [ ] Avdeling B, med 20 %
  B har 20 %, men A har $\frac{18}{60} = 30$ %. A har altså størst andel.
- [ ] Avdeling A, med 18 %
  Du har brukt antallet 18 som prosent. Andelen er $\frac{18}{60} = 0{,}30$, altså 30 %.

### flervalg-3
- regel: relativ-frekvens

En tabell har tre kategorier. To av de relative frekvensene er 0,45 og 0,30. Hva er den tredje?

- [x] 0,25
  Riktig. Alle de relative frekvensene skal bli 1 til sammen: $1 - 0{,}45 - 0{,}30 = 0{,}25$.
- [ ] 0,75
  Det er summen av de to du kjenner. Trekk summen fra 1, siden alle til sammen skal bli 1.
- [ ] 0,15
  Du har regnet $0{,}45 - 0{,}30$. Den tredje er det som mangler opp til 1: $1 - 0{,}45 - 0{,}30$.
- [ ] 0,70
  Du har glemt 0,45. Begge de kjente frekvensene skal trekkes fra 1.

### flervalg-4
- regel: vinkel-i-sektordiagram

24 av 80 kunder betalte med Vipps. Hvor stor vinkel får Vipps i et sektordiagram?

- [x] $108^\circ$
  Riktig. $\frac{24}{80} \cdot 360^\circ = 0{,}3 \cdot 360^\circ = 108^\circ$.
- [ ] $30^\circ$
  Du har ganget med 100 i stedet for $360^\circ$. Da får du prosent, ikke grader.
- [ ] $0{,}3^\circ$
  Det er den relative frekvensen. Gang med $360^\circ$ for å få vinkelen.
- [ ] $1200^\circ$
  Du har snudd brøken, $\frac{80}{24}$. Vinkelen er frekvensen delt på totalt antall, ganget med $360^\circ$. En sektor kan ikke være større enn $360^\circ$.

### flervalg-5
- regel: vinkel-i-sektordiagram

En kantine solgte 120 lunsjer en uke, og 54 av dem var suppe. Hvor stor vinkel får suppe i et sektordiagram?

- [x] $162^\circ$
  Riktig. $\frac{54}{120} \cdot 360^\circ = 0{,}45 \cdot 360^\circ = 162^\circ$.
- [ ] $45^\circ$
  Du har ganget med 100. Da får du 45 %, ikke grader. Gang den relative frekvensen med $360^\circ$.
- [ ] $54^\circ$
  Du har brukt frekvensen som vinkel. Det ville bare stemt om det var 360 lunsjer til sammen.
- [ ] $0{,}45^\circ$
  Det er den relative frekvensen. Gang med $360^\circ$.

### flervalg-6
- regel: vinkel-i-sektordiagram

I en undersøkelse med 200 svar har én sektor i sektordiagrammet vinkelen $90^\circ$. Hvor mange svar hører til den sektoren?

- [x] 50 svar
  Riktig. Sektoren er $\frac{90^\circ}{360^\circ} = 0{,}25$ av sirkelen, og $0{,}25 \cdot 200 = 50$.
- [ ] 162 svar
  Du har regnet $\frac{90}{200} \cdot 360$. Her kjenner du vinkelen, så andelen er $\frac{90}{360}$. Gang den med 200.
- [ ] 180 svar
  Du har brukt 100 i stedet for $360^\circ$. Hele sirkelen er $360^\circ$, så andelen er $\frac{90}{360}$.
- [ ] 25 svar
  25 er andelen i prosent. Gang andelen 0,25 med 200 svar.

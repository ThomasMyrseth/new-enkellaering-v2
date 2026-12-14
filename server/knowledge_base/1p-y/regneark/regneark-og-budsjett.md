---
tittel: Regneark og budsjett
rekkefølge: 1
---
I et regneark skriver du tall i celler og lar formler regne ut resten. Når du endrer ett tall, oppdateres hele budsjettet, og du ser straks hvordan endringen påvirker resultatet.

## Regler
- **Formel med cellereferanser** (antall i B2, pris i C2): $$\text{=B2*C2}$$

  En formel i et regneark starter alltid med likhetstegn. Uten det tror regnearket at du skriver tekst. Stjerne betyr ganging. B2 og C2 er cellereferanser. Formelen henter tallene som står i de cellene. Endrer du et av tallene, regnes svaret ut på nytt.

  Eksempel: En butikk selger 8 lamper til 149 kroner. Antallet står i B2 og prisen i C2. I D2 skriver du `=B2*C2`, og cellen viser 1192. Selger butikken 10 lamper, skriver du 10 i B2, og D2 viser straks 1490.

  Vanlig feil: å glemme likhetstegnet, eller å bruke x i stedet for stjerne for ganging.
- **Sum av et område**: $$\text{=SUMMER(D2:D8)}$$

  SUMMER legger sammen alle tallene i et område. Kolon betyr «fra og med, til og med». D2:D8 er altså cellene D2, D3, D4, D5, D6, D7 og D8. Du slipper å skrive `=D2+D3+D4+…` for hånd.

  Eksempel: Utgiftene til mat en uke står i D2 til D8: 120, 85, 0, 230, 95, 310 og 60 kroner. `=SUMMER(D2:D8)` gir 900 kroner.

  Vanlig feil: å ta med overskriften eller summecellen i området, eller å stoppe én rad for tidlig. Sjekk at området dekker akkurat de tallene du vil summere.
- **Absolutt referanse** (låser cellen når formelen kopieres): $$\text{=D2*\$F\$1}$$

  Når du kopierer en formel nedover, flytter vanlige cellereferanser seg med. D2 blir D3, D4 og så videre. Det er ofte det du vil. Men noen ganger skal alle radene bruke den samme cellen, for eksempel en sats. Dollartegnene i \$F\$1 låser kolonnen og raden, så referansen ikke flytter seg.

  Eksempel: Mva-satsen 25 % står i F1, og prisene uten mva står i D2 til D6. I E2 skriver du `=D2*$F$1` og kopierer ned. E3 får formelen `=D3*$F$1`, og alle radene bruker F1.

  Vanlig feil: å skrive `=D2*F1` uten dollartegn. Da blir E3 til `=D3*F2`, og F2 er tom, så svaret blir 0. I Excel på Windows kan du trykke F4 for å sette inn dollartegnene.
- **Budsjett**: $$\text{overskudd} = \text{inntekter} - \text{utgifter}$$

  Et budsjett viser hva du regner med å få inn og bruke i en periode, for eksempel en måned. Du trekker utgiftene fra inntektene. Er svaret positivt, har du et overskudd. Er det negativt, har du et underskudd, og da må du kutte utgifter eller øke inntektene.

  Eksempel: En lærling har 15 200 kroner i inntekt og 13 900 kroner i utgifter en måned.

  $$\text{overskudd} = 15\,200 - 13\,900 = 1300$$

  Lærlingen har 1300 kroner i overskudd, som kan spares.

  I regnearket summerer du utgiftene med SUMMER, og trekker summen fra cellen med inntekten.

## Nøkkelpunkter
- Skriv aldri tall rett inn i en formel hvis tallet står i en celle. Bruk cellereferansen, så kan tallet endres senere.

  Hele poenget med regneark er at alt oppdateres når ett tall endres. Det virker bare hvis formlene henter tallene fra cellene. Skriver du tallet rett inn i formelen, må du finne og endre alle formlene for hånd hvis tallet endres. Det er lett å glemme én.

  Eksempel: Husleien på 5500 kroner står i en celle, og overskuddet regnes ut med cellereferanser. Øker husleien med 10 %, skriver du 6050 i husleiecellen. Overskuddet endrer seg da av seg selv fra 2350 til 1800 kroner.

  Vanlig feil: å skrive `=5500+3000+350` i stedet for å summere cellene. Da endres ikke summen når du endrer en utgift.
- Bruk absolutt referanse (dollartegn) for en celle alle radene skal bruke, for eksempel mva-satsen.

  Står en sats eller pris i én celle og skal brukes i mange rader, må referansen låses. Ellers flytter den seg når du kopierer formelen.

  Slik gjør du det:
  - Skriv satsen i en egen celle, for eksempel timeprisen 520 i F1.
  - Skriv formelen i første rad, for eksempel `=B2*$F$1` i C2.
  - Kopier formelen nedover.
  - Klikk på en celle lenger ned og sjekk at formelen fortsatt bruker \$F\$1.

  Endres timeprisen til 540 kroner, endrer du bare F1. Alle radene regnes ut på nytt.

  Vanlig feil: å sette dollartegn på feil celle, for eksempel \$B\$2. Da bruker alle radene samme antall timer.
- Et budsjett er en plan. Et regnskap viser hva som faktisk skjedde. Sammenlign dem.

  Budsjettet lager du før perioden. Det er en plan for hva du tror du får inn og bruker. Regnskapet fører du underveis eller etterpå. Det viser hva som faktisk skjedde. Ved å sammenligne ser du hvor planen holdt, og hvor du brukte mer eller mindre enn planlagt. Forskjellen kalles avvik.

  Slik gjør du det:
  - Sett budsjett og regnskap i hver sin kolonne, med samme poster.
  - Regn ut avviket for hver post: regnskap minus budsjett.
  - Se på de største avvikene, og juster neste budsjett.

  Eksempel: Budsjettet for mat er 3000 kroner, men regnskapet viser 3450 kroner. Avviket er 450 kroner over budsjett.
- Vis formlene i besvarelsen, for eksempel med et skjermbilde der formlene er synlige.

  Sensor skal se at du har brukt formler og ikke bare skrevet inn tall. Et regneark viser vanligvis bare svarene. Du må derfor vise formlene på en annen måte.

  Slik gjør du det:
  - Ta et skjermbilde av regnearket med tallene.
  - Slå på visning av formler, for eksempel «Vis formler» under Formler-fanen i Excel.
  - Ta et nytt skjermbilde der formlene er synlige.

  Eksempel: Skjermbildet viser at D2 inneholder `=B2*C2` og D9 inneholder `=SUMMER(D2:D8)`. Da ser sensor hvordan du har regnet.

  Vanlig feil: å lime inn bare tallene. Da kan ikke sensor se metoden, og du kan miste poeng.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Formel for kostnad
- nivå: lett

#### a)
I et regneark står antall timer i celle B2 og timeprisen i celle C2. B2 inneholder 120 og C2 inneholder 250. Hvilken formel skriver du i D2 for å finne kostnaden, og hva blir svaret?

##### Hint
Kostnaden er antall timer ganget med timeprisen.

##### Løsning
Formelen er `=B2*C2`.
$$120 \cdot 250 = 30\,000$$
D2 viser 30 000.

### oving-2: Lærlingbudsjett
- nivå: middels

#### a)
En lærling har 14 500 kroner i månedlig inntekt. Utgiftene er husleie 5500 kr, mat 3000 kr, mobil 350 kr, transport 800 kr, klær 1000 kr og fritid 1500 kr. Hvor stort er overskuddet?

##### Hint
Bruk SUMMER på utgiftene, og trekk summen fra inntekten.

##### Løsning
$$5500 + 3000 + 350 + 800 + 1000 + 1500 = 12\,150$$
$$14\,500 - 12\,150 = 2350$$
Overskuddet er 2350 kroner.

#### b)
Husleien øker med 10 %. Hva blir overskuddet nå?

##### Hint
Ny husleie er $5500 \cdot 1{,}10$. Bare én celle endres.

##### Løsning
$$5500 \cdot 1{,}10 = 6050$$
Utgiftene øker med 550 kroner, så overskuddet blir $2350 - 550 = 1800$ kroner.

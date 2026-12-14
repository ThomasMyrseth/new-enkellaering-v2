---
tittel: Integralet i praksis
rekkefølge: 3
---
Når en funksjon beskriver en endringsrate (grensekostnad, vekstfart, fart), forteller integralet hvor mye størrelsen endrer seg samlet over et intervall.

## Regler
- **Samlet endring**: $$\int_a^b K'(x)\,dx = K(b) - K(a)$$

  Integralet av en endringsrate gir den samlede endringen. Her er $K'(x)$ grensekostnaden, altså hvor mye kostnaden øker per ekstra enhet. Integralet fra $a$ til $b$ er hvor mye kostnaden øker når produksjonen går fra $a$ til $b$ enheter.

  Hvorfor: $K$ er en antiderivert til $K'$. Analysens fundamentalteorem gir da $K(b) - K(a)$ direkte. Du trenger ikke å kjenne de faste kostnadene, fordi de forsvinner i differansen.

  Eksempel: grensekostnaden er $K'(x) = 0{,}5x + 30$ kroner per enhet. Fra 40 til 60 enheter er økningen

  $$\int_{40}^{60} \left(0{,}5x + 30\right)dx = \Big[0{,}25x^2 + 30x\Big]_{40}^{60} = 2700 - 1600 = 1100$$

  Kostnaden øker med $1100$ kroner.

  Vanlig feil: å tro at integralet er den totale kostnaden $K(b)$. Det er bare økningen. For å finne $K(b)$ må du også kjenne $K(a)$.
- **Fra vekstfart til endring**: når $v(t)$ er vekstfarten, er den samlede økningen fra $t = a$ til $t = b$ $$\int_a^b v(t)\,dt$$

  $v(t)$ forteller hvor fort en størrelse endrer seg per tidsenhet. Integralet legger sammen alle de små endringene $v(t) \cdot \Delta t$ fra $t = a$ til $t = b$. Svaret er den samlede økningen i perioden.

  Det er samme idé som «fart ganger tid er strekning». Når farten varierer, erstatter integralet denne multiplikasjonen.

  Bruk regelen når oppgaven gir vekstfarten og spør hvor mye noe har økt, solgt, rent inn eller vokst i en periode.

  Eksempel: en app lastes ned $v(t) = 200e^{-0{,}1t}$ ganger per dag, der $t$ er antall dager etter lansering. Den første uka blir det

  $$\int_0^7 200e^{-0{,}1t}\,dt = \Big[-2000e^{-0{,}1t}\Big]_0^7 = 2000\left(1 - e^{-0{,}7}\right) \approx 1007$$

  nedlastinger.

  Vanlig feil: å regne $v(7) \cdot 7$. Det forutsetter at vekstfarten er konstant, og det er den ikke her.

## Nøkkelpunkter
- Integralet av en grensekostnad $K'(x)$ fra $a$ til $b$ er hvor mye kostnaden øker når produksjonen øker fra $a$ til $b$ enheter.

  Grensekostnaden $K'(x)$ er omtrent hva én ekstra enhet koster ved produksjonen $x$. Integralet summerer kostnaden for alle enhetene fra $a$ til $b$. Derfor er det økningen i kostnad når produksjonen øker fra $a$ til $b$ enheter.

  Slik tolker du svaret: «Kostnaden øker med [svar] kroner når produksjonen øker fra $a$ til $b$ enheter.» Er produksjonen oppgitt per uke eller per dag, tar du det med.

  Eksempel: $K'(x) = 0{,}1x + 50$ kroner per enhet. Da er

  $$\int_0^{30} \left(0{,}1x + 50\right)dx = \Big[0{,}05x^2 + 50x\Big]_0^{30} = 45 + 1500 = 1545$$

  Det koster $1545$ kroner mer å produsere 30 enheter enn å produsere ingen. Det er de variable kostnadene for de 30 første enhetene. De faste kostnadene er ikke med.

  Vanlig feil: å skrive at kostnaden er $1545$ kroner. Integralet sier hvor mye kostnaden øker, ikke hvor stor den er.
- Ta med enheter i tolkningen: kroner, antall, meter.

  Enheten til et integral er enheten til integranden ganget med enheten til variabelen. «Per» forsvinner, fordi du ganger med tiden eller antallet.

  Eksempler:

  - Kroner per enhet ganger enheter gir kroner.
  - Individer per år ganger år gir individer.
  - Meter per sekund ganger sekunder gir meter.

  Eksempel: en bedrift slipper ut $v(t) = 50 - 2t$ tonn CO₂ per år, der $t$ er antall år fra nå. Da er

  $$\int_0^{10} \left(50 - 2t\right)dt = \Big[50t - t^2\Big]_0^{10} = 500 - 100 = 400$$

  Tolkningen er: «Bedriften slipper ut 400 tonn CO₂ til sammen de neste 10 årene.»

  Vanlig feil: å skrive «400 tonn per år». Det ville vært en endringsrate. Integralet er en samlet mengde over hele perioden.
- På del 2 kan du regne ut integralet med CAS, men tolkningen må du skrive selv.

  CAS kan regne ut bestemte integraler raskt og sikkert. Men CAS kan ikke tolke svaret. Det må du gjøre med ord fra oppgaven.

  Slik gjør du det:

  1. Definer funksjonen i CAS.
  2. Bruk integralkommandoen med nedre og øvre grense.
  3. Vis CAS-linja i besvarelsen.
  4. Skriv en setning med tall, enhet og intervall.

  Eksempel: det renner $v(t) = 120 - 4t$ liter vann per minutt inn i en tank. CAS gir

  $$\int_0^{10} \left(120 - 4t\right)dt = 1000$$

  Tolkning: «Det renner 1000 liter inn i tanken de første 10 minuttene.» Du kan sjekke for hånd: $\Big[120t - 2t^2\Big]_0^{10} = 1200 - 200 = 1000$.

  Vanlig feil: å bare skrive tallet fra CAS. Spør oppgaven om en tolkning, mangler da halve svaret.

## Eksamensoppgaver
### eksamen-3: Tolk integralet av grensekostnaden
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 1c
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
En bedrift har grensekostnaden $K'(x) = 0{,}8x + 40$ kroner per enhet når den produserer $x$ enheter per uke. Bestem $$\int_{10}^{20} K'(x)\,dx$$

##### Hint
Finn en antiderivert til $K'(x)$, eller bruk CAS.

##### Løsning
$$\int_{10}^{20} \left(0{,}8x + 40\right)dx = \Big[0{,}4x^2 + 40x\Big]_{10}^{20} = (160 + 800) - (40 + 400) = 520$$

#### b)
Gi en praktisk tolkning av svaret.

##### Hint
Integralet av $K'$ er $K(20) - K(10)$.

##### Løsning
Kostnaden øker med 520 kroner per uke når produksjonen øker fra 10 til 20 enheter per uke.

## Øvingsoppgaver
### oving-5: Samlet vekst i en bestand
- nivå: middels

#### a)
En bestand vokser med farten $v(t) = 30e^{0{,}1t}$ individer per år, der $t$ er antall år. Hvor mye vokser bestanden de første 10 årene?

##### Hint
Den samlede økningen er $\int_0^{10} v(t)\,dt$. Bruk regelen for $\int e^{kx}\,dx$.

##### Løsning
$$\int_0^{10} 30e^{0{,}1t}\,dt = \Big[300e^{0{,}1t}\Big]_0^{10} = 300e - 300 = 300(e - 1) \approx 515$$
Bestanden vokser med omtrent 515 individer de første 10 årene.

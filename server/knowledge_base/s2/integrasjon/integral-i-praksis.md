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
- regel: samlet-endring

#### a)
En bedrift har grensekostnaden $K'(x) = 0{,}8x + 40$ kroner per enhet når den produserer $x$ enheter per uke. Bestem $$\int_{10}^{20} K'(x)\,dx$$

##### Hint
Finn en antiderivert til $K'(x)$, eller bruk CAS.

##### Løsning
$$\int_{10}^{20} \left(0{,}8x + 40\right)dx = \Big[0{,}4x^2 + 40x\Big]_{10}^{20} = (160 + 800) - (40 + 400) = 520$$

##### Svar
tall: 520

#### b)
Gi en praktisk tolkning av svaret.

##### Hint
Integralet av $K'$ er $K(20) - K(10)$.

##### Løsning
Kostnaden øker med 520 kroner per uke når produksjonen øker fra 10 til 20 enheter per uke.

## Øvingsoppgaver
### oving-5: Samlet vekst i en bestand
- nivå: middels
- regel: fra-vekstfart-til-endring

#### a)
En bestand vokser med farten $v(t) = 30e^{0{,}1t}$ individer per år, der $t$ er antall år. Hvor mye vokser bestanden de første 10 årene?

##### Hint
Den samlede økningen er $\int_0^{10} v(t)\,dt$. Bruk regelen for $\int e^{kx}\,dx$.

##### Løsning
$$\int_0^{10} 30e^{0{,}1t}\,dt = \Big[300e^{0{,}1t}\Big]_0^{10} = 300e - 300 = 300(e - 1) \approx 515$$
Bestanden vokser med omtrent 515 individer de første 10 årene.

##### Svar
uttrykk: 300(e - 1)

## Flervalg
### flervalg-1
- regel: samlet-endring

Grensekostnaden er $K'(x) = 0{,}2x + 10$ kroner per enhet. Hvor mye øker kostnaden når produksjonen øker fra 10 til 20 enheter?

- [x] $130$ kroner
  Riktig. $\Big[0{,}1x^2 + 10x\Big]_{10}^{20} = 240 - 110 = 130$.
- [ ] $240$ kroner
  Du har bare satt inn den øvre grensen. Økningen er $K(20) - K(10)$, så du må trekke fra verdien i $x = 10$.
- [ ] $2$ kroner
  Du har satt grensene inn i $K'(x)$. Det er grensekostnaden som har endret seg. Kostnadsøkningen er integralet av $K'$.
- [ ] $140$ kroner
  Du har regnet $K'(20) \cdot 10$, som om grensekostnaden var konstant. Den øker med $x$, så du må integrere.

### flervalg-2
- regel: samlet-endring

En bedrift har grensekostnaden $K'(x)$ kroner per enhet, og $\int_{10}^{20} K'(x)\,dx = 520$. Hva betyr det?

- [x] Kostnaden øker med 520 kroner når produksjonen øker fra 10 til 20 enheter.
  Riktig. Integralet er $K(20) - K(10)$, altså økningen i kostnad.
- [ ] Kostnaden ved 20 enheter er 520 kroner.
  Integralet er bare økningen fra 10 til 20 enheter. For å finne $K(20)$ må du også kjenne $K(10)$.
- [ ] Kostnaden øker med 520 kroner per enhet.
  Integralet er en samlet endring i kroner. «Per enhet» forsvinner når du ganger med antall enheter.
- [ ] Hver enhet fra 10 til 20 koster 520 kroner.
  520 kroner er kostnaden for alle de 10 enhetene til sammen, ikke for hver enkelt.

### flervalg-3
- regel: fra-vekstfart-til-endring

Det renner $v(t) = 60 - 3t$ liter vann per minutt inn i en tank. Hvor mye renner inn de første 10 minuttene?

- [x] $450$ liter
  Riktig. $\int_0^{10} (60 - 3t)\,dt = \Big[60t - 1{,}5t^2\Big]_0^{10} = 600 - 150 = 450$.
- [ ] $300$ liter
  Du har regnet $v(10) \cdot 10$. Det forutsetter at farten var $30$ liter per minutt hele tiden, men den sank fra $60$.
- [ ] $30$ liter
  $v(10) = 30$ er hvor fort vannet renner etter 10 minutter, i liter per minutt. Mengden finner du med integralet.
- [ ] $600$ liter
  Du har regnet $v(0) \cdot 10$, som om farten holdt seg på $60$. Leddet $-3t$ må også integreres.

### flervalg-4
- regel: fra-vekstfart-til-endring

En bestand vokser med farten $v(t)$ individer per år, der $t$ er antall år. Hvilken enhet har $\int_0^5 v(t)\,dt$?

- [x] Individer
  Riktig. Individer per år ganger år gir individer. Integralet er den samlede økningen i bestanden.
- [ ] Individer per år
  Det er enheten til $v(t)$. Når du integrerer, ganger du med tiden, så «per år» forsvinner.
- [ ] Individer per år i andre
  Integrasjon ganger med enheten til $t$. Den deler ikke på den.
- [ ] År
  Integralet måler hvor mye bestanden har vokst, ikke hvor lang tid det tok.

### flervalg-5
- regel: fra-vekstfart-til-endring

En app lastes ned $v(t) = 100e^{-0{,}5t}$ ganger per dag, der $t$ er antall dager etter lansering. Omtrent hvor mange nedlastinger blir det de to første dagene?

- [x] Omtrent $126$
  Riktig. $\int_0^2 100e^{-0{,}5t}\,dt = \Big[-200e^{-0{,}5t}\Big]_0^2 = 200\left(1 - e^{-1}\right) \approx 126$.
- [ ] Omtrent $74$
  Du har regnet $v(2) \cdot 2$. Det forutsetter at farten er konstant, men den synker hele tiden.
- [ ] Omtrent $-126$
  Du har mistet minustegnet i den antideriverte. $\int e^{-0{,}5t}\,dt = -2e^{-0{,}5t}$, og da blir svaret positivt.
- [ ] Omtrent $32$
  Du har ganget med $k = -0{,}5$ i stedet for å dele. Den antideriverte er $\frac{100}{-0{,}5}e^{-0{,}5t} = -200e^{-0{,}5t}$.

### flervalg-6
- regel: fra-vekstfart-til-endring

En bestand er på 500 individer ved $t = 0$ og vokser med farten $v(t) = 30e^{0{,}1t}$ individer per år. Omtrent hvor stor er bestanden etter 10 år?

- [x] Omtrent $1015$ individer
  Riktig. Økningen er $\int_0^{10} 30e^{0{,}1t}\,dt = 300(e - 1) \approx 515$. Bestanden blir $500 + 515 = 1015$.
- [ ] Omtrent $515$ individer
  Det er bare økningen. Du må legge til de 500 individene bestanden startet med.
- [ ] Omtrent $1316$ individer
  Du har regnet $500 + v(10) \cdot 10$, som om farten var $v(10)$ hele perioden. Farten var lavere før, så du må integrere.
- [ ] Omtrent $582$ individer
  Du har lagt $v(10) \approx 82$ til startverdien. $v(10)$ er vekstfarten i ett øyeblikk, ikke økningen over 10 år.

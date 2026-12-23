---
tittel: Tolke modeller med derivasjon
rekkefølge: 2
---
Når vi har en modell, forteller funksjonsverdien hvor stor størrelsen er, og den deriverte hvor fort den endrer seg. Gjennomsnittlig vekstfart sammenligner perioder.

## Regler
- **Momentan vekstfart**: $$f'(t) \text{ har enheten «enhet for } f \text{ per enhet for } t\text{»}$$

  Den deriverte er en grense for $\frac{\Delta f}{\Delta t}$, altså en endring i $f$ delt på en endring i $t$. Derfor har den enheten til $f$ delt på enheten til $t$. Er $f$ målt i millioner kroner og $t$ i år, er $f'(t)$ målt i millioner kroner per år.

  Fremgangsmåte: finn enheten til funksjonsverdien og enheten til variabelen. Sett «per» mellom dem.

  Eksempel: Verdien av en bedrift er $V(t) = 40 + 3t^2$ millioner kroner, der $t$ er år etter oppstart. Da er $V'(t) = 6t$ og $V'(5) = 30$. Enheten er millioner kroner per år:

  «Etter 5 år øker verdien med omtrent 30 millioner kroner per år.»

  Andre eksempler: er $K(x)$ i kroner og $x$ i enheter, er $K'(x)$ i kroner per enhet. Er massen i gram og diameteren i cm, er den deriverte i gram per cm.

  Vanlig feil: å bruke bare enheten til $f$ og skrive «30 millioner kroner». Da ser det ut som en verdi, ikke en endring.
- **Deriverte av eksponentiell modell**: $$\left(a \cdot b^t\right)' = a \cdot b^t \cdot \ln b$$

  For å derivere $b^t$ skriver vi $b = e^{\ln b}$. Da er $b^t = e^{t \cdot \ln b}$. Kjerneregelen med kjernen $t \cdot \ln b$ gir

  $$\left(b^t\right)' = e^{t \cdot \ln b} \cdot \ln b = b^t \cdot \ln b$$

  Tallet $a$ foran blir stående. Er $b > 1$, er $\ln b$ positiv, og modellen vokser. Er $0 < b < 1$, er $\ln b$ negativ, og den deriverte blir negativ.

  Eksempel: Et beløp vokser etter modellen $P(t) = 8000 \cdot 1{,}04^t$ kroner, der $t$ er år. Da er

  $$P'(10) = 8000 \cdot 1{,}04^{10} \cdot \ln 1{,}04 \approx 464$$

  Etter 10 år vokser beløpet med omtrent 464 kr per år.

  Vanlig feil: å bruke potensregelen og skrive $\left(b^t\right)' = t \cdot b^{t - 1}$. Potensregelen gjelder når variabelen står i grunntallet. Her står $t$ i eksponenten.
- **Deriverte av potensmodell**: $$\left(a \cdot x^b\right)' = a \cdot b \cdot x^{b - 1}$$

  Potensmodellen deriveres med potensregelen. Eksponenten $b$ kommer ned som en faktor, og den nye eksponenten blir $b - 1$. Tallet $a$ foran blir stående. Regelen gjelder også når $b$ er et desimaltall.

  Eksempel: Antall solgte enheter er $S(x) = 50 \cdot x^{0{,}5}$, der $x$ er reklamebudsjettet i 1000 kr. Da er

  $$S'(x) = 50 \cdot 0{,}5 \cdot x^{-0{,}5} = \frac{25}{\sqrt{x}}$$

  $S'(16) = \frac{25}{4} = 6{,}25$. Med et budsjett på 16 000 kr gir 1000 kr mer i reklame omtrent 6,25 flere solgte enheter.

  Siden $S'(x)$ blir mindre når $x$ øker, gir hver ekstra krone mindre og mindre effekt.

  Vanlig feil: å trekke fra 1 på feil sted. $x^{0{,}5}$ blir $x^{-0{,}5}$, ikke $x^{1{,}5}$. En annen feil er å bruke regelen for eksponentielle modeller. Her står variabelen i grunntallet, så det er potensregelen som gjelder.
- **Dobling i en potensmodell**: $$f(2x) = 2^b \cdot f(x)$$

  Når $x$ dobles i en potensmodell, ganges funksjonsverdien alltid med $2^b$. Det ser du med potensreglene:

  $$f(2x) = a \cdot (2x)^b = a \cdot 2^b \cdot x^b = 2^b \cdot f(x)$$

  Faktoren avhenger bare av $b$, ikke av $a$ eller av hvor stor $x$ er.

  Eksempel: I modellen $S(x) = 50 \cdot x^{0{,}5}$ er $b = 0{,}5$. Dobler du reklamebudsjettet, ganges salget med $2^{0{,}5} \approx 1{,}41$. Salget øker altså med omtrent 41 %.

  Bruk regelen når oppgaven spør «hvor mange ganger større» eller «hvor mange prosent mer» noe blir når $x$ dobles. For prosent regner du $\left(2^b - 1\right) \cdot 100$.

  Vanlig feil: å tro at $f$ dobles når $x$ dobles. Det gjelder bare når $b = 1$. En annen feil er å svare $2b$ i stedet for $2^b$.

## Nøkkelpunkter
- Svar i to deler: tallet med enhet, og hva det betyr i situasjonen. «$V'(20) \approx 572$: i 2020 økte verdien med omtrent 572 milliarder kroner per år.»

  Et tall alene sier lite. Leseren må vite hva tallet måler, i hvilken enhet, og når. Derfor har et godt svar to deler: tallet med riktig enhet, og en setning som forklarer hva det betyr i situasjonen.

  Fremgangsmåte:

  1. Regn ut verdien og avrund fornuftig.
  2. Skriv enheten. For den deriverte er det «per» en enhet av variabelen.
  3. Skriv en setning med tidspunkt, størrelse og endring.

  Eksempel: $P(t) = 8000 \cdot 1{,}04^t$ kroner. $P(10) \approx 11\,842$ og $P'(10) \approx 464$. Svar: «Etter 10 år er beløpet omtrent 11 842 kr, og det vokser da med omtrent 464 kr per år.»

  Vanlig feil: å skrive bare $P'(10) = 464$ uten enhet eller tolkning. Oppgaven spør etter en praktisk tolkning, og den må stå med ord.
- I en eksponentiell modell er vekstfarten proporsjonal med verdien. Derfor vokser den absolutte økningen selv om prosenten er fast.

  I en eksponentiell modell er den deriverte lik funksjonsverdien ganget med et fast tall:

  $$f'(t) = a \cdot b^t \cdot \ln b = f(t) \cdot \ln b$$

  Vekstfarten er altså proporsjonal med verdien. Blir verdien dobbelt så stor, blir også økningen per år dobbelt så stor. Prosenten er den samme hele tiden, men den regnes av et stadig større tall.

  Eksempel: $V(t) = 1000 \cdot 1{,}1^t$. I starten er $V'(0) = 1000 \cdot \ln 1{,}1 \approx 95$ per år. Etter 10 år er $V(10) \approx 2594$ og $V'(10) \approx 247$ per år. Prosenten er fortsatt 10, men økningen er mer enn dobbelt så stor.

  Dette er forskjellen fra en lineær modell. Der er økningen den samme hvert år.

  Vanlig feil: å tro at fast prosent gir fast økning hvert år. Det er bare den relative økningen som er fast.
- En modell bygd på data fra et begrenset tidsrom kan ikke brukes langt utenfor det uten en vurdering. Sjekk om svaret er realistisk.

  En modell er laget for å passe dataene i et bestemt tidsrom. Utenfor tidsrommet vet vi ikke om utviklingen fortsetter på samme måte. Særlig eksponentielle modeller vokser raskt, og de gir fort urimelige svar.

  Fremgangsmåte: regn ut det oppgaven spør om. Sammenlign med en realistisk grense, som folketallet, størrelsen på markedet eller hva som er fysisk mulig. Skriv en kort vurdering.

  Eksempel: Et nytt produkt har solgt etter modellen $S(t) = 500 \cdot 1{,}5^t$ enheter per måned de første 6 månedene. Etter 24 måneder gir modellen

  $$S(24) = 500 \cdot 1{,}5^{24} \approx 8{,}4 \text{ millioner}$$

  enheter per måned. For en liten bedrift er det urealistisk. Veksten må avta når markedet blir mettet.

  Vanlig feil: å gi tallet uten kommentar. Et svar som er urimelig, skal du si fra om, og helst forklare hvorfor modellen svikter.
- Bruk CAS til å derivere og regne ut, men skriv tolkningen selv.

  CAS gjør derivasjonen og utregningen raskt og uten regnefeil. Men CAS vet ikke hva tallene betyr. Tolkningen er den delen av svaret som viser at du forstår situasjonen, og den må du skrive selv.

  Fremgangsmåte:

  1. Definer funksjonen i CAS.
  2. Regn ut den deriverte i punktet oppgaven spør om.
  3. Skriv svaret avrundet, med enhet.
  4. Skriv tolkningen med ord. Bruk «øker» eller «synker» ut fra fortegnet.

  Eksempel: Antall abonnenter er $B(t) = 2000 \cdot 0{,}9^t$, der $t$ er år. CAS gir $B'(3) \approx -153{,}6$. Tolkning: «Etter 3 år synker antallet abonnenter med omtrent 154 per år.»

  Vanlig feil: å skrive «øker med $-154$». Et negativt fortegn betyr at størrelsen synker. Skriv det med ord.

## Eksamensoppgaver
### eksamen-2: Verdien av et investeringsfond
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING
- regel: deriverte-av-eksponentiell-modell, momentan-vekstfart

#### a)
Verdien av et fond i milliarder kroner $t$ år etter 2000 er modellert ved $V(t) = 250 \cdot 1{,}15^t$. Bestem $V(20)$ og $V'(20)$, og gi en praktisk tolkning av svarene.

##### Hint
$V'(t) = 250 \cdot 1{,}15^t \cdot \ln 1{,}15$.

##### Løsning
$$V(20) \approx 4092, \qquad V'(20) = V(20) \cdot \ln 1{,}15 \approx 572$$
I 2020 var fondet verdt omtrent 4092 milliarder kroner, og verdien økte da med omtrent 572 milliarder kroner per år.

##### Svar
[V(20)] tall: 4092 ± 1
[V′(20)] tall: 572 ± 1

#### b)
Sammenlign den gjennomsnittlige vekstfarten i intervallene $[0, 10]$ og $[15, 25]$.

##### Hint
Regn ut $\frac{V(10) - V(0)}{10}$ og $\frac{V(25) - V(15)}{10}$.

##### Løsning
$$\frac{V(10) - V(0)}{10} \approx 76{,}1, \qquad \frac{V(25) - V(15)}{10} \approx 619{,}5$$
I 2000–2010 økte verdien med omtrent 76 milliarder kroner per år i gjennomsnitt, mens den i 2015–2025 økte med omtrent 620 milliarder per år. Med fast prosentvis vekst blir den årlige økningen i kroner større og større.

##### Svar
[Fra t = 0 til t = 10] tall: 76,1 ± 0,1
[Fra t = 15 til t = 25] tall: 619,5 ± 0,1

### eksamen-3: Potensmodell for appelsiner
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: deriverte-av-potensmodell, dobling-i-en-potensmodell, momentan-vekstfart

#### a)
Tabellen viser diameter og masse for noen appelsiner.

| Diameter (cm) | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| Masse (g) | 105 | 168 | 250 | 355 | 488 |

Lag en modell på formen $m(x) = a \cdot x^b$ for massen som funksjon av diameteren $x$.

##### Hint
Bruk potensregresjon i regnearket.

##### Løsning
Potensregresjon gir
$$m(x) \approx 0{,}486 \cdot x^{3{,}00}$$
Det er rimelig: massen er proporsjonal med volumet, og volumet av en kule er proporsjonalt med diameteren i tredje.

##### Svar
[a] tall: 0,486 ± 0,005
[b] tall: 3,00 ± 0,05

#### b)
Bestem $m'(8)$, og gi en praktisk tolkning.

##### Hint
Deriver med potensregelen, eller bruk CAS.

##### Løsning
$$m'(x) = 0{,}486 \cdot 3{,}00 \cdot x^{2{,}00}, \qquad m'(8) \approx 94$$
Når diameteren er 8 cm, øker massen med omtrent 94 gram per centimeter økning i diameter.

##### Svar
tall: 94 ± 1

#### c)
Hvor mange ganger større blir massen når diameteren dobles, ifølge modellen?

##### Hint
$m(2x) = 2^b \cdot m(x)$.

##### Løsning
$2^{3{,}00} \approx 8$. Massen blir omtrent 8 ganger så stor.

##### Svar
tall: 8 ± 0,1

## Øvingsoppgaver
### oving-3: Vekstfart og gyldighet i en smittemodell
- nivå: vanskelig
- regel: deriverte-av-eksponentiell-modell, momentan-vekstfart

#### a)
I starten av et utbrudd er antall smittede $S(t) = 20 \cdot 1{,}3^t$ etter $t$ dager. Bestem $S'(5)$, og gi en tolkning.

##### Hint
$S'(t) = 20 \cdot 1{,}3^t \cdot \ln 1{,}3$.

##### Løsning
$$S'(5) = 20 \cdot 1{,}3^5 \cdot \ln 1{,}3 \approx 19{,}5$$
Etter 5 dager øker antallet smittede med omtrent 20 per dag.

##### Svar
tall: 19,5 ± 0,1

#### b)
Vurder om modellen kan brukes for $t = 60$.

##### Hint
Regn ut $S(60)$ og sammenlign med folketallet i Norge.

##### Løsning
$S(60) \approx 1{,}4 \cdot 10^8$, som er langt mer enn Norges befolkning på omtrent 5,6 millioner. Modellen kan ikke gjelde så lenge. Veksten må avta når mange allerede er smittet eller tiltak settes inn.

## Flervalg
### flervalg-1
- regel: momentan-vekstfart

Verdien av et fond er $V(t)$ milliarder kroner $t$ år etter 2000, og $V'(20) \approx 572$. Hva er en riktig tolkning?

- [x] I 2020 økte verdien med omtrent 572 milliarder kroner per år.
  Riktig. $V'$ har enheten milliarder kroner per år, og den sier hvor fort verdien endret seg i 2020.
- [ ] I 2020 var fondet verdt omtrent 572 milliarder kroner.
  Det er en verdi, $V(20)$. $V'(20)$ er en endring, med enheten milliarder kroner per år.
- [ ] I 2020 økte verdien med omtrent 572 % per år.
  $V'$ har samme enhet som $V$ per år, ikke prosent.
- [ ] Fra 2000 til 2020 økte verdien med omtrent 572 milliarder kroner.
  Det er en total endring over et intervall. $V'(20)$ gjelder ett tidspunkt.

### flervalg-2
- regel: deriverte-av-eksponentiell-modell

Deriver $f(t) = 200 \cdot 1{,}05^t$.

- [x] $f'(t) = 200 \cdot 1{,}05^t \cdot \ln 1{,}05$
  Riktig. $\left(a \cdot b^t\right)' = a \cdot b^t \cdot \ln b$.
- [ ] $f'(t) = 200t \cdot 1{,}05^{t - 1}$
  Du har brukt potensregelen. Her står $t$ i eksponenten, så du må bruke regelen for $b^t$.
- [ ] $f'(t) = 200 \cdot 1{,}05^t$
  Du har glemt faktoren $\ln 1{,}05$. Bare $e^t$ er sin egen deriverte.
- [ ] $f'(t) = 200 \cdot 1{,}05^t \cdot 0{,}05$
  Faktoren er $\ln 1{,}05 \approx 0{,}0488$, ikke vekstraten 0,05. Tallene ligger nær hverandre, men er ikke like.

### flervalg-3
- regel: deriverte-av-potensmodell

Deriver $f(x) = 4x^{0{,}5}$.

- [x] $f'(x) = 2x^{-0{,}5}$
  Riktig. $4 \cdot 0{,}5 \cdot x^{0{,}5 - 1} = 2x^{-0{,}5}$.
- [ ] $f'(x) = 2x^{1{,}5}$
  Du har lagt til 1 i eksponenten. Ved derivasjon trekker du fra 1: $0{,}5 - 1 = -0{,}5$.
- [ ] $f'(x) = 4 \cdot 0{,}5^x \cdot \ln 0{,}5$
  Du har brukt regelen for eksponentielle modeller. Her står variabelen i grunntallet, så potensregelen gjelder.
- [ ] $f'(x) = 4x^{-0{,}5}$
  Du har glemt å gange med eksponenten $b = 0{,}5$.

### flervalg-4
- regel: dobling-i-en-potensmodell

Massen er $m(x) = a \cdot x^3$. Hvor mange ganger større blir massen når $x$ dobles?

- [x] 8 ganger
  Riktig. $m(2x) = a \cdot (2x)^3 = 2^3 \cdot a \cdot x^3 = 8 \cdot m(x)$.
- [ ] 2 ganger
  $m$ dobles bare når $b = 1$. Her er $b = 3$, så faktoren er $2^3$.
- [ ] 6 ganger
  Du har regnet $2b = 2 \cdot 3$. Faktoren er $2^b = 2^3$.
- [ ] 9 ganger
  Du har regnet $3^2$. Det er $x$ som dobles, så faktoren er $2^3$.

### flervalg-5
- regel: dobling-i-en-potensmodell

$f(x) = a \cdot x^{0{,}5}$. Hvor mange ganger større blir $f$ når $x$ dobles?

- [x] $\sqrt{2} \approx 1{,}41$ ganger
  Riktig. $f(2x) = 2^{0{,}5} \cdot f(x)$, og $2^{0{,}5} = \sqrt{2}$.
- [ ] 2 ganger
  $f$ dobles bare når $b = 1$. Her er $b = 0{,}5$, så faktoren er $2^{0{,}5}$.
- [ ] 1 gang, altså uendret
  Du har regnet $2b = 2 \cdot 0{,}5 = 1$. Faktoren er $2^b$.
- [ ] 0,25 ganger
  Du har regnet $0{,}5^2$. Det er tallet 2 som opphøyes i $b$: $2^{0{,}5}$.

### flervalg-6
- regel: momentan-vekstfart

$P(t)$ er folketallet i en kommune $t$ år etter 2010, og CAS gir $P'(10) = -154$. Hvordan tolker du det?

- [x] I 2020 sank folketallet med omtrent 154 personer per år.
  Riktig. Et negativt fortegn betyr at størrelsen synker. Skriv det med ord.
- [ ] I 2020 økte folketallet med omtrent 154 personer per år.
  Du har oversett minuset. $P'(10) < 0$ betyr at folketallet synker.
- [ ] I 2020 var folketallet $-154$.
  Det er en endring per år, ikke en verdi. Et folketall kan heller ikke være negativt.
- [ ] I 2020 sank folketallet med omtrent 154 % per år.
  $P'$ har enheten personer per år, ikke prosent.

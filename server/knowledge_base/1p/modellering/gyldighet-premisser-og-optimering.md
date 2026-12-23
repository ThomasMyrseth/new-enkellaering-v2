---
tittel: Gyldighet, premisser og optimering
rekkefølge: 2
---
En modell bygger på antakelser og gjelder bare for noen verdier. I optimeringsoppgaver bruker du modellen til å finne det beste valget, for eksempel størst mulig volum.

## Regler
- **Modelleringsprosessen**: $$\text{situasjon} \;\to\; \text{antakelser} \;\to\; \text{modell} \;\to\; \text{løsning} \;\to\; \text{vurdering}$$

  Modellering skjer i fem steg. Først beskriver du situasjonen og spørsmålet. Så bestemmer du antakelsene, altså forenklingene du gjør. Deretter lager du modellen, for eksempel en formel eller en funksjon. Du bruker modellen til å finne en løsning. Til slutt vurderer du om svaret er rimelig, og om antakelsene holder.

  Pilene viser rekkefølgen, men du kan gå tilbake. Viser vurderingen at svaret er urimelig, endrer du antakelsene og lager en ny modell.

  Eksempel: Hvor mye koster strømmen til en elbil i en måned? Antakelser: 1500 km, forbruk $0{,}2$ kWh per km og strømpris $1{,}50$ kroner per kWh.

  $$\text{kostnad} = 1500 \cdot 0{,}2 \cdot 1{,}5 = 450$$

  Vurdering: Strømprisen varierer, så 450 kroner er et anslag.

  Vanlig feil: å hoppe over vurderingen. Den viser at du forstår hva modellen kan brukes til.
- **Volum av en eske** (kvadrater med side $x$ skjæres bort i hjørnene av en plate $l \times b$): $$V(x) = x \cdot (l - 2x) \cdot (b - 2x)$$

  Når du skjærer bort et kvadrat med side $x$ i hvert hjørne og bretter opp kantene, blir $x$ høyden på esken. Lengden på bunnen blir $l - 2x$, fordi det forsvinner $x$ i hver ende. Bredden blir $b - 2x$ av samme grunn. Volumet er lengde ganger bredde ganger høyde.

  Eksempel: En plate er 30 cm lang og 20 cm bred, og du skjærer bort kvadrater med side 4 cm.

  $$V(4) = 4 \cdot (30 - 8) \cdot (20 - 8) = 4 \cdot 22 \cdot 12 = 1056$$

  Esken rommer $1056 \text{ cm}^3$, altså omtrent 1,1 liter.

  Stor $x$ gir en høy eske med liten bunn. Liten $x$ gir en lav eske med stor bunn. Et sted imellom er volumet størst, og det finner du med Ekstremalpunkt i GeoGebra.

  Vanlig feil: å trekke fra $x$ bare én gang. Det skjæres bort et kvadrat i begge ender, så det blir $2x$.
- **Gyldighetsområde for esken** ($b \leq l$): $$0 < x < \frac{b}{2}$$

  $x$ må være større enn 0, ellers får esken ingen høyde. Samtidig må bredden på bunnen, $b - 2x$, være større enn 0. Det gir $2x < b$, altså $x < \frac{b}{2}$. Siden $b \leq l$, er det bredden som blir null først. Derfor er det $b$ som bestemmer grensen.

  Eksempel: For platen på 30 cm og 20 cm er gyldighetsområdet

  $$0 < x < \frac{20}{2} = 10$$

  Med $x = 10$ blir bredden $20 - 20 = 0$, og esken har ingen bunn.

  Tegn grafen bare i gyldighetsområdet. Utenfor kan formelen gi tall, men de beskriver ingen eske.

  Vanlig feil: å bruke den lange siden, slik at grensen blir $x < 15$. Da blir bredden negativ for $x$ mellom 10 og 15.

## Nøkkelpunkter
- En modell er en forenkling. Skriv hvilke antakelser (premisser) du gjør, og vurder hvordan svaret endres om en antakelse endres.

  En modell tar bare med det viktigste. Alt du forenkler, er en antakelse eller et premiss. Når du skriver antakelsene, ser leseren hva svaret bygger på. Endrer du en antakelse, kan svaret endre seg mye. Derfor bør du også vurdere hvor følsomt svaret er.

  Slik gjør du det: List opp antakelsene. Regn ut svaret. Endre én antakelse, og regn på nytt. Skriv hvor mye svaret endret seg.

  Eksempel: Hvor mye vann bruker du i dusjen på et år? Anta én dusj per dag, 10 minutter per dusj og 12 liter per minutt.

  $$365 \cdot 10 \cdot 12 = 43\,800$$

  Med disse antakelsene blir det 43 800 liter. Dusjer du 5 minutter i stedet, halveres svaret til 21 900 liter. Lengden på dusjen betyr altså mye.

  Vanlig feil: å presentere svaret som et eksakt tall uten å nevne antakelsene.
- Gyldighetsområdet er verdiene der modellen gir mening. Lengder kan ikke være negative, og antall må ofte være hele tall.

  En formel kan gi svar for alle tall, men ikke alle svar gir mening. En lengde kan ikke være negativ, og du kan ikke selge $3{,}7$ billetter. Modellen kan også være begrenset til perioden dataene gjelder for. Gyldighetsområdet er de verdiene av $x$ der modellen beskriver noe virkelig.

  Slik gjør du det: Spør hva $x$ står for. Finn den minste og den største verdien som gir mening. Skriv gyldighetsområdet som et intervall eller en ulikhet, og begrunn det.

  Eksempel: En kinosal har 120 seter, og en billett koster 110 kroner. Inntekten er $I(x) = 110x$ kroner når $x$ billetter er solgt. Gyldighetsområdet er hele tall fra 0 til 120, fordi det ikke kan selges flere billetter enn det er seter.

  Vanlig feil: å skrive intervallet $[0, 120]$ uten å nevne at $x$ må være et helt tall.
- Systematisk oversikt: lag en tabell i regneark med jevne steg i $x$. Den viser omtrent hvor det beste valget ligger, før du tegner grafen.

  En tabell med jevne steg i $x$ gir deg raskt et bilde av hvordan verdiene endrer seg. Du ser omtrent hvor den største eller minste verdien ligger. Det hjelper deg å velge riktig intervall når du tegner grafen. Tabellen er også en kontroll av svaret du får i GeoGebra.

  Slik gjør du det i regneark: Skriv $x$-verdiene i kolonne A, for eksempel 1, 2, 3 og så videre. Skriv formelen i kolonne B med cellereferanse til kolonne A. Kopier formelen nedover. Finn raden med størst verdi.

  Eksempel: For platen på 30 cm og 20 cm er $V(x) = x \cdot (30 - 2x) \cdot (20 - 2x)$.

  $$V(3) = 1008 \qquad V(4) = 1056 \qquad V(5) = 1000$$

  Det største volumet ligger nær $x = 4$. Ekstremalpunkt i GeoGebra gir $x \approx 3{,}9$ og et volum på omtrent $1056 \text{ cm}^3$.

  Vanlig feil: å bruke for store steg. Med steg på 5 ser du bare $V(5) = 1000$ og $V(10) = 0$, og da kan du bomme på toppen.
- Bruk av modellen langt utenfor dataene er usikkert. Si fra om det i svaret.

  Data viser hvordan noe har utviklet seg i en bestemt periode, og modellen er tilpasset den perioden. Bruker du den langt før eller etter, antar du at utviklingen fortsetter på samme måte. Det er sjelden sikkert, og svaret kan bli urimelig.

  Slik gjør du det: Se hvilken periode dataene dekker. Bruker du modellen utenfor den, skriver du at svaret er usikkert, og forklarer hvorfor.

  Eksempel: Modellen $f(x) = 1000 \cdot 1{,}3^x$ gir antall brukere av en app etter $x$ måneder. Dataene gjelder det første året. Etter 5 år gir modellen

  $$f(60) = 1000 \cdot 1{,}3^{60} \approx 6{,}9 \cdot 10^{9}$$

  Det er nesten like mange som det bor mennesker på jorda. Ingen app kan vokse med 30 % i måneden i fem år.

  Vanlig feil: å bruke modellen langt fram i tid uten å kommentere hvor usikkert svaret er.
- I selvstendig arbeid: still et tydelig spørsmål, samle data, lag modellen, presenter resultatet og drøft svakheter.

  I et selvstendig arbeid går du gjennom hele modelleringsprosessen selv. Et tydelig spørsmål gjør det lett å vite hvilke data du trenger. Dataene er grunnlaget for modellen. Presentasjonen viser hva du fant, og drøftingen viser hva modellen ikke tar med.

  Slik gjør du det steg for steg. Still et spørsmål som kan besvares med tall, for eksempel «Hvor fort avkjøles en kopp te?». Mål eller finn data, og sett dem i en tabell. Velg en modelltype, og gjør regresjon i GeoGebra. Presenter grafen og modellen. Drøft hvor godt modellen passer, hva gyldighetsområdet er, og hvilke antakelser som er usikre.

  Eksempel: Du måler temperaturen i en kopp te hvert femte minutt. Punktene synker raskt først og så saktere. En lineær modell passer da dårlig, og det er et tegn på at du bør prøve en annen modelltype.

  Vanlig feil: å samle data før spørsmålet er klart. Da er det lett å samle feil data.

## Eksamensoppgaver
### eksamen-3: Eske av en pappplate
- eksamen: 1P høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 8
- poeng: 7
- pdf: https://www.matematikk.net/res/eksamen/1P/eks/LK20/1P_H24_LK20.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/1P_2024_h%C3%B8st_LK20_L%C3%98SNING
- regel: volum-av-en-eske, gyldighetsomrade-for-esken

#### a)
Mia lager esker av rektangulære pappplater som er 60 cm lange og 40 cm brede. Hun skjærer bort et kvadrat med side $x$ cm i hvert hjørne og bretter opp kantene.

Vis at esken rommer 7,5 liter når $x = 5$.

##### Hint
Bunnen blir $60 - 2x$ lang og $40 - 2x$ bred, og høyden er $x$.

##### Løsning
$$V = 5 \cdot (60 - 10) \cdot (40 - 10) = 5 \cdot 50 \cdot 30 = 7500 \text{ cm}^3$$
$7500$ cm³ er $7{,}5$ dm³, altså 7,5 liter.

#### b)
Lag en systematisk oversikt over volumet for ulike verdier av $x$, og bruk den til å anslå hvilken $x$ som gir størst volum.

##### Hint
Bruk regneark og la $x$ gå fra 0 til 20 med steg på 2.

##### Løsning
| $x$ (cm) | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| $V$ (cm³) | 4032 | 6656 | 8064 | 8448 | 8000 | 6912 |

Volumet er størst omtrent ved $x = 8$.

##### Svar
tall: 8

#### c)
Sett opp et funksjonsuttrykk for volumet, og tegn grafen.

##### Hint
Bruk regelen for volum av en eske med $l = 60$ og $b = 40$.

##### Løsning
$$V(x) = x \cdot (60 - 2x) \cdot (40 - 2x), \quad 0 < x < 20$$
Grafen starter i 0, stiger til et toppunkt og synker til 0 ved $x = 20$.

##### Svar
uttrykk: x(60 - 2x)(40 - 2x)

#### d)
Hvor store kvadrater må Mia skjære bort for at volumet skal bli størst mulig? Hvor stort blir volumet?

##### Hint
Bruk Ekstremalpunkt på grafen i c).

##### Løsning
Toppunktet er omtrent $(7{,}85; 8450)$. Mia bør skjære bort kvadrater med side omtrent 7,9 cm. Esken rommer da omtrent 8450 cm³, altså omtrent 8,5 liter.

##### Svar
[side i cm] tall: 7,85 ± 0,1
[volum i cm³] tall: 8450 ± 10

#### e)
Hva er gyldighetsområdet til modellen? Begrunn svaret.

##### Hint
Hva skjer med bredden på bunnen når $x$ nærmer seg 20?

##### Løsning
$x$ må være større enn 0 for at esken skal få høyde, og bredden $40 - 2x$ må være større enn 0, så $x < 20$. Gyldighetsområdet er $0 < x < 20$.

## Øvingsoppgaver
### oving-2: Høyden til et barn
- nivå: middels
- regel: modelleringsprosessen

#### a)
Høyden til et barn er modellert med $h(x) = 6x + 80$ cm, der $x$ er alderen i år. Modellen passer godt fra 1 til 10 år. Hvorfor kan modellen ikke brukes når $x = 40$?

##### Hint
Regn ut $h(40)$ og vurder svaret.

##### Løsning
$$h(40) = 6 \cdot 40 + 80 = 320$$
En voksen er ikke 320 cm høy. Barn slutter å vokse i tenårene, så en lineær modell gjelder bare i perioden der dataene er hentet fra.

### oving-3: Sykkel eller buss?
- nivå: vanskelig
- regel: modelleringsprosessen

#### a)
Sofie bruker et månedskort på bussen som koster 700 kroner. Hun vurderer å kjøpe en sykkel til 6000 kroner. Vedlikehold av sykkelen koster omtrent 1200 kroner per år. Anta at hun sykler hele året. Etter hvor mange måneder har sykkelen lønt seg?

##### Hint
Finn vedlikehold per måned. Hvor mye sparer hun da hver måned?

##### Løsning
Vedlikehold per måned er $\frac{1200}{12} = 100$ kroner, så hun sparer $700 - 100 = 600$ kroner per måned.
$$\frac{6000}{600} = 10$$
Sykkelen har lønt seg etter 10 måneder.

##### Svar
tall: 10

#### b)
Endre premisset: Sofie sykler bare 8 måneder i året og tar buss de andre 4 månedene. Hvor lang tid tar det nå før sykkelen har lønt seg?

##### Hint
Regn ut hvor mye hun sparer per år når hun bare slipper 8 månedskort.

##### Løsning
Per år sparer hun $8 \cdot 700 - 1200 = 4400$ kroner.
$$\frac{6000}{4400} \approx 1{,}36$$
Det tar nå omtrent 1,4 år, altså mer enn 16 måneder. Premisset om hvor mye hun sykler endrer svaret mye.

##### Svar
[antall år] tall: 1,36 ± 0,05

## Flervalg
### flervalg-1
- regel: volum-av-en-eske

Fra en plate på 30 cm ganger 20 cm skjærer du bort kvadrater med side 3 cm i hvert hjørne og bretter opp kantene. Hva blir volumet av esken?

- [x] $1008 \text{ cm}^3$
  Riktig. $V = 3 \cdot (30 - 6) \cdot (20 - 6) = 3 \cdot 24 \cdot 14 = 1008$.
- [ ] $1377 \text{ cm}^3$
  Du har trukket fra $x$ bare én gang. Det skjæres bort et kvadrat i begge ender, så det blir $2x$.
- [ ] $1800 \text{ cm}^3$
  Du har glemt å trekke fra kvadratene. Bunnen blir $30 - 2x$ lang og $20 - 2x$ bred.
- [ ] $432 \text{ cm}^3$
  Du har trukket fra $4x$. På hver side skjæres det bort ett kvadrat i hver ende, altså $2x$.

### flervalg-2
- regel: gyldighetsomrade-for-esken

Esken lages av en plate på 30 cm ganger 20 cm. Hva er gyldighetsområdet for sidelengden $x$ på kvadratene?

- [x] $0 < x < 10$
  Riktig. $x > 0$ gir høyde, og bredden $20 - 2x$ må være positiv, så $x < 10$.
- [ ] $0 < x < 15$
  Du har brukt den lange siden. For $x$ mellom 10 og 15 blir bredden $20 - 2x$ negativ.
- [ ] $0 < x < 20$
  Du har glemt at det skjæres bort $2x$ fra bredden. $20 - 2x > 0$ gir $x < 10$.
- [ ] $0 \leq x \leq 10$
  For $x = 0$ får esken ingen høyde, og for $x = 10$ blir bredden 0. Endepunktene gir ingen eske.

### flervalg-3
- regel: gyldighetsomrade-for-esken

Hvorfor kan du ikke bruke $x = 12$ for en plate på 30 cm ganger 20 cm?

- [x] Bredden på bunnen blir $20 - 24 = -4$ cm.
  Riktig. En lengde kan ikke være negativ, så $x$ må være mindre enn 10.
- [ ] Lengden på bunnen blir negativ.
  Lengden blir $30 - 24 = 6$ cm, som er positiv. Det er bredden som blir negativ først.
- [ ] Volumet blir for stort.
  Volumet blir negativt, $12 \cdot 6 \cdot (-4) = -288$. Det er grunnen til at modellen ikke gjelder.
- [ ] $x$ må være et helt tall.
  12 er et helt tall. Problemet er at bredden $20 - 2 \cdot 12$ blir negativ.

### flervalg-4
- regel: modelleringsprosessen

En familie drikker anslagsvis 2 liter melk per dag, og melken koster 20 kroner literen. Hvor mye bruker familien på melk i et år, med disse antakelsene?

- [x] 14 600 kroner
  Riktig. $365 \cdot 2 \cdot 20 = 14\,600$.
- [ ] 7300 kroner
  Du har glemt at familien drikker 2 liter per dag. Det er $365 \cdot 20 = 7300$ for én liter per dag.
- [ ] 1200 kroner
  Det er omtrent det familien bruker på 30 dager. Spørsmålet gjelder et helt år.
- [ ] 40 kroner
  Det er kostnaden for én dag. Gang med 365 dager.

### flervalg-5
- regel: modelleringsprosessen

Du har laget en modell og regnet ut et svar. Hva er neste steg i modelleringsprosessen?

- [x] Vurdere om svaret er rimelig og hvordan antakelsene påvirker det
  Riktig. Vurderingen er siste steg: situasjon, antakelser, modell, løsning og vurdering.
- [ ] Ingenting, oppgaven er ferdig når du har et tall
  Uten vurdering vet du ikke om svaret gir mening. Den viser at du forstår hva modellen kan brukes til.
- [ ] Gjøre antakelser om situasjonen
  Antakelsene gjør du før du lager modellen, ikke etter løsningen.
- [ ] Finne en mer nøyaktig modell før du ser på svaret
  Først vurderer du svaret. Det er vurderingen som viser om modellen må forbedres.

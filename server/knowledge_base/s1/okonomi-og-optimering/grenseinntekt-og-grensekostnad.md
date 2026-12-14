---
tittel: Grenseinntekt og grensekostnad
rekkefølge: 2
---
Grensekostnaden $K'(x)$ er omtrent hvor mye det koster å produsere én enhet til. Grenseinntekten $I'(x)$ er omtrent hvor mye inntekten øker. Overskuddet er størst der de er like.

## Regler
- **Grensekostnad og grenseinntekt**: $$K'(x) \approx K(x + 1) - K(x), \qquad I'(x) \approx I(x + 1) - I(x)$$

  Grensekostnaden $K'(x)$ er den momentane vekstfarten til kostnaden. Den sier omtrent hva det koster å lage én enhet til når du allerede lager $x$ enheter. Grenseinntekten $I'(x)$ sier omtrent hvor mye inntekten øker når du selger én enhet til.

  Hvorfor bare «omtrent»? Den deriverte gjelder i ett punkt. Ett skritt på én enhet er et lite, men ikke uendelig lite, steg. Når $\Delta x = 1$, blir endringen omtrent $K'(x) \cdot 1$.

  Eksempel: $K(x) = 0{,}5x^2 + 50x + 5000$ gir $K'(x) = x + 50$. Da er $K'(40) = 90$. Den eksakte økningen er

  $$K(41) - K(40) = 7890{,}5 - 7800 = 90{,}5$$

  Tilnærmingen er altså svært god.

  Vanlig feil: å tolke $K'(40)$ som kostnaden for alle 40 enhetene. Den totale kostnaden er $K(40)$. $K'(40)$ gjelder bare den neste enheten.
- **Størst overskudd**: $$O'(x) = 0 \quad\Leftrightarrow\quad I'(x) = K'(x)$$

  Overskuddet er $O(x) = I(x) - K(x)$, så $O'(x) = I'(x) - K'(x)$. Overskuddet er størst der $O'(x) = 0$, altså der grenseinntekten er lik grensekostnaden.

  Tenk slik: så lenge én enhet til gir mer inntekt enn den koster ($I' > K'$), lønner det seg å produsere mer. Når den neste enheten koster mer enn den gir ($I' < K'$), taper du på å øke. Toppen ligger der de to er like.

  Eksempel: Varen selges for 200 kr, og $K(x) = 0{,}5x^2 + 50x + 5000$. Da er $I'(x) = 200$ og $K'(x) = x + 50$:

  $$x + 50 = 200 \quad\Rightarrow\quad x = 150$$

  $O(150) = 30\,000 - 23\,750 = 6250$. Største overskudd er 6250 kr ved 150 enheter.

  Vanlig feil: å konkludere uten å sjekke at det er et toppunkt. Vis at $O'(x)$ skifter fra pluss til minus. Her er $O'(x) = 150 - x$, som er positiv før 150 og negativ etter.
- **Inntekt når prisen avhenger av antallet**: $$I(x) = x \cdot p(x)$$

  I praksis må prisen ofte ned for at bedriften skal selge mer. Da er prisen en funksjon $p(x)$ av antallet. Inntekten er fortsatt antall ganger pris, men nå med prisen som hører til akkurat det antallet.

  Eksempel: Ved salg av $x$ enheter er prisen $p(x) = 400 - 2x$ kroner. Da er

  $$I(x) = x \cdot (400 - 2x) = 400x - 2x^2$$

  $I'(x) = 400 - 4x = 0$ gir $x = 100$. Største inntekt er $I(100) = 20\,000$ kr, og prisen er da $p(100) = 200$ kr.

  Har $p(x)$ flere ledd, ganger du hvert ledd med $x$. I eksamensoppgaven gir $p(x) = -0{,}002x^2 + 0{,}4x + 120$ en tredjegradsfunksjon.

  Vanlig feil: å derivere $p(x)$ i stedet for $I(x)$. $p'(x)$ sier hvor fort prisen endrer seg, ikke hvor fort inntekten endrer seg.

## Nøkkelpunkter
- Tolk $I'(15) = 235$ (i 1000 kr) slik: «Når bedriften selger 15 enheter, øker inntekten med omtrent 235 000 kr hvis salget øker med én enhet.»

  En god tolkning har tre deler: hvor bedriften er nå (15 enheter), hvor mye noe endrer seg (omtrent 235 000 kr), og hva som skjer (salget øker med én enhet). Ordet «omtrent» er med fordi den deriverte bare er en tilnærming til endringen for én hel enhet.

  Fremgangsmåte: bruk denne malen og fyll inn.

  «Når bedriften selger $x$ enheter, øker inntekten med omtrent $I'(x)$ kr hvis salget øker med én enhet.»

  Gjør om til kroner hvis modellen bruker 1000 kr.

  Eksempel: $K'(40) = 90$ (i kroner) tolkes slik: «Når bedriften produserer 40 enheter, koster det omtrent 90 kr å produsere én enhet til.»

  Vanlig feil: å skrive «inntekten er 235 000 kr». Det er en verdi, ikke en endring. En annen feil er å glemme at tallet er i 1000 kr, og skrive 235 kr.
- Når prisen synker med økende salg, er grenseinntekten mindre enn prisen.

  Selger bedriften én enhet til, får den prisen $p$ for den. Men skal den selge flere, må prisen ned for alle enhetene. Det trekker fra. Derfor gir den neste enheten mindre enn prisen.

  Produktregelen viser det:

  $$I'(x) = p(x) + x \cdot p'(x)$$

  Synker prisen, er $p'(x) < 0$, så $I'(x) < p(x)$.

  Eksempel: $p(x) = 400 - 2x$ og $I(x) = 400x - 2x^2$. Ved 50 enheter er prisen $p(50) = 300$ kr, men grenseinntekten er $I'(50) = 400 - 200 = 200$ kr. Forskjellen er $x \cdot p'(x) = 50 \cdot (-2) = -100$ kr. Det er tapet på at de 50 andre enhetene blir litt billigere.

  Vanlig feil: å bruke prisen som grenseinntekt. Det gjelder bare når prisen er fast. Da er $I(x) = p \cdot x$ og $I'(x) = p$.
- En kampanje eller avgift som gir et fast beløp per enhet, trekker $c \cdot x$ fra overskuddet.

  Gir bedriften bort et fast beløp $c$ per solgte enhet, øker kostnaden med $c$ for hver enhet. Ved $x$ enheter blir det $c \cdot x$ til sammen. Det gjelder for eksempel en gave til veldedighet eller en avgift per enhet.

  Fremgangsmåte: sett opp det nye overskuddet $O(x) - c \cdot x$. Deriver og løs på nytt. Grenseoverskuddet synker med $c$, så det beste antallet blir lavere enn før.

  Eksempel: $O(x) = -0{,}5x^2 + 150x - 5000$, og bedriften betaler en avgift på 20 kr per enhet. Nytt overskudd er

  $$O(x) - 20x = -0{,}5x^2 + 130x - 5000$$

  Den deriverte er $130 - x$, som er 0 når $x = 130$. Overskuddet blir 3450 kr. Uten avgiften var det 6250 kr ved 150 enheter.

  Vanlig feil: å trekke $c$ fra bare én gang. Da behandler du avgiften som en fast kostnad. Den skal ganges med antall enheter.
- «Uten underskudd» betyr $O(x) \geq 0$. Finn den største $x$ som oppfyller det, og svar med et helt tall.

  Underskudd betyr at $O(x) < 0$. «Uten underskudd» betyr derfor at $O(x) \geq 0$. Overskuddet er ofte en graf som stiger og så synker. Da er det positivt mellom to nullpunkter. Det største antallet uten underskudd er det største nullpunktet, rundet ned til et helt tall.

  Fremgangsmåte:

  1. Løs $O(x) = 0$, med abc-formelen eller CAS.
  2. Ta det største nullpunktet, og rund ned.
  3. Kontroller at $O$ er positiv for dette tallet og negativ for tallet over.

  Eksempel: $O(x) = -0{,}5x^2 + 150x - 5000$ har nullpunktene $x \approx 38{,}2$ og $x \approx 261{,}8$. Da er $O(261) = 89{,}5$ og $O(262) = -22$. Bedriften kan selge høyst 261 enheter uten underskudd.

  Vanlig feil: å runde av til nærmeste hele tall. Her gir det 262, og da går bedriften med underskudd.

## Eksamensoppgaver
### eksamen-2: Båtmotorer
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 6
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
En bedrift produserer og selger $x$ båtmotorer per år. Inntekten og kostnaden (i 1000 kr) er
$$I(x) = 300x - 0{,}6x^2, \qquad K(x) = 60x + 800$$
Bestem $I'(20)$, og gi en praktisk tolkning.

##### Hint
Deriver $I$ og sett inn 20.

##### Løsning
$$I'(x) = 300 - 1{,}2x, \qquad I'(20) = 276$$
Når bedriften selger 20 motorer, øker inntekten med omtrent 276 000 kr hvis den selger én motor til.

#### b)
Hvor mange motorer må bedriften selge for å få størst overskudd, og hvor stort er det?

##### Hint
$O(x) = I(x) - K(x)$. Løs $O'(x) = 0$.

##### Løsning
$$O(x) = 240x - 0{,}6x^2 - 800, \qquad O'(x) = 240 - 1{,}2x = 0 \quad\Rightarrow\quad x = 200$$
$O(200) = 23\,200$. Største overskudd er 23,2 millioner kroner ved 200 motorer.

#### c)
Bedriften regner med at de 50 første motorene blir feilfrie, men at 10 % av motorene etter dette ikke kan selges. Bestem det største overskuddet bedriften kan få med denne antakelsen.

##### Hint
Når bedriften produserer $x \geq 50$ motorer, selger den $s(x) = 50 + 0{,}9(x - 50)$. Inntekten er $I(s(x))$, mens kostnaden er $K(x)$.

##### Løsning
$$O(x) = 300\,s(x) - 0{,}6\,s(x)^2 - (60x + 800)$$
CAS gir toppunkt for $x \approx 210{,}5$. $O(210) \approx 22\,218{,}4$ og $O(211) \approx 22\,218{,}4$. Største overskudd er omtrent 22,2 millioner kroner, når bedriften produserer 210 motorer og selger 194 av dem.

### eksamen-3: T-skjorter og en kampanje
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 5
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
En bedrift selger $x$ hettegensere per uke til prisen $p(x) = -0{,}002x^2 + 0{,}4x + 120$ kroner. Kostnaden er $K(x) = 0{,}2x^2 + 6000$ kroner per uke. Bestem den største mulige inntekten per uke.

##### Hint
$I(x) = x \cdot p(x)$. Finn toppunktet med CAS.

##### Løsning
$$I(x) = -0{,}002x^3 + 0{,}4x^2 + 120x$$
$I'(x) = 0$ for $x \approx 223$. Største inntekt er $I(223) \approx 24\,472$ kr per uke.

#### b)
Bestem det største mulige overskuddet per uke.

##### Hint
$O(x) = I(x) - K(x)$.

##### Løsning
$O'(x) = 0$ for $x \approx 178{,}6$. $O(179) \approx 10\,417{,}5$ er større enn $O(178)$. Største overskudd er omtrent 10 418 kr per uke, ved 179 gensere.

#### c)
En uke gir bedriften 40 kr per solgte genser til veldedighet. Hva er det største antallet gensere bedriften kan produsere og selge den uken uten å gå med underskudd?

##### Hint
Løs $O(x) - 40x \geq 0$ og finn den største hele løsningen.

##### Løsning
$O(x) - 40x = 0$ for $x \approx 219{,}9$, og uttrykket er positivt rett under. $O(219) - 40 \cdot 219 \approx 105$ kr, mens $x = 220$ gir underskudd. Bedriften kan selge høyst 219 gensere.

## Øvingsoppgaver
### oving-3: Grensekostnad lik pris
- nivå: middels

#### a)
En bedrift selger en vare for 70 kr. Kostnaden er $K(x) = 0{,}02x^2 + 30x + 5000$ kroner. Bruk at overskuddet er størst når $K'(x) = 70$, og finn det største overskuddet.

##### Hint
$I(x) = 70x$, så $I'(x) = 70$.

##### Løsning
$$K'(x) = 0{,}04x + 30 = 70 \quad\Rightarrow\quad x = 1000$$
$$O(1000) = 70\,000 - (20\,000 + 30\,000 + 5000) = 15\,000$$
Største overskudd er 15 000 kr, ved 1000 enheter.

---
tittel: Optimering med derivasjon
rekkefølge: 3
---
I et optimeringsproblem skal en størrelse bli størst eller minst mulig. Vi uttrykker størrelsen som en funksjon av én variabel, finner nullpunktene til den deriverte og sjekker endepunktene.

## Regler
- **Toppunkt eller bunnpunkt** (indre punkt): $$f'(a) = 0 \text{ og fortegnsskifte}$$

  Et indre punkt ligger inne i intervallet, ikke i et endepunkt. Har funksjonen et toppunkt eller bunnpunkt der, er tangenten vannrett, så $f'(a) = 0$. Men $f'(a) = 0$ alene er ikke nok. Du må også vise at $f'$ skifter fortegn. Fra pluss til minus gir et toppunkt, og fra minus til pluss gir et bunnpunkt.

  Fremgangsmåte: deriver, løs $f'(x) = 0$, og lag fortegnslinje for $f'$.

  Eksempel: Overskuddet er $O(x) = -2x^2 + 240x - 4000$ kroner. Da er $O'(x) = -4x + 240$, som er 0 når $x = 60$. $O'$ er positiv for $x < 60$ og negativ for $x > 60$, så det er et toppunkt:

  $$O(60) = -7200 + 14\,400 - 4000 = 3200$$

  Største overskudd er 3200 kr ved 60 enheter.

  Vanlig feil: å hoppe over fortegnsskiftet. $f(x) = x^3$ har $f'(0) = 0$, men verken toppunkt eller bunnpunkt i $x = 0$.
- **Lukket intervall** $[a, b]$: $$\text{største verdi} = \max\big(f(a),\ f(b),\ f(\text{nullpunktene til } f')\big)$$

  På et lukket intervall har en kontinuerlig funksjon alltid en største og en minste verdi. De ligger enten i et indre punkt der $f' = 0$, eller i et av endepunktene. Du finner den største verdien ved å regne ut $f$ i alle disse kandidatene og velge den største.

  Fremgangsmåte:

  1. Finn nullpunktene til $f'$ som ligger inne i $[a, b]$.
  2. Regn ut $f$ i disse punktene og i $a$ og $b$.
  3. Sammenlign verdiene.

  Eksempel: $f(x) = x^3 - 3x$ på $[0, 3]$. $f'(x) = 3(x - 1)(x + 1)$ er 0 for $x = 1$ og $x = -1$, men bare $x = 1$ ligger i intervallet. $f(0) = 0$, $f(1) = -2$ og $f(3) = 18$. Største verdi er 18 i $x = 3$, og minste verdi er $-2$ i $x = 1$.

  Vanlig feil: å glemme endepunktene. En annen feil er å ta med nullpunkter for $f'$ som ligger utenfor intervallet, som $x = -1$ her.
- **Pris som endres i trinn** ($k$ trinn): $$I(k) = (\text{pris} + k \cdot \Delta p)(\text{antall} - k \cdot \Delta n)$$

  Noen ganger endres prisen i faste steg. For hver prisøkning $\Delta p$ selges $\Delta n$ færre enheter. La $k$ være antall prisøkninger. Da er ny pris $\text{pris} + k \cdot \Delta p$, og nytt antall er $\text{antall} - k \cdot \Delta n$. Inntekten er produktet. Det gir en andregradsfunksjon i $k$, som du deriverer med hensyn på $k$.

  Eksempel: En kino selger 300 billetter til 100 kr. For hver økning på 10 kr selges 10 færre billetter:

  $$I(k) = (100 + 10k)(300 - 10k)$$

  Produktregelen gir $I'(k) = 10(300 - 10k) - 10(100 + 10k) = 2000 - 200k$. Den er 0 når $k = 10$. Prisen blir 200 kr, kinoen selger 200 billetter, og inntekten er 40 000 kr. Før var den 30 000 kr.

  Gir $I'(k) = 0$ et desimaltall, sammenligner du de to nærmeste hele $k$.

  Vanlig feil: å svare med $k = 10$. Oppgaven spør gjerne etter prisen eller inntekten. Regn om til det som spørres etter.

## Nøkkelpunkter
- Tegn figur og sett navn på variablene. Skriv opp hvilke verdier variabelen kan ha.

  En figur viser sammenhengen mellom størrelsene. Navn på variablene gjør det mulig å skrive opp formler. Verdiene variabelen kan ha, gir endepunktene du må sjekke til slutt. Mange feil kommer av at dette steget hoppes over.

  Fremgangsmåte:

  1. Tegn en enkel skisse.
  2. Sett bokstaver på de ukjente lengdene eller mengdene.
  3. Skriv opp størrelsen som skal bli størst eller minst.
  4. Skriv opp intervallet for variabelen.

  Eksempel: Du har 60 m gjerde og skal lage en rektangulær inngjerding langs en vegg. Veggen er den ene siden. Kall de to sidene som står ut fra veggen $x$, og siden parallelt med veggen $y$. Arealet er $A = x \cdot y$. Gjerdet gir $2x + y = 60$. Lengdene kan ikke være negative, så $x \in [0, 30]$.

  Vanlig feil: å glemme intervallet. Da kan du ende med et svar der en lengde er negativ.
- Bruk betingelsen i oppgaven til å fjerne den ene variabelen.

  Med derivasjon i S1 kan du finne topp- og bunnpunkter for funksjoner av én variabel. Mange oppgaver har to ukjente. Betingelsen i oppgaven, for eksempel en fast mengde gjerde eller et fast volum, gir en likning mellom dem. Den bruker du til å uttrykke den ene variabelen ved den andre.

  Fremgangsmåte: skriv betingelsen som en likning. Løs den for én variabel. Sett uttrykket inn i formelen for størrelsen som skal optimeres.

  Eksempel: Gjerdet gir $2x + y = 60$, så $y = 60 - 2x$. Arealet blir

  $$A(x) = x(60 - 2x) = 60x - 2x^2$$

  $A'(x) = 60 - 4x = 0$ gir $x = 15$. Da er $y = 30$, og $A(15) = 450$ m². I endepunktene er arealet 0, så 450 m² er størst.

  Vanlig feil: å derivere $A = x \cdot y$ som om $y$ var en konstant. $y$ avhenger av $x$, og det må du sette inn før du deriverer.
- Sjekk endepunktene. Det største arealet kan ligge i et endepunkt hvis den deriverte ikke har noe nullpunkt i intervallet.

  Den største verdien trenger ikke ligge i et toppunkt. Har $f'$ ikke noe nullpunkt i intervallet, vokser eller avtar funksjonen hele veien. Da ligger den største verdien i et endepunkt. Det samme kan skje når toppunktet ligger utenfor intervallet.

  Fremgangsmåte: sjekk om nullpunktet til $f'$ ligger i intervallet. Regn alltid ut funksjonsverdien i endepunktene, og sammenlign.

  Eksempel: $O(x) = -0{,}5x^2 + 150x - 5000$, men bedriften kan lage høyst 100 enheter, så $x \in [0, 100]$. $O'(x) = 150 - x$ er positiv i hele intervallet. Overskuddet vokser hele veien, så det største overskuddet er i endepunktet:

  $$O(100) = -5000 + 15\,000 - 5000 = 5000$$

  Vanlig feil: å svare $x = 150$, der $O'(x) = 0$. Det tallet ligger utenfor det bedriften kan produsere.
- På del 2 kan du finne toppunktet med graftegner eller CAS, men forklar hvorfor det er størst.

  Med hjelpemidler kan du la verktøyet finne toppunktet. Men en tallverdi fra en graf er ikke en begrunnelse. Du må vise hvilken funksjon du har undersøkt, og forklare hvorfor punktet gir den største verdien.

  Fremgangsmåte:

  1. Skriv opp funksjonen du legger inn.
  2. Vis resultatet fra CAS eller graftegneren, for eksempel løsningen av $f'(x) = 0$.
  3. Begrunn: vis fortegnsskiftet til $f'$, eller at grafen har et toppunkt i intervallet.
  4. Sammenlign med endepunktene.

  Eksempel: I rektangeloppgaven skriver du: «CAS gir $T'(a) = 0$ for $a \approx 1{,}92$, og $T(1{,}92) \approx 220{,}1$. $T'$ skifter fra positiv til negativ der. I endepunktene er $T(0) = 120$ og $T(6) = 0$. Det største arealet er derfor omtrent 220.»

  Vanlig feil: å skrive bare «GeoGebra gir 220». Da vises verken funksjonen eller hvorfor verdien er størst.

## Eksamensoppgaver
### eksamen-4: Rektangel mellom en graf og en linje
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 3
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: lukket-intervall, toppunkt-eller-bunnpunkt

#### a)
Funksjonen $f$ er gitt ved $f(x) = 80 \cdot 0{,}75^x$. Rektangelet $ABCD$ har hjørnet $A(a, f(a))$ på grafen, der $a \in [0, 6]$. Punktene $B$ og $C$ har førstekoordinat 6, og punktene $C$ og $D$ har andrekoordinat 100. Uttrykk lengdene $AB$ og $AD$ ved $a$.

##### Hint
$AB$ er vannrett fra $x = a$ til $x = 6$. $AD$ er loddrett fra $y = f(a)$ til $y = 100$.

##### Løsning
$$AB = 6 - a, \qquad AD = 100 - 80 \cdot 0{,}75^a$$

##### Svar
[AB] uttrykk: 6 - a
[AD] uttrykk: 100 - 80*0,75^a

#### b)
Bruk derivasjon til å bestemme det største arealet rektangelet kan få.

##### Hint
$T(a) = AB \cdot AD$. Løs $T'(a) = 0$ med CAS, og sammenlign med endepunktene.

##### Løsning
$$T(a) = (6 - a)\left(100 - 80 \cdot 0{,}75^a\right)$$
CAS gir $T'(a) = 0$ for $a \approx 1{,}92$, og $T(1{,}92) \approx 220{,}1$. I endepunktene er $T(0) = 120$ og $T(6) = 0$. Største areal er omtrent 220.

##### Svar
tall: 220,1 ± 0,1

### eksamen-5: Utleie av parkeringsplasser
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING
- regel: pris-som-endres-i-trinn

#### a)
Henrik leier ut parkeringsplasser for 800 kr per plass per måned, og da er alle plassene utleid. For hver gang han øker prisen med 40 kr, blir én plass mindre utleid. Ved prisen 1280 kr får han samme inntekt som nå. Vis at han har 32 plasser.

##### Hint
1280 kr er 12 prisøkninger på 40 kr. Kall antall plasser $N$.

##### Løsning
$$800N = 1280(N - 12) \quad\Rightarrow\quad 480N = 15\,360 \quad\Rightarrow\quad N = 32$$

#### b)
Hva er den største månedlige inntekten Henrik kan få?

##### Hint
Med $k$ prisøkninger er inntekten $I(k) = (800 + 40k)(32 - k)$.

##### Løsning
$$I'(k) = 40(32 - k) - (800 + 40k) = 480 - 80k = 0 \quad\Rightarrow\quad k = 6$$
Prisen 1040 kr gir 26 utleide plasser og inntekten $I(6) = 1040 \cdot 26 = 27\,040$ kr.

##### Svar
tall: 27040

## Øvingsoppgaver
### oving-4: Eske med minst materiale
- nivå: vanskelig
- regel: toppunkt-eller-bunnpunkt

#### a)
En eske uten lokk skal ha kvadratisk bunn med side $x$ dm og volum 32 dm³. Finn målene som gir minst materialforbruk.

##### Hint
Høyden er $h = \frac{32}{x^2}$. Overflaten er bunnen pluss fire sider: $S = x^2 + 4xh$.

##### Løsning
$$S(x) = x^2 + 4x \cdot \frac{32}{x^2} = x^2 + \frac{128}{x}$$
$$S'(x) = 2x - \frac{128}{x^2} = 0 \quad\Rightarrow\quad x^3 = 64 \quad\Rightarrow\quad x = 4$$
$S'$ skifter fra negativ til positiv, så det er et bunnpunkt. Bunnen blir 4 dm × 4 dm, høyden $h = 2$ dm, og materialforbruket $S(4) = 48$ dm².

##### Svar
[Side i bunnen (dm)] tall: 4
[Høyde (dm)] tall: 2

## Flervalg
### flervalg-1
- regel: toppunkt-eller-bunnpunkt

Et rektangel har omkrets 40 cm. Sidene er $x$ og $y$. Hva er det største arealet rektangelet kan ha?

- [x] $100$ cm²
  Riktig. $2x + 2y = 40$ gir $y = 20 - x$. $A(x) = x(20 - x)$ og $A'(x) = 20 - 2x = 0$ gir $x = 10$, så $A = 10 \cdot 10 = 100$.
- [ ] $400$ cm²
  Du har brukt $y = 40 - x$. Omkretsen er $2x + 2y = 40$, så $x + y = 20$.
- [ ] $10$ cm²
  10 cm er sidelengden $x$ som gir størst areal. Arealet er $A(10) = 100$ cm².
- [ ] Arealet har ingen største verdi.
  $A'(x) = 20 - 2x$ skifter fra pluss til minus i $x = 10$, så $A$ har et toppunkt der.

### flervalg-2
- regel: toppunkt-eller-bunnpunkt

$f(x) = x^3 + 2$ har $f'(x) = 3x^2$, og $f'(0) = 0$. Hva har grafen i $x = 0$?

- [x] Verken toppunkt eller bunnpunkt, fordi $f'$ ikke skifter fortegn.
  Riktig. $3x^2 \geq 0$ på begge sider, så grafen stiger både før og etter. Det er et terrassepunkt.
- [ ] Et toppunkt i $(0, 2)$
  $f'(0) = 0$ er ikke nok. Du må også ha fortegnsskifte, og $3x^2$ er aldri negativ.
- [ ] Et bunnpunkt i $(0, 2)$
  For $x < 0$ er $f'(x) > 0$, så grafen synker ikke før $x = 0$. Det er ikke et bunnpunkt.
- [ ] Et bunnpunkt i $(0, 0)$
  Du har satt $x = 0$ inn i $f'$. $y$-koordinaten finner du i $f$: $f(0) = 2$. Og punktet er ikke et ekstremalpunkt.

### flervalg-3
- regel: lukket-intervall

$f(x) = x^3 - 3x$ har $f'(x) = 3x^2 - 3$. Hva er den største verdien til $f$ på intervallet $[0, 3]$?

- [x] $18$
  Riktig. $f'(x) = 0$ gir $x = \pm 1$, men bare $x = 1$ ligger i intervallet. $f(0) = 0$, $f(1) = -2$ og $f(3) = 18$.
- [ ] $2$
  Det er $f(-1)$. $x = -1$ ligger utenfor $[0, 3]$, så du skal ikke ta det med.
- [ ] $0$
  Du har glemt endepunktet $x = 3$. Der er $f(3) = 27 - 9 = 18$.
- [ ] $-2$
  $f(1) = -2$ er et bunnpunkt, ikke den største verdien. Sammenlign med endepunktene.

### flervalg-4
- regel: lukket-intervall

$f(x) = x^2 - 4x + 5$. Hva er den minste verdien til $f$ på intervallet $[3, 6]$?

- [x] $2$
  Riktig. $f'(x) = 2x - 4 = 0$ gir $x = 2$, som ligger utenfor intervallet. Da er minste verdi i et endepunkt: $f(3) = 2$ og $f(6) = 17$.
- [ ] $1$
  Det er $f(2)$, men $x = 2$ ligger utenfor $[3, 6]$. Sjekk bare punkter i intervallet.
- [ ] $17$
  $f(6) = 17$ er den største verdien på intervallet, ikke den minste.
- [ ] $5$
  Det er $f(0)$, og $x = 0$ ligger ikke i intervallet. Regn ut $f$ i endepunktene 3 og 6.

### flervalg-5
- regel: pris-som-endres-i-trinn

Hvert rom i et hotell leies ut for 600 kr, og da er alle 50 rommene utleid. For hver gang prisen økes med 20 kr, blir ett rom mindre utleid. Hvilket uttrykk gir inntekten etter $k$ prisøkninger?

- [x] $I(k) = (600 + 20k)(50 - k)$
  Riktig. Prisen øker med 20 kr per trinn, og antallet synker med 1 per trinn.
- [ ] $I(k) = (600 - 20k)(50 + k)$
  Fortegnene er byttet. Prisen øker, så den er $600 + 20k$, og antallet synker, så det er $50 - k$.
- [ ] $I(k) = (600 + 20k)(50 - 20k)$
  Du har trukket fra prisendringen i antallet. Det blir bare ett rom mindre per trinn: $50 - k$.
- [ ] $I(k) = (600 + k)(50 - k)$
  Du har glemt at hvert trinn er 20 kr. Prisen etter $k$ trinn er $600 + 20k$.

### flervalg-6
- regel: pris-som-endres-i-trinn

Med $I(k) = (600 + 20k)(50 - k)$ er $I'(k) = 400 - 40k$. Hvilken pris gir størst inntekt?

- [x] $800$ kr
  Riktig. $I'(k) = 0$ gir $k = 10$, og prisen er $600 + 20 \cdot 10 = 800$ kr.
- [ ] $10$ kr
  10 er antall prisøkninger $k$, ikke prisen. Regn om: $600 + 20 \cdot 10$.
- [ ] $32\,000$ kr
  Det er den største inntekten, $I(10) = 800 \cdot 40$. Oppgaven spør etter prisen.
- [ ] $1100$ kr
  Du har brukt $k = 25$, halvparten av 50. Toppunktet finner du der $I'(k) = 0$, altså $k = 10$.

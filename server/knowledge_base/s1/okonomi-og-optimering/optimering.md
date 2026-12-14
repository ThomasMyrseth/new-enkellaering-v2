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

#### a)
Funksjonen $f$ er gitt ved $f(x) = 80 \cdot 0{,}75^x$. Rektangelet $ABCD$ har hjørnet $A(a, f(a))$ på grafen, der $a \in [0, 6]$. Punktene $B$ og $C$ har førstekoordinat 6, og punktene $C$ og $D$ har andrekoordinat 100. Uttrykk lengdene $AB$ og $AD$ ved $a$.

##### Hint
$AB$ er vannrett fra $x = a$ til $x = 6$. $AD$ er loddrett fra $y = f(a)$ til $y = 100$.

##### Løsning
$$AB = 6 - a, \qquad AD = 100 - 80 \cdot 0{,}75^a$$

#### b)
Bruk derivasjon til å bestemme det største arealet rektangelet kan få.

##### Hint
$T(a) = AB \cdot AD$. Løs $T'(a) = 0$ med CAS, og sammenlign med endepunktene.

##### Løsning
$$T(a) = (6 - a)\left(100 - 80 \cdot 0{,}75^a\right)$$
CAS gir $T'(a) = 0$ for $a \approx 1{,}92$, og $T(1{,}92) \approx 220{,}1$. I endepunktene er $T(0) = 120$ og $T(6) = 0$. Største areal er omtrent 220.

### eksamen-5: Utleie av parkeringsplasser
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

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

## Øvingsoppgaver
### oving-4: Eske med minst materiale
- nivå: vanskelig

#### a)
En eske uten lokk skal ha kvadratisk bunn med side $x$ dm og volum 32 dm³. Finn målene som gir minst materialforbruk.

##### Hint
Høyden er $h = \frac{32}{x^2}$. Overflaten er bunnen pluss fire sider: $S = x^2 + 4xh$.

##### Løsning
$$S(x) = x^2 + 4x \cdot \frac{32}{x^2} = x^2 + \frac{128}{x}$$
$$S'(x) = 2x - \frac{128}{x^2} = 0 \quad\Rightarrow\quad x^3 = 64 \quad\Rightarrow\quad x = 4$$
$S'$ skifter fra negativ til positiv, så det er et bunnpunkt. Bunnen blir 4 dm × 4 dm, høyden $h = 2$ dm, og materialforbruket $S(4) = 48$ dm².

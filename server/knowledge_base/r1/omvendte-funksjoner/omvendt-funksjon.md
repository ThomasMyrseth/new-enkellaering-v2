---
tittel: Omvendt funksjon
rekkefølge: 1
---
$f$ har en omvendt funksjon $g$ når hver funksjonsverdi bare kommer fra én $x$-verdi. Da bytter $g$ om på rollene til $x$ og $y$.

## Regler
- **Når finnes en omvendt funksjon** ($f$ er én-entydig, for eksempel strengt voksende eller strengt avtakende): $$x_1 \neq x_2 \;\Rightarrow\; f(x_1) \neq f(x_2)$$

  Én-entydig betyr at to ulike $x$-verdier aldri gir samme funksjonsverdi. Da kommer hver $y$-verdi fra nøyaktig én $x$, og vi kan gå entydig tilbake fra $y$ til $x$. På grafen ser du det slik: hver vannrett linje treffer grafen høyst én gang. En strengt voksende eller strengt avtakende funksjon kan aldri komme tilbake til samme høyde, så den er én-entydig.

  Eksempel: $f(x) = x^3 + x$ har $f'(x) = 3x^2 + 1 > 0$. Den er strengt voksende og har derfor en omvendt funksjon. $f(x) = x^2$ på $\mathbb{R}$ har ingen, fordi $f(-2) = f(2) = 4$.

  Vanlig feil: å tro at du må finne et uttrykk for $g$ for å vise at den finnes. Det holder å vise at $f$ er strengt monoton.
- **Definisjon**: $$g(y) = x \;\Leftrightarrow\; f(x) = y \qquad D_g = V_f \qquad V_g = D_f$$

  $g$ gjør det motsatte av $f$. Sender $f$ tallet $x$ til $y$, sender $g$ tallet $y$ tilbake til $x$. Det som var utverdier for $f$, blir innverdier for $g$. Derfor er definisjonsmengden til $g$ lik verdimengden til $f$, og omvendt.

  Eksempel: $f(x) = 2x + 3$ med $D_f = [0, 2]$ har $V_f = [3, 7]$. Den omvendte funksjonen er $g(x) = \frac{x - 3}{2}$ med $D_g = [3, 7]$ og $V_g = [0, 2]$. Sjekk: $f(1) = 5$ og $g(5) = 1$.

  Vanlig feil: å tro at den omvendte funksjonen er $\frac{1}{f(x)}$. Skrivemåten $f^{-1}$ betyr omvendt funksjon, ikke én delt på $f$.
- **Sammensetning**: $$f\big(g(x)\big) = x \qquad g\big(f(x)\big) = x$$

  Bruker du $f$ og så $g$, havner du der du startet. Det samme skjer i motsatt rekkefølge. Den første likningen gjelder for $x$ i $D_g$, og den andre for $x$ i $D_f$. Bruk dette til å kontrollere at du har funnet riktig $g$.

  Eksempel: $f(x) = e^x + 2$ og $g(x) = \ln(x - 2)$:

  $$f\big(g(x)\big) = e^{\ln(x - 2)} + 2 = x - 2 + 2 = x \qquad g\big(f(x)\big) = \ln\left(e^x\right) = x$$

  Begge stemmer, så $g$ er den omvendte funksjonen til $f$.

  Vanlig feil: å glemme definisjonsmengden. $\ln\left(e^x\right) = x$ for alle $x$, men $e^{\ln x} = x$ bare for $x > 0$.
- **Viktig par**: $$y = e^{x} \;\Leftrightarrow\; x = \ln y$$

  $\ln y$ er eksponenten du må opphøye $e$ i for å få $y$. Derfor er $e^x$ og $\ln x$ omvendte funksjoner av hverandre: $e^{\ln y} = y$ for $y > 0$ og $\ln\left(e^x\right) = x$. Bruk paret når du løser eksponentiallikninger: ta $\ln$ på begge sider for å få ned eksponenten.

  Eksempel:

  $$e^{2x - 1} = 3 \quad\Rightarrow\quad 2x - 1 = \ln 3 \quad\Rightarrow\quad x = \frac{1 + \ln 3}{2}$$

  Vanlig feil: å ta $\ln$ av et negativt tall. $e^x$ er alltid positiv, så $\ln y$ er bare definert for $y > 0$. Likningen $e^x = -2$ har ingen løsning.

## Nøkkelpunkter
- Grafen til $g$ er speilbildet av grafen til $f$ om linja $y = x$.

  Ligger punktet $(a, b)$ på grafen til $f$, ligger $(b, a)$ på grafen til $g$. Å bytte om koordinatene er det samme som å speile punktet om linjen $y = x$. Bruk dette til å skissere $g$ når du kjenner grafen til $f$.

  Eksempel: $e^x$ går gjennom $(0, 1)$ og $(1, e)$. Da går $\ln x$ gjennom $(1, 0)$ og $(e, 1)$. Den horisontale asymptoten $y = 0$ for $e^x$ blir den vertikale asymptoten $x = 0$ for $\ln x$.

  Vanlig feil: å speile om $x$-aksen eller $y$-aksen. Bruk også samme skala på begge aksene, ellers ser ikke speilingen riktig ut.
- Slik finner du $g$: løs $y = f(x)$ for $x$, og bytt så navn på $x$ og $y$.

  Når du løser likningen $y = f(x)$ for $x$, får du $x$ uttrykt ved $y$. Det er nettopp $g(y)$. Til slutt bytter du navn, slik at $g$ skrives med $x$ som variabel, som vanlig.

  Slik gjør du det: skriv $y = f(x)$, isoler $x$ steg for steg, skriv $g(x)$ og finn $D_g = V_f$.

  Eksempel: $f(x) = 3 - 2\ln x$:

  $$y = 3 - 2\ln x \quad\Rightarrow\quad \ln x = \frac{3 - y}{2} \quad\Rightarrow\quad x = e^{\frac{3 - y}{2}}$$

  Altså er $g(x) = e^{\frac{3 - x}{2}}$. Sjekk: $f(1) = 3$ og $g(3) = e^0 = 1$.

  Vanlig feil: å bytte navn på $x$ og $y$ og så glemme å løse likningen.
- Er $f$ ikke monoton, kan du begrense definisjonsmengden. $f(x) = x^2$ har en omvendt funksjon på $[0, \to\rangle$.

  En funksjon som både stiger og synker, treffer noen $y$-verdier to ganger. Velger du bare en del der $f$ er strengt monoton, blir den én-entydig. På $[0, \to\rangle$ er $x^2$ strengt voksende, og den omvendte funksjonen er $\sqrt{x}$. På $\langle \leftarrow, 0]$ er den omvendte $-\sqrt{x}$.

  Eksempel: $f(x) = (x - 1)^2 + 2$ med $D_f = [1, \to\rangle$. Her er $x - 1 \geq 0$, så

  $$y = (x - 1)^2 + 2 \quad\Rightarrow\quad x - 1 = \sqrt{y - 2} \quad\Rightarrow\quad g(x) = 1 + \sqrt{x - 2}$$

  med $D_g = V_f = [2, \to\rangle$.

  Vanlig feil: å skrive $\pm$ i uttrykket for $g$. En funksjon gir bare én verdi. Velg fortegn ut fra $D_f$.
- $D_g$ er verdimengden til $f$. Det er ikke nødvendigvis alle $x$ der uttrykket for $g$ gir mening.

  Uttrykket for $g$ kan være definert for flere $x$ enn det $f$ faktisk gir ut. Men $g$ skal bare ta imot verdier som $f$ kan gi. Derfor må du finne $V_f$, for eksempel med monotoni, endepunkter og grenseverdier.

  Eksempel: $f(x) = e^x + 3$ med $D_f = [0, \to\rangle$. Funksjonen er voksende, og $f(0) = 4$, så $V_f = [4, \to\rangle$. Den omvendte funksjonen er $g(x) = \ln(x - 3)$. Uttrykket gir mening for $x > 3$, men

  $$D_g = V_f = [4, \to\rangle$$

  Vanlig feil: å svare $D_g = \langle 3, \to\rangle$ fordi det er der $\ln(x - 3)$ er definert.

## Eksamensoppgaver
### eksamen-1: Påstand om en omvendt funksjon
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 5b
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING
- regel: definisjon, viktig-par

#### a)
En funksjon er gitt ved $g(x) = e^{x + 2} - 1$, $x \in \mathbb{R}$.

**Påstand:** Den omvendte funksjonen er $g^{-1}(x) = \ln(x + 1) - 2$ med $D_{g^{-1}} = \langle 0, \to \rangle$.

Avgjør om påstanden er sann eller usann. Forklar hvordan du resonnerer.

##### Hint
Finn uttrykket for den omvendte funksjonen. Hva er verdimengden til $g$?

##### Løsning
$$y = e^{x + 2} - 1 \quad\Rightarrow\quad e^{x + 2} = y + 1 \quad\Rightarrow\quad x = \ln(y + 1) - 2$$
Uttrykket stemmer. Men $e^{x + 2}$ tar alle positive verdier, så $V_g = \langle -1, \to \rangle$. Da er $D_{g^{-1}} = V_g = \langle -1, \to \rangle$, ikke $\langle 0, \to \rangle$. Påstanden er usann.

## Øvingsoppgaver
### oving-1: Omvendt lineær funksjon
- nivå: lett
- regel: definisjon

#### a)
Finn den omvendte funksjonen til $f(x) = 2x + 3$.

##### Hint
Løs $y = 2x + 3$ for $x$.

##### Løsning
$$y = 2x + 3 \quad\Rightarrow\quad x = \frac{y - 3}{2}$$
$$g(x) = \frac{x - 3}{2}$$

##### Svar
uttrykk: (x - 3)/2

### oving-2: Omvendt eksponentialfunksjon
- nivå: middels
- regel: definisjon, viktig-par

#### a)
Finn den omvendte funksjonen $g$ til $f(x) = e^{2x} + 1$, $x \in \mathbb{R}$, og bestem $D_g$.

##### Hint
Isoler $e^{2x}$ og ta $\ln$ på begge sider.

##### Løsning
$$y = e^{2x} + 1 \quad\Rightarrow\quad 2x = \ln(y - 1) \quad\Rightarrow\quad x = \frac{1}{2}\ln(y - 1)$$
$$g(x) = \frac{1}{2}\ln(x - 1)$$
$e^{2x} > 0$, så $V_f = \langle 1, \to \rangle$ og $D_g = \langle 1, \to \rangle$.

## Flervalg
### flervalg-1
- regel: nar-finnes-en-omvendt-funksjon

Hvilken funksjon har en omvendt funksjon når $D_f = \mathbb{R}$?

- [x] $f(x) = x^3 + x$
  Riktig. $f'(x) = 3x^2 + 1 > 0$ for alle $x$, så $f$ er strengt voksende og dermed én-entydig.
- [ ] $f(x) = x^2 + 1$
  $f(-1) = f(1) = 2$. To ulike $x$ gir samme $y$, så $f$ er ikke én-entydig på $\mathbb{R}$.
- [ ] $f(x) = x^3 - 3x$
  $f'(x) = 3x^2 - 3$ skifter fortegn, så $f$ er ikke monoton. For eksempel er $f(0) = f\left(\sqrt{3}\right) = 0$.
- [ ] $f(x) = |x|$
  $|-2| = |2|$. To ulike $x$ gir samme verdi, så $f$ har ingen omvendt funksjon på $\mathbb{R}$.

### flervalg-2
- regel: nar-finnes-en-omvendt-funksjon

$f(x) = x^2 - 4x$ skal få en omvendt funksjon ved at vi begrenser definisjonsmengden til $[c, \to\rangle$. Hva er den minste mulige $c$?

- [x] $c = 2$
  Riktig. $f'(x) = 2x - 4$ er positiv for $x > 2$, så $f$ er strengt voksende på $[2, \to\rangle$. Bunnpunktet er i $x = 2$.
- [ ] $c = 0$
  $c = 0$ gjelder for $x^2$. Her er bunnpunktet i $x = 2$, og $f$ avtar på $[0, 2]$. For eksempel er $f(0) = f(4) = 0$.
- [ ] $c = 4$
  $x = 4$ er et nullpunkt. $f$ er strengt voksende allerede fra bunnpunktet $x = 2$, så du kan starte der.
- [ ] $c = -2$
  Fortegnsfeil. $2x - 4 = 0$ gir $x = 2$, ikke $x = -2$.

### flervalg-3
- regel: definisjon

Finn den omvendte funksjonen $g$ til $f(x) = \frac{x + 1}{3}$.

- [x] $g(x) = 3x - 1$
  Riktig. $y = \frac{x + 1}{3}$ gir $x = 3y - 1$. Bytt navn: $g(x) = 3x - 1$.
- [ ] $g(x) = \frac{3}{x + 1}$
  Det er $\frac{1}{f(x)}$. Den omvendte funksjonen er ikke én delt på $f$. Løs $y = f(x)$ for $x$.
- [ ] $g(x) = \frac{x - 1}{3}$
  Du har bare byttet fortegnet på 1. Den omvendte funksjonen gjør operasjonene baklengs: gang med 3, og trekk så fra 1.
- [ ] $g(x) = 3x + 1$
  Fortegnsfeil. $3y = x + 1$ gir $x = 3y - 1$.

### flervalg-4
- regel: definisjon

$f(x) = e^x + 3$, $x \in \mathbb{R}$, har den omvendte funksjonen $g(x) = \ln(x - 3)$. Hva er $D_g$?

- [x] $\langle 3, \to\rangle$
  Riktig. $e^x$ tar alle positive verdier, så $V_f = \langle 3, \to\rangle$. $D_g = V_f$.
- [ ] $\mathbb{R}$
  $\mathbb{R}$ er $D_f$. Den blir verdimengden til $g$. $D_g$ er verdimengden til $f$.
- [ ] $\langle 0, \to\rangle$
  Det er verdimengden til $e^x$. Med $+3$ flyttes den opp: $V_f = \langle 3, \to\rangle$.
- [ ] $\langle -3, \to\rangle$
  Fortegnsfeil. $e^x + 3 > 3$, så verdimengden starter i 3.

### flervalg-5
- regel: definisjon

$f(x) = x^3 + 1$ har den omvendte funksjonen $g$. Hva er $g(9)$?

- [x] $2$
  Riktig. $g(9) = x$ betyr $f(x) = 9$. $x^3 + 1 = 9$ gir $x^3 = 8$, så $x = 2$.
- [ ] $730$
  Det er $f(9) = 9^3 + 1$. $g(9)$ er tallet $x$ som gir $f(x) = 9$.
- [ ] $\frac{1}{730}$
  Det er $\frac{1}{f(9)}$. Den omvendte funksjonen er ikke én delt på $f$.
- [ ] $8$
  $8$ er $x^3$. Du må ta tredjeroten: $x = \sqrt[3]{8} = 2$.

### flervalg-6
- regel: sammensetning

$f(x) = e^x$ og $g(x) = \ln x$ er omvendte funksjoner. Hvilket utsagn er riktig?

- [x] $\ln\left(e^x\right) = x$ for alle $x$, men $e^{\ln x} = x$ bare for $x > 0$.
  Riktig. $e^x$ er definert for alle $x$. $\ln x$ er bare definert for $x > 0$, så $e^{\ln x}$ finnes bare der.
- [ ] Begge likhetene gjelder for alle $x$.
  Du har glemt definisjonsmengden. $e^{\ln(-1)}$ finnes ikke, fordi $\ln(-1)$ ikke er definert.
- [ ] $\ln\left(e^x\right) = x$ bare for $x > 0$.
  $e^x > 0$ for alle $x$, så $\ln\left(e^x\right)$ er definert for alle $x$. Det er $e^{\ln x}$ som krever $x > 0$.
- [ ] $\ln\left(e^x\right) = e^{\ln x} = 1$
  Funksjonene opphever hverandre og gir $x$ tilbake, ikke 1. Det er $\ln e = 1$.

### flervalg-7
- regel: viktig-par

Løs likningen $e^x = -2$.

- [x] Likningen har ingen løsning.
  Riktig. $e^x > 0$ for alle $x$, så $e^x$ kan aldri bli $-2$.
- [ ] $x = \ln(-2)$
  $\ln$ er bare definert for positive tall, så $\ln(-2)$ finnes ikke.
- [ ] $x = -\ln 2$
  $e^{-\ln 2} = \frac{1}{2}$, ikke $-2$. Minustegnet foran $\ln$ gir en brøk, ikke et negativt tall.
- [ ] $x = \ln 2$
  $e^{\ln 2} = 2$, ikke $-2$. $e^x$ er alltid positiv.

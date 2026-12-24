---
tittel: Etterspørsel og pris
rekkefølge: 3
---
Etterspørselen sier hvor mange enheter kundene vil kjøpe til en gitt pris. Høyere pris gir som regel lavere etterspørsel, så inntekten har et toppunkt.

## Regler
- **Inntekt som funksjon av prisen** (etterspørsel $E(p)$): $$I(p) = p \cdot E(p)$$

  Etterspørselen $E(p)$ er hvor mange enheter kundene vil kjøpe når prisen er $p$. Inntekten er prisen ganger antallet som blir solgt. Her står $E$ for etterspørsel, ikke for enhetskostnad.

  Hvorfor inntekten har et toppunkt: med lav pris selger du mye, men tjener lite per enhet. Med høy pris tjener du mye per enhet, men selger lite. Et sted mellom gir den største inntekten.

  Eksempel: etterspørselen er $E(p) = 900 - 15p$ enheter per uke. Da er

  $$I(p) = p\left(900 - 15p\right) = 900p - 15p^2$$

  Med prisen $20$ kroner selges $E(20) = 600$ enheter, og inntekten er $I(20) = 12\,000$ kroner per uke.

  Vanlig feil: å bruke $E(p)$ som inntekt. $E(p)$ er et antall enheter, ikke et kronebeløp.
- **Pris som gir størst inntekt**: $$I'(p) = 0$$

  Den største inntekten finner du som et vanlig toppunkt: deriver $I(p)$ med hensyn på prisen, sett lik null og sjekk fortegnet.

  $I'(p)$ er hvor mye inntekten endrer seg når prisen øker med én krone. Er $I'(p) > 0$, lønner det seg å øke prisen. Er $I'(p) < 0$, lønner det seg å sette den ned.

  Eksempel: $I(p) = 900p - 15p^2$ gir

  $$I'(p) = 900 - 30p = 0 \;\Rightarrow\; p = 30$$

  $I'$ er positiv for $p < 30$ og negativ for $p > 30$, så det er et toppunkt. Prisen $30$ kroner gir størst inntekt: $I(30) = 13\,500$ kroner, med $E(30) = 450$ solgte enheter.

  Er $E(p)$ eksponentiell, trenger du produktregelen for å derivere $p \cdot E(p)$.

  Vanlig feil: å derivere etterspørselen i stedet for inntekten. $E'(p) = 0$ sier ingenting om største inntekt.
- **Fra etterspørsel til pris** (løs $x = E(p)$ for $p$): $$I(x) = p(x) \cdot x$$

  Kostnaden avhenger av hvor mange enheter du lager, $x$. For å kunne regne med både inntekt og kostnad må inntekten også være en funksjon av $x$. Da snur du etterspørselen: i stedet for «antall som funksjon av pris» får du «pris som funksjon av antall».

  Slik gjør du det: sett $x = E(p)$, løs likningen for $p$, og bruk $I(x) = p(x) \cdot x$.

  Eksempel: $x = 900 - 15p$ gir $15p = 900 - x$, altså

  $$p(x) = 60 - \frac{x}{15} \qquad I(x) = 60x - \frac{x^2}{15}$$

  Kontroll: $I'(x) = 60 - \frac{2x}{15} = 0$ gir $x = 450$, og $p(450) = 30$. Det er samme pris som vi fant med $I(p)$. De to måtene gir alltid samme svar.

  Vanlig feil: å bytte fortegn feil når du løser for $p$. Sett inn et tall og kontroller: $p(600)$ skal gi $20$, fordi $E(20) = 600$.

## Nøkkelpunkter
- Pass på hvilken variabel oppgaven bruker: $I(p)$ er inntekt som funksjon av pris, $I(x)$ som funksjon av antall.

  $I(p)$ og $I(x)$ beskriver den samme inntekten, men med ulik variabel. Derfor betyr de deriverte forskjellige ting. $I'(p)$ er endringen i inntekt per krone prisøkning. $I'(x)$ er grenseinntekten, endringen per ekstra solgte enhet.

  Slik gjør du det: les hva oppgaven gir og hva den spør etter. Svar med pris i kroner når den spør etter pris, og med antall når den spør etter antall.

  Eksempel: med $E(p) = 900 - 15p$ er $I'(p) = 900 - 30p$ og $I'(20) = 300$. Å øke prisen fra 20 til 21 kroner gir om lag 300 kroner mer i inntekt. Ved samme salg, $x = 600$, er $I'(x) = 60 - \frac{2 \cdot 600}{15} = -20$. Å selge én enhet til ved å senke prisen gir om lag 20 kroner mindre. Begge sier at prisen bør opp.

  Vanlig feil: å svare $x = 450$ når oppgaven spør hvilken pris som gir størst inntekt. Svaret er $p = 30$ kroner.
- Når både kostnad og etterspørsel er gitt, skriv prisen som funksjon av $x$ først. Da kan $O(x) = I(x) - K(x)$ maksimeres.

  Kostnaden $K(x)$ avhenger av antall enheter, mens etterspørselen gir antallet ut fra prisen. For å finne største overskudd må alt stå med samme variabel. Det enkleste er $x$.

  Slik gjør du det:

  1. Løs etterspørselen for $p$, så du får $p(x)$.
  2. Sett opp $O(x) = p(x) \cdot x - K(x)$.
  3. Løs $O'(x) = 0$ og sjekk fortegnet.
  4. Regn ut prisen $p(x)$ og overskuddet $O(x)$.

  Eksempel: $x = 1200 - 20p$ gir $p(x) = 60 - 0{,}05x$. Med $K(x) = 0{,}03x^2 + 12x + 1500$ blir

  $$O(x) = 60x - 0{,}05x^2 - 0{,}03x^2 - 12x - 1500 = -0{,}08x^2 + 48x - 1500$$

  $O'(x) = -0{,}16x + 48 = 0$ gir $x = 300$. Prisen er $p(300) = 45$ kroner, og overskuddet er $O(300) = 5700$ kroner.

  Vanlig feil: å blande $p$ og $x$ i samme uttrykk. Da kan du ikke derivere riktig.
- Sjekk at prisen ligger innenfor definisjonsmengden til modellen.

  En etterspørselsmodell gjelder bare for priser der den gir mening. Etterspørselen kan ikke være negativ, og modellen er ofte bare testet for et visst prisområde. Ligger toppunktet utenfor, er det ikke svaret.

  Slik gjør du det: finn toppunktet, sjekk at det ligger i definisjonsmengden, og se på endepunktene hvis det ikke gjør det.

  Eksempel: $E(p) = 900 - 15p$ gjelder bare for $p \in [10, 25]$. Toppunktet $p = 30$ ligger utenfor. $I'(p) = 900 - 30p$ er positiv på hele $[10, 25]$, så inntekten vokser hele veien. Største inntekt er i endepunktet:

  $$I(25) = 900 \cdot 25 - 15 \cdot 25^2 = 13\,125$$

  Prisen $25$ kroner gir størst inntekt innenfor modellen.

  Vanlig feil: å oppgi en pris der modellen gir negativ etterspørsel. Med $E(p) = 900 - 15p$ gir alle priser over 60 kroner et negativt antall.
- Regresjon på en tabell med pris og etterspørsel gir ofte en eksponentiell modell.

  Øker prisen med én krone, mister bedriften ofte en fast prosent av kundene, ikke et fast antall. Da avtar etterspørselen eksponentielt med prisen, og modellen blir $E(p) = a \cdot b^p$ med $0 < b < 1$.

  Slik gjør du det på del 2:

  1. Legg prisene og etterspørselen inn i et regneark.
  2. Velg eksponentiell regresjon og les av $a$ og $b$.
  3. Sjekk at kurven ligger nær punktene.
  4. Sett opp $I(p) = p \cdot E(p)$ og finn toppunktet med CAS.

  Eksempel: en tabell gir etterspørselen 668, 446, 298 og 199 enheter ved prisene 20, 40, 60 og 80 kroner. Eksponentiell regresjon gir $E(p) \approx 1000 \cdot 0{,}98^p$. Hver krone i prisøkning koster altså om lag $2\,\%$ av kundene. Da er $I(p) = 1000p \cdot 0{,}98^p$, og $I'(p) = 0$ gir $p = -\frac{1}{\ln 0{,}98} \approx 49{,}5$ kroner. Prisen ligger innenfor prisene i tabellen, så svaret bygger ikke på at modellen gjelder utenfor dataene.

  Vanlig feil: å velge lineær regresjon uten å se på punktene. Avtar etterspørselen med en fast faktor, bommer en rett linje for høye priser.

## Eksamensoppgaver
### eksamen-4: Pris som gir høyest inntekt
- eksamen: S2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 3a
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V26_LK20.pdf
- side: 24
- løsningsforslag: https://matematikk.net/side/S2_2026_v%C3%A5r_L%C3%98SNING
- regel: inntekt-som-funksjon-av-prisen, pris-som-gir-storst-inntekt

#### a)
Den ukentlige etterspørselen etter en vare er $$E(p) = 1200 - p^2, \qquad p \in [5, 30]$$ der $p$ er prisen i kroner per enhet. Bestem et uttrykk for inntekten $I(p)$. Hvilken pris gir høyest inntekt?

##### Hint
$I(p) = p \cdot E(p)$. Deriver og sett lik null.

##### Løsning
$$I(p) = p\left(1200 - p^2\right) = 1200p - p^3$$
$$I'(p) = 1200 - 3p^2 = 0 \quad\Rightarrow\quad p = 20$$
$I'(p) > 0$ for $p < 20$ og $I'(p) < 0$ for $p > 20$. Prisen 20 kroner gir høyest inntekt: $I(20) = 16\,000$ kroner per uke, med 800 solgte enheter.

##### Svar
[pris (kr)] tall: 20

## Øvingsoppgaver
### oving-2: Eksponentiell etterspørsel
- nivå: middels
- regel: inntekt-som-funksjon-av-prisen, pris-som-gir-storst-inntekt

#### a)
Etterspørselen etter en vare er $E(p) = 500e^{-0{,}02p}$ enheter når prisen er $p$ kroner. Hvilken pris gir størst inntekt, og hvor stor blir inntekten?

##### Hint
$I(p) = 500p\,e^{-0{,}02p}$. Bruk produktregelen og faktoriser.

##### Løsning
$$I'(p) = 500e^{-0{,}02p} + 500p \cdot \left(-0{,}02\right)e^{-0{,}02p} = 500e^{-0{,}02p}\left(1 - 0{,}02p\right)$$
$I'(p) = 0$ når $p = 50$, og $I'$ skifter fra positiv til negativ der.
$$I(50) = 25\,000\,e^{-1} \approx 9197$$
Prisen 50 kroner gir størst inntekt, omtrent 9197 kroner.

##### Svar
[pris (kr)] tall: 50
[inntekt (kr)] tall: 9197 ± 1

### oving-3: Fra etterspørsel til største overskudd
- nivå: vanskelig
- regel: fra-ettersporsel-til-pris

#### a)
Etterspørselen er $x = 1000 - 20p$, der $p$ er prisen i kroner. Kostnaden er $K(x) = 0{,}05x^2 + 10x + 2000$. Hvilken pris gir størst overskudd, og hvor stort blir overskuddet?

##### Hint
Løs etterspørselen for $p$, så du får $p(x)$. Sett opp $O(x) = p(x) \cdot x - K(x)$.

##### Løsning
$$x = 1000 - 20p \quad\Rightarrow\quad p(x) = 50 - 0{,}05x$$
$$O(x) = \left(50 - 0{,}05x\right)x - \left(0{,}05x^2 + 10x + 2000\right) = -0{,}1x^2 + 40x - 2000$$
$$O'(x) = -0{,}2x + 40 = 0 \quad\Rightarrow\quad x = 200$$
$$p(200) = 40 \qquad O(200) = -4000 + 8000 - 2000 = 2000$$
Prisen 40 kroner gir størst overskudd, 2000 kroner.

##### Svar
[pris (kr)] tall: 40
[overskudd (kr)] tall: 2000

## Flervalg
### flervalg-1
- regel: inntekt-som-funksjon-av-prisen

Etterspørselen er $E(p) = 900 - 15p$ enheter når prisen er $p$ kroner. Hva er inntekten $I(p)$?

- [x] $I(p) = 900p - 15p^2$
  Riktig. $I(p) = p \cdot E(p) = p(900 - 15p)$.
- [ ] $I(p) = 900 - 15p$
  Det er etterspørselen, et antall enheter. Inntekten er prisen ganger antallet.
- [ ] $I(p) = 900 - 30p$
  Det er $I'(p)$. Inntekten selv er $p \cdot E(p)$.
- [ ] $I(p) = 900p - 15p$
  Du har bare ganget det første leddet med $p$. Hele etterspørselen skal ganges med $p$.

### flervalg-2
- regel: pris-som-gir-storst-inntekt

Inntekten er $I(p) = 900p - 15p^2$, der $p$ er prisen i kroner. Hvilken pris gir størst inntekt?

- [x] $30$ kroner
  Riktig. $I'(p) = 900 - 30p = 0$ gir $p = 30$, og $I'$ går fra $+$ til $-$.
- [ ] $450$ kroner
  450 er antall solgte enheter ved prisen 30, $E(30)$. Oppgaven spør etter prisen.
- [ ] $60$ kroner
  Ved $p = 60$ er $E(60) = 0$, så ingen kjøper varen. Største inntekt finner du med $I'(p) = 0$.
- [ ] $13\,500$ kroner
  Det er den største inntekten, $I(30)$. Oppgaven spør etter prisen som gir den.

### flervalg-3
- regel: pris-som-gir-storst-inntekt

Etterspørselen er $E(p) = 1200 - p^2$ for $p \in [5, 30]$. Hvilken pris gir størst inntekt?

- [x] $p = 20$
  Riktig. $I(p) = 1200p - p^3$ gir $I'(p) = 1200 - 3p^2 = 0$, altså $p = 20$.
- [ ] $p = 0$
  Du har derivert etterspørselen. $E'(p) = -2p = 0$ sier ingenting om inntekten. Deriver $I(p) = p \cdot E(p)$.
- [ ] $p \approx 34{,}6$
  Der er $E(p) = 0$, så ingen kjøper varen. Prisen ligger også utenfor $[5, 30]$.
- [ ] $p = 800$
  800 er antall solgte enheter ved prisen 20. Oppgaven spør etter prisen.

### flervalg-4
- regel: inntekt-som-funksjon-av-prisen, pris-som-gir-storst-inntekt

Etterspørselen er $E(p) = 500e^{-0{,}02p}$. Hva er $I'(p)$?

- [x] $I'(p) = 500e^{-0{,}02p}\left(1 - 0{,}02p\right)$
  Riktig. $I(p) = 500p\,e^{-0{,}02p}$. Produktregelen gir $500e^{-0{,}02p} + 500p \cdot \left(-0{,}02\right)e^{-0{,}02p}$.
- [ ] $I'(p) = -10e^{-0{,}02p}$
  Det er $E'(p)$, den deriverte av etterspørselen. Deriver inntekten $I(p) = p \cdot E(p)$.
- [ ] $I'(p) = -10p\,e^{-0{,}02p}$
  Du har bare tatt med $u \cdot v'$. Leddet $u' \cdot v = 500e^{-0{,}02p}$ mangler.
- [ ] $I'(p) = 500e^{-0{,}02p}$
  Du har bare tatt med $u' \cdot v$. Leddet $u \cdot v' = -10p\,e^{-0{,}02p}$ mangler.

### flervalg-5
- regel: fra-ettersporsel-til-pris

Etterspørselen er $x = 900 - 15p$. Hva er prisen som funksjon av antall, $p(x)$?

- [x] $p(x) = 60 - \frac{x}{15}$
  Riktig. $15p = 900 - x$ gir $p = 60 - \frac{x}{15}$. Kontroll: $p(600) = 20$, og $E(20) = 600$.
- [ ] $p(x) = 60 + \frac{x}{15}$
  Du har byttet fortegn feil. Kontroll: $p(600)$ skal gi $20$, men denne formelen gir $100$.
- [ ] $p(x) = 900 - 15x$
  Du har bare byttet ut $p$ med $x$. Du må løse likningen $x = 900 - 15p$ for $p$.
- [ ] $p(x) = 60 - 15x$
  Du har delt $900$ på $15$, men ikke $x$. Begge leddene skal deles: $\frac{900 - x}{15}$.

### flervalg-6
- regel: fra-ettersporsel-til-pris

Etterspørselen er $x = 1000 - 20p$. Hva er inntekten som funksjon av antall, $I(x)$?

- [x] $I(x) = 50x - 0{,}05x^2$
  Riktig. $p(x) = 50 - 0{,}05x$, så $I(x) = p(x) \cdot x = 50x - 0{,}05x^2$.
- [ ] $I(x) = 1000x - 20x^2$
  Du har satt $x$ inn for $p$ i etterspørselen. Løs først $x = 1000 - 20p$ for $p$.
- [ ] $I(x) = 50 - 0{,}05x$
  Det er prisen $p(x)$. Inntekten er prisen ganger antall, $p(x) \cdot x$.
- [ ] $I(x) = 50x + 0{,}05x^2$
  Fortegnet er feil. Prisen synker når $x$ øker, så $p(x) = 50 - 0{,}05x$.

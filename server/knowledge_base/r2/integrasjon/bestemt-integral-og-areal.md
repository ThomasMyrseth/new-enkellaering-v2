---
tittel: Bestemt integral og areal
rekkefølge: 3
---
Når $f(x) \geq 0$, er $\int_a^b f(x)\,dx$ arealet mellom grafen og $x$-aksen. Arealet mellom to grafer er integralet av den øverste minus den nederste.

## Regler
- **Areal under en graf** ($f(x) \geq 0$ på $[a, b]$): $$A = \int_a^b f(x)\,dx$$

  Når grafen ligger over $x$-aksen, er integralet arealet mellom grafen og $x$-aksen fra $x = a$ til $x = b$. Det følger av riemannsummen. Hvert rektangel har høyde $f(x_i) \geq 0$ og bredde $\Delta x$, så summen er en tilnærming til arealet. Når $n \to \infty$, blir tilnærmingen eksakt.

  Slik gjør du det: Sjekk at $f(x) \geq 0$ på hele intervallet. Finn en antiderivert $F$, og regn ut $F(b) - F(a)$.

  Eksempel: Arealet under grafen til $f(x) = \sqrt{x}$ fra $x = 0$ til $x = 4$ er

  $$\int_0^4 \sqrt{x}\,dx = \Big[\frac{2}{3}x^{\frac{3}{2}}\Big]_0^4 = \frac{2}{3} \cdot 8 = \frac{16}{3}$$

  Vanlig feil: å bruke formelen uten å sjekke fortegnet. Ligger en del av grafen under $x$-aksen, gir integralet ikke arealet. Se nøkkelpunktet om nullpunkter.
- **Areal mellom to grafer** ($f(x) \geq g(x)$ på $[a, b]$): $$A = \int_a^b \big(f(x) - g(x)\big)\,dx$$

  Når grafen til $f$ ligger over grafen til $g$, er høyden av området i punktet $x$ lik $f(x) - g(x)$. Riemannsummen av disse høydene gir arealet mellom grafene. Formelen gjelder også når en av grafene, eller begge, ligger under $x$-aksen. Det er bare forskjellen mellom dem som teller.

  Grensene $a$ og $b$ er ofte skjæringspunktene mellom grafene.

  Eksempel: $f(x) = 2x$ og $g(x) = x^2$ skjærer hverandre der $x^2 = 2x$, altså i $x = 0$ og $x = 2$. For $x = 1$ er $f(1) = 2 > g(1) = 1$, så $f$ ligger øverst:

  $$A = \int_0^2 \left(2x - x^2\right)dx = \Big[x^2 - \frac{x^3}{3}\Big]_0^2 = 4 - \frac{8}{3} = \frac{4}{3}$$

  Vanlig feil: å trekke fra i feil rekkefølge. Da får du et negativt tall, men et areal er aldri negativt.
- **Funksjon fra den deriverte og ett punkt** ($f(x_0) = y_0$): $$f(x) = \int f'(x)\,dx \quad\text{der } C \text{ bestemmes av } f(x_0) = y_0$$

  Kjenner du $f'(x)$, gir integrasjon $f(x)$ bortsett fra en konstant $C$. Alle antideriverte har samme form, men grafene er forskjøvet loddrett i forhold til hverandre. Ett kjent punkt $(x_0, y_0)$ på grafen plukker ut den ene grafen som går gjennom punktet.

  Slik gjør du det: Integrer $f'(x)$ og ta med $+ C$. Sett inn $x = x_0$, og sett uttrykket lik $y_0$. Løs for $C$, og skriv opp $f(x)$. Samme metode bruker du når du finner posisjonen fra farten og startposisjonen.

  Eksempel: $f'(x) = 6x^2 - 2$ og $f(1) = 5$.

  $$f(x) = 2x^3 - 2x + C \qquad f(1) = 2 - 2 + C = 5 \;\Rightarrow\; C = 5$$

  Altså er $f(x) = 2x^3 - 2x + 5$. Sjekk: $f'(x) = 6x^2 - 2$ og $f(1) = 5$.

  Vanlig feil: å glemme $C$ og svare $f(x) = 2x^3 - 2x$. Da går grafen ikke gjennom punktet.

## Nøkkelpunkter
- Integralet blir negativt der grafen ligger under $x$-aksen. Arealet er da tallverdien, så del opp ved nullpunktene.

  Der $f(x) < 0$, har rektanglene i riemannsummen negativ høyde. Integralet blir da negativt, men arealet er positivt. Ligger grafen dels over og dels under $x$-aksen, kan positive og negative deler oppheve hverandre.

  Slik gjør du det: Finn nullpunktene til $f$ i intervallet. Del integralet opp ved dem. Regn ut hver del, og legg sammen tallverdiene.

  Eksempel: $f(x) = x^2 - 1$ på $[0, 2]$ har nullpunktet $x = 1$. Grafen ligger under $x$-aksen på $[0, 1]$ og over på $[1, 2]$:

  $$\int_0^1 \left(x^2 - 1\right)dx = -\frac{2}{3} \qquad \int_1^2 \left(x^2 - 1\right)dx = \frac{4}{3}$$

  Arealet er $\frac{2}{3} + \frac{4}{3} = 2$. Integralet over hele $[0, 2]$ er bare $-\frac{2}{3} + \frac{4}{3} = \frac{2}{3}$, og det er ikke arealet.

  Vanlig feil: å integrere over hele intervallet uten å dele opp ved nullpunktene.
- Areal mellom grafer: finn skjæringspunktene først, og sjekk hvilken graf som ligger øverst.

  Grensene for integralet er ofte ikke oppgitt. De er $x$-verdiene der grafene møtes. Mellom to skjæringspunkter bytter grafene ikke plass, så det holder å teste ett punkt i hvert delintervall.

  Slik gjør du det: Løs $f(x) = g(x)$. Velg en $x$-verdi mellom to skjæringspunkter, og regn ut begge funksjonsverdiene. Integrer den øverste minus den nederste. Har grafene tre eller flere skjæringspunkter, deler du opp og sjekker hvert delintervall for seg.

  Eksempel: $f(x) = x^3$ og $g(x) = x$ skjærer hverandre der $x^3 - x = 0$, altså i $x = -1$, $x = 0$ og $x = 1$. I $x = -\frac{1}{2}$ er $f = -\frac{1}{8}$ og $g = -\frac{1}{2}$, så $f$ ligger øverst. I $x = \frac{1}{2}$ ligger $g$ øverst. Da er

  $$A = \int_{-1}^{0} \left(x^3 - x\right)dx + \int_0^1 \left(x - x^3\right)dx = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$$

  Vanlig feil: å integrere $x^3 - x$ fra $-1$ til $1$ i ett. Da blir svaret $0$, fordi de to delene opphever hverandre.
- $\ln$-ledd dukker opp når du integrerer $\frac{1}{x}$. Skriv svaret eksakt, for eksempel $\frac{15}{2} - 8\ln 2$.

  En antiderivert til $\frac{1}{x}$ er $\ln|x|$. Derfor får du $\ln$-ledd når integranden har et ledd som $\frac{k}{x}$. Setter du inn grensene, får du verdier som $\ln 3$ og $\ln 1 = 0$. Slike tall er irrasjonale, så et desimaltall er bare en tilnærming. På del 1 skal du svare eksakt.

  Slik gjør du det: Bruk $\ln 1 = 0$ med en gang. Samle $\ln$-leddene og forenkle med logaritmereglene, for eksempel $\ln 4 = 2\ln 2$. Samle de rasjonale tallene for seg.

  Eksempel:

  $$\int_1^3 \left(x + \frac{2}{x}\right)dx = \Big[\frac{x^2}{2} + 2\ln x\Big]_1^3 = \left(\frac{9}{2} + 2\ln 3\right) - \frac{1}{2} = 4 + 2\ln 3$$

  Vanlig feil: å svare med et avrundet desimaltall, som $6{,}20$, når oppgaven ber om eksakt svar. Husk også tallverdien: skriv $\ln|x|$ når $x$ kan være negativ.

## Eksamensoppgaver
### eksamen-4: Finn f og et areal mellom grafer
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING
- regel: funksjon-fra-den-deriverte-og-ett-punkt, areal-mellom-to-grafer

#### a)
Om en funksjon $f$ vet du at den er definert for $x > 0$, at $f'(x) = \frac{3}{x^2}$, og at grafen går gjennom $(1, 2)$. Bestem $f(x)$.

##### Hint
Integrer $3x^{-2}$ og bruk punktet til å finne $C$.

##### Løsning
$$f(x) = \int 3x^{-2}\,dx = -\frac{3}{x} + C$$
$$f(1) = -3 + C = 2 \quad\Rightarrow\quad C = 5 \qquad f(x) = -\frac{3}{x} + 5$$

##### Svar
uttrykk: -3/x + 5

#### b)
Funksjonene $g(x) = x$ og $h(x) = -\frac{4}{x} + 5$ er gitt for $x > 0$. Finn arealet av området som er avgrenset av grafene til $g$ og $h$.

##### Hint
Løs $x = -\frac{4}{x} + 5$. Sjekk hvilken graf som ligger øverst mellom skjæringspunktene.

##### Løsning
$$x^2 - 5x + 4 = 0 \quad\Rightarrow\quad x = 1 \;\text{eller}\; x = 4$$
For $x = 2$ er $h(2) = 3 > g(2) = 2$, så $h$ ligger øverst.
$$A = \int_1^4 \left(5 - \frac{4}{x} - x\right)dx = \Big[5x - 4\ln x - \frac{x^2}{2}\Big]_1^4$$
$$= (20 - 4\ln 4 - 8) - \left(5 - 0 - \frac{1}{2}\right) = \frac{15}{2} - 8\ln 2$$

##### Svar
uttrykk: 15/2 - 8ln(2)

## Øvingsoppgaver
### oving-6: Areal under en parabel
- nivå: lett
- regel: areal-under-en-graf

#### a)
Finn arealet mellom grafen til $f(x) = x^2 + 1$ og $x$-aksen fra $x = 0$ til $x = 3$.

##### Hint
$f(x) > 0$ overalt, så arealet er integralet.

##### Løsning
$$\int_0^3 \left(x^2 + 1\right)dx = \Big[\frac{x^3}{3} + x\Big]_0^3 = 9 + 3 = 12$$

##### Svar
tall: 12

### oving-7: Fundamentalteoremet baklengs
- nivå: middels

#### a)
La $F(x) = \int_0^x e^{t^2}\,dt$. Bestem $F'(x)$ og $F(0)$, og forklar hvorfor $F$ er voksende.

##### Hint
Bruk den andre formen av analysens fundamentalteorem.

##### Løsning
$$F'(x) = e^{x^2} \qquad F(0) = \int_0^0 e^{t^2}\,dt = 0$$
$F'(x) = e^{x^2} > 0$ for alle $x$, så $F$ er voksende. Vi trenger ikke kjenne en formel for $F$ for å se dette.

## Flervalg
### flervalg-1
- regel: areal-under-en-graf

Finn arealet under grafen til $f(x) = 3x^2 + 1$ fra $x = 0$ til $x = 2$.

- [x] $10$
  Riktig. $\Big[x^3 + x\Big]_0^2 = 8 + 2 = 10$.
- [ ] $13$
  Det er $f(2)$, funksjonsverdien. Du må integrere og regne ut $F(2) - F(0)$.
- [ ] $12$
  Du har derivert i stedet for å integrere: $f'(x) = 6x$ gir $12 - 0$.
- [ ] $8$
  Du har glemt leddet $1$. Det gir $x$ i den antideriverte.

### flervalg-2
- regel: areal-under-en-graf

Finn arealet mellom grafen til $f(x) = x^2 - 4$ og $x$-aksen fra $x = 0$ til $x = 3$.

- [x] $\frac{23}{3}$
  Riktig. Nullpunktet er $x = 2$. $\int_0^2 f\,dx = -\frac{16}{3}$ og $\int_2^3 f\,dx = \frac{7}{3}$, så arealet er $\frac{16}{3} + \frac{7}{3} = \frac{23}{3}$.
- [ ] $-3$
  Du har integrert over hele intervallet i ett. Et areal er aldri negativt. Del opp ved nullpunktet $x = 2$.
- [ ] $3$
  Du har tatt tallverdien av hele integralet. Delene over og under $x$-aksen opphever hverandre delvis. Del opp ved $x = 2$.
- [ ] $\frac{16}{3}$
  Det er bare delen under $x$-aksen. Ta med delen fra 2 til 3 også.

### flervalg-3
- regel: areal-mellom-to-grafer

Finn arealet mellom grafene til $f(x) = 4 - x^2$ og $g(x) = x + 2$.

- [x] $\frac{9}{2}$
  Riktig. Grafene skjærer i $x = -2$ og $x = 1$, og $f$ ligger øverst. $\int_{-2}^1 \left(2 - x - x^2\right)dx = \frac{9}{2}$.
- [ ] $-\frac{9}{2}$
  Du har regnet $g - f$. Den øverste grafen skal stå først, og et areal er aldri negativt.
- [ ] $9$
  Det er arealet under $f$ fra $-2$ til $1$. Du har glemt å trekke fra $g$.
- [ ] $\frac{7}{6}$
  Du har brukt $0$ som nedre grense. Grensene er skjæringspunktene $x = -2$ og $x = 1$.

### flervalg-4
- regel: areal-mellom-to-grafer

Finn arealet mellom grafene til $f(x) = x^3$ og $g(x) = x$ fra $x = -1$ til $x = 1$.

- [x] $\frac{1}{2}$
  Riktig. Grafene bytter plass i $x = 0$. Hver del har areal $\frac{1}{4}$, så arealet er $\frac{1}{2}$.
- [ ] $0$
  Du har integrert i ett. De to delene opphever hverandre. Del opp i $x = 0$.
- [ ] $\frac{1}{4}$
  Det er bare den ene delen. Arealet fra $-1$ til $0$ skal også med.
- [ ] $-\frac{1}{2}$
  Du har trukket fra i feil rekkefølge på begge delene. Sjekk hvilken graf som ligger øverst på hver side av $x = 0$.

### flervalg-5
- regel: funksjon-fra-den-deriverte-og-ett-punkt

$f'(x) = 4x - 3$ og $f(2) = 5$. Hva er $f(x)$?

- [x] $f(x) = 2x^2 - 3x + 3$
  Riktig. $f(x) = 2x^2 - 3x + C$ og $f(2) = 8 - 6 + C = 5$ gir $C = 3$.
- [ ] $f(x) = 2x^2 - 3x$
  Du har glemt $C$. Da er $f(2) = 2$, og grafen går ikke gjennom punktet.
- [ ] $f(x) = 2x^2 - 3x + 5$
  Du har satt $C = 5$ direkte. Sett inn $x = 2$ og løs $2 + C = 5$.
- [ ] $f(x) = 2x^2 - 3x - 3$
  Fortegnsfeil da du løste for $C$. $2 + C = 5$ gir $C = 3$.

### flervalg-6
- regel: funksjon-fra-den-deriverte-og-ett-punkt

$f'(x) = \frac{2}{x}$ for $x > 0$, og $f(1) = 3$. Hva er $f(x)$?

- [x] $f(x) = 2\ln x + 3$
  Riktig. $f(x) = 2\ln x + C$, og $f(1) = 0 + C = 3$ fordi $\ln 1 = 0$.
- [ ] $f(x) = 2\ln x$
  Du har glemt $C$. Da er $f(1) = 0$, ikke 3.
- [ ] $f(x) = -\frac{2}{x^2} + 5$
  Du har derivert $\frac{2}{x}$ i stedet for å integrere. En antiderivert til $\frac{1}{x}$ er $\ln x$.
- [ ] $f(x) = 2\ln x + 1$
  Du har brukt $\ln 1 = 1$. Riktig er $\ln 1 = 0$, så $C = 3$.

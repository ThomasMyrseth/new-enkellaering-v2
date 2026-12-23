---
tittel: Bestemt integral og areal
rekkefølge: 2
---
Det bestemte integralet $\int_a^b f(x)\,dx$ er et tall. Når $f(x) \geq 0$ på $[a, b]$, er det arealet mellom grafen og $x$-aksen. Analysens fundamentalteorem gjør at vi kan regne det ut med en antiderivert.

## Regler
- **Analysens fundamentalteorem** ($F' = f$): $$\int_a^b f(x)\,dx = \Big[F(x)\Big]_a^b = F(b) - F(a)$$

  Et bestemt integral regner du ut med en antiderivert $F$. Sett inn øvre grense $b$, sett inn nedre grense $a$, og trekk fra. Svaret er et tall, ikke en funksjon.

  Hvorfor: $f = F'$ er vekstfarten til $F$. Legger du sammen all veksten fra $a$ til $b$, får du den totale endringen i $F$. Den er $F(b) - F(a)$.

  Bruk teoremet på alle bestemte integraler, også i praktiske oppgaver der du skal finne en samlet endring.

  Eksempel: grensekostnaden er $K'(x) = 0{,}02x + 20$ kroner per enhet. Økningen i kostnad når produksjonen går fra 100 til 200 enheter, er

  $$\int_{100}^{200} \left(0{,}02x + 20\right)dx = \Big[0{,}01x^2 + 20x\Big]_{100}^{200} = 4400 - 2100 = 2300$$

  Kostnaden øker altså med $2300$ kroner.

  Vanlig feil: å glemme parentes rundt $F(a)$. Står det $F(a) = -2 + C$, må du trekke fra hele uttrykket: $-(-2 + C)$.
- **Areal under en graf** ($f(x) \geq 0$ på $[a, b]$): $$A = \int_a^b f(x)\,dx$$

  Ligger grafen over $x$-aksen på hele $[a, b]$, er integralet lik arealet mellom grafen, $x$-aksen og de loddrette linjene $x = a$ og $x = b$.

  Hvorfor: del området i tynne rektangler med bredde $\Delta x$ og høyde $f(x)$. Hvert rektangel har areal $f(x) \cdot \Delta x$. Summen av dem nærmer seg integralet når rektanglene blir smalere. Tegnet $\int$ er en strukket S for «sum».

  Bruk regelen når oppgaven spør etter et areal og du har sjekket at $f(x) \geq 0$ på intervallet.

  Eksempel: arealet under $f(x) = x^2$ fra $0$ til $2$ er

  $$A = \int_0^2 x^2\,dx = \Big[\frac{x^3}{3}\Big]_0^2 = \frac{8}{3} \approx 2{,}67$$

  Vanlig feil: å bruke regelen uten å sjekke fortegnet til $f$. Ligger en del av grafen under $x$-aksen, gir integralet ikke arealet.
- **Areal mellom to grafer** ($f(x) \geq g(x)$ på $[a, b]$): $$A = \int_a^b \big(f(x) - g(x)\big)\,dx$$

  Arealet mellom to grafer er arealet under den øverste grafen minus arealet under den nederste. Integranden er derfor «øverst minus nederst», $f(x) - g(x)$.

  Hvorfor: høyden av en tynn stripe mellom grafene er $f(x) - g(x)$. Den er positiv når $f$ ligger øverst. Regelen virker derfor også når begge grafene ligger under $x$-aksen.

  Bruk regelen når et område er avgrenset av to grafer. Er grensene ikke gitt, er de skjæringspunktene mellom grafene.

  Eksempel: $f(x) = e^x$ ligger over $g(x) = x$ for alle $x$. Arealet mellom dem fra $0$ til $1$ er

  $$A = \int_0^1 \left(e^x - x\right)dx = \Big[e^x - \frac{x^2}{2}\Big]_0^1 = \left(e - \frac{1}{2}\right) - 1 = e - \frac{3}{2} \approx 1{,}22$$

  Vanlig feil: å trekke den øverste fra den nederste. Da blir svaret negativt.

## Nøkkelpunkter
- Konstanten $C$ forsvinner i et bestemt integral, fordi den trekkes fra seg selv.

  I et bestemt integral setter du inn begge grensene i den samme antideriverte og trekker fra. Konstanten $C$ kommer med i begge leddene og forsvinner derfor:

  $$\Big[F(x) + C\Big]_a^b = \big(F(b) + C\big) - \big(F(a) + C\big) = F(b) - F(a)$$

  Derfor kan du bruke den enkleste antideriverte, med $C = 0$.

  Eksempel: $\int_0^2 2x\,dx$ gir $\big(4 + C\big) - \big(0 + C\big) = 4$. Med $C = 0$ blir det $4 - 0 = 4$, det samme svaret.

  Unntaket er når $C$ er en ukjent i selve integranden, som når $f(x) = \frac{2}{x^2} + C$. Da er $C$ en del av funksjonen, ikke en integrasjonskonstant, og den forsvinner ikke.

  Vanlig feil: å skrive $+\,C$ i svaret på et bestemt integral. Svaret skal være et tall.
- Når grafen ligger under $x$-aksen, blir integralet negativt. Arealet er da tallverdien.

  Under $x$-aksen er $f(x)$ negativ. Da blir hvert lite rektangel $f(x) \cdot \Delta x$ negativt, og integralet blir negativt. Et areal er alltid positivt, så du må ta tallverdien.

  Krysser grafen $x$-aksen inne i intervallet, må du dele opp:

  1. Finn nullpunktene til $f$ i intervallet.
  2. Integrer over hver del for seg.
  3. Ta tallverdien av hver del og legg sammen.

  Eksempel: $f(x) = x^2 - 4$ på $[0, 3]$ har nullpunkt i $x = 2$. Da er

  $$\int_0^2 \left(x^2 - 4\right)dx = -\frac{16}{3} \qquad \int_2^3 \left(x^2 - 4\right)dx = \frac{7}{3}$$

  Arealet er $\frac{16}{3} + \frac{7}{3} = \frac{23}{3} \approx 7{,}67$.

  Vanlig feil: å integrere fra $0$ til $3$ i ett. Det gir $-\frac{16}{3} + \frac{7}{3} = -3$, fordi delene over og under aksen nuller hverandre delvis ut.
- Areal mellom grafer: finn skjæringspunktene først, og sjekk hvilken graf som ligger øverst.

  Er grensene ikke gitt, er det skjæringspunktene som avgrenser området. Du må også vite hvilken graf som ligger øverst, for integranden er «øverst minus nederst».

  Slik gjør du det:

  1. Løs $f(x) = g(x)$. Løsningene er grensene.
  2. Sett inn et tall mellom grensene i begge funksjonene. Den største verdien hører til den øverste grafen.
  3. Integrer «øverst minus nederst» mellom grensene.

  Eksempel: $f(x) = 4 - x^2$ og $g(x) = x + 2$. Likningen $4 - x^2 = x + 2$ gir $x^2 + x - 2 = 0$, altså $x = -2$ og $x = 1$. For $x = 0$ er $f(0) = 4$ og $g(0) = 2$, så $f$ ligger øverst:

  $$A = \int_{-2}^{1} \left(2 - x - x^2\right)dx = \Big[2x - \frac{x^2}{2} - \frac{x^3}{3}\Big]_{-2}^{1} = \frac{7}{6} + \frac{10}{3} = \frac{9}{2}$$

  Vanlig feil: å bruke bare én grense fra oppgaven. Krysser grafene hverandre flere ganger, må du dele opp ved hvert skjæringspunkt.
- En opplysning om et areal kan brukes til å bestemme en ukjent konstant, akkurat som et punkt.

  Et areal er et tall. Inneholder funksjonen en ukjent konstant, blir integralet et uttrykk med den konstanten. Setter du uttrykket lik det oppgitte arealet, får du en likning. Det er samme idé som når et punkt bestemmer $C$.

  Slik gjør du det:

  1. Sett opp integralet med den ukjente konstanten.
  2. Regn ut integralet. Svaret er et uttrykk i konstanten.
  3. Sett uttrykket lik arealet og løs likningen.

  Eksempel: grafen til $f(x) = a\,x(4 - x)$ og $x$-aksen avgrenser et område med areal $16$. For $a > 0$ ligger grafen over $x$-aksen mellom $0$ og $4$:

  $$\int_0^4 a\left(4x - x^2\right)dx = a\Big[2x^2 - \frac{x^3}{3}\Big]_0^4 = \frac{32}{3}a$$

  $\frac{32}{3}a = 16$ gir $a = \frac{3}{2}$.

  Vanlig feil: å glemme å sjekke at området ligger over $x$-aksen. Ellers er integralet minus arealet.
- Se figuren [Areal under grafen](kb:s2/integrasjon/figur/areal-under-graf) for hvordan arealet vokser med øvre grense.

  Figuren viser grafen til $f(x) = x^2$ og det skraverte området under den fra $0$ til en øvre grense $b$. Med glideren endrer du $b$ fra $0{,}5$ til $3$. Figuren viser arealet

  $$A(b) = \int_0^b x^2\,dx = \frac{b^3}{3}$$

  Slik bruker du den: gjett arealet før du drar, og sjekk etterpå. For $b = 1$ er arealet om lag $0{,}33$, for $b = 2$ om lag $2{,}67$ og for $b = 3$ er det $9$. Dobler du $b$ fra $1$ til $2$, blir arealet åtte ganger så stort.

  Hvorfor vokser arealet raskere og raskere? Når du flytter $b$ litt til høyre, kommer det til en tynn stripe med høyde $f(b) = b^2$. Derfor er $A'(b) = b^2 = f(b)$. Det er innholdet i analysens fundamentalteorem: arealet vokser like fort som grafen er høy.

  Vanlig feil: å tro at arealet vokser jevnt med $b$. Det gjør det bare når grafen er vannrett.

## Eksamensoppgaver
### eksamen-2: Finn f ut fra f′ og et areal
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: analysens-fundamentalteorem, areal-under-en-graf

#### a)
Bestem et uttrykk for $f$ når du vet at

- $f'(x) = -\frac{4}{x^3}$
- arealet av området mellom grafen til $f$, $x$-aksen og linjene $x = 1$ og $x = 2$ er $\frac{3}{2}$, og området ligger over $x$-aksen.

##### Hint
Integrer $f'$ for å finne $f$ med en ukjent konstant $C$. Bruk så arealet til å bestemme $C$.

##### Løsning
$$f(x) = \int -4x^{-3}\,dx = 2x^{-2} + C = \frac{2}{x^2} + C$$
Området ligger over $x$-aksen, så arealet er integralet:
$$\int_1^2 \left(\frac{2}{x^2} + C\right)dx = \Big[-\frac{2}{x} + Cx\Big]_1^2 = (-1 + 2C) - (-2 + C) = 1 + C$$
$$1 + C = \frac{3}{2} \quad\Rightarrow\quad C = \frac{1}{2}$$
$$f(x) = \frac{2}{x^2} + \frac{1}{2}$$

##### Svar
uttrykk: 2/x^2 + 1/2

## Øvingsoppgaver
### oving-3: Bestemt integral med logaritme
- nivå: middels
- regel: analysens-fundamentalteorem

#### a)
Regn ut $$\int_1^e \frac{2}{x}\,dx$$

##### Hint
En antiderivert til $\frac{2}{x}$ er $2\ln x$ når $x > 0$.

##### Løsning
$$\int_1^e \frac{2}{x}\,dx = \Big[2\ln x\Big]_1^e = 2\ln e - 2\ln 1 = 2 \cdot 1 - 0 = 2$$

##### Svar
tall: 2

### oving-4: Areal mellom to grafer
- nivå: vanskelig
- regel: areal-mellom-to-grafer

#### a)
Finn arealet av området mellom grafene til $f(x) = x^2$ og $g(x) = 2x$.

##### Hint
Løs $x^2 = 2x$ for å finne grensene. Sjekk hvilken graf som ligger øverst mellom dem.

##### Løsning
$x^2 = 2x$ gir $x = 0$ og $x = 2$. Mellom disse er $2x \geq x^2$, så
$$A = \int_0^2 \left(2x - x^2\right)dx = \Big[x^2 - \frac{x^3}{3}\Big]_0^2 = 4 - \frac{8}{3} = \frac{4}{3}$$

##### Svar
uttrykk: 4/3

## Flervalg
### flervalg-1
- regel: analysens-fundamentalteorem

Regn ut $\int_1^3 2x\,dx$.

- [x] $8$
  Riktig. $\Big[x^2\Big]_1^3 = 9 - 1 = 8$.
- [ ] $9$
  Du har bare satt inn den øvre grensen. Du må også trekke fra $F(1) = 1$.
- [ ] $8 + C$
  I et bestemt integral forsvinner $C$, fordi den trekkes fra seg selv. Svaret er et tall.
- [ ] $4$
  Du har satt grensene inn i $f(x) = 2x$. De skal settes inn i den antideriverte $F(x) = x^2$.

### flervalg-2
- regel: analysens-fundamentalteorem

Regn ut $\int_1^2 \left(3x^2 - 2\right)dx$.

- [x] $5$
  Riktig. $\Big[x^3 - 2x\Big]_1^2 = (8 - 4) - (1 - 2) = 4 - (-1) = 5$.
- [ ] $1$
  Du har glemt parentesen rundt $F(1)$. Du må trekke fra hele $F(1) = -1$, og $4 - (-1) = 5$.
- [ ] $4$
  Det er bare $F(2)$. Du må også trekke fra $F(1) = -1$.
- [ ] $9$
  Du har satt grensene inn i integranden: $f(2) - f(1) = 10 - 1$. De skal settes inn i den antideriverte $x^3 - 2x$.

### flervalg-3
- regel: areal-under-en-graf

Hva er arealet under grafen til $f(x) = x^2 + 1$ fra $x = 0$ til $x = 3$?

- [x] $12$
  Riktig. $f(x) > 0$, så arealet er $\Big[\frac{x^3}{3} + x\Big]_0^3 = 9 + 3 = 12$.
- [ ] $10$
  Det er funksjonsverdien $f(3)$. Arealet finner du med integralet.
- [ ] $30$
  Du har glemt å dele på den nye eksponenten. En antiderivert til $x^2$ er $\frac{x^3}{3}$, ikke $x^3$.
- [ ] $9$
  Du har glemt å integrere leddet $1$. $\int 1\,dx = x$, som gir $3$ ekstra.

### flervalg-4
- regel: areal-under-en-graf

Grafen til $f(x) = x^2 - 4$ krysser $x$-aksen i $x = 2$. Der er $\int_0^2 f(x)\,dx = -\frac{16}{3}$ og $\int_2^3 f(x)\,dx = \frac{7}{3}$. Hva er arealet mellom grafen og $x$-aksen fra $x = 0$ til $x = 3$?

- [x] $\frac{23}{3}$
  Riktig. Ta tallverdien av hver del og legg sammen: $\frac{16}{3} + \frac{7}{3} = \frac{23}{3}$.
- [ ] $-3$
  Du har integrert fra $0$ til $3$ i ett. Da nuller delene over og under aksen hverandre delvis ut.
- [ ] $3$
  Du har tatt tallverdien av $\int_0^3 f(x)\,dx = -3$. Du må ta tallverdien av hver del for seg.
- [ ] $\frac{16}{3}$
  Det er bare delen under $x$-aksen. Delen fra $2$ til $3$, med areal $\frac{7}{3}$, kommer i tillegg.

### flervalg-5
- regel: areal-mellom-to-grafer

Grafene til $f(x) = 3x$ og $g(x) = x^2$ skjærer hverandre i $x = 0$ og $x = 3$. Hva er arealet mellom grafene?

- [x] $\frac{9}{2}$
  Riktig. $f$ ligger øverst, så $A = \int_0^3 \left(3x - x^2\right)dx = \frac{27}{2} - 9 = \frac{9}{2}$.
- [ ] $-\frac{9}{2}$
  Du har tatt nederst minus øverst. Et areal er aldri negativt. Integranden er $f(x) - g(x)$ når $f$ ligger øverst.
- [ ] $\frac{27}{2}$
  Det er bare arealet under $f$. Du må trekke fra arealet under $g$.
- [ ] $9$
  Det er bare arealet under $g$. Arealet mellom grafene er arealet under den øverste minus arealet under den nederste.

### flervalg-6
- regel: areal-mellom-to-grafer

Hvilket integral gir arealet av området mellom grafene til $f(x) = x^2$ og $g(x) = x + 2$?

- [x] $\int_{-1}^{2} \left(x + 2 - x^2\right)dx$
  Riktig. $x^2 = x + 2$ gir $(x + 1)(x - 2) = 0$, altså $x = -1$ og $x = 2$. For $x = 0$ er $g(0) = 2 > f(0) = 0$, så $g$ ligger øverst.
- [ ] $\int_{-1}^{2} \left(x^2 - x - 2\right)dx$
  Grensene er riktige, men du har tatt nederst minus øverst. Det gir et negativt tall.
- [ ] $\int_{-2}^{1} \left(x + 2 - x^2\right)dx$
  Du har fått feil fortegn på skjæringspunktene. $x^2 - x - 2 = (x + 1)(x - 2)$, så grensene er $-1$ og $2$.
- [ ] $\int_0^2 \left(x + 2 - x^2\right)dx$
  Den nedre grensen skal være et skjæringspunkt, ikke $0$. Løs $x^2 = x + 2$ for å finne begge grensene.

### flervalg-7
- regel: areal-under-en-graf, analysens-fundamentalteorem

Grafen til $f(x) = a\,x(3 - x)$, $a > 0$, og $x$-aksen avgrenser et område med areal $9$. Bestem $a$.

- [x] $a = 2$
  Riktig. $\int_0^3 a\left(3x - x^2\right)dx = a\left(\frac{27}{2} - 9\right) = \frac{9}{2}a$, og $\frac{9}{2}a = 9$ gir $a = 2$.
- [ ] $a = \frac{1}{2}$
  Du har delt feil vei. $\frac{9}{2}a = 9$ gir $a = 9 \cdot \frac{2}{9} = 2$.
- [ ] $a = 9$
  Du har satt $a$ lik arealet. Regn først ut integralet. Det blir $\frac{9}{2}a$.
- [ ] $a = \frac{81}{2}$
  Du har ganget arealet med $\frac{9}{2}$. Du skal dele: $a = 9 : \frac{9}{2} = 2$.

---
tittel: Antiderivert og ubestemt integral
rekkefølge: 1
---
En antiderivert til $f$ er en funksjon $F$ der $F'(x) = f(x)$. Det ubestemte integralet $\int f(x)\,dx = F(x) + C$ samler alle antideriverte.

## Regler
- **Potensregelen** ($n \neq -1$): $$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C$$

  Integrasjon er derivasjon baklengs. For en potens av $x$ øker du eksponenten med $1$ og deler på den nye eksponenten. Til slutt legger du til konstanten $C$.

  Hvorfor: deriverer du svaret, får du tilbake integranden:

  $$\left(\frac{x^{n+1}}{n+1}\right)' = \frac{(n + 1)\,x^n}{n + 1} = x^n$$

  Regelen gjelder for alle $n$ unntatt $-1$, fordi da ville vi delt på null. Skriv røtter som potenser først, for eksempel $\sqrt{x} = x^{\frac{1}{2}}$.

  Eksempel: grensekostnaden er $K'(x) = 0{,}02x + 20$. Da er

  $$K(x) = \int \left(0{,}02x + 20\right)dx = 0{,}01x^2 + 20x + C$$

  Her er $C$ de faste kostnadene, altså $K(0)$.

  Vanlig feil: å gange med den nye eksponenten i stedet for å dele. $\int x^2\,dx$ er $\frac{x^3}{3}$, ikke $3x^3$.
- **Tilfellet $n = -1$**: $$\int \frac{1}{x}\,dx = \ln|x| + C$$

  Potensregelen virker ikke for $\frac{1}{x} = x^{-1}$, fordi den ville gitt $\frac{x^0}{0}$. Her er svaret i stedet den naturlige logaritmen.

  Hvorfor: for $x > 0$ er $(\ln x)' = \frac{1}{x}$. For $x < 0$ er $\left(\ln(-x)\right)' = \frac{-1}{-x} = \frac{1}{x}$. Begge tilfellene dekkes av $\ln|x|$. I S2 er ofte $x > 0$, og da kan du skrive $\ln x$.

  Bruk regelen på ledd der $x$ står alene i nevneren.

  Eksempel:

  $$\int \left(2 + \frac{5}{x}\right)dx = 2x + 5\ln|x| + C$$

  Sjekk: $\left(2x + 5\ln|x|\right)' = 2 + \frac{5}{x}$.

  Vanlig feil: å bruke regelen på $\frac{1}{x^2}$. Det er $x^{-2}$, og potensregelen gir $\int x^{-2}\,dx = -x^{-1} + C = -\frac{1}{x} + C$.
- **Eksponentialfunksjoner** ($k \neq 0$): $$\int e^{kx}\,dx = \frac{1}{k}e^{kx} + C$$

  Når du deriverer $e^{kx}$, kommer $k$ ned som en faktor. Når du integrerer, må du derfor dele på $k$ for å oppheve den faktoren.

  Hvorfor: $\left(\frac{1}{k}e^{kx}\right)' = \frac{1}{k} \cdot k\,e^{kx} = e^{kx}$.

  Bruk regelen i vekstmodeller, for eksempel når du skal finne samlet mengde ut fra en vekstfart.

  Eksempel:

  $$\int 6e^{0{,}5x}\,dx = 6 \cdot \frac{1}{0{,}5}e^{0{,}5x} + C = 12e^{0{,}5x} + C$$

  Med negativ $k$ blir svaret negativt: $\int 100e^{-0{,}2t}\,dt = -500e^{-0{,}2t} + C$.

  Vanlig feil: å gange med $k$ i stedet for å dele. Det gir $3e^{0{,}5x}$ i eksempelet, og den deriverte av det er bare $1{,}5e^{0{,}5x}$.
- **Konstant faktor og sum**: $$\int \big(a\,f(x) + b\,g(x)\big)\,dx = a\int f(x)\,dx + b\int g(x)\,dx$$

  Du kan integrere en sum ledd for ledd. En konstant faktor kan du flytte utenfor integraltegnet. Det følger av at de samme reglene gjelder for derivasjon.

  Bruk regelen hver gang integranden er en sum av kjente ledd, for eksempel et polynom eller et polynom pluss eksponentialledd. Du trenger bare én $C$ til slutt, fordi flere konstanter kan slås sammen.

  Eksempel:

  $$\int \left(4e^{2x} - 3x^2 + 5\right)dx = 4 \cdot \frac{1}{2}e^{2x} - x^3 + 5x + C = 2e^{2x} - x^3 + 5x + C$$

  Vanlig feil: å tro at et produkt kan deles opp på samme måte. $\int x\,e^x\,dx$ er ikke $\frac{x^2}{2} \cdot e^x$. Deriverer du $\frac{x^2}{2}e^x$, får du $\left(x + \frac{x^2}{2}\right)e^x$, ikke $x\,e^x$.
- **Telleren er den deriverte av nevneren**: $$\int \frac{u'(x)}{u(x)}\,dx = \ln|u(x)| + C$$

  Står den deriverte av nevneren i telleren, er integralet $\ln$ av nevneren. Det er kjerneregelen baklengs.

  Hvorfor: kjerneregelen gir $\left(\ln|u(x)|\right)' = \frac{1}{u(x)} \cdot u'(x) = \frac{u'(x)}{u(x)}$.

  Bruk regelen på brøker der nevneren er et uttrykk i $x$ og telleren ligner den deriverte av nevneren.

  Eksempel: i $\int \frac{2x}{x^2 + 1}\,dx$ er $u = x^2 + 1$ og $u' = 2x$:

  $$\int \frac{2x}{x^2 + 1}\,dx = \ln\left(x^2 + 1\right) + C$$

  Absoluttverditegnet kan sløyfes fordi $x^2 + 1$ alltid er positiv. Mangler en konstant faktor, justerer du: $\int \frac{x}{x^2 + 1}\,dx = \frac{1}{2}\ln\left(x^2 + 1\right) + C$.

  Vanlig feil: å bruke regelen når telleren ikke er den deriverte. $\int \frac{1}{x^2 + 1}\,dx$ er ikke $\ln\left(x^2 + 1\right) + C$.

## Nøkkelpunkter
- Sjekk alltid svaret ved å derivere det: du skal få tilbake integranden.

  Integrasjon og derivasjon er motsatte operasjoner. Deriverer du svaret, skal du få tilbake funksjonen som stod under integraltegnet. Den kalles integranden. Det tar kort tid og fanger de fleste feil.

  Slik gjør du det:

  1. Integrer.
  2. Deriver svaret ledd for ledd. $C$ forsvinner.
  3. Sammenlign med integranden. Er de ulike, er integralet feil.

  Eksempel: en elev skriver $\int 6e^{0{,}5x}\,dx = 3e^{0{,}5x} + C$. Sjekk: $\left(3e^{0{,}5x}\right)' = 1{,}5e^{0{,}5x}$. Det er ikke $6e^{0{,}5x}$, så svaret er feil. Riktig svar er $12e^{0{,}5x} + C$, fordi $\left(12e^{0{,}5x}\right)' = 6e^{0{,}5x}$.

  Vanlig feil: å hoppe over sjekken på del 1, der det ikke finnes CAS å kontrollere med.
- Konstanten $C$ hører med i alle ubestemte integraler.

  Den deriverte av en konstant er $0$. Derfor har en funksjon uendelig mange antideriverte. De skiller seg bare med en konstant. Grafene deres er like, men forskjøvet loddrett. $C$ står for alle disse på en gang.

  Eksempel: $x^2$, $x^2 + 5$ og $x^2 - 3$ har alle den deriverte $2x$. Derfor er

  $$\int 2x\,dx = x^2 + C$$

  I økonomi har $C$ ofte en tolkning. Finner du kostnaden $K(x)$ fra grensekostnaden $K'(x)$, er $C = K(0)$ de faste kostnadene.

  I et bestemt integral forsvinner $C$, fordi den trekkes fra seg selv. Der kan du droppe den.

  Vanlig feil: å glemme $+\,C$ i et ubestemt integral. Da har du bare oppgitt én av de antideriverte.
- Når du kjenner ett punkt på grafen til $F$, kan du bestemme $C$.

  Det ubestemte integralet gir en hel familie av funksjoner, $F(x) + C$. Et kjent punkt på grafen plukker ut én av dem.

  Slik gjør du det:

  1. Integrer og skriv svaret med en ukjent $C$.
  2. Sett inn punktets $x$-verdi og sett uttrykket lik punktets $y$-verdi.
  3. Løs for $C$ og skriv opp hele funksjonen.

  Eksempel: grensekostnaden er $K'(x) = 0{,}02x + 20$, og de faste kostnadene er $5000$ kr, altså $K(0) = 5000$. Integrasjon gir $K(x) = 0{,}01x^2 + 20x + C$. Innsetting gir $K(0) = C = 5000$, så

  $$K(x) = 0{,}01x^2 + 20x + 5000$$

  Vanlig feil: å sette punktet inn i $f$ i stedet for $F$. Punktet ligger på grafen til den antideriverte.
- Se etter mønsteret $\frac{u'}{u}$: deriver nevneren og sammenlign med telleren før du begynner å regne.

  Før du gir opp en brøk, deriver nevneren. Er telleren lik den deriverte, eller et tall ganger den, kan du bruke regelen $\int \frac{u'}{u}\,dx = \ln|u| + C$ med en gang.

  Slik gjør du det:

  1. Kall nevneren $u$ og finn $u'$.
  2. Skriv telleren som et tall ganger $u'$.
  3. Flytt tallet utenfor og bruk regelen.

  Eksempel: $\int \frac{6x + 3}{x^2 + x + 1}\,dx$. Her er $u = x^2 + x + 1$ og $u' = 2x + 1$. Telleren er $3(2x + 1) = 3u'$, så

  $$\int \frac{6x + 3}{x^2 + x + 1}\,dx = 3\ln\left|x^2 + x + 1\right| + C$$

  Vanlig feil: å integrere teller og nevner hver for seg. En brøk kan ikke integreres på den måten.

## Eksamensoppgaver
### eksamen-1: Regn ut integralene
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: konstant-faktor-og-sum, eksponentialfunksjoner, potensregelen, telleren-er-den-deriverte-av-nevneren

#### a)
Regn ut $$\int_0^1 \left(3e^x + 3x^2\right)dx$$

##### Hint
Finn en antiderivert til hvert ledd for seg, og sett inn grensene til slutt.

##### Løsning
$$\int_0^1 \left(3e^x + 3x^2\right)dx = \Big[3e^x + x^3\Big]_0^1 = (3e + 1) - (3 + 0) = 3e - 2$$

##### Svar
uttrykk: -2 + 3e

#### b)
Regn ut $$\int \frac{2x + 3}{x^2 + 3x - 4}\,dx$$

##### Hint
Deriver nevneren. Hva legger du merke til?

##### Løsning
Nevneren er $u(x) = x^2 + 3x - 4$, og $u'(x) = 2x + 3$, som er telleren. Da er
$$\int \frac{2x + 3}{x^2 + 3x - 4}\,dx = \int \frac{u'(x)}{u(x)}\,dx = \ln\left|x^2 + 3x - 4\right| + C$$

## Øvingsoppgaver
### oving-1: Ubestemt integral av et polynom
- nivå: lett
- regel: potensregelen, konstant-faktor-og-sum

#### a)
Finn $$\int \left(4x^3 + 2\right)dx$$

##### Hint
Bruk potensregelen på hvert ledd. Husk at $2 = 2x^0$.

##### Løsning
$$\int \left(4x^3 + 2\right)dx = 4 \cdot \frac{x^4}{4} + 2x + C = x^4 + 2x + C$$

### oving-2: Finn den antideriverte gjennom et punkt
- nivå: middels
- regel: potensregelen, tilfellet-n-1

#### a)
$F$ er en antiderivert til $f(x) = 6x^2 - \frac{2}{x}$ for $x > 0$, og $F(1) = 3$. Bestem $F(x)$.

##### Hint
Finn først det ubestemte integralet med en ukjent $C$. Sett så inn $x = 1$.

##### Løsning
$$F(x) = \int \left(6x^2 - \frac{2}{x}\right)dx = 2x^3 - 2\ln x + C$$
$$F(1) = 2 - 0 + C = 3 \quad\Rightarrow\quad C = 1$$
$$F(x) = 2x^3 - 2\ln x + 1$$

##### Svar
uttrykk: 2x^3 - 2ln(x) + 1

## Flervalg
### flervalg-1
- regel: potensregelen

Finn $\int x^3\,dx$.

- [x] $\frac{x^4}{4} + C$
  Riktig. Øk eksponenten med $1$ og del på den nye eksponenten: $\frac{x^{3 + 1}}{3 + 1}$. Sjekk: $\left(\frac{x^4}{4}\right)' = x^3$.
- [ ] $4x^4 + C$
  Du har ganget med den nye eksponenten. Du skal dele: $\frac{x^4}{4}$.
- [ ] $3x^2 + C$
  Du har derivert. Integrasjon er derivasjon baklengs, så eksponenten skal øke med $1$.
- [ ] $x^4 + C$
  Du har glemt å dele på den nye eksponenten. Sjekk: $\left(x^4\right)' = 4x^3$, ikke $x^3$.

### flervalg-2
- regel: potensregelen

Finn $\int \sqrt{x}\,dx$, der $x > 0$.

- [x] $\frac{2}{3}x^{\frac{3}{2}} + C$
  Riktig. $\sqrt{x} = x^{\frac{1}{2}}$, og $\frac{x^{\frac{3}{2}}}{\frac{3}{2}} = \frac{2}{3}x^{\frac{3}{2}}$.
- [ ] $\frac{3}{2}x^{\frac{3}{2}} + C$
  Du har ganget med den nye eksponenten $\frac{3}{2}$. Du skal dele på den, og det er det samme som å gange med $\frac{2}{3}$.
- [ ] $2x^{\frac{3}{2}} + C$
  Du har delt på den gamle eksponenten $\frac{1}{2}$. Del på den nye eksponenten, $\frac{3}{2}$.
- [ ] $\frac{1}{2\sqrt{x}} + C$
  Du har derivert $\sqrt{x}$. Ved integrasjon øker eksponenten fra $\frac{1}{2}$ til $\frac{3}{2}$.

### flervalg-3
- regel: tilfellet-n-1, konstant-faktor-og-sum

Finn $\int \left(2 + \frac{5}{x}\right)dx$.

- [x] $2x + 5\ln|x| + C$
  Riktig. $\int 2\,dx = 2x$ og $\int \frac{5}{x}\,dx = 5\ln|x|$. Sjekk: $\left(2x + 5\ln|x|\right)' = 2 + \frac{5}{x}$.
- [ ] $2x - \frac{5}{x^2} + C$
  Du har derivert $\frac{5}{x}$ i stedet for å integrere. $\int \frac{1}{x}\,dx = \ln|x| + C$.
- [ ] $2 + 5\ln|x| + C$
  Konstanten $2$ må også integreres. $\int 2\,dx = 2x$.
- [ ] $2x + 5\ln|x|$
  Antideriverte er riktig, men $+\,C$ mangler. Et ubestemt integral er hele familien av antideriverte.

### flervalg-4
- regel: potensregelen, tilfellet-n-1

Finn $\int \frac{1}{x^2}\,dx$, der $x > 0$.

- [x] $-\frac{1}{x} + C$
  Riktig. $\frac{1}{x^2} = x^{-2}$, og potensregelen gir $\frac{x^{-1}}{-1} = -\frac{1}{x}$.
- [ ] $\ln\left(x^2\right) + C$
  $\ln$-regelen gjelder bare $\frac{1}{x}$, altså $n = -1$. Her er $n = -2$, så du bruker potensregelen.
- [ ] $\frac{1}{x} + C$
  Du har mistet fortegnet. Du deler på den nye eksponenten, $-1$, så svaret blir $-\frac{1}{x}$.
- [ ] $-\frac{2}{x^3} + C$
  Du har derivert $x^{-2}$. Ved integrasjon øker eksponenten fra $-2$ til $-1$.

### flervalg-5
- regel: eksponentialfunksjoner

Finn $\int 6e^{0{,}5x}\,dx$.

- [x] $12e^{0{,}5x} + C$
  Riktig. $\int e^{kx}\,dx = \frac{1}{k}e^{kx}$, så $6 \cdot \frac{1}{0{,}5}e^{0{,}5x} = 12e^{0{,}5x}$.
- [ ] $3e^{0{,}5x} + C$
  Du har ganget med $k = 0{,}5$. Du skal dele på $k$. Sjekk: $\left(3e^{0{,}5x}\right)' = 1{,}5e^{0{,}5x}$.
- [ ] $6e^{0{,}5x} + C$
  Du har glemt å dele på $k = 0{,}5$. Sjekk: $\left(6e^{0{,}5x}\right)' = 3e^{0{,}5x}$.
- [ ] $6x\,e^{0{,}5x} + C$
  Du har behandlet $e^{0{,}5x}$ som en konstant. Bruk $\int e^{kx}\,dx = \frac{1}{k}e^{kx} + C$.

### flervalg-6
- regel: eksponentialfunksjoner

Finn $\int 100e^{-0{,}2t}\,dt$.

- [x] $-500e^{-0{,}2t} + C$
  Riktig. $\frac{100}{-0{,}2} = -500$. Sjekk: $\left(-500e^{-0{,}2t}\right)' = -500 \cdot (-0{,}2)e^{-0{,}2t} = 100e^{-0{,}2t}$.
- [ ] $500e^{-0{,}2t} + C$
  Du har mistet fortegnet. Du deler på $k = -0{,}2$, så svaret blir negativt.
- [ ] $-20e^{-0{,}2t} + C$
  Du har ganget med $k = -0{,}2$. Du skal dele på $k$.
- [ ] $100e^{-0{,}2t} + C$
  Du har glemt å dele på $k = -0{,}2$. Bare $e^t$ er sin egen antideriverte.

### flervalg-7
- regel: konstant-faktor-og-sum, eksponentialfunksjoner, potensregelen

Finn $\int \left(4e^{2x} - 3x^2 + 5\right)dx$.

- [x] $2e^{2x} - x^3 + 5x + C$
  Riktig. Ledd for ledd: $4 \cdot \frac{1}{2}e^{2x} = 2e^{2x}$, $-3 \cdot \frac{x^3}{3} = -x^3$ og $\int 5\,dx = 5x$.
- [ ] $8e^{2x} - x^3 + 5x + C$
  Du har ganget med $k = 2$ i det første leddet. Du skal dele: $4 \cdot \frac{1}{2} = 2$.
- [ ] $2e^{2x} - x^3 + 5 + C$
  Konstanten $5$ må også integreres. $\int 5\,dx = 5x$.
- [ ] $2e^{2x} - 6x + C$
  Du har derivert $-3x^2$ og latt $5$ forsvinne. Polynomleddene skal også integreres.

### flervalg-8
- regel: telleren-er-den-deriverte-av-nevneren

Finn $\int \frac{6x + 3}{x^2 + x + 1}\,dx$.

- [x] $3\ln\left|x^2 + x + 1\right| + C$
  Riktig. $u = x^2 + x + 1$ har $u' = 2x + 1$, og telleren er $3u'$. Da er integralet $3\ln|u| + C$.
- [ ] $\ln\left|x^2 + x + 1\right| + C$
  Telleren er $3(2x + 1)$, altså $3u'$. Du har glemt å flytte faktoren $3$ utenfor.
- [ ] $\frac{1}{3}\ln\left|x^2 + x + 1\right| + C$
  Du har delt på $3$. Telleren er $3u'$, så faktoren $3$ skal stå foran logaritmen.
- [ ] $\frac{3x^2 + 3x}{\frac{x^3}{3} + \frac{x^2}{2} + x} + C$
  Du har integrert teller og nevner hver for seg. En brøk kan ikke integreres slik. Se etter mønsteret $\frac{u'}{u}$.

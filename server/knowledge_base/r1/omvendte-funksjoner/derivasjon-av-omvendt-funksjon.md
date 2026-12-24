---
tittel: Derivasjon av omvendt funksjon
rekkefølge: 2
---
Når grafen speiles om $y = x$, blir stigningstallet til tangenten invertert. Derfor kan vi finne $g'$ uten å kjenne uttrykket for $g$.

## Regler
- **Den deriverte til den omvendte funksjonen** ($f'\big(g(x)\big) \neq 0$): $$g'(x) = \frac{1}{f'\big(g(x)\big)}$$

  Formelen følger av at $f\big(g(x)\big) = x$. Deriver begge sider, og bruk kjerneregelen på venstre side:

  $$f'\big(g(x)\big) \cdot g'(x) = 1$$

  Del på $f'\big(g(x)\big)$, så står formelen der. Den deriverte av $f$ skal altså regnes ut i punktet $g(x)$, ikke i $x$.

  Eksempel: $f(x) = x^2$ med $x > 0$ har den omvendte funksjonen $g(x) = \sqrt{x}$. Med $f'(x) = 2x$ blir

  $$g'(x) = \frac{1}{2\sqrt{x}}$$

  Det er det samme som potensregelen gir for $x^{\frac{1}{2}}$.

  Vanlig feil: å skrive $\frac{1}{f'(x)}$. Da setter du inn feil tall i $f'$.
- **I et punkt** ($f(a) = b$, $f'(a) \neq 0$): $$g'(b) = \frac{1}{f'(a)}$$

  Når $f(a) = b$, er $g(b) = a$. Setter du $x = b$ inn i den generelle formelen, får du $f'\big(g(b)\big) = f'(a)$ i nevneren. Med denne formen trenger du ikke noe uttrykk for $g$. Det er nyttig, for ofte kan ikke $g$ finnes for hånd.

  Eksempel: $f(x) = x^3 + 2x + 1$ har $f(1) = 4$. Med $f'(x) = 3x^2 + 2$ er $f'(1) = 5$, så

  $$g'(4) = \frac{1}{f'(1)} = \frac{1}{5}$$

  Vanlig feil: å regne ut $\frac{1}{f'(b)}$. Her ville det gitt $\frac{1}{f'(4)} = \frac{1}{50}$, som er feil. Den deriverte av $f$ skal tas i $a = 1$.
- **Eksempel** ($g = \ln$ er omvendt til $f = e^x$): $$(\ln x)' = \frac{1}{e^{\ln x}} = \frac{1}{x}$$

  Her brukes den generelle formelen med $f(x) = e^x$ og $g(x) = \ln x$. Siden $f'(x) = e^x$, er $f'\big(g(x)\big) = e^{\ln x}$. Og $e^{\ln x} = x$ for $x > 0$. Slik finner vi derivasjonsregelen for $\ln x$ ut fra regelen for $e^x$.

  Eksempel: $g'\left(e^2\right) = \frac{1}{e^2}$. Punktformen gir det samme: $f(2) = e^2$ og $f'(2) = e^2$, så

  $$g'\left(e^2\right) = \frac{1}{f'(2)} = \frac{1}{e^2}$$

  Vanlig feil: å skrive $\frac{1}{e^x}$ i stedet for $\frac{1}{e^{\ln x}}$. Da har du regnet ut $f'$ i $x$ i stedet for i $g(x)$.

## Nøkkelpunkter
- Finn først $a$ slik at $f(a) = b$. Da er $g(b) = a$, og punktet $(b, a)$ ligger på grafen til $g$.

  Oppgaven gir et punkt $b$ for $g$, men formelen trenger $a = g(b)$. Den finner du ved å løse $f(a) = b$. På del 1 er likningen laget slik at $a$ er et enkelt tall. Prøv $0$, $1$, $-1$ og $2$.

  Slik gjør du det: skriv $f(a) = b$, finn $a$, sjekk ved innsetting, og regn ut $f'(a)$.

  Eksempel: Finn $g'(7)$ når $f(x) = x^3 + x - 3$. Prøving gir $f(2) = 8 + 2 - 3 = 7$, så $a = 2$. Videre er $f'(x) = 3x^2 + 1$ og $f'(2) = 13$:

  $$g'(7) = \frac{1}{13}$$

  Punktet $(7, 2)$ ligger på grafen til $g$.

  Vanlig feil: å sette $b$ inn i $f$ og regne ut $f(7)$.
- En tangent til $f$ med stigningstall $m$ i $(a, b)$ svarer til en tangent til $g$ med stigningstall $\frac{1}{m}$ i $(b, a)$.

  Speiling om $y = x$ bytter om $x$ og $y$. Da bytter også endringen i $x$ og endringen i $y$ plass. Stigningstallet $\frac{\Delta y}{\Delta x} = m$ blir $\frac{\Delta x}{\Delta y} = \frac{1}{m}$. Selve tangentlinjene er speilbilder av hverandre.

  Eksempel: $f(x) = e^{2x}$ går gjennom $(0, 1)$ med $f'(0) = 2$. Tangenten er $y = 2x + 1$. Den omvendte funksjonen $g(x) = \frac{1}{2}\ln x$ går gjennom $(1, 0)$, og tangenten der har stigningstall $\frac{1}{2}$:

  $$y = \frac{1}{2}(x - 1) = \frac{1}{2}x - \frac{1}{2}$$

  Løser du $x = 2y + 1$ for $y$, får du nettopp denne linjen.

  Vanlig feil: å bruke $-\frac{1}{m}$. Det er stigningstallet til en normal, ikke til den speilede tangenten.
- Er $f'(a) = 0$, har grafen til $g$ en loddrett tangent i $(f(a), a)$, og $g$ er ikke deriverbar der.

  Er $f'(a) = 0$, har $f$ en vannrett tangent i $(a, f(a))$. Speilet om $y = x$ blir den til en loddrett tangent i $(f(a), a)$. En loddrett linje har ikke noe stigningstall, og formelen $\frac{1}{f'(a)}$ gir divisjon med 0.

  Eksempel: $f(x) = x^3$ har $f'(0) = 0$. Den omvendte funksjonen $g(x) = \sqrt[3]{x}$ har en loddrett tangent i $(0, 0)$ og er ikke deriverbar der. Et annet eksempel er $f(x) = x^3 - 6x^2 + 5$ på $[0, 4]$. Der er $f'(0) = 0$ og $f(0) = 5$, så $g$ har loddrett tangent i $(5, 0)$.

  Vanlig feil: å svare at $g'(b) = 0$. Det er $f$ som har vannrett tangent, ikke $g$.

## Eksamensoppgaver
### eksamen-2: Den deriverte til en omvendt logaritmefunksjon
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING
- regel: i-et-punkt

#### a)
Funksjonen $f(x) = \ln(2x - 1)$ har en omvendt funksjon $g$. Bestem $g'(0)$.

##### Hint
Finn $a$ slik at $f(a) = 0$. Da er $g'(0) = \frac{1}{f'(a)}$.

##### Løsning
$$\ln(2a - 1) = 0 \quad\Rightarrow\quad 2a - 1 = 1 \quad\Rightarrow\quad a = 1$$
$$f'(x) = \frac{2}{2x - 1} \qquad f'(1) = 2$$
$$g'(0) = \frac{1}{f'(1)} = \frac{1}{2}$$

##### Svar
tall: 0,5

### eksamen-3: Tangenter til grafen til en omvendt funksjon
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 2
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: i-et-punkt

#### a)
Funksjonen $f(x) = x^3 - 6x^2 + 5$ har definisjonsmengden $I = [a, b]$. Bestem det største intervallet $I$ slik at $f$ har en omvendt funksjon $g$ når $1 \in I$.

##### Hint
$f$ må være strengt monoton på $I$. Finn der $f'$ skifter fortegn.

##### Løsning
$$f'(x) = 3x^2 - 12x = 3x(x - 4)$$
$f'(x) \leq 0$ på $[0, 4]$, med likhet bare i endepunktene, så $f$ er strengt avtakende der. Utenfor skifter $f'$ fortegn. Det største intervallet som inneholder 1, er
$$I = [0, 4]$$

##### Svar
[a] tall: 0
[b] tall: 4

#### b)
Bestem stigningstallet til tangenten til grafen til $g$ i punktet $(0, 1)$.

##### Hint
$(0, 1)$ på grafen til $g$ svarer til $(1, 0)$ på grafen til $f$.

##### Løsning
$f(1) = 1 - 6 + 5 = 0$ og $f'(1) = 3 - 12 = -9$.
$$g'(0) = \frac{1}{f'(1)} = -\frac{1}{9}$$

##### Svar
uttrykk: -1/9

#### c)
Grafen til $g$ har en annen tangent med samme stigningstall. Bestem koordinatene til tangeringspunktet.

##### Hint
Finn de andre $x$-verdiene i $I$ der $f'(x) = -9$.

##### Løsning
$$3x^2 - 12x = -9 \quad\Rightarrow\quad x^2 - 4x + 3 = 0 \quad\Rightarrow\quad x = 1 \;\text{eller}\; x = 3$$
$$f(3) = 27 - 54 + 5 = -22$$
Punktet $(3, -22)$ på grafen til $f$ svarer til tangeringspunktet $(-22, 3)$ på grafen til $g$.

##### Svar
[x] tall: -22
[y] tall: 3

## Øvingsoppgaver
### oving-3: Omvendt funksjon uten uttrykk
- nivå: vanskelig
- regel: i-et-punkt

#### a)
La $f(x) = x^3 + x$. Forklar at $f$ har en omvendt funksjon $g$, og finn likningen for tangenten til grafen til $g$ i punktet $(2, 1)$.

##### Hint
Er $f'(x)$ alltid positiv? Sjekk at $f(1) = 2$.

##### Løsning
$f'(x) = 3x^2 + 1 > 0$ for alle $x$, så $f$ er strengt voksende og har en omvendt funksjon.

$f(1) = 2$, så $g(2) = 1$, og $f'(1) = 4$ gir
$$g'(2) = \frac{1}{4}$$
$$y = \frac{1}{4}(x - 2) + 1 = \frac{1}{4}x + \frac{1}{2}$$

## Flervalg
### flervalg-1
- regel: i-et-punkt

$f(x) = x^3 + 2x$ har en omvendt funksjon $g$. Hva er $g'(3)$?

- [x] $\frac{1}{5}$
  Riktig. $f(1) = 3$, så $g(3) = 1$. $f'(x) = 3x^2 + 2$ gir $f'(1) = 5$, og $g'(3) = \frac{1}{f'(1)} = \frac{1}{5}$.
- [ ] $\frac{1}{29}$
  Du har regnet ut $\frac{1}{f'(3)}$. Den deriverte av $f$ skal tas i $a = g(3) = 1$, ikke i 3.
- [ ] $5$
  $5 = f'(1)$. Den deriverte til den omvendte funksjonen er den omvendte verdien, $\frac{1}{5}$.
- [ ] $-\frac{1}{5}$
  $-\frac{1}{m}$ er stigningstallet til en normal. Den speilede tangenten har stigningstall $\frac{1}{m}$.

### flervalg-2
- regel: den-deriverte-til-den-omvendte-funksjonen

$f(x) = e^{2x}$ har den omvendte funksjonen $g(x) = \frac{1}{2}\ln x$. Hva gir formelen $g'(x) = \frac{1}{f'\big(g(x)\big)}$?

- [x] $g'(x) = \frac{1}{2x}$
  Riktig. $f'(x) = 2e^{2x}$, så $f'\big(g(x)\big) = 2e^{2 \cdot \frac{1}{2}\ln x} = 2e^{\ln x} = 2x$.
- [ ] $g'(x) = \frac{1}{2e^{2x}}$
  Du har regnet ut $\frac{1}{f'(x)}$. $f'$ skal tas i $g(x)$, ikke i $x$.
- [ ] $g'(x) = 2x$
  Det er $f'\big(g(x)\big)$. Formelen bruker den omvendte verdien, $\frac{1}{2x}$.
- [ ] $g'(x) = \frac{1}{x}$
  Du har glemt den indre deriverte 2 i $f'(x) = 2e^{2x}$.

### flervalg-3
- regel: eksempel

Hvilken utregning viser riktig at $(\ln x)' = \frac{1}{x}$ når $\ln$ er den omvendte funksjonen til $e^x$?

- [x] $(\ln x)' = \frac{1}{e^{\ln x}} = \frac{1}{x}$
  Riktig. Med $f(x) = e^x$ er $f'(x) = e^x$, og $f'$ skal tas i $g(x) = \ln x$.
- [ ] $(\ln x)' = \frac{1}{e^x}$
  Du har regnet ut $f'$ i $x$ i stedet for i $g(x) = \ln x$. Riktig nevner er $e^{\ln x} = x$.
- [ ] $(\ln x)' = e^{\ln x} = x$
  Du har glemt brøken. Den deriverte til den omvendte funksjonen er $\frac{1}{f'\big(g(x)\big)}$.
- [ ] $(\ln x)' = -\frac{1}{e^{\ln x}} = -\frac{1}{x}$
  Formelen har ingen minustegn. $\ln x$ er voksende, så den deriverte er positiv.

### flervalg-4
- regel: i-et-punkt

Tangenten til grafen til $f$ i $(1, 2)$ har stigningstall 4. Hva er stigningstallet til tangenten til grafen til den omvendte funksjonen $g$ i $(2, 1)$?

- [x] $\frac{1}{4}$
  Riktig. Speilingen om $y = x$ bytter om $x$ og $y$, så stigningstallet blir $\frac{1}{m} = \frac{1}{4}$.
- [ ] $-\frac{1}{4}$
  $-\frac{1}{m}$ er stigningstallet til normalen. Den speilede tangenten har stigningstall $\frac{1}{m}$.
- [ ] $4$
  Speilingen om $y = x$ bytter om $\Delta x$ og $\Delta y$. Da blir stigningstallet $\frac{1}{4}$.
- [ ] $\frac{1}{2}$
  Du har brukt $y$-verdien 2. Stigningstallet er $\frac{1}{f'(1)} = \frac{1}{4}$.

### flervalg-5
- regel: i-et-punkt

$f(x) = x^3$ har den omvendte funksjonen $g(x) = \sqrt[3]{x}$, og $f'(0) = 0$. Hva gjelder for $g$ i $x = 0$?

- [x] Grafen til $g$ har en loddrett tangent, og $g$ er ikke deriverbar i 0.
  Riktig. $\frac{1}{f'(0)} = \frac{1}{0}$ finnes ikke. Den vannrette tangenten til $f$ blir loddrett når grafen speiles om $y = x$.
- [ ] $g'(0) = 0$
  Det er $f$ som har vannrett tangent i 0. Speilet om $y = x$ blir den loddrett.
- [ ] $g'(0) = 1$
  Du har brukt at $g(0) = 0$. Formelen gir $\frac{1}{f'(0)} = \frac{1}{0}$, som ikke er definert.
- [ ] $g'(0) = \frac{1}{3}$
  Du har brukt $f'(1) = 3$. Punktet $(0, 0)$ på grafen til $g$ svarer til $a = 0$, og $f'(0) = 0$.

### flervalg-6
- regel: i-et-punkt

$f(x) = 2x + \ln x$ har en omvendt funksjon $g$. Hva er $g'(2)$?

- [x] $\frac{1}{3}$
  Riktig. $f(1) = 2 + 0 = 2$, så $g(2) = 1$. $f'(x) = 2 + \frac{1}{x}$ gir $f'(1) = 3$, og $g'(2) = \frac{1}{3}$.
- [ ] $\frac{2}{5}$
  Du har regnet ut $\frac{1}{f'(2)} = \frac{1}{2{,}5}$. $f'$ skal tas i $a = g(2) = 1$.
- [ ] $3$
  $3 = f'(1)$. Svaret er den omvendte verdien, $\frac{1}{3}$.
- [ ] $\frac{1}{2}$
  Du har glemt den deriverte av $\ln x$. $f'(x) = 2 + \frac{1}{x}$, så $f'(1) = 3$.

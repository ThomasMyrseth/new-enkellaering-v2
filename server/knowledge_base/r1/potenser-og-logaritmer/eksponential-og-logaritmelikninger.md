---
tittel: Eksponential- og logaritmelikninger
rekkefølge: 2
---
I en eksponentiallikning står den ukjente i eksponenten. I en logaritmelikning står den ukjente inni en logaritme. Strategien er å isolere potensen eller logaritmen og så bruke at $e^x$ og $\ln x$ opphever hverandre.

## Regler
- **Eksponentiallikning** ($b > 0$): $$e^{x} = b \;\Leftrightarrow\; x = \ln b \qquad a^{x} = b \;\Leftrightarrow\; x = \frac{\ln b}{\ln a}$$

  Når den ukjente står i eksponenten, tar du $\ln$ på begge sider. Da får du ned eksponenten, fordi $\ln e^x = x$ og $\ln a^x = x\ln a$. Med et annet grunntall enn $e$ deler du til slutt på $\ln a$. Er $b \leq 0$, har likningen ingen løsning, fordi en potens med positivt grunntall alltid er positiv.

  Eksempel:

  $$3e^{2x} = 12 \quad\Rightarrow\quad e^{2x} = 4 \quad\Rightarrow\quad 2x = \ln 4 \quad\Rightarrow\quad x = \frac{\ln 4}{2} = \ln 2$$

  Og $5^x = 20$ gir $x = \frac{\ln 20}{\ln 5} \approx 1{,}86$.

  Vanlig feil: å ta $\ln$ før potensen er isolert og så skrive $\ln\left(3e^{2x}\right) = 3 \cdot 2x$. Riktig er $\ln 3 + 2x$.
- **Logaritmelikning**: $$\ln x = c \;\Leftrightarrow\; x = e^{c} \qquad \lg x = c \;\Leftrightarrow\; x = 10^{c}$$

  Når den ukjente står inni en logaritme, opphøyer du grunntallet i begge sider. Da forsvinner logaritmen, fordi $e^{\ln x} = x$ og $10^{\lg x} = x$. Likningen $\ln x = c$ har alltid nøyaktig én løsning, og den er positiv.

  Eksempel:

  $$\ln(2x - 1) = 3 \quad\Rightarrow\quad 2x - 1 = e^3 \quad\Rightarrow\quad x = \frac{e^3 + 1}{2}$$

  Og $\lg x = -1$ gir $x = 10^{-1} = 0{,}1$.

  Vanlig feil: å svare $x = \ln c$ eller $x = e \cdot c$. Det er grunntallet $e$ som opphøyes i $c$.
- **Samme grunntall** ($a > 0$, $a \neq 1$): $$a^{m} = a^{n} \;\Leftrightarrow\; m = n$$

  Funksjonen $a^x$ er strengt voksende eller strengt avtakende når $a \neq 1$. Da kan to potenser med samme grunntall bare være like når eksponentene er like. Med $a = 1$ går det ikke, fordi $1^m = 1$ for alle $m$.

  Bruk regelen når begge sidene kan skrives som potenser av samme tall.

  Eksempel:

  $$4^x = 8^{x - 1} \quad\Rightarrow\quad 2^{2x} = 2^{3x - 3} \quad\Rightarrow\quad 2x = 3x - 3 \quad\Rightarrow\quad x = 3$$

  Sjekk: $4^3 = 64$ og $8^2 = 64$.

  Vanlig feil: å sette eksponentene like før grunntallene er like. $4^x = 8^{x - 1}$ gir ikke $x = x - 1$.
- **Andregradslikning i forkledning** (sett $u = e^x$ eller $u = \ln x$): $$e^{2x} + p\,e^{x} + q = 0 \;\Rightarrow\; u^2 + pu + q = 0$$

  $e^{2x} = \left(e^x\right)^2$. Bytter du $e^x$ med $u$, blir likningen en vanlig andregradslikning. Løs den for $u$, og gå så tilbake til $x$ med én likning for hver verdi av $u$. Det samme gjør du med $(\ln x)^2$ og $u = \ln x$.

  Eksempel:

  $$e^{2x} - 4e^x + 3 = 0 \quad\Rightarrow\quad u^2 - 4u + 3 = 0 \quad\Rightarrow\quad u = 1 \;\text{ eller }\; u = 3$$

  $e^x = 1$ gir $x = 0$, og $e^x = 3$ gir $x = \ln 3$.

  Vanlig feil: å stoppe ved $u = 1$ og $u = 3$. Spørsmålet er hva $x$ er.

## Nøkkelpunkter
- Isoler potensen eller logaritmen før du tar $\ln$ eller opphøyer.

  Logaritmereglene virker på produkter, brøker og potenser, ikke på summer. Står det et ledd ved siden av potensen, kan du ikke ta $\ln$ ledd for ledd. Flytt derfor først over konstanter og del på faktorer, så potensen eller logaritmen står alene.

  Slik gjør du det: flytt konstantleddet, del på faktoren foran, ta $\ln$ (eller opphøy), og løs for $x$.

  Eksempel:

  $$4e^{0{,}5x} - 3 = 9 \quad\Rightarrow\quad e^{0{,}5x} = 3 \quad\Rightarrow\quad 0{,}5x = \ln 3 \quad\Rightarrow\quad x = 2\ln 3$$

  Vanlig feil: å skrive $\ln\left(4e^{0{,}5x}\right) - \ln 3 = \ln 9$. Det er ikke lov, fordi $\ln$ av en differanse ikke kan deles opp.
- Sjekk alltid løsningene i logaritmelikninger: argumentet i hver logaritme må være positivt.

  Når du slår sammen $\ln a + \ln b$ til $\ln(a \cdot b)$, kan den nye likningen få løsninger der $a$ og $b$ begge er negative. Produktet er da positivt, men de opprinnelige logaritmene er ikke definert. Slike falske løsninger må du forkaste.

  Slik gjør du det: løs likningen, sett hver løsning inn i hver logaritme i den opprinnelige likningen, og sjekk at argumentet er positivt.

  Eksempel:

  $$\ln x + \ln(x - 2) = \ln 3 \quad\Rightarrow\quad x(x - 2) = 3 \quad\Rightarrow\quad x = 3 \;\text{ eller }\; x = -1$$

  $x = -1$ gir $\ln(-1)$, så den forkastes. Løsningen er $x = 3$.
- Med $u = e^x$ må $u > 0$. En negativ verdi for $u$ gir ingen løsning.

  $e^x$ er positiv for alle $x$. En løsning $u \leq 0$ av andregradslikningen svarer derfor ikke til noen $x$. Skriv at du forkaster den, og hvorfor.

  Eksempel:

  $$e^{2x} + e^x - 6 = 0 \quad\Rightarrow\quad (u + 3)(u - 2) = 0$$

  $u = -3$ forkastes, fordi $e^x > 0$. $u = 2$ gir $x = \ln 2$.

  For $u = \ln x$ gjelder ikke dette. $\ln x$ kan være negativ, så $u = -1$ gir $x = e^{-1}$.

  Vanlig feil: å skrive $x = \ln(-3)$ som en løsning.
- På del 1 går tallene opp. Se etter potenser av samme grunntall, som $32 = 2^5$ og $100 = 10^2$.

  Del 1-oppgaver er laget for å løses uten kalkulator. Får du et stygt tall, finnes det ofte en enklere vei. Kjenn igjen vanlige potenser: $8 = 2^3$, $27 = 3^3$, $\frac{1}{8} = 2^{-3}$ og $\sqrt{3} = 3^{\frac{1}{2}}$.

  Eksempel:

  $$2^{x - 1} = \frac{1}{8} = 2^{-3} \quad\Rightarrow\quad x - 1 = -3 \quad\Rightarrow\quad x = -2$$

  Og $3^{2x} = \sqrt{27} = 3^{\frac{3}{2}}$ gir $2x = \frac{3}{2}$, så $x = \frac{3}{4}$.

  Tips: svaret $x = \frac{\ln 32}{\ln 2}$ er riktig, men skriv det som 5.
- Samle logaritmer med samme argument: $3\lg x^2 = 6\lg x$.

  Skriv hvert ledd som et tall ganger $\lg x$. Bruk $\lg x^p = p\lg x$ og $\lg\frac{1}{x^p} = -p\lg x$. Da blir likningen lineær i $\lg x$, og du kan samle leddene som vanlige ledd. Omskrivingen krever $x > 0$, som må gjelde uansett når $\lg x$ står i likningen.

  Eksempel:

  $$\lg x^3 - \lg\sqrt{x} = 5 \quad\Rightarrow\quad 3\lg x - \frac{1}{2}\lg x = 5 \quad\Rightarrow\quad \frac{5}{2}\lg x = 5$$

  Det gir $\lg x = 2$ og $x = 100$.

  Vanlig feil: å legge sammen tallene, som $3\lg x^2 = \lg x^5$. Riktig er $\lg\left(x^2\right)^3 = \lg x^6 = 6\lg x$.

## Eksamensoppgaver
### eksamen-2: Løs en eksponentiallikning og en logaritmelikning
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: samme-grunntall, logaritmelikning

#### a)
Løs likningen $$2^{2x+1} - 3 = 29$$

##### Hint
Isoler potensen, og skriv høyresiden som en potens av 2.

##### Løsning
$$2^{2x+1} = 32 = 2^5$$
$$2x + 1 = 5 \quad\Rightarrow\quad x = 2$$

##### Svar
løsninger: 2

#### b)
Løs likningen $$2\lg x + 3\lg x^2 + \lg\frac{1}{x^5} = 6$$

##### Hint
Skriv alle leddene som et tall ganger $\lg x$.

##### Løsning
$$2\lg x + 6\lg x - 5\lg x = 6$$
$$3\lg x = 6 \quad\Rightarrow\quad \lg x = 2 \quad\Rightarrow\quad x = 10^2 = 100$$
$x = 100 > 0$, så løsningen er gyldig.

##### Svar
løsninger: 100

### eksamen-3: Logaritmelikning av andre grad
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING
- regel: andregradslikning-i-forkledning, logaritmelikning

#### a)
Løs likningen $$(\ln x)^2 - 2\ln x = 3$$

##### Hint
Sett $u = \ln x$ og løs andregradslikningen for $u$.

##### Løsning
Med $u = \ln x$ blir likningen
$$u^2 - 2u - 3 = 0 \quad\Rightarrow\quad (u - 3)(u + 1) = 0 \quad\Rightarrow\quad u = 3 \;\text{eller}\; u = -1$$
$$\ln x = 3 \Rightarrow x = e^3 \qquad \ln x = -1 \Rightarrow x = e^{-1} = \frac{1}{e}$$
Begge er positive, så begge er løsninger.

##### Svar
løsninger: e^3; e^(-1)

## Øvingsoppgaver
### oving-2: Eksponentiallikning med substitusjon
- nivå: middels
- regel: andregradslikning-i-forkledning, eksponentiallikning

#### a)
Løs likningen $$e^{2x} - 5e^{x} + 6 = 0$$

##### Hint
$e^{2x} = \left(e^x\right)^2$. Sett $u = e^x$.

##### Løsning
$$u^2 - 5u + 6 = 0 \quad\Rightarrow\quad u = 2 \;\text{eller}\; u = 3$$
$$e^x = 2 \Rightarrow x = \ln 2 \qquad e^x = 3 \Rightarrow x = \ln 3$$

##### Svar
løsninger: ln(2); ln(3)

### oving-3: Logaritmelikning med en falsk løsning
- nivå: middels
- regel: logaritmelikning

#### a)
Løs likningen $$\lg x + \lg(x - 3) = 1$$

##### Hint
Slå sammen til én logaritme, og husk å sjekke at begge argumentene er positive.

##### Løsning
$$\lg\big(x(x - 3)\big) = 1 \quad\Rightarrow\quad x(x - 3) = 10 \quad\Rightarrow\quad x^2 - 3x - 10 = 0$$
$$(x - 5)(x + 2) = 0 \quad\Rightarrow\quad x = 5 \;\text{eller}\; x = -2$$
$x = -2$ gir $\lg(-2)$, som ikke er definert. Løsningen er $x = 5$.

##### Svar
løsninger: 5

### oving-4: Negativ eksponent
- nivå: vanskelig
- regel: andregradslikning-i-forkledning, eksponentiallikning

#### a)
Løs likningen $$e^{x} - 2e^{-x} = 1$$

##### Hint
Gang begge sider med $e^x$, og sett $u = e^x$.

##### Løsning
$$e^{2x} - 2 = e^{x} \quad\Rightarrow\quad u^2 - u - 2 = 0 \quad\Rightarrow\quad (u - 2)(u + 1) = 0$$
$u = e^x > 0$, så $u = -1$ forkastes. Da er
$$e^x = 2 \quad\Rightarrow\quad x = \ln 2$$

##### Svar
løsninger: ln(2)

## Flervalg
### flervalg-1
- regel: eksponentiallikning

Løs likningen $2e^{3x} = 10$.

- [x] $x = \frac{\ln 5}{3}$
  Riktig. Isoler potensen først: $e^{3x} = 5$. Da er $3x = \ln 5$ og $x = \frac{\ln 5}{3}$.
- [ ] $x = \frac{\ln 10}{6}$
  Du har tatt $\ln$ før potensen var isolert, og skrevet $\ln\left(2e^{3x}\right) = 2 \cdot 3x$. Riktig er $\ln 2 + 3x$. Del heller på 2 først.
- [ ] $x = 3\ln 5$
  Du har ganget med 3 i stedet for å dele. $3x = \ln 5$ gir $x = \frac{\ln 5}{3}$.
- [ ] $x = \ln\frac{5}{3}$
  Du har delt tallet inni logaritmen på 3. Det er hele logaritmen som skal deles: $x = \frac{\ln 5}{3}$.

### flervalg-2
- regel: eksponentiallikning

Løs likningen $3^x = 7$.

- [x] $x = \frac{\ln 7}{\ln 3}$
  Riktig. Ta $\ln$ på begge sider: $x\ln 3 = \ln 7$, så $x = \frac{\ln 7}{\ln 3}$.
- [ ] $x = \frac{\ln 3}{\ln 7}$
  Du har snudd brøken. Det er $\ln 3$ som står sammen med $x$, så du deler på $\ln 3$.
- [ ] $x = \ln\frac{7}{3}$
  En brøk av logaritmer er ikke logaritmen av en brøk. $\frac{\ln 7}{\ln 3}$ kan ikke skrives som $\ln\frac{7}{3}$.
- [ ] $x = \frac{7}{3}$
  Du har delt tallene direkte. Den ukjente står i eksponenten, så du må ta $\ln$ på begge sider først.

### flervalg-3
- regel: logaritmelikning

Løs likningen $\ln(x + 2) = 1$.

- [x] $x = e - 2$
  Riktig. Opphøy $e$ i begge sider: $x + 2 = e^1 = e$, så $x = e - 2$.
- [ ] $x = -1$
  Du har satt argumentet lik 1. Men $\ln(x + 2) = 1$ betyr $x + 2 = e^1$. Det er $\ln 1$ som er 0.
- [ ] $x = -2$
  Du har skrevet $x + 2 = \ln 1 = 0$. Grunntallet $e$ skal opphøyes i høyresiden: $x + 2 = e^1$.
- [ ] $x = 8$
  Du har brukt grunntall 10 og fått $x + 2 = 10$. Det gjelder $\lg$. For $\ln$ er grunntallet $e$.

### flervalg-4
- regel: samme-grunntall

Løs likningen $9^x = 27^{x - 1}$.

- [x] $x = 3$
  Riktig. $9^x = 3^{2x}$ og $27^{x - 1} = 3^{3x - 3}$. Samme grunntall gir $2x = 3x - 3$, så $x = 3$.
- [ ] Likningen har ingen løsning.
  Du har satt eksponentene like før grunntallene var like, og fått $x = x - 1$. Skriv begge sidene som potenser av 3 først.
- [ ] $x = 1$
  Du har skrevet $27^{x - 1} = 3^{3x - 1}$. Hele eksponenten skal ganges med 3: $3(x - 1) = 3x - 3$.
- [ ] $x = -3$
  Fortegnsfeil når du løste $2x = 3x - 3$. Trekk $2x$ fra begge sider: $0 = x - 3$, så $x = 3$.

### flervalg-5
- regel: andregradslikning-i-forkledning

Løs likningen $e^{2x} - e^x - 12 = 0$.

- [x] $x = \ln 4$
  Riktig. Med $u = e^x$ blir likningen $u^2 - u - 12 = (u - 4)(u + 3) = 0$. $u = -3$ forkastes fordi $e^x > 0$, og $u = 4$ gir $x = \ln 4$.
- [ ] $x = \ln 4$ eller $x = \ln(-3)$
  $e^x$ er alltid positiv, så $e^x = -3$ har ingen løsning. $\ln(-3)$ er ikke definert.
- [ ] $x = 4$ eller $x = -3$
  Det er verdiene av $u = e^x$, ikke av $x$. Gå tilbake til $x$: $e^x = 4$ gir $x = \ln 4$.
- [ ] $x = \ln 3$
  Fortegnsfeil i faktoriseringen. $u^2 - u - 12 = (u - 4)(u + 3)$, ikke $(u + 4)(u - 3)$. Sjekk: $3^2 - 3 - 12 = -6 \neq 0$.

### flervalg-6
- regel: logaritmelikning

Løs likningen $\ln x + \ln(x - 4) = \ln 5$.

- [x] $x = 5$
  Riktig. $\ln\big(x(x - 4)\big) = \ln 5$ gir $x^2 - 4x - 5 = (x - 5)(x + 1) = 0$. $x = -1$ gir $\ln(-1)$ og forkastes.
- [ ] $x = 5$ eller $x = -1$
  Du har ikke satt prøve. $x = -1$ gir $\ln(-1)$ og $\ln(-5)$, som ikke er definert. Bare $x = 5$ er en løsning.
- [ ] $x = \frac{9}{2}$
  Du har gjort summen av logaritmer om til logaritmen av en sum, $x + (x - 4) = 5$. Produktregelen gir $x(x - 4) = 5$.
- [ ] $x = -1$
  Du har forkastet feil løsning. $x = 5$ gir $\ln 5 + \ln 1 = \ln 5$, som stemmer. $x = -1$ gir logaritmen av et negativt tall.

---
tittel: Eksponential- og logaritmelikninger
rekkefølge: 3
---
I en eksponentiallikning står den ukjente i eksponenten, og vi løser den med logaritmer eller ved å skrive begge sider med samme grunntall. I en logaritmelikning står den ukjente inni en logaritme, og vi løser den ved å opphøye.

## Regler
- **Samme grunntall**: $$a^u = a^v \quad\Leftrightarrow\quad u = v$$

  Er to potenser med samme grunntall like, må eksponentene også være like. Grunnen er at $a^x$ enten bare vokser (når $a > 1$) eller bare avtar (når $0 < a < 1$). Da treffes hver verdi bare én gang. Regelen krever $a > 0$ og $a \neq 1$, for $1^u = 1$ uansett hva $u$ er.

  Bruk regelen når begge sider kan skrives som en potens av samme tall. Det er typisk på del 1, der du ikke har kalkulator.

  Eksempel: $3^{x - 1} = 81$. Siden $81 = 3^4$, får du

  $$3^{x - 1} = 3^4 \quad\Rightarrow\quad x - 1 = 4 \quad\Rightarrow\quad x = 5$$

  Det virker også med brøker: $2^x = \frac{1}{8} = 2^{-3}$ gir $x = -3$.

  Vanlig feil: å sette eksponentene like når grunntallene er ulike. $2^x = 3^4$ gir ikke $x = 4$. Da må du ta logaritmen i stedet.
- **Ta logaritmen** ($b > 0$, $c > 0$): $$b^x = c \quad\Leftrightarrow\quad x = \frac{\lg c}{\lg b}$$

  Når den ukjente står i eksponenten, tar du logaritmen på begge sider. Potensregelen for logaritmer flytter $x$ ned som en faktor:

  $$\lg b^x = \lg c \quad\Rightarrow\quad x \cdot \lg b = \lg c \quad\Rightarrow\quad x = \frac{\lg c}{\lg b}$$

  Kravet $c > 0$ trengs fordi $b^x$ alltid er positiv. Er $c \le 0$, har likningen ingen løsning. Grunntallet må også være forskjellig fra 1, ellers deler du på $\lg 1 = 0$.

  Eksempel: Du setter inn 20 000 kr med 3 % rente per år. Når har beløpet vokst til 30 000 kr?

  $$20\,000 \cdot 1{,}03^x = 30\,000 \quad\Rightarrow\quad 1{,}03^x = 1{,}5 \quad\Rightarrow\quad x = \frac{\lg 1{,}5}{\lg 1{,}03} \approx 13{,}7$$

  Renten legges til én gang i året, så beløpet passerer 30 000 kr etter 14 år.

  Vanlig feil: å regne ut $\frac{\lg c}{\lg b}$ som $\lg\frac{c}{b}$. Det er to ulike tall. Del de to logaritmene på hverandre.
- **Naturlig logaritme** ($c > 0$): $$e^{kx} = c \quad\Leftrightarrow\quad x = \frac{\ln c}{k}$$

  Når grunntallet er $e$, bruker du $\ln$ i stedet for $\lg$. Da blir utregningen kortest, fordi $\ln e^{kx} = kx$. Ta $\ln$ på begge sider og del på $k$:

  $$\ln e^{kx} = \ln c \quad\Rightarrow\quad kx = \ln c \quad\Rightarrow\quad x = \frac{\ln c}{k}$$

  Som før må $c > 0$, siden $e^{kx}$ alltid er positiv.

  Eksempel: Antall solgte enheter er $N(t) = 500e^{0{,}2t}$, der $t$ er måneder. Når er salget 2000 enheter?

  $$500e^{0{,}2t} = 2000 \quad\Rightarrow\quad e^{0{,}2t} = 4 \quad\Rightarrow\quad t = \frac{\ln 4}{0{,}2} \approx 6{,}93$$

  Salget når 2000 enheter etter omtrent 6,9 måneder.

  Vanlig feil: å ta $\lg$ når grunntallet er $e$. Det går an, men da får du $kx \cdot \lg e$ og mer regning. En annen feil er å glemme å dele på $k$ til slutt.
- **Opphøye**: $$\lg x = d \quad\Leftrightarrow\quad x = 10^d, \qquad \ln x = d \quad\Leftrightarrow\quad x = e^d$$

  I en logaritmelikning står den ukjente inni logaritmen. Da opphøyer du 10 (eller $e$) i begge sider. Potens og logaritme opphever hverandre, så $x$ blir stående alene. Det er bare definisjonen av logaritmen brukt baklengs.

  Fremgangsmåte: samle først alle logaritmene til ett ledd med logaritmereglene. Isoler $\lg x$, og opphøy til slutt.

  Eksempel: I eksamensoppgaven blir venstre side $3\lg x$, så

  $$3\lg x = 3 \quad\Rightarrow\quad \lg x = 1 \quad\Rightarrow\quad x = 10^1 = 10$$

  Med naturlig logaritme: $\ln x = 2$ gir $x = e^2 \approx 7{,}39$.

  Vanlig feil: å bytte om grunntall og eksponent. $\lg x = 2$ gir $x = 10^2 = 100$, ikke $x = 2^{10}$. Husk også å sjekke at løsningen gir et positivt tall inni hver logaritme i den opprinnelige likningen.
- **Andregradslikning i forkledning** (sett $u = a^x$ eller $u = \ln x$): $$u^2 + pu + q = 0$$

  Noen likninger er andregradslikninger der den ukjente er $a^x$ eller $\ln x$. Du kjenner dem igjen på at samme uttrykk står både i andre og i første potens. For eksempel er $e^{2x} = \left(e^x\right)^2$ og $9^x = \left(3^x\right)^2$.

  Fremgangsmåte:

  1. Sett $u$ lik uttrykket, for eksempel $u = 3^x$.
  2. Løs andregradslikningen i $u$ med faktorisering eller abc-formelen.
  3. Gå tilbake og løs for $x$ for hver gyldig $u$.

  Eksempel: $9^x - 4 \cdot 3^x + 3 = 0$. Sett $u = 3^x$:

  $$u^2 - 4u + 3 = (u - 1)(u - 3) = 0 \quad\Rightarrow\quad u = 1 \text{ eller } u = 3$$

  $3^x = 1$ gir $x = 0$, og $3^x = 3$ gir $x = 1$.

  Vanlig feil: å stoppe ved verdiene for $u$. Oppgaven spør etter $x$, så du må alltid gå tilbake.

## Nøkkelpunkter
- Isoler potensen før du tar logaritmen: $2^{2x + 1} - 3 = 29$ gir først $2^{2x + 1} = 32$.

  Logaritmereglene gjelder for produkter og potenser, ikke for summer og differanser. Står det et ledd som $-3$ ved siden av potensen, kan du ikke ta logaritmen ennå. Derfor isolerer du potensen først, akkurat som du isolerer $x$ i en vanlig likning.

  Fremgangsmåte: flytt tall som legges til eller trekkes fra. Del så på tallet foran potensen. Først når potensen står alene, tar du logaritmen eller skriver begge sider med samme grunntall.

  Eksempel: $2^{2x + 1} - 3 = 29$ gir $2^{2x + 1} = 32 = 2^5$. Da er $2x + 1 = 5$, så $x = 2$.

  Med et tall foran: $5 \cdot 1{,}04^x = 8$. Del på 5 først, så får du $1{,}04^x = 1{,}6$.

  Vanlig feil: å slå sammen tallet foran med grunntallet. $5 \cdot 1{,}04^x$ er ikke $5{,}2^x$. Eksponenten gjelder bare for $1{,}04$.
- Ser du $4^x$ og $2^x$ i samme likning, skriv $4^x = \left(2^x\right)^2$ og sett $u = 2^x$.

  $4^x$ og $2^x$ har ulike grunntall, men 4 er en potens av 2. Med potensreglene får du

  $$4^x = \left(2^2\right)^x = 2^{2x} = \left(2^x\right)^2$$

  Da står $2^x$ både i andre og i første potens, og likningen er en andregradslikning i $u = 2^x$.

  Eksempel: $4^x - 6 \cdot 2^x = 16$. Sett $u = 2^x$:

  $$u^2 - 6u - 16 = 0 \quad\Rightarrow\quad (u - 8)(u + 2) = 0$$

  $u = -2$ forkastes, fordi $2^x$ er positiv. $2^x = 8$ gir $x = 3$. Kontroll: $4^3 - 6 \cdot 2^3 = 64 - 48 = 16$.

  Det samme gjelder for $9^x$ og $3^x$, og for $e^{2x}$ og $e^x$.

  Vanlig feil: å skrive $4^x = 2 \cdot 2^x$. Sett inn $x = 2$ for å se at det er feil: $4^2 = 16$, men $2 \cdot 2^2 = 8$.
- $a^x$ er alltid positiv. Forkast negative løsninger for $u = a^x$ eller $u = e^x$.

  Et positivt grunntall gir alltid et positivt svar, uansett eksponent. Grafen til $2^x$ ligger hele tiden over $x$-aksen. Derfor har $2^x = -2$ ingen løsning, og heller ikke $2^x = 0$.

  Fremgangsmåte: når du har løst andregradslikningen i $u$, ser du på fortegnet til hver løsning. Positive verdier gir en løsning for $x$. Negative verdier og null forkaster du, med en kort begrunnelse.

  Eksempel: $e^{2x} - e^x - 2 = 0$. Med $u = e^x$ får du

  $$u^2 - u - 2 = (u - 2)(u + 1) = 0 \quad\Rightarrow\quad u = 2 \text{ eller } u = -1$$

  $u = -1$ forkastes fordi $e^x > 0$. $e^x = 2$ gir $x = \ln 2 \approx 0{,}69$.

  Vanlig feil: å skrive $x = \ln(-1)$ som svar. En annen feil er å tro at hele likningen mangler løsning. Det er bare den negative verdien av $u$ som faller bort.
- Sjekk alltid at argumentet i logaritmen er positivt for løsningene du finner.

  Logaritmen er bare definert for positive tall. Når du slår sammen logaritmer, kan du likevel få en likning med flere løsninger enn den opprinnelige. $\lg x + \lg(x - 3)$ krever at både $x$ og $x - 3$ er positive. Den sammenslåtte $\lg\big(x(x - 3)\big)$ krever bare at produktet er positivt. Det er det også når begge faktorene er negative.

  Fremgangsmåte: løs likningen som vanlig. Sett så hver løsning inn i den opprinnelige likningen, og sjekk argumentet i hver logaritme.

  Eksempel: $\lg x + \lg(x - 3) = 1$ gir

  $$x(x - 3) = 10 \quad\Rightarrow\quad x^2 - 3x - 10 = 0 \quad\Rightarrow\quad x = 5 \text{ eller } x = -2$$

  $x = -2$ gir $\lg(-2)$, som ikke finnes, så den forkastes. $x = 5$ gir $\lg 5 + \lg 2 = \lg 10 = 1$. Løsningen er $x = 5$.

  Vanlig feil: å sjekke i den sammenslåtte likningen. Der passer også den falske løsningen, fordi $(-2) \cdot (-5) = 10$.

## Eksamensoppgaver
### eksamen-4: En eksponentiallikning og en logaritmelikning
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING
- regel: samme-grunntall, opphoye

#### a)
Løs likningen $$2^{2x + 1} - 3 = 29$$

##### Hint
Isoler potensen og skriv høyre side som en potens av 2.

##### Løsning
$$2^{2x + 1} = 32 = 2^5 \quad\Rightarrow\quad 2x + 1 = 5 \quad\Rightarrow\quad x = 2$$

##### Svar
løsninger: 2

#### b)
Løs likningen $$2\lg x + 3\lg x^2 + \lg\frac{1}{x^5} = 3$$

##### Hint
Skriv alle leddene som et tall ganger $\lg x$.

##### Løsning
$$2\lg x + 6\lg x - 5\lg x = 3 \quad\Rightarrow\quad 3\lg x = 3 \quad\Rightarrow\quad \lg x = 1 \quad\Rightarrow\quad x = 10$$

##### Svar
løsninger: 10

### eksamen-5: Andregradslikning i ln x
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING
- regel: andregradslikning-i-forkledning, opphoye

#### a)
Løs likningen $$(\ln x)^2 - 2\ln x - 3 = 0$$

##### Hint
Sett $u = \ln x$ og løs andregradslikningen.

##### Løsning
$$u^2 - 2u - 3 = (u - 3)(u + 1) = 0 \quad\Rightarrow\quad u = 3 \text{ eller } u = -1$$
$$\ln x = 3 \Rightarrow x = e^3, \qquad \ln x = -1 \Rightarrow x = e^{-1} = \frac{1}{e}$$

##### Svar
løsninger: e^3; e^(-1)

### eksamen-6: Eksponentiallikning med to potenser av 2
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING
- regel: andregradslikning-i-forkledning, samme-grunntall

#### a)
Løs likningen $$4^x - 6 \cdot 2^x = 16$$

##### Hint
$4^x = \left(2^x\right)^2$. Sett $u = 2^x$.

##### Løsning
$$u^2 - 6u - 16 = 0 \quad\Rightarrow\quad (u - 8)(u + 2) = 0$$
$u = 2^x > 0$, så $u = -2$ forkastes. $2^x = 8$ gir $x = 3$.

##### Svar
løsninger: 3

## Øvingsoppgaver
### oving-3: Når når verdien 8?
- nivå: middels
- regel: ta-logaritmen

#### a)
Løs likningen $5 \cdot 1{,}04^x = 8$. Gi svaret med to desimaler.

##### Hint
Del på 5, og ta logaritmen på begge sider.

##### Løsning
$$1{,}04^x = 1{,}6 \quad\Rightarrow\quad x = \frac{\lg 1{,}6}{\lg 1{,}04} \approx 11{,}98$$

##### Svar
tall: 11,98 ± 0,01

### oving-4: Andregradslikning i e^x
- nivå: vanskelig
- regel: andregradslikning-i-forkledning, naturlig-logaritme

#### a)
Løs likningen $e^{2x} - 5e^x + 6 = 0$.

##### Hint
Sett $u = e^x$, så $e^{2x} = u^2$.

##### Løsning
$$u^2 - 5u + 6 = (u - 2)(u - 3) = 0 \quad\Rightarrow\quad u = 2 \text{ eller } u = 3$$
$$x = \ln 2 \quad\text{eller}\quad x = \ln 3$$

##### Svar
løsninger: ln(2); ln(3)

### oving-5: Logaritmelikning med en falsk løsning
- nivå: vanskelig
- regel: opphoye

#### a)
Løs likningen $\lg(x + 3) + \lg x = 1$.

##### Hint
Slå sammen til én logaritme, opphøy, og sjekk at argumentene er positive.

##### Løsning
$$\lg\big(x(x + 3)\big) = 1 \quad\Rightarrow\quad x^2 + 3x = 10 \quad\Rightarrow\quad (x + 5)(x - 2) = 0$$
$x = -5$ gir $\lg(-5)$, som ikke er definert. Den eneste løsningen er $x = 2$.

##### Svar
løsninger: 2

## Flervalg
### flervalg-1
- regel: samme-grunntall

Løs likningen $3^{x + 1} = 81$.

- [x] $x = 3$
  Riktig. $81 = 3^4$, så $3^{x + 1} = 3^4$ gir $x + 1 = 4$ og $x = 3$.
- [ ] $x = 4$
  Du har satt $x = 4$, men det er $x + 1$ som er lik 4. Trekk fra 1: $x = 3$.
- [ ] $x = 26$
  Du har delt 81 på 3 og trukket fra 1. Skriv heller 81 som en potens av 3, og sett eksponentene like.
- [ ] $x = 80$
  Du har satt eksponenten lik 81. Begge sidene må ha samme grunntall først: $81 = 3^4$.

### flervalg-2
- regel: ta-logaritmen

Løs likningen $2^x = 10$.

- [x] $x = \frac{1}{\lg 2} \approx 3{,}32$
  Riktig. $x = \frac{\lg 10}{\lg 2} = \frac{1}{\lg 2}$. Sjekk: $2^{3{,}32} \approx 10$.
- [ ] $x = \lg 5$
  Du har regnet $\frac{\lg 10}{\lg 2}$ som $\lg\frac{10}{2}$. Del de to logaritmene på hverandre i stedet.
- [ ] $x = 5$
  Du har delt 10 på 2. Eksponenten finner du med logaritmer: $x = \frac{\lg 10}{\lg 2}$. Sjekk: $2^5 = 32$.
- [ ] $x = \lg 2$
  Brøken er snudd. Det er $\lg c$ som står i telleren: $x = \frac{\lg 10}{\lg 2}$.

### flervalg-3
- regel: naturlig-logaritme

Løs likningen $e^{2x} = 7$.

- [x] $x = \frac{\ln 7}{2}$
  Riktig. Ta $\ln$ på begge sider: $2x = \ln 7$, så $x = \frac{\ln 7}{2} \approx 0{,}97$.
- [ ] $x = \ln 7$
  Du har glemt å dele på $k = 2$. Etter at du har tatt $\ln$, står det $2x = \ln 7$.
- [ ] $x = \ln\frac{7}{2}$
  Du har delt 7 på 2 inni logaritmen. Det er $2x$ som er lik $\ln 7$, så du deler $\ln 7$ på 2.
- [ ] $x = \frac{\lg 7}{2}$
  Grunntallet er $e$, så du må bruke $\ln$. Med $\lg$ får du $2x \cdot \lg e = \lg 7$, ikke $2x = \lg 7$.

### flervalg-4
- regel: opphoye

Løs likningen $\lg x = 3$.

- [x] $x = 1000$
  Riktig. $\lg x = 3$ betyr $x = 10^3 = 1000$.
- [ ] $x = 3^{10}$
  Du har byttet om grunntall og eksponent. Grunntallet til $\lg$ er 10, så $x = 10^3$.
- [ ] $x = 30$
  Du har ganget 10 med 3. Du skal opphøye: $x = 10^3$.
- [ ] $x = e^3$
  Det er løsningen av $\ln x = 3$. Her står det $\lg$, med grunntall 10, så $x = 10^3$.

### flervalg-5
- regel: samme-grunntall

Løs likningen $3 \cdot 2^x = 24$.

- [x] $x = 3$
  Riktig. Isoler potensen først: $2^x = 8 = 2^3$, så $x = 3$.
- [ ] $x = \frac{\lg 24}{\lg 6}$
  Du har slått sammen 3 og 2 til $6^x$. Eksponenten gjelder bare grunntallet 2, så del på 3 først.
- [ ] $x = \frac{\lg 24}{\lg 2}$
  Du har tatt logaritmen før du isolerte potensen. Del på 3 først: $2^x = 8$.
- [ ] $x = 8$
  Du har stoppet ved $2^x = 8$. Det er $x$ du skal finne: $8 = 2^3$, så $x = 3$.

### flervalg-6
- regel: andregradslikning-i-forkledning

Løs likningen $e^{2x} - 3e^x + 2 = 0$.

- [x] $x = 0$ eller $x = \ln 2$
  Riktig. Med $u = e^x$ får du $u^2 - 3u + 2 = (u - 1)(u - 2) = 0$. $e^x = 1$ gir $x = 0$, og $e^x = 2$ gir $x = \ln 2$.
- [ ] $x = 1$ eller $x = 2$
  Det er verdiene for $u = e^x$. Du må gå tilbake til $x$: $e^x = 1$ og $e^x = 2$.
- [ ] Bare $x = \ln 2$
  Du har mistet $e^x = 1$. Den gir $x = \ln 1 = 0$, som er en gyldig løsning.
- [ ] $x = e$ eller $x = e^2$
  Du har opphøyd $e$ i verdiene for $u$. Men $u = e^x$, så du må ta $\ln$: $x = \ln 1$ og $x = \ln 2$.

### flervalg-7
- regel: andregradslikning-i-forkledning

Løs likningen $4^x - 2^x - 12 = 0$.

- [x] $x = 2$
  Riktig. Med $u = 2^x$ er $4^x = u^2$, og $u^2 - u - 12 = (u - 4)(u + 3) = 0$. $u = -3$ forkastes fordi $2^x > 0$, og $2^x = 4$ gir $x = 2$.
- [ ] $x = 4$
  Det er verdien for $u = 2^x$. Gå tilbake til $x$: $2^x = 4$ gir $x = 2$.
- [ ] Likningen har ingen løsning.
  Bare $u = -3$ faller bort, fordi $2^x$ aldri er negativ. $u = 4$ gir en løsning.
- [ ] $x = \lg 4$
  Du har glemt å dele på $\lg 2$. $2^x = 4$ gir $x = \frac{\lg 4}{\lg 2} = 2$.

### flervalg-8
- regel: opphoye

Løs likningen $\ln(x - 1) + \ln(x + 1) = \ln 8$.

- [x] $x = 3$
  Riktig. $\ln\big((x - 1)(x + 1)\big) = \ln 8$ gir $x^2 - 1 = 8$, så $x = \pm 3$. $x = -3$ gir $\ln(-4)$, som ikke finnes.
- [ ] $x = 3$ eller $x = -3$
  Du har ikke sjekket argumentene. $x = -3$ gir $\ln(-4)$ og $\ln(-2)$, som ikke er definert.
- [ ] $x = 4$
  Du har lagt sammen argumentene: $(x - 1) + (x + 1) = 2x$. En sum av logaritmer gir logaritmen av et produkt.
- [ ] $x = 9$
  Du har stoppet ved $x^2 = 9$. Ta kvadratroten: $x = 3$.

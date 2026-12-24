---
tittel: Eksponentiell vekst
rekkefølge: 1
---
Ved eksponentiell vekst endrer en størrelse seg med en fast prosent per tidsenhet. Med grunntall $e$ blir vekstfarten proporsjonal med størrelsen selv.

## Regler
- **Eksponentiell modell** (vekstfaktor $b = 1 + \frac{p}{100}$): $$f(x) = a \cdot b^{x}$$

  $a$ er verdien ved $x = 0$, og $p$ er den faste prosentvise endringen per tidsenhet. For hver tidsenhet blir størrelsen ganget med vekstfaktoren $b$. Etter $x$ tidsenheter er den derfor ganget med $b^x$. Ved nedgang er $p$ negativ, og $b$ blir mindre enn 1.

  Eksempel: 5000 kr står i banken med 4 % rente per år. Da er $b = 1{,}04$ og

  $$f(10) = 5000 \cdot 1{,}04^{10} \approx 7401$$

  En nedgang på 12 % per år gir $b = 1 - 0{,}12 = 0{,}88$.

  Vanlig feil: å skrive $b = 1{,}4$ for 4 %, eller $b = 0{,}12$ for en nedgang på 12 %.
- **Med grunntall e** ($k = \ln b$): $$f(x) = a \cdot e^{kx}$$

  Ethvert positivt tall kan skrives som en potens av $e$: $b = e^{\ln b}$. Da er $b^x = e^{x\ln b} = e^{kx}$. De to formene beskriver altså samme funksjon. Formen med $e$ er enklest å derivere, og den er vanlig i naturvitenskap.

  Eksempel: $b = 1{,}04$ gir $k = \ln 1{,}04 \approx 0{,}0392$, så

  $$5000 \cdot 1{,}04^x = 5000 \cdot e^{0{,}0392x}$$

  Vanlig feil: å sette $k$ lik prosenten, $k = 0{,}04$. $k$ er bare omtrent lik $\frac{p}{100}$ når $p$ er liten.
- **Vekstfart**: $$f'(x) = k \cdot f(x)$$

  Derivasjon av $a \cdot e^{kx}$ gir $a \cdot k e^{kx}$, og det er $k$ ganger $f(x)$. Vekstfarten er altså proporsjonal med størrelsen selv. $k$ er den relative vekstfarten: hvor stor andel av seg selv størrelsen vokser med per tidsenhet, akkurat nå.

  Eksempel: For $f(x) = 5000e^{0{,}0392x}$ er $f(10) \approx 7401$. Da er

  $$f'(10) \approx 0{,}0392 \cdot 7401 \approx 290$$

  Etter 10 år vokser beløpet med omtrent 290 kr per år.

  Vanlig feil: å bruke vekstfaktoren $b$ i stedet for $k$. Med $f(x) = a \cdot b^x$ er $f'(x) = \ln b \cdot f(x)$.
- **Doblingstid** ($k > 0$) **og halveringstid** ($k < 0$): $$T_{\text{dobling}} = \frac{\ln 2}{k} \qquad T_{\text{halv}} = \frac{\ln 2}{-k}$$

  Doblingstiden $T$ er tiden det tar før størrelsen er dobbelt så stor. Fra $a e^{k(x + T)} = 2a e^{kx}$ får du $e^{kT} = 2$, så $kT = \ln 2$. Svaret er uavhengig av $a$ og $x$. Det tar like lang tid å doble seg, uansett hvor du starter. For halveringstiden gir $e^{kT} = \frac{1}{2}$ at $kT = -\ln 2$. Siden $k < 0$, blir $T$ positiv.

  Eksempel: Med $k = 0{,}0392$ er doblingstiden

  $$T = \frac{\ln 2}{0{,}0392} \approx 17{,}7 \text{ år}$$

  Vanlig feil: å få negativ halveringstid ved å glemme minustegnet foran $k$.

## Nøkkelpunkter
- $a$ er startverdien, og $b$ er vekstfaktoren. $b > 1$ gir vekst, og $0 < b < 1$ gir nedgang.

  Setter du inn $x = 0$, får du $f(0) = a \cdot b^0 = a$. Derfor er $a$ startverdien. Vekstfaktoren forteller hva størrelsen ganges med per tidsenhet. Prosenten finner du som $p = (b - 1) \cdot 100$.

  Eksempel: $f(x) = 300 \cdot 0{,}85^x$ starter på 300 og avtar med 15 % per tidsenhet, fordi $(0{,}85 - 1) \cdot 100 = -15$. $g(x) = 1200 \cdot 1{,}025^x$ starter på 1200 og øker med $2{,}5$ % per tidsenhet.

  Vanlig feil: å tolke $b = 0{,}85$ som en nedgang på 85 %. Det er 85 % som blir igjen, så nedgangen er 15 %.
- Gjør om mellom formene med $k = \ln b$ og $b = e^k$.

  De to formene $a \cdot b^x$ og $a \cdot e^{kx}$ er like når $b = e^k$. Bruk $\ln$ for å gå fra $b$ til $k$, og $e$ opphøyd i $k$ for å gå tilbake. Er $0 < b < 1$, blir $k$ negativ.

  Eksempel: $f(x) = 200e^{0{,}05x}$ har $b = e^{0{,}05} \approx 1{,}0513$. Det er en vekst på omtrent $5{,}13$ % per tidsenhet. Omvendt gir $0{,}85^x$

  $$k = \ln 0{,}85 \approx -0{,}163$$

  Vanlig feil: å bruke $b = 1 + k$. Det er bare en tilnærming, og den blir dårlig når $k$ er stor.
- $f'(x) = k f(x)$ betyr at jo større størrelsen er, desto raskere vokser den. Det er kjennetegnet på eksponentiell vekst.

  Når veksten er proporsjonal med størrelsen, er modellen eksponentiell. Det passer for bakterier som deler seg, og for penger med rentes rente. Dobbelt så mye gir dobbelt så rask vekst.

  Slik bruker du det: står det i oppgaven at noe vokser med en fast andel av seg selv, kan du sette opp $f(t) = a e^{kt}$ direkte.

  Eksempel: $f(t) = 500e^{0{,}2t}$ har $f'(t) = 0{,}2 \cdot f(t)$. Når $f = 500$, vokser den med 100 per tidsenhet. Når $f = 1000$, vokser den med 200 per tidsenhet.

  Vanlig feil: å blande med lineær vekst. Ved lineær vekst er vekstfarten konstant. Ved eksponentiell vekst øker den hele tiden.
- Eksponentiell vekst kan ikke vare evig. Når ressursene blir begrensende, passer ofte en logistisk modell bedre.

  En eksponentiell modell vokser over alle grenser. I virkeligheten begrenser mat, plass eller andre ressurser veksten. Da flater kurven ut mot en øvre grense, bæreevnen. En logistisk modell $N(t) = \frac{C}{1 + a e^{-kt}}$ har denne egenskapen.

  Eksempel: Byen med $f(x) = 2000 \cdot 1{,}03^x$ ville etter 300 år hatt

  $$2000 \cdot 1{,}03^{300} \approx 14 \text{ millioner}$$

  innbyggere. Det er neppe realistisk.

  Slik bruker du det: flater dataene ut, eller nevner oppgaven en øvre grense, velger du logistisk modell. Vanlig feil: å bruke modellen langt utenfor området dataene dekker.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Befolkningsvekst
- nivå: lett
- regel: eksponentiell-modell

#### a)
En by har 2000 innbyggere, og folketallet øker med 3 % per år. Lag en modell $f(x)$ for folketallet etter $x$ år, og finn når folketallet passerer 3000.

##### Hint
Vekstfaktoren er $1{,}03$. Løs $f(x) = 3000$ med logaritmer.

##### Løsning
$$f(x) = 2000 \cdot 1{,}03^{x}$$
$$1{,}03^{x} = 1{,}5 \quad\Rightarrow\quad x = \frac{\ln 1{,}5}{\ln 1{,}03} \approx 13{,}7$$
Folketallet passerer 3000 etter omtrent 13,7 år, altså i løpet av det 14. året.

##### Svar
[f(x)] uttrykk: 2000 * 1,03^x
[antall år] tall: 13,7 ± 0,1

### oving-2: Radioaktivt henfall
- nivå: middels
- regel: med-grunntall-e, doblingstid, vekstfart

#### a)
Et radioaktivt stoff har halveringstid 5 døgn. Ved $t = 0$ er det 80 mg av stoffet. Lag en modell $m(t) = 80e^{kt}$, og finn hvor mye som er igjen etter 12 døgn.

##### Hint
Bruk at $m(5) = 40$ for å finne $k$.

##### Løsning
$$80e^{5k} = 40 \quad\Rightarrow\quad k = \frac{\ln \frac{1}{2}}{5} = -\frac{\ln 2}{5} \approx -0{,}139$$
$$m(12) = 80e^{-\frac{12\ln 2}{5}} \approx 15{,}2$$
Etter 12 døgn er det omtrent 15,2 mg igjen.

##### Svar
tall: 15,2 ± 0,1

#### b)
Hvor raskt minker mengden etter 12 døgn?

##### Hint
Bruk $m'(t) = k \cdot m(t)$.

##### Løsning
$$m'(12) = k \cdot m(12) \approx -0{,}139 \cdot 15{,}2 \approx -2{,}1$$
Mengden minker med omtrent 2,1 mg per døgn etter 12 døgn.

##### Svar
tall: 2,1 ± 0,1

## Flervalg
### flervalg-1
- regel: eksponentiell-modell

En bil er verdt 500 000 kr, og verdien synker med 12 % per år. Hvilken modell gir verdien etter $x$ år?

- [x] $f(x) = 500\,000 \cdot 0{,}88^{x}$
  Riktig. En nedgang på 12 % gir vekstfaktoren $b = 1 - \frac{12}{100} = 0{,}88$.
- [ ] $f(x) = 500\,000 \cdot 0{,}12^{x}$
  $0{,}12$ er nedgangen, ikke det som blir igjen. Hvert år er 88 % igjen, så $b = 0{,}88$.
- [ ] $f(x) = 500\,000 \cdot 1{,}12^{x}$
  $1{,}12$ gir en økning på 12 %. Ved nedgang trekker du fra: $b = 1 - 0{,}12$.
- [ ] $f(x) = 500\,000 - 60\,000x$
  Det er en lineær modell der verdien synker med et fast beløp. Når den synker med en fast prosent, er modellen eksponentiell.

### flervalg-2
- regel: eksponentiell-modell

En størrelse er gitt ved $f(x) = 40 \cdot 0{,}85^{x}$. Hva forteller tallet $0{,}85$?

- [x] Størrelsen minker med 15 % per tidsenhet.
  Riktig. $b = 0{,}85 = 1 - 0{,}15$, så 85 % blir igjen og 15 % forsvinner hver tidsenhet.
- [ ] Størrelsen minker med 85 % per tidsenhet.
  Det er 85 % som blir igjen. Nedgangen er $100\,\% - 85\,\% = 15\,\%$.
- [ ] Størrelsen øker med 85 % per tidsenhet.
  $b < 1$ gir nedgang. En økning på 85 % ville gitt $b = 1{,}85$.
- [ ] Størrelsen minker med $0{,}85$ per tidsenhet.
  Det beskriver lineær nedgang. $0{,}85$ er en faktor du ganger med hver tidsenhet.

### flervalg-3
- regel: med-grunntall-e

Skriv $f(x) = 200 \cdot 1{,}05^{x}$ på formen $f(x) = 200e^{kx}$. Hva er $k$, avrundet til fire desimaler?

- [x] $k = \ln 1{,}05 \approx 0{,}0488$
  Riktig. $b = e^k$ gir $k = \ln b = \ln 1{,}05 \approx 0{,}0488$.
- [ ] $k = 0{,}05$
  Du har satt $k$ lik prosenten. $k$ er bare omtrent lik $\frac{p}{100}$. Det nøyaktige er $k = \ln 1{,}05$.
- [ ] $k = 1{,}05$
  $1{,}05$ er vekstfaktoren $b$. Sammenhengen er $b = e^k$, så $k = \ln b$.
- [ ] $k = e^{1{,}05} \approx 2{,}86$
  Du har brukt sammenhengen feil vei. $b = e^k$, så $k = \ln b$, ikke $e^b$.

### flervalg-4
- regel: vekstfart

En bakteriekultur følger $f(t) = 300e^{0{,}2t}$. Hva er vekstfarten i det øyeblikket kulturen har 500 bakterier?

- [x] 100 bakterier per tidsenhet
  Riktig. $f'(t) = 0{,}2 \cdot f(t) = 0{,}2 \cdot 500 = 100$.
- [ ] 60 bakterier per tidsenhet
  Du har brukt startverdien. Vekstfarten er $k$ ganger størrelsen nå: $0{,}2 \cdot 500$, ikke $0{,}2 \cdot 300$.
- [ ] Omtrent 611 bakterier per tidsenhet
  Du har brukt vekstfaktoren $b = e^{0{,}2} \approx 1{,}22$ i stedet for $k = 0{,}2$. $f'(t) = k \cdot f(t)$.
- [ ] $0{,}2$ bakterier per tidsenhet
  $0{,}2$ er $k$. Vekstfarten er $k \cdot f(t)$, så du må gange med 500.

### flervalg-5
- regel: doblingstid

En investering vokser etter $f(t) = a \cdot e^{0{,}07t}$, med $t$ i år. Hva er doblingstiden?

- [x] Omtrent 9,9 år
  Riktig. $T = \frac{\ln 2}{k} = \frac{\ln 2}{0{,}07} \approx 9{,}9$.
- [ ] Omtrent 0,10 år
  Du har snudd brøken. Doblingstiden er $\frac{\ln 2}{k}$, ikke $\frac{k}{\ln 2}$.
- [ ] Omtrent 28,6 år
  Du har brukt $2$ i stedet for $\ln 2$. $e^{kT} = 2$ gir $kT = \ln 2$.
- [ ] Omtrent 14,3 år
  Du har regnet $\frac{1}{0{,}07}$ og glemt $\ln 2$ i telleren.

### flervalg-6
- regel: doblingstid

Mengden av et stoff er $m(t) = 50e^{-0{,}1t}$ gram. Hva er halveringstiden?

- [x] Omtrent 6,9
  Riktig. $T_{\text{halv}} = \frac{\ln 2}{-k} = \frac{\ln 2}{0{,}1} \approx 6{,}9$.
- [ ] Omtrent $-6{,}9$
  Du har glemt minustegnet foran $k$. Med $k = -0{,}1$ er $-k = 0{,}1$, og halveringstiden blir positiv.
- [ ] $5$
  Du har brukt $\frac{1}{2}$ i stedet for $\ln 2$, og regnet $\frac{0{,}5}{0{,}1}$. $e^{-0{,}1T} = \frac{1}{2}$ gir $0{,}1T = \ln 2$.
- [ ] $10$
  Du har regnet $\frac{1}{0{,}1}$ og glemt $\ln 2$ i telleren.

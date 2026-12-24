---
tittel: Derivasjonsregler
rekkefølge: 1
---
Med noen få regler kan vi derivere alle funksjonene i S2: polynomer, $e^x$, $\ln x$ og sammensetninger av dem. Kjerneregelen er den som oftest glemmes.

## Regler
- **Potensregelen**: $$\left(x^n\right)' = n\,x^{n - 1}$$

  En potens av $x$ deriveres ved å flytte eksponenten $n$ ned foran som faktor og trekke $1$ fra eksponenten. Regelen gjelder for alle reelle $n$, også negative tall og brøker.

  Hvorfor: for $n = 2$ er stigningen mellom $x$ og $x + h$

  $$\frac{(x + h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h$$

  Når $h$ går mot $0$, får vi $2x$. Det er $n\,x^{n - 1}$ med $n = 2$. En konstant faktor blir stående, og en sum deriveres ledd for ledd.

  Bruk regelen på alle polynomer, for eksempel kostnadsfunksjoner. Skriv om røtter og brøker til potenser først: $\sqrt{x} = x^{\frac{1}{2}}$ og $\frac{1}{x} = x^{-1}$.

  Eksempel: $K(x) = 0{,}01x^2 + 20x + 5000$ gir $K'(x) = 0{,}02x + 20$. Grensekostnaden ved $x = 100$ er $K'(100) = 22$ kroner per enhet.

  Vanlig feil: å derivere en konstant til noe annet enn $0$. Leddet $5000$ forsvinner når du deriverer.
- **Eksponentialfunksjoner** ($k$ konstant): $$\left(e^{kx}\right)' = k\,e^{kx} \qquad \left(a^x\right)' = a^x \ln a$$

  Funksjonen $e^x$ er sin egen deriverte. Står det et tall $k$ foran $x$ i eksponenten, kommer $k$ ned som en faktor. For et annet grunntall $a$ ganger du med $\ln a$.

  Hvorfor: $kx$ er en kjerne med derivert $k$, så kjerneregelen gir $k\,e^{kx}$. Siden $a = e^{\ln a}$, er $a^x = e^{x \ln a}$. Det er $e^{kx}$ med $k = \ln a$, og derfor er $\left(a^x\right)' = a^x \ln a$.

  Bruk reglene på vekstmodeller, for eksempel kapital, folketall og smitte. $k > 0$ gir vekst, og $k < 0$ gir nedgang.

  Eksempel: et beløp vokser som $B(t) = 5000 \cdot 1{,}04^t$. Da er

  $$B'(t) = 5000 \cdot 1{,}04^t \cdot \ln 1{,}04$$

  Etter 10 år er $B'(10) \approx 290$. Beløpet vokser altså med om lag 290 kroner per år akkurat da.

  Vanlig feil: å bruke potensregelen på $a^x$ og skrive $x \cdot a^{x - 1}$. Potensregelen gjelder bare når $x$ står i grunntallet, ikke i eksponenten.
- **Logaritmen** ($x > 0$): $$\left(\ln x\right)' = \frac{1}{x}$$

  Den deriverte av $\ln x$ er $\frac{1}{x}$. Stigningen er stor for små $x$ og blir mindre jo større $x$ er. Grafen vokser hele tiden, men stadig langsommere.

  Hvorfor: $\ln x$ er den omvendte funksjonen til $e^x$. Grafen til $\ln x$ er grafen til $e^x$ speilet om linjen $y = x$. Da blir stigningstallene omvendte. I punktet $\left(x, \ln x\right)$ er stigningen $\frac{1}{e^{\ln x}} = \frac{1}{x}$.

  Bruk regelen på logaritmiske modeller og når du deriverer $\ln$ av et uttrykk sammen med kjerneregelen: $(\ln u)' = \frac{u'}{u}$.

  Eksempel: $f(x) = 3\ln x$ gir $f'(x) = \frac{3}{x}$, så $f'(6) = \frac{3}{6} = 0{,}5$.

  Vanlig feil: å tro at $(\ln 2x)' = \frac{2}{x}$. Kjerneregelen gir $\frac{2}{2x} = \frac{1}{x}$. Husk også at $\ln x$ bare er definert for $x > 0$.
- **Kjerneregelen** ($u$ er kjernen): $$\big(g(u(x))\big)' = g'(u) \cdot u'(x)$$

  En sammensatt funksjon har en ytre funksjon $g$ og en indre funksjon $u(x)$, kalt kjernen. Du deriverer den ytre funksjonen og lar kjernen stå urørt inni. Så ganger du med den deriverte av kjernen.

  Hvorfor: endrer $x$ seg litt, endrer $u$ seg $u'(x)$ ganger så mye. Den endringen i $u$ gir igjen en endring i $g$ som er $g'(u)$ ganger så stor. Til sammen blir faktoren $g'(u) \cdot u'(x)$.

  Bruk regelen når det står et uttrykk i stedet for bare $x$: i en potens, i en eksponent eller inni $\ln$.

  Eksempel: $f(x) = \left(x^2 + 3\right)^4$. Kjernen er $u = x^2 + 3$ med $u' = 2x$:

  $$f'(x) = 4\left(x^2 + 3\right)^3 \cdot 2x = 8x\left(x^2 + 3\right)^3$$

  Vanlig feil: å glemme å gange med $u'(x)$. Det er den vanligste feilen i hele derivasjonskapitlet.
- **Produktregelen**: $$(u \cdot v)' = u' \cdot v + u \cdot v'$$

  Er en funksjon et produkt av to faktorer $u$ og $v$, deriverer du én faktor om gangen. Du deriverer den første og lar den andre stå. Så legger du til den første ganget med den deriverte av den andre.

  Hvorfor: tenk på $u \cdot v$ som arealet av et rektangel med sider $u$ og $v$. Vokser begge sidene litt, kommer det en stripe $u' \cdot v$ langs den ene siden og en stripe $u \cdot v'$ langs den andre. Det lille hjørnet mellom dem forsvinner når endringen går mot null.

  Bruk regelen på inntekt $I(x) = x \cdot p(x)$ og på uttrykk som $x\,e^{kx}$.

  Eksempel: $I(x) = 100x\,e^{-0{,}01x}$. Med $u = 100x$ og $v = e^{-0{,}01x}$ blir

  $$I'(x) = 100\,e^{-0{,}01x} + 100x \cdot \left(-0{,}01\,e^{-0{,}01x}\right) = (100 - x)\,e^{-0{,}01x}$$

  Inntekten er størst ved $x = 100$, der $I'(x) = 0$.

  Vanlig feil: å skrive $(u \cdot v)' = u' \cdot v'$. Det gir feil svar nesten alltid.
- **Brøkregelen** ($v \neq 0$): $$\left(\frac{u}{v}\right)' = \frac{u' \cdot v - u \cdot v'}{v^2}$$

  En brøk med $x$ både i teller og nevner deriveres med denne regelen. Telleren i svaret er «derivert teller ganger nevner minus teller ganger derivert nevner». Nevneren i svaret er den gamle nevneren i andre.

  Hvorfor: skriv $\frac{u}{v} = u \cdot v^{-1}$ og bruk produktregelen og kjerneregelen:

  $$u' \cdot v^{-1} + u \cdot \left(-v^{-2}\right) \cdot v' = \frac{u' \cdot v - u \cdot v'}{v^2}$$

  Bruk regelen på enhetskostnad $E(x) = \frac{K(x)}{x}$ og andre brøkfunksjoner. Er nevneren bare et tall, deler du heller hvert ledd på tallet.

  Eksempel: $f(x) = \frac{2x}{x + 1}$ har $u = 2x$, $u' = 2$, $v = x + 1$ og $v' = 1$:

  $$f'(x) = \frac{2(x + 1) - 2x \cdot 1}{(x + 1)^2} = \frac{2}{(x + 1)^2}$$

  Vanlig feil: å bytte rekkefølgen i telleren. $u \cdot v' - u' \cdot v$ gir feil fortegn på hele svaret.

## Nøkkelpunkter
- Se etter kjernen: i $e^{0{,}2t - 1}$ er kjernen $0{,}2t - 1$, og den deriverte blir $0{,}2\,e^{0{,}2t - 1}$.

  Når eksponenten er et uttrykk og ikke bare $x$, er den en kjerne. Da må du bruke kjerneregelen. Gå fram i tre steg:

  1. Finn kjernen: $u = 0{,}2t - 1$.
  2. Deriver kjernen: $u' = 0{,}2$.
  3. Den ytre funksjonen $e^u$ har seg selv som derivert. Svaret er $e^u \cdot u'$.

  Det gir $\left(e^{0{,}2t - 1}\right)' = 0{,}2\,e^{0{,}2t - 1}$. Eksponenten blir stående helt uendret.

  Eksempel: $f(t) = e^{0{,}2t - 1}$ gir $f'(5) = 0{,}2\,e^{0{,}2 \cdot 5 - 1} = 0{,}2\,e^0 = 0{,}2$. Står det en faktor foran, som $500\,e^{0{,}2t - 1}$, blir den deriverte $100\,e^{0{,}2t - 1}$.

  Vanlig feil: å behandle $e^{0{,}2t - 1}$ som en potens og trekke $1$ fra eksponenten. Potensregelen gjelder ikke når $t$ står i eksponenten.
- $\ln\left(x^2 + 1\right)$ deriveres med kjerneregelen: $\frac{2x}{x^2 + 1}$.

  Her er $\ln$ den ytre funksjonen og $x^2 + 1$ kjernen. Den ytre funksjonen gir $\frac{1}{u}$, og kjernen har derivert $2x$. Ganger du sammen, får du $\frac{2x}{x^2 + 1}$.

  Generelt gjelder:

  $$\left(\ln u\right)' = \frac{u'}{u}$$

  Du deler altså den deriverte av kjernen på kjernen selv. Det er en rask regel å huske.

  Eksempel: $h(x) = \ln\left(x^2 + 1\right)$ gir $h'(1) = \frac{2 \cdot 1}{1^2 + 1} = 1$. Siden $x^2 + 1 > 0$ for alle $x$, er funksjonen definert overalt. Fortegnet til $h'$ er det samme som fortegnet til $x$, så $h$ har bunnpunkt i $x = 0$.

  Vanlig feil: å svare $\frac{1}{x^2 + 1}$ og glemme å gange med $2x$. En annen feil er $\frac{1}{2x}$, som deler på den deriverte av kjernen i stedet for på kjernen.
- Faktoriser svaret, for eksempel $(2x - x^2)e^{-x} = x(2 - x)e^{-x}$. Da er fortegnslinja lett å lage.

  Etter produktregelen får du ofte en sum av ledd med samme faktor. Trekk ut fellesfaktorene. Da står den deriverte som et produkt, og hver faktor får sin egen linje i fortegnsskjemaet.

  Slik gjør du det for $g(x) = x^2 e^{-x}$:

  1. Produktregelen gir $g'(x) = 2x\,e^{-x} - x^2 e^{-x}$.
  2. Trekk ut $e^{-x}$: $g'(x) = \left(2x - x^2\right)e^{-x}$.
  3. Trekk ut $x$: $g'(x) = x(2 - x)e^{-x}$.

  Nå ser du nullpunktene $x = 0$ og $x = 2$. Faktoren $e^{-x}$ er alltid positiv, så den påvirker ikke fortegnet.

  Eksempel: for $x < 0$ er $g'$ negativ, for $0 < x < 2$ positiv og for $x > 2$ negativ. Da har $g$ et bunnpunkt i $(0, 0)$ og et toppunkt i $x = 2$, med $g(2) = 4e^{-2} \approx 0{,}54$.

  Vanlig feil: å dele likningen $g'(x) = 0$ på $x$. Da mister du løsningen $x = 0$.
- Sjekk med CAS på del 2, men vis regelen på del 1.

  På del 1 har du ingen hjelpemidler. Da må du vise hvilken regel du bruker og hva $u$ og $v$ er. Sensor må kunne se hvordan du kom fram til svaret.

  På del 2 kan du bruke CAS. Skriv inn funksjonen, la CAS derivere og vis utskriften i besvarelsen. Du kan også bruke CAS til å kontrollere et svar du har regnet ut for hånd.

  Eksempel: på del 1 skal du derivere $f(x) = x\,e^{2x}$. Skriv $u = x$, $v = e^{2x}$, $u' = 1$ og $v' = 2e^{2x}$. Det gir

  $$f'(x) = e^{2x} + 2x\,e^{2x} = (1 + 2x)\,e^{2x}$$

  På del 2 kan du sjekke at CAS gir samme uttrykk. Ser svarene ulike ut, sett inn et tall som $x = 0{,}5$ i begge. Gir de samme verdi, her $2e \approx 5{,}44$, er de trolig like.

  Vanlig feil: å bare skrive svaret fra CAS uten å vise hva du skrev inn. Sensor må kunne se framgangsmåten.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Deriver en sum av funksjoner
- nivå: lett
- regel: eksponentialfunksjoner, logaritmen, potensregelen

#### a)
Deriver $f(x) = 3e^{2x} - 4\ln x + x^3$, $x > 0$.

##### Hint
Deriver ledd for ledd. Bruk $\left(e^{kx}\right)' = k\,e^{kx}$ på det første leddet.

##### Løsning
$$f'(x) = 3 \cdot 2e^{2x} - 4 \cdot \frac{1}{x} + 3x^2 = 6e^{2x} - \frac{4}{x} + 3x^2$$

##### Svar
uttrykk: 6e^(2x) - 4/x + 3x^2

### oving-2: Produktregel og kjerneregel
- nivå: middels
- regel: produktregelen, kjerneregelen, eksponentialfunksjoner, logaritmen

#### a)
Deriver $g(x) = x^2 e^{-x}$ og faktoriser svaret.

##### Hint
Bruk produktregelen med $u = x^2$ og $v = e^{-x}$. Husk at $\left(e^{-x}\right)' = -e^{-x}$.

##### Løsning
$$g'(x) = 2x \cdot e^{-x} + x^2 \cdot \left(-e^{-x}\right) = \left(2x - x^2\right)e^{-x} = x(2 - x)e^{-x}$$

##### Svar
uttrykk: x(2 - x)e^(-x)
form: faktorisert

#### b)
Deriver $h(x) = \ln\left(x^2 + 1\right)$.

##### Hint
Kjernen er $u = x^2 + 1$, og $(\ln u)' = \frac{1}{u} \cdot u'$.

##### Løsning
$$h'(x) = \frac{1}{x^2 + 1} \cdot 2x = \frac{2x}{x^2 + 1}$$

##### Svar
uttrykk: 2x/(x^2 + 1)

## Flervalg
### flervalg-1
- regel: potensregelen

Deriver $f(x) = 2x^3 - 5x + 7$.

- [x] $f'(x) = 6x^2 - 5$
  Riktig. $\left(2x^3\right)' = 2 \cdot 3x^2 = 6x^2$, $(-5x)' = -5$, og konstanten $7$ forsvinner.
- [ ] $f'(x) = 6x^2 + 2$
  Du har latt konstanten $7$ stå igjen og lagt den til $-5$. Den deriverte av en konstant er $0$.
- [ ] $f'(x) = 6x^3 - 5$
  Du har flyttet eksponenten ned, men glemt å trekke $1$ fra den. $\left(x^3\right)' = 3x^2$.
- [ ] $f'(x) = 2x^2 - 5$
  Du har trukket $1$ fra eksponenten, men glemt å gange med den. $\left(2x^3\right)' = 2 \cdot 3x^2 = 6x^2$.

### flervalg-2
- regel: potensregelen

Deriver $f(x) = 4\sqrt{x}$, der $x > 0$.

- [x] $f'(x) = \frac{2}{\sqrt{x}}$
  Riktig. $4\sqrt{x} = 4x^{\frac{1}{2}}$ gir $4 \cdot \frac{1}{2}x^{-\frac{1}{2}} = 2x^{-\frac{1}{2}} = \frac{2}{\sqrt{x}}$.
- [ ] $f'(x) = 2\sqrt{x}$
  Du har ganget med $\frac{1}{2}$, men glemt å trekke $1$ fra eksponenten. Den nye eksponenten er $\frac{1}{2} - 1 = -\frac{1}{2}$.
- [ ] $f'(x) = \frac{8}{3}x^{\frac{3}{2}}$
  Du har lagt til $1$ i eksponenten og delt på den nye. Det er integrasjon. Ved derivasjon trekker du fra $1$.
- [ ] $f'(x) = \frac{1}{2\sqrt{x}}$
  Det er den deriverte av $\sqrt{x}$. Du har glemt faktoren $4$ foran, og den blir stående.

### flervalg-3
- regel: eksponentialfunksjoner

Deriver $f(x) = 3e^{2x}$.

- [x] $f'(x) = 6e^{2x}$
  Riktig. $\left(e^{kx}\right)' = k\,e^{kx}$ med $k = 2$, så $f'(x) = 3 \cdot 2e^{2x} = 6e^{2x}$.
- [ ] $f'(x) = 3e^{2x}$
  Bare $e^x$ er sin egen deriverte. Med $e^{2x}$ må du gange med $k = 2$.
- [ ] $f'(x) = 6x\,e^{2x - 1}$
  Du har brukt potensregelen. Den gjelder ikke når $x$ står i eksponenten.
- [ ] $f'(x) = 6x\,e^{2x}$
  Du har ganget med hele eksponenten $2x$. Du skal gange med den deriverte av eksponenten, som er $2$.

### flervalg-4
- regel: eksponentialfunksjoner

Et beløp vokser som $B(t) = 1000 \cdot 1{,}05^t$. Hva er $B'(t)$?

- [x] $B'(t) = 1000 \cdot 1{,}05^t \cdot \ln 1{,}05$
  Riktig. $\left(a^t\right)' = a^t \ln a$ med $a = 1{,}05$.
- [ ] $B'(t) = 1000t \cdot 1{,}05^{t - 1}$
  Du har brukt potensregelen. Her står $t$ i eksponenten, så du må bruke $\left(a^t\right)' = a^t \ln a$.
- [ ] $B'(t) = 1000 \cdot 1{,}05^t$
  Bare $e^t$ er sin egen deriverte. For et annet grunntall må du gange med $\ln a$.
- [ ] $B'(t) = 1000 \cdot 1{,}05^t \cdot 0{,}05$
  Du har ganget med vekstraten $0{,}05$. Riktig faktor er $\ln 1{,}05 \approx 0{,}0488$.

### flervalg-5
- regel: kjerneregelen

Deriver $f(x) = \left(x^2 + 3\right)^4$.

- [x] $f'(x) = 8x\left(x^2 + 3\right)^3$
  Riktig. Kjernen $u = x^2 + 3$ har $u' = 2x$, så $f'(x) = 4\left(x^2 + 3\right)^3 \cdot 2x$.
- [ ] $f'(x) = 4\left(x^2 + 3\right)^3$
  Du har glemt å gange med den deriverte av kjernen, $u' = 2x$.
- [ ] $f'(x) = 4(2x)^3$
  Du har byttet ut kjernen med den deriverte av kjernen. Kjernen skal stå urørt inni, og så ganger du med $u' = 2x$.
- [ ] $f'(x) = 8x\left(x^2 + 3\right)^4$
  Du har glemt å trekke $1$ fra eksponenten. Den ytre deriverte er $4u^3$.

### flervalg-6
- regel: logaritmen, kjerneregelen

Deriver $f(x) = \ln\left(x^2 + 4\right)$.

- [x] $f'(x) = \frac{2x}{x^2 + 4}$
  Riktig. $(\ln u)' = \frac{u'}{u}$ med $u = x^2 + 4$ og $u' = 2x$.
- [ ] $f'(x) = \frac{1}{x^2 + 4}$
  Du har glemt å gange med den deriverte av kjernen, $u' = 2x$.
- [ ] $f'(x) = \frac{1}{2x}$
  Du har delt på den deriverte av kjernen. Riktig er å dele den deriverte av kjernen på kjernen selv: $\frac{u'}{u}$.
- [ ] $f'(x) = \frac{2}{x}$
  Du har delt opp $\ln\left(x^2 + 4\right)$ som $\ln x^2 + \ln 4$. Logaritmen av en sum kan ikke deles opp slik. Bruk kjerneregelen.

### flervalg-7
- regel: produktregelen, kjerneregelen

Deriver $f(x) = x\,e^{2x}$.

- [x] $f'(x) = (1 + 2x)\,e^{2x}$
  Riktig. $u = x$ og $v = e^{2x}$ gir $1 \cdot e^{2x} + x \cdot 2e^{2x} = (1 + 2x)\,e^{2x}$.
- [ ] $f'(x) = 2e^{2x}$
  Du har ganget de deriverte: $u' \cdot v' = 1 \cdot 2e^{2x}$. Produktregelen er $u' \cdot v + u \cdot v'$.
- [ ] $f'(x) = 2x\,e^{2x}$
  Du har bare tatt med $u \cdot v'$. Leddet $u' \cdot v = e^{2x}$ mangler.
- [ ] $f'(x) = e^{2x}$
  Du har bare tatt med $u' \cdot v$. Leddet $u \cdot v' = 2x\,e^{2x}$ mangler.

### flervalg-8
- regel: brokregelen

Deriver $f(x) = \frac{3x}{x + 2}$.

- [x] $f'(x) = \frac{6}{(x + 2)^2}$
  Riktig. $\frac{3(x + 2) - 3x \cdot 1}{(x + 2)^2} = \frac{6}{(x + 2)^2}$.
- [ ] $f'(x) = -\frac{6}{(x + 2)^2}$
  Du har byttet rekkefølgen i telleren. Start med $u' \cdot v$: $3(x + 2) - 3x \cdot 1$.
- [ ] $f'(x) = 3$
  Du har delt de deriverte på hverandre, $\frac{u'}{v'} = \frac{3}{1}$. Bruk brøkregelen.
- [ ] $f'(x) = \frac{6}{x + 2}$
  Du har glemt å kvadrere nevneren. Den skal være $v^2 = (x + 2)^2$.

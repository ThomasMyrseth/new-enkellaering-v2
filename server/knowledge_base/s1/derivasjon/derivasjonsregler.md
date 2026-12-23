---
tittel: Derivasjonsregler
rekkefølge: 2
---
Med noen få grunnregler og tre sammensetningsregler (produkt, brøk og kjerne) kan vi derivere alle funksjonene i S1.

## Regler
- **Potens**: $$\left(x^n\right)' = n x^{n - 1}$$

  Eksponenten flyttes ned som en faktor foran, og den nye eksponenten blir én mindre. For $x^2$ ga definisjonen av den deriverte $2x$, og regelen gir det samme. Regelen gjelder for alle eksponenter, også negative og brøker. Et tall foran blir stående, og en sum deriverer du ledd for ledd.

  Eksempel: Kostnaden er $K(x) = 0{,}02x^3 - x^2 + 50x + 800$. Da er

  $$K'(x) = 0{,}06x^2 - 2x + 50$$

  $K'(20) = 0{,}06 \cdot 400 - 40 + 50 = 34$. Kostnaden øker altså med omtrent 34 kr per ekstra enhet når $x = 20$.

  Med rot: skriv $\sqrt{x} = x^{\frac{1}{2}}$. Da er den deriverte $\frac{1}{2}x^{-\frac{1}{2}} = \frac{1}{2\sqrt{x}}$.

  Vanlig feil: å trekke fra 1 feil vei med negative eksponenter. $\left(x^{-2}\right)' = -2x^{-3}$, ikke $-2x^{-1}$. En annen feil er å glemme å senke eksponenten, som i $\left(x^3\right)' = 3x^3$.
- **Eksponential og logaritme** ($x > 0$ for $\ln x$): $$\left(e^x\right)' = e^x, \qquad \left(e^{kx}\right)' = k e^{kx}, \qquad \left(\ln x\right)' = \frac{1}{x}$$

  $e^x$ er sin egen deriverte. Stigningstallet til grafen er altså like stort som funksjonsverdien i hvert punkt. Det er det som gjør $e$ spesiell. Står det $kx$ i eksponenten, kommer $k$ ned som en faktor. Det er kjerneregelen med kjernen $u = kx$ og $u' = k$. Den deriverte av $\ln x$ er $\frac{1}{x}$, og den gjelder bare for $x > 0$, der $\ln x$ er definert.

  Eksempel: Et antall vokser etter modellen $N(t) = 500e^{0{,}2t}$. Da er

  $$N'(t) = 0{,}2 \cdot 500e^{0{,}2t} = 100e^{0{,}2t}$$

  $N'(5) = 100e^{1} \approx 272$. Etter 5 tidsenheter øker antallet med omtrent 272 per tidsenhet.

  Med logaritme: $\left(3\ln x\right)' = \frac{3}{x}$.

  Vanlig feil: å bruke potensregelen på $e^x$ og få $x e^{x - 1}$. Potensregelen gjelder bare når $x$ er grunntallet og eksponenten er et fast tall. Her står $x$ i eksponenten.
- **Produktregelen**: $$(u \cdot v)' = u' \cdot v + u \cdot v'$$

  Den deriverte av et produkt er ikke produktet av de deriverte. Hver faktor deriveres én gang, mens den andre står urørt. Så legger du sammen de to leddene.

  Tenk på et rektangel med sider $u$ og $v$ og areal $u \cdot v$. Vokser begge sidene litt, kommer det til en stripe langs hver side. Den ene stripen har areal omtrent $u' \cdot v$, og den andre $u \cdot v'$.

  Eksempel: Prisen avhenger av antall solgte enheter, $p(x) = 200 - 0{,}5x$. Inntekten er $I(x) = x \cdot p(x)$. Med $u = x$ og $v = 200 - 0{,}5x$:

  $$I'(x) = 1 \cdot (200 - 0{,}5x) + x \cdot (-0{,}5) = 200 - x$$

  Med logaritme: $\left(x \ln x\right)' = 1 \cdot \ln x + x \cdot \frac{1}{x} = \ln x + 1$.

  Vanlig feil: å skrive $(u \cdot v)' = u' \cdot v'$. Test med $x \cdot x$: den feile regelen gir $1 \cdot 1 = 1$, men $\left(x^2\right)' = 2x$.
- **Brøkregelen**: $$\left(\frac{u}{v}\right)' = \frac{u' \cdot v - u \cdot v'}{v^2}$$

  Brøkregelen deriverer en brøk der både teller og nevner inneholder $x$. Telleren i svaret er «den deriverte av telleren ganger nevneren, minus telleren ganger den deriverte av nevneren». Nevneren er den opprinnelige nevneren i andre.

  Eksempel: Enhetskostnaden er $E(x) = \frac{x^2 + 400}{x}$. Med $u = x^2 + 400$ og $v = x$ får du

  $$E'(x) = \frac{2x \cdot x - \left(x^2 + 400\right) \cdot 1}{x^2} = \frac{x^2 - 400}{x^2}$$

  $E'(x) = 0$ når $x^2 = 400$, altså $x = 20$. Der er enhetskostnaden lavest.

  Tips: kan brøken deles opp, er det ofte enklere. Her er $E(x) = x + 400x^{-1}$, og potensregelen gir det samme svaret.

  Vanlig feil: å bytte rekkefølge i telleren. $u \cdot v' - u' \cdot v$ gir motsatt fortegn. Det er avgjørende når du skal finne hvor funksjonen vokser og avtar. Start alltid med $u'$.
- **Kjerneregelen**: $$\big(g(u(x))\big)' = g'(u) \cdot u'(x)$$

  Kjerneregelen brukes når en funksjon står inni en annen. Den indre funksjonen $u(x)$ kalles kjernen. Deriver først den ytre funksjonen $g$ som om kjernen var en vanlig variabel. Gang så med den deriverte av kjernen.

  Hvorfor ganger vi? Endrer $u$ seg $u'$ ganger så fort som $x$, og $g$ endrer seg $g'(u)$ ganger så fort som $u$, så endrer $g$ seg $g'(u) \cdot u'$ ganger så fort som $x$.

  Eksempel: $f(x) = \left(3x^2 + 1\right)^5$ har kjernen $u = 3x^2 + 1$ med $u' = 6x$:

  $$f'(x) = 5\left(3x^2 + 1\right)^4 \cdot 6x = 30x\left(3x^2 + 1\right)^4$$

  Andre eksempler: $\left(\ln\left(x^2 + 1\right)\right)' = \frac{1}{x^2 + 1} \cdot 2x = \frac{2x}{x^2 + 1}$, og $\left(e^{-0{,}5x^2}\right)' = -x e^{-0{,}5x^2}$.

  Vanlig feil: å glemme å gange med $u'$. Det skjer oftest når kjernen er enkel, som i $(2x - 1)^4$. Der må du huske faktoren 2.

## Nøkkelpunkter
- Konstanter forsvinner ved derivasjon, også $\pi$ og $e^2$.

  Den deriverte måler hvor fort noe endrer seg. En konstant endrer seg ikke, så den deriverte er 0. Grafen til $y = c$ er vannrett med stigningstall 0. Tall som $\pi$, $e^2$ og $\ln 5$ ser kanskje ut som funksjoner, men de er bare tall.

  Fremgangsmåte: finn ut hvilken bokstav som er variabelen. Alt annet er konstanter. Står en konstant alene som et ledd, forsvinner den. Står den som en faktor, blir den stående.

  Eksempel: $f(x) = e^2 x + \pi + \ln 5$ gir $f'(x) = e^2$. Leddet $e^2 x$ er et tall ganger $x$, så $e^2$ blir stående.

  I økonomi forsvinner de faste kostnadene når du deriverer kostnadsfunksjonen. Grensekostnaden avhenger derfor ikke av de faste kostnadene.

  Vanlig feil: å derivere $e^2$ som om det var $e^x$, og få $e^2$ eller $2e$. Svaret er 0.
- $\ln(kx) = \ln k + \ln x$, så $\left(\ln(kx)\right)' = \frac{1}{x}$.

  Logaritmen av et produkt er summen av logaritmene. Da er $\ln(kx) = \ln k + \ln x$. $\ln k$ er en konstant og forsvinner ved derivasjon. Igjen står den deriverte av $\ln x$, som er $\frac{1}{x}$.

  Du får det samme med kjerneregelen. Kjernen er $u = kx$ med $u' = k$:

  $$\left(\ln(kx)\right)' = \frac{1}{kx} \cdot k = \frac{1}{x}$$

  Eksempel: $\left(\ln(5x)\right)' = \frac{1}{x}$, og $\left(3\ln(2x)\right)' = \frac{3}{x}$. Tallet foran logaritmen blir stående, men tallet inni forsvinner.

  Det samme trikset virker for potenser: $\ln\left(x^3\right) = 3\ln x$, så den deriverte er $\frac{3}{x}$.

  Vanlig feil: å skrive $\left(\ln(5x)\right)' = \frac{1}{5x}$. Da har du glemt å gange med den deriverte av kjernen, som er 5.
- Skriv $\frac{a}{x + b}$ som $a(x + b)^{-1}$ og bruk kjerneregelen: den deriverte er $-\frac{a}{(x + b)^2}$.

  Brøkregelen virker, men den er tungvint når telleren er et tall. Skriv heller brøken som en potens med eksponent $-1$. Da holder det med kjerneregelen. Kjernen $x + b$ har derivert 1:

  $$\left(a(x + b)^{-1}\right)' = a \cdot (-1)(x + b)^{-2} \cdot 1 = -\frac{a}{(x + b)^2}$$

  Eksempel: $\left(\frac{6}{x - 2}\right)' = -\frac{6}{(x - 2)^2}$.

  Er kjernen noe annet enn $x + b$, må du gange med dens deriverte: $\left(\frac{4}{2x + 1}\right)' = 4 \cdot (-1)(2x + 1)^{-2} \cdot 2 = -\frac{8}{(2x + 1)^2}$.

  Vanlig feil: å miste minustegnet fra eksponenten $-1$. Pass ekstra på når det står minus foran brøken. I eksamensoppgaven gir $-\frac{2}{x + 3}$ den deriverte $+\frac{2}{(x + 3)^2}$, fordi to minuser blir pluss.
- Faktoriser svaret når oppgaven senere spør etter nullpunkter til $f'$. Sett felles faktor som $e^{x}$ utenfor.

  Etter derivasjon spør oppgaven ofte hvor $f'(x) = 0$, eller hvor $f$ vokser og avtar. Da trenger du $f'$ som et produkt. Et produkt er 0 bare når én av faktorene er 0. Hver faktor kan da løses for seg. Faktoren $e^{x}$ er aldri 0 og alltid positiv, så den påvirker verken nullpunktene eller fortegnet.

  Fremgangsmåte: se etter felles faktorer i alle ledd, som $x$ eller $e^{x}$. Sett dem utenfor en parentes. Sett så hver faktor lik 0.

  Eksempel: $f(x) = (x - 3)e^{x}$. Produktregelen gir

  $$f'(x) = 1 \cdot e^{x} + (x - 3)e^{x} = (1 + x - 3)e^{x} = (x - 2)e^{x}$$

  $f'(x) = 0$ bare når $x = 2$. Fortegnet til $f'$ er det samme som fortegnet til $x - 2$.

  Vanlig feil: å dele på $x$ når du løser $x^2 - 2x = 0$. Da mister du løsningen $x = 0$. Faktoriser til $x(x - 2) = 0$ i stedet.

## Eksamensoppgaver
### eksamen-3: Produktregelen med ln
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING
- regel: produktregelen, eksponential-og-logaritme, kjerneregelen

#### a)
Deriver funksjonen $f(x) = 3x^2 \cdot \ln(2x)$.

##### Hint
Bruk produktregelen med $u = 3x^2$ og $v = \ln(2x)$.

##### Løsning
$$f'(x) = 6x \cdot \ln(2x) + 3x^2 \cdot \frac{1}{x} = 6x\ln(2x) + 3x$$

##### Svar
uttrykk: 6x ln(2x) + 3x

### eksamen-4: Brøkregelen med e
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING
- regel: brokregelen, eksponential-og-logaritme

#### a)
Deriver funksjonen $$f(x) = \frac{e^{3x}}{x}$$

##### Hint
Bruk brøkregelen. Den deriverte av $e^{3x}$ er $3e^{3x}$.

##### Løsning
$$f'(x) = \frac{3e^{3x} \cdot x - e^{3x} \cdot 1}{x^2} = \frac{e^{3x}(3x - 1)}{x^2}$$

##### Svar
uttrykk: e^(3x)(3x - 1)/x^2

### eksamen-5: Kjerneregelen
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: kjerneregelen, potens, eksponential-og-logaritme

#### a)
Deriver $$g(x) = 4x^2 + 1 - \frac{2}{x + 3}$$

##### Hint
Skriv brøken som $2(x + 3)^{-1}$.

##### Løsning
$$g'(x) = 8x - 2 \cdot (-1)(x + 3)^{-2} = 8x + \frac{2}{(x + 3)^2}$$

##### Svar
uttrykk: 8x + 2/(x + 3)^2

#### b)
Deriver $$h(x) = (2x - 1)^4 + \ln(5x)$$

##### Hint
Kjernen i første ledd er $u = 2x - 1$ med $u' = 2$.

##### Løsning
$$h'(x) = 4(2x - 1)^3 \cdot 2 + \frac{5}{5x} = 8(2x - 1)^3 + \frac{1}{x}$$

##### Svar
uttrykk: 8(2x - 1)^3 + 1/x

## Øvingsoppgaver
### oving-3: Deriver et polynom
- nivå: lett
- regel: potens

#### a)
Deriver $f(x) = 4x^3 - 2x + 7$.

##### Hint
Bruk potensregelen på hvert ledd. Konstanten forsvinner.

##### Løsning
$$f'(x) = 12x^2 - 2$$

##### Svar
uttrykk: 12x^2 - 2

### oving-4: Produkt og kjerne
- nivå: middels
- regel: produktregelen, kjerneregelen, eksponential-og-logaritme

#### a)
Deriver $f(x) = x^2 e^{-x}$, og faktoriser svaret.

##### Hint
Produktregelen, og $\left(e^{-x}\right)' = -e^{-x}$.

##### Løsning
$$f'(x) = 2x e^{-x} + x^2 \cdot \left(-e^{-x}\right) = (2x - x^2)e^{-x} = x(2 - x)e^{-x}$$

##### Svar
uttrykk: x(2 - x)e^(-x)
form: faktorisert

## Flervalg
### flervalg-1
- regel: potens

Deriver $f(x) = x^{-2}$.

- [x] $f'(x) = -2x^{-3}$
  Riktig. $n = -2$ gir $-2x^{-2 - 1} = -2x^{-3}$.
- [ ] $f'(x) = -2x^{-1}$
  Du har trukket fra 1 feil vei. $-2 - 1 = -3$, ikke $-1$.
- [ ] $f'(x) = 2x^{-3}$
  Du har mistet fortegnet. Eksponenten $-2$ settes ned foran, så koeffisienten blir $-2$.
- [ ] $f'(x) = -2x^{-2}$
  Du har glemt å senke eksponenten. Den nye eksponenten er $n - 1 = -3$.

### flervalg-2
- regel: potens

Deriver $f(x) = \sqrt{x}$.

- [x] $f'(x) = \frac{1}{2\sqrt{x}}$
  Riktig. $\sqrt{x} = x^{\frac{1}{2}}$, så $f'(x) = \frac{1}{2}x^{-\frac{1}{2}} = \frac{1}{2\sqrt{x}}$.
- [ ] $f'(x) = \frac{1}{2}x^{\frac{3}{2}}$
  Du har lagt til 1 i eksponenten. Ved derivasjon trekker du fra 1: $\frac{1}{2} - 1 = -\frac{1}{2}$.
- [ ] $f'(x) = \frac{\sqrt{x}}{2}$
  Du har glemt å senke eksponenten. Den nye eksponenten er $\frac{1}{2} - 1 = -\frac{1}{2}$.
- [ ] $f'(x) = \frac{1}{\sqrt{x}}$
  Du har glemt faktoren $n = \frac{1}{2}$ foran.

### flervalg-3
- regel: eksponential-og-logaritme

Deriver $f(x) = e^{4x}$.

- [x] $f'(x) = 4e^{4x}$
  Riktig. $\left(e^{kx}\right)' = ke^{kx}$ med $k = 4$.
- [ ] $f'(x) = e^{4x}$
  Det gjelder bare $e^x$. Med $e^{kx}$ må du gange med $k = 4$.
- [ ] $f'(x) = 4x e^{4x - 1}$
  Du har brukt potensregelen. Den gjelder ikke når $x$ står i eksponenten.
- [ ] $f'(x) = 4x e^{4x}$
  Du har ganget med kjernen $4x$. Du skal gange med den deriverte av kjernen, som er 4.

### flervalg-4
- regel: eksponential-og-logaritme, kjerneregelen

Deriver $f(x) = \ln(5x)$, der $x > 0$.

- [x] $f'(x) = \frac{1}{x}$
  Riktig. $\ln(5x) = \ln 5 + \ln x$, og konstanten $\ln 5$ forsvinner. Med kjerneregelen: $\frac{5}{5x} = \frac{1}{x}$.
- [ ] $f'(x) = \frac{1}{5x}$
  Du har glemt å gange med den deriverte av kjernen, som er 5.
- [ ] $f'(x) = \frac{5}{x}$
  Du har ganget med 5, men glemt at nevneren er hele kjernen $5x$: $\frac{5}{5x} = \frac{1}{x}$.
- [ ] $f'(x) = \ln 5 + \frac{1}{x}$
  $\ln 5$ er en konstant, og konstanter forsvinner ved derivasjon.

### flervalg-5
- regel: produktregelen

Deriver $f(x) = x e^x$.

- [x] $f'(x) = (x + 1)e^x$
  Riktig. $u = x$ og $v = e^x$ gir $1 \cdot e^x + x \cdot e^x = (x + 1)e^x$.
- [ ] $f'(x) = e^x$
  Du har ganget de deriverte: $u' \cdot v' = 1 \cdot e^x$. Produktregelen er $u'v + uv'$.
- [ ] $f'(x) = x e^x$
  Du har bare tatt med $u \cdot v'$. Leddet $u' \cdot v = 1 \cdot e^x$ mangler.
- [ ] $f'(x) = 1 + e^x$
  Du har derivert faktorene hver for seg og lagt sammen. Det gjelder bare for en sum, ikke for et produkt.

### flervalg-6
- regel: brokregelen

Deriver $f(x) = \frac{x}{x + 1}$.

- [x] $f'(x) = \frac{1}{(x + 1)^2}$
  Riktig. $\frac{1 \cdot (x + 1) - x \cdot 1}{(x + 1)^2} = \frac{1}{(x + 1)^2}$.
- [ ] $f'(x) = -\frac{1}{(x + 1)^2}$
  Du har byttet rekkefølge i telleren. Start med $u' \cdot v$: $1 \cdot (x + 1) - x \cdot 1$.
- [ ] $f'(x) = 1$
  Du har delt de deriverte på hverandre, $\frac{u'}{v'} = \frac{1}{1}$. Bruk brøkregelen.
- [ ] $f'(x) = \frac{1}{x + 1}$
  Du har glemt å kvadrere nevneren. Den skal være $v^2 = (x + 1)^2$.

### flervalg-7
- regel: kjerneregelen

Deriver $f(x) = (2x - 1)^4$.

- [x] $f'(x) = 8(2x - 1)^3$
  Riktig. $g(u) = u^4$ og $u = 2x - 1$ gir $4u^3 \cdot u' = 4(2x - 1)^3 \cdot 2$.
- [ ] $f'(x) = 4(2x - 1)^3$
  Du har glemt å gange med den deriverte av kjernen, $u' = 2$.
- [ ] $f'(x) = 8x(2x - 1)^3$
  Du har ganget med $2x$. Den deriverte av kjernen $2x - 1$ er 2, ikke $2x$.
- [ ] $f'(x) = 8(2x - 1)^4$
  Du har glemt å senke eksponenten. Den ytre deriverte er $4u^3$.

### flervalg-8
- regel: kjerneregelen

Deriver $f(x) = -\frac{3}{x - 1}$.

- [x] $f'(x) = \frac{3}{(x - 1)^2}$
  Riktig. $f(x) = -3(x - 1)^{-1}$ gir $-3 \cdot (-1)(x - 1)^{-2} = \frac{3}{(x - 1)^2}$. To minuser blir pluss.
- [ ] $f'(x) = -\frac{3}{(x - 1)^2}$
  Du har mistet minuset fra eksponenten $-1$. Det og minuset foran brøken gir sammen pluss.
- [ ] $f'(x) = \frac{3}{x - 1}$
  Du har bare byttet fortegn. Eksponenten skal senkes fra $-1$ til $-2$, så nevneren blir $(x - 1)^2$.
- [ ] $f'(x) = 0$
  Telleren er konstant, men nevneren varierer med $x$. Skriv brøken som $-3(x - 1)^{-1}$, og bruk kjerneregelen.

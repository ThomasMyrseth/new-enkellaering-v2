---
tittel: Optimering og tangenter
rekkefølge: 3
---
Optimering betyr å finne største eller minste verdi av en størrelse. Vi uttrykker størrelsen som en funksjon av én variabel og bruker den deriverte. Tangentlikningen brukes til å finne tangenter med gitte egenskaper.

## Regler
- **Størst eller minst verdi** ($f$ kontinuerlig på $[a, b]$): $$\text{sammenlign } f(a),\; f(b) \text{ og } f(x_0) \text{ der } f'(x_0) = 0$$

  En kontinuerlig funksjon på et lukket intervall har alltid en største og en minste verdi. De ligger enten i et punkt inne i intervallet der tangenten er vannrett, eller i et av endepunktene. Derfor holder det å regne ut $f$ i disse kandidatene og velge den største og den minste.

  Eksempel: $f(x) = -x^2 + 4x$ på $[0, 5]$. $f'(x) = -2x + 4 = 0$ gir $x_0 = 2$.

  $$f(0) = 0 \qquad f(2) = 4 \qquad f(5) = -25 + 20 = -5$$

  Største verdi er 4, i $x = 2$. Minste verdi er $-5$, i endepunktet $x = 5$.

  Vanlig feil: å bare se på punktene der $f'(x) = 0$. Da går du glipp av endepunktene, som ofte gir svaret.
- **Tangenten i** $(t, f(t))$: $$y = f'(t)(x - t) + f(t)$$

  Dette er den vanlige tangentformelen, men tangeringspunktet har fått navnet $t$. Da er $x$ og $y$ fortsatt ledige til å beskrive linjen, mens $t$ er det ukjente punktet vi leter etter. Bruk formen når du ikke vet hvor tangenten treffer grafen, for eksempel når stigningstallet er gitt.

  Eksempel: Finn tangenten til $f(x) = x^2$ med stigningstall 4. Da er $f'(t) = 2t = 4$, så $t = 2$ og $f(2) = 4$:

  $$y = 4(x - 2) + 4 = 4x - 4$$

  Vanlig feil: å bruke $x$ både for tangeringspunktet og som variabel i linjen. Da blandes de to sammen, og likningen blir feil.
- **Tangent gjennom et gitt punkt** $(p, q)$ (løs for $t$): $$q = f'(t)(p - t) + f(t)$$

  Punktet $(p, q)$ ligger på tangenten, men ikke nødvendigvis på grafen. Tangentlinjen må gå gjennom punktet, så vi setter $x = p$ og $y = q$ inn i tangentlikningen. Da får vi en likning der bare $t$ er ukjent. Hver løsning $t$ gir én tangent, så det kan finnes flere.

  Eksempel: Tangenter til $f(x) = x^2$ gjennom $(1, -3)$:

  $$-3 = 2t(1 - t) + t^2 \quad\Rightarrow\quad t^2 - 2t - 3 = 0 \quad\Rightarrow\quad t = 3 \;\text{ eller }\; t = -1$$

  Det gir tangentene $y = 6x - 9$ og $y = -2x - 1$. Begge går gjennom $(1, -3)$.

  Vanlig feil: å bruke $(p, q)$ som tangeringspunkt og regne ut $f'(p)$. Punktet ligger ikke på grafen.

## Nøkkelpunkter
- Lag en skisse og sett navn på variabelen. Skriv størrelsen som funksjon av denne ene variabelen.

  Du kan bare derivere en funksjon av én variabel. Skissen viser hvilke lengder som henger sammen. Har du to ukjente, bruker du en opplysning fra teksten til å uttrykke den ene ved den andre.

  Slik gjør du det: tegn, sett navn på lengdene, skriv en formel for størrelsen, og bytt ut den ekstra variabelen.

  Eksempel: Et rektangulært område langs en mur skal gjerdes inn på tre sider med 100 m gjerde. Kall sidene vinkelrett på muren $x$. Da blir siden langs muren $100 - 2x$, og arealet er

  $$A(x) = x(100 - 2x) = 100x - 2x^2$$

  $A'(x) = 100 - 4x = 0$ gir $x = 25$ og $A(25) = 25 \cdot 50 = 1250$ m².

  Vanlig feil: å sette opp $A = x \cdot y$ og prøve å derivere uten å bli kvitt $y$.
- Finn definisjonsmengden ut fra situasjonen, og husk endepunktene.

  Situasjonen setter grenser: lengder kan ikke være negative, og du kan ikke klippe bort mer enn det finnes. Definisjonsmengden avgjør hvilke løsninger av $f'(x) = 0$ som gjelder, og hvilke endepunkter du må sjekke.

  Eksempel: Fra et kvadratisk ark med side 12 cm klipper du bort et kvadrat med side $x$ i hvert hjørne og bretter til en eske. Volumet er $V(x) = x(12 - 2x)^2$, og $12 - 2x > 0$ gir $0 < x < 6$. Derivasjon gir

  $$V'(x) = 12(x - 2)(x - 6)$$

  $x = 6$ er utenfor $D_V$. I endepunktene er volumet 0, så $x = 2$ gir det største volumet, $V(2) = 2 \cdot 8^2 = 128$ cm³.

  Vanlig feil: å beholde en løsning utenfor definisjonsmengden, eller å glemme endepunktene når intervallet er lukket.
- En tangent gjennom origo: sett $x = 0$ og $y = 0$ i tangentlikningen.

  Dette er regelen for tangent gjennom et gitt punkt, med punktet $(0, 0)$. Skriv tangenten i et ukjent punkt $(t, f(t))$, og krev at linjen går gjennom origo. Da får du likningen $0 = f'(t)(0 - t) + f(t)$, altså $f(t) = t \cdot f'(t)$.

  Eksempel: $f(x) = e^x$. Tangenten i $t$ er $y = e^t(x - t) + e^t$. Med $x = 0$ og $y = 0$:

  $$0 = -t e^t + e^t = e^t(1 - t) \quad\Rightarrow\quad t = 1$$

  Tangeringspunktet er $(1, e)$, og tangenten er $y = ex$.

  Vanlig feil: å sette $t = 0$ i stedet for $x = 0$. Da finner du tangenten i punktet med $x = 0$, som sjelden går gjennom origo.
- På del 2 kan du løse $f'(x) = 0$ med CAS, men vis hvilken funksjon du deriverer.

  Sensor skal kunne følge tankegangen. CAS-utskriften må derfor vise hvordan du har satt opp funksjonen, ikke bare svaret. Skriv også en kort setning om hva du gjør og hva svaret betyr.

  Slik gjør du det: definer funksjonen i CAS, løs $f'(x) = 0$ med riktig betingelse, regn ut funksjonsverdien, og sjekk endepunktene.

  Eksempel: En eske uten lokk har kvadratisk bunn med side $x$ og volum 500 cm³. Overflaten er $O(x) = x^2 + \frac{2000}{x}$. I CAS:

  $$O'(x) = 0 \;\Rightarrow\; x = 10 \qquad O(10) = 100 + 200 = 300$$

  Svar: Overflaten er minst, 300 cm², når siden i bunnen er 10 cm.

  Vanlig feil: å bare skrive «$x = 10$» uten å vise funksjonen, eller å glemme å avgjøre om det er et maksimum eller et minimum.

## Eksamensoppgaver
### eksamen-3: Største rektangel under en graf
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 3
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING
- regel: storst-eller-minst-verdi

#### a)
Funksjonen $f$ er gitt ved $f(x) = 100 \cdot 0{,}7^x$. Et rektangel $ABCD$ har hjørnet $A\big(a, f(a)\big)$ der $a \in [0, 4]$. $B$ og $C$ har førstekoordinat 4, og $C$ og $D$ har andrekoordinat 150. Uttrykk lengdene $AB$ og $AD$ ved $a$.

##### Hint
$B$ har samme andrekoordinat som $A$, og $D$ har samme førstekoordinat som $A$.

##### Løsning
$$AB = 4 - a \qquad AD = 150 - f(a) = 150 - 100 \cdot 0{,}7^a$$

##### Svar
[AB] uttrykk: 4 - a
[AD] uttrykk: 150 - 100 * 0,7^a

#### b)
Bruk derivasjon til å bestemme det største arealet rektangelet kan få.

##### Hint
$T(a) = (4 - a)\left(150 - 100 \cdot 0{,}7^a\right)$. Løs $T'(a) = 0$ med CAS og sjekk endepunktene.

##### Løsning
$$T(a) = (4 - a)\left(150 - 100 \cdot 0{,}7^a\right)$$
CAS gir $T'(a) = 0$ for $a \approx 0{,}93$, og
$$T(0{,}93) \approx 240{,}2$$
Endepunktene gir $T(0) = 200$ og $T(4) = 0$. Det største arealet er omtrent 240.

##### Svar
tall: 240,2 ± 0,5

### eksamen-4: Tangent gjennom origo
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: tangent-gjennom-et-gitt-punkt, tangenten-i

#### a)
Funksjonen er $f(x) = 2\ln x$. Tangenten til grafen i punktet $B$ går gjennom $A(0, 0)$. Bestem eksakte koordinater til $B$.

##### Hint
Sett $B = (t, 2\ln t)$. Tangenten må gå gjennom $(0, 0)$.

##### Løsning
$f'(t) = \frac{2}{t}$. Tangenten i $B$ er $y = \frac{2}{t}(x - t) + 2\ln t$. Med $x = 0$ og $y = 0$:
$$0 = -2 + 2\ln t \quad\Rightarrow\quad \ln t = 1 \quad\Rightarrow\quad t = e$$
$$B = (e, 2)$$

##### Svar
[x] uttrykk: e
[y] tall: 2

#### b)
Punktet $C$ ligger på linja $y = x$ slik at $\angle ACB = 90^{\circ}$. Bestem det eksakte arealet av trekant $ABC$.

##### Hint
$C$ er fotpunktet for normalen fra $B$ ned på $y = x$. Bruk $C = (c, c)$ og $\overrightarrow{CB} \cdot [1, 1] = 0$.

##### Løsning
$$\overrightarrow{CB} \cdot [1, 1] = (e - c) + (2 - c) = 0 \quad\Rightarrow\quad c = \frac{e + 2}{2}$$
$$|AC| = \sqrt{2} \cdot \frac{e + 2}{2} \qquad |CB| = \left|\left[\frac{e - 2}{2}, \frac{2 - e}{2}\right]\right| = \sqrt{2} \cdot \frac{e - 2}{2}$$
$$A_{ABC} = \frac{1}{2}|AC| \cdot |CB| = \frac{1}{2} \cdot 2 \cdot \frac{(e + 2)(e - 2)}{4} = \frac{e^2 - 4}{4}$$

##### Svar
uttrykk: (e^2 - 4)/4

## Øvingsoppgaver
### oving-4: Største eske
- nivå: middels
- regel: storst-eller-minst-verdi

#### a)
Fra et papp-ark på 30 cm ganger 20 cm klipper vi bort et kvadrat med side $x$ i hvert hjørne og bretter opp kantene til en eske uten lokk. Finn $x$ som gir størst volum, og regn ut volumet.

##### Hint
$V(x) = x(30 - 2x)(20 - 2x)$ med $0 < x < 10$.

##### Løsning
$$V(x) = 4x^3 - 100x^2 + 600x \qquad V'(x) = 12x^2 - 200x + 600$$
$$V'(x) = 0 \quad\Rightarrow\quad x = \frac{25 - 5\sqrt{7}}{3} \approx 3{,}92$$
Den andre løsningen, $x \approx 12{,}7$, er utenfor definisjonsmengden.
$$V(3{,}92) \approx 1056$$
Det største volumet er omtrent $1056 \text{ cm}^3$.

##### Svar
[x] uttrykk: (25 - 5sqrt(7))/3
[volum] tall: 1056 ± 1

## Flervalg
### flervalg-1
- regel: storst-eller-minst-verdi

Hva er den største verdien til $f(x) = x^3 - 3x$ når $x \in [0, 3]$?

- [x] $18$
  Riktig. $f'(x) = 3(x - 1)(x + 1) = 0$ gir $x = 1$ i intervallet. Sammenlign $f(0) = 0$, $f(1) = -2$ og $f(3) = 18$.
- [ ] $-2$
  $-2$ er den minste verdien, i bunnpunktet $x = 1$. Du må også sjekke endepunktene.
- [ ] $2$
  $f(-1) = 2$, men $x = -1$ er utenfor intervallet $[0, 3]$.
- [ ] $0$
  Du har bare sjekket det venstre endepunktet. Det høyre gir $f(3) = 27 - 9 = 18$.

### flervalg-2
- regel: storst-eller-minst-verdi

Et rektangel har omkrets 20. Hva er det største arealet det kan ha?

- [x] $25$
  Riktig. $2x + 2y = 20$ gir $y = 10 - x$, så $A(x) = x(10 - x)$. $A'(x) = 10 - 2x = 0$ gir $x = 5$ og $A = 25$.
- [ ] $100$
  Du har brukt $y = 20 - x$. Omkretsen er $2x + 2y$, så $x + y = 10$.
- [ ] $5$
  $5$ er sidelengden $x$ som gir størst areal. Arealet er $A(5) = 5 \cdot 5 = 25$.
- [ ] $0$
  Du har bare sjekket endepunktene $x = 0$ og $x = 10$. Arealet er størst der $A'(x) = 0$, i $x = 5$.

### flervalg-3
- regel: tangenten-i

Hva er likningen for tangenten til $f(x) = x^2$ i punktet $(t, t^2)$?

- [x] $y = 2tx - t^2$
  Riktig. $f'(t) = 2t$, så $y = 2t(x - t) + t^2 = 2tx - 2t^2 + t^2 = 2tx - t^2$.
- [ ] $y = 2tx + t^2$
  Du har glemt leddet $-2t^2$ når du ganget ut $2t(x - t)$.
- [ ] $y = x^2$
  Du har brukt $x$ både for tangeringspunktet og som variabel. Da blir «tangenten» selve grafen. Bruk $t$ for punktet.
- [ ] $y = 2t(x - t)$
  Du har glemt leddet $+ f(t) = t^2$. Tangenten må gå gjennom $(t, t^2)$.

### flervalg-4
- regel: tangent-gjennom-et-gitt-punkt

Tangenter til $f(x) = x^2$ går gjennom punktet $(0, -4)$. Hvor tangerer de grafen?

- [x] I $(2, 4)$ og $(-2, 4)$
  Riktig. $-4 = 2t(0 - t) + t^2 = -t^2$ gir $t^2 = 4$, så $t = 2$ eller $t = -2$.
- [ ] I $(0, -4)$
  $(0, -4)$ ligger ikke på grafen, fordi $f(0) = 0$. Du kan ikke bruke det som tangeringspunkt. Sett $(0, -4)$ inn i tangentlikningen og løs for $t$.
- [ ] Bare i $(2, 4)$
  $t^2 = 4$ har to løsninger. Også $t = -2$ gir en tangent gjennom $(0, -4)$.
- [ ] I $(4, 16)$ og $(-4, 16)$
  Du har glemt å ta kvadratroten. $t^2 = 4$ gir $t = \pm 2$.

### flervalg-5
- regel: tangent-gjennom-et-gitt-punkt

Finn tangenten til $f(x) = e^x$ som går gjennom origo.

- [x] $y = ex$
  Riktig. Tangenten i $t$ er $y = e^t(x - t) + e^t$. $x = 0$, $y = 0$ gir $0 = e^t(1 - t)$, så $t = 1$ og $y = e(x - 1) + e = ex$.
- [ ] $y = x + 1$
  Du har satt $t = 0$ i stedet for $x = 0$. Det gir tangenten i $(0, 1)$, som ikke går gjennom origo.
- [ ] $y = x$
  Linja $y = x$ går gjennom origo, men den treffer aldri grafen til $e^x$. Løs $0 = e^t(0 - t) + e^t$ for $t$.
- [ ] $y = e^x \cdot x$
  Du har satt inn uttrykket $f'(x)$ i stedet for tallet $f'(1) = e$. En tangent er en rett linje.

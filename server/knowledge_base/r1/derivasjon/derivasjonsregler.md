---
tittel: Derivasjonsregler
rekkefølge: 2
video-kjerneregelen: https://www.youtube.com/watch?v=1m64Ble9l7k
---
Med noen få grunnregler og reglene for produkt, brøk og kjerne kan vi derivere alle funksjonene i R1 uten å gå veien om definisjonen.

## Regler
- **Potens**: $$\left(x^n\right)' = n x^{n-1}$$

  Eksponenten flyttes ned som faktor, og den nye eksponenten blir én mindre. Regelen gjelder for alle reelle $n$, også negative tall og brøker. For hele $n$ ser du det slik: $(x + h)^n = x^n + n x^{n-1} h + \text{ledd med } h^2$. Trekker du fra $x^n$, deler på $h$ og lar $h \to 0$, står bare $n x^{n-1}$ igjen. En konstant faktor blir stående: $\left(4x^3\right)' = 12x^2$.

  Skriv røtter og brøker som potenser før du deriverer.

  Eksempel: $\sqrt{x} = x^{\frac{1}{2}}$ og $\frac{1}{x^2} = x^{-2}$ gir

  $$\left(\sqrt{x}\right)' = \frac{1}{2}x^{-\frac{1}{2}} = \frac{1}{2\sqrt{x}} \qquad \left(x^{-2}\right)' = -2x^{-3} = -\frac{2}{x^3}$$

  Vanlig feil: å gå feil vei med negative eksponenter. $-2 - 1 = -3$, ikke $-1$.
- **Eksponential og logaritme** ($a > 0$, $x > 0$ for $\ln x$): $$\left(e^{x}\right)' = e^{x} \qquad \left(a^{x}\right)' = a^{x}\ln a \qquad \left(\ln x\right)' = \frac{1}{x}$$

  Tallet $e \approx 2{,}718$ er valgt slik at grafen til $e^x$ har stigningstall lik funksjonsverdien i hvert punkt. Derfor er $\left(e^x\right)' = e^x$. Andre grunntall skriver vi om: $a^x = e^{x \ln a}$. Kjerneregelen gir da $a^x \cdot \ln a$. $\ln x$ er den omvendte funksjonen til $e^x$, og den deriverte er $\frac{1}{x}$.

  Eksempel: $f(x) = 2^x$ gir $f'(x) = 2^x \ln 2$, så $f'(3) = 8\ln 2 \approx 5{,}55$. Og $g(x) = \ln x$ gir $g'(4) = \frac{1}{4}$.

  Vanlig feil: å bruke potensregelen på $a^x$ og skrive $x \cdot a^{x-1}$. I $x^n$ er det grunntallet som varierer. I $a^x$ er det eksponenten, og da gjelder regelen for eksponentialfunksjoner.
- **Produktregelen**: $$(u \cdot v)' = u' v + u v'$$

  Den deriverte av et produkt er ikke produktet av de deriverte. Tenk på $u \cdot v$ som arealet av et rektangel med sider $u$ og $v$. Når $x$ øker litt, vokser begge sidene. Arealet øker da med en stripe $u' \cdot v$ langs den ene siden og en stripe $u \cdot v'$ langs den andre.

  Bruk regelen når to funksjoner av $x$ er ganget sammen, for eksempel $x^2 \cdot e^x$ eller $x \cdot \ln x$.

  Eksempel: $f(x) = x^2 e^x$ med $u = x^2$ og $v = e^x$:

  $$f'(x) = 2x \cdot e^x + x^2 \cdot e^x = x e^x(x + 2)$$

  Vanlig feil: å skrive $(u \cdot v)' = u' \cdot v'$. Sjekk med $x \cdot x = x^2$: den deriverte er $2x$, men $u' \cdot v' = 1 \cdot 1 = 1$.
- **Brøkregelen**: $$\left(\frac{u}{v}\right)' = \frac{u' v - u v'}{v^2}$$

  $u$ er telleren og $v$ er nevneren. Husk rekkefølgen i telleren: «den deriverte av telleren ganger nevneren, minus telleren ganger den deriverte av nevneren». Nevneren kvadreres. Regelen følger av produktregelen og kjerneregelen på $u \cdot v^{-1}$:

  $$u' v^{-1} + u \cdot \left(-v^{-2}\right) v' = \frac{u' v - u v'}{v^2}$$

  Eksempel: $f(x) = \frac{x}{x + 1}$ har $u = x$, $u' = 1$, $v = x + 1$ og $v' = 1$:

  $$f'(x) = \frac{1 \cdot (x + 1) - x \cdot 1}{(x + 1)^2} = \frac{1}{(x + 1)^2}$$

  Vanlig feil: å bytte om leddene i telleren. Da får svaret feil fortegn. Ikke gang ut $v^2$ i nevneren, det gir bare mer arbeid.
- **Kjerneregelen**: $$\big(g(u(x))\big)' = g'(u) \cdot u'(x)$$

  En sammensatt funksjon har en ytre funksjon $g$ og en kjerne $u(x)$ inni. Deriver den ytre funksjonen og la kjernen stå urørt inni. Gang så med den deriverte av kjernen, den indre deriverte. Tenk på det som farter: endrer $u$ seg 3 ganger så fort som $x$, og $g$ 2 ganger så fort som $u$, endrer $g$ seg $2 \cdot 3 = 6$ ganger så fort som $x$.

  Eksempel: $f(x) = (3x^2 + 1)^4$ har kjernen $u = 3x^2 + 1$ og $g(u) = u^4$:

  $$f'(x) = 4(3x^2 + 1)^3 \cdot 6x = 24x(3x^2 + 1)^3$$

  Vanlig feil: å glemme den indre deriverte $u'(x)$, eller å gange ut parentesen før du deriverer. Det siste er lov, men tar mye lengre tid.

## Nøkkelpunkter
- Konstantledd forsvinner. $\left(2\pi\right)' = 0$ og $\left(\pi^2\right)' = 0$ er vanlige feller på del 1.

  Et konstantledd er et tall som ikke avhenger av $x$. Grafen til en konstant er en vannrett linje, så stigningstallet er 0. Tall som $\pi^2$, $e^3$ og $\ln 5$ ser ut som funksjoner, men er bare tall. En konstant faktor foran $x$ blir derimot stående.

  Slik gjør du det: gå gjennom leddene ett for ett og spør «finnes $x$ i dette leddet?» Hvis ikke, blir den deriverte 0.

  Eksempel:

  $$f(x) = \pi x^2 + e^3 - \ln 5 \quad\Rightarrow\quad f'(x) = 2\pi x$$

  Vanlig feil: å derivere $\pi^2$ til $2\pi$ som om det var $x^2$, eller $e^2$ til $e^2$ som om det var $e^x$.
- $\left(\ln(kx)\right)' = \frac{1}{x}$ for $k > 0$, fordi $\ln(kx) = \ln k + \ln x$.

  Etter logaritmeregelen er $\ln(kx)$ summen av konstanten $\ln k$ og $\ln x$. Konstanten forsvinner, og $\left(\ln x\right)' = \frac{1}{x}$ blir igjen. Kjerneregelen gir det samme: $\frac{1}{kx} \cdot k = \frac{1}{x}$. Grafen til $\ln(kx)$ er bare grafen til $\ln x$ flyttet opp $\ln k$, og har derfor samme stigning.

  Eksempel: $f(x) = x\ln(3x)$. Produktregelen gir

  $$f'(x) = 1 \cdot \ln(3x) + x \cdot \frac{1}{x} = \ln(3x) + 1$$

  Vanlig feil: å svare $\frac{1}{kx}$ eller $\frac{k}{x}$. Pass også på at $\ln(x + k)$ er noe annet: $\left(\ln(x + 2)\right)' = \frac{1}{x + 2}$.
- Skriv $\frac{3}{x - 2} = 3(x - 2)^{-1}$ og bruk kjerneregelen. Det er ofte raskere enn brøkregelen.

  Når telleren er et tall, kan du flytte nevneren opp som en potens med negativ eksponent. Da trenger du bare potensregelen og kjerneregelen. Med brøkregelen må du holde styr på fire ledd og en minus.

  Slik gjør du det: skriv om til potens, deriver med potensregelen, gang med den indre deriverte, og skriv tilbake som brøk.

  $$\left(3(x - 2)^{-1}\right)' = 3 \cdot (-1)(x - 2)^{-2} \cdot 1 = -\frac{3}{(x - 2)^2}$$

  Eksempel: $\frac{4}{(2x + 1)^2} = 4(2x + 1)^{-2}$ gir

  $$4 \cdot (-2)(2x + 1)^{-3} \cdot 2 = -\frac{16}{(2x + 1)^3}$$

  Vanlig feil: å glemme minustegnet som kommer ned fra eksponenten, eller den indre deriverte $2$.
- $\left(e^{kx}\right)' = k e^{kx}$. Glem ikke den indre deriverte.

  Kjernen er $u = kx$, og den indre deriverte er $u' = k$. Den ytre funksjonen $e^u$ deriveres til seg selv. Derfor kommer $k$ ned som en faktor foran, mens eksponenten står urørt. Det samme gjelder for andre kjerner: $\left(e^{x^2}\right)' = 2x e^{x^2}$.

  Dette dukker opp i nesten alle vekstmodeller, der $k$ er vekstraten.

  Eksempel: $f(x) = 200e^{0{,}03x}$ gir

  $$f'(x) = 200 \cdot 0{,}03 e^{0{,}03x} = 6e^{0{,}03x}$$

  Og $\left(e^{-3x}\right)' = -3e^{-3x}$. Den negative $k$ gir en negativ derivert, slik den skal for en synkende funksjon.

  Vanlig feil: å bruke potensregelen og skrive $kx \cdot e^{kx - 1}$, eller å glemme $k$.
- Faktoriser svaret når du skal bruke det videre, for eksempel i en fortegnslinje.

  For å finne nullpunktene og fortegnet til $f'(x)$ trenger du den deriverte som et produkt av faktorer. Da er $f'(x) = 0$ når én av faktorene er 0. Fortegnet finner du ved å se på hver faktor for seg.

  Slik gjør du det: se etter felles faktorer i alle leddene, som en potens av $x$ eller $e^{kx}$. Sett dem utenfor en parentes.

  Eksempel: $f(x) = x^2 e^{-x}$ gir

  $$f'(x) = 2x e^{-x} - x^2 e^{-x} = x e^{-x}(2 - x)$$

  $e^{-x}$ er alltid positiv. Derfor er $f'(x) = 0$ for $x = 0$ og $x = 2$. Fortegnslinjene for $x$ og $2 - x$ gir: $f'$ er negativ for $x < 0$, positiv mellom 0 og 2 og negativ for $x > 2$.

  Vanlig feil: å gange ut parentesene. Da blir nullpunktene vanskelige å se.

## Eksamensoppgaver
### eksamen-1: Produkt med logaritme
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING
- regel: produktregelen, eksponential-og-logaritme

#### a)
Deriver funksjonen $$f(x) = 3x^2 \cdot \ln(2x)$$

##### Hint
Bruk produktregelen. Den deriverte av $\ln(2x)$ er $\frac{1}{x}$.

##### Løsning
$$f'(x) = 6x \cdot \ln(2x) + 3x^2 \cdot \frac{1}{x} = 6x\ln(2x) + 3x$$

##### Svar
uttrykk: 6x*ln(2x) + 3x

### eksamen-2: Polynom og brøk
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING
- regel: potens, kjerneregelen

#### a)
Deriver funksjonen $$h(x) = 2x^3 + 4 - \frac{5}{x + 1}$$

##### Hint
Skriv brøken som $5(x + 1)^{-1}$.

##### Løsning
$$h'(x) = 6x^2 - 5 \cdot (-1)(x + 1)^{-2} = 6x^2 + \frac{5}{(x + 1)^2}$$

##### Svar
uttrykk: 6x^2 + 5/(x + 1)^2

### eksamen-3: Eksponentialfunksjon og konstantledd
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: kjerneregelen, eksponential-og-logaritme, potens

#### a)
Deriver funksjonen $$f(x) = e^{-3x} + \frac{1}{4}x^4 - \pi^2$$

##### Hint
$\pi^2$ er et tall. Bruk kjerneregelen på $e^{-3x}$.

##### Løsning
$$f'(x) = -3e^{-3x} + x^3$$

##### Svar
uttrykk: -3e^(-3x) + x^3

## Øvingsoppgaver
### oving-3: Produkt og kjerne
- nivå: middels
- regel: produktregelen, kjerneregelen

#### a)
Deriver $f(x) = x^3 e^{2x}$, og skriv svaret på faktorisert form.

##### Hint
Produktregelen, og $\left(e^{2x}\right)' = 2e^{2x}$. Sett $x^2 e^{2x}$ utenfor.

##### Løsning
$$f'(x) = 3x^2 e^{2x} + x^3 \cdot 2e^{2x} = x^2 e^{2x}(2x + 3)$$

##### Svar
uttrykk: x^2*e^(2x)*(2x + 3)
form: faktorisert

### oving-4: Brøkregelen med logaritme
- nivå: vanskelig
- regel: brokregelen, eksponential-og-logaritme

#### a)
Deriver $f(x) = \frac{\ln x}{x^2}$, og finn $x$-verdien der $f'(x) = 0$.

##### Hint
Bruk brøkregelen og forkort med $x$.

##### Løsning
$$f'(x) = \frac{\frac{1}{x} \cdot x^2 - \ln x \cdot 2x}{x^4} = \frac{x - 2x\ln x}{x^4} = \frac{1 - 2\ln x}{x^3}$$
$$1 - 2\ln x = 0 \quad\Rightarrow\quad \ln x = \frac{1}{2} \quad\Rightarrow\quad x = e^{\frac{1}{2}} = \sqrt{e}$$

##### Svar
[f'(x)] uttrykk: (1 - 2ln(x))/x^3
[x der f'(x) = 0] løsninger: sqrt(e)

## Flervalg
### flervalg-1
- regel: potens

Deriver $f(x) = \frac{4}{x^2}$.

- [x] $f'(x) = -\frac{8}{x^3}$
  Riktig. $f(x) = 4x^{-2}$, så $f'(x) = 4 \cdot (-2)x^{-3} = -\frac{8}{x^3}$.
- [ ] $f'(x) = -\frac{8}{x}$
  Du har gått feil vei med eksponenten. $-2 - 1 = -3$, ikke $-1$.
- [ ] $f'(x) = \frac{8}{x^3}$
  Du har mistet minustegnet som kommer ned fra eksponenten $-2$.
- [ ] $f'(x) = \frac{4}{2x}$
  Du har derivert nevneren for seg. Skriv brøken som $4x^{-2}$ og bruk potensregelen.

### flervalg-2
- regel: eksponential-og-logaritme

Deriver $f(x) = 3^x$.

- [x] $f'(x) = 3^x \ln 3$
  Riktig. $\left(a^x\right)' = a^x \ln a$ med $a = 3$.
- [ ] $f'(x) = x \cdot 3^{x - 1}$
  Du har brukt potensregelen. I $3^x$ er det eksponenten som varierer, så regelen for eksponentialfunksjoner gjelder.
- [ ] $f'(x) = 3^x$
  Bare $e^x$ er sin egen deriverte. For andre grunntall kommer faktoren $\ln a$ med.
- [ ] $f'(x) = \frac{3^x}{\ln 3}$
  Du har delt på $\ln 3$. Faktoren $\ln 3$ skal ganges med: $3^x \ln 3$.

### flervalg-3
- regel: produktregelen

Deriver $f(x) = x^2 \ln x$.

- [x] $f'(x) = 2x\ln x + x$
  Riktig. $u = x^2$ og $v = \ln x$ gir $u'v + uv' = 2x\ln x + x^2 \cdot \frac{1}{x} = 2x\ln x + x$.
- [ ] $f'(x) = 2$
  Du har brukt $(u \cdot v)' = u' \cdot v' = 2x \cdot \frac{1}{x}$. Produktregelen er $u'v + uv'$.
- [ ] $f'(x) = 2x\ln x + \frac{1}{x}$
  Du har glemt å gange $v' = \frac{1}{x}$ med $u = x^2$. Det andre leddet er $x^2 \cdot \frac{1}{x} = x$.
- [ ] $f'(x) = 2x\ln x$
  Du har bare tatt med $u'v$. Produktregelen har to ledd, $u'v + uv'$.

### flervalg-4
- regel: brokregelen

Deriver $f(x) = \frac{x}{x + 1}$.

- [x] $f'(x) = \frac{1}{(x + 1)^2}$
  Riktig. $\frac{u'v - uv'}{v^2} = \frac{1 \cdot (x + 1) - x \cdot 1}{(x + 1)^2} = \frac{1}{(x + 1)^2}$.
- [ ] $f'(x) = -\frac{1}{(x + 1)^2}$
  Du har byttet om leddene i telleren. Det er $u'v - uv'$, ikke $uv' - u'v$.
- [ ] $f'(x) = 1$
  Du har derivert teller og nevner hver for seg, $\frac{u'}{v'} = \frac{1}{1}$. Bruk brøkregelen.
- [ ] $f'(x) = \frac{1}{x + 1}$
  Nevneren skal være $v^2 = (x + 1)^2$, ikke $v$.

### flervalg-5
- regel: kjerneregelen

Deriver $f(x) = (2x - 1)^3$.

- [x] $f'(x) = 6(2x - 1)^2$
  Riktig. Ytre derivert $3u^2$ og indre derivert $u' = 2$ gir $3(2x - 1)^2 \cdot 2 = 6(2x - 1)^2$.
- [ ] $f'(x) = 3(2x - 1)^2$
  Du har glemt den indre deriverte. $(2x - 1)' = 2$ må ganges med.
- [ ] $f'(x) = 6(2x - 1)^3$
  Du har ikke senket eksponenten. Den ytre deriverte av $u^3$ er $3u^2$.
- [ ] $f'(x) = 2(2x - 1)^2$
  Du har glemt eksponenten 3 som kommer ned foran. Den ytre deriverte er $3u^2$.

### flervalg-6
- regel: kjerneregelen

Deriver $f(x) = e^{-x^2}$.

- [x] $f'(x) = -2x\,e^{-x^2}$
  Riktig. Kjernen er $u = -x^2$ med $u' = -2x$, og $\left(e^u\right)' = e^u \cdot u'$.
- [ ] $f'(x) = e^{-x^2}$
  Du har glemt den indre deriverte $-2x$. Bare $e^x$ med kjerne $x$ er sin egen deriverte.
- [ ] $f'(x) = -x^2 e^{-x^2 - 1}$
  Du har brukt potensregelen på $e^u$. Eksponentialfunksjonen deriveres til seg selv, ganget med kjernens deriverte.
- [ ] $f'(x) = -2x\,e^{-2x}$
  Du har derivert kjernen også inni eksponenten. Eksponenten skal stå urørt: $e^{-x^2}$.

### flervalg-7
- regel: eksponential-og-logaritme

Deriver $f(x) = \ln(5x) + \pi^2$.

- [x] $f'(x) = \frac{1}{x}$
  Riktig. $\ln(5x) = \ln 5 + \ln x$, og både $\ln 5$ og $\pi^2$ er konstanter som forsvinner.
- [ ] $f'(x) = \frac{1}{5x}$
  Du har glemt den indre deriverte 5. Kjerneregelen gir $\frac{1}{5x} \cdot 5 = \frac{1}{x}$.
- [ ] $f'(x) = \frac{5}{x}$
  Du har ganget med 5 én gang for mye. $\frac{1}{5x} \cdot 5 = \frac{1}{x}$.
- [ ] $f'(x) = \frac{1}{x} + 2\pi$
  $\pi^2$ er et tall, ikke $x^2$. Den deriverte av en konstant er 0.

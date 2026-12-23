---
tittel: Integralet som grenseverdi av summer
rekkefølge: 1
---
Vi deler $[a, b]$ i $n$ like deler og summerer arealene av rektangler. Når $n \to \infty$, går summen mot det bestemte integralet. Det samme prinsippet gir algoritmer for numerisk integrasjon.

## Regler
- **Riemannsum** ($\Delta x = \frac{b - a}{n}$, $x_i = a + i\,\Delta x$): $$\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i)\,\Delta x$$

  Del intervallet $[a, b]$ i $n$ like brede deler. Hver del har bredde $\Delta x = \frac{b - a}{n}$, og delepunktene er $x_i = a + i\,\Delta x$. Over hver del tegner vi et rektangel med høyde $f(x_i)$ og areal $f(x_i)\,\Delta x$. Summen av alle rektanglene er en riemannsum. Her måles høyden i høyre endepunkt, fordi $i$ går fra $1$ til $n$.

  Når $n$ øker, blir rektanglene smalere og følger grafen bedre. Grenseverdien når $n \to \infty$ er definisjonen av det bestemte integralet. For en positiv funksjon er det arealet under grafen.

  Eksempel: $f(x) = 2x + 1$ på $[0, 2]$ med $n = 4$. Da er $\Delta x = 0{,}5$, og de høyre endepunktene er $0{,}5$, $1$, $1{,}5$ og $2$:

  $$\Big(f(0{,}5) + f(1) + f(1{,}5) + f(2)\Big) \cdot 0{,}5 = (2 + 3 + 4 + 5) \cdot 0{,}5 = 7$$

  Det eksakte integralet er $\Big[x^2 + x\Big]_0^2 = 6$. Summen er for stor, fordi $f$ er voksende og vi bruker høyre endepunkt.

  Vanlig feil: å bruke $\Delta x = \frac{1}{n}$ når intervallet ikke har lengde $1$. Bredden er alltid $\frac{b - a}{n}$.
- **Analysens fundamentalteorem** ($F' = f$): $$\int_a^b f(x)\,dx = F(b) - F(a) \qquad \frac{d}{dx}\int_a^x f(t)\,dt = f(x)$$

  Teoremet kobler integrasjon og derivasjon. Første del sier at du kan regne ut et bestemt integral med en antiderivert $F$, altså en funksjon med $F' = f$. Da trenger du ikke grenseverdien av summer.

  Andre del forklarer hvorfor. La $A(x) = \int_a^x f(t)\,dt$ være arealet fra $a$ til $x$. Øker $x$ med en liten $h$, kommer det til en smal stripe med areal omtrent $f(x) \cdot h$. Da er $\frac{A(x + h) - A(x)}{h} \approx f(x)$, og når $h \to 0$ får vi $A'(x) = f(x)$. Arealfunksjonen er altså en antiderivert. To antideriverte skiller seg bare med en konstant, og $A(a) = 0$. Derfor er $A(x) = F(x) - F(a)$, og $A(b) = F(b) - F(a)$.

  Eksempel:

  $$\int_1^4 \frac{1}{\sqrt{x}}\,dx = \Big[2\sqrt{x}\Big]_1^4 = 2 \cdot 2 - 2 \cdot 1 = 2$$

  Andre del gir for eksempel $\frac{d}{dx}\int_0^x \cos(t^2)\,dt = \cos(x^2)$. Det gjelder selv om vi ikke kan skrive opp en antiderivert til $\cos(t^2)$.

  Vanlig feil: å regne $F(a) - F(b)$. Det er alltid verdien i øvre grense minus verdien i nedre grense.
- **Trapesmetoden**: $$\int_a^b f(x)\,dx \approx \frac{\Delta x}{2}\Big(f(x_0) + 2f(x_1) + \dots + 2f(x_{n-1}) + f(x_n)\Big)$$

  I stedet for rektangler bruker vi trapeser. Over hvert delintervall trekker vi et rett linjestykke mellom punktene på grafen i de to endepunktene. Trapeset over $[x_{i-1}, x_i]$ har areal $\frac{f(x_{i-1}) + f(x_i)}{2} \cdot \Delta x$. Legger du sammen alle trapesene, kommer hvert indre punkt med to ganger, fordi det hører til to trapeser. Endepunktene $x_0 = a$ og $x_n = b$ kommer bare med én gang. Det gir formelen.

  Trapesmetoden er gjennomsnittet av venstresummen og høyresummen. Den er som regel mye mer nøyaktig enn hver av dem.

  Eksempel: $\int_0^2 x^3\,dx$ med $n = 2$, så $\Delta x = 1$:

  $$\frac{1}{2}\Big(f(0) + 2f(1) + f(2)\Big) = \frac{1}{2}(0 + 2 + 8) = 5$$

  Venstresummen er $0 + 1 = 1$ og høyresummen er $1 + 8 = 9$, og gjennomsnittet er $5$. Det eksakte svaret er $\frac{2^4}{4} = 4$. Grafen krummer oppover, så linjestykkene ligger over grafen, og metoden gir for mye.

  Vanlig feil: å gange endepunktene med $2$, eller å glemme faktoren $\frac{\Delta x}{2}$ foran parentesen.
- **Sum av de første** $n$ **tallene**: $$\sum_{i=1}^{n} i = \frac{n(n + 1)}{2}$$

  Formelen gir summen $1 + 2 + \dots + n$ uten at du legger sammen ledd for ledd. Skriv summen to ganger, én gang forlengs og én gang baklengs. Legg sammen ledd for ledd:

  $$2S = (1 + n) + (2 + n - 1) + \dots + (n + 1) = n(n + 1)$$

  Hvert par har summen $n + 1$, og det er $n$ par. Da er $S = \frac{n(n + 1)}{2}$.

  Du trenger formelen når du regner ut en riemannsum eksakt for en lineær funksjon. Da står det $\sum i$ i summen, og formelen gjør den om til et uttrykk i $n$ som du kan ta grenseverdien av.

  Eksempel: $1 + 2 + \dots + 100 = \frac{100 \cdot 101}{2} = 5050$. For $f(x) = x$ på $[0, 2]$ er $\Delta x = \frac{2}{n}$ og $x_i = \frac{2i}{n}$. Høyresummen blir

  $$\sum_{i=1}^{n} \frac{2i}{n} \cdot \frac{2}{n} = \frac{4}{n^2} \cdot \frac{n(n + 1)}{2} = \frac{2(n + 1)}{n}$$

  Den går mot $2$ når $n \to \infty$, og det stemmer med $\int_0^2 x\,dx = 2$.

  Vanlig feil: å la $n$ stå inne i summen. Bare $i$ endrer seg, så sett faktorer med $n$ utenfor summetegnet før du bruker formelen.

## Nøkkelpunkter
- Venstresum bruker venstre endepunkt i hvert delintervall, høyresum det høyre. For en voksende funksjon er venstresummen for liten og høyresummen for stor.

  I hvert delintervall $[x_{i-1}, x_i]$ må du velge hvor høyden til rektangelet skal måles. Venstresummen bruker venstre endepunkt, og høyresummen bruker det høyre:

  $$V_n = \sum_{i=0}^{n-1} f(x_i)\,\Delta x \qquad H_n = \sum_{i=1}^{n} f(x_i)\,\Delta x$$

  Er $f$ voksende, er venstre endepunkt det laveste punktet i hvert delintervall. Rektanglene ligger da under grafen, og venstresummen blir for liten. Høyre endepunkt er det høyeste, så høyresummen blir for stor. For en avtakende funksjon er det omvendt. I begge tilfeller ligger integralet mellom de to summene.

  Eksempel: $f(x) = \frac{1}{x}$ på $[1, 3]$ med $n = 2$, så $\Delta x = 1$. Her er $f$ avtakende:

  $$V_2 = \Big(f(1) + f(2)\Big) \cdot 1 = 1{,}5 \qquad H_2 = \Big(f(2) + f(3)\Big) \cdot 1 = \frac{5}{6} \approx 0{,}83$$

  Integralet er $\ln 3 \approx 1{,}10$, som ligger mellom. Nå er det venstresummen som er for stor.

  Vanlig feil: å ta med begge endepunktene av $[a, b]$, slik at du får $n + 1$ rektangler. Det skal være nøyaktig $n$.
- Se figuren [Riemannsummer](kb:r2/integrasjon/figur/riemannsummer) for hvordan summen nærmer seg integralet når $n$ øker.

  Figuren viser grafen til $f(x) = \frac{x^2}{4} + 1$ på $[0, 4]$ med $n$ rektangler under. Med knappene velger du venstresum, høyresum eller midtpunkt. Med glideren velger du $n$ fra $1$ til $50$. Under figuren står summen av rektanglene, det eksakte integralet $\frac{28}{3} \approx 9{,}33$ og feilen. Feilen er summen minus integralet.

  Slik bruker du den: Start med venstresum og $n = 4$. Feilen er negativ, fordi $f$ er voksende. Bytt til høyresum, og feilen blir positiv. Dra så glideren mot $50$, og se at feilen går mot $0$. Dobler du $n$, blir feilen omtrent halvert. Prøv til slutt midtpunkt. Da er feilen mye mindre for samme $n$.

  Eksempel: For $n = 4$ er $\Delta x = 1$, og venstresummen er

  $$\Big(f(0) + f(1) + f(2) + f(3)\Big) \cdot 1 = 1 + 1{,}25 + 2 + 3{,}25 = 7{,}5$$

  Feilen er $7{,}5 - \frac{28}{3} \approx -1{,}83$, slik figuren viser. Med midtpunkt og $n = 4$ er summen $9{,}25$, og feilen er bare omtrent $-0{,}08$.
- Tolkning: når $f$ er en vekstfart, er integralet den samlede endringen (strekning, mengde, kostnad).

  En vekstfart sier hvor raskt en størrelse endrer seg. La $Q(t)$ være størrelsen, slik at $Q'(t) = f(t)$. Fundamentalteoremet gir da

  $$\int_a^b f(t)\,dt = Q(b) - Q(a)$$

  Integralet er altså hvor mye størrelsen har endret seg fra $t = a$ til $t = b$. Riemannsummen viser det samme: $f(t_i)\,\Delta t$ er endringen i et kort tidsrom, og summen legger sammen alle de små endringene.

  Enheten til integralet er enheten til $f$ ganger enheten til $t$. Fart i meter per sekund over en tid i sekunder gir en strekning i meter.

  Eksempel: Vann renner inn i en tank med $r(t) = 20 - 2t$ liter per minutt. Fra $t = 0$ til $t = 5$ renner det inn

  $$\int_0^5 (20 - 2t)\,dt = \Big[20t - t^2\Big]_0^5 = 100 - 25 = 75 \text{ liter}$$

  Vanlig feil: å svare med hvor mye vann som er i tanken. Integralet gir bare endringen. Er det $40$ liter i tanken ved start, er det $40 + 75 = 115$ liter etter $5$ minutter.
- En numerisk integrasjon i Python legger sammen $f(x) \cdot dx$ i en løkke:

  ```python
  def f(x):
      return x**2

  a, b, n = 0, 2, 1000
  dx = (b - a) / n
  s = 0
  for i in range(n):
      s = s + f(a + i * dx) * dx
  print(s)
  ```

  Koden regner ut en venstresum for $f(x) = x^2$ på $[0, 2]$ med $n = 1000$ rektangler. Variabelen `dx` er bredden $\Delta x = \frac{2 - 0}{1000} = 0{,}002$. Variabelen `s` starter på $0$ og samler opp summen. Løkka går for $i = 0, 1, \dots, 999$. I hver runde legger den til arealet av ett rektangel, med høyde $f(a + i \cdot \Delta x)$ og bredde $\Delta x$. Siden $i$ starter på $0$, måles høyden i venstre endepunkt.

  Programmet skriver ut omtrent $2{,}663$. Det eksakte integralet er

  $$\int_0^2 x^2\,dx = \Big[\frac{x^3}{3}\Big]_0^2 = \frac{8}{3} \approx 2{,}667$$

  Svaret er litt for lite, fordi $f$ er voksende og summen er en venstresum. Med større $n$ kommer summen nærmere $\frac{8}{3}$.

  Slik leser du et slikt program på eksamen: Finn funksjonen, hvor $x$ starter og slutter, og hva som legges til i hver runde. Da vet du hvilket integral programmet tilnærmer, og du kan regne det ut eksakt.

  Vanlig feil: å glemme å gange med `dx` i løkka. Da summerer du bare høydene, og svaret blir omtrent $\frac{1}{\Delta x} = 500$ ganger for stort.

## Eksamensoppgaver
### eksamen-1: Hva regner programmet ut?
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING
- regel: riemannsum, analysens-fundamentalteorem

#### a)
Kim har skrevet denne koden:

```python
def f(x):
    return 3*x**2

def g(x):
    return -4*x

dx = 0.0001
s = 0
x = 0
while x <= 3:
    s = s + f(x)*dx + g(x)*dx
    x = x + dx
print(s)
```

Bestem verdien som blir skrevet ut (omtrent).

##### Hint
Løkka er en venstresum med svært smale rektangler for funksjonen $f(x) + g(x)$ fra 0 til 3.

##### Løsning
Programmet regner ut en tilnærmet verdi for
$$\int_0^3 \left(3x^2 - 4x\right)dx = \Big[x^3 - 2x^2\Big]_0^3 = 27 - 18 = 9$$
Det skrives ut et tall svært nær 9.

##### Svar
tall: 9 ± 0,01

## Øvingsoppgaver
### oving-1: Venstresum for hånd
- nivå: lett
- regel: riemannsum

#### a)
Regn ut venstresummen for $f(x) = x^2$ på $[0, 2]$ med $n = 4$, og sammenlign med det eksakte integralet.

##### Hint
$\Delta x = 0{,}5$. Venstre endepunkter er $0$, $0{,}5$, $1$ og $1{,}5$.

##### Løsning
$$\left(0^2 + 0{,}5^2 + 1^2 + 1{,}5^2\right) \cdot 0{,}5 = 3{,}5 \cdot 0{,}5 = 1{,}75$$
$$\int_0^2 x^2\,dx = \frac{8}{3} \approx 2{,}67$$
Venstresummen er for liten, fordi $f$ er voksende på intervallet.

### oving-2: Integralet som grenseverdi
- nivå: vanskelig
- regel: riemannsum, sum-av-de-forste

#### a)
Bruk høyresummer og formelen for $\sum_{i=1}^{n} i$ til å vise at $\int_0^1 x\,dx = \frac{1}{2}$.

##### Hint
Med $n$ delintervaller er $\Delta x = \frac{1}{n}$ og $x_i = \frac{i}{n}$.

##### Løsning
$$S_n = \sum_{i=1}^{n} \frac{i}{n} \cdot \frac{1}{n} = \frac{1}{n^2} \cdot \frac{n(n + 1)}{2} = \frac{n + 1}{2n}$$
$$\int_0^1 x\,dx = \lim_{n \to \infty} \frac{n + 1}{2n} = \lim_{n \to \infty} \left(\frac{1}{2} + \frac{1}{2n}\right) = \frac{1}{2}$$

## Flervalg
### flervalg-1
- regel: riemannsum

Regn ut høyresummen for $f(x) = x^2 + 1$ på $[0, 2]$ med $n = 2$.

- [x] $7$
  Riktig. $\Delta x = 1$, og de høyre endepunktene er $1$ og $2$: $(f(1) + f(2)) \cdot 1 = 2 + 5 = 7$.
- [ ] $3$
  Det er venstresummen, med $x = 0$ og $x = 1$. En høyresum bruker høyre endepunkt i hvert delintervall.
- [ ] $8$
  Du har tatt med alle tre punktene $0$, $1$ og $2$. Det gir $n + 1 = 3$ rektangler, men det skal være $n = 2$.
- [ ] $\frac{13}{8}$
  Du har brukt $\Delta x = \frac{1}{n} = \frac{1}{2}$. Intervallet har lengde 2, så $\Delta x = \frac{2 - 0}{2} = 1$.

### flervalg-2
- regel: riemannsum

Intervallet $[1, 5]$ deles i $n$ like deler. Hva er $\Delta x$ og $x_i$?

- [x] $\Delta x = \frac{4}{n}$ og $x_i = 1 + \frac{4i}{n}$
  Riktig. $\Delta x = \frac{b - a}{n} = \frac{5 - 1}{n}$, og $x_i = a + i\,\Delta x$.
- [ ] $\Delta x = \frac{1}{n}$ og $x_i = \frac{i}{n}$
  Det gjelder bare for intervallet $[0, 1]$. Bredden er $\frac{b - a}{n}$.
- [ ] $\Delta x = \frac{4}{n}$ og $x_i = \frac{4i}{n}$
  Du har glemt startpunktet $a = 1$. Delepunktene er $x_i = a + i\,\Delta x$.
- [ ] $\Delta x = \frac{5}{n}$ og $x_i = \frac{5i}{n}$
  Du har brukt $b$ i stedet for $b - a$. Intervallet har lengde $4$, ikke $5$.

### flervalg-3
- regel: analysens-fundamentalteorem

Regn ut $\int_1^3 2x\,dx$.

- [x] $8$
  Riktig. $\Big[x^2\Big]_1^3 = 9 - 1 = 8$.
- [ ] $-8$
  Du har regnet $F(a) - F(b)$. Det er øvre grense minus nedre grense: $F(3) - F(1)$.
- [ ] $9$
  Du har glemt nedre grense. $F(1) = 1$ skal trekkes fra.
- [ ] $4$
  Du har satt grensene inn i $f$ i stedet for i en antiderivert: $f(3) - f(1) = 6 - 2$.

### flervalg-4
- regel: analysens-fundamentalteorem

Hva er $\frac{d}{dx}\int_0^x \sin\left(t^2\right)dt$?

- [x] $\sin\left(x^2\right)$
  Riktig. Andre del av fundamentalteoremet: den deriverte av arealfunksjonen er integranden, med $t$ byttet ut med $x$.
- [ ] $2x\cos\left(x^2\right)$
  Du har derivert $\sin\left(x^2\right)$. Integralet og derivasjonen opphever hverandre, så svaret er bare integranden.
- [ ] $\sin\left(t^2\right)$
  Svaret skal være en funksjon av $x$. Bytt $t$ med den øvre grensen $x$.
- [ ] $0$
  Integralet er ikke et fast tall. Det avhenger av den øvre grensen $x$.

### flervalg-5
- regel: trapesmetoden

Bruk trapesmetoden med $n = 2$ på $\int_0^2 x^2\,dx$.

- [x] $3$
  Riktig. $\Delta x = 1$, så $\frac{1}{2}\Big(f(0) + 2f(1) + f(2)\Big) = \frac{1}{2}(0 + 2 + 4) = 3$.
- [ ] $5$
  Du har ganget endepunktene med 2. Bare de indre punktene skal ganges med 2.
- [ ] $6$
  Du har glemt faktoren $\frac{\Delta x}{2} = \frac{1}{2}$ foran parentesen.
- [ ] $\frac{8}{3}$
  Det er den eksakte verdien av integralet. Trapesmetoden gir en tilnærming, her litt for mye fordi grafen krummer oppover.

### flervalg-6
- regel: sum-av-de-forste

Hva er $1 + 2 + 3 + \dots + 50$?

- [x] $1275$
  Riktig. $\frac{50 \cdot 51}{2} = 1275$.
- [ ] $2550$
  Du har glemt å dele på 2. Hvert ledd er tatt med to ganger når du parer summen forlengs og baklengs.
- [ ] $1250$
  Du har regnet $\frac{50^2}{2}$. Formelen er $\frac{n(n + 1)}{2}$.
- [ ] $1225$
  Du har regnet $\frac{49 \cdot 50}{2}$. Med $n = 50$ er det $n(n + 1)$ i telleren.

### flervalg-7
- regel: sum-av-de-forste, riemannsum

Høyresummen for $f(x) = x$ på $[0, 3]$ med $n$ delintervaller er $S_n = \sum_{i=1}^{n} \frac{3i}{n} \cdot \frac{3}{n}$. Hva er $S_n$ skrevet uten summetegn?

- [x] $S_n = \frac{9(n + 1)}{2n}$
  Riktig. $\frac{9}{n^2} \sum_{i=1}^{n} i = \frac{9}{n^2} \cdot \frac{n(n + 1)}{2} = \frac{9(n + 1)}{2n}$. Den går mot $\frac{9}{2}$.
- [ ] $S_n = \frac{3(n + 1)}{2n}$
  Du har brukt $\Delta x = \frac{1}{n}$. Intervallet har lengde 3, så $\Delta x = \frac{3}{n}$.
- [ ] $S_n = \frac{9n(n + 1)}{2}$
  Du har glemt faktoren $\frac{1}{n^2}$. Sett faktorene med $n$ utenfor summetegnet, og ta dem med.
- [ ] $S_n = \frac{9}{2}$
  Det er grenseverdien når $n \to \infty$. For en bestemt $n$ er summen litt større.

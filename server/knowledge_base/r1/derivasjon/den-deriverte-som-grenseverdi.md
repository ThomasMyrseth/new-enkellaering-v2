---
tittel: Den deriverte som grenseverdi
rekkefølge: 1
---
Stigningstallet til en sekant er gjennomsnittlig vekstfart. Når det andre punktet nærmer seg det første, går sekanten over i tangenten, og stigningstallet blir den deriverte.

## Regler
- **Definisjonen av den deriverte**: $$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$$

  Brøken er stigningstallet til sekanten gjennom punktene $(a, f(a))$ og $(a + h, f(a + h))$. Telleren er endringen i $y$, og $h$ er endringen i $x$. Når $h$ går mot 0, glir det andre punktet inn mot det første. Sekanten går da over i tangenten. Grenseverdien, hvis den finnes, er den deriverte $f'(a)$: den momentane vekstfarten i $a$.

  Bruk definisjonen når oppgaven sier «bruk definisjonen av den deriverte». Regn ut telleren, forkort med $h$, og la $h \to 0$ til slutt.

  Eksempel: $f(x) = x^2$ og $a = 3$. Da er $f(3 + h) - f(3) = 9 + 6h + h^2 - 9 = 6h + h^2$, så

  $$f'(3) = \lim_{h \to 0} \frac{6h + h^2}{h} = \lim_{h \to 0} (6 + h) = 6$$

  Vanlig feil: å sette $h = 0$ før du har forkortet. Da får du $\frac{0}{0}$, som ikke sier noe.
- **Tangenten i** $(a, f(a))$: $$y = f'(a)(x - a) + f(a)$$

  Dette er ettpunktsformelen $y - y_1 = m(x - x_1)$ med punktet $(a, f(a))$ og stigningstallet $m = f'(a)$. Tangenten går gjennom punktet på grafen og har samme stigning som grafen der. Du trenger altså to tall: $f(a)$ og $f'(a)$.

  Eksempel: Finn tangenten til $f(x) = x^3$ i $x = 1$. Vi har $f(1) = 1$ og $f'(x) = 3x^2$, så $f'(1) = 3$. Det gir

  $$y = 3(x - 1) + 1 = 3x - 2$$

  Sjekk: $x = 1$ gir $y = 1$, som er punktet på grafen.

  Vanlig feil: å sette inn uttrykket $f'(x)$ i stedet for tallet $f'(a)$. Da blir «tangenten» ikke en rett linje. Glem heller ikke leddet $+ f(a)$.
- **Numerisk tilnærming** (liten $h$): $$f'(a) \approx \frac{f(a + h) - f(a)}{h} \qquad f'(a) \approx \frac{f(a + h) - f(a - h)}{2h}$$

  Vi stopper før grensen og bruker en liten, fast $h$, for eksempel $h = 0{,}001$. Da er brøken stigningstallet til en sekant som ligger nesten oppå tangenten. Den første formelen bruker punktene i $a$ og $a + h$. Den andre, den symmetriske differansen, bruker ett punkt på hver side av $a$. Avstanden mellom dem er $2h$, derfor står det $2h$ i nevneren.

  Bruk dette når funksjonen er vanskelig å derivere, når du bare har et program eller en tabell, eller for å sjekke svaret ditt.

  Eksempel: $f(x) = x^2$, $a = 1$ og $h = 0{,}1$. Den vanlige differansen gir $\frac{1{,}21 - 1}{0{,}1} = 2{,}1$. Den symmetriske gir

  $$\frac{f(1{,}1) - f(0{,}9)}{0{,}2} = \frac{1{,}21 - 0{,}81}{0{,}2} = 2$$

  Den eksakte verdien er $f'(1) = 2$.

  Vanlig feil: å dele på $h$ i stedet for $2h$ i den symmetriske formelen. Da blir svaret dobbelt så stort.

## Nøkkelpunkter
- Gjennomsnittlig vekstfart er stigningstallet til en sekant. Momentan vekstfart er stigningstallet til tangenten.

  Gjennomsnittlig vekstfart fra $x = a$ til $x = b$ er $\frac{f(b) - f(a)}{b - a}$. Den forteller hvor mye $f$ i snitt endrer seg per enhet i hele intervallet. Momentan vekstfart er $f'(a)$, endringen akkurat i ett punkt. Begge har enheten «enhet for $y$ per enhet for $x$».

  Se på ordene i oppgaven: «i gjennomsnitt», «fra … til …» betyr sekant. «Akkurat», «i tidspunktet» betyr tangent og derivert.

  Eksempel: En stein har falt $s(t) = 5t^2$ meter etter $t$ sekunder. Fra $t = 1$ til $t = 3$ er gjennomsnittsfarten

  $$\frac{s(3) - s(1)}{3 - 1} = \frac{45 - 5}{2} = 20$$

  altså 20 m/s. Den momentane farten etter 3 sekunder er $s'(3) = 10 \cdot 3 = 30$ m/s.

  Vanlig feil: å svare med gjennomsnittlig vekstfart når oppgaven spør etter momentan, eller å glemme enheten.
- Se figuren [Fra sekant til tangent](kb:r1/derivasjon/figur/sekant-og-tangent) for hvordan sekanten nærmer seg tangenten når $h$ blir liten.

  Figuren viser $f(x) = x^2$ med det faste punktet $(1, f(1))$ og et andre punkt $(1 + h, f(1 + h))$. Med glidebryteren endrer du $h$. Figuren viser sekanten, tangenten i $x = 1$ og stigningstallet til sekanten.

  Slik bruker du den: start med $h = 1$ og les av stigningstallet. Gjør så $h$ mindre og mindre. Sekanten legger seg inntil tangenten, og stigningstallet går mot 2. Regn så ut det samme for hånd:

  $$\frac{(1 + h)^2 - 1}{h} = \frac{2h + h^2}{h} = 2 + h$$

  Eksempel: $h = 1$ gir 3, $h = 0{,}5$ gir $2{,}5$ og $h = 0{,}1$ gir $2{,}1$. Grensen er $f'(1) = 2$.

  Legg merke til at $h$ aldri kan bli 0. Da faller punktene sammen og gir ingen sekant. Derfor trenger vi en grenseverdi.
- Den symmetriske differansen (til høyre over) er mye mer nøyaktig enn den vanlige for samme $h$.

  Når grafen krummer, vipper en sekant fra $a$ til $a + h$ litt til den ene siden av tangenten. Den symmetriske sekanten har ett punkt på hver side av $a$. Da veier feilene på de to sidene nesten opp for hverandre. Feilen blir omtrent proporsjonal med $h^2$ i stedet for $h$. Halverer du $h$, blir feilen omtrent en firedel.

  Eksempel: $f(x) = x^3$, $a = 2$ og $h = 0{,}1$. Den eksakte verdien er $f'(2) = 12$. Den vanlige differansen gir

  $$\frac{2{,}1^3 - 2^3}{0{,}1} = \frac{9{,}261 - 8}{0{,}1} = 12{,}61$$

  Den symmetriske gir

  $$\frac{2{,}1^3 - 1{,}9^3}{0{,}2} = \frac{9{,}261 - 6{,}859}{0{,}2} = 12{,}01$$

  Feilen er $0{,}61$ mot $0{,}01$. Velg derfor den symmetriske når du skal tilnærme den deriverte numerisk.
- Ikke deriverbar: der grafen har en knekk ($|x|$ i 0), et brudd, eller en loddrett tangent ($\sqrt[3]{x}$ i 0).

  $f$ er deriverbar i $a$ bare når grenseverdien i definisjonen finnes og er et endelig tall. Det svikter i tre tilfeller:

  Knekk: grensen fra venstre og grensen fra høyre er ulike. For $f(x) = |x|$ i 0 er $\frac{|h|}{h} = 1$ når $h > 0$ og $-1$ når $h < 0$. Det finnes ingen felles grense.

  Brudd: grafen hopper. Da går ikke telleren $f(a + h) - f(a)$ mot 0, og brøken vokser over alle grenser. En funksjon som ikke er kontinuerlig, er aldri deriverbar.

  Loddrett tangent: brøken går mot uendelig. For $f(x) = \sqrt[3]{x}$ i 0 er

  $$\frac{\sqrt[3]{h} - 0}{h} = \frac{1}{h^{\frac{2}{3}}} \to \infty$$

  Vanlig feil: å tro at kontinuerlig betyr deriverbar. $|x|$ er kontinuerlig i 0, men ikke deriverbar der.
- Numerisk derivasjon i Python:

  Programmet under regner ut den vanlige differansen for $f(x) = x^3$ i $a = 2$ med $h = 0{,}0001$. Funksjonen `f` er definert øverst, og den siste linjen er formelen $\frac{f(a + h) - f(a)}{h}$ skrevet i Python.

  ```python
  def f(x):
      return x**3

  a = 2
  h = 0.0001
  print((f(a + h) - f(a)) / h)
  ```

  Programmet skriver ut omtrent $12{,}0006$. Den eksakte verdien er $f'(2) = 3 \cdot 2^2 = 12$. Bytter du siste linje med `print((f(a + h) - f(a - h)) / (2*h))`, får du den symmetriske differansen. Den gir omtrent $12{,}00000001$, altså mye nærmere.

  Vanlig feil: å skrive `/ 2*h` uten parentes. Python regner da ut $\frac{\dots}{2} \cdot h$, ikke $\frac{\dots}{2h}$. Velg heller ikke $h$ ekstremt liten, som $10^{-15}$. Da gir avrundingsfeil i datamaskinen et dårlig svar.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Deriver ved hjelp av definisjonen
- nivå: middels
- regel: definisjonen-av-den-deriverte

#### a)
Bruk definisjonen av den deriverte til å finne $f'(x)$ når $f(x) = x^2 + 3x$.

##### Hint
Regn ut $f(x + h) - f(x)$ først, og forkort med $h$ før du lar $h \to 0$.

##### Løsning
$$f(x + h) - f(x) = (x + h)^2 + 3(x + h) - x^2 - 3x = 2xh + h^2 + 3h$$
$$f'(x) = \lim_{h \to 0} \frac{2xh + h^2 + 3h}{h} = \lim_{h \to 0} (2x + h + 3) = 2x + 3$$

##### Svar
uttrykk: 2x + 3

### oving-2: Numerisk derivasjon
- nivå: lett
- regel: numerisk-tilnaerming

#### a)
La $f(x) = x^3$. Regn ut $\frac{f(2 + h) - f(2)}{h}$ og $\frac{f(2 + h) - f(2 - h)}{2h}$ med $h = 0{,}001$. Sammenlign med den eksakte verdien $f'(2)$.

##### Hint
$f'(x) = 3x^2$. Bruk kalkulator eller et lite program.

##### Løsning
$$\frac{f(2{,}001) - f(2)}{0{,}001} \approx 12{,}006 \qquad \frac{f(2{,}001) - f(1{,}999)}{0{,}002} \approx 12{,}000001$$
Den eksakte verdien er $f'(2) = 3 \cdot 2^2 = 12$. Den symmetriske differansen er mye nærmere.

##### Svar
[vanlig differanse] tall: 12,006 ± 0,0005
[symmetrisk differanse] tall: 12,000001 ± 0,0005

## Flervalg
### flervalg-1
- regel: definisjonen-av-den-deriverte

Bruk definisjonen av den deriverte til å finne $f'(1)$ når $f(x) = 2x^2$.

- [x] $f'(1) = 4$
  Riktig. $\frac{2(1 + h)^2 - 2}{h} = \frac{4h + 2h^2}{h} = 4 + 2h$, som går mot 4 når $h \to 0$.
- [ ] $f'(1) = 0$
  Du har regnet $(1 + h)^2 = 1 + h^2$. Riktig er $(1 + h)^2 = 1 + 2h + h^2$.
- [ ] Grenseverdien finnes ikke, fordi den blir $\frac{0}{0}$.
  Du har satt $h = 0$ før du forkortet. Forkort med $h$ først: $\frac{4h + 2h^2}{h} = 4 + 2h$.
- [ ] $f'(1) = 2$
  Du har glemt faktoren 2 foran $x^2$. $f(1 + h) - f(1) = 2(1 + h)^2 - 2 = 4h + 2h^2$.

### flervalg-2
- regel: tangenten-i

Finn tangenten til $f(x) = x^2 - 2x$ i punktet der $x = 3$.

- [x] $y = 4x - 9$
  Riktig. $f(3) = 3$ og $f'(x) = 2x - 2$, så $f'(3) = 4$. $y = 4(x - 3) + 3 = 4x - 9$.
- [ ] $y = 4x - 12$
  Du har glemt leddet $+ f(a)$. Tangenten går gjennom $(3, f(3)) = (3, 3)$, så $y = 4(x - 3) + 3$.
- [ ] $y = (2x - 2)(x - 3) + 3$
  Du har satt inn uttrykket $f'(x)$ i stedet for tallet $f'(3) = 4$. Da blir «tangenten» ikke en rett linje.
- [ ] $y = 4x + 3$
  Du har glemt $(x - a)$ og skrevet $f'(a) \cdot x + f(a)$. Riktig er $4(x - 3) + 3$.

### flervalg-3
- regel: tangenten-i

Finn tangenten til $f(x) = e^x$ i $x = 0$.

- [x] $y = x + 1$
  Riktig. $f(0) = 1$ og $f'(0) = e^0 = 1$, så $y = 1 \cdot (x - 0) + 1 = x + 1$.
- [ ] $y = x$
  Du har glemt leddet $+ f(a)$. Tangenten går gjennom $(0, 1)$, ikke gjennom origo.
- [ ] $y = e^x \cdot x + 1$
  Du har satt inn uttrykket $f'(x) = e^x$ i stedet for tallet $f'(0) = 1$.
- [ ] $y = x - 1$
  Fortegnsfeil. Formelen er $y = f'(a)(x - a) + f(a)$, med $+ f(a)$.

### flervalg-4
- regel: numerisk-tilnaerming

Bruk den symmetriske differansen med $h = 0{,}1$ til å tilnærme $f'(2)$ når $f(x) = x^2$.

- [x] $4$
  Riktig. $\frac{f(2{,}1) - f(1{,}9)}{2 \cdot 0{,}1} = \frac{4{,}41 - 3{,}61}{0{,}2} = 4$.
- [ ] $8$
  Du har delt på $h$ i stedet for $2h$. Avstanden mellom $1{,}9$ og $2{,}1$ er $0{,}2$.
- [ ] $4{,}1$
  Det er den vanlige differansen $\frac{f(2{,}1) - f(2)}{0{,}1}$. Den symmetriske bruker $f(2 + h)$ og $f(2 - h)$.
- [ ] $0{,}8$
  Du har glemt å dele. $f(2{,}1) - f(1{,}9) = 0{,}8$ må deles på $2h = 0{,}2$.

### flervalg-5
- regel: numerisk-tilnaerming

Bruk den vanlige differansen $\frac{f(a + h) - f(a)}{h}$ med $h = 0{,}1$ til å tilnærme $f'(1)$ når $f(x) = x^3$.

- [x] $3{,}31$
  Riktig. $\frac{1{,}1^3 - 1^3}{0{,}1} = \frac{1{,}331 - 1}{0{,}1} = 3{,}31$.
- [ ] $3$
  Det er den eksakte verdien $f'(1) = 3$. Oppgaven ber om tilnærmingen med $h = 0{,}1$.
- [ ] $0{,}331$
  Du har glemt å dele på $h = 0{,}1$.
- [ ] $3{,}01$
  Det er den symmetriske differansen $\frac{1{,}1^3 - 0{,}9^3}{0{,}2}$. Oppgaven ber om den vanlige.

### flervalg-6
- regel: definisjonen-av-den-deriverte

Hvilken av funksjonene er **ikke** deriverbar i $x = 0$?

- [x] $f(x) = \sqrt[3]{x}$
  Riktig. Grafen har en loddrett tangent i 0. $\frac{\sqrt[3]{h} - 0}{h} = \frac{1}{\sqrt[3]{h^2}}$ vokser over alle grenser når $h \to 0$.
- [ ] $f(x) = x^3$
  $x^3$ er deriverbar overalt. $f'(0) = 0$, så tangenten i 0 er vannrett, ikke loddrett.
- [ ] $f(x) = |x - 1|$
  Knekken til $|x - 1|$ ligger i $x = 1$, ikke i $x = 0$. Nær 0 er $f(x) = 1 - x$, med $f'(0) = -1$.
- [ ] $f(x) = e^{-x}$
  $e^{-x}$ er deriverbar for alle $x$, med $f'(0) = -1$.

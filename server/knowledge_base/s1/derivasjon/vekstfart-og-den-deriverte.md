---
tittel: Vekstfart og den deriverte
rekkefølge: 1
---
Gjennomsnittlig vekstfart er stigningstallet til en sekant. Når vi lar det andre punktet nærme seg det første, blir sekanten til en tangent, og grenseverdien er den deriverte.

## Regler
- **Gjennomsnittlig vekstfart** på $[a, b]$: $$\frac{\Delta f}{\Delta x} = \frac{f(b) - f(a)}{b - a}$$

  Gjennomsnittlig vekstfart er hvor mye $f$ endrer seg per enhet $x$, i gjennomsnitt over intervallet. $\Delta f = f(b) - f(a)$ er endringen i funksjonsverdi, og $\Delta x = b - a$ er lengden av intervallet. Geometrisk er det stigningstallet til sekanten, den rette linjen gjennom $(a, f(a))$ og $(b, f(b))$.

  Enheten er enheten til $f$ per enhet til $x$, for eksempel kroner per enhet eller personer per år.

  Eksempel: Kostnaden er $K(x) = 0{,}5x^2 + 20x + 1000$ kroner for $x$ enheter. På $[10, 30]$ er $K(10) = 1250$ og $K(30) = 2050$:

  $$\frac{K(30) - K(10)}{30 - 10} = \frac{2050 - 1250}{20} = 40$$

  Når produksjonen øker fra 10 til 30 enheter, øker kostnaden i gjennomsnitt med 40 kr per ekstra enhet.

  Vanlig feil: å bytte rekkefølge bare i telleren, for eksempel $\frac{f(a) - f(b)}{b - a}$. Da får du feil fortegn. Begynn med $b$ både oppe og nede.
- **Den deriverte som grenseverdi**: $$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$$

  Den deriverte er den momentane vekstfarten, altså vekstfarten i ett punkt. Vi starter med en sekant fra $a$ til $a + h$. Stigningstallet er $\frac{f(a + h) - f(a)}{h}$. Når $h$ går mot 0, kommer det andre punktet nærmere og nærmere. Sekanten blir til tangenten, og stigningstallet nærmer seg $f'(a)$.

  Du kan ikke sette $h = 0$ direkte, for da får du $\frac{0}{0}$. Forenkle først, slik at du kan forkorte med $h$. La deretter $h \to 0$.

  Eksempel: $f(x) = x^2$ i $a = 3$:

  $$\frac{(3 + h)^2 - 9}{h} = \frac{9 + 6h + h^2 - 9}{h} = \frac{6h + h^2}{h} = 6 + h \;\to\; 6$$

  Altså er $f'(3) = 6$.

  Vanlig feil: å skrive $(3 + h)^2 = 9 + h^2$. Bruk første kvadratsetning, så du får med leddet $6h$. Uten det forsvinner hele svaret.
- **Tangenten i $(a, f(a))$**: $$y = f'(a)(x - a) + f(a)$$

  Tangenten er den rette linjen som berører grafen i punktet $(a, f(a))$ og har samme stigning som grafen der. Stigningstallet er $f'(a)$. Formelen er ettpunktsformelen $y - y_1 = m(x - x_1)$, med $m = f'(a)$, $x_1 = a$ og $y_1 = f(a)$.

  Fremgangsmåte: regn ut $f(a)$ og $f'(a)$ som tall. Sett dem inn i formelen, og trekk sammen.

  Eksempel: $f(x) = x^2$ i $a = 3$. Her er $f(3) = 9$ og $f'(3) = 6$:

  $$y = 6(x - 3) + 9 = 6x - 9$$

  Kontroll: $x = 3$ gir $y = 18 - 9 = 9$. Linjen går gjennom punktet.

  Nær $a$ ligger tangenten tett inntil grafen. Den kan derfor brukes til å anslå funksjonsverdier i nærheten.

  Vanlig feil: å bruke uttrykket $f'(x)$ som stigningstall i stedet for tallet $f'(a)$. Da blir det ikke en rett linje. En annen feil er å glemme $+ f(a)$ til slutt.

## Nøkkelpunkter
- Gjennomsnittlig vekstfart gjelder et intervall, momentan vekstfart et punkt. Bruk riktig begrep i tolkningen.

  Gjennomsnittlig vekstfart beskriver hva som skjer over et helt intervall. Momentan vekstfart beskriver hva som skjer i ett bestemt øyeblikk. Tolkningen skal vise hvilken av dem du har regnet ut.

  Fremgangsmåte for tolkning: si hvilken størrelse som endrer seg, og med hvor mye per enhet. Ta med enheter. For gjennomsnitt nevner du intervallet. For momentan vekstfart nevner du punktet.

  Eksempel: Salget $S(t)$ er i tusen kroner, og $t$ er måneder.

  Gjennomsnittlig vekstfart 4 på $[0, 6]$: «De første seks månedene økte salget i gjennomsnitt med 4000 kr per måned.»

  $S'(6) = 2$: «Etter seks måneder øker salget med 2000 kr per måned.»

  Vanlig feil: å tolke vekstfarten som en verdi, for eksempel «salget er 2000 kr». $S'(6)$ sier hvor fort salget endrer seg, ikke hvor stort det er.
- Fra en graf: les av to punkter for gjennomsnittlig vekstfart, og tegn tangenten og les av stigningstallet for momentan vekstfart.

  Gjennomsnittlig vekstfart er stigningstallet til sekanten. Den finner du fra to punkter på grafen. Momentan vekstfart er stigningstallet til tangenten. Da må du tegne tangenten først og lese av punkter på den.

  Fremgangsmåte for momentan vekstfart:

  1. Legg en linjal inntil grafen i punktet, slik at den bare berører grafen der.
  2. Tegn tangenten langt ut til begge sider.
  3. Les av to punkter på tangenten som ligger langt fra hverandre og har tydelige koordinater.
  4. Regn ut stigningstallet $\frac{\Delta y}{\Delta x}$.

  Eksempel: Tangenten i $(0, 1)$ går gjennom $(1, 5)$. Da er $f'(0) = \frac{5 - 1}{1 - 0} = 4$.

  Vanlig feil: å lese av det andre punktet på grafen i stedet for på tangenten. Da får du gjennomsnittlig vekstfart, ikke momentan. Avlesningen er et anslag, så svaret kan avvike litt fra fasiten.
- Momentan vekstfart null betyr vannrett tangent, ofte et topp- eller bunnpunkt.

  Når $f'(a) = 0$, har tangenten stigningstall 0. Den er vannrett. I et toppunkt går grafen fra å stige til å synke. Stigningstallet går da fra positivt til negativt, og må være 0 akkurat i toppen. Det samme gjelder et bunnpunkt, bare motsatt.

  Fremgangsmåte: løs $f'(x) = 0$. Undersøk fortegnet til $f'(x)$ på hver side av løsningen. Skifter fortegnet fra pluss til minus, er det et toppunkt. Fra minus til pluss er det et bunnpunkt.

  Eksempel: $f(x) = x^2 - 4x + 5$ gir $f'(x) = 2x - 4$. $f'(x) = 0$ når $x = 2$. For $x < 2$ er $f'(x)$ negativ, og for $x > 2$ er den positiv. Altså er $(2, f(2)) = (2, 1)$ et bunnpunkt.

  Vanlig feil: å konkludere med topp- eller bunnpunkt uten å sjekke fortegnet. $f(x) = x^3$ har $f'(0) = 0$, men grafen stiger på begge sider. Da er det et terrassepunkt.
- Se figuren [Fra sekant til tangent](kb:s1/derivasjon/figur/sekant-og-tangent) for hvordan stigningstallet til sekanten nærmer seg $f'(1)$.

  Figuren viser grafen til $f(x) = x^2$ og punktet $(1, 1)$. Det andre punktet på sekanten er $(1 + h, f(1 + h))$. Med glidebryteren endrer du $h$ fra 2,5 ned til 0,05. Den gule linjen er sekanten, og den stiplede linjen er tangenten i $x = 1$.

  Under grafen står stigningstallet til sekanten. Det er $2 + h$, fordi

  $$\frac{(1 + h)^2 - 1}{h} = \frac{2h + h^2}{h} = 2 + h$$

  Slik bruker du figuren: start med $h = 2$. Da er stigningstallet 4. Dra glidebryteren sakte mot venstre. Med $h = 0{,}5$ er det $2{,}5$, og med $h = 0{,}05$ er det $2{,}05$. Sekanten legger seg nesten oppå tangenten.

  Legg merke til at $h$ aldri blir 0. Den deriverte er tallet stigningstallet nærmer seg, her $f'(1) = 2$. Den finner du ikke ved å sette $h = 0$.

## Eksamensoppgaver
### eksamen-1: Påstand om gjennomsnittlig vekstfart
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 2a
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING
- regel: gjennomsnittlig-vekstfart

#### a)
Avgjør om påstanden er sann eller usann, og forklar hvordan du resonnerer: «Den gjennomsnittlige vekstfarten til $f(x) = x^2 - 3$ i intervallet $[1, 5]$ er 6.»

##### Hint
Regn ut $f(1)$ og $f(5)$.

##### Løsning
$$\frac{f(5) - f(1)}{5 - 1} = \frac{22 - (-2)}{4} = 6$$
Påstanden er sann.

### eksamen-2: Vekstfart lest av en graf
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 6
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: gjennomsnittlig-vekstfart, tangenten-i-a-f-a

#### a)
Grafen til en funksjon $f$ går gjennom $(0, 1)$ og $(3, 4)$. Bestem den gjennomsnittlige vekstfarten til $f$ i intervallet $[0, 3]$.

##### Hint
Bruk de to punktene.

##### Løsning
$$\frac{4 - 1}{3 - 0} = 1$$

##### Svar
tall: 1

#### b)
Tangenten til grafen i $(0, 1)$ går også gjennom $(1, 5)$, og tangenten i $(3, 4)$ går også gjennom $(4, 2)$. Bestem den momentane vekstfarten når $x = 0$ og når $x = 3$, og forklar hvordan du kommer fram til svarene.

##### Hint
Den momentane vekstfarten er stigningstallet til tangenten.

##### Løsning
$$f'(0) = \frac{5 - 1}{1 - 0} = 4, \qquad f'(3) = \frac{2 - 4}{4 - 3} = -2$$
Den momentane vekstfarten er stigningstallet til tangenten i punktet, og hver tangent er gitt ved to punkter.

##### Svar
[f′(0)] tall: 4
[f′(3)] tall: -2

## Øvingsoppgaver
### oving-1: Gjennomsnittlig vekstfart for en eksponentialfunksjon
- nivå: lett
- regel: gjennomsnittlig-vekstfart

#### a)
Finn den gjennomsnittlige vekstfarten til $f(x) = 2^x$ i intervallet $[0, 3]$.

##### Hint
$f(0) = 1$ og $f(3) = 8$.

##### Løsning
$$\frac{8 - 1}{3 - 0} = \frac{7}{3}$$

##### Svar
uttrykk: 7/3

### oving-2: Derivasjon med definisjonen
- nivå: middels
- regel: den-deriverte-som-grenseverdi

#### a)
Bruk definisjonen av den deriverte til å vise at $f(x) = 3x^2$ har $f'(x) = 6x$.

##### Hint
Regn ut $f(x + h) - f(x)$ og forkort med $h$ før du lar $h \to 0$.

##### Løsning
$$\frac{3(x + h)^2 - 3x^2}{h} = \frac{6xh + 3h^2}{h} = 6x + 3h \;\to\; 6x \quad\text{når } h \to 0$$

## Flervalg
### flervalg-1
- regel: gjennomsnittlig-vekstfart

Hva er den gjennomsnittlige vekstfarten til $f(x) = x^2 + 1$ i intervallet $[1, 3]$?

- [x] $4$
  Riktig. $\frac{f(3) - f(1)}{3 - 1} = \frac{10 - 2}{2} = 4$.
- [ ] $-4$
  Du har byttet rekkefølge bare i telleren. Begynn med $b = 3$ både oppe og nede: $\frac{f(3) - f(1)}{3 - 1}$.
- [ ] $8$
  Du har glemt å dele på lengden av intervallet. $\Delta f = 8$, men $\Delta x = 2$.
- [ ] $6$
  Det er den momentane vekstfarten $f'(3) = 2 \cdot 3$. Oppgaven spør etter gjennomsnittet over hele intervallet.

### flervalg-2
- regel: gjennomsnittlig-vekstfart

Hva er den gjennomsnittlige vekstfarten til $f(x) = 3 \cdot 2^x$ i intervallet $[1, 3]$?

- [x] $9$
  Riktig. $f(1) = 6$ og $f(3) = 24$, så $\frac{24 - 6}{3 - 1} = \frac{18}{2} = 9$.
- [ ] $18$
  Du har glemt å dele på $\Delta x = 3 - 1 = 2$.
- [ ] $4$
  Du har delt funksjonsverdiene på hverandre, $\frac{24}{6} = 4$. Vekstfart er differansen $\Delta f$ delt på $\Delta x$.
- [ ] $-9$
  Fortegnet er feil. Du har regnet $f(1) - f(3)$ i telleren, men $3 - 1$ i nevneren.

### flervalg-3
- regel: den-deriverte-som-grenseverdi

Bruk definisjonen av den deriverte til å finne $f'(3)$ når $f(x) = x^2$.

- [x] $6$
  Riktig. $\frac{(3 + h)^2 - 9}{h} = \frac{6h + h^2}{h} = 6 + h \to 6$ når $h \to 0$.
- [ ] $0$
  Du har brukt $(3 + h)^2 = 9 + h^2$. Med første kvadratsetning er $(3 + h)^2 = 9 + 6h + h^2$.
- [ ] $9$
  Det er funksjonsverdien $f(3)$. Den deriverte er stigningstallet, altså grenseverdien av differansebrøken.
- [ ] Grenseverdien eksisterer ikke, fordi nevneren går mot 0.
  Telleren går også mot 0. Forkort med $h$ først, så går brøken mot 6.

### flervalg-4
- regel: den-deriverte-som-grenseverdi

Hvilket uttrykk er $f'(2)$?

- [x] $\lim_{h \to 0} \frac{f(2 + h) - f(2)}{h}$
  Riktig. Det er stigningstallet til sekanten gjennom $(2, f(2))$ og $(2 + h, f(2 + h))$ når $h \to 0$.
- [ ] $\lim_{h \to 0} \frac{f(2 + h) - f(2)}{2 + h}$
  Nevneren skal være avstanden mellom $x$-verdiene, $(2 + h) - 2 = h$, ikke $2 + h$.
- [ ] $\lim_{h \to 0} \frac{f(2 + h) - f(h)}{h}$
  Det andre punktet skal være $x = 2$, så du trekker fra $f(2)$, ikke $f(h)$.
- [ ] $\frac{f(3) - f(2)}{1}$
  Det er den gjennomsnittlige vekstfarten på $[2, 3]$. Den deriverte krever at $h \to 0$.

### flervalg-5
- regel: tangenten-i-a-f-a

Finn likningen for tangenten til $f(x) = x^2$ i punktet $(1, f(1))$.

- [x] $y = 2x - 1$
  Riktig. $f(1) = 1$ og $f'(1) = 2$, så $y = 2(x - 1) + 1 = 2x - 1$.
- [ ] $y = 2x - 2$
  Du har glemt $+ f(a)$ til slutt. $y = 2(x - 1) + 1$, ikke bare $2(x - 1)$.
- [ ] $y = 2x(x - 1) + 1$
  Du har brukt uttrykket $f'(x) = 2x$ som stigningstall. Bruk tallet $f'(1) = 2$, så blir tangenten en rett linje.
- [ ] $y = 2x + 1$
  Fortegnsfeil i parentesen. Formelen har $(x - a)$, og med $a = 1$ blir det $(x - 1)$.

### flervalg-6
- regel: tangenten-i-a-f-a

Om en funksjon $f$ vet vi at $f(2) = 5$ og $f'(2) = -3$. Hva er likningen for tangenten i $x = 2$?

- [x] $y = -3x + 11$
  Riktig. $y = -3(x - 2) + 5 = -3x + 6 + 5 = -3x + 11$.
- [ ] $y = -3x - 1$
  Du har skrevet $(x + 2)$. Med $a = 2$ er parentesen $(x - 2)$, og $-3 \cdot (-2) = +6$.
- [ ] $y = 5x - 3$
  Du har byttet om tallene. Stigningstallet er $f'(2) = -3$, og punktet har $y$-verdi $f(2) = 5$.
- [ ] $y = -3x + 5$
  Du har glemt $-a$ i parentesen. Tangenten går gjennom $(2, 5)$, og $-3 \cdot 2 + 5 = -1$, ikke 5.

### flervalg-7
- regel: den-deriverte-som-grenseverdi

$S(t)$ er salget i kroner $t$ måneder etter at en butikk åpnet. Hva betyr $S'(6) = 2000$?

- [x] Etter 6 måneder øker salget med omtrent 2000 kr per måned.
  Riktig. Den deriverte er momentan vekstfart: hvor fort salget endrer seg akkurat da.
- [ ] Etter 6 måneder er salget 2000 kr.
  Det ville vært $S(6) = 2000$. $S'(6)$ sier hvor fort salget endrer seg, ikke hvor stort det er.
- [ ] Salget økte med 2000 kr per måned i gjennomsnitt de 6 første månedene.
  Det er gjennomsnittlig vekstfart på $[0, 6]$. $S'(6)$ gjelder ett tidspunkt, ikke et intervall.
- [ ] Salget øker med 2000 kr hver måned de neste 6 månedene.
  $S'(6)$ gjelder bare tidspunktet $t = 6$. Vekstfarten kan endre seg senere.

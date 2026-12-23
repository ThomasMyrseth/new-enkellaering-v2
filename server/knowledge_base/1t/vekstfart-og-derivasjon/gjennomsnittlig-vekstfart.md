---
tittel: Gjennomsnittlig vekstfart
rekkefølge: 1
video-gjennomsnittlig-vekstfart: https://www.youtube.com/watch?v=RVWVJjevzaQ
---
Den gjennomsnittlige vekstfarten til $f$ fra $x = a$ til $x = b$ er endringen i funksjonsverdi delt på endringen i $x$. Grafisk er den stigningstallet til linjen gjennom $(a, f(a))$ og $(b, f(b))$.

## Regler
- **Gjennomsnittlig vekstfart** ($a \neq b$): $$\frac{\Delta y}{\Delta x} = \frac{f(b) - f(a)}{b - a}$$

  $\Delta$ (delta) betyr «endring i». $\Delta y = f(b) - f(a)$ er hvor mye funksjonsverdien endrer seg, og $\Delta x = b - a$ er hvor mye $x$ endrer seg. Brøken gir endringen per enhet $x$, i gjennomsnitt over intervallet. Kravet $a \neq b$ trengs, fordi du ellers deler på null.

  Grafisk er det stigningstallet til sekanten, altså linjen gjennom $(a, f(a))$ og $(b, f(b))$.

  Eksempel: $f(x) = x^2 - 2x$ fra $x = 1$ til $x = 4$:

  $$\frac{f(4) - f(1)}{4 - 1} = \frac{8 - (-1)}{3} = \frac{9}{3} = 3$$

  Vanlig feil: å bytte rekkefølge bare i telleren, som $\frac{f(1) - f(4)}{4 - 1}$. Da får du feil fortegn. Bruk samme rekkefølge oppe og nede.
- **Stigningstall gjennom to punkter**: $$a = \frac{y_2 - y_1}{x_2 - x_1}$$

  Stigningstallet til en rett linje er hvor mye $y$ øker når $x$ øker med 1. Mellom to punkter på linjen øker $y$ med $y_2 - y_1$ og $x$ med $x_2 - x_1$. Brøken gir økningen per enhet. Den blir den samme uansett hvilke to punkter du velger, fordi linjen er rett.

  Dette er den samme formelen som for gjennomsnittlig vekstfart. Den gjennomsnittlige vekstfarten er stigningstallet til linjen gjennom to punkter på grafen.

  Eksempel: Linjen gjennom $(-1, 5)$ og $(3, -3)$ har

  $$a = \frac{-3 - 5}{3 - (-1)} = \frac{-8}{4} = -2$$

  Likningen er $y = -2x + b$. Punktet $(-1, 5)$ gir $5 = 2 + b$, så $b = 3$ og $y = -2x + 3$.

  Vanlig feil: å miste et minustegn når en koordinat er negativ. Bruk parentes: $3 - (-1) = 4$.

## Nøkkelpunkter
- Svar alltid med enhet og en praktisk tolkning: «i gjennomsnitt økte antallet med 80 brukere per måned».

  Gjennomsnittlig vekstfart er et forhold mellom to størrelser. Enheten er derfor enheten til $y$ per enhet til $x$, for eksempel kr per år eller brukere per måned. Et tall uten enhet sier lite. Tolkningen oversetter tallet til situasjonen.

  Fremgangsmåte: Si hvilket intervall det gjelder, hva som endrer seg, hvor mye per enhet, og at det er et gjennomsnitt.

  Eksempel: Et basseng inneholder $V(t)$ liter vann $t$ minutter etter at fyllingen startet. $V(10) = 300$ og $V(30) = 1100$ gir

  $$\frac{1100 - 300}{30 - 10} = \frac{800}{20} = 40$$

  Tolkning: «Fra 10 til 30 minutter økte vannmengden i gjennomsnitt med 40 liter per minutt.»

  Vanlig feil: å skrive «vekstfarten er 40» uten enhet og uten å si hva som vokser.
- Et negativt svar betyr gjennomsnittlig nedgang.

  Er $f(b) < f(a)$ og $b > a$, er telleren negativ og nevneren positiv. Da blir brøken negativ. Funksjonen er lavere i slutten av intervallet enn i starten, og sekanten heller nedover. I en praktisk tolkning bruker du ord som «minket» eller «sank», og oppgir tallet uten minus.

  Eksempel: En bil er verdt 300 000 kr i 2020 og 180 000 kr i 2024:

  $$\frac{180\,000 - 300\,000}{2024 - 2020} = \frac{-120\,000}{4} = -30\,000$$

  Tolkning: «Fra 2020 til 2024 sank verdien i gjennomsnitt med 30 000 kr per år.»

  Vanlig feil: å skrive «verdien sank med $-30\,000$ kr per år». Dobbelt negativt betyr at den økte.
- Gjennomsnittlig vekstfart sier ingenting om hvordan funksjonen oppfører seg mellom endepunktene.

  Den gjennomsnittlige vekstfarten bruker bare to punkter, starten og slutten. Hva som skjer mellom dem, er ikke med. Funksjonen kan ha steget og sunket flere ganger og likevel gi den samme verdien.

  Eksempel: $f(x) = x^2 - 4x$ fra $x = 0$ til $x = 4$:

  $$\frac{f(4) - f(0)}{4 - 0} = \frac{0 - 0}{4} = 0$$

  Den gjennomsnittlige vekstfarten er 0. Men funksjonen er ikke konstant. Den synker til $f(2) = -4$ og stiger så tilbake til 0.

  Vil du vite hvordan funksjonen endrer seg i ett bestemt punkt, bruker du den momentane vekstfarten $f'(x)$.

  Vanlig feil: å konkludere med at en størrelse har vokst jevnt bare fordi den gjennomsnittlige vekstfarten er positiv.
- Eksamen viser ofte et kort program som regner ut $\frac{f(b) - f(a)}{b - a}$. Kjenn igjen formelen i koden.

  Mange eksamensoppgaver viser et kort Python-program og spør hva det regner ut. Se etter en linje med samme form som formelen: en differanse av funksjonsverdier delt på en differanse av $x$-verdier. Da er svaret den gjennomsnittlige vekstfarten.

  Fremgangsmåte:

  1. Finn funksjonen etter `def f(x):`.
  2. Finn verdiene til `a` og `b`.
  3. Kjenn igjen linjen `(f(b) - f(a)) / (b - a)`.
  4. Regn ut verdien for hånd, og si hva den betyr.

  Eksempel: Programmet har `return 3*x**2` i funksjonen, `a = 1` og `b = 3`. Da er

  $$\frac{f(3) - f(1)}{3 - 1} = \frac{27 - 3}{2} = 12$$

  Programmet skriver ut 12.0. Det er den gjennomsnittlige vekstfarten til $f(x) = 3x^2$ fra $x = 1$ til $x = 3$.

  I Python betyr `**` potens og `*` ganging. Derfor er `3*x**2` det samme som $3x^2$.

  Vanlig feil: å lese `x**2` som $2x$.

## Eksamensoppgaver
### eksamen-1: Hva regner programmet ut?
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING
- regel: gjennomsnittlig-vekstfart

#### a)
Emil har skrevet programmet nedenfor. Hvilken verdi skrives ut, og hva forteller verdien?

```python
def f(x):
    return x**2 - 4*x + 1

a = 1
b = 4
v = (f(b) - f(a)) / (b - a)
print(v)
```

##### Hint
Regn ut $f(1)$ og $f(4)$. Hva kalles brøken programmet regner ut?

##### Løsning
$$f(4) = 16 - 16 + 1 = 1, \qquad f(1) = 1 - 4 + 1 = -2$$
$$v = \frac{1 - (-2)}{4 - 1} = 1$$
Programmet skriver ut 1.0. Det er den gjennomsnittlige vekstfarten til $f(x) = x^2 - 4x + 1$ fra $x = 1$ til $x = 4$, altså stigningstallet til linjen gjennom $(1, -2)$ og $(4, 1)$.

##### Svar
tall: 1

## Øvingsoppgaver
### oving-1: Gjennomsnittlig vekstfart
- nivå: lett
- regel: gjennomsnittlig-vekstfart

#### a)
Finn den gjennomsnittlige vekstfarten til $f(x) = x^2 + 2x$ i intervallet $[1, 3]$.

##### Hint
Regn ut $f(1)$ og $f(3)$ først.

##### Løsning
$$f(3) = 9 + 6 = 15, \qquad f(1) = 1 + 2 = 3$$
$$\frac{f(3) - f(1)}{3 - 1} = \frac{12}{2} = 6$$

##### Svar
tall: 6

## Flervalg
### flervalg-1
- regel: gjennomsnittlig-vekstfart

Hva er den gjennomsnittlige vekstfarten til $f(x) = x^2 - 3x$ fra $x = 1$ til $x = 4$?

- [x] $2$
  Riktig. $f(4) = 16 - 12 = 4$ og $f(1) = 1 - 3 = -2$, så $\frac{4 - (-2)}{4 - 1} = \frac{6}{3} = 2$.
- [ ] $-2$
  Du har byttet rekkefølge bare i telleren: $\frac{f(1) - f(4)}{4 - 1}$. Bruk samme rekkefølge oppe og nede.
- [ ] $6$
  $6$ er bare endringen $\Delta y$. Del på $\Delta x = 4 - 1 = 3$.
- [ ] $\frac{2}{3}$
  Du har mistet minustegnet i $f(1) = -2$. Med parentes blir telleren $4 - (-2) = 6$.

### flervalg-2
- regel: gjennomsnittlig-vekstfart

En tank inneholder $V(t)$ liter vann $t$ minutter etter at tappingen startet. $V(2) = 150$ og $V(6) = 50$. Hvilken tolkning er riktig?

- [x] Fra 2 til 6 minutter minket vannmengden i gjennomsnitt med 25 liter per minutt.
  Riktig. $\frac{50 - 150}{6 - 2} = \frac{-100}{4} = -25$. Et negativt svar betyr nedgang, så du skriver «minket med 25».
- [ ] Fra 2 til 6 minutter minket vannmengden i gjennomsnitt med $-25$ liter per minutt.
  Dobbelt negativt: «minket med $-25$» betyr at vannmengden økte. Bruk «minket» og tallet uten minus.
- [ ] Fra 2 til 6 minutter økte vannmengden i gjennomsnitt med 25 liter per minutt.
  Du har fått feil fortegn. Vannmengden går fra 150 til 50 liter, så den minker.
- [ ] Fra 2 til 6 minutter minket vannmengden i gjennomsnitt med 100 liter per minutt.
  100 liter er hele endringen. Del på de 4 minuttene: $\frac{-100}{4} = -25$.

### flervalg-3
- regel: gjennomsnittlig-vekstfart

Hva skriver programmet ut?

```python
def f(x):
    return 2*x**2

a = 1
b = 3
print((f(b) - f(a)) / (b - a))
```

- [x] 8.0
  Riktig. Programmet regner ut den gjennomsnittlige vekstfarten til $f(x) = 2x^2$ fra 1 til 3: $\frac{18 - 2}{3 - 1} = \frac{16}{2} = 8$.
- [ ] 4.0
  Du har lest `x**2` som $2x$, altså $f(x) = 4x$. `**` betyr potens, så $f(x) = 2x^2$.
- [ ] 16.0
  $16$ er bare telleren $f(3) - f(1)$. Programmet deler på $b - a = 2$.
- [ ] -8.0
  Du har regnet $f(a) - f(b)$. Programmet regner $f(b) - f(a)$, og $f(3) = 18$ er større enn $f(1) = 2$.

### flervalg-4
- regel: gjennomsnittlig-vekstfart

Hva er den gjennomsnittlige vekstfarten til $f(x) = x^3$ fra $x = -1$ til $x = 2$?

- [x] $3$
  Riktig. $f(2) = 8$ og $f(-1) = -1$, så $\frac{8 - (-1)}{2 - (-1)} = \frac{9}{3} = 3$.
- [ ] $\frac{7}{3}$
  Du har mistet minustegnet i $f(-1) = -1$. Telleren er $8 - (-1) = 9$.
- [ ] $9$
  Du har regnet $\Delta x = 2 - 1 = 1$. Med parentes er $2 - (-1) = 3$.
- [ ] $7$
  Du har mistet minustegnet både i telleren og i nevneren. Riktig er $\frac{8 - (-1)}{2 - (-1)} = \frac{9}{3}$.

### flervalg-5
- regel: stigningstall-gjennom-to-punkter

Hva er stigningstallet til linjen gjennom $(-2, 3)$ og $(4, -9)$?

- [x] $-2$
  Riktig. $a = \frac{-9 - 3}{4 - (-2)} = \frac{-12}{6} = -2$.
- [ ] $-6$
  Du har mistet minustegnet i nevneren: $4 - (-2) = 6$, ikke $2$.
- [ ] $2$
  Du har byttet rekkefølge bare i telleren. Med $y_1 - y_2$ oppe må du ha $x_1 - x_2$ nede.
- [ ] $-\frac{1}{2}$
  Du har delt $\Delta x$ på $\Delta y$. Stigningstallet er endringen i $y$ delt på endringen i $x$.

### flervalg-6
- regel: stigningstall-gjennom-to-punkter

Hva er likningen for linjen gjennom $(1, 2)$ og $(3, 8)$?

- [x] $y = 3x - 1$
  Riktig. $a = \frac{8 - 2}{3 - 1} = 3$. Punktet $(1, 2)$ gir $2 = 3 \cdot 1 + b$, så $b = -1$.
- [ ] $y = 3x + 2$
  Du har brukt $y$-koordinaten til $(1, 2)$ som konstantledd. Konstantleddet er $y$-verdien der $x = 0$: $b = 2 - 3 = -1$.
- [ ] $y = \frac{1}{3}x + \frac{5}{3}$
  Du har delt $\Delta x$ på $\Delta y$. Stigningstallet er $\frac{\Delta y}{\Delta x} = \frac{6}{2} = 3$.
- [ ] $y = 3x + 5$
  Fortegnsfeil når du løser for $b$. $2 = 3 + b$ gir $b = 2 - 3 = -1$.

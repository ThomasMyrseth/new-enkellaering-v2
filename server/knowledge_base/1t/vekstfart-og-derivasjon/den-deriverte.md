---
tittel: Den deriverte og tangenter
rekkefølge: 2
video-potensregelen: https://www.youtube.com/watch?v=Kul1RHwK6pE
video-tangenten-i-a-f-a: https://www.youtube.com/watch?v=3CSe9_cRIt8
---
Den deriverte $f'(a)$ er den momentane vekstfarten i $x = a$. Vi finner den som grenseverdien av gjennomsnittlig vekstfart når intervallet krymper mot null, og den er stigningstallet til tangenten.

## Regler
- **Definisjonen av den deriverte**: $$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}$$

  Brøken $\frac{f(x + h) - f(x)}{h}$ er den gjennomsnittlige vekstfarten fra $x$ til $x + h$, altså stigningstallet til en sekant. Når $h$ går mot 0, nærmer det andre punktet seg det første, og sekanten nærmer seg tangenten. Grenseverdien er derfor stigningstallet til tangenten, som er den momentane vekstfarten.

  Fremgangsmåte:

  1. Regn ut $f(x + h)$.
  2. Regn ut $f(x + h) - f(x)$, og forenkle. Alle ledd uten $h$ skal forsvinne.
  3. Del på $h$.
  4. La $h$ gå mot 0.

  Eksempel: $f(x) = 2x^2$ gir

  $$f(x + h) - f(x) = 2(x^2 + 2xh + h^2) - 2x^2 = 4xh + 2h^2$$

  $$f'(x) = \lim_{h \to 0} \frac{4xh + 2h^2}{h} = \lim_{h \to 0} (4x + 2h) = 4x$$

  Vanlig feil: å sette $h = 0$ før du har forkortet. Da får du $\frac{0}{0}$, som ikke er et tall.
- **Potensregelen**: $$\left(x^n\right)' = n x^{n - 1}$$

  Når du deriverer en potens av $x$, flytter du eksponenten ned foran og trekker 1 fra eksponenten. Regelen gjelder for alle hele tall $n$, og også for negative tall og brøker.

  Hvorfor for $n = 2$: Definisjonen gir

  $$\frac{(x + h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h$$

  Når $h$ går mot 0, går dette mot $2x$. Det er nettopp $2x^{2 - 1}$.

  Eksempel: $(x^3)' = 3x^2$, $(x^5)' = 5x^4$ og $(x)' = 1 \cdot x^0 = 1$. Regelen virker også for $\frac{1}{x} = x^{-1}$:

  $$\left(x^{-1}\right)' = -1 \cdot x^{-2} = -\frac{1}{x^2}$$

  Vanlig feil: å trekke 1 fra eksponenten uten å flytte den ned foran, som $(x^3)' = x^2$.
- **Konstant og sum**: $$\big(a f(x) + b g(x) + c\big)' = a f'(x) + b g'(x)$$

  Den deriverte av en sum er summen av de deriverte. En konstant faktor blir stående foran, og et konstantledd forsvinner. Dermed kan du derivere et polynom ledd for ledd.

  Hvorfor: Et konstantledd $c$ flytter bare grafen opp eller ned. Det endrer ikke stigningen noe sted. En faktor $a$ strekker grafen loddrett, og da blir alle stigningstall $a$ ganger så store.

  Eksempel:

  $$\left(4x^3 - 5x^2 + 2x - 7\right)' = 4 \cdot 3x^2 - 5 \cdot 2x + 2 - 0 = 12x^2 - 10x + 2$$

  Vanlig feil: å derivere et produkt som $x^2 \cdot x^3$ faktor for faktor, til $2x \cdot 3x^2$. Regelen gjelder bare for summer og konstante faktorer. Skriv om til $x^5$ først, og deriver til $5x^4$.
- **Tangenten i $(a, f(a))$**: $$y - f(a) = f'(a)(x - a)$$

  En rett linje er bestemt av ett punkt og stigningstallet. Tangenten går gjennom $(a, f(a))$ og har stigningstallet $f'(a)$. Ettpunktsformelen for en linje gir da tangentlikningen.

  Fremgangsmåte:

  1. Regn ut $f(a)$.
  2. Deriver, og regn ut $f'(a)$.
  3. Sett inn i formelen, og løs for $y$.

  Eksempel: $f(x) = x^2 - 3x$ i $x = 4$. Her er $f(4) = 16 - 12 = 4$, $f'(x) = 2x - 3$ og $f'(4) = 5$:

  $$y - 4 = 5(x - 4) \;\Leftrightarrow\; y = 5x - 16$$

  Kontroll: $5 \cdot 4 - 16 = 4$, så tangenten går gjennom punktet.

  Vanlig feil: å sette inn uttrykket $f'(x)$ i stedet for tallet $f'(a)$. Tangenten er en rett linje, så stigningstallet skal være et tall.

## Nøkkelpunkter
- Den deriverte av en konstant er 0.

  Grafen til en konstant funksjon $f(x) = c$ er en vannrett linje. Den stiger ikke og synker ikke noe sted, så stigningstallet er 0 overalt. Definisjonen gir det samme, fordi $\frac{c - c}{h} = 0$ for alle $h$.

  Det samme gjelder et konstantledd i et større uttrykk. Det forsvinner når du deriverer.

  Eksempel: $f(x) = 3x^2 + 7$ og $g(x) = 3x^2 - 100$ har samme deriverte, $6x$. Grafene er like, bare forskjøvet loddrett, så de har samme stigning for hver $x$.

  Vanlig feil: å derivere tall som $\pi$ eller $5^2$ som om de var variabler. De er konstanter, så $(\pi)' = 0$ og $(5^2)' = 0$.
- Tangentlikningen trenger to ting: punktet $(a, f(a))$ og stigningstallet $f'(a)$.

  En rett linje er bestemt når du kjenner ett punkt på den og stigningstallet. For tangenten får du punktet fra $f$ og stigningstallet fra $f'$. Tallene kommer fra ulike funksjoner, men de skal regnes ut for den samme $x$-verdien.

  Fremgangsmåte: Skriv opp $a$, $f(a)$ og $f'(a)$ hver for seg før du setter inn i $y - f(a) = f'(a)(x - a)$.

  Eksempel: $f(x) = x^3$ i $x = -1$. Punktet er $(-1, f(-1)) = (-1, -1)$, og stigningstallet er $f'(-1) = 3 \cdot (-1)^2 = 3$:

  $$y - (-1) = 3(x - (-1)) \;\Leftrightarrow\; y = 3x + 2$$

  Vanlig feil: å bruke $f'(a)$ som $y$-koordinat til punktet. Her er $f'(-1) = 3$ stigningstallet, mens punktet har $y = -1$.
- Når grafen til $f'$ er gitt, leser du av stigningstallet til tangenten direkte på $f'$-grafen. Punktet må du hente fra $f$.

  Grafen til $f'$ viser stigningstallet til $f$ for hver $x$. Verdien du leser av på $f'$-grafen i $x = a$, er altså $f'(a)$, stigningstallet til tangenten. Men $f'$-grafen sier ingenting om hvor høyt grafen til $f$ ligger. Punktet $(a, f(a))$ må du derfor hente fra opplysningene om $f$.

  Fremgangsmåte:

  1. Les av $f'(a)$ på $f'$-grafen, eller finn uttrykket for $f'$.
  2. Hent $f(a)$ fra opplysningene om $f$, for eksempel et oppgitt punkt.
  3. Sett inn i tangentformelen.

  Eksempel: Grafen til $f'$ er linjen $f'(x) = -x + 4$, og $P(1, 2)$ ligger på grafen til $f$. Da er $f'(1) = 3$, og tangenten i $P$ er

  $$y - 2 = 3(x - 1) \;\Leftrightarrow\; y = 3x - 1$$

  Vanlig feil: å lese av $f'(1) = 3$ og tro at punktet på grafen til $f$ er $(1, 3)$.
- Definisjonen må brukes når oppgaven sier «bruk definisjonen». Ellers holder derivasjonsreglene.

  Derivasjonsreglene er bevist med definisjonen. Når oppgaven ber deg bruke definisjonen, vil den se at du forstår hvor reglene kommer fra. Da får du ikke poeng for potensregelen, selv om svaret blir riktig. Uten den formuleringen er reglene raskere og helt i orden.

  Fremgangsmåte med definisjonen: Skriv grenseverdien, regn ut $f(x + h) - f(x)$, del på $h$ og la $h$ gå mot 0. Skriv $\lim_{h \to 0}$ foran helt til du faktisk lar $h$ gå mot 0.

  Eksempel: «Bruk definisjonen til å finne $f'(x)$ når $f(x) = x^2 + 4$.»

  $$f'(x) = \lim_{h \to 0} \frac{(x + h)^2 + 4 - x^2 - 4}{h} = \lim_{h \to 0} \frac{2xh + h^2}{h} = \lim_{h \to 0} (2x + h) = 2x$$

  Med reglene ser du at svaret stemmer: $(x^2 + 4)' = 2x$.

  Vanlig feil: å derivere med reglene og skrive grenseverdien etterpå. Utregningen må faktisk gå via definisjonen.
- I praktiske oppgaver har $f'(a)$ enheten «enhet for $y$ per enhet for $x$».

  $f'(a)$ er en grenseverdi av brøker $\frac{\Delta y}{\Delta x}$. Den har derfor samme enhet som gjennomsnittlig vekstfart: enheten til $y$ per enhet til $x$. Måler $f$ meter og $x$ sekunder, måles $f'$ i meter per sekund, altså fart.

  Bruk enheten i tolkningen, og si at verdien gjelder akkurat for $x = a$.

  Eksempel: En ball har høyden $h(t) = 20t - 5t^2$ meter etter $t$ sekunder. Da er $h'(t) = 20 - 10t$ og $h'(1) = 10$. Tolkning: «Etter 1 sekund stiger ballen med en fart på 10 meter per sekund.» Etter 3 sekunder er $h'(3) = -10$, så da faller ballen med 10 meter per sekund.

  Vanlig feil: å tolke $f'(a)$ som verdien av $f$. $h'(1) = 10$ betyr ikke at ballen er 10 meter høy. Den er $h(1) = 15$ meter høy.

## Eksamensoppgaver
### eksamen-2: Tangent ut fra grafen til den deriverte
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 2
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING
- regel: tangenten-i-a-f-a

#### a)
Grafen til den deriverte $f'$ av en funksjon $f$ er en rett linje gjennom $(0, -1)$ og $(1, 1)$. Punktet $P(2, 3)$ ligger på grafen til $f$. Bestem likningen for tangenten til grafen til $f$ i $P$, og argumenter for at svaret er riktig.

##### Hint
Finn uttrykket for $f'(x)$ fra de to punktene. Stigningstallet til tangenten i $P$ er $f'(2)$.

##### Løsning
Linjen har stigningstall $\frac{1 - (-1)}{1 - 0} = 2$ og konstantledd $-1$, så $f'(x) = 2x - 1$. Da er $f'(2) = 3$.
$$y - 3 = 3(x - 2) \quad\Rightarrow\quad y = 3x - 3$$
Tangenten går gjennom $P$ fordi $3 \cdot 2 - 3 = 3$, og den har samme stigningstall som grafen til $f$ i $P$.

##### Svar
uttrykk: 3x - 3

## Øvingsoppgaver
### oving-2: Derivasjon med definisjonen
- nivå: middels
- regel: definisjonen-av-den-deriverte

#### a)
Bruk definisjonen av den deriverte til å finne $f'(x)$ når $f(x) = x^2 - 3x$.

##### Hint
Regn ut $f(x + h) - f(x)$, forkort med $h$ og la $h$ gå mot 0.

##### Løsning
$$f(x + h) - f(x) = (x + h)^2 - 3(x + h) - x^2 + 3x = 2xh + h^2 - 3h$$
$$f'(x) = \lim_{h \to 0} \frac{2xh + h^2 - 3h}{h} = \lim_{h \to 0} (2x + h - 3) = 2x - 3$$

##### Svar
uttrykk: 2x - 3

### oving-3: Likningen for en tangent
- nivå: middels
- regel: tangenten-i-a-f-a, potensregelen

#### a)
Finn likningen for tangenten til grafen til $f(x) = x^3 - 2x$ i punktet der $x = 1$.

##### Hint
Regn ut $f(1)$ og $f'(1)$.

##### Løsning
$$f(1) = 1 - 2 = -1, \qquad f'(x) = 3x^2 - 2, \qquad f'(1) = 1$$
$$y - (-1) = 1 \cdot (x - 1) \quad\Rightarrow\quad y = x - 2$$

##### Svar
uttrykk: x - 2

## Flervalg
### flervalg-1
- regel: definisjonen-av-den-deriverte

$f(x) = 3x^2$. Hva er $f(x + h) - f(x)$, forenklet?

- [x] $6xh + 3h^2$
  Riktig. $3(x + h)^2 - 3x^2 = 3x^2 + 6xh + 3h^2 - 3x^2 = 6xh + 3h^2$.
- [ ] $3h^2$
  Du har regnet $(x + h)^2 = x^2 + h^2$. Kvadratsetningen gir $(x + h)^2 = x^2 + 2xh + h^2$.
- [ ] $6xh + h^2$
  Du har ikke ganget 3 inn i alle leddene. $3(x^2 + 2xh + h^2) = 3x^2 + 6xh + 3h^2$.
- [ ] $3x^2 + 6xh + 3h^2$
  Det er bare $f(x + h)$. Trekk fra $f(x) = 3x^2$, så forsvinner leddet uten $h$.

### flervalg-2
- regel: definisjonen-av-den-deriverte

Hva er $\lim_{h \to 0} \frac{2xh + h^2 + 5h}{h}$?

- [x] $2x + 5$
  Riktig. Forkort med $h$ først: $\frac{2xh + h^2 + 5h}{h} = 2x + h + 5$. Når $h$ går mot 0, får du $2x + 5$.
- [ ] Grenseverdien finnes ikke, fordi vi får $\frac{0}{0}$.
  Du har satt $h = 0$ før du forkortet. Forkort med $h$ først, så forsvinner problemet.
- [ ] $2x + h + 5$
  Du har forkortet riktig, men ikke latt $h$ gå mot 0. Leddet $h$ forsvinner i grenseverdien.
- [ ] $2x$
  Du har mistet leddet $\frac{5h}{h} = 5$. Alle tre leddene i telleren skal deles på $h$.

### flervalg-3
- regel: potensregelen

Hva er den deriverte av $f(x) = x^5$?

- [x] $f'(x) = 5x^4$
  Riktig. Flytt eksponenten ned foran, og trekk 1 fra den: $(x^5)' = 5x^{5 - 1} = 5x^4$.
- [ ] $f'(x) = x^4$
  Du har trukket 1 fra eksponenten, men glemt å flytte 5 ned foran.
- [ ] $f'(x) = 5x^5$
  Du har flyttet 5 ned foran, men glemt å trekke 1 fra eksponenten.
- [ ] $f'(x) = 5x^6$
  Du har lagt til 1 i eksponenten. Ved derivasjon trekker du 1 fra: $5x^4$.

### flervalg-4
- regel: konstant-og-sum, potensregelen

Hva er den deriverte av $f(x) = 2x^3 - 4x^2 + x - 9$?

- [x] $f'(x) = 6x^2 - 8x + 1$
  Riktig. Deriver ledd for ledd: $2 \cdot 3x^2 - 4 \cdot 2x + 1 - 0 = 6x^2 - 8x + 1$.
- [ ] $f'(x) = 6x^2 - 8x - 8$
  Du har latt konstantleddet $-9$ bli stående. Den deriverte av en konstant er 0.
- [ ] $f'(x) = 6x^2 - 8x$
  Du har derivert $x$ til 0. Men $x = x^1$, så $(x)' = 1 \cdot x^0 = 1$.
- [ ] $f'(x) = 6x^3 - 8x^2 + 1$
  Du har ganget med eksponenten, men glemt å trekke 1 fra den. $(2x^3)' = 6x^2$.

### flervalg-5
- regel: konstant-og-sum, potensregelen

Hva er den deriverte av $f(x) = x^2 \cdot x^4$?

- [x] $f'(x) = 6x^5$
  Riktig. Skriv om først: $x^2 \cdot x^4 = x^6$, så $f'(x) = 6x^5$.
- [ ] $f'(x) = 8x^4$
  Du har derivert faktor for faktor: $2x \cdot 4x^3$. Det går bare for summer, ikke for produkter. Skriv om til $x^6$ først.
- [ ] $f'(x) = 8x^7$
  Du har ganget eksponentene: $x^2 \cdot x^4 = x^8$. Ved ganging legger du dem sammen: $x^{2 + 4} = x^6$.
- [ ] $f'(x) = 2x + 4x^3$
  Du har derivert produktet som om det var en sum. $x^2 \cdot x^4 = x^6$, og $(x^6)' = 6x^5$.

### flervalg-6
- regel: tangenten-i-a-f-a

Hva er likningen for tangenten til grafen til $f(x) = x^2 + 1$ i punktet der $x = 2$?

- [x] $y = 4x - 3$
  Riktig. $f(2) = 5$, $f'(x) = 2x$ og $f'(2) = 4$. Det gir $y - 5 = 4(x - 2)$, altså $y = 4x - 3$.
- [ ] $y = 2x^2 - 4x + 5$
  Du har satt inn uttrykket $f'(x) = 2x$ i stedet for tallet $f'(2) = 4$: $y - 5 = 2x(x - 2)$. En tangent er en rett linje.
- [ ] $y = 5x - 6$
  Du har byttet om $f(2)$ og $f'(2)$. Punktet er $(2, f(2)) = (2, 5)$, og stigningstallet er $f'(2) = 4$.
- [ ] $y = 4x + 5$
  Du har brukt $f(2) = 5$ som konstantledd. Linjen skal gå gjennom $(2, 5)$, og $4 \cdot 2 + 5 = 13 \neq 5$. Bruk $y - 5 = 4(x - 2)$.

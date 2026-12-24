---
tittel: Lineære funksjoner
rekkefølge: 2
---
En lineær funksjon har en graf som er en rett linje. Stigningstallet forteller hvor bratt linjen er, og konstantleddet forteller hvor den skjærer $y$-aksen.

## Regler
- **Lineær funksjon**: $$f(x) = ax + b$$

  En lineær funksjon har formen $f(x) = ax + b$. Tallet $a$ er stigningstallet, og tallet $b$ er konstantleddet. Grafen er alltid en rett linje.

  Hvorfor en rett linje? Hver gang $x$ øker med $1$, legger du til den samme mengden $a$. Funksjonen vokser like mye i hvert steg. Da får grafen samme helning hele veien.

  Eksempel: $f(x) = 3x + 1$ har $a = 3$ og $b = 1$. Tabellen viser at verdien øker med $3$ for hvert steg:

  $$\begin{array}{c|cccc} x & 0 & 1 & 2 & 3 \\ \hline f(x) & 1 & 4 & 7 & 10 \end{array}$$

  Sammenlign med $x^2$, som gir $0, 1, 4, 9$. Der øker verdien med $1$, $3$ og $5$. Økningen er ikke lik, så grafen er ikke en rett linje.

  Vanlig feil: å lese feil tall når leddene står i en annen rekkefølge. I $h(t) = 24 - 1{,}5t$ er $a = -1{,}5$ og $b = 24$. Stigningstallet er tallet som står sammen med variabelen.
- **Stigningstall** (endring i $y$ når $x$ øker med 1): $$a = \frac{\Delta y}{\Delta x} = \frac{y_2 - y_1}{x_2 - x_1}$$

  Stigningstallet $a$ sier hvor mye $y$ endrer seg når $x$ øker med $1$. Tegnet $\Delta$ betyr «endring». $\Delta y$ er hvor mye $y$ endrer seg, og $\Delta x$ er hvor mye $x$ endrer seg. Deler du de to, får du endringen per steg i $x$.

  Bruk formelen når du kjenner to punkter $(x_1, y_1)$ og $(x_2, y_2)$ på linjen. Trekk fra i samme rekkefølge over og under brøkstreken.

  Eksempel: Linjen går gjennom $(2, 5)$ og $(6, 13)$.

  $$a = \frac{13 - 5}{6 - 2} = \frac{8}{4} = 2$$

  $x$ øker med $4$, og $y$ øker med $8$. Det er $2$ per steg.

  Stearinlyset er $24$ cm ved start og $15$ cm etter $6$ timer. Da er $a = \frac{15 - 24}{6 - 0} = \frac{-9}{6} = -1{,}5$. Lyset blir $1{,}5$ cm kortere hver time.

  Vanlig feil: å bytte rekkefølge bare på den ene linjen, for eksempel $\frac{13 - 5}{2 - 6}$. Da får du feil fortegn. En annen feil er å sette $x$-ene over brøkstreken.
- **Konstantledd** (skjæringen med $y$-aksen): $$f(0) = b$$

  Konstantleddet $b$ er verdien til funksjonen når $x = 0$. Setter du inn $x = 0$, blir $a \cdot 0 = 0$, og bare $b$ er igjen. På grafen er $x = 0$ akkurat $y$-aksen. Derfor skjærer linjen $y$-aksen i punktet $(0, b)$.

  I praktiske oppgaver er $b$ ofte startverdien. Det er verdien før noe har skjedd.

  Eksempel: $f(x) = -2x + 4$. Her er

  $$f(0) = -2 \cdot 0 + 4 = 4$$

  Linjen skjærer $y$-aksen i $(0, 4)$. For stearinlyset $h(t) = 24 - 1{,}5t$ er $h(0) = 24$. Lyset er $24$ cm høyt når det tennes.

  Vanlig feil: å tro at $b$ er der linjen skjærer $x$-aksen. $f(x) = -2x + 4$ skjærer $x$-aksen i $x = 2$, ikke i $x = 4$.

## Nøkkelpunkter
- To punkter holder for å tegne en rett linje. Bruk gjerne et tredje punkt som kontroll.

  Gjennom to punkter går det nøyaktig én rett linje. Tenk på en linjal som du legger inntil to prikker. Derfor holder det å regne ut to punkter for en lineær funksjon. Et tredje punkt er en kontroll. Ligger det på linjen, har du trolig regnet riktig. Ligger det utenfor, er det en regnefeil et sted.

  Gjør det slik. Velg to $x$-verdier som ligger et stykke fra hverandre, så linjen blir nøyaktig. Velg verdier som gir hele tall. Regn ut et tredje punkt mellom dem.

  Eksempel: $f(x) = \frac{1}{2}x - 1$. Velg $x = 0$ og $x = 4$, fordi de gir hele tall:

  $$f(0) = -1 \qquad f(4) = \frac{1}{2} \cdot 4 - 1 = 1$$

  Tegn linjen gjennom $(0, -1)$ og $(4, 1)$. Kontroll: $f(2) = 0$, og punktet $(2, 0)$ ligger på linjen.

  Vanlig feil: å velge to punkter som ligger helt inntil hverandre. Da blir en liten unøyaktighet i tegningen til en stor feil lenger ut.
- $a$ forteller hvor mye $y$ endrer seg når $x$ øker med 1. Negativ $a$ gir en synkende graf.

  Tenk deg at du går langs grafen fra venstre mot høyre. For hvert steg på $1$ mot høyre går du $a$ opp. Er $a$ positiv, stiger grafen. Er $a$ negativ, går du ned, og grafen synker. Er $a = 0$, er grafen vannrett. Jo større tallverdien av $a$ er, desto brattere er linjen.

  Eksempel: Stearinlyset har $h(t) = 24 - 1{,}5t$. Stigningstallet er $-1{,}5$, så høyden minker med $1{,}5$ cm hver time:

  $$h(0) = 24 \qquad h(1) = 22{,}5 \qquad h(2) = 21$$

  Sammenlign $f(x) = 3x$ og $g(x) = \frac{1}{2}x$. Begge stiger, men $f$ stiger seks ganger så bratt.

  Vanlig feil: å tro at negativ $a$ betyr at grafen ligger under $x$-aksen. Grafen til $h$ synker, men den ligger over $x$-aksen helt til $t = 16$. Stigningstallet sier noe om retningen, ikke om hvor grafen ligger.
- I praktiske situasjoner er $b$ ofte en startverdi (fastpris, starthøyde) og $a$ en pris eller fart per enhet.

  I praktiske oppgaver har $a$ og $b$ en betydning. $b$ er det som er der fra start, når $x = 0$. Det kan være en fastpris, en starthøyde eller et beløp du allerede har. $a$ er det som kommer til eller forsvinner for hver enhet, for eksempel pris per kilometer eller fart per time.

  Gjør det i tre steg. Finn verdien ved start. Den blir $b$. Finn endringen per enhet. Den blir $a$. Gi $a$ minus som fortegn hvis noe minker.

  Eksempel: Et basseng har $200$ liter vann og fylles med $30$ liter per minutt. Startverdien er $200$, og endringen er $30$ per minutt:

  $$V(t) = 30t + 200$$

  Etter $10$ minutter er det $30 \cdot 10 + 200 = 500$ liter i bassenget.

  For taxien $P = 65 + 18x$ er $b = 65$ kr i startpris og $a = 18$ kr per km.

  Vanlig feil: å bytte om tallene og skrive $V(t) = 200t + 30$. Spør deg selv: hva har jeg fra start, og hva skjer per minutt?
- Se figuren [Lineær funksjon](kb:8-trinn/funksjoner/figur/lineaer-funksjon) for hvordan $a$ og $b$ endrer grafen og tabellen.

  Figuren viser grafen og en tabell for $f(x) = ax + b$. Du endrer $a$ og $b$ med to glidebrytere. $a$ går fra $-3$ til $3$, og $b$ går fra $-5$ til $5$. Den gule trekanten går ett steg til høyre og $a$ opp eller ned. Den viser hva stigningstallet betyr. Det gule punktet på $y$-aksen viser konstantleddet $b$.

  Prøv dette. Endre bare $b$. Linjen flytter seg opp eller ned, men helningen er den samme. Endre bare $a$. Linjen dreier rundt punktet $(0, b)$. Sett $a = 0$, så blir linjen vannrett. Sett $a$ negativ, så synker linjen.

  Se også på tabellen. Verdiene øker med $a$ fra kolonne til kolonne.

  Eksempel: Figuren starter med $f(x) = 2x + 1$. For $x = -2, -1, 0, 1, 2, 3$ gir tabellen $-3, -1, 1, 3, 5, 7$. Sett $b = -2$. Da blir alle verdiene $3$ lavere: $-6, -4, -2, 0, 2, 4$. Linjen har flyttet seg $3$ ned, men er like bratt.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Linjen gjennom to punkter
- nivå: middels
- regel: stigningstall, konstantledd

#### a)
En rett linje går gjennom punktene $(1, 4)$ og $(3, 10)$. Finn stigningstallet og et uttrykk for funksjonen.

##### Hint
Regn ut $a$ med formelen for stigningstall. Finn så $b$ ved å sette inn ett av punktene.

##### Løsning
$$a = \frac{10 - 4}{3 - 1} = \frac{6}{2} = 3$$
Punktet $(1, 4)$ gir $4 = 3 \cdot 1 + b$, altså $b = 1$.
$$f(x) = 3x + 1$$
Kontroll: $f(3) = 10$.

##### Svar
[stigningstall] tall: 3
[f(x)] uttrykk: 3x + 1

### oving-4: Stearinlyset
- nivå: vanskelig
- regel: lineaer-funksjon, konstantledd

#### a)
Et stearinlys er 24 cm høyt og brenner ned 1,5 cm per time. Skriv et uttrykk for høyden $h(t)$ etter $t$ timer.

##### Hint
Starthøyden er konstantleddet. Høyden minker, så stigningstallet er negativt.

##### Løsning
$$h(t) = 24 - 1{,}5t$$

##### Svar
uttrykk: 24 - 1,5t

#### b)
Hvor høyt er lyset etter 6 timer, og når har det brent helt ned?

##### Hint
Regn ut $h(6)$. Løs så $h(t) = 0$.

##### Løsning
$$h(6) = 24 - 1{,}5 \cdot 6 = 24 - 9 = 15$$
Etter 6 timer er lyset 15 cm høyt.
$$24 - 1{,}5t = 0 \;\Rightarrow\; t = \frac{24}{1{,}5} = 16$$
Lyset har brent ned etter 16 timer.

##### Svar
[høyde etter 6 timer (cm)] tall: 15
[brent ned etter (timer)] tall: 16

#### c)
For hvilke verdier av $t$ gir funksjonen mening? Forklar.

##### Hint
Kan tiden være negativ? Kan høyden være negativ?

##### Løsning
Modellen gjelder fra lyset tennes til det har brent ned, altså for $0 \leq t \leq 16$. Utenfor dette området gir $h(t)$ en negativ høyde eller en tid før lyset ble tent.

## Flervalg
### flervalg-1
- regel: lineaer-funksjon

Hva er stigningstallet $a$ og konstantleddet $b$ i $g(x) = 10 - 2x$?

- [x] $a = -2$ og $b = 10$
  Riktig. Stigningstallet er tallet som står sammen med $x$, med fortegnet: $-2$. Tallet som står alene, er $b = 10$.
- [ ] $a = 10$ og $b = -2$
  Du har lest tallene i den rekkefølgen de står. Stigningstallet er tallet sammen med $x$, uansett hvor det står.
- [ ] $a = 2$ og $b = 10$
  Du har mistet fortegnet. Det står $-2x$, så $a = -2$. Grafen synker.
- [ ] $a = 10$ og $b = 2$
  Du har byttet om tallene og mistet fortegnet. Tallet sammen med $x$ er $-2$, og konstantleddet er $10$.

### flervalg-2
- regel: lineaer-funksjon

Hvilken funksjon har en graf som er en rett linje?

- [x] $f(x) = 3x + 1$
  Riktig. Den har formen $ax + b$. Verdien øker med $3$ for hvert steg, så grafen er en rett linje.
- [ ] $f(x) = x^2$
  $x^2$ gir $0, 1, 4, 9$. Økningen $1, 3, 5$ er ikke lik, så grafen krummer.
- [ ] $f(x) = 2^x$
  $2^x$ gir $1, 2, 4, 8$. Verdien dobles, og økningen blir større og større. Grafen krummer oppover.
- [ ] $f(x) = \frac{6}{x}$
  $\frac{6}{x}$ gir $6, 3, 2$ for $x = 1, 2, 3$. Endringen er ikke lik, så grafen er ikke en rett linje.

### flervalg-3
- regel: stigningstall

En rett linje går gjennom $(1, 3)$ og $(4, 12)$. Hva er stigningstallet?

- [x] $3$
  Riktig. $a = \frac{12 - 3}{4 - 1} = \frac{9}{3} = 3$.
- [ ] $-3$
  Du har byttet rekkefølge bare under brøkstreken: $\frac{12 - 3}{1 - 4}$. Trekk fra i samme rekkefølge over og under.
- [ ] $\frac{1}{3}$
  Du har satt $x$-ene over brøkstreken. Stigningstallet er endring i $y$ delt på endring i $x$.
- [ ] $9$
  Du har glemt å dele på endringen i $x$. $y$ øker med $9$ mens $x$ øker med $3$, altså $3$ per steg.

### flervalg-4
- regel: stigningstall

Et stearinlys er $30$ cm høyt. Etter $4$ timer er det $22$ cm. Hva er stigningstallet, i cm per time?

- [x] $-2$
  Riktig. $a = \frac{22 - 30}{4 - 0} = \frac{-8}{4} = -2$. Lyset blir $2$ cm kortere hver time.
- [ ] $2$
  Du har mistet fortegnet. Lyset blir kortere, så stigningstallet er negativt.
- [ ] $-8$
  Du har glemt å dele på antall timer. $-8$ cm er endringen på $4$ timer.
- [ ] $5{,}5$
  Du har delt $22$ på $4$. Stigningstallet er endringen i høyde delt på endringen i tid: $\frac{22 - 30}{4}$.

### flervalg-5
- regel: konstantledd

$f(x) = 4x - 8$. I hvilket punkt skjærer grafen $y$-aksen?

- [x] $(0, -8)$
  Riktig. $f(0) = 4 \cdot 0 - 8 = -8$. Konstantleddet gir skjæringen med $y$-aksen.
- [ ] $(2, 0)$
  Der skjærer grafen $x$-aksen, fordi $f(2) = 0$. Konstantleddet gir skjæringen med $y$-aksen.
- [ ] $(0, 4)$
  $4$ er stigningstallet. Skjæringen med $y$-aksen er $(0, b) = (0, -8)$.
- [ ] $(-8, 0)$
  Du har byttet om koordinatene. På $y$-aksen er $x = 0$, så punktet er $(0, -8)$.

### flervalg-6
- regel: konstantledd, lineaer-funksjon

Et basseng har $150$ liter vann og fylles med $25$ liter per minutt. Hvilket uttrykk gir antall liter etter $t$ minutter?

- [x] $V(t) = 25t + 150$
  Riktig. Startverdien $150$ er konstantleddet, og $25$ liter per minutt er stigningstallet.
- [ ] $V(t) = 150t + 25$
  Du har byttet om tallene. Spør deg selv: hva har jeg fra start, og hva skjer per minutt?
- [ ] $V(t) = 175t$
  Du har lagt sammen tallene. Da kommer startvannet til hvert minutt. Det skal bare telles én gang.
- [ ] $V(t) = 150 - 25t$
  Du har gitt stigningstallet minus. Bassenget fylles, så mengden øker, og $a$ er positiv.

### flervalg-7
- regel: stigningstall

$f(x) = -3x + 12$. Hvor mye endrer $f(x)$ seg når $x$ øker fra $1$ til $2$?

- [x] $-3$
  Riktig. $f(1) = 9$ og $f(2) = 6$, så $f(x)$ minker med $3$. Det er stigningstallet $a = -3$.
- [ ] $3$
  Du har mistet fortegnet. $f(x)$ går fra $9$ til $6$, så endringen er $-3$.
- [ ] $6$
  $6$ er $f(2)$, ikke endringen. Endringen er $f(2) - f(1) = 6 - 9 = -3$.
- [ ] $12$
  $12$ er konstantleddet. Endringen når $x$ øker med $1$, er stigningstallet $-3$.

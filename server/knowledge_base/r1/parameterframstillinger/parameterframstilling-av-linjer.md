---
tittel: Parameterframstilling av linjer
rekkefølge: 1
---
En linje er bestemt av et punkt og en retningsvektor. Hver verdi av parameteren $t$ gir ett punkt på linja.

## Regler
- **Parameterframstilling** (punkt $(x_0, y_0)$, retningsvektor $[a, b]$): $$\ell: \begin{cases} x = x_0 + at \\ y = y_0 + bt \end{cases}$$

  Start i punktet $(x_0, y_0)$ og gå $t$ ganger retningsvektoren $[a, b]$. Hver verdi av $t$ gir ett punkt på linja. $t = 0$ gir startpunktet, og negative $t$ går motsatt vei. Retningsvektoren finner du ofte som vektoren mellom to punkter på linja.

  Eksempel: Linja gjennom $A(2, 1)$ og $B(5, 3)$ har retningsvektor $\overrightarrow{AB} = [3, 2]$:

  $$\ell: \begin{cases} x = 2 + 3t \\ y = 1 + 2t \end{cases}$$

  $t = 1$ gir $B$, og $t = -1$ gir $(-1, -1)$. Framstillingen er ikke entydig. Et annet punkt eller en parallell vektor, som $[6, 4]$, gir samme linje.

  Vanlig feil: å bruke koordinatene til et punkt som retningsvektor, for eksempel $[5, 3]$ i stedet for $\overrightarrow{AB}$.
- **Vektorform**: $$\overrightarrow{OP} = \overrightarrow{OP_0} + t\,\vec{r}$$

  Dette er parameterframstillingen skrevet med vektorer. $\overrightarrow{OP}$ er posisjonsvektoren til et vilkårlig punkt $P$ på linja, og koordinatene til den er koordinatene til $P$. $\overrightarrow{OP_0}$ peker til det faste punktet, og $t\,\vec{r}$ er hvor langt du går langs linja. Skriver du ut koordinatene, får du de to likningene for $x$ og $y$.

  Eksempel: $P_0 = (2, 1)$ og $\vec{r} = [3, 2]$ gir

  $$\overrightarrow{OP} = [2, 1] + t\,[3, 2] = [2 + 3t,\; 1 + 2t]$$

  Formen er nyttig når du skal regne med et generelt punkt på linja, for eksempel for å finne avstander.

  Vanlig feil: å glemme $\overrightarrow{OP_0}$. Da går linja gjennom origo.
- **Nærmeste punkt** $P$ på linja til et punkt $Q$: $$\overrightarrow{PQ} \cdot \vec{r} = 0$$

  Den korteste veien fra $Q$ til linja står vinkelrett på linja. To vektorer står vinkelrett på hverandre når skalarproduktet er 0. Skriv derfor $P$ som et generelt punkt på linja, uttrykt med $t$, og krev at $\overrightarrow{PQ} \cdot \vec{r} = 0$. Det gir en likning for $t$.

  Eksempel: $\ell$: $x = 1 + 2t$, $y = t$ og $Q = (3, 6)$. Da er $P = (1 + 2t, t)$ og $\overrightarrow{PQ} = [2 - 2t,\; 6 - t]$:

  $$[2 - 2t,\; 6 - t] \cdot [2, 1] = 10 - 5t = 0 \quad\Rightarrow\quad t = 2$$

  Det nærmeste punktet er $P = (5, 2)$, og $\overrightarrow{PQ} = [-2, 4]$.

  Vanlig feil: å bruke et fast punkt på linja i stedet for et generelt punkt med $t$.
- **Stigningstall** ($a \neq 0$): $$\text{linja har stigningstall } \frac{b}{a}$$

  Når du går $a$ enheter i $x$-retning, går du samtidig $b$ enheter i $y$-retning. Stigningstallet er endring i $y$ delt på endring i $x$, altså $\frac{b}{a}$. Er $a = 0$, er linja loddrett og har ikke noe stigningstall. Omvendt har linja $y = mx + c$ retningsvektoren $[1, m]$.

  Eksempel: Retningsvektoren $[3, -1]$ gir stigningstall $-\frac{1}{3}$. Går linja gjennom $(1, 2)$, er likningen

  $$y = -\frac{1}{3}(x - 1) + 2$$

  Linja $y = 2x - 3$ har retningsvektor $[1, 2]$.

  Vanlig feil: å regne ut $\frac{a}{b}$ i stedet for $\frac{b}{a}$.

## Nøkkelpunkter
- Skjæringspunkt mellom to linjer: bruk ulike parametere, for eksempel $t$ og $s$, og løs likningssettet.

  Skjæringspunktet ligger på begge linjene, men det hører som regel til ulike parameterverdier på de to linjene. Derfor må parameterne ha ulike navn. Sett $x$-uttrykkene like og $y$-uttrykkene like. Da får du to likninger med to ukjente.

  Eksempel:

  $$\ell: \begin{cases} x = 1 + 2t \\ y = 2 + 2t \end{cases} \qquad m: \begin{cases} x = 7 - 2s \\ y = 2 + s \end{cases}$$

  $y$-likningen $2 + 2t = 2 + s$ gir $s = 2t$. Innsatt i $x$-likningen: $1 + 2t = 7 - 4t$, så $t = 1$ og $s = 2$. Skjæringspunktet er $(3, 4)$.

  Vanlig feil: å bruke $t$ i begge. Her gir $x$-likningen da $t = \frac{3}{2}$ og $y$-likningen $t = 0$, og du tror feilaktig at linjene ikke skjærer hverandre.
- Et punkt ligger på linja bare når samme $t$ passer i begge likningene.

  Et punkt på linja hører til én bestemt verdi av $t$. Den verdien må gi riktig $x$ og riktig $y$ samtidig.

  Slik gjør du det: løs $x$-likningen for $t$. Sett denne $t$ inn i $y$-likningen, og sjekk om du får riktig $y$.

  Eksempel: $\ell$: $x = 2 + 3t$, $y = 1 + 2t$. Ligger $(8, 5)$ på linja? $2 + 3t = 8$ gir $t = 2$, og da er $y = 1 + 4 = 5$. Ja. For $(8, 6)$ gir den samme $t = 2$ fortsatt $y = 5 \neq 6$. Punktet ligger ikke på linja.

  Vanlig feil: å finne en $t$ fra hver likning uten å sammenligne dem.
- Avstanden fra et punkt til en linje er lengden av $\overrightarrow{PQ}$ når $\overrightarrow{PQ}$ står vinkelrett på linja.

  Med «avstand» menes den korteste avstanden. Går du fra $Q$ til et annet punkt på linja enn $P$, blir veien hypotenusen i en rettvinklet trekant. Den er alltid lengre enn kateten $PQ$.

  Slik gjør du det: skriv et generelt punkt $P$ med $t$, finn $\overrightarrow{PQ}$, løs $\overrightarrow{PQ} \cdot \vec{r} = 0$, og regn ut $\left|\overrightarrow{PQ}\right|$.

  Eksempel: $\ell$: $x = 1 + t$, $y = 1 - t$ og $Q = (4, 4)$. Da er $\overrightarrow{PQ} = [3 - t,\; 3 + t]$, og

  $$[3 - t,\; 3 + t] \cdot [1, -1] = -2t = 0 \quad\Rightarrow\quad t = 0$$

  Det gir $\overrightarrow{PQ} = [3, 3]$ og avstanden $\sqrt{9 + 9} = 3\sqrt{2}$.

  Vanlig feil: å regne avstanden til startpunktet på linja i stedet for til det nærmeste punktet.
- Minste avstand fra en graf til en linje: tangenten i det nærmeste punktet er parallell med linja.

  Tenk deg at du flytter en linje parallelt med $\ell$ inn mot grafen. Det første punktet den treffer, er det nærmeste punktet. Der berører den grafen, så den er en tangent. Altså må $f'(x)$ være lik stigningstallet til $\ell$. Dette gjelder når grafen og linja ikke skjærer hverandre.

  Slik gjør du det: løs $f'(x) = $ stigningstallet til linja, finn punktet på grafen, og regn ut avstanden fra punktet til linja.

  Eksempel: $f(x) = x^2$ og linja $y = 2x - 3$, med retningsvektor $[1, 2]$. $f'(x) = 2x = 2$ gir punktet $R(1, 1)$. Med $Q = (t,\; -3 + 2t)$ er $\overrightarrow{QR} = [1 - t,\; 4 - 2t]$, og $\overrightarrow{QR} \cdot [1, 2] = 9 - 5t = 0$ gir $t = \frac{9}{5}$:

  $$\left|\left[-\frac{4}{5}, \frac{2}{5}\right]\right| = \frac{\sqrt{20}}{5} = \frac{2\sqrt{5}}{5}$$

  Vanlig feil: å glemme å sjekke at grafen og linja ikke skjærer hverandre. Her har $x^2 = 2x - 3$ ingen løsning, så det stemmer.

## Eksamensoppgaver
### eksamen-1: Avstand fra punkt og graf til en linje
- eksamen: R1 vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V23_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/R1_2023_V%C3%A5r_L%C3%98SNING
- regel: naermeste-punkt, parameterframstilling

#### a)
En linje $\ell$ går gjennom $A(1, -1)$ og $B(3, 3)$. Bestem den eksakte avstanden fra $P(-1, 5)$ til $\ell$.

##### Hint
Bruk retningsvektoren $[1, 2]$ og et generelt punkt $Q = (1 + t,\; -1 + 2t)$ på linja. Krev $\overrightarrow{QP} \perp [1, 2]$.

##### Løsning
$$\overrightarrow{QP} = [-2 - t,\; 6 - 2t]$$
$$\overrightarrow{QP} \cdot [1, 2] = -2 - t + 12 - 4t = 10 - 5t = 0 \quad\Rightarrow\quad t = 2$$
$$\overrightarrow{QP} = [-4, 2] \qquad \left|\overrightarrow{QP}\right| = \sqrt{20} = 2\sqrt{5}$$

##### Svar
uttrykk: 2sqrt(5)

#### b)
Funksjonen $f$ er gitt ved $f(x) = x^2 + 2$. Bestem den eksakte minste avstanden mellom grafen til $f$ og linja $\ell$.

##### Hint
I det nærmeste punktet er tangenten parallell med $\ell$, altså $f'(x) = 2$.

##### Løsning
$$f'(x) = 2x = 2 \quad\Rightarrow\quad x = 1 \qquad f(1) = 3$$
Avstanden fra $R(1, 3)$ til $\ell$: med $Q = (1 + t,\; -1 + 2t)$ er $\overrightarrow{QR} = [-t,\; 4 - 2t]$.
$$-t + 2(4 - 2t) = 8 - 5t = 0 \quad\Rightarrow\quad t = \frac{8}{5}$$
$$\left|\left[-\frac{8}{5}, \frac{4}{5}\right]\right| = \frac{\sqrt{64 + 16}}{5} = \frac{4\sqrt{5}}{5}$$
Grafen og linja skjærer ikke hverandre, fordi $x^2 + 2 = 2x - 3$ ikke har løsning. Den minste avstanden er $\frac{4\sqrt{5}}{5}$.

##### Svar
uttrykk: 4sqrt(5)/5

## Øvingsoppgaver
### oving-1: Ligger punktet på linja?
- nivå: lett
- regel: parameterframstilling

#### a)
En linje går gjennom $(1, 2)$ og har retningsvektor $[3, -1]$. Skriv en parameterframstilling, og avgjør om $(7, 0)$ ligger på linja.

##### Hint
Finn $t$ fra $x$-koordinaten og sjekk om den samme $t$ gir riktig $y$.

##### Løsning
$$\ell: \begin{cases} x = 1 + 3t \\ y = 2 - t \end{cases}$$
$1 + 3t = 7$ gir $t = 2$, og da er $y = 2 - 2 = 0$. Punktet $(7, 0)$ ligger på linja.

### oving-2: Skjæringspunkt mellom to linjer
- nivå: middels
- regel: parameterframstilling

#### a)
Finn skjæringspunktet mellom linjene
$$\ell: \begin{cases} x = 1 + 2t \\ y = 3 - t \end{cases} \qquad m: \begin{cases} x = -2 + s \\ y = 1 + s \end{cases}$$

##### Hint
Sett $x$-ene like og $y$-ene like. Bruk to ulike parametere.

##### Løsning
$$1 + 2t = -2 + s \qquad 3 - t = 1 + s$$
Den andre likningen gir $s = 2 - t$. Innsatt i den første:
$$1 + 2t = -t \quad\Rightarrow\quad t = -\frac{1}{3}$$
$$x = 1 - \frac{2}{3} = \frac{1}{3} \qquad y = 3 + \frac{1}{3} = \frac{10}{3}$$
Skjæringspunktet er $\left(\frac{1}{3}, \frac{10}{3}\right)$.

##### Svar
[x] uttrykk: 1/3
[y] uttrykk: 10/3

## Flervalg
### flervalg-1
- regel: parameterframstilling

Hvilken parameterframstilling gir linja gjennom $A(2, 1)$ og $B(5, 3)$?

- [x] $x = 2 + 3t$, $y = 1 + 2t$
  Riktig. Retningsvektoren er $\overrightarrow{AB} = [3, 2]$, og linja starter i $A(2, 1)$.
- [ ] $x = 2 + 5t$, $y = 1 + 3t$
  Du har brukt koordinatene til $B$ som retningsvektor. Retningsvektoren er $\overrightarrow{AB} = [5 - 2,\; 3 - 1]$.
- [ ] $x = 3 + 2t$, $y = 2 + t$
  Du har byttet om punktet og retningsvektoren. Konstantleddene er punktet $(2, 1)$, og tallene foran $t$ er retningsvektoren $[3, 2]$.
- [ ] $x = 2 + 2t$, $y = 1 + 3t$
  Du har byttet om koordinatene i retningsvektoren. Endringen i $x$ er 3, og endringen i $y$ er 2.

### flervalg-2
- regel: parameterframstilling

Linja $\ell$ er gitt ved $x = 1 + 2t$, $y = 4 - t$. Ligger punktet $(5, 3)$ på $\ell$?

- [x] Nei, fordi $t = 2$ fra $x$-likningen gir $y = 2$, ikke 3.
  Riktig. Samme $t$ må passe i begge likningene. $1 + 2t = 5$ gir $t = 2$, og da er $y = 4 - 2 = 2 \neq 3$.
- [ ] Ja, fordi $x$-likningen gir $t = 2$.
  Du har bare sjekket $x$-likningen. Med $t = 2$ blir $y = 2$, ikke 3.
- [ ] Ja, fordi $y$-likningen gir $t = 1$.
  Du har bare sjekket $y$-likningen. Med $t = 1$ blir $x = 3$, ikke 5.
- [ ] Ja, fordi begge likningene har en løsning for $t$.
  Begge likningene har en løsning, men ikke den samme. $x$ gir $t = 2$ og $y$ gir $t = 1$, så punktet ligger ikke på linja.

### flervalg-3
- regel: vektorform

Hvilken vektorform beskriver linja gjennom $P_0(3, -1)$ med retningsvektor $\vec{r} = [2, 5]$?

- [x] $\overrightarrow{OP} = [3, -1] + t[2, 5]$
  Riktig. Start i $\overrightarrow{OP_0} = [3, -1]$, og legg til $t$ ganger retningsvektoren.
- [ ] $\overrightarrow{OP} = t[2, 5]$
  Du har glemt $\overrightarrow{OP_0}$. Da går linja gjennom origo, ikke gjennom $(3, -1)$.
- [ ] $\overrightarrow{OP} = [2, 5] + t[3, -1]$
  Du har byttet om punktet og retningsvektoren. Det er $\vec{r} = [2, 5]$ som skal ganges med $t$.
- [ ] $\overrightarrow{OP} = [3, -1] + [2, 5]$
  Uten $t$ får du bare ett punkt, $(5, 4)$. Parameteren $t$ gjør at $P$ beveger seg langs linja.

### flervalg-4
- regel: stigningstall

Hva er stigningstallet til linja $x = 1 + 4t$, $y = 2 - 6t$?

- [x] $-\frac{3}{2}$
  Riktig. Retningsvektoren er $[4, -6]$, og stigningstallet er $\frac{b}{a} = \frac{-6}{4} = -\frac{3}{2}$.
- [ ] $-\frac{2}{3}$
  Du har regnet $\frac{a}{b}$. Stigningstallet er endring i $y$ delt på endring i $x$: $\frac{-6}{4}$.
- [ ] $-6$
  $-6$ er endringen i $y$ når $t$ øker med 1. Da øker $x$ med 4, så du må dele på 4.
- [ ] $\frac{3}{2}$
  Fortegnsfeil. $y$ minker når $x$ øker, så stigningstallet er negativt.

### flervalg-5
- regel: naermeste-punkt

Linja $\ell$ går gjennom origo og har retningsvektor $[1, 1]$. Hvilket punkt $P$ på $\ell$ ligger nærmest $Q(4, 0)$?

- [x] $(2, 2)$
  Riktig. Med $P = (t, t)$ er $\overrightarrow{PQ} = [4 - t,\; -t]$. $\overrightarrow{PQ} \cdot [1, 1] = 4 - 2t = 0$ gir $t = 2$.
- [ ] $(0, 0)$
  Du har brukt et fast punkt på linja. Bruk et generelt punkt $(t, t)$, og krev $\overrightarrow{PQ} \perp [1, 1]$.
- [ ] $(4, 4)$
  Du har glemt andrekoordinaten $-t$ i $\overrightarrow{PQ}$. $[4 - t,\; -t] \cdot [1, 1] = 4 - 2t$, ikke $4 - t$.
- [ ] $(1, 1)$
  Det er retningsvektoren som punkt. Finn $t$ fra $\overrightarrow{PQ} \cdot \vec{r} = 0$.

### flervalg-6
- regel: naermeste-punkt

Hva er avstanden fra $Q(4, 0)$ til linja gjennom origo med retningsvektor $[1, 1]$? Det nærmeste punktet er $P(2, 2)$.

- [x] $2\sqrt{2}$
  Riktig. $\overrightarrow{PQ} = [2, -2]$, og $\left|\overrightarrow{PQ}\right| = \sqrt{4 + 4} = \sqrt{8} = 2\sqrt{2}$.
- [ ] $4$
  Det er avstanden til startpunktet $(0, 0)$. Avstanden til linja er avstanden til det nærmeste punktet.
- [ ] $8$
  $8 = \left|\overrightarrow{PQ}\right|^2$. Ta kvadratroten til slutt.
- [ ] $2$
  Du har bare tatt med førstekoordinaten. Lengden av $[2, -2]$ er $\sqrt{2^2 + (-2)^2}$.

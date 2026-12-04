---
tittel: Parameterframstilling av linjer
rekkefølge: 1
---
En linje er bestemt av et punkt og en retningsvektor. Hver verdi av parameteren $t$ gir ett punkt på linja.

## Regler
- **Parameterframstilling** (punkt $(x_0, y_0)$, retningsvektor $[a, b]$): $$\ell: \begin{cases} x = x_0 + at \\ y = y_0 + bt \end{cases}$$
- **Vektorform**: $$\overrightarrow{OP} = \overrightarrow{OP_0} + t\,\vec{r}$$
- **Nærmeste punkt** $P$ på linja til et punkt $Q$: $$\overrightarrow{PQ} \cdot \vec{r} = 0$$
- **Stigningstall** ($a \neq 0$): $$\text{linja har stigningstall } \frac{b}{a}$$

## Nøkkelpunkter
- Skjæringspunkt mellom to linjer: bruk ulike parametere, for eksempel $t$ og $s$, og løs likningssettet.
- Et punkt ligger på linja bare når samme $t$ passer i begge likningene.
- Avstanden fra et punkt til en linje er lengden av $\overrightarrow{PQ}$ når $\overrightarrow{PQ}$ står vinkelrett på linja.
- Minste avstand fra en graf til en linje: tangenten i det nærmeste punktet er parallell med linja.

## Eksamensoppgaver
### eksamen-1: Avstand fra punkt og graf til en linje
- eksamen: R1 vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V23_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/R1_2023_V%C3%A5r_L%C3%98SNING

#### a)
En linje $\ell$ går gjennom $A(1, -1)$ og $B(3, 3)$. Bestem den eksakte avstanden fra $P(-1, 5)$ til $\ell$.

##### Hint
Bruk retningsvektoren $[1, 2]$ og et generelt punkt $Q = (1 + t,\; -1 + 2t)$ på linja. Krev $\overrightarrow{QP} \perp [1, 2]$.

##### Løsning
$$\overrightarrow{QP} = [-2 - t,\; 6 - 2t]$$
$$\overrightarrow{QP} \cdot [1, 2] = -2 - t + 12 - 4t = 10 - 5t = 0 \quad\Rightarrow\quad t = 2$$
$$\overrightarrow{QP} = [-4, 2] \qquad \left|\overrightarrow{QP}\right| = \sqrt{20} = 2\sqrt{5}$$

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

## Øvingsoppgaver
### oving-1: Ligger punktet på linja?
- nivå: lett

#### a)
En linje går gjennom $(1, 2)$ og har retningsvektor $[3, -1]$. Skriv en parameterframstilling, og avgjør om $(7, 0)$ ligger på linja.

##### Hint
Finn $t$ fra $x$-koordinaten og sjekk om den samme $t$ gir riktig $y$.

##### Løsning
$$\ell: \begin{cases} x = 1 + 3t \\ y = 2 - t \end{cases}$$
$1 + 3t = 7$ gir $t = 2$, og da er $y = 2 - 2 = 0$. Punktet $(7, 0)$ ligger på linja.

### oving-2: Skjæringspunkt mellom to linjer
- nivå: middels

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

---
tittel: Plan og kuleflater
rekkefølge: 2
---
Et plan er bestemt av et punkt og en normalvektor. En kuleflate er alle punkter med samme avstand til sentrum. Avstanden fra et punkt til et plan knytter dem sammen.

## Regler
- **Likning for plan** (punkt $(x_0, y_0, z_0)$, normalvektor $[a, b, c]$): $$a(x - x_0) + b(y - y_0) + c(z - z_0) = 0$$
- **Avstand fra punkt til plan** $ax + by + cz + d = 0$: $$\text{avstand} = \frac{|a x_1 + b y_1 + c z_1 + d|}{\sqrt{a^2 + b^2 + c^2}}$$
- **Kuleflate** (sentrum $(x_0, y_0, z_0)$, radius $r$): $$(x - x_0)^2 + (y - y_0)^2 + (z - z_0)^2 = r^2$$
- **Tangentplan**: et plan tangerer kulen når avstanden fra sentrum til planet er lik $r$.

## Nøkkelpunkter
- Normalvektor fra tre punkter: $\vec{n} = \overrightarrow{AB} \times \overrightarrow{AC}$.
- Fra $x^2 + y^2 + z^2 + \dots + k = 0$ til sentrum og radius: fullfør kvadratene.
- Tangeringspunktet ligger på linja gjennom sentrum med normalvektoren som retning.
- Parallelle plan har samme normalvektor og ulik konstant $d$.

## Eksamensoppgaver
### eksamen-3: Plan, kule og tangeringspunkt
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 7
- poeng: 7
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Et plan $\alpha$ er gitt ved $2x + y - 2z = 1$. Punktene $A(1, 1, 1)$, $B(0, 3, 1)$ og $C(1, 3, 2)$ ligger i planet. Avgjør om $D(3, 1, 2)$ ligger i $\alpha$.

##### Hint
Sett koordinatene inn i likningen.

##### Løsning
$$2 \cdot 3 + 1 - 2 \cdot 2 = 3 \neq 1$$
$D$ ligger ikke i $\alpha$.

#### b)
Bruk vektorproduktet til å vise at $[2, 1, -2]$ er en normalvektor til $\alpha$.

##### Hint
Regn ut $\overrightarrow{AB} \times \overrightarrow{AC}$.

##### Løsning
$$\overrightarrow{AB} = [-1, 2, 0] \qquad \overrightarrow{AC} = [0, 2, 1]$$
$$\overrightarrow{AB} \times \overrightarrow{AC} = [2 \cdot 1 - 0 \cdot 2,\; 0 \cdot 0 - (-1) \cdot 1,\; -1 \cdot 2 - 2 \cdot 0] = [2, 1, -2]$$
Vektoren står vinkelrett på to ikke-parallelle vektorer i planet, så den er en normalvektor.

#### c)
En kule tangerer $\alpha$ i punktet $P$. Kuleflaten er gitt ved $x^2 + y^2 + z^2 - 4x + 6z + k = 0$. Vis at sentrum er $S(2, 0, -3)$.

##### Hint
Fullfør kvadratene i $x$ og $z$.

##### Løsning
$$(x - 2)^2 - 4 + y^2 + (z + 3)^2 - 9 + k = 0 \quad\Rightarrow\quad (x - 2)^2 + y^2 + (z + 3)^2 = 13 - k$$
Sentrum er $S(2, 0, -3)$.

#### d)
Bestem en parameterframstilling for linja gjennom $S$ og $P$, og finn $P$.

##### Hint
Linja har normalvektoren som retning. $P$ er der linja treffer planet.

##### Løsning
$$\begin{cases} x = 2 + 2t \\ y = t \\ z = -3 - 2t \end{cases}$$
Innsatt i planet:
$$2(2 + 2t) + t - 2(-3 - 2t) = 1 \quad\Rightarrow\quad 9t + 10 = 1 \quad\Rightarrow\quad t = -1$$
$$P = (0, -1, -1)$$

#### e)
Bestem konstanten $k$.

##### Hint
$P$ ligger på kuleflaten.

##### Løsning
$$0 + 1 + 1 - 0 + 6 \cdot (-1) + k = 0 \quad\Rightarrow\quad k = 4$$
Kontroll: $r^2 = 13 - 4 = 9$, og $|SP| = |[-2, -1, 2]| = 3$.

### eksamen-4: Avstand fra kuleflate til plan
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING

#### a)
Punktene $A(2, 1, 0)$ og $B(0, 3, 4)$ er endepunktene til en diameter i en kuleflate. Planet $\gamma$ er gitt ved $2x - y + 2z = 18$. Finn den minste avstanden fra kuleflaten til planet.

##### Hint
Finn sentrum og radius. Trekk radien fra avstanden mellom sentrum og planet.

##### Løsning
$$S = \left(\frac{2 + 0}{2}, \frac{1 + 3}{2}, \frac{0 + 4}{2}\right) = (1, 2, 2) \qquad r = \frac{1}{2}|[-2, 2, 4]| = \frac{\sqrt{24}}{2} = \sqrt{6}$$
$$\text{avstand}(S, \gamma) = \frac{|2 - 2 + 4 - 18|}{\sqrt{4 + 1 + 4}} = \frac{14}{3}$$
$$\frac{14}{3} - \sqrt{6} \approx 2{,}22$$

#### b)
Et plan $\alpha$ er parallelt med $\gamma$ og har samme avstand til kuleflaten, men ligger på den andre siden av kulen. Bestem en likning for $\alpha$.

##### Hint
$\alpha$: $2x - y + 2z = d$. Avstanden fra $S$ skal også være $\frac{14}{3}$.

##### Løsning
$$\frac{|4 - d|}{3} = \frac{14}{3} \quad\Rightarrow\quad d = 18 \;\text{eller}\; d = -10$$
$d = 18$ er $\gamma$, så
$$\alpha: \; 2x - y + 2z = -10$$

## Øvingsoppgaver
### oving-3: Plan gjennom tre punkter
- nivå: middels

#### a)
Finn en likning for planet gjennom $A(1, 0, 0)$, $B(0, 2, 0)$ og $C(0, 0, 3)$.

##### Hint
Normalvektor: $\overrightarrow{AB} \times \overrightarrow{AC}$.

##### Løsning
$$\overrightarrow{AB} = [-1, 2, 0] \qquad \overrightarrow{AC} = [-1, 0, 3] \qquad \overrightarrow{AB} \times \overrightarrow{AC} = [6, 3, 2]$$
$$6(x - 1) + 3y + 2z = 0 \quad\Rightarrow\quad 6x + 3y + 2z = 6$$

### oving-4: Skjæring mellom linje og plan
- nivå: vanskelig

#### a)
Finn skjæringspunktet mellom linja $\ell: (x, y, z) = (1 + t,\; 2 - t,\; 3 + 2t)$ og planet $6x + 3y + 2z = 6$, og finn avstanden fra origo til planet.

##### Hint
Sett parameterframstillingen inn i likningen for planet.

##### Løsning
$$6(1 + t) + 3(2 - t) + 2(3 + 2t) = 6 \quad\Rightarrow\quad 18 + 7t = 6 \quad\Rightarrow\quad t = -\frac{12}{7}$$
$$\left(1 - \frac{12}{7},\; 2 + \frac{12}{7},\; 3 - \frac{24}{7}\right) = \left(-\frac{5}{7}, \frac{26}{7}, -\frac{3}{7}\right)$$
$$\text{avstand}(O, \text{planet}) = \frac{|0 - 6|}{\sqrt{36 + 9 + 4}} = \frac{6}{7}$$

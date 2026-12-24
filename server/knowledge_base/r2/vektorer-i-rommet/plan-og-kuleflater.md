---
tittel: Plan og kuleflater
rekkefølge: 2
---
Et plan er bestemt av et punkt og en normalvektor. En kuleflate er alle punkter med samme avstand til sentrum. Avstanden fra et punkt til et plan knytter dem sammen.

## Regler
- **Likning for plan** (punkt $(x_0, y_0, z_0)$, normalvektor $[a, b, c]$): $$a(x - x_0) + b(y - y_0) + c(z - z_0) = 0$$

  Et plan er bestemt av ett punkt $P_0(x_0, y_0, z_0)$ i planet og en normalvektor $\vec{n} = [a, b, c]$ som står vinkelrett på planet. Et punkt $P(x, y, z)$ ligger i planet nøyaktig når $\overrightarrow{P_0 P} = [x - x_0, y - y_0, z - z_0]$ står vinkelrett på $\vec{n}$. Da er skalarproduktet null, og det er akkurat likningen.

  Ganger du ut, får du formen $ax + by + cz + d = 0$. Koeffisientene foran $x$, $y$ og $z$ er alltid en normalvektor. Derfor kan du lese av normalvektoren direkte fra en likning.

  Eksempel: Planet gjennom $(1, 2, -1)$ med normalvektor $[3, -1, 2]$ er

  $$3(x - 1) - (y - 2) + 2(z + 1) = 0 \quad\Rightarrow\quad 3x - y + 2z + 1 = 0$$

  Kontroll: punktet passer, fordi $3 \cdot 1 - 2 + 2 \cdot (-1) + 1 = 0$.

  Vanlig feil: fortegnsfeil når en koordinat er negativ. $z_0 = -1$ gir $z - (-1) = z + 1$. En annen feil er å bruke en vektor som ligger i planet, i stedet for en normalvektor.
- **Avstand fra punkt til plan** $ax + by + cz + d = 0$: $$\text{avstand} = \frac{|a x_1 + b y_1 + c z_1 + d|}{\sqrt{a^2 + b^2 + c^2}}$$

  Formelen gir den korteste avstanden fra punktet $(x_1, y_1, z_1)$ til planet. Den korteste veien går langs normalvektoren. Først må planet stå på formen $ax + by + cz + d = 0$, med null på høyre side. Så setter du punktet inn i venstre side, tar absoluttverdien og deler på lengden av normalvektoren $[a, b, c]$.

  Hvorfor: Ta et punkt $P_0(x_0, y_0, z_0)$ i planet. Avstanden er lengden av projeksjonen av $\overrightarrow{P_0 P_1}$ på normalvektoren, altså $\frac{\left|\vec{n} \cdot \overrightarrow{P_0 P_1}\right|}{|\vec{n}|}$. Siden $ax_0 + by_0 + cz_0 = -d$, blir telleren $|ax_1 + by_1 + cz_1 + d|$.

  Eksempel: Avstanden fra $(2, 1, 3)$ til planet $2x - 2y + z + 4 = 0$ er

  $$\frac{|2 \cdot 2 - 2 \cdot 1 + 3 + 4|}{\sqrt{4 + 4 + 1}} = \frac{9}{3} = 3$$

  Blir telleren null, ligger punktet i planet.

  Vanlig feil: å bruke $d$ før likningen er ordnet. Planet $2x - y + 2z = 18$ har $d = -18$, ikke $d = 18$.
- **Kuleflate** (sentrum $(x_0, y_0, z_0)$, radius $r$): $$(x - x_0)^2 + (y - y_0)^2 + (z - z_0)^2 = r^2$$

  En kuleflate er alle punkter $(x, y, z)$ som har avstand $r$ til sentrum $(x_0, y_0, z_0)$. Avstanden er lengden av vektoren $[x - x_0, y - y_0, z - z_0]$. Setter du den lik $r$ og kvadrerer begge sider, får du likningen. Den er sirkellikningen med en $z$-koordinat i tillegg.

  Bruk likningen til å avgjøre om et punkt ligger på kuleflaten, inni kulen eller utenfor. Sett inn punktet og se om venstre side blir lik, mindre enn eller større enn $r^2$.

  Eksempel: Sentrum $(1, -2, 0)$ og radius $3$ gir

  $$(x - 1)^2 + (y + 2)^2 + z^2 = 9$$

  Punktet $(3, 0, 1)$ gir $4 + 4 + 1 = 9$, så det ligger på kuleflaten.

  Vanlig feil: å lese av sentrum med feil fortegn. $(y + 2)^2$ betyr $y_0 = -2$. Husk også at høyre side er $r^2$: står det $9$, er radien $3$.
- **Tangentplan**: et plan tangerer kulen når avstanden fra sentrum til planet er lik $r$.

  Et tangentplan berører kulen i nøyaktig ett punkt. Sammenlign avstanden fra sentrum til planet med radien $r$. Er avstanden mindre enn $r$, skjærer planet kulen i en sirkel. Er den lik $r$, tangerer planet kulen. Er den større enn $r$, har de ingen felles punkter. Avstanden finner du med formelen for avstand fra punkt til plan.

  Grunnen er at punktet i planet som ligger nærmest sentrum, er det eneste som kan ligge på kuleflaten når avstanden er lik $r$. Alle andre punkter i planet ligger lenger unna sentrum.

  Eksempel: Kulen har sentrum $S(1, 2, -1)$ og radius $3$. Planet er $2x - y + 2z + 11 = 0$.

  $$\text{avstand}(S, \text{planet}) = \frac{|2 - 2 - 2 + 11|}{\sqrt{4 + 1 + 4}} = \frac{9}{3} = 3$$

  Avstanden er lik radien, så planet tangerer kulen.

  Kjenner du tangeringspunktet $P$, er $\overrightarrow{SP}$ en normalvektor til tangentplanet. Radien til tangeringspunktet står nemlig vinkelrett på tangentplanet.

  Vanlig feil: å sammenligne avstanden med $r^2$ i stedet for $r$.

## Nøkkelpunkter
- Normalvektor fra tre punkter: $\vec{n} = \overrightarrow{AB} \times \overrightarrow{AC}$.

  Vektorene $\overrightarrow{AB}$ og $\overrightarrow{AC}$ ligger begge i planet. Vektorproduktet står vinkelrett på begge, og derfor vinkelrett på hele planet. Det er altså en normalvektor.

  Slik gjør du det: Regn ut $\overrightarrow{AB}$ og $\overrightarrow{AC}$, og ta vektorproduktet. Forkort gjerne med en felles faktor, for alle vektorer parallelle med $\vec{n}$ er normalvektorer. Sett så inn ett av punktene i likningen for plan. Kontroller til slutt at de to andre punktene passer.

  Eksempel: $A(1, 1, 0)$, $B(2, 0, 1)$ og $C(0, 2, 2)$. Da er $\overrightarrow{AB} = [1, -1, 1]$ og $\overrightarrow{AC} = [-1, 1, 2]$.

  $$\overrightarrow{AB} \times \overrightarrow{AC} = [-3, -3, 0] = -3 \cdot [1, 1, 0]$$

  Med $\vec{n} = [1, 1, 0]$ og punktet $A$ blir planet $(x - 1) + (y - 1) = 0$, altså $x + y - 2 = 0$. Kontroll: $B$ gir $2 + 0 - 2 = 0$, og $C$ gir $0 + 2 - 2 = 0$.

  Blir vektorproduktet $\vec{0}$, ligger de tre punktene på en linje. Da bestemmer de ikke ett plan.

  Vanlig feil: å krysse posisjonsvektorene $\overrightarrow{OA}$ og $\overrightarrow{OB}$. De ligger som regel ikke i planet.
- Fra $x^2 + y^2 + z^2 + \dots + k = 0$ til sentrum og radius: fullfør kvadratene.

  Ofte er kuleflaten gitt med parentesene ganget ut. Da må du fullføre kvadratene for å finne sentrum og radius. For hvert ledd av typen $x^2 + px$ bruker du

  $$x^2 + px = \left(x + \frac{p}{2}\right)^2 - \left(\frac{p}{2}\right)^2$$

  Gjør det for $x$, $y$ og $z$. Flytt alle konstantene til høyre side, og les av sentrum og $r^2$. Mangler en variabel førstegradsledd, er den sentrumskoordinaten $0$.

  Eksempel: $x^2 + y^2 + z^2 + 2x - 4y + 6z - 2 = 0$.

  $$(x + 1)^2 - 1 + (y - 2)^2 - 4 + (z + 3)^2 - 9 - 2 = 0$$

  $$(x + 1)^2 + (y - 2)^2 + (z + 3)^2 = 16$$

  Sentrum er $(-1, 2, -3)$, og radien er $4$.

  Vanlig feil: fortegnsfeil i sentrum. $+2x$ gir $(x + 1)^2$, så $x_0 = -1$. En annen feil er å glemme å trekke fra kvadratene du la til. Blir høyre side negativ, finnes det ingen kuleflate.
- Tangeringspunktet ligger på linja gjennom sentrum med normalvektoren som retning.

  Radien fra sentrum $S$ til tangeringspunktet $P$ står vinkelrett på tangentplanet. Derfor er den parallell med normalvektoren $\vec{n}$ til planet. Tangeringspunktet ligger altså på linja gjennom $S$ med $\vec{n}$ som retningsvektor.

  Slik gjør du det: Skriv en parameterframstilling for linja gjennom $S$ med retning $\vec{n}$. Sett koordinatene inn i likningen for planet, og løs for $t$. Sett $t$ inn i parameterframstillingen, så får du $P$.

  Eksempel: $S(1, 2, -1)$, planet $2x - y + 2z + 11 = 0$ og $\vec{n} = [2, -1, 2]$. Linja er $(x, y, z) = (1 + 2t,\; 2 - t,\; -1 + 2t)$. Innsatt i planet:

  $$2(1 + 2t) - (2 - t) + 2(-1 + 2t) + 11 = 0 \quad\Rightarrow\quad 9t + 9 = 0 \quad\Rightarrow\quad t = -1$$

  Det gir $P = (-1, 3, -3)$. Kontroll: $\left|\overrightarrow{SP}\right| = |[-2, 1, -2]| = 3$, som er radien.

  Vanlig feil: å bruke en vektor som ligger i planet, som retning for linja. Retningen skal være normalvektoren.
- Parallelle plan har samme normalvektor og ulik konstant $d$.

  Normalvektoren bestemmer hvordan planet står i rommet. To plan med samme normalvektor står likt og er derfor parallelle. Konstanten $d$ i $ax + by + cz + d = 0$ bestemmer hvor planet ligger. Ulik $d$ gir to forskjellige parallelle plan.

  Bruk dette når du skal finne et plan parallelt med et gitt plan. Behold $a$, $b$ og $c$, og finn konstanten ved å sette inn et punkt.

  Eksempel: Planet gjennom $(1, 0, 2)$ parallelt med $2x - y + 2z = 3$ er $2x - y + 2z = 6$, fordi $2 \cdot 1 - 0 + 2 \cdot 2 = 6$.

  Avstanden mellom to parallelle plan finner du ved å ta et punkt i det ene planet og bruke avstandsformelen. Punktet $(0, -3, 0)$ ligger i $2x - y + 2z = 3$. Avstanden til $2x - y + 2z + 6 = 0$ er

  $$\frac{|0 + 3 + 0 + 6|}{\sqrt{4 + 1 + 4}} = \frac{9}{3} = 3$$

  Vanlig feil: å sammenligne konstantene før normalvektorene er like. $4x - 2y + 4z = 6$ er samme plan som $2x - y + 2z = 3$. Del på $2$ først.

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
- regel: likning-for-plan, kuleflate, tangentplan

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

##### Svar
[x-koordinaten til P] tall: 0
[y-koordinaten til P] tall: -1
[z-koordinaten til P] tall: -1

#### e)
Bestem konstanten $k$.

##### Hint
$P$ ligger på kuleflaten.

##### Løsning
$$0 + 1 + 1 - 0 + 6 \cdot (-1) + k = 0 \quad\Rightarrow\quad k = 4$$
Kontroll: $r^2 = 13 - 4 = 9$, og $|SP| = |[-2, -1, 2]| = 3$.

##### Svar
tall: 4

### eksamen-4: Avstand fra kuleflate til plan
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING
- regel: kuleflate, avstand-fra-punkt-til-plan

#### a)
Punktene $A(2, 1, 0)$ og $B(0, 3, 4)$ er endepunktene til en diameter i en kuleflate. Planet $\gamma$ er gitt ved $2x - y + 2z = 18$. Finn den minste avstanden fra kuleflaten til planet.

##### Hint
Finn sentrum og radius. Trekk radien fra avstanden mellom sentrum og planet.

##### Løsning
$$S = \left(\frac{2 + 0}{2}, \frac{1 + 3}{2}, \frac{0 + 4}{2}\right) = (1, 2, 2) \qquad r = \frac{1}{2}|[-2, 2, 4]| = \frac{\sqrt{24}}{2} = \sqrt{6}$$
$$\text{avstand}(S, \gamma) = \frac{|2 - 2 + 4 - 18|}{\sqrt{4 + 1 + 4}} = \frac{14}{3}$$
$$\frac{14}{3} - \sqrt{6} \approx 2{,}22$$

##### Svar
uttrykk: 14/3 - sqrt(6)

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
- regel: likning-for-plan

#### a)
Finn en likning for planet gjennom $A(1, 0, 0)$, $B(0, 2, 0)$ og $C(0, 0, 3)$.

##### Hint
Normalvektor: $\overrightarrow{AB} \times \overrightarrow{AC}$.

##### Løsning
$$\overrightarrow{AB} = [-1, 2, 0] \qquad \overrightarrow{AC} = [-1, 0, 3] \qquad \overrightarrow{AB} \times \overrightarrow{AC} = [6, 3, 2]$$
$$6(x - 1) + 3y + 2z = 0 \quad\Rightarrow\quad 6x + 3y + 2z = 6$$

### oving-4: Skjæring mellom linje og plan
- nivå: vanskelig
- regel: likning-for-plan, avstand-fra-punkt-til-plan

#### a)
Finn skjæringspunktet mellom linja $\ell: (x, y, z) = (1 + t,\; 2 - t,\; 3 + 2t)$ og planet $6x + 3y + 2z = 6$, og finn avstanden fra origo til planet.

##### Hint
Sett parameterframstillingen inn i likningen for planet.

##### Løsning
$$6(1 + t) + 3(2 - t) + 2(3 + 2t) = 6 \quad\Rightarrow\quad 18 + 7t = 6 \quad\Rightarrow\quad t = -\frac{12}{7}$$
$$\left(1 - \frac{12}{7},\; 2 + \frac{12}{7},\; 3 - \frac{24}{7}\right) = \left(-\frac{5}{7}, \frac{26}{7}, -\frac{3}{7}\right)$$
$$\text{avstand}(O, \text{planet}) = \frac{|0 - 6|}{\sqrt{36 + 9 + 4}} = \frac{6}{7}$$

##### Svar
[x] uttrykk: -5/7
[y] uttrykk: 26/7
[z] uttrykk: -3/7
[avstand fra origo] uttrykk: 6/7

## Flervalg
### flervalg-1
- regel: likning-for-plan

Hva er likningen for planet gjennom $(2, -1, 3)$ med normalvektor $[1, 4, -2]$?

- [x] $x + 4y - 2z + 8 = 0$
  Riktig. $(x - 2) + 4(y + 1) - 2(z - 3) = x - 2 + 4y + 4 - 2z + 6 = x + 4y - 2z + 8$.
- [ ] $x + 4y - 2z = 0$
  Fortegnsfeil: $y_0 = -1$ gir $y - (-1) = y + 1$, ikke $y - 1$. Kontroller med punktet: $2 - 4 - 6 = -8 \neq 0$.
- [ ] $2x - y + 3z + 8 = 0$
  Du har byttet om punktet og normalvektoren. Koeffisientene foran $x$, $y$ og $z$ skal være normalvektoren $[1, 4, -2]$.
- [ ] $x + 4y - 2z - 8 = 0$
  Konstanten har feil fortegn. Sett inn punktet: $2 - 4 - 6 - 8 \neq 0$, så punktet ligger ikke i dette planet.

### flervalg-2
- regel: likning-for-plan

Hvilken vektor er en normalvektor til planet $3x - z = 5$?

- [x] $[3, 0, -1]$
  Riktig. Koeffisientene foran $x$, $y$ og $z$ er $3$, $0$ og $-1$.
- [ ] $[3, -1, 0]$
  Du har hoppet over $y$. Planet har ikke noe $y$-ledd, så $b = 0$, og $-1$ hører til $z$.
- [ ] $[3, -1, 5]$
  Konstanten på høyre side er ikke en del av normalvektoren. Bare koeffisientene foran $x$, $y$ og $z$ teller.
- [ ] $[3, 0, 1]$
  Du har mistet minustegnet foran $z$.

### flervalg-3
- regel: avstand-fra-punkt-til-plan

Finn avstanden fra $(1, 2, -1)$ til planet $2x + y - 2z = 1$.

- [x] $\frac{5}{3}$
  Riktig. Med $2x + y - 2z - 1 = 0$ blir avstanden $\frac{|2 + 2 + 2 - 1|}{\sqrt{4 + 1 + 4}} = \frac{5}{3}$.
- [ ] $\frac{7}{3}$
  Du har brukt $d = 1$. Planet må stå på formen $2x + y - 2z - 1 = 0$, så $d = -1$.
- [ ] $5$
  Du har glemt å dele på lengden av normalvektoren, $\sqrt{4 + 1 + 4} = 3$.
- [ ] $\frac{5}{9}$
  Du har delt på $a^2 + b^2 + c^2 = 9$. Nevneren er kvadratroten, $\sqrt{9} = 3$.

### flervalg-4
- regel: avstand-fra-punkt-til-plan

Finn avstanden fra origo til planet $x + 2y + 2z = 6$.

- [x] $2$
  Riktig. $\frac{|0 + 0 + 0 - 6|}{\sqrt{1 + 4 + 4}} = \frac{6}{3} = 2$.
- [ ] $6$
  Du har glemt å dele på lengden av normalvektoren, $\sqrt{1 + 4 + 4} = 3$.
- [ ] $\frac{2}{3}$
  Du har delt på $1 + 4 + 4 = 9$. Nevneren er $\sqrt{a^2 + b^2 + c^2} = 3$.
- [ ] $\frac{6}{\sqrt{5}}$
  Du har glemt $z$-koeffisienten i nevneren. Normalvektoren er $[1, 2, 2]$, med lengde 3.

### flervalg-5
- regel: kuleflate

Hva er sentrum og radius til kuleflaten $(x - 2)^2 + (y + 1)^2 + z^2 = 16$?

- [x] Sentrum $(2, -1, 0)$ og radius $4$
  Riktig. $(y + 1)^2 = (y - (-1))^2$ gir $y_0 = -1$, og $r^2 = 16$ gir $r = 4$.
- [ ] Sentrum $(-2, 1, 0)$ og radius $4$
  Fortegnsfeil i sentrum. $(x - 2)^2$ betyr $x_0 = 2$, og $(y + 1)^2$ betyr $y_0 = -1$.
- [ ] Sentrum $(2, -1, 0)$ og radius $16$
  Høyre side er $r^2$. Radien er $\sqrt{16} = 4$.
- [ ] Sentrum $(-2, 1, 0)$ og radius $16$
  Både sentrum og radius er feil. $(x - 2)^2$ gir $x_0 = 2$, og høyre side er $r^2$, så $r = 4$.

### flervalg-6
- regel: kuleflate

Kuleflaten er $x^2 + y^2 + z^2 - 2x + 4z - 4 = 0$. Finn sentrum og radius.

- [x] Sentrum $(1, 0, -2)$ og radius $3$
  Riktig. $(x - 1)^2 - 1 + y^2 + (z + 2)^2 - 4 - 4 = 0$ gir $(x - 1)^2 + y^2 + (z + 2)^2 = 9$.
- [ ] Sentrum $(-1, 0, 2)$ og radius $3$
  Fortegnsfeil. $-2x$ gir $(x - 1)^2$, så $x_0 = 1$, og $+4z$ gir $(z + 2)^2$, så $z_0 = -2$.
- [ ] Sentrum $(1, 0, -2)$ og radius $2$
  Du har glemt å legge til kvadratene $1$ og $4$ på høyre side. Da blir $r^2 = 4 + 1 + 4 = 9$.
- [ ] Sentrum $(1, 0, -2)$ og radius $9$
  $9$ er $r^2$. Radien er $\sqrt{9} = 3$.

### flervalg-7
- regel: tangentplan

En kule har sentrum i origo og radius $2$. For hvilke $d$ tangerer planet $x + 2y + 2z = d$ kulen?

- [x] $d = 6$ eller $d = -6$
  Riktig. Avstanden fra origo er $\frac{|d|}{3}$. Den skal være lik $r = 2$, så $|d| = 6$.
- [ ] $d = 2$ eller $d = -2$
  Du har glemt å dele på lengden av normalvektoren, $\sqrt{1 + 4 + 4} = 3$.
- [ ] $d = 12$ eller $d = -12$
  Du har satt avstanden lik $r^2 = 4$. Avstanden skal være lik radien $r = 2$.
- [ ] Bare $d = 6$
  $|d| = 6$ har to løsninger. Det finnes ett tangentplan på hver side av kulen.

### flervalg-8
- regel: tangentplan, avstand-fra-punkt-til-plan

En kule har sentrum $(1, 0, 2)$ og radius $3$. Hvordan ligger planet $2x - y + 2z = 0$ i forhold til kulen?

- [x] Planet skjærer kulen i en sirkel.
  Riktig. Avstanden fra sentrum er $\frac{|2 - 0 + 4|}{\sqrt{4 + 1 + 4}} = \frac{6}{3} = 2$, og $2 < 3$.
- [ ] Planet har ingen felles punkter med kulen.
  Du har glemt å dele på lengden av normalvektoren. Telleren er 6, men avstanden er $\frac{6}{3} = 2$, som er mindre enn radien.
- [ ] Planet tangerer kulen.
  Planet tangerer bare når avstanden er nøyaktig lik $r = 3$. Her er avstanden 2.
- [ ] Planet går gjennom sentrum.
  Da måtte telleren vært 0. Sentrum gir $2 \cdot 1 - 0 + 2 \cdot 2 = 6$.

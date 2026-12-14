---
tittel: Skalarprodukt og vektorprodukt
rekkefølge: 1
---
Skalarproduktet gir vinkler og avgjør om vektorer står vinkelrett på hverandre. Vektorproduktet gir en vektor som står vinkelrett på begge, og lengden er arealet av parallellogrammet de utspenner.

## Regler
- **Lengde og skalarprodukt**: $$|[x, y, z]| = \sqrt{x^2 + y^2 + z^2} \qquad \vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2 + z_1 z_2 = |\vec{u}|\,|\vec{v}|\cos v$$

  Lengden av en vektor finner du med Pytagoras to ganger. Diagonalen i grunnflaten er $\sqrt{x^2 + y^2}$, og så tar du med høyden $z$. Skalarproduktet $\vec{u} \cdot \vec{v}$ er et tall, ikke en vektor. Du ganger koordinatene parvis og legger sammen. Her er $\vec{u} = [x_1, y_1, z_1]$, $\vec{v} = [x_2, y_2, z_2]$, og $v$ er vinkelen mellom vektorene.

  At de to uttrykkene for skalarproduktet er like, følger av cosinussetningen. Bruk den på trekanten med sidene $\vec{u}$, $\vec{v}$ og $\vec{u} - \vec{v}$. Regner du ut $|\vec{u} - \vec{v}|^2$ med koordinater, står $-2(x_1 x_2 + y_1 y_2 + z_1 z_2)$ der cosinussetningen har $-2|\vec{u}|\,|\vec{v}|\cos v$.

  Bruk regelen til å finne vinkler og til å avgjøre om to vektorer står vinkelrett på hverandre. Er $\vec{u} \cdot \vec{v} = 0$, er $v = 90^{\circ}$.

  Eksempel: $\vec{u} = [1, 1, 0]$ og $\vec{v} = [0, 1, 1]$ gir $\vec{u} \cdot \vec{v} = 0 + 1 + 0 = 1$ og $|\vec{u}| = |\vec{v}| = \sqrt{2}$. Da er

  $$\cos v = \frac{1}{\sqrt{2} \cdot \sqrt{2}} = \frac{1}{2} \quad\Rightarrow\quad v = 60^{\circ}$$

  Vanlig feil: å tro at du har regnet feil når skalarproduktet blir negativt. Da er $\cos v < 0$, og vinkelen er stump, altså mellom $90^{\circ}$ og $180^{\circ}$.
- **Vektorprodukt**: $$[x_1, y_1, z_1] \times [x_2, y_2, z_2] = \left[y_1 z_2 - z_1 y_2,\; z_1 x_2 - x_1 z_2,\; x_1 y_2 - y_1 x_2\right]$$

  Vektorproduktet $\vec{u} \times \vec{v}$ av to vektorer i rommet er en ny vektor. Den står vinkelrett på både $\vec{u}$ og $\vec{v}$, og lengden er $|\vec{u}|\,|\vec{v}|\sin v$. Retningen følger høyrehåndsregelen: pek med fingrene langs $\vec{u}$ og bøy dem mot $\vec{v}$. Da peker tommelen langs $\vec{u} \times \vec{v}$.

  Formelen er lettere å huske når du ser mønsteret. Hver koordinat har formen «første fra $\vec{u}$ ganger andre fra $\vec{v}$, minus omvendt». Parene er $(y, z)$ i første koordinat, $(z, x)$ i andre og $(x, y)$ i tredje.

  Bruk vektorproduktet når du trenger en normalvektor, et areal, et volum eller en avstand fra punkt til linje.

  Eksempel:

  $$[2, 1, 0] \times [1, 3, 1] = [1 \cdot 1 - 0 \cdot 3,\; 0 \cdot 1 - 2 \cdot 1,\; 2 \cdot 3 - 1 \cdot 1] = [1, -2, 5]$$

  Kontroll: $[1, -2, 5] \cdot [2, 1, 0] = 2 - 2 + 0 = 0$ og $[1, -2, 5] \cdot [1, 3, 1] = 1 - 6 + 5 = 0$.

  Vanlig feil: fortegnsfeil i midterste koordinat. Bruker du determinantmetoden, skal midterste ledd ha minus foran. Med formelen over er fortegnet allerede tatt med, fordi rekkefølgen er $z_1 x_2 - x_1 z_2$.
- **Areal**: $$A_{\text{parallellogram}} = \left|\vec{u} \times \vec{v}\right| \qquad A_{\text{trekant}} = \frac{1}{2}\left|\overrightarrow{AB} \times \overrightarrow{AC}\right|$$

  Lengden av vektorproduktet er $|\vec{u}|\,|\vec{v}|\sin v$. Det er grunnlinje ganger høyde i parallellogrammet som $\vec{u}$ og $\vec{v}$ utspenner. Grunnlinjen er $|\vec{u}|$, og høyden er $|\vec{v}|\sin v$. En trekant er halvparten av et slikt parallellogram. Derfor står det $\frac{1}{2}$ i trekantformelen.

  Bruk to sider som går ut fra samme hjørne, for eksempel $\overrightarrow{AB}$ og $\overrightarrow{AC}$. Formelen virker også for trekanter som ligger skrått i rommet, der det er vanskelig å finne en høyde direkte.

  Eksempel: $A(1, 0, 0)$, $B(3, 1, 0)$ og $C(1, 2, 2)$ gir $\overrightarrow{AB} = [2, 1, 0]$ og $\overrightarrow{AC} = [0, 2, 2]$.

  $$\overrightarrow{AB} \times \overrightarrow{AC} = [2, -4, 4] \qquad A_{\text{trekant}} = \frac{1}{2}\sqrt{4 + 16 + 16} = \frac{1}{2} \cdot 6 = 3$$

  Vanlig feil: å glemme $\frac{1}{2}$ for trekanten. En annen feil er å krysse posisjonsvektorene $\overrightarrow{OB}$ og $\overrightarrow{OC}$ i stedet for sidene i trekanten.
- **Volum**: $$V_{\text{pyramide}} = \frac{1}{6}\left|\left(\overrightarrow{AB} \times \overrightarrow{AC}\right) \cdot \overrightarrow{AD}\right|$$

  Tallet $\left(\overrightarrow{AB} \times \overrightarrow{AC}\right) \cdot \overrightarrow{AD}$ kalles trippelproduktet. Absoluttverdien er volumet av parallellepipedet som de tre vektorene utspenner. Grunnen er at $\overrightarrow{AB} \times \overrightarrow{AC}$ har lengde lik grunnflaten og står vinkelrett på den. Skalarproduktet med $\overrightarrow{AD}$ blir da grunnflate ganger høyde.

  Pyramiden $ABCD$ har trekanten $ABC$ som grunnflate, og den er halvparten av parallellogrammet. Pyramideformelen gir $\frac{1}{3}$ av grunnflate ganger høyde. Til sammen blir det $\frac{1}{2} \cdot \frac{1}{3} = \frac{1}{6}$.

  Eksempel: $A(1, 0, 0)$, $B(3, 1, 0)$, $C(1, 2, 2)$ og $D(2, 2, 5)$. Som i eksempelet under arealregelen er $\overrightarrow{AB} \times \overrightarrow{AC} = [2, -4, 4]$, og $\overrightarrow{AD} = [1, 2, 5]$.

  $$V = \frac{1}{6}\left|2 \cdot 1 + (-4) \cdot 2 + 4 \cdot 5\right| = \frac{1}{6} \cdot 14 = \frac{7}{3}$$

  Vanlig feil: å glemme absoluttverdien. Et negativt trippelprodukt betyr bare at $D$ ligger på den andre siden av grunnflaten, sett fra retningen til $\overrightarrow{AB} \times \overrightarrow{AC}$.
- **Avstand fra punkt** $C$ **til linje gjennom** $A$ **og** $B$: $$d = \frac{\left|\overrightarrow{AC} \times \overrightarrow{AB}\right|}{\left|\overrightarrow{AB}\right|}$$

  Formelen gir den korteste avstanden $d$ fra punktet $C$ til linja gjennom $A$ og $B$. Det er lengden av normalen fra $C$ ned på linja.

  Tenk på parallellogrammet som $\overrightarrow{AB}$ og $\overrightarrow{AC}$ utspenner. Arealet er $\left|\overrightarrow{AC} \times \overrightarrow{AB}\right|$. Arealet er også grunnlinje ganger høyde, $\left|\overrightarrow{AB}\right| \cdot d$, fordi høyden fra $C$ ned på linja er nettopp $d$. Del på $\left|\overrightarrow{AB}\right|$, så får du formelen.

  Eksempel: Linja går gjennom $A(0, 0, 0)$ og $B(1, 2, 2)$, og punktet er $C(3, 0, 0)$. Da er $\overrightarrow{AC} = [3, 0, 0]$ og $\overrightarrow{AB} = [1, 2, 2]$, med $\left|\overrightarrow{AB}\right| = 3$.

  $$\overrightarrow{AC} \times \overrightarrow{AB} = [0, -6, 6] \qquad d = \frac{\sqrt{0 + 36 + 36}}{3} = \frac{6\sqrt{2}}{3} = 2\sqrt{2}$$

  Er linja gitt ved en parameterframstilling, bruker du retningsvektoren i stedet for $\overrightarrow{AB}$ og et punkt på linja som $A$.

  Vanlig feil: å dele på $\left|\overrightarrow{AC}\right|$. Du skal dele på lengden av vektoren som ligger langs linja.

## Nøkkelpunkter
- $\vec{u} \times \vec{v}$ står vinkelrett på både $\vec{u}$ og $\vec{v}$. Sjekk svaret med skalarprodukt lik null.

  Dette er den viktigste egenskapen til vektorproduktet, og den gir en rask kontroll. Regn ut skalarproduktet mellom svaret og hver av de to vektorene. Begge skal bli $0$. Blir ett av dem ulikt null, har du regnet feil. At det stemmer, ser du ved å regne ut $\vec{u} \cdot (\vec{u} \times \vec{v})$ med koordinater: alle seks leddene opphever hverandre parvis.

  Eksempel: $[1, 2, 3] \times [0, 1, 1] = [-1, -1, 1]$. Kontroll: $[-1, -1, 1] \cdot [1, 2, 3] = -1 - 2 + 3 = 0$ og $[-1, -1, 1] \cdot [0, 1, 1] = -1 + 1 = 0$. Svaret stemmer.

  Hadde du fått fortegnsfeil i midten og skrevet $[-1, 1, 1]$, ville kontrollen gitt $-1 + 2 + 3 = 4 \neq 0$. Da vet du at du må regne på nytt.

  Kontrollen fanger ikke alt. Har du ganget hele svaret med feil tall, blir skalarproduktene fortsatt null. Sjekk derfor også én koordinat på nytt.
- $\vec{u} \times \vec{v} = -\vec{v} \times \vec{u}$. Rekkefølgen endrer bare fortegnet.

  Bytter du rekkefølgen på vektorene, får du en vektor med samme lengde som peker motsatt vei. Det ser du i formelen: bytter du indeksene 1 og 2, bytter de to leddene i hver koordinat plass. Da skifter hver koordinat fortegn. Høyrehåndsregelen sier det samme: tommelen snur når du bøyer fingrene den andre veien.

  Eksempel:

  $$[1, 2, 3] \times [0, 1, 1] = [-1, -1, 1] \qquad [0, 1, 1] \times [1, 2, 3] = [1, 1, -1]$$

  For areal, volum og avstand bruker du bare lengden eller absoluttverdien, så der spiller rekkefølgen ingen rolle. Som normalvektor til et plan duger begge, fordi $-\vec{n}$ står like mye vinkelrett på planet som $\vec{n}$.

  Vanlig feil: å tro at svaret er feil fordi fasiten har motsatt fortegn. Sjekk om fasiten har krysset vektorene i motsatt rekkefølge. Av regelen følger også at $\vec{u} \times \vec{u} = \vec{0}$, fordi bare nullvektoren er lik sin egen motsatte vektor.
- Pyramide med trekantet grunnflate: $\frac{1}{6}$ av volumet av parallellepipedet.

  Trippelproduktet $\left|\left(\overrightarrow{AB} \times \overrightarrow{AC}\right) \cdot \overrightarrow{AD}\right|$ er volumet av parallellepipedet som de tre vektorene utspenner. Pyramiden $ABCD$ har grunnflaten $ABC$, som er halvparten av parallellogrammet i bunnen av parallellepipedet. Begge har samme høyde. Pyramideformelen $V = \frac{1}{3}Gh$ gir da $\frac{1}{3} \cdot \frac{1}{2} = \frac{1}{6}$ av parallellepipedet.

  Eksempel: $A(0, 0, 0)$, $B(2, 0, 0)$, $C(0, 3, 0)$ og $D(0, 0, 4)$. Her er $\overrightarrow{AB} \times \overrightarrow{AC} = [0, 0, 6]$ og $\overrightarrow{AD} = [0, 0, 4]$, så

  $$V = \frac{1}{6} \cdot |0 + 0 + 24| = 4$$

  Kontroll med $\frac{1}{3}Gh$: grunnflaten er $\frac{1}{2} \cdot 2 \cdot 3 = 3$ og høyden er $4$, så $V = \frac{1}{3} \cdot 3 \cdot 4 = 4$.

  Vanlig feil: å bruke $\frac{1}{3}$ foran trippelproduktet. Da får du dobbelt så stort volum. Har pyramiden derimot et parallellogram $ABCD$ som grunnflate og toppen $T$, er volumet $\frac{1}{3}\left|\left(\overrightarrow{AB} \times \overrightarrow{AD}\right) \cdot \overrightarrow{AT}\right|$.
- Bruk CAS på del 2, men vis hvilke vektorer du regner med.

  På del 2 kan du regne ut vektorprodukt, skalarprodukt og lengder med CAS. Det sparer tid og gir færre regnefeil. Men en CAS-linje som bare viser et svar, forteller ikke sensor hva du har gjort. Skriv derfor hvilke punkter og vektorer du bruker, og hvilken formel svaret kommer fra.

  Slik gjør du det: skriv først vektorene med koordinater. Si så hva du regner ut, og vis resultatet fra CAS. Avslutt med en setning som svarer på spørsmålet.

  Eksempel: «$\overrightarrow{AB} = [2, 1, 0]$ og $\overrightarrow{AC} = [0, 2, 2]$. Arealet av trekanten er $\frac{1}{2}\left|\overrightarrow{AB} \times \overrightarrow{AC}\right|$. CAS gir $\overrightarrow{AB} \times \overrightarrow{AC} = [2, -4, 4]$, så arealet er $\frac{1}{2} \cdot 6 = 3$.»

  Vanlig feil: å skrive inn punktene som vektorer, for eksempel $B \times C$ i stedet for $\overrightarrow{AB} \times \overrightarrow{AC}$. Da regner CAS med posisjonsvektorene, og svaret blir feil. Når du skriver opp vektorene, ser både du og sensor slike feil.

## Eksamensoppgaver
### eksamen-1: Volum, areal og avstand i en pyramide
- eksamen: R2 vår 2023
- dato: 2023-05-24
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V23_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Punktene $A(0, 0, 0)$, $B(4, 0, 0)$, $C(2, 3, 0)$ og $T(0, 0, 6)$ danner en pyramide. Regn ut volumet av pyramiden.

##### Hint
Grunnflaten $ABC$ ligger i $xy$-planet, og høyden er 6.

##### Løsning
$$A_{ABC} = \frac{1}{2} \cdot 4 \cdot 3 = 6 \qquad V = \frac{1}{3} \cdot 6 \cdot 6 = 12$$

#### b)
Regn ut arealet av trekant $BCT$.

##### Hint
Regn ut $\overrightarrow{BC} \times \overrightarrow{BT}$.

##### Løsning
$$\overrightarrow{BC} = [-2, 3, 0] \qquad \overrightarrow{BT} = [-4, 0, 6]$$
$$\overrightarrow{BC} \times \overrightarrow{BT} = [18, 12, 12] = 6[3, 2, 2]$$
$$A_{BCT} = \frac{1}{2} \cdot 6\sqrt{9 + 4 + 4} = 3\sqrt{17}$$

#### c)
Bestem avstanden fra $A$ til planet gjennom $B$, $C$ og $T$.

##### Hint
Bruk volumet: $V = \frac{1}{3} \cdot A_{BCT} \cdot d$.

##### Løsning
$$12 = \frac{1}{3} \cdot 3\sqrt{17} \cdot d \quad\Rightarrow\quad d = \frac{12}{\sqrt{17}} = \frac{12\sqrt{17}}{17}$$

### eksamen-2: Trekant, linje og plan
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 4
- poeng: 8
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING

#### a)
Gitt punktene $A(1, 0, 1)$, $B(3, 1, 1)$ og $C(1, 2, 0)$. Bestem arealet av trekant $ABC$.

##### Hint
$A = \frac{1}{2}\left|\overrightarrow{AB} \times \overrightarrow{AC}\right|$.

##### Løsning
$$\overrightarrow{AB} = [2, 1, 0] \qquad \overrightarrow{AC} = [0, 2, -1]$$
$$\overrightarrow{AB} \times \overrightarrow{AC} = [-1, 2, 4] \qquad A = \frac{1}{2}\sqrt{1 + 4 + 16} = \frac{\sqrt{21}}{2}$$

#### b)
Bestem avstanden fra $C$ til linja gjennom $A$ og $B$.

##### Hint
Arealet er også $\frac{1}{2} \cdot |AB| \cdot d$.

##### Løsning
$$\frac{\sqrt{21}}{2} = \frac{1}{2}\sqrt{5} \cdot d \quad\Rightarrow\quad d = \frac{\sqrt{21}}{\sqrt{5}} = \frac{\sqrt{105}}{5}$$

#### c)
$A$, $B$ og $C$ ligger i planet $\alpha$. Lag en parameterframstilling for linja $\ell$ som går gjennom $P(1, -2, 3)$ og står vinkelrett på $\alpha$.

##### Hint
En normalvektor til $\alpha$ er en retningsvektor for $\ell$.

##### Løsning
$$\ell: \begin{cases} x = 1 - t \\ y = -2 + 2t \\ z = 3 + 4t \end{cases}$$

#### d)
En linje $m$ går gjennom $P$, er parallell med $\alpha$ og skjærer $z$-aksen i punktet $D$. Bestem koordinatene til $D$.

##### Hint
$D = (0, 0, s)$. $\overrightarrow{PD}$ må stå vinkelrett på normalvektoren $[-1, 2, 4]$.

##### Løsning
$$\overrightarrow{PD} = [-1, 2, s - 3] \qquad [-1, 2, s - 3] \cdot [-1, 2, 4] = 1 + 4 + 4s - 12 = 4s - 7 = 0$$
$$s = \frac{7}{4} \qquad D = \left(0, 0, \frac{7}{4}\right)$$

## Øvingsoppgaver
### oving-1: Lengde, skalarprodukt og vinkel
- nivå: lett

#### a)
$\vec{u} = [1, 2, 2]$ og $\vec{v} = [3, 0, -4]$. Finn $|\vec{u}|$, $\vec{u} \cdot \vec{v}$ og vinkelen mellom vektorene.

##### Hint
$|\vec{v}| = 5$.

##### Løsning
$$|\vec{u}| = \sqrt{1 + 4 + 4} = 3 \qquad \vec{u} \cdot \vec{v} = 3 + 0 - 8 = -5$$
$$\cos v = \frac{-5}{3 \cdot 5} = -\frac{1}{3} \quad\Rightarrow\quad v \approx 109{,}5^{\circ}$$

### oving-2: Vektorprodukt og areal
- nivå: middels

#### a)
Regn ut $[1, 2, 0] \times [0, 1, 3]$, kontroller at svaret står vinkelrett på begge vektorene, og finn arealet av parallellogrammet de utspenner.

##### Hint
Bruk formelen koordinat for koordinat.

##### Løsning
$$[1, 2, 0] \times [0, 1, 3] = [2 \cdot 3 - 0 \cdot 1,\; 0 \cdot 0 - 1 \cdot 3,\; 1 \cdot 1 - 2 \cdot 0] = [6, -3, 1]$$
Kontroll: $[6, -3, 1] \cdot [1, 2, 0] = 6 - 6 = 0$ og $[6, -3, 1] \cdot [0, 1, 3] = -3 + 3 = 0$.
$$A = \sqrt{36 + 9 + 1} = \sqrt{46}$$

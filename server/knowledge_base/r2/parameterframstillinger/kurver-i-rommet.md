---
tittel: Kurver i planet og rommet
rekkefølge: 1
---
Med en parameter $t$ kan vi beskrive linjer, sirkler og skruelinjer. Hver koordinat er en funksjon av $t$.

## Regler
- **Linje i rommet** (punkt $P_0$, retningsvektor $\vec{r}$): $$(x, y, z) = (x_0 + at,\; y_0 + bt,\; z_0 + ct)$$

  En linje er bestemt av ett punkt $P_0(x_0, y_0, z_0)$ og en retningsvektor $\vec{r} = [a, b, c]$. Du starter i $P_0$ og går $t$ ganger retningsvektoren. Hver verdi av parameteren $t$ gir ett punkt på linja. Positive $t$ går i retningen til $\vec{r}$, og negative $t$ går den andre veien.

  Går linja gjennom to punkter $A$ og $B$, bruker du $A$ som $P_0$ og $\overrightarrow{AB}$ som retningsvektor. Samme linje har mange parameterframstillinger. Du kan bruke et hvilket som helst punkt på linja og en hvilken som helst vektor som er parallell med den.

  Eksempel: Linja gjennom $A(2, -1, 0)$ og $B(4, 0, 3)$ har $\overrightarrow{AB} = [2, 1, 3]$, så

  $$(x, y, z) = (2 + 2t,\; -1 + t,\; 3t)$$

  Kontroll: $t = 0$ gir $A$, og $t = 1$ gir $(4, 0, 3)$, som er $B$.

  Vanlig feil: å bruke koordinatene til $B$ som retningsvektor. Retningsvektoren er $\overrightarrow{AB}$, som du finner ved å trekke koordinatene til $A$ fra koordinatene til $B$.
- **Sirkel** (sentrum $(a, b)$, radius $R$): $$\vec{r}(t) = [a + R\cos t,\; b + R\sin t]$$

  Punktet $[a + R\cos t,\; b + R\sin t]$ ligger alltid i avstand $R$ fra sentrum $(a, b)$. Det ser du ved å regne ut

  $$(x - a)^2 + (y - b)^2 = R^2\cos^2 t + R^2\sin^2 t = R^2$$

  Parameteren $t$ er vinkelen ved sentrum, målt mot klokka fra positiv $x$-retning. Når $t$ går fra $0$ til $2\pi$, går punktet én runde mot klokka.

  Eksempel: Sirkelen med sentrum $(-1, 2)$ og radius $3$ er

  $$\vec{r}(t) = [-1 + 3\cos t,\; 2 + 3\sin t]$$

  For $t = \frac{\pi}{2}$ er punktet i $(-1, 5)$, rett over sentrum.

  Vanlig feil: å lese av sentrum med feil fortegn. I likningen $(x - a)^2 + (y - b)^2 = R^2$ står sentrum med minus, men i parameterframstillingen står det med pluss. Står det ulike tall foran $\cos t$ og $\sin t$, er kurven en ellipse, ikke en sirkel.
- **Skruelinje** (stiger $h$ per omløp, vinkelfart $\omega$): $$\vec{r}(t) = \left[R\cos(\omega t),\; R\sin(\omega t),\; z_0 + \frac{h\,\omega}{2\pi}\,t\right]$$

  En skruelinje er en sirkelbevegelse rundt $z$-aksen som samtidig stiger jevnt. Koordinatene $x$ og $y$ beskriver en sirkel med radius $R$. Vinkelfarten $\omega$ sier hvor mange radianer punktet går rundt per tidsenhet. Koordinaten $z$ vokser lineært fra starthøyden $z_0$.

  Hvorfor står det $\frac{h\,\omega}{2\pi}$? Ett omløp tar tiden $\frac{2\pi}{\omega}$. På den tiden øker $z$ med $\frac{h\,\omega}{2\pi} \cdot \frac{2\pi}{\omega} = h$. Kurven stiger altså $h$ per omløp, slik regelen sier.

  Eksempel: Radius $2$, ett omløp på $4$ sekunder, stigning $3$ per omløp og $z_0 = 0$. Da er $\omega = \frac{2\pi}{4} = \frac{\pi}{2}$, og $z$-koordinaten blir $\frac{3 \cdot \frac{\pi}{2}}{2\pi}\,t = \frac{3}{4}t$:

  $$\vec{r}(t) = \left[2\cos\left(\frac{\pi}{2}t\right),\; 2\sin\left(\frac{\pi}{2}t\right),\; \frac{3}{4}t\right]$$

  Kontroll: $t = 4$ gir $(2, 0, 3)$. Det er rett over startpunktet $(2, 0, 0)$, $3$ høyere.

  Vanlig feil: å skrive $h\,t$ som $z$-koordinat. Da stiger kurven $h$ per tidsenhet, ikke per omløp.

## Nøkkelpunkter
- Et punkt ligger på kurven bare hvis samme $t$ passer i alle koordinatene.

  Hver verdi av $t$ gir ett bestemt punkt på kurven. Et punkt ligger derfor på kurven bare hvis én og samme $t$ gir alle koordinatene. At hver koordinat for seg kan treffes, er ikke nok.

  Slik gjør du det: Finn $t$ fra den enkleste koordinaten. Sett denne $t$ inn i de andre koordinatene. Stemmer alle, ligger punktet på kurven.

  Eksempel: Linja er $(x, y, z) = (1 + 2t,\; 3 - t,\; 4t)$. Ligger $(5, 1, 8)$ på linja? $1 + 2t = 5$ gir $t = 2$. Da er $y = 3 - 2 = 1$ og $z = 8$. Alle stemmer, så punktet ligger på linja. For $(5, 1, 6)$ gir samme $t = 2$ at $z = 8 \neq 6$, så det punktet ligger ikke på linja.

  I en skruelinje er det lurt å finne $t$ fra $z$-koordinaten. Den er lineær og gir bare én $t$, mens $\cos$ og $\sin$ gir mange.

  Vanlig feil: å finne en $t$ fra hver koordinat og godta punktet uten å sjekke at verdiene er like.
- I en skruelinje er projeksjonen ned i $xy$-planet en sirkel. Tiden for ett omløp er $\frac{2\pi}{\omega}$.

  Ser du bort fra $z$-koordinaten, står det $[R\cos(\omega t),\; R\sin(\omega t)]$. Det er en sirkel om origo med radius $R$, fordi $x^2 + y^2 = R^2$. Sett ovenfra ser skruelinjen altså ut som en sirkel.

  Ett omløp er fullført når vinkelen $\omega t$ har økt med $2\pi$. Det skjer etter tiden $\frac{2\pi}{\omega}$. Bruk omløpstiden når du skal finne hvor mye kurven stiger per omløp, eller når punktet er rett over startpunktet igjen.

  Eksempel: $\vec{r}(t) = \left[4\cos\left(\frac{\pi}{6}t\right),\; 4\sin\left(\frac{\pi}{6}t\right),\; 0{,}5t\right]$. Projeksjonen er en sirkel med radius $4$. Ett omløp tar

  $$\frac{2\pi}{\frac{\pi}{6}} = 2\pi \cdot \frac{6}{\pi} = 12$$

  På den tiden stiger punktet $0{,}5 \cdot 12 = 6$.

  Vanlig feil: å tro at omløpstiden er $\omega$ eller $2\pi \cdot \omega$. Tenk på enhetene: $\omega$ er radianer per tidsenhet, og du skal finne tiden det tar å gå $2\pi$ radianer.
- Høyden over bakken er $z$-koordinaten når bakken er $xy$-planet.

  Når bakken er $xy$-planet, er høyden over bakken avstanden fra punktet rett ned til planet. Den avstanden er $z$-koordinaten. Du trenger ikke $x$ og $y$ for å finne høyden.

  Bruk $z(t)$ for alle spørsmål om høyde. Sett inn en verdi for $t$ for å finne høyden ved den tiden. Løs en likning i $z(t)$ for å finne når punktet er i en gitt høyde. Det høyeste punktet finner du der $z'(t) = 0$.

  Eksempel: $\vec{r}(t) = [2t,\; 3t,\; 1 + 4t - t^2]$. Ved $t = 1$ er høyden $z(1) = 1 + 4 - 1 = 4$. Toppen er der $z'(t) = 4 - 2t = 0$, altså ved $t = 2$, med høyden $z(2) = 5$. Høyden er $4$ når

  $$1 + 4t - t^2 = 4 \quad\Rightarrow\quad t^2 - 4t + 3 = 0 \quad\Rightarrow\quad t = 1 \;\text{ eller }\; t = 3$$

  Vanlig feil: å bruke $|\vec{r}(t)|$ som høyde. Det er avstanden til origo, og den tar med den vannrette avstanden også.

## Eksamensoppgaver
### eksamen-1: En bil i et parkeringshus
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING

#### a)
En bil kjører opp en spiralformet rampe i et parkeringshus. Posisjonen etter $t$ sekunder er
$$\vec{r}(t) = \left[6\cos\left(\frac{\pi}{8}t\right),\; 6\sin\left(\frac{\pi}{8}t\right),\; 1 + \frac{1}{4}t\right], \quad t \in [0, 32]$$
der bakken er $xy$-planet og enheten er meter. Hvor høyt over bakken er bilen etter 8 sekunder?

##### Hint
Høyden er $z$-koordinaten.

##### Løsning
$$z(8) = 1 + \frac{8}{4} = 3$$
Bilen er 3 m over bakken.

#### b)
Bestem fartsvektoren $\vec{v}(t)$ og farten etter 10 sekunder.

##### Hint
Deriver hver koordinat. Bruk at $\sin^2 + \cos^2 = 1$.

##### Løsning
$$\vec{v}(t) = \left[-\frac{3\pi}{4}\sin\left(\frac{\pi}{8}t\right),\; \frac{3\pi}{4}\cos\left(\frac{\pi}{8}t\right),\; \frac{1}{4}\right]$$
$$|\vec{v}(t)| = \sqrt{\frac{9\pi^2}{16} + \frac{1}{16}} = \frac{\sqrt{9\pi^2 + 1}}{4} \approx 2{,}37$$
Farten er konstant, omtrent 2,37 m/s, også etter 10 sekunder.

#### c)
Gjør nødvendige antakelser og bestem en mulig avstand mellom etasjene.

##### Hint
Hvor mye stiger bilen på ett omløp?

##### Løsning
Ett omløp tar $\frac{2\pi}{\frac{\pi}{8}} = 16$ sekunder. På den tiden stiger bilen $16 \cdot \frac{1}{4} = 4$ m. Antar vi at rampen går én runde mellom hver etasje, er det 4 m mellom etasjene.

## Øvingsoppgaver
### oving-1: Linje gjennom to punkter i rommet
- nivå: lett

#### a)
Finn en parameterframstilling for linja gjennom $A(1, 0, 2)$ og $B(3, -1, 5)$, og avgjør om $(5, -2, 8)$ ligger på linja.

##### Hint
Bruk $\overrightarrow{AB}$ som retningsvektor.

##### Løsning
$$\overrightarrow{AB} = [2, -1, 3] \qquad (x, y, z) = (1 + 2t,\; -t,\; 2 + 3t)$$
$1 + 2t = 5$ gir $t = 2$. Da er $y = -2$ og $z = 8$. Punktet ligger på linja.

### oving-2: Sirkelbevegelse
- nivå: middels

#### a)
Et punkt beveger seg langs $\vec{r}(t) = [3 + 2\cos t,\; 1 + 2\sin t]$. Hvilken kurve er dette, og hvor er punktet ved $t = \frac{\pi}{2}$?

##### Hint
Regn ut $(x - 3)^2 + (y - 1)^2$.

##### Løsning
$$(x - 3)^2 + (y - 1)^2 = 4\cos^2 t + 4\sin^2 t = 4$$
Det er en sirkel med sentrum $(3, 1)$ og radius 2. Ved $t = \frac{\pi}{2}$ er punktet i $(3, 3)$.

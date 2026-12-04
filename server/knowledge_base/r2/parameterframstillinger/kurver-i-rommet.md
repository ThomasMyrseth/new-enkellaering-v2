---
tittel: Kurver i planet og rommet
rekkefølge: 1
---
Med en parameter $t$ kan vi beskrive linjer, sirkler og skruelinjer. Hver koordinat er en funksjon av $t$.

## Regler
- **Linje i rommet** (punkt $P_0$, retningsvektor $\vec{r}$): $$(x, y, z) = (x_0 + at,\; y_0 + bt,\; z_0 + ct)$$
- **Sirkel** (sentrum $(a, b)$, radius $R$): $$\vec{r}(t) = [a + R\cos t,\; b + R\sin t]$$
- **Skruelinje** (stiger $h$ per omløp, vinkelfart $\omega$): $$\vec{r}(t) = \left[R\cos(\omega t),\; R\sin(\omega t),\; z_0 + \frac{h\,\omega}{2\pi}\,t\right]$$

## Nøkkelpunkter
- Et punkt ligger på kurven bare hvis samme $t$ passer i alle koordinatene.
- I en skruelinje er projeksjonen ned i $xy$-planet en sirkel. Tiden for ett omløp er $\frac{2\pi}{\omega}$.
- Høyden over bakken er $z$-koordinaten når bakken er $xy$-planet.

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

---
tittel: Fart og akselerasjon
rekkefølge: 2
---
Den deriverte av posisjonsvektoren er fartsvektoren, og den deriverte av fartsvektoren er akselerasjonsvektoren. Banefarten er lengden av fartsvektoren.

## Regler
- **Fartsvektor**: $$\vec{v}(t) = \vec{r}\,'(t) = [x'(t),\; y'(t),\; z'(t)]$$

  Fartsvektoren får du ved å derivere hver koordinat i posisjonsvektoren $\vec{r}(t)$ for seg. Den forteller hvor fort og i hvilken retning punktet beveger seg ved tiden $t$. Fartsvektoren er alltid tangent til banen og peker i bevegelsesretningen.

  Hvorfor: Over et kort tidsrom $h$ flytter punktet seg $\vec{r}(t + h) - \vec{r}(t)$. Deler du på $h$ og lar $h \to 0$, får du den deriverte. Grensen tas koordinat for koordinat.

  Eksempel: $\vec{r}(t) = [3t,\; t^2,\; 5 - 2t]$ gir

  $$\vec{v}(t) = [3,\; 2t,\; -2] \qquad \vec{v}(3) = [3,\; 6,\; -2]$$

  Vanlig feil: å glemme kjerneregelen. Den deriverte av $6\sin\left(\frac{\pi}{12}t\right)$ er $6 \cdot \frac{\pi}{12}\cos\left(\frac{\pi}{12}t\right) = \frac{\pi}{2}\cos\left(\frac{\pi}{12}t\right)$, ikke $6\cos\left(\frac{\pi}{12}t\right)$.
- **Banefart**: $$v(t) = |\vec{v}(t)| = \sqrt{x'(t)^2 + y'(t)^2 + z'(t)^2}$$

  Banefarten $v(t)$ er lengden av fartsvektoren. Den er et tall med enhet, for eksempel m/s, og sier hvor fort punktet beveger seg langs banen. Retningen er ikke med. Formelen er lengdeformelen for vektorer brukt på $\vec{v}(t)$, altså Pytagoras i tre dimensjoner.

  Spør oppgaven etter «farten», er det som regel banefarten. Bruk den også når du skal finne når farten er størst eller minst.

  Eksempel: $\vec{v}(t) = [3,\; 2t,\; -2]$ gir

  $$v(3) = \sqrt{3^2 + 6^2 + (-2)^2} = \sqrt{9 + 36 + 4} = \sqrt{49} = 7$$

  Vanlig feil: å regne ut lengden av posisjonsvektoren $\vec{r}(t)$ i stedet. $|\vec{r}(t)|$ er avstanden til origo, ikke farten. En annen feil er å legge sammen koordinatene uten å kvadrere dem.
- **Akselerasjonsvektor**: $$\vec{a}(t) = \vec{v}\,'(t) = \vec{r}\,''(t)$$

  Akselerasjonsvektoren er den deriverte av fartsvektoren, altså den andrederiverte av posisjonsvektoren. Den beskriver hvordan fartsvektoren endrer seg. Det gjelder både når farten øker eller minker, og når retningen endrer seg.

  Ved et kast uten luftmotstand er $\vec{a} = [0, 0, -9{,}8]$. Tyngdekraften trekker bare nedover, så bare $z$-koordinaten har akselerasjon.

  Eksempel: $\vec{v}(t) = [3,\; 2t,\; -2]$ gir $\vec{a}(t) = [0,\; 2,\; 0]$. Akselerasjonen er konstant, og bare farten i $y$-retningen endrer seg.

  Vanlig feil: å derivere banefarten $v(t)$ og kalle det akselerasjonen. $|\vec{a}(t)|$ er som regel ikke lik $v'(t)$. Ved jevn sirkelbevegelse er $v'(t) = 0$, men $\vec{a} \neq \vec{0}$.
- **Kast uten luftmotstand** ($g \approx 9{,}8$): $$z(t) = z_0 + v_{0z}t - 4{,}9t^2$$

  Formelen gir høyden $z(t)$ til et legeme som kastes, når vi ser bort fra luftmotstanden. Her er $z_0$ starthøyden og $v_{0z}$ den loddrette startfarten. Leddet $4{,}9t^2$ er $\frac{1}{2}gt^2$ med $g \approx 9{,}8$.

  Hvorfor: Den eneste akselerasjonen er $-g$ i $z$-retningen. Integrerer du én gang, får du $z'(t) = v_{0z} - 9{,}8t$. Integrerer du en gang til, får du formelen. I $x$- og $y$-retningen er det ingen akselerasjon, så der er farten konstant: $x(t) = x_0 + v_{0x}t$ og $y(t) = y_0 + v_{0y}t$.

  Er startfarten $v_0$ gitt med en vinkel $\alpha$ over bakken, er $v_{0z} = v_0 \sin\alpha$, og den vannrette farten er $v_0 \cos\alpha$.

  Eksempel: En ball kastes fra $2$ m høyde med loddrett startfart $9{,}8$ m/s. Da er $z(t) = 2 + 9{,}8t - 4{,}9t^2$. Toppen nås når $z'(t) = 9{,}8 - 9{,}8t = 0$, altså ved $t = 1$:

  $$z(1) = 2 + 9{,}8 - 4{,}9 = 6{,}9$$

  Ballen når $6{,}9$ m over bakken.

  Vanlig feil: å skrive $9{,}8t^2$ i stedet for $4{,}9t^2$. En annen feil er å bruke hele startfarten $v_0$ som $v_{0z}$ når kastet er skrått.

## Nøkkelpunkter
- Høyeste punkt: der den loddrette farten er null, $z'(t) = 0$.

  Så lenge $z'(t) > 0$, er legemet på vei opp. Når $z'(t) < 0$, er det på vei ned. På toppen skifter $z'(t)$ fortegn, og da er $z'(t) = 0$. Løs denne likningen for $t$, og sett svaret inn i $z(t)$ for å finne høyden.

  Eksempel: $z(t) = 1{,}5 + 7t - 4{,}9t^2$ gir $z'(t) = 7 - 9{,}8t$.

  $$7 - 9{,}8t = 0 \quad\Rightarrow\quad t = \frac{7}{9{,}8} = \frac{5}{7}$$

  $$z\left(\frac{5}{7}\right) = 1{,}5 + 5 - 4{,}9 \cdot \frac{25}{49} = 1{,}5 + 5 - 2{,}5 = 4$$

  Toppen er $4$ m over bakken.

  Vanlig feil: å sette hele fartsvektoren eller banefarten lik null. På toppen beveger legemet seg fortsatt vannrett. Banefarten der er $\sqrt{x'(t)^2 + y'(t)^2}$, og den er ikke null.
- Treffer bakken: løs $z(t) = 0$ og velg den positive løsningen.

  Når bakken er $xy$-planet, er legemet på bakken når høyden er null. Likningen $z(t) = 0$ er her en andregradslikning med to løsninger. Den negative løsningen ligger før kastet startet og har ingen mening i oppgaven. Starter kastet fra bakken, er den ene løsningen $t = 0$, og da velger du den andre.

  Eksempel: Med $z(t) = 1{,}5 + 7t - 4{,}9t^2$ blir likningen $4{,}9t^2 - 7t - 1{,}5 = 0$. Abc-formelen gir

  $$t = \frac{7 \pm \sqrt{49 + 29{,}4}}{9{,}8} \quad\Rightarrow\quad t \approx 1{,}62 \;\text{ eller }\; t \approx -0{,}19$$

  Ballen treffer bakken etter omtrent $1{,}62$ sekunder.

  Vanlig feil: å velge $t = 0$ når kastet starter på bakken. Sjekk også at svaret ligger i definisjonsmengden, hvis oppgaven gir en.
- Avstand langs bakken fra start: bruk bare $x$- og $y$-koordinatene.

  Avstanden langs bakken er den vannrette avstanden. Den måles i $xy$-planet, så $z$-koordinaten skal ikke være med. Starter bevegelsen rett over origo, er avstanden langs bakken ved tiden $t$

  $$\sqrt{x(t)^2 + y(t)^2}$$

  Starter den i $(x_0, y_0, z_0)$, bruker du $\sqrt{(x(t) - x_0)^2 + (y(t) - y_0)^2}$.

  Eksempel: $\vec{r}(t) = [3t,\; 4t,\; 1{,}5 + 7t - 4{,}9t^2]$. Ballen treffer bakken ved $t \approx 1{,}62$. Avstanden langs bakken er da

  $$\sqrt{(3t)^2 + (4t)^2} = 5t \approx 5 \cdot 1{,}618 \approx 8{,}1$$

  Ballen lander omtrent $8{,}1$ m fra startstedet, målt langs bakken.

  Vanlig feil: å ta med $z$-koordinaten. Da får du den skrå avstanden gjennom lufta, ikke avstanden langs bakken. Avstanden er heller ikke det samme som lengden av banen ballen har fulgt.
- Konstant banefart betyr ikke null akselerasjon. Ved sirkelbevegelse peker $\vec{a}$ inn mot sentrum.

  Akselerasjonen måler endring i fartsvektoren, ikke bare i banefarten. Endrer retningen seg, er det akselerasjon, selv om banefarten er konstant. Er banefarten konstant, står $\vec{a}$ vinkelrett på $\vec{v}$. Det ser du ved å derivere $\vec{v} \cdot \vec{v} = v^2$, som er konstant. Det gir $2\,\vec{v} \cdot \vec{a} = 0$.

  Eksempel: Sirkelbevegelse med radius $3$ og vinkelfart $2$:

  $$\vec{r}(t) = [3\cos 2t,\; 3\sin 2t] \qquad \vec{v}(t) = [-6\sin 2t,\; 6\cos 2t] \qquad \vec{a}(t) = [-12\cos 2t,\; -12\sin 2t]$$

  Banefarten er $\sqrt{36\sin^2 2t + 36\cos^2 2t} = 6$, altså konstant. Likevel er $\vec{a}(t) = -4\,\vec{r}(t)$. Akselerasjonen peker fra punktet rett inn mot sentrum i origo, og $|\vec{a}| = 12$.

  Vanlig feil: å derivere banefarten $v(t) = 6$, få $0$ og konkludere med at akselerasjonen er null. Akselerasjonen finner du ved å derivere fartsvektoren.

## Eksamensoppgaver
### eksamen-2: Et hjørnespark
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING

#### a)
En ball blir sparket fra hjørnet av en fotballbane. Posisjonen etter $t$ sekunder er
$$\vec{r}(t) = \left[4t,\; 12t,\; 6t - 4{,}9t^2\right]$$
med meter som enhet og origo i hjørnet. Hvor stor er farten idet ballen blir sparket?

##### Hint
Finn $\vec{v}(0)$ og lengden av den.

##### Løsning
$$\vec{v}(t) = [4,\; 12,\; 6 - 9{,}8t] \qquad |\vec{v}(0)| = \sqrt{16 + 144 + 36} = \sqrt{196} = 14$$
Farten er 14 m/s.

#### b)
Hvor langt fra hjørnet er ballen når den treffer bakken igjen?

##### Hint
Løs $6t - 4{,}9t^2 = 0$.

##### Løsning
$$t(6 - 4{,}9t) = 0 \quad\Rightarrow\quad t = \frac{6}{4{,}9} \approx 1{,}22$$
$$\sqrt{(4t)^2 + (12t)^2} = t\sqrt{160} \approx 1{,}22 \cdot 12{,}65 \approx 15{,}5$$
Ballen treffer bakken omtrent 15,5 m fra hjørnet.

#### c)
Hvor stor er farten når ballen er på sitt høyeste, og hvor høyt er den da?

##### Hint
Det høyeste punktet er der $z'(t) = 0$.

##### Løsning
$$6 - 9{,}8t = 0 \quad\Rightarrow\quad t = \frac{6}{9{,}8} \approx 0{,}612$$
$$|\vec{v}| = \sqrt{16 + 144 + 0} = \sqrt{160} \approx 12{,}6 \qquad z(0{,}612) \approx 1{,}84$$
Farten er omtrent 12,6 m/s, og ballen er omtrent 1,8 m over bakken.

### eksamen-3: Nødlanding på en motorvei
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 22
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Et småfly nødlander på en motorvei i $xy$-planet. Posisjonen $t$ sekunder etter at nødlandingen starter er
$$\vec{r}(t) = \left[40t - t^2,\; 6\sin\left(\frac{\pi}{12}t\right),\; 72\left(1 - \frac{t}{12}\right)^2\right], \quad t \in [0, 12]$$
med meter som enhet. Hvor høyt over veien er flyet etter 3 sekunder?

##### Hint
Sett inn $t = 3$ i $z$-koordinaten.

##### Løsning
$$z(3) = 72\left(1 - \frac{3}{12}\right)^2 = 72 \cdot \frac{9}{16} = 40{,}5$$
Flyet er 40,5 m over veien.

#### b)
Bestem banefarten idet flyet lander.

##### Hint
Flyet lander når $z(t) = 0$, altså ved $t = 12$.

##### Løsning
$$\vec{v}(t) = \left[40 - 2t,\; \frac{\pi}{2}\cos\left(\frac{\pi}{12}t\right),\; -12\left(1 - \frac{t}{12}\right)\right]$$
$$\vec{v}(12) = \left[16,\; -\frac{\pi}{2},\; 0\right] \qquad |\vec{v}(12)| = \sqrt{256 + \frac{\pi^2}{4}} \approx 16{,}1$$
Banefarten er omtrent 16,1 m/s.

#### c)
Når under nødlandingen er banefarten 30 m/s?

##### Hint
Løs $|\vec{v}(t)| = 30$ med CAS for $t \in [0, 12]$.

##### Løsning
CAS gir $t \approx 5{,}37$. Banefarten er 30 m/s omtrent 5,4 sekunder etter at nødlandingen starter.

## Øvingsoppgaver
### oving-3: Konstant fart, men akselerasjon
- nivå: vanskelig

#### a)
La $\vec{r}(t) = [\cos 2t,\; \sin 2t,\; t]$. Vis at banefarten er konstant, og at akselerasjonen alltid står vinkelrett på fartsvektoren.

##### Hint
Regn ut $|\vec{v}(t)|$ og $\vec{v}(t) \cdot \vec{a}(t)$.

##### Løsning
$$\vec{v}(t) = [-2\sin 2t,\; 2\cos 2t,\; 1] \qquad |\vec{v}(t)| = \sqrt{4\sin^2 2t + 4\cos^2 2t + 1} = \sqrt{5}$$
$$\vec{a}(t) = [-4\cos 2t,\; -4\sin 2t,\; 0]$$
$$\vec{v} \cdot \vec{a} = 8\sin 2t\cos 2t - 8\cos 2t\sin 2t + 0 = 0$$
Banefarten er konstant lik $\sqrt{5}$, og $\vec{a} \perp \vec{v}$ for alle $t$.

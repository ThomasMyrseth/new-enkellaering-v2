---
tittel: Bevegelse og fart
rekkefølge: 2
---
Når parameteren er tiden, beskriver parameterframstillingen hvor et objekt er ved hvert tidspunkt. Den deriverte av posisjonen er fartsvektoren, og lengden av den er banefarten.

## Regler
- **Posisjonsvektor**: $$\vec{r}(t) = [x(t),\; y(t)]$$

  $\vec{r}(t)$ er vektoren fra origo til objektet ved tidspunktet $t$. Koordinatene $x(t)$ og $y(t)$ er funksjoner av tiden, og de trenger ikke være lineære. Alle punktene $(x(t), y(t))$ til sammen danner banen, altså kurven objektet følger.

  Eksempel: En ball kastes med $\vec{r}(t) = [3t,\; 4t - 5t^2]$, med meter og sekunder som enheter. Ved $t = 0{,}5$ er ballen i $(1{,}5;\; 0{,}75)$. Den lander når $y(t) = t(4 - 5t) = 0$, altså ved $t = 0{,}8$. Da er $x = 3 \cdot 0{,}8 = 2{,}4$, så ballen lander $2{,}4$ m unna.

  Vanlig feil: å tro at grafen til $y(t)$ mot $t$ er banen. Banen tegner du ved å plotte punktene $(x(t), y(t))$.
- **Fartsvektor**: $$\vec{v}(t) = \vec{r}\,'(t) = [x'(t),\; y'(t)]$$

  Fartsvektoren er endringen i posisjon per tidsenhet. Du deriverer hver koordinat for seg. Vektoren peker i den retningen objektet beveger seg, og den ligger langs tangenten til banen. Hver koordinat er farten i den retningen.

  Eksempel: $\vec{r}(t) = [3t,\; 4t - 5t^2]$ gir

  $$\vec{v}(t) = [3,\; 4 - 10t]$$

  Ved $t = 0$ er $\vec{v} = [3, 4]$, så ballen går skrått oppover. Ved $t = 0{,}4$ er $\vec{v} = [3, 0]$. Da går ballen vannrett og er på det høyeste.

  Vanlig feil: å derivere bare den ene koordinaten, eller å derivere lengden av $\vec{r}(t)$.
- **Banefart**: $$v(t) = \left|\vec{v}(t)\right| = \sqrt{x'(t)^2 + y'(t)^2}$$

  Banefarten er hvor fort objektet beveger seg langs banen, uten retning. Den er lengden av fartsvektoren. Koordinatene $x'(t)$ og $y'(t)$ står vinkelrett på hverandre, så lengden finner du med Pytagoras. Banefarten er et tall, ikke en vektor.

  Eksempel: Med $\vec{v}(t) = [3,\; 4 - 10t]$ er

  $$v(0) = \sqrt{3^2 + 4^2} = 5 \qquad v(0{,}4) = \sqrt{3^2 + 0^2} = 3$$

  Ballen har farten 5 m/s når den kastes, og 3 m/s på toppen.

  Vanlig feil: å legge sammen koordinatene, $3 + 4 = 7$. En annen feil er å regne ut $\left|\vec{r}(t)\right|$. Det er avstanden til origo, ikke farten.
- **Møte** (to objekter er på samme sted til samme tid): $$\vec{r}_1(t) = \vec{r}_2(t)$$

  To objekter møtes når de er i samme punkt ved samme tidspunkt. Derfor bruker du den samme $t$ i begge posisjonsvektorene. Både $x$-koordinatene og $y$-koordinatene må være like.

  Slik gjør du det: løs $x_1(t) = x_2(t)$ for $t$. Sjekk så om den samme $t$ gir $y_1(t) = y_2(t)$.

  Eksempel: $\vec{r}_1(t) = [1 + 2t,\; 3t]$ og $\vec{r}_2(t) = [7 - t,\; 2 + 2t]$. $1 + 2t = 7 - t$ gir $t = 2$. Da er $y_1 = 6$ og $y_2 = 2 + 4 = 6$. Objektene møtes i $(5, 6)$ ved $t = 2$.

  Vanlig feil: å bruke ulike parametere $t$ og $s$. Da finner du bare hvor banene krysser hverandre, ikke om objektene møtes.

## Nøkkelpunkter
- For en rettlinjet bevegelse med konstant fart er retningsvektoren fartsvektoren når $t$ er tiden.

  Bevegelsen er $\vec{r}(t) = \overrightarrow{OP_0} + t\,\vec{v}$. Deriverer du, forsvinner det konstante leddet, og $\vec{r}\,'(t) = \vec{v}$. Retningsvektoren forteller altså hvor langt objektet flytter seg per tidsenhet, og lengden er banefarten.

  Eksempel: $\vec{r}(t) = [1 - 3t,\; 2 + 4t]$ med km og timer har fartsvektor $[-3, 4]$ og fart $\sqrt{9 + 16} = 5$ km per time.

  Er bare retningen og farten gitt, må du skalere retningsvektoren. Retning $[1, 1]$ og fart 10 gir

  $$\vec{v} = \frac{10}{\sqrt{2}}[1, 1] = \left[5\sqrt{2},\; 5\sqrt{2}\right]$$

  Vanlig feil: å bruke en retningsvektor med feil lengde som fartsvektor. Da blir tidspunktene feil.
- Banene kan krysse hverandre uten at objektene møtes. De møtes bare når de er i krysningspunktet samtidig.

  Banen er alle punktene objektet er innom, uansett tid. Når to baner krysser hverandre, har hvert objekt vært i krysningspunktet, men kanskje ved ulike tidspunkter.

  Slik gjør du det: finn krysningspunktet med ulike parametere $t$ og $s$. Sammenlign så tidene. Er $t = s$, møtes objektene.

  Eksempel: $\vec{r}_1(t) = [t,\; t]$ og $\vec{r}_2(s) = [4 - s,\; 1 + s]$. Likningene $t = 4 - s$ og $t = 1 + s$ gir $t = 2{,}5$ og $s = 1{,}5$. Banene krysser i $(2{,}5;\; 2{,}5)$. Objekt 2 er der ved tiden $1{,}5$ og objekt 1 ved tiden $2{,}5$. De møtes ikke.

  Vanlig feil: å konkludere med kollisjon bare fordi banene krysser hverandre.
- Minste avstand mellom et objekt og et punkt: minimer $\left|\vec{r}(t) - \overrightarrow{OQ}\right|^2$, så slipper du kvadratroten.

  Avstanden $d(t)$ er en kvadratrot. Kvadratroten er voksende, så $d(t)$ og $d(t)^2$ er minst for den samme $t$. Det er mye enklere å derivere $d(t)^2$, som er et polynom.

  Slik gjør du det: regn ut differansevektoren $\vec{r}(t) - \overrightarrow{OQ}$, skriv opp kvadratet av lengden, deriver, og sett lik 0. Ta kvadratroten til slutt.

  Eksempel: $\vec{r}(t) = [t,\; 2t]$ og $Q = (5, 0)$. Differansevektoren er $[t - 5,\; 2t]$:

  $$d(t)^2 = (t - 5)^2 + 4t^2 = 5t^2 - 10t + 25$$

  Den deriverte $10t - 10 = 0$ gir $t = 1$. Da er $d^2 = 20$, så den minste avstanden er $\sqrt{20} = 2\sqrt{5}$.

  Vanlig feil: å glemme kvadratroten til slutt og svare 20.
- 1 knop er 1852 meter per time. Fra km per time til knop: del på 1,852.

  En knop er én nautisk mil per time, og en nautisk mil er 1852 meter. Altså er 1 knop det samme som $1{,}852$ km per time. Siden en knop er mer enn en km per time, blir tallet i knop mindre enn tallet i km per time.

  Slik gjør du det: fra km per time til knop deler du på $1{,}852$. Fra knop til km per time ganger du med $1{,}852$.

  Eksempel:

  $$\frac{20}{1{,}852} \approx 10{,}8 \qquad 15 \cdot 1{,}852 = 27{,}78$$

  20 km per time er omtrent $10{,}8$ knop, og 15 knop er $27{,}78$ km per time.

  Vanlig feil: å gange når du skal dele. Sjekk at svaret i knop er mindre enn i km per time.

## Eksamensoppgaver
### eksamen-2: Fiskebåt, fyr og fiskestim
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 4
- poeng: 8
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: banefart, fartsvektor, mote, posisjonsvektor

#### a)
Posisjonen til en fiskebåt $t$ timer etter at den drar fra land er $\vec{r}(t) = [2 + 6t,\; 1 + 8t]$, med kilometer som enhet langs aksene. Bestem farten til båten i knop.

##### Hint
Fartsvektoren er $[6, 8]$ km per time. 1 knop er 1,852 km per time.

##### Løsning
$$v = \sqrt{6^2 + 8^2} = 10 \text{ km per time}$$
$$\frac{10}{1{,}852} \approx 5{,}40$$
Båten holder omtrent 5,4 knop.

##### Svar
tall: 5,4 ± 0,05

#### b)
Et fyr står i punktet $(9, 3)$. Bestem den minste avstanden mellom båten og fyret.

##### Hint
Minimer $d(t)^2 = (6t - 7)^2 + (8t - 2)^2$.

##### Løsning
$$\frac{d}{dt}\left((6t - 7)^2 + (8t - 2)^2\right) = 12(6t - 7) + 16(8t - 2) = 200t - 116 = 0 \quad\Rightarrow\quad t = 0{,}58$$
$$d(0{,}58) = \sqrt{(-3{,}52)^2 + 2{,}64^2} = \sqrt{19{,}36} = 4{,}4$$
Den minste avstanden er 4,4 km.

##### Svar
tall: 4,4 ± 0,05

#### c)
En fiskestim er i punktet $(-1, -3)$ ved $t = 0$ og svømmer med hastigheten $[9, 13]$ km per time. Vil fiskebåten treffe stimen?

##### Hint
Stimen har posisjonen $[-1 + 9t,\; -3 + 13t]$. Finnes det en $t$ der båt og stim er på samme sted?

##### Løsning
$$2 + 6t = -1 + 9t \quad\Rightarrow\quad t = 1$$
For $t = 1$ er båten i $(8, 9)$ og stimen i $(8, 10)$. Andrekoordinatene er ulike, så båten treffer ikke stimen.

#### d)
En annen båt er i $(-4, 1)$ ved $t = 0$ og holder konstant fart i retningen $[1, 1]$. Hvor stor fart må den holde for å treffe stimen?

##### Hint
Finn punktet der linja gjennom $(-4, 1)$ med retning $[1, 1]$ krysser banen til stimen, og når stimen er der.

##### Løsning
$$-4 + k = -1 + 9t \qquad 1 + k = -3 + 13t$$
CAS gir $t = \frac{7}{4}$ og $k = \frac{75}{4}$. Båten må tilbakelegge $\frac{75}{4}\sqrt{2}$ km på $\frac{7}{4}$ timer:
$$v = \frac{\frac{75}{4}\sqrt{2}}{\frac{7}{4}} = \frac{75\sqrt{2}}{7} \approx 15{,}2$$
Båten må holde omtrent 15,2 km per time, det vil si omtrent 8,2 knop.

##### Svar
[fart (km per time)] tall: 15,2 ± 0,1

## Øvingsoppgaver
### oving-3: Minste avstand mellom to skip
- nivå: vanskelig
- regel: mote, posisjonsvektor

#### a)
To skip har posisjonene $\vec{r}_A(t) = [2t,\; 1 + t]$ og $\vec{r}_B(t) = [8 - t,\; 3t - 2]$, med km og timer som enheter. Avgjør om skipene kolliderer, og finn den minste avstanden mellom dem.

##### Hint
Se på differansevektoren $\vec{r}_B(t) - \vec{r}_A(t)$ og minimer kvadratet av lengden.

##### Løsning
$x$-koordinatene er like når $2t = 8 - t$, altså $t = \frac{8}{3}$. Da er $y_A = \frac{11}{3}$ og $y_B = 6$, så skipene kolliderer ikke.
$$\vec{d}(t) = [8 - 3t,\; 2t - 3] \qquad |\vec{d}|^2 = (8 - 3t)^2 + (2t - 3)^2$$
$$\frac{d}{dt}|\vec{d}|^2 = -6(8 - 3t) + 4(2t - 3) = 26t - 60 = 0 \quad\Rightarrow\quad t = \frac{30}{13}$$
$$\vec{d}\left(\frac{30}{13}\right) = \left[\frac{14}{13}, \frac{21}{13}\right] \qquad |\vec{d}| = \frac{7\sqrt{13}}{13} \approx 1{,}94$$
Den minste avstanden er omtrent 1,94 km.

## Flervalg
### flervalg-1
- regel: posisjonsvektor

Et objekt har posisjonsvektoren $\vec{r}(t) = \left[1 + 2t,\; t^2\right]$. Hvor er objektet ved $t = 3$?

- [x] $(7, 9)$
  Riktig. $x(3) = 1 + 6 = 7$ og $y(3) = 3^2 = 9$.
- [ ] $(2, 6)$
  Det er fartsvektoren $\vec{v}(3) = [2, 2t] = [2, 6]$. Posisjonen finner du ved å sette $t = 3$ inn i $\vec{r}(t)$.
- [ ] $(6, 9)$
  Du har glemt konstantleddet 1 i $x(t)$. $x(3) = 1 + 2 \cdot 3 = 7$.
- [ ] $(9, 7)$
  Du har byttet om koordinatene. $x$-koordinaten står først.

### flervalg-2
- regel: fartsvektor

Hva er fartsvektoren til $\vec{r}(t) = \left[t^2,\; 3t - 1\right]$?

- [x] $\vec{v}(t) = [2t,\; 3]$
  Riktig. Deriver hver koordinat for seg: $\left(t^2\right)' = 2t$ og $(3t - 1)' = 3$.
- [ ] $\vec{v}(t) = [2t,\; 3t - 1]$
  Du har derivert bare førstekoordinaten. Begge koordinatene skal deriveres.
- [ ] $\vec{v}(t) = [t^2,\; 3]$
  Du har derivert bare andrekoordinaten. Begge koordinatene skal deriveres.
- [ ] $\vec{v}(t) = [2,\; 0]$
  Du har derivert to ganger. Det gir akselerasjonen. Fartsvektoren er den første deriverte.

### flervalg-3
- regel: banefart

Et objekt har posisjonsvektoren $\vec{r}(t) = \left[3t,\; 2t^2\right]$. Hva er banefarten ved $t = 1$?

- [x] $5$
  Riktig. $\vec{v}(t) = [3, 4t]$, så $\vec{v}(1) = [3, 4]$ og $v(1) = \sqrt{9 + 16} = 5$.
- [ ] $7$
  Du har lagt sammen koordinatene, $3 + 4$. Banefarten er lengden $\sqrt{3^2 + 4^2}$.
- [ ] $25$
  $25 = 3^2 + 4^2$. Du har glemt kvadratroten.
- [ ] $\sqrt{13}$
  Det er $\left|\vec{r}(1)\right| = |[3, 2]|$, avstanden til origo. Banefarten er lengden av fartsvektoren.

### flervalg-4
- regel: mote

To objekter har posisjonene $\vec{r}_1(t) = [2t,\; t + 1]$ og $\vec{r}_2(t) = [6 - t,\; 3t - 3]$. Møtes de?

- [x] Ja, ved $t = 2$ i punktet $(4, 3)$.
  Riktig. $2t = 6 - t$ gir $t = 2$. Da er $y_1 = 3$ og $y_2 = 3$, så begge koordinatene er like samtidig.
- [ ] Nei, fordi fartsvektorene $[2, 1]$ og $[-1, 3]$ er ulike.
  Objekter med ulik fart kan godt møtes. Det som teller, er om de er på samme sted til samme tid.
- [ ] Ja, ved $t = 2$ i punktet $(2, 4)$.
  Du har byttet om koordinatene. $\vec{r}_1(2) = [4, 3]$.
- [ ] Nei, fordi $x$-likningen og $y$-likningen gir ulike $t$.
  Sjekk utregningen: $2t = 6 - t$ gir $t = 2$, og $t + 1 = 3t - 3$ gir også $t = 2$.

### flervalg-5
- regel: mote

Skip A har posisjonen $\vec{r}_A(t) = [t,\; t]$ og skip B har $\vec{r}_B(t) = [5 - t,\; 2]$. Kolliderer skipene?

- [x] Nei. Banene krysser i $(2, 2)$, men A er der ved $t = 2$ og B ved $t = 3$.
  Riktig. Et møte krever $\vec{r}_A(t) = \vec{r}_B(t)$ med samme $t$. $t = 5 - t$ og $t = 2$ kan ikke stemme samtidig.
- [ ] Ja, fordi banene krysser hverandre i $(2, 2)$.
  At banene krysser, er ikke nok. Skipene må være i krysningspunktet samtidig.
- [ ] Ja, fordi $t = 2$ for A og $s = 3$ for B gir samme punkt.
  Med ulike parametere finner du bare hvor banene krysser. Tiden er den samme for begge skipene, så du må bruke samme $t$.
- [ ] Nei, fordi banene aldri krysser hverandre.
  Banene krysser i $(2, 2)$: A er der ved $t = 2$ og B ved $t = 3$. Skipene kolliderer ikke fordi de kommer dit til ulik tid.

### flervalg-6
- regel: banefart

En båt har banefart $18{,}52$ km per time. Hvor mange knop er det? (1 knop er $1{,}852$ km per time.)

- [x] $10$ knop
  Riktig. Fra km per time til knop deler du på $1{,}852$: $\frac{18{,}52}{1{,}852} = 10$.
- [ ] Omtrent $34{,}3$ knop
  Du har ganget i stedet for å dele. Svaret i knop skal være mindre enn i km per time.
- [ ] $18{,}52$ knop
  Knop og km per time er ulike enheter. Du må dele på $1{,}852$.
- [ ] $1{,}852$ knop
  $1{,}852$ er omregningsfaktoren, ikke svaret. Del farten på den: $\frac{18{,}52}{1{,}852}$.

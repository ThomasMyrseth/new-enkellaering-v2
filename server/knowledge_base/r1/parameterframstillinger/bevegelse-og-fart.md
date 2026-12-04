---
tittel: Bevegelse og fart
rekkefølge: 2
---
Når parameteren er tiden, beskriver parameterframstillingen hvor et objekt er ved hvert tidspunkt. Den deriverte av posisjonen er fartsvektoren, og lengden av den er banefarten.

## Regler
- **Posisjonsvektor**: $$\vec{r}(t) = [x(t),\; y(t)]$$
- **Fartsvektor**: $$\vec{v}(t) = \vec{r}\,'(t) = [x'(t),\; y'(t)]$$
- **Banefart**: $$v(t) = \left|\vec{v}(t)\right| = \sqrt{x'(t)^2 + y'(t)^2}$$
- **Møte** (to objekter er på samme sted til samme tid): $$\vec{r}_1(t) = \vec{r}_2(t)$$

## Nøkkelpunkter
- For en rettlinjet bevegelse med konstant fart er retningsvektoren fartsvektoren når $t$ er tiden.
- Banene kan krysse hverandre uten at objektene møtes. De møtes bare når de er i krysningspunktet samtidig.
- Minste avstand mellom et objekt og et punkt: minimer $\left|\vec{r}(t) - \overrightarrow{OQ}\right|^2$, så slipper du kvadratroten.
- 1 knop er 1852 meter per time. Fra km per time til knop: del på 1,852.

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

#### a)
Posisjonen til en fiskebåt $t$ timer etter at den drar fra land er $\vec{r}(t) = [2 + 6t,\; 1 + 8t]$, med kilometer som enhet langs aksene. Bestem farten til båten i knop.

##### Hint
Fartsvektoren er $[6, 8]$ km per time. 1 knop er 1,852 km per time.

##### Løsning
$$v = \sqrt{6^2 + 8^2} = 10 \text{ km per time}$$
$$\frac{10}{1{,}852} \approx 5{,}40$$
Båten holder omtrent 5,4 knop.

#### b)
Et fyr står i punktet $(9, 3)$. Bestem den minste avstanden mellom båten og fyret.

##### Hint
Minimer $d(t)^2 = (6t - 7)^2 + (8t - 2)^2$.

##### Løsning
$$\frac{d}{dt}\left((6t - 7)^2 + (8t - 2)^2\right) = 12(6t - 7) + 16(8t - 2) = 200t - 116 = 0 \quad\Rightarrow\quad t = 0{,}58$$
$$d(0{,}58) = \sqrt{(-3{,}52)^2 + 2{,}64^2} = \sqrt{19{,}36} = 4{,}4$$
Den minste avstanden er 4,4 km.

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

## Øvingsoppgaver
### oving-3: Minste avstand mellom to skip
- nivå: vanskelig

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

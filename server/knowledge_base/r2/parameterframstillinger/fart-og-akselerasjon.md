---
tittel: Fart og akselerasjon
rekkefølge: 2
---
Den deriverte av posisjonsvektoren er fartsvektoren, og den deriverte av fartsvektoren er akselerasjonsvektoren. Banefarten er lengden av fartsvektoren.

## Regler
- **Fartsvektor**: $$\vec{v}(t) = \vec{r}\,'(t) = [x'(t),\; y'(t),\; z'(t)]$$
- **Banefart**: $$v(t) = |\vec{v}(t)| = \sqrt{x'(t)^2 + y'(t)^2 + z'(t)^2}$$
- **Akselerasjonsvektor**: $$\vec{a}(t) = \vec{v}\,'(t) = \vec{r}\,''(t)$$
- **Kast uten luftmotstand** ($g \approx 9{,}8$): $$z(t) = z_0 + v_{0z}t - 4{,}9t^2$$

## Nøkkelpunkter
- Høyeste punkt: der den loddrette farten er null, $z'(t) = 0$.
- Treffer bakken: løs $z(t) = 0$ og velg den positive løsningen.
- Avstand langs bakken fra start: bruk bare $x$- og $y$-koordinatene.
- Konstant banefart betyr ikke null akselerasjon. Ved sirkelbevegelse peker $\vec{a}$ inn mot sentrum.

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

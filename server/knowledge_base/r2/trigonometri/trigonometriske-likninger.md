---
tittel: Trigonometriske likninger
rekkefølge: 2
---
En trigonometrisk likning har som regel uendelig mange løsninger. Vi finner én eller to grunnløsninger og legger til hele perioder, og velger til slutt ut løsningene i det oppgitte intervallet.

## Regler
- **Sinuslikning**: $$\sin u = a \;\Rightarrow\; u = u_0 + n \cdot 2\pi \;\text{ eller }\; u = \pi - u_0 + n \cdot 2\pi$$

  $\sin u$ er $y$-koordinaten til punktet på enhetssirkelen som hører til vinkelen $u$. En vannrett linje i høyde $a$ (med $-1 < a < 1$) skjærer sirkelen i to punkter. Det ene er vinkelen $u_0 = \sin^{-1} a$, som kalkulatoren gir. Det andre ligger speilvendt om $y$-aksen, i vinkelen $\pi - u_0$. Sinus har periode $2\pi$, så begge løsningene gjentar seg for hver hele runde. Derfor legger vi til $n \cdot 2\pi$, der $n$ er et helt tall.

  Eksempel: $\sin x = \frac{1}{2}$ gir $u_0 = \frac{\pi}{6}$, så

  $$x = \frac{\pi}{6} + n \cdot 2\pi \quad \text{eller} \quad x = \frac{5\pi}{6} + n \cdot 2\pi$$

  Vanlig feil: å bare ta med vinkelen fra kalkulatoren og glemme $\pi - u_0$. Er $a = 1$ eller $a = -1$, faller de to løsningene sammen. Er $a > 1$ eller $a < -1$, har likningen ingen løsning.
- **Cosinuslikning**: $$\cos u = a \;\Rightarrow\; u = \pm u_0 + n \cdot 2\pi$$

  $\cos u$ er $x$-koordinaten til punktet på enhetssirkelen. En loddrett linje gjennom $a$ på $x$-aksen skjærer sirkelen i to punkter som ligger speilvendt om $x$-aksen: i vinkelen $u_0 = \cos^{-1} a$ og i vinkelen $-u_0$. Derfor står det $\pm u_0$. Som for sinus legger vi til hele runder, $n \cdot 2\pi$.

  Eksempel: $\cos x = -\frac{1}{2}$ gir $u_0 = \frac{2\pi}{3}$, så

  $$x = \pm \frac{2\pi}{3} + n \cdot 2\pi$$

  I intervallet $[0, 2\pi\rangle$ er løsningene $x = \frac{2\pi}{3}$ og $x = -\frac{2\pi}{3} + 2\pi = \frac{4\pi}{3}$.

  Vanlig feil: å bruke $\pi - u_0$ slik som for sinus. For cosinus er den andre løsningen $-u_0$.
- **Tangenslikning**: $$\tan u = a \;\Rightarrow\; u = u_0 + n \cdot \pi$$

  $\tan u = \frac{\sin u}{\cos u}$ er stigningstallet til linjen fra origo gjennom punktet på enhetssirkelen. Denne linjen treffer sirkelen i to punkter rett overfor hverandre, en halv runde fra hverandre, og begge gir samme tangensverdi. Tangens har derfor periode $\pi$. Vi trenger bare én grunnløsning, $u_0 = \tan^{-1} a$, og legger til $n \cdot \pi$.

  Eksempel: $\tan x = \sqrt{3}$ gir $u_0 = \frac{\pi}{3}$, så

  $$x = \frac{\pi}{3} + n \cdot \pi$$

  I $[0, 2\pi\rangle$ gir det $x = \frac{\pi}{3}$ og $x = \frac{4\pi}{3}$.

  Vanlig feil: å legge til $n \cdot 2\pi$. Da mister du halvparten av løsningene. Husk også at $\tan u$ ikke er definert når $\cos u = 0$, altså for $u = \frac{\pi}{2} + n \cdot \pi$.
- **Sum av sinus og cosinus** ($A = \sqrt{a^2 + b^2}$, $\cos\varphi = \frac{a}{A}$, $\sin\varphi = \frac{b}{A}$): $$a\sin x + b\cos x = A\sin(x + \varphi)$$

  En sum av sinus og cosinus med samme $x$ er alltid én enkelt sinusfunksjon, med amplitude $A$ og forskjøvet $\varphi$ til venstre. Det ser vi med formelen for sinus til en sum:

  $$A\sin(x + \varphi) = A\cos\varphi \cdot \sin x + A\sin\varphi \cdot \cos x$$

  Dette er lik $a\sin x + b\cos x$ når $A\cos\varphi = a$ og $A\sin\varphi = b$. Kvadrerer vi begge og legger sammen, får vi $A^2 = a^2 + b^2$, fordi $\cos^2\varphi + \sin^2\varphi = 1$.

  Eksempel: $\sin x + \sqrt{3}\cos x$ har $a = 1$ og $b = \sqrt{3}$, så $A = \sqrt{1 + 3} = 2$. Da er $\cos\varphi = \frac{1}{2}$ og $\sin\varphi = \frac{\sqrt{3}}{2}$, altså $\varphi = \frac{\pi}{3}$:

  $$\sin x + \sqrt{3}\cos x = 2\sin\left(x + \frac{\pi}{3}\right)$$

  Bruk omskrivingen når du skal løse $a\sin x + b\cos x = c$, eller finne største og minste verdi: uttrykket går mellom $-A$ og $A$.

  Vanlig feil: å finne $\varphi$ bare fra $\tan\varphi = \frac{b}{a}$. Det gir feil kvadrant når $a < 0$. Sjekk fortegnet til både $\cos\varphi$ og $\sin\varphi$.

## Nøkkelpunkter
- Løs for hele vinkeluttrykket $u$ først, og løs så for $x$. Husk å dele perioden også: $2x = \dots + n \cdot 2\pi$ gir $x = \dots + n \cdot \pi$.

  Står det for eksempel $\sin 2x$ eller $\cos\left(x - \frac{\pi}{4}\right)$, er vinkelen et helt uttrykk. Kall det $u$, bruk regelen for $u$, og løs for $x$ til slutt. Alle ledd på høyre side behandles likt, også perioden.

  Eksempel: $\sin 2x = \frac{\sqrt{2}}{2}$ gir

  $$2x = \frac{\pi}{4} + n \cdot 2\pi \quad \text{eller} \quad 2x = \frac{3\pi}{4} + n \cdot 2\pi$$

  Del alle ledd på 2:

  $$x = \frac{\pi}{8} + n \cdot \pi \quad \text{eller} \quad x = \frac{3\pi}{8} + n \cdot \pi$$

  Funksjonen $\sin 2x$ har periode $\pi$, så det stemmer at løsningene gjentar seg for hver $\pi$. I $[0, 2\pi\rangle$ blir det fire løsninger: $\frac{\pi}{8}$, $\frac{3\pi}{8}$, $\frac{9\pi}{8}$ og $\frac{11\pi}{8}$.

  Vanlig feil: å dele grunnløsningen på 2, men beholde $n \cdot 2\pi$. Da mister du halvparten av løsningene.
- Bruk en skisse av enhetssirkelen for å finne begge grunnløsningene.

  Kalkulatoren gir bare én vinkel: $\sin^{-1}$ gir en vinkel mellom $-\frac{\pi}{2}$ og $\frac{\pi}{2}$, og $\cos^{-1}$ gir en vinkel mellom $0$ og $\pi$. Den andre grunnløsningen må du finne selv, og en skisse viser hvor den ligger.

  For $\sin x = a$: tegn enhetssirkelen og en vannrett linje i høyde $a$. For $\cos x = a$: tegn en loddrett linje gjennom $a$ på $x$-aksen. De to skjæringspunktene med sirkelen er de to grunnløsningene.

  Eksempel: $\sin x = -\frac{1}{2}$. Kalkulatoren gir $x = -\frac{\pi}{6}$. Linjen treffer også sirkelen i tredje kvadrant, i vinkelen $\pi - \left(-\frac{\pi}{6}\right) = \frac{7\pi}{6}$. Skissen viser at begge punktene ligger under $x$-aksen, slik de skal når sinus er negativ.
- Sjekk om intervallet er åpent eller lukket når du plukker ut løsninger.

  Den generelle løsningen gjelder for alle hele tall $n$. Til slutt setter du inn $n = \dots, -1, 0, 1, 2, \dots$ og beholder bare verdiene som ligger i intervallet oppgaven gir. Endepunktene avgjør: i $[0, 2\pi]$ er både $0$ og $2\pi$ med, men i $[0, 2\pi\rangle$ er $2\pi$ ikke med.

  Eksempel: $\cos x = 1$ gir $x = n \cdot 2\pi$. I $[0, 2\pi]$ er løsningene $x = 0$ og $x = 2\pi$. I $[0, 2\pi\rangle$ er bare $x = 0$ med.

  Tips: prøv også negative $n$, og regn om til desimaltall når det er vanskelig å se om en verdi ligger i intervallet. For eksempel er $2\pi \approx 6{,}28$.
- Andregradslikninger i $\sin x$ eller $\cos x$: sett $u = \sin x$, løs for $u$ og forkast verdier utenfor $[-1, 1]$.

  Noen likninger er egentlig andregradslikninger der den ukjente er $\sin x$ eller $\cos x$. Bytt ut funksjonen med en ny bokstav, løs andregradslikningen som vanlig, og gå tilbake til $x$ etterpå. Hver gyldig verdi gir sin egen trigonometriske likning.

  Eksempel: $2\sin^2 x - \sin x - 1 = 0$. Sett $u = \sin x$:

  $$2u^2 - u - 1 = 0 \;\Rightarrow\; u = 1 \;\text{ eller }\; u = -\frac{1}{2}$$

  $\sin x = 1$ gir $x = \frac{\pi}{2} + n \cdot 2\pi$. $\sin x = -\frac{1}{2}$ gir $x = -\frac{\pi}{6} + n \cdot 2\pi$ eller $x = \frac{7\pi}{6} + n \cdot 2\pi$.

  Siden $-1 \le \sin x \le 1$, må du forkaste en verdi som $u = 2$: likningen $\sin x = 2$ har ingen løsning. Står det både $\sin^2 x$ og $\cos x$ i likningen, bytter du først med $\sin^2 x = 1 - \cos^2 x$, så bare én funksjon er igjen.

## Eksamensoppgaver
### eksamen-2: Sinuslikning i et intervall
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 3b
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Løs likningen $$2\sin\left(\frac{\pi}{4}x\right) = \sqrt{2}, \quad x \in [0, 10]$$

##### Hint
$\sin u = \frac{\sqrt{2}}{2}$ har grunnløsningene $u = \frac{\pi}{4}$ og $u = \frac{3\pi}{4}$.

##### Løsning
$$\frac{\pi}{4}x = \frac{\pi}{4} + n \cdot 2\pi \quad\Rightarrow\quad x = 1 + 8n$$
$$\frac{\pi}{4}x = \frac{3\pi}{4} + n \cdot 2\pi \quad\Rightarrow\quad x = 3 + 8n$$
I $[0, 10]$ er løsningene $x = 1$, $x = 3$ og $x = 9$.

### eksamen-3: Sinusfunksjon og sum av sinus og cosinus
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 4
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING

#### a)
En funksjon er gitt ved $f(x) = 4\sin\left(2x - \frac{\pi}{3}\right) + 1$, $D_f = \langle 0, \pi \rangle$. Bestem amplituden, likevektslinja, perioden og faseforskyvningen.

##### Hint
Skriv $2x - \frac{\pi}{3} = 2\left(x - \frac{\pi}{6}\right)$.

##### Løsning
- Amplitude: 4
- Likevektslinje: $y = 1$
- Periode: $\frac{2\pi}{2} = \pi$
- Faseforskyvning: grafen til $4\sin(2x) + 1$ er forskjøvet $\frac{\pi}{6}$ mot høyre.

#### b)
Løs likningen $f(x) = 3$.

##### Hint
Isoler sinusleddet: $\sin\left(2x - \frac{\pi}{3}\right) = \frac{1}{2}$.

##### Løsning
$$2x - \frac{\pi}{3} = \frac{\pi}{6} + n \cdot 2\pi \quad\Rightarrow\quad x = \frac{\pi}{4} + n\pi$$
$$2x - \frac{\pi}{3} = \frac{5\pi}{6} + n \cdot 2\pi \quad\Rightarrow\quad x = \frac{7\pi}{12} + n\pi$$
I $\langle 0, \pi \rangle$: $x = \frac{\pi}{4}$ og $x = \frac{7\pi}{12}$.

#### c)
En funksjon er gitt ved $g(x) = \sin(2x) + \sqrt{3}\cos(2x)$, $D_g = \langle 0, 2\pi \rangle$. Løs likningen $g(x) = 1$.

##### Hint
Skriv $g(x) = A\sin(2x + \varphi)$ med $A = \sqrt{1 + 3}$.

##### Løsning
$A = 2$, $\cos\varphi = \frac{1}{2}$ og $\sin\varphi = \frac{\sqrt{3}}{2}$, så $\varphi = \frac{\pi}{3}$ og $g(x) = 2\sin\left(2x + \frac{\pi}{3}\right)$.
$$\sin\left(2x + \frac{\pi}{3}\right) = \frac{1}{2}$$
$$2x + \frac{\pi}{3} = \frac{\pi}{6} + n \cdot 2\pi \quad\Rightarrow\quad x = -\frac{\pi}{12} + n\pi$$
$$2x + \frac{\pi}{3} = \frac{5\pi}{6} + n \cdot 2\pi \quad\Rightarrow\quad x = \frac{\pi}{4} + n\pi$$
I $\langle 0, 2\pi \rangle$:
$$x = \frac{\pi}{4}, \quad x = \frac{11\pi}{12}, \quad x = \frac{5\pi}{4}, \quad x = \frac{23\pi}{12}$$

## Øvingsoppgaver
### oving-3: Andregradslikning i sinus
- nivå: middels

#### a)
Løs likningen $2\sin^2 x - \sin x - 1 = 0$ for $x \in [0, 2\pi\rangle$.

##### Hint
Sett $u = \sin x$ og løs $2u^2 - u - 1 = 0$.

##### Løsning
$$2u^2 - u - 1 = 0 \quad\Rightarrow\quad u = 1 \;\text{eller}\; u = -\frac{1}{2}$$
$\sin x = 1$ gir $x = \frac{\pi}{2}$. $\sin x = -\frac{1}{2}$ gir $x = \frac{7\pi}{6}$ og $x = \frac{11\pi}{6}$.
$$x = \frac{\pi}{2}, \quad x = \frac{7\pi}{6}, \quad x = \frac{11\pi}{6}$$

### oving-4: Største verdi av en sum
- nivå: vanskelig

#### a)
Skriv $\sin x + \cos x$ på formen $A\sin(x + \varphi)$, og finn den største verdien og den minste positive $x$ der den nås.

##### Hint
$A = \sqrt{1^2 + 1^2}$, og $\cos\varphi = \sin\varphi = \frac{1}{A}$.

##### Løsning
$$A = \sqrt{2} \qquad \varphi = \frac{\pi}{4} \qquad \sin x + \cos x = \sqrt{2}\sin\left(x + \frac{\pi}{4}\right)$$
Den største verdien er $\sqrt{2}$. Den nås når $x + \frac{\pi}{4} = \frac{\pi}{2}$, altså for $x = \frac{\pi}{4}$.

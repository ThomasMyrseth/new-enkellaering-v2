---
tittel: Trigonometriske likninger
rekkefølge: 2
---
En trigonometrisk likning har som regel uendelig mange løsninger. Vi finner én eller to grunnløsninger og legger til hele perioder, og velger til slutt ut løsningene i det oppgitte intervallet.

## Regler
- **Sinuslikning**: $$\sin u = a \;\Rightarrow\; u = u_0 + n \cdot 2\pi \;\text{ eller }\; u = \pi - u_0 + n \cdot 2\pi$$
- **Cosinuslikning**: $$\cos u = a \;\Rightarrow\; u = \pm u_0 + n \cdot 2\pi$$
- **Tangenslikning**: $$\tan u = a \;\Rightarrow\; u = u_0 + n \cdot \pi$$
- **Sum av sinus og cosinus** ($A = \sqrt{a^2 + b^2}$, $\cos\varphi = \frac{a}{A}$, $\sin\varphi = \frac{b}{A}$): $$a\sin x + b\cos x = A\sin(x + \varphi)$$

## Nøkkelpunkter
- Løs for hele vinkeluttrykket $u$ først, og løs så for $x$. Husk å dele perioden også: $2x = \dots + n \cdot 2\pi$ gir $x = \dots + n \cdot \pi$.
- Bruk en skisse av enhetssirkelen for å finne begge grunnløsningene.
- Sjekk om intervallet er åpent eller lukket når du plukker ut løsninger.
- Andregradslikninger i $\sin x$ eller $\cos x$: sett $u = \sin x$, løs for $u$ og forkast verdier utenfor $[-1, 1]$.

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

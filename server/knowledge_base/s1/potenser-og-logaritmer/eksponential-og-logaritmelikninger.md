---
tittel: Eksponential- og logaritmelikninger
rekkefølge: 3
---
I en eksponentiallikning står den ukjente i eksponenten, og vi løser den med logaritmer eller ved å skrive begge sider med samme grunntall. I en logaritmelikning står den ukjente inni en logaritme, og vi løser den ved å opphøye.

## Regler
- **Samme grunntall**: $$a^u = a^v \quad\Leftrightarrow\quad u = v$$
- **Ta logaritmen** ($b > 0$, $c > 0$): $$b^x = c \quad\Leftrightarrow\quad x = \frac{\lg c}{\lg b}$$
- **Naturlig logaritme** ($c > 0$): $$e^{kx} = c \quad\Leftrightarrow\quad x = \frac{\ln c}{k}$$
- **Opphøye**: $$\lg x = d \quad\Leftrightarrow\quad x = 10^d, \qquad \ln x = d \quad\Leftrightarrow\quad x = e^d$$
- **Andregradslikning i forkledning** (sett $u = a^x$ eller $u = \ln x$): $$u^2 + pu + q = 0$$

## Nøkkelpunkter
- Isoler potensen før du tar logaritmen: $2^{2x + 1} - 3 = 29$ gir først $2^{2x + 1} = 32$.
- Ser du $4^x$ og $2^x$ i samme likning, skriv $4^x = \left(2^x\right)^2$ og sett $u = 2^x$.
- $a^x$ er alltid positiv. Forkast negative løsninger for $u = a^x$ eller $u = e^x$.
- Sjekk alltid at argumentet i logaritmen er positivt for løsningene du finner.

## Eksamensoppgaver
### eksamen-4: En eksponentiallikning og en logaritmelikning
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Løs likningen $$2^{2x + 1} - 3 = 29$$

##### Hint
Isoler potensen og skriv høyre side som en potens av 2.

##### Løsning
$$2^{2x + 1} = 32 = 2^5 \quad\Rightarrow\quad 2x + 1 = 5 \quad\Rightarrow\quad x = 2$$

#### b)
Løs likningen $$2\lg x + 3\lg x^2 + \lg\frac{1}{x^5} = 3$$

##### Hint
Skriv alle leddene som et tall ganger $\lg x$.

##### Løsning
$$2\lg x + 6\lg x - 5\lg x = 3 \quad\Rightarrow\quad 3\lg x = 3 \quad\Rightarrow\quad \lg x = 1 \quad\Rightarrow\quad x = 10$$

### eksamen-5: Andregradslikning i ln x
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Løs likningen $$(\ln x)^2 - 2\ln x - 3 = 0$$

##### Hint
Sett $u = \ln x$ og løs andregradslikningen.

##### Løsning
$$u^2 - 2u - 3 = (u - 3)(u + 1) = 0 \quad\Rightarrow\quad u = 3 \text{ eller } u = -1$$
$$\ln x = 3 \Rightarrow x = e^3, \qquad \ln x = -1 \Rightarrow x = e^{-1} = \frac{1}{e}$$

### eksamen-6: Eksponentiallikning med to potenser av 2
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
Løs likningen $$4^x - 6 \cdot 2^x = 16$$

##### Hint
$4^x = \left(2^x\right)^2$. Sett $u = 2^x$.

##### Løsning
$$u^2 - 6u - 16 = 0 \quad\Rightarrow\quad (u - 8)(u + 2) = 0$$
$u = 2^x > 0$, så $u = -2$ forkastes. $2^x = 8$ gir $x = 3$.

## Øvingsoppgaver
### oving-3: Når når verdien 8?
- nivå: middels

#### a)
Løs likningen $5 \cdot 1{,}04^x = 8$. Gi svaret med to desimaler.

##### Hint
Del på 5, og ta logaritmen på begge sider.

##### Løsning
$$1{,}04^x = 1{,}6 \quad\Rightarrow\quad x = \frac{\lg 1{,}6}{\lg 1{,}04} \approx 11{,}98$$

### oving-4: Andregradslikning i e^x
- nivå: vanskelig

#### a)
Løs likningen $e^{2x} - 5e^x + 6 = 0$.

##### Hint
Sett $u = e^x$, så $e^{2x} = u^2$.

##### Løsning
$$u^2 - 5u + 6 = (u - 2)(u - 3) = 0 \quad\Rightarrow\quad u = 2 \text{ eller } u = 3$$
$$x = \ln 2 \quad\text{eller}\quad x = \ln 3$$

### oving-5: Logaritmelikning med en falsk løsning
- nivå: vanskelig

#### a)
Løs likningen $\lg(x + 3) + \lg x = 1$.

##### Hint
Slå sammen til én logaritme, opphøy, og sjekk at argumentene er positive.

##### Løsning
$$\lg\big(x(x + 3)\big) = 1 \quad\Rightarrow\quad x^2 + 3x = 10 \quad\Rightarrow\quad (x + 5)(x - 2) = 0$$
$x = -5$ gir $\lg(-5)$, som ikke er definert. Den eneste løsningen er $x = 2$.

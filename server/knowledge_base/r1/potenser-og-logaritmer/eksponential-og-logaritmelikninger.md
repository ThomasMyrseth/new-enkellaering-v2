---
tittel: Eksponential- og logaritmelikninger
rekkefølge: 2
---
I en eksponentiallikning står den ukjente i eksponenten. I en logaritmelikning står den ukjente inni en logaritme. Strategien er å isolere potensen eller logaritmen og så bruke at $e^x$ og $\ln x$ opphever hverandre.

## Regler
- **Eksponentiallikning** ($b > 0$): $$e^{x} = b \;\Leftrightarrow\; x = \ln b \qquad a^{x} = b \;\Leftrightarrow\; x = \frac{\ln b}{\ln a}$$
- **Logaritmelikning**: $$\ln x = c \;\Leftrightarrow\; x = e^{c} \qquad \lg x = c \;\Leftrightarrow\; x = 10^{c}$$
- **Samme grunntall** ($a > 0$, $a \neq 1$): $$a^{m} = a^{n} \;\Leftrightarrow\; m = n$$
- **Andregradslikning i forkledning** (sett $u = e^x$ eller $u = \ln x$): $$e^{2x} + p\,e^{x} + q = 0 \;\Rightarrow\; u^2 + pu + q = 0$$

## Nøkkelpunkter
- Isoler potensen eller logaritmen før du tar $\ln$ eller opphøyer.
- Sjekk alltid løsningene i logaritmelikninger: argumentet i hver logaritme må være positivt.
- Med $u = e^x$ må $u > 0$. En negativ verdi for $u$ gir ingen løsning.
- På del 1 går tallene opp. Se etter potenser av samme grunntall, som $32 = 2^5$ og $100 = 10^2$.
- Samle logaritmer med samme argument: $3\lg x^2 = 6\lg x$.

## Eksamensoppgaver
### eksamen-2: Løs en eksponentiallikning og en logaritmelikning
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Løs likningen $$2^{2x+1} - 3 = 29$$

##### Hint
Isoler potensen, og skriv høyresiden som en potens av 2.

##### Løsning
$$2^{2x+1} = 32 = 2^5$$
$$2x + 1 = 5 \quad\Rightarrow\quad x = 2$$

#### b)
Løs likningen $$2\lg x + 3\lg x^2 + \lg\frac{1}{x^5} = 6$$

##### Hint
Skriv alle leddene som et tall ganger $\lg x$.

##### Løsning
$$2\lg x + 6\lg x - 5\lg x = 6$$
$$3\lg x = 6 \quad\Rightarrow\quad \lg x = 2 \quad\Rightarrow\quad x = 10^2 = 100$$
$x = 100 > 0$, så løsningen er gyldig.

### eksamen-3: Logaritmelikning av andre grad
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Løs likningen $$(\ln x)^2 - 2\ln x = 3$$

##### Hint
Sett $u = \ln x$ og løs andregradslikningen for $u$.

##### Løsning
Med $u = \ln x$ blir likningen
$$u^2 - 2u - 3 = 0 \quad\Rightarrow\quad (u - 3)(u + 1) = 0 \quad\Rightarrow\quad u = 3 \;\text{eller}\; u = -1$$
$$\ln x = 3 \Rightarrow x = e^3 \qquad \ln x = -1 \Rightarrow x = e^{-1} = \frac{1}{e}$$
Begge er positive, så begge er løsninger.

## Øvingsoppgaver
### oving-2: Eksponentiallikning med substitusjon
- nivå: middels

#### a)
Løs likningen $$e^{2x} - 5e^{x} + 6 = 0$$

##### Hint
$e^{2x} = \left(e^x\right)^2$. Sett $u = e^x$.

##### Løsning
$$u^2 - 5u + 6 = 0 \quad\Rightarrow\quad u = 2 \;\text{eller}\; u = 3$$
$$e^x = 2 \Rightarrow x = \ln 2 \qquad e^x = 3 \Rightarrow x = \ln 3$$

### oving-3: Logaritmelikning med en falsk løsning
- nivå: middels

#### a)
Løs likningen $$\lg x + \lg(x - 3) = 1$$

##### Hint
Slå sammen til én logaritme, og husk å sjekke at begge argumentene er positive.

##### Løsning
$$\lg\big(x(x - 3)\big) = 1 \quad\Rightarrow\quad x(x - 3) = 10 \quad\Rightarrow\quad x^2 - 3x - 10 = 0$$
$$(x - 5)(x + 2) = 0 \quad\Rightarrow\quad x = 5 \;\text{eller}\; x = -2$$
$x = -2$ gir $\lg(-2)$, som ikke er definert. Løsningen er $x = 5$.

### oving-4: Negativ eksponent
- nivå: vanskelig

#### a)
Løs likningen $$e^{x} - 2e^{-x} = 1$$

##### Hint
Gang begge sider med $e^x$, og sett $u = e^x$.

##### Løsning
$$e^{2x} - 2 = e^{x} \quad\Rightarrow\quad u^2 - u - 2 = 0 \quad\Rightarrow\quad (u - 2)(u + 1) = 0$$
$u = e^x > 0$, så $u = -1$ forkastes. Da er
$$e^x = 2 \quad\Rightarrow\quad x = \ln 2$$

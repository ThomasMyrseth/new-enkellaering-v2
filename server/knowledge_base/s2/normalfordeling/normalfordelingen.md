---
tittel: Normalfordelingen
rekkefølge: 1
---
En normalfordelt variabel $X$ har en klokkeformet tetthetsfunksjon med toppunkt i $\mu$ og vendepunkter i $\mu - \sigma$ og $\mu + \sigma$. Vi regner ut sannsynligheter ved å standardisere til $Z$ og bruke tabellen eller CAS.

## Regler
- **Standardisering**: $$Z = \frac{X - \mu}{\sigma}$$
- **Sannsynlighet** ($G$ er den kumulative fordelingen til $Z$): $$P(X \leq a) = G\left(\frac{a - \mu}{\sigma}\right)$$
- **Komplement og symmetri**: $$P(X > a) = 1 - P(X \leq a) \qquad G(-z) = 1 - G(z)$$
- **Tommelfingerregler**: $$P(\mu - \sigma < X < \mu + \sigma) \approx 68\,\% \qquad P(\mu - 2\sigma < X < \mu + 2\sigma) \approx 95\,\%$$

## Nøkkelpunkter
- Tegn alltid en skisse av kurven og marker området du skal finne. Da ser du om svaret skal være over eller under $0{,}5$.
- Tabellen i vedlegget gir $P(Z \leq z)$. For «mer enn» må du ta $1 - G(z)$.
- Baklengs: kjenner du en sannsynlighet, finn $z$ i tabellen og løs $\frac{k - \mu}{\sigma} = z$ for $k$.
- Grafen: høyt og smalt betyr lite $\sigma$. Arealet under kurven er alltid 1.
- Eksempler fra virkeligheten: høyde, fødselsvekt, fyllmengde i flasker og målefeil.
- Se figuren [Normalfordelingskurven](kb:s2/normalfordeling/figur/normalfordelingskurve) for sammenhengen mellom areal og sannsynlighet.

## Eksamensoppgaver
### eksamen-1: Levetiden til lyspærer
- eksamen: S2 vår 2023
- dato: 2023-05-24
- del: 1
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V23_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S2_2023_v%C3%A5r_L%C3%98SNING

#### a)
Levetiden $X$ til en tilfeldig valgt lyspære er normalfordelt med forventning 800 timer og standardavvik 40 timer. Bestem sannsynligheten for at en lyspære varer i mer enn 880 timer.

##### Hint
Standardiser: hvor mange standardavvik er 880 over 800?

##### Løsning
$$P(X > 880) = 1 - G\left(\frac{880 - 800}{40}\right) = 1 - G(2) = 1 - 0{,}9772 = 0{,}0228$$
Sannsynligheten er omtrent 2,3 %.

#### b)
Sannsynligheten er 72,6 % for at levetiden er mer enn $t$ timer. Bestem $t$.

##### Hint
$P(X > t) = 0{,}726$ betyr $P(X \leq t) = 0{,}274$. Finn $z$ i tabellen.

##### Løsning
$$G(z) = 0{,}274 \quad\Rightarrow\quad z = -0{,}6$$
$$\frac{t - 800}{40} = -0{,}6 \quad\Rightarrow\quad t = 800 - 24 = 776$$

#### c)
Hvor har tetthetsfunksjonen til $X$ toppunkt og vendepunkter? Forklar hvordan du kan kjenne igjen grafen.

##### Hint
Toppunktet ligger ved forventningen, og vendepunktene ett standardavvik på hver side.

##### Løsning
Toppunktet er ved $x = 800$, og vendepunktene er ved $x = 760$ og $x = 840$. Riktig graf er symmetrisk om 800 og skifter krumning ved 760 og 840. Nesten hele arealet ligger mellom $800 - 3 \cdot 40 = 680$ og $800 + 3 \cdot 40 = 920$.

### eksamen-2: Finn standardavviket
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING

#### a)
Vekten til en type brød er normalfordelt med forventning 3200 gram. 6,7 % av brødene veier mer enn 3500 gram. Vis at standardavviket er 200 gram.

##### Hint
$P(X > 3500) = 0{,}067$ gir $P(X \leq 3500) = 0{,}933$. Finn $z$ i tabellen.

##### Løsning
$$G(z) = 0{,}933 \quad\Rightarrow\quad z = 1{,}5$$
$$\frac{3500 - 3200}{\sigma} = 1{,}5 \quad\Rightarrow\quad \sigma = \frac{300}{1{,}5} = 200$$

#### b)
Bestem sannsynligheten for at et tilfeldig brød veier mindre enn 3000 gram.

##### Hint
3000 gram er ett standardavvik under forventningen.

##### Løsning
$$P(X < 3000) = G\left(\frac{3000 - 3200}{200}\right) = G(-1) = 0{,}1587$$

## Øvingsoppgaver
### oving-1: Sannsynlighet fra tabellen
- nivå: lett

#### a)
$X$ er normalfordelt med $\mu = 100$ og $\sigma = 15$. Bestem $P(X < 130)$ og $P(85 < X < 115)$.

##### Hint
Standardiser grensene. 130 er to standardavvik over $\mu$, og 85 og 115 er ett standardavvik på hver side.

##### Løsning
$$P(X < 130) = G(2) = 0{,}9772$$
$$P(85 < X < 115) = G(1) - G(-1) = 0{,}8413 - 0{,}1587 = 0{,}6826$$

### oving-2: Finn grensen baklengs
- nivå: middels

#### a)
$X$ er normalfordelt med $\mu = 50$ og $\sigma = 8$. Bestem $k$ slik at $P(X < k) = 0{,}95$.

##### Hint
Finn $z$ med $G(z) = 0{,}95$ i tabellen eller med CAS.

##### Løsning
$$G(z) = 0{,}95 \quad\Rightarrow\quad z \approx 1{,}645$$
$$k = 50 + 1{,}645 \cdot 8 \approx 63{,}2$$

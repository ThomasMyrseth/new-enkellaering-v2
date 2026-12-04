---
tittel: Sentralgrensesetningen
rekkefølge: 2
---
Sentralgrensesetningen sier at summen og gjennomsnittet av mange uavhengige variabler med samme fordeling er tilnærmet normalfordelt. Gjennomsnittet sprer seg mindre enn enkeltmålingene, og spredningen avtar med $\sqrt{n}$.

## Regler
- **Summen** $S = X_1 + \dots + X_n$: $$E(S) = n\,\mu \qquad \mathrm{SD}(S) = \sqrt{n}\,\sigma$$
- **Gjennomsnittet** $\bar X = \frac{S}{n}$: $$E\left(\bar X\right) = \mu \qquad \mathrm{SD}\left(\bar X\right) = \frac{\sigma}{\sqrt{n}}$$
- **Sentralgrensesetningen** (stor $n$): $$S \text{ og } \bar X \text{ er tilnærmet normalfordelt}$$
- **Normaltilnærming til binomisk fordeling** (tommelfingerregel: $np$ og $n(1 - p)$ større enn 5): $$\mu = np \qquad \sigma = \sqrt{np(1 - p)}$$

## Nøkkelpunkter
- Argument for setningen: simuler summen av mange terningkast og lag histogram. Fordelingen til ett kast er flat, men histogrammet for summen blir klokkeformet.
- Er hver $X_i$ normalfordelt fra før, er $S$ og $\bar X$ normalfordelt for alle $n$.
- Bruk $\frac{\sigma}{\sqrt{n}}$ for gjennomsnitt og $\sqrt{n}\,\sigma$ for sum. Å blande dem er den vanligste feilen.
- Binomisk fordeling er en sum av $n$ variabler som er 0 eller 1. Derfor kan den tilnærmes med en normalfordeling når $n$ er stor.

## Eksamensoppgaver
### eksamen-3: Hvor mange spinn trengs?
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 6
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING

#### a)
Et lykkehjul gir 0 eller 6 poeng, med like stor sannsynlighet. La $X$ være poengene i ett spinn. Bestem $E(X)$, og vis at $\mathrm{SD}(X) = 3$.

##### Hint
Bruk $E(X) = \sum x \cdot P(X = x)$ og $\mathrm{Var}(X) = \sum (x - \mu)^2 \cdot P(X = x)$.

##### Løsning
$$E(X) = 0 \cdot \frac{1}{2} + 6 \cdot \frac{1}{2} = 3$$
$$\mathrm{Var}(X) = (0 - 3)^2 \cdot \frac{1}{2} + (6 - 3)^2 \cdot \frac{1}{2} = 9 \qquad \mathrm{SD}(X) = 3$$

#### b)
Ola spinner mange ganger og summerer poengene. Hvor mange spinn må han gjøre for at det skal være omtrent 5 % sannsynlighet for at summen avviker mer enn 48 poeng fra forventet sum?

##### Hint
Summen er tilnærmet normalfordelt. Omtrent 95 % ligger innenfor to standardavvik, så 48 poeng må være $2\,\mathrm{SD}(S)$.

##### Løsning
$$2 \cdot \mathrm{SD}(S) = 48 \quad\Rightarrow\quad \sqrt{n} \cdot 3 = 24 \quad\Rightarrow\quad \sqrt{n} = 8 \quad\Rightarrow\quad n = 64$$
Ola må spinne omtrent 64 ganger.

### eksamen-4: Bremselengde for vinterdekk
- eksamen: S2 høst 2023
- dato: 2023-11-20
- del: 2
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H23_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2023_h%C3%B8st_L%C3%98SNING

#### a)
Bremselengden $X$ for en type dekk under bestemte forhold er normalfordelt med $\mu = 45$ m og $\sigma = 2{,}5$ m. Bestem sannsynligheten for at bremselengden i en tilfeldig måling er lengre enn 49 meter.

##### Hint
Bruk CAS eller standardiser: $z = \frac{49 - 45}{2{,}5}$.

##### Løsning
$$P(X > 49) = 1 - G(1{,}6) \approx 0{,}055$$

#### b)
Bestem $k$ slik at $P(X < k) = 0{,}9$. Gi en praktisk tolkning.

##### Hint
Finn $z$ med $G(z) = 0{,}9$, eller bruk invers normalfordeling i CAS.

##### Løsning
$$G(z) = 0{,}9 \quad\Rightarrow\quad z \approx 1{,}2816 \qquad k = 45 + 1{,}2816 \cdot 2{,}5 \approx 48{,}2$$
I 90 % av målingene er bremselengden kortere enn omtrent 48,2 meter.

#### c)
Bestem sannsynligheten for at gjennomsnittet av 20 målinger er mindre enn 46 meter.

##### Hint
Gjennomsnittet er normalfordelt med forventning 45 og standardavvik $\frac{2{,}5}{\sqrt{20}}$.

##### Løsning
$$\mathrm{SD}\left(\bar X\right) = \frac{2{,}5}{\sqrt{20}} \approx 0{,}559$$
$$P\left(\bar X < 46\right) = G\left(\frac{46 - 45}{0{,}559}\right) = G(1{,}79) \approx 0{,}963$$

## Øvingsoppgaver
### oving-3: Hvor stort utvalg trengs?
- nivå: vanskelig

#### a)
En maskin fyller juice i kartonger. Fyllmengden har standardavvik 4 ml. Hvor mange kartonger må vi måle for at det skal være minst 95 % sannsynlighet for at gjennomsnittet avviker mindre enn 1 ml fra den virkelige forventningen?

##### Hint
$P\left(|\bar X - \mu| < 1{,}96 \cdot \mathrm{SD}(\bar X)\right) = 0{,}95$. Krev at $1{,}96 \cdot \frac{4}{\sqrt{n}} \leq 1$.

##### Løsning
$$1{,}96 \cdot \frac{4}{\sqrt{n}} \leq 1 \quad\Rightarrow\quad \sqrt{n} \geq 7{,}84 \quad\Rightarrow\quad n \geq 61{,}5$$
Vi må måle minst 62 kartonger.

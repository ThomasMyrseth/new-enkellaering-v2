---
tittel: Hypotesetest med normalfordeling
rekkefølge: 2
---
Når testobservatoren er et gjennomsnitt eller en andel fra et stort utvalg, er den tilnærmet normalfordelt etter sentralgrensesetningen. Vi regner ut en $z$-verdi og finner p-verdien i tabellen.

## Regler
- **Test av forventning** (kjent $\sigma$, $n$ målinger): $$Z = \frac{\bar X - \mu_0}{\frac{\sigma}{\sqrt{n}}}$$
- **Test av andel** ($n$ personer, observert andel $\hat p$): $$Z = \frac{\hat p - p_0}{\sqrt{\frac{p_0(1 - p_0)}{n}}}$$
- **P-verdi** (ensidig test oppover): $$P(Z \geq z) = 1 - G(z)$$
- **Kritisk verdi** (ensidig, 5 % nivå): forkast $H_0$ når $$z > 1{,}645$$

## Nøkkelpunkter
- Bruk $\mu_0$ og $p_0$ fra nullhypotesen i formelen, ikke de observerte verdiene.
- Normaltilnærming for en andel krever at $np_0$ og $n(1 - p_0)$ er store nok, for eksempel større enn 5.
- Én ekstrem enkeltmåling er ikke et godt argument. Gjennomsnittet av mange målinger har mye mindre spredning.
- Et signifikansnivå på 5 % betyr at vi forkaster en sann $H_0$ i omtrent 5 % av testene.

## Eksamensoppgaver
### eksamen-3: Varer det nye batteriet lenger?
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 6
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S2_2025_v%C3%A5r_L%C3%98SNING

#### a)
Et gammelt batteri varer i gjennomsnitt 40 timer, med standardavvik 5 timer. En produsent mener et nytt batteri varer lenger, og vil teste 25 batterier. Sett opp nullhypotese og alternativ hypotese.

##### Hint
Nullhypotesen sier at ingenting er endret.

##### Løsning
$$H_0\colon \mu = 40 \qquad H_1\colon \mu > 40$$

#### b)
De 25 batteriene varer i gjennomsnitt 42 timer. Gå ut fra at levetiden er normalfordelt med standardavvik 5 timer. Gjennomfør testen med signifikansnivå 5 %.

##### Hint
Gjennomsnittet har standardavvik $\frac{5}{\sqrt{25}} = 1$ under $H_0$.

##### Løsning
$$z = \frac{42 - 40}{\frac{5}{\sqrt{25}}} = \frac{2}{1} = 2$$
$$P\left(\bar X \geq 42\right) = 1 - G(2) = 1 - 0{,}9772 = 0{,}0228$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at det nye batteriet varer lenger.

### eksamen-4: Har oppslutningen økt?
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 2
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 24
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING

#### a)
Et parti fikk 12,0 % ved forrige valg. En kommentator tror oppslutningen har økt. Sett opp hypoteser, og forklar hvorfor vi kan bruke normaltilnærming når 1000 personer blir spurt.

##### Hint
Antall som svarer partiet er binomisk fordelt. Sjekk $np_0$ og $n(1 - p_0)$.

##### Løsning
$$H_0\colon p = 0{,}12 \qquad H_1\colon p > 0{,}12$$
Med $n = 1000$ er $np_0 = 120$ og $n(1 - p_0) = 880$, begge store. Da er antallet tilnærmet normalfordelt.

#### b)
I en måling med 1000 personer fikk partiet 13,8 %. Gjennomfør testen med signifikansnivå 5 %.

##### Hint
Bruk $Z = \frac{\hat p - p_0}{\sqrt{\frac{p_0(1 - p_0)}{n}}}$ med $\hat p = 0{,}138$.

##### Løsning
$$z = \frac{0{,}138 - 0{,}12}{\sqrt{\frac{0{,}12 \cdot 0{,}88}{1000}}} = \frac{0{,}018}{0{,}01028} \approx 1{,}75$$
$$P(Z \geq 1{,}75) = 1 - G(1{,}75) \approx 0{,}040$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at oppslutningen har økt.

#### c)
I en ny måling spørres 2500 personer. Hvor mange må svare partiet for at vi skal kunne konkludere med at oppslutningen har økt?

##### Hint
Forkast når $z > 1{,}645$. Løs for $\hat p$ og gang med 2500.

##### Løsning
$$\hat p > 0{,}12 + 1{,}645 \cdot \sqrt{\frac{0{,}12 \cdot 0{,}88}{2500}} \approx 0{,}1307$$
$$0{,}1307 \cdot 2500 \approx 326{,}7$$
Minst 327 av de 2500 må svare partiet.

## Øvingsoppgaver
### oving-3: Fylles posene for lett?
- nivå: vanskelig

#### a)
En maskin skal fylle 500 g i hver pose. Fyllmengden er normalfordelt med standardavvik 6 g. En kontrollør veier 16 poser og får gjennomsnitt 496,5 g. Test med signifikansnivå 5 % om maskinen fyller for lite.

##### Hint
$H_0\colon \mu = 500$ og $H_1\colon \mu < 500$. Gjennomsnittet har standardavvik $\frac{6}{\sqrt{16}}$.

##### Løsning
$$z = \frac{496{,}5 - 500}{\frac{6}{\sqrt{16}}} = \frac{-3{,}5}{1{,}5} \approx -2{,}33$$
$$P(Z \leq -2{,}33) = G(-2{,}33) \approx 0{,}010$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at maskinen fyller for lite.

#### b)
Hva er det største gjennomsnittet kontrolløren kunne fått og fortsatt forkastet $H_0$?

##### Hint
Forkast når $z < -1{,}645$. Løs $\frac{\bar x - 500}{1{,}5} = -1{,}645$.

##### Løsning
$$\bar x = 500 - 1{,}645 \cdot 1{,}5 \approx 497{,}5$$
Med gjennomsnitt under omtrent 497,5 g forkaster vi $H_0$.

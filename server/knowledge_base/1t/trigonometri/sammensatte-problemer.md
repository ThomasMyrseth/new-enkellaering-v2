---
tittel: Sammensatte trigonometriske problemer
rekkefølge: 3
---
Mange problemer løses ved å dele en figur i trekanter og bruke den setningen som passer i hver av dem. Regulære mangekanter, firkanter med diagonal og høydemålinger er typiske eksempler.

## Regler
- **Regulær $n$-kant innskrevet i en sirkel med radius $r$**: $$T = n \cdot \frac{1}{2} \cdot r^2 \cdot \sin\left(\frac{360^\circ}{n}\right)$$
- **Sidekanten i en regulær $n$-kant** (cosinussetningen i en av trekantene): $$s^2 = 2r^2 - 2r^2 \cdot \cos\left(\frac{360^\circ}{n}\right)$$
- **To mulige vinkler med sinussetningen** ($0 < \sin B < 1$): $$B = v \quad\text{eller}\quad B = 180^\circ - v$$

## Nøkkelpunkter
- Tegn figuren og marker det du vet. Del opp i trekanter der du kjenner nok til å bruke en setning.
- En diagonal deler en firkant i to trekanter. Arealet er summen av arealene.
- Sinussetningen gir to mulige vinkler når du finner en vinkel motsatt den lengste av de to kjente sidene. Sjekk om vinkelsummen tillater begge.
- Bruk eksakte verdier når oppgaven sier «eksakt», ellers kalkulator med minst to desimaler underveis.

## Eksamensoppgaver
### eksamen-7: Regulær åttekant i en sirkel
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En regulær åttekant er innskrevet i en sirkel. Den er satt sammen av åtte like likebeinte trekanter med toppvinkel $45^\circ$ i sentrum. Arealet av åttekanten er $50\sqrt{2}$. Bestem diameteren i sirkelen eksakt.

##### Hint
Hver trekant har to sider lik radien $r$ og vinkelen $45^\circ$ mellom dem.

##### Løsning
$$8 \cdot \frac{1}{2} \cdot r^2 \cdot \sin 45^\circ = 4r^2 \cdot \frac{\sqrt{2}}{2} = 2\sqrt{2}\,r^2 = 50\sqrt{2}$$
$$r^2 = 25 \quad\Rightarrow\quad r = 5$$
Diameteren er $10$.

#### b)
Bestem omkretsen av åttekanten eksakt.

##### Hint
Bruk cosinussetningen i én av trekantene for å finne sidekanten.

##### Løsning
$$s^2 = 5^2 + 5^2 - 2 \cdot 5 \cdot 5 \cdot \cos 45^\circ = 50 - 25\sqrt{2}$$
$$s = \sqrt{50 - 25\sqrt{2}} = 5\sqrt{2 - \sqrt{2}}$$
Omkretsen er $8s = 40\sqrt{2 - \sqrt{2}} \approx 30{,}6$.

### eksamen-8: Areal av en firkant med diagonal
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 6a
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
I firkanten $ABCD$ er $AB = 7$, $BC = 9$, $CD = 6$ og $DA = 5$. Diagonalen $AC$ er 10. Bestem arealet av firkanten, og gjør rede for hvilke trigonometriske setninger du bruker.

##### Hint
Diagonalen deler firkanten i trekantene $ABC$ og $ACD$. Finn en vinkel i hver med cosinussetningen, og bruk så arealsetningen.

##### Løsning
Trekant $ABC$, cosinussetningen for vinkel $B$:
$$\cos B = \frac{7^2 + 9^2 - 10^2}{2 \cdot 7 \cdot 9} = \frac{30}{126} \quad\Rightarrow\quad B \approx 76{,}2^\circ$$
$$T_{ABC} = \frac{1}{2} \cdot 7 \cdot 9 \cdot \sin B \approx 30{,}59$$
Trekant $ACD$, cosinussetningen for vinkel $D$:
$$\cos D = \frac{5^2 + 6^2 - 10^2}{2 \cdot 5 \cdot 6} = -0{,}65 \quad\Rightarrow\quad D \approx 130{,}5^\circ$$
$$T_{ACD} = \frac{1}{2} \cdot 5 \cdot 6 \cdot \sin D \approx 11{,}40$$
Arealet av firkanten er omtrent $30{,}59 + 11{,}40 \approx 42{,}0$.

## Øvingsoppgaver
### oving-4: To mulige trekanter
- nivå: vanskelig

#### a)
I trekant $ABC$ er $a = 7$, $b = 10$ og $\angle A = 35^\circ$. Finn de mulige verdiene for $\angle B$.

##### Hint
Bruk sinussetningen for $\sin B$. Både $v$ og $180^\circ - v$ har samme sinusverdi.

##### Løsning
$$\sin B = \frac{10 \cdot \sin 35^\circ}{7} \approx 0{,}819$$
$$B \approx 55{,}0^\circ \quad\text{eller}\quad B \approx 180^\circ - 55{,}0^\circ = 125{,}0^\circ$$
Begge gir en vinkelsum under $180^\circ$ ($35^\circ + 125^\circ = 160^\circ$), så det finnes to trekanter.

### oving-5: Høyden av et tårn
- nivå: vanskelig

#### a)
Fra punktet $P$ på bakken ser du toppen av et tårn i $45^\circ$ vinkel over bakken. Du går 50 m rett bort fra tårnet til punktet $Q$, og da er vinkelen $30^\circ$. Finn høyden $h$ av tårnet.

##### Hint
La $x$ være avstanden fra $P$ til foten av tårnet. Da er $h = x \cdot \tan 45^\circ$ og $h = (x + 50) \cdot \tan 30^\circ$.

##### Løsning
$\tan 45^\circ = 1$ gir $h = x$. Med $\tan 30^\circ = \frac{1}{\sqrt{3}}$:
$$x = \frac{x + 50}{\sqrt{3}} \quad\Rightarrow\quad x(\sqrt{3} - 1) = 50 \quad\Rightarrow\quad x = \frac{50}{\sqrt{3} - 1} = 25(\sqrt{3} + 1)$$
Tårnet er $h = 25(\sqrt{3} + 1) \approx 68{,}3$ m høyt.

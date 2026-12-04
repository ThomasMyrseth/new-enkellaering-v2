---
tittel: Sinus-, cosinus- og arealsetningen
rekkefølge: 2
---
I en vilkårlig trekant $ABC$ står siden $a$ motsatt vinkel $A$, $b$ motsatt $B$ og $c$ motsatt $C$. Tre setninger lar oss regne ut sider, vinkler og areal uten rett vinkel.

## Regler
- **Arealsetningen** (to sider og vinkelen mellom): $$T = \frac{1}{2} \cdot b \cdot c \cdot \sin A$$
- **Sinussetningen**: $$\frac{\sin A}{a} = \frac{\sin B}{b} = \frac{\sin C}{c}$$
- **Cosinussetningen**: $$a^2 = b^2 + c^2 - 2bc \cdot \cos A$$

## Nøkkelpunkter
- Velg setning ut fra hva du kjenner: to sider og vinkelen mellom gir cosinus- eller arealsetningen. En side og to vinkler gir sinussetningen. Tre sider gir cosinussetningen for en vinkel.
- Når $A = 90^\circ$, er $\cos A = 0$, og cosinussetningen blir Pytagoras' setning.
- Begrunnelsen for arealsetningen: høyden fra $C$ ned på $c$ er $h = b \cdot \sin A$, og arealet er $\frac{1}{2} \cdot c \cdot h$. Sinussetningen følger av å skrive arealet på tre måter.
- Sinussetningen kan gi to mulige vinkler, se [sammensatte problemer](kb:1t/trigonometri/sammensatte-problemer).
- Se figuren [Cosinussetningen og arealsetningen](kb:1t/trigonometri/figur/trekant-trigonometri) for hvordan $a$ og arealet endrer seg med vinkelen $A$.

## Eksamensoppgaver
### eksamen-5: Eksakt sinusverdi, areal og cosinussetningen
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 5
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En likesidet trekant har sider med lengde 4. Høyden deler den i to like rettvinklede trekanter. Bruk dette til å vise at $\sin 30^\circ = \cos 60^\circ = \frac{1}{2}$.

##### Hint
I hver halvdel er hypotenusen 4, og den korteste kateten er halve grunnlinjen. Hvilken vinkel står motsatt den korteste kateten?

##### Løsning
Hver halvdel har vinklene $30^\circ$, $60^\circ$ og $90^\circ$, hypotenus 4 og korteste katet 2. Den korteste kateten står motsatt $30^\circ$ og ligger inntil $60^\circ$:
$$\sin 30^\circ = \frac{2}{4} = \frac{1}{2}, \qquad \cos 60^\circ = \frac{2}{4} = \frac{1}{2}$$

#### b)
I trekant $ABC$ er $AB = 8$, $AC = 5$ og $\angle A = 30^\circ$. Bestem arealet av trekanten.

##### Hint
Bruk arealsetningen med vinkelen mellom de to kjente sidene.

##### Løsning
$$T = \frac{1}{2} \cdot 8 \cdot 5 \cdot \sin 30^\circ = 20 \cdot \frac{1}{2} = 10$$

#### c)
I trekant $PQR$ er $PQ = 5$, $PR = 8$ og $\angle P = 60^\circ$. Bestem lengden av siden $QR$.

##### Hint
Bruk cosinussetningen. $\cos 60^\circ = \frac{1}{2}$.

##### Løsning
$$QR^2 = 5^2 + 8^2 - 2 \cdot 5 \cdot 8 \cdot \cos 60^\circ = 25 + 64 - 40 = 49$$
$$QR = 7$$

### eksamen-6: Sider ut fra areal og en stump vinkel
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 2
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
I trekant $ABC$ er $AB = 6$, $\angle A = 120^\circ$ og arealet $9\sqrt{3}$. Bestem lengdene av $AC$ og $BC$ eksakt.

##### Hint
Bruk arealsetningen for å finne $AC$, og cosinussetningen for $BC$. $\sin 120^\circ = \frac{\sqrt{3}}{2}$ og $\cos 120^\circ = -\frac{1}{2}$.

##### Løsning
$$\frac{1}{2} \cdot 6 \cdot AC \cdot \frac{\sqrt{3}}{2} = 9\sqrt{3} \quad\Rightarrow\quad \frac{3\sqrt{3}}{2} \cdot AC = 9\sqrt{3} \quad\Rightarrow\quad AC = 6$$
$$BC^2 = 6^2 + 6^2 - 2 \cdot 6 \cdot 6 \cdot \left(-\frac{1}{2}\right) = 36 + 36 + 36 = 108$$
$$BC = \sqrt{108} = 6\sqrt{3}$$

## Øvingsoppgaver
### oving-2: Bruk sinussetningen
- nivå: middels

#### a)
I trekant $ABC$ er $\angle A = 40^\circ$, $\angle B = 75^\circ$ og $a = 8$. Finn $b$ og $\angle C$.

##### Hint
Vinkelsummen er $180^\circ$. Bruk $\frac{b}{\sin B} = \frac{a}{\sin A}$.

##### Løsning
$$\angle C = 180^\circ - 40^\circ - 75^\circ = 65^\circ$$
$$b = \frac{8 \cdot \sin 75^\circ}{\sin 40^\circ} \approx 12{,}0$$

### oving-3: Begrunn arealsetningen
- nivå: middels

#### a)
Tegn en trekant $ABC$ med spiss vinkel $A$, og la $h$ være høyden fra $C$ ned på siden $c = AB$. Vis at arealet er $T = \frac{1}{2} \cdot b \cdot c \cdot \sin A$.

##### Hint
Høyden deler trekanten slik at det blir en rettvinklet trekant med hypotenus $b = AC$.

##### Løsning
I den rettvinklede trekanten med hypotenus $AC = b$ er $h$ motstående katet til $A$:
$$\sin A = \frac{h}{b} \quad\Rightarrow\quad h = b \cdot \sin A$$
Arealet av en trekant er grunnlinje ganger høyde delt på 2:
$$T = \frac{1}{2} \cdot c \cdot h = \frac{1}{2} \cdot b \cdot c \cdot \sin A$$

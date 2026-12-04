---
tittel: Areal, omkrets og volum
rekkefølge: 3
---
Mange praktiske oppgaver handler om å dele en figur i kjente deler: trekanter, rektangler, trapeser og sirkeldeler. For volum av en avkortet kjegle kan du ta en hel kjegle og trekke fra toppen.

## Regler
- **Trekant**: $$A = \frac{g \cdot h}{2}$$
- **Parallellogram**: $$A = g \cdot h$$
- **Trapes** (parallelle sider $a$ og $b$): $$A = \frac{(a + b) \cdot h}{2}$$
- **Sirkel**: $$A = \pi r^2 \qquad O = 2\pi r$$
- **Sylinder**: $$V = \pi r^2 h$$
- **Kjegle**: $$V = \frac{\pi r^2 h}{3}$$
- **Pytagoras** (rettvinklet trekant, hypotenus $c$): $$a^2 + b^2 = c^2$$

## Nøkkelpunkter
- Omkretsen av en halvsirkel er halve sirkelbuen pluss diameteren.
- Høyden i en trekant står vinkelrett på grunnlinjen. Den kan ligge utenfor trekanten.
- På del 1 svarer du med $\pi$, for eksempel $3\pi$, eller bruker $\pi \approx 3{,}14$.
- Avkortet kjegle: finn høyden til hele kjeglen med formlikhet, og regn ut volum av hel kjegle minus toppen.
- $1\text{ m}^3 = 1000$ liter.

## Eksamensoppgaver
### eksamen-5: Areal av fire figurer
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 9
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Bestem arealet av hver figur. Koordinatene er hjørnene.

1. Trekant: $(0, 0)$, $(3, 5)$ og $(8, 0)$
2. Parallellogram: $(2, 0)$, $(7, 0)$, $(9, 4)$ og $(4, 4)$
3. Trapes: $(0, 0)$, $(10, 0)$, $(8, 4)$ og $(3, 4)$
4. Tre firedeler av en sirkel med radius 2

##### Hint
Finn grunnlinjen langs $x$-aksen og høyden som avstanden opp til det høyeste punktet. Trapeset har parallelle sider på $y = 0$ og $y = 4$.

##### Løsning
1. Grunnlinje 8, høyde 5: $A = \frac{8 \cdot 5}{2} = 20$
2. Grunnlinje 5, høyde 4: $A = 5 \cdot 4 = 20$
3. Parallelle sider 10 og 5, høyde 4: $A = \frac{(10 + 5) \cdot 4}{2} = 30$
4. $A = \frac{3}{4} \cdot \pi \cdot 2^2 = 3\pi \approx 9{,}42$

### eksamen-6: Halvsirkel eller trekant?
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 4
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING

#### a)
Et bed har form som en halvsirkel med radius 2,0 m. Et annet bed har form som en likebeint trekant med grunnlinje 6,0 m og høyde 2,0 m. Hvilket bed har størst areal, og hvilket har størst omkrets?

##### Hint
For trekanten: høyden deler grunnlinjen i to like deler på 3,0 m. Bruk Pytagoras for å finne de skrå sidene.

##### Løsning
Areal:
$$\text{halvsirkel: } \frac{\pi \cdot 2^2}{2} = 2\pi \approx 6{,}28 \qquad \text{trekant: } \frac{6 \cdot 2}{2} = 6$$
Omkrets. Halvsirkelen: $\pi \cdot 2 + 4 \approx 10{,}3$. De skrå sidene i trekanten er $\sqrt{3^2 + 2^2} = \sqrt{13} \approx 3{,}6$, så omkretsen er omtrent $6 + 2 \cdot 3{,}6 = 13{,}2$.

Halvsirkelen har størst areal, og trekanten har størst omkrets.

### eksamen-7: Volum av en avkortet kjegle
- eksamen: 2P vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V24_LK20.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/2P_2024_V%C3%A5r_L%C3%98SNING

#### a)
En stor plantekasse i betong skal ha form som en rett avkortet kjegle. Bunnen skal ha radius 1,2 m, toppen radius 0,6 m og høyden 0,9 m. Kassen skal stå på en kvadratisk plate med areal $6\text{ m}^2$. Vis at bunnen får plass på platen.

##### Hint
Finn sidelengden i kvadratet, og sammenlign med diameteren til bunnen.

##### Løsning
Sidelengden er $\sqrt{6} \approx 2{,}45$ m. Diameteren til bunnen er $2 \cdot 1{,}2 = 2{,}4$ m. Siden $2{,}4 < 2{,}45$, får bunnen plass.

#### b)
Hvor høy er hele kjeglen som plantekassen er kuttet fra?

##### Hint
Toppradien er halvparten av bunnradien. Bruk formlikhet mellom hele kjeglen og den lille toppen.

##### Løsning
La $H$ være høyden til hele kjeglen. Toppen er en kjegle med høyde $H - 0{,}9$ og radius 0,6.
$$\frac{H - 0{,}9}{H} = \frac{0{,}6}{1{,}2} = \frac{1}{2} \quad\Rightarrow\quad H = 1{,}8$$
Hele kjeglen er 1,8 m høy.

#### c)
Hvor mye betong går med hvis plantekassen er massiv?

##### Hint
Volum av hel kjegle minus volum av toppen.

##### Løsning
$$V = \frac{\pi \cdot 1{,}2^2 \cdot 1{,}8}{3} - \frac{\pi \cdot 0{,}6^2 \cdot 0{,}9}{3} = 0{,}864\pi - 0{,}108\pi = 0{,}756\pi \approx 2{,}38$$
Det går med omtrent 2,4 m³ betong.

## Øvingsoppgaver
### oving-3: Vann i en tank
- nivå: middels

#### a)
En sylinderformet tank har radius 0,5 m og høyde 1,2 m. Hvor mange liter rommer tanken?

##### Hint
Regn ut volumet i kubikkmeter og gang med 1000.

##### Løsning
$$V = \pi \cdot 0{,}5^2 \cdot 1{,}2 = 0{,}3\pi \approx 0{,}942\text{ m}^3$$
Tanken rommer omtrent 942 liter.

### oving-4: Gjerde rundt et område
- nivå: vanskelig

#### a)
En rektangulær hundegård er 3 m lengre enn den er bred, og arealet er $40\text{ m}^2$. Hvor mange meter gjerde trengs rundt hundegården?

##### Hint
La bredden være $x$. Da er lengden $x + 3$, og $x(x + 3) = 40$. Prøv deg fram med hele tall, eller bruk CAS.

##### Løsning
$$x(x + 3) = 40 \quad\Rightarrow\quad x^2 + 3x - 40 = 0 \quad\Rightarrow\quad (x - 5)(x + 8) = 0$$
Bredden må være positiv, så $x = 5$. Hundegården er 5 m bred og 8 m lang. Omkretsen er
$$2 \cdot 5 + 2 \cdot 8 = 26$$
Det trengs 26 m gjerde.

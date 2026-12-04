---
tittel: Optimering og tangenter
rekkefølge: 3
---
Optimering betyr å finne største eller minste verdi av en størrelse. Vi uttrykker størrelsen som en funksjon av én variabel og bruker den deriverte. Tangentlikningen brukes til å finne tangenter med gitte egenskaper.

## Regler
- **Størst eller minst verdi** ($f$ kontinuerlig på $[a, b]$): $$\text{sammenlign } f(a),\; f(b) \text{ og } f(x_0) \text{ der } f'(x_0) = 0$$
- **Tangenten i** $(t, f(t))$: $$y = f'(t)(x - t) + f(t)$$
- **Tangent gjennom et gitt punkt** $(p, q)$ (løs for $t$): $$q = f'(t)(p - t) + f(t)$$

## Nøkkelpunkter
- Lag en skisse og sett navn på variabelen. Skriv størrelsen som funksjon av denne ene variabelen.
- Finn definisjonsmengden ut fra situasjonen, og husk endepunktene.
- En tangent gjennom origo: sett $x = 0$ og $y = 0$ i tangentlikningen.
- På del 2 kan du løse $f'(x) = 0$ med CAS, men vis hvilken funksjon du deriverer.

## Eksamensoppgaver
### eksamen-3: Største rektangel under en graf
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 3
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = 100 \cdot 0{,}7^x$. Et rektangel $ABCD$ har hjørnet $A\big(a, f(a)\big)$ der $a \in [0, 4]$. $B$ og $C$ har førstekoordinat 4, og $C$ og $D$ har andrekoordinat 150. Uttrykk lengdene $AB$ og $AD$ ved $a$.

##### Hint
$B$ har samme andrekoordinat som $A$, og $D$ har samme førstekoordinat som $A$.

##### Løsning
$$AB = 4 - a \qquad AD = 150 - f(a) = 150 - 100 \cdot 0{,}7^a$$

#### b)
Bruk derivasjon til å bestemme det største arealet rektangelet kan få.

##### Hint
$T(a) = (4 - a)\left(150 - 100 \cdot 0{,}7^a\right)$. Løs $T'(a) = 0$ med CAS og sjekk endepunktene.

##### Løsning
$$T(a) = (4 - a)\left(150 - 100 \cdot 0{,}7^a\right)$$
CAS gir $T'(a) = 0$ for $a \approx 0{,}93$, og
$$T(0{,}93) \approx 240{,}2$$
Endepunktene gir $T(0) = 200$ og $T(4) = 0$. Det største arealet er omtrent 240.

### eksamen-4: Tangent gjennom origo
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Funksjonen er $f(x) = 2\ln x$. Tangenten til grafen i punktet $B$ går gjennom $A(0, 0)$. Bestem eksakte koordinater til $B$.

##### Hint
Sett $B = (t, 2\ln t)$. Tangenten må gå gjennom $(0, 0)$.

##### Løsning
$f'(t) = \frac{2}{t}$. Tangenten i $B$ er $y = \frac{2}{t}(x - t) + 2\ln t$. Med $x = 0$ og $y = 0$:
$$0 = -2 + 2\ln t \quad\Rightarrow\quad \ln t = 1 \quad\Rightarrow\quad t = e$$
$$B = (e, 2)$$

#### b)
Punktet $C$ ligger på linja $y = x$ slik at $\angle ACB = 90^{\circ}$. Bestem det eksakte arealet av trekant $ABC$.

##### Hint
$C$ er fotpunktet for normalen fra $B$ ned på $y = x$. Bruk $C = (c, c)$ og $\overrightarrow{CB} \cdot [1, 1] = 0$.

##### Løsning
$$\overrightarrow{CB} \cdot [1, 1] = (e - c) + (2 - c) = 0 \quad\Rightarrow\quad c = \frac{e + 2}{2}$$
$$|AC| = \sqrt{2} \cdot \frac{e + 2}{2} \qquad |CB| = \left|\left[\frac{e - 2}{2}, \frac{2 - e}{2}\right]\right| = \sqrt{2} \cdot \frac{e - 2}{2}$$
$$A_{ABC} = \frac{1}{2}|AC| \cdot |CB| = \frac{1}{2} \cdot 2 \cdot \frac{(e + 2)(e - 2)}{4} = \frac{e^2 - 4}{4}$$

## Øvingsoppgaver
### oving-4: Største eske
- nivå: middels

#### a)
Fra et papp-ark på 30 cm ganger 20 cm klipper vi bort et kvadrat med side $x$ i hvert hjørne og bretter opp kantene til en eske uten lokk. Finn $x$ som gir størst volum, og regn ut volumet.

##### Hint
$V(x) = x(30 - 2x)(20 - 2x)$ med $0 < x < 10$.

##### Løsning
$$V(x) = 4x^3 - 100x^2 + 600x \qquad V'(x) = 12x^2 - 200x + 600$$
$$V'(x) = 0 \quad\Rightarrow\quad x = \frac{25 - 5\sqrt{7}}{3} \approx 3{,}92$$
Den andre løsningen, $x \approx 12{,}7$, er utenfor definisjonsmengden.
$$V(3{,}92) \approx 1056$$
Det største volumet er omtrent $1056 \text{ cm}^3$.

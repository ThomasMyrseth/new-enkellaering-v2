---
tittel: Optimering med derivasjon
rekkefølge: 3
---
I et optimeringsproblem skal en størrelse bli størst eller minst mulig. Vi uttrykker størrelsen som en funksjon av én variabel, finner nullpunktene til den deriverte og sjekker endepunktene.

## Regler
- **Toppunkt eller bunnpunkt** (indre punkt): $$f'(a) = 0 \text{ og fortegnsskifte}$$
- **Lukket intervall** $[a, b]$: $$\text{største verdi} = \max\big(f(a),\ f(b),\ f(\text{nullpunktene til } f')\big)$$
- **Pris som endres i trinn** ($k$ trinn): $$I(k) = (\text{pris} + k \cdot \Delta p)(\text{antall} - k \cdot \Delta n)$$

## Nøkkelpunkter
- Tegn figur og sett navn på variablene. Skriv opp hvilke verdier variabelen kan ha.
- Bruk betingelsen i oppgaven til å fjerne den ene variabelen.
- Sjekk endepunktene. Det største arealet kan ligge i et endepunkt hvis den deriverte ikke har noe nullpunkt i intervallet.
- På del 2 kan du finne toppunktet med graftegner eller CAS, men forklar hvorfor det er størst.

## Eksamensoppgaver
### eksamen-4: Rektangel mellom en graf og en linje
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 3
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Funksjonen $f$ er gitt ved $f(x) = 80 \cdot 0{,}75^x$. Rektangelet $ABCD$ har hjørnet $A(a, f(a))$ på grafen, der $a \in [0, 6]$. Punktene $B$ og $C$ har førstekoordinat 6, og punktene $C$ og $D$ har andrekoordinat 100. Uttrykk lengdene $AB$ og $AD$ ved $a$.

##### Hint
$AB$ er vannrett fra $x = a$ til $x = 6$. $AD$ er loddrett fra $y = f(a)$ til $y = 100$.

##### Løsning
$$AB = 6 - a, \qquad AD = 100 - 80 \cdot 0{,}75^a$$

#### b)
Bruk derivasjon til å bestemme det største arealet rektangelet kan få.

##### Hint
$T(a) = AB \cdot AD$. Løs $T'(a) = 0$ med CAS, og sammenlign med endepunktene.

##### Løsning
$$T(a) = (6 - a)\left(100 - 80 \cdot 0{,}75^a\right)$$
CAS gir $T'(a) = 0$ for $a \approx 1{,}92$, og $T(1{,}92) \approx 220{,}1$. I endepunktene er $T(0) = 120$ og $T(6) = 0$. Største areal er omtrent 220.

### eksamen-5: Utleie av parkeringsplasser
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
Henrik leier ut parkeringsplasser for 800 kr per plass per måned, og da er alle plassene utleid. For hver gang han øker prisen med 40 kr, blir én plass mindre utleid. Ved prisen 1280 kr får han samme inntekt som nå. Vis at han har 32 plasser.

##### Hint
1280 kr er 12 prisøkninger på 40 kr. Kall antall plasser $N$.

##### Løsning
$$800N = 1280(N - 12) \quad\Rightarrow\quad 480N = 15\,360 \quad\Rightarrow\quad N = 32$$

#### b)
Hva er den største månedlige inntekten Henrik kan få?

##### Hint
Med $k$ prisøkninger er inntekten $I(k) = (800 + 40k)(32 - k)$.

##### Løsning
$$I'(k) = 40(32 - k) - (800 + 40k) = 480 - 80k = 0 \quad\Rightarrow\quad k = 6$$
Prisen 1040 kr gir 26 utleide plasser og inntekten $I(6) = 1040 \cdot 26 = 27\,040$ kr.

## Øvingsoppgaver
### oving-4: Eske med minst materiale
- nivå: vanskelig

#### a)
En eske uten lokk skal ha kvadratisk bunn med side $x$ dm og volum 32 dm³. Finn målene som gir minst materialforbruk.

##### Hint
Høyden er $h = \frac{32}{x^2}$. Overflaten er bunnen pluss fire sider: $S = x^2 + 4xh$.

##### Løsning
$$S(x) = x^2 + 4x \cdot \frac{32}{x^2} = x^2 + \frac{128}{x}$$
$$S'(x) = 2x - \frac{128}{x^2} = 0 \quad\Rightarrow\quad x^3 = 64 \quad\Rightarrow\quad x = 4$$
$S'$ skifter fra negativ til positiv, så det er et bunnpunkt. Bunnen blir 4 dm × 4 dm, høyden $h = 2$ dm, og materialforbruket $S(4) = 48$ dm².

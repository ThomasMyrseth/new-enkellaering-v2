---
tittel: Uendelige geometriske rekker
rekkefølge: 3
---
En uendelig geometrisk rekke har en endelig sum bare når leddene blir mindre og mindre. Da sier vi at rekken konvergerer. Når kvotienten inneholder $x$, får vi et konvergensområde.

## Regler
- **Konvergens**: rekken konvergerer når $$-1 < k < 1$$
- **Summen av en konvergent rekke**: $$S = \frac{a_1}{1 - k}$$
- **Konvergensområde** (kvotienten er et uttrykk $k(x)$): løs $$-1 < k(x) < 1$$

## Nøkkelpunkter
- Finn alltid kvotienten først, og sjekk at $-1 < k < 1$ før du bruker sumformelen.
- Når $k = \frac{2}{x}$ eller lignende, må du løse en ulikhet med $x$ i nevneren. Del opp i $x > 0$ og $x < 0$, eller bruk $|k| < 1$.
- Har du funnet en $x$ som gir ønsket sum, må du sjekke at den ligger i konvergensområdet.
- En periodisk desimalbrøk som $0{,}363636\dots$ er en uendelig geometrisk rekke: $0{,}36 + 0{,}0036 + \dots$
- Ball-oppgaver: ballen går både ned og opp etter hvert sprett. Første fall telles én gang.

## Eksamensoppgaver
### eksamen-2: Aritmetisk sum, konvergensområde og en sprettball
- eksamen: S2 høst 2025
- dato: 2025-11-17
- del: 1
- oppgave: 2
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S2_2025_h%C3%B8st_L%C3%98SNING

#### a)
Bestem summen av den aritmetiske rekken $$-4 + 1 + 6 + \dots + 96$$

##### Hint
Finn $d$ og antall ledd $n$ før du bruker summeformelen.

##### Løsning
Her er $d = 5$, og antall ledd er
$$n = \frac{96 - (-4)}{5} + 1 = 20 + 1 = 21$$
$$S_{21} = \frac{21\,(-4 + 96)}{2} = 21 \cdot 46 = 966$$

#### b)
Bestem konvergensområdet til den uendelige geometriske rekken $$4 + 4\left(\frac{1}{3} + x\right) + 4\left(\frac{1}{3} + x\right)^2 + \dots$$

##### Hint
Kvotienten er $k = \frac{1}{3} + x$. Løs den doble ulikheten $-1 < k < 1$.

##### Løsning
$$-1 < \frac{1}{3} + x < 1 \quad\Rightarrow\quad -\frac{4}{3} < x < \frac{2}{3}$$
Konvergensområdet er $x \in \left\langle -\frac{4}{3}, \frac{2}{3} \right\rangle$.

#### c)
En ball slippes fra 3 meters høyde. Hver gang den treffer bakken, spretter den opp til 60 % av høyden den falt fra. Hvor langt beveger ballen seg totalt?

##### Hint
Ballen faller 3 m først. Etter det går den opp og ned like langt hver gang: $1{,}8$ m, $1{,}08$ m, …

##### Løsning
Høydene etter sprett danner en uendelig geometrisk rekke med $a_1 = 1{,}8$ og $k = 0{,}6$. Ballen går hver høyde to ganger (opp og ned):
$$3 + 2 \cdot \frac{1{,}8}{1 - 0{,}6} = 3 + 2 \cdot 4{,}5 = 12$$
Ballen beveger seg 12 meter totalt.

## Øvingsoppgaver
### oving-3: Periodisk desimaltall som brøk
- nivå: middels

#### a)
Skriv $0{,}363636\dots$ som en uendelig geometrisk rekke, og bruk den til å vise at $2{,}363636\dots = \frac{26}{11}$.

##### Hint
$0{,}363636\dots = 0{,}36 + 0{,}0036 + 0{,}000036 + \dots$ Hva er kvotienten?

##### Løsning
Rekken har $a_1 = 0{,}36$ og $k = 0{,}01$, så
$$0{,}3636\dots = \frac{0{,}36}{1 - 0{,}01} = \frac{36}{99} = \frac{4}{11}$$
$$2{,}3636\dots = 2 + \frac{4}{11} = \frac{26}{11}$$

### oving-4: Konvergensområde og sum med x i nevneren
- nivå: vanskelig

#### a)
Rekken $1 + \frac{2}{x} + \frac{4}{x^2} + \dots$ er en uendelig geometrisk rekke. Bestem konvergensområdet.

##### Hint
Kvotienten er $k = \frac{2}{x}$. Rekken konvergerer når $\left|\frac{2}{x}\right| < 1$.

##### Løsning
$$\left|\frac{2}{x}\right| < 1 \quad\Leftrightarrow\quad |x| > 2$$
Konvergensområdet er $x < -2$ eller $x > 2$.

#### b)
Bestem $x$ slik at summen av rekken blir 3.

##### Hint
Bruk $S = \frac{a_1}{1 - k}$ og forenkle brøken før du løser likningen. Sjekk svaret mot konvergensområdet.

##### Løsning
$$S = \frac{1}{1 - \frac{2}{x}} = \frac{x}{x - 2} = 3 \quad\Rightarrow\quad x = 3x - 6 \quad\Rightarrow\quad x = 3$$
$x = 3$ ligger i konvergensområdet, så svaret er $x = 3$.

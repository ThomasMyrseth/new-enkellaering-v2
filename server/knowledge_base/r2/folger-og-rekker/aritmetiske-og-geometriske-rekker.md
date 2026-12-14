---
tittel: Aritmetiske og geometriske rekker
rekkefølge: 1
---
I en aritmetisk rekke er differansen mellom to ledd fast. I en geometrisk rekke er forholdet fast. En uendelig geometrisk rekke har en sum når forholdstallet ligger mellom $-1$ og $1$.

## Regler
- **Aritmetisk rekke** (differanse $d$): $$a_n = a_1 + (n - 1)d \qquad S_n = \frac{n\,(a_1 + a_n)}{2}$$

  I en aritmetisk rekke legger du til det samme tallet $d$ for hvert nytt ledd. Her er $a_1$ første ledd, $a_n$ ledd nummer $n$ og $S_n$ summen av de $n$ første leddene. Fra $a_1$ til $a_n$ tar du $n - 1$ steg, så du legger til $d$ i alt $n - 1$ ganger.

  Sumformelen får du ved å skrive summen forlengs og baklengs under hverandre. Hvert par av ledd over hverandre har summen $a_1 + a_n$. Det er $n$ slike par, og da har du tatt med hvert ledd to ganger. Derfor deler du på 2.

  Eksempel: $5 + 8 + 11 + \dots$ med 15 ledd har $a_1 = 5$ og $d = 3$:

  $$a_{15} = 5 + 14 \cdot 3 = 47 \qquad S_{15} = \frac{15(5 + 47)}{2} = 390$$

  Vanlig feil: å regne $a_n = a_1 + n \cdot d$. Da får du ett ledd for mye. Sjekk med $n = 1$: formelen skal gi $a_1$.
- **Geometrisk rekke** (kvotient $k \neq 1$): $$a_n = a_1 \cdot k^{n-1} \qquad S_n = a_1 \cdot \frac{k^n - 1}{k - 1}$$

  I en geometrisk rekke ganger du med det samme tallet $k$ for hvert nytt ledd. Kvotienten er $k = \frac{a_2}{a_1}$. Fra $a_1$ til $a_n$ ganger du med $k$ i alt $n - 1$ ganger, derfor står det $k^{n-1}$.

  Sumformelen kommer av et triks. Gang summen med $k$, så forskyves alle leddene ett hakk. Trekker du $S_n$ fra $k \cdot S_n$, faller alle leddene bort unntatt to:

  $$k \cdot S_n - S_n = a_1 k^n - a_1 \;\Rightarrow\; S_n = a_1 \cdot \frac{k^n - 1}{k - 1}$$

  Er $k = 1$, deler du på null. Da er alle leddene like, og $S_n = n \cdot a_1$.

  Eksempel: $3 + 6 + 12 + \dots$ med 8 ledd har $a_1 = 3$ og $k = 2$. Da er $a_8 = 3 \cdot 2^7 = 384$ og

  $$S_8 = 3 \cdot \frac{2^8 - 1}{2 - 1} = 3 \cdot 255 = 765$$

  Vanlig feil: å bruke $k^n$ i formelen for $a_n$. Eksponenten er $n - 1$ for leddet, men $n$ i sumformelen.
- **Uendelig geometrisk rekke** ($-1 < k < 1$): $$S = \frac{a_1}{1 - k}$$

  En uendelig rekke har en sum $S$ når delsummene $S_n$ nærmer seg et fast tall. Da sier vi at rekken konvergerer. Når $-1 < k < 1$, blir $k^n$ mindre og mindre, og $k^n \to 0$. Setter du $k^n = 0$ i sumformelen for $S_n$, får du

  $$S = a_1 \cdot \frac{0 - 1}{k - 1} = \frac{a_1}{1 - k}$$

  Bruk formelen når rekken er geometrisk og du har sjekket at $|k| < 1$.

  Eksempel: $6 - 2 + \frac{2}{3} - \dots$ har $a_1 = 6$ og $k = -\frac{1}{3}$. Siden $|k| < 1$, er

  $$S = \frac{6}{1 - \left(-\frac{1}{3}\right)} = \frac{6}{\frac{4}{3}} = \frac{9}{2}$$

  Vanlig feil: å bruke formelen når $|k| \geq 1$. Rekken $1 + 2 + 4 + \dots$ vokser uten grense, men formelen gir $\frac{1}{1 - 2} = -1$. Pass også på fortegnet når $k$ er negativ: $1 - k$ blir da større enn 1.

## Nøkkelpunkter
- Sjekk typen: like differanser gir aritmetisk, like forhold gir geometrisk.

  Formlene for aritmetiske og geometriske rekker gjelder bare for sin egen type. Derfor må du først finne ut hva slags rekke du har. Regn ut differansene $a_2 - a_1$ og $a_3 - a_2$. Er de like, er rekken aritmetisk. Regn ut forholdene $\frac{a_2}{a_1}$ og $\frac{a_3}{a_2}$. Er de like, er rekken geometrisk.

  Eksempel: $2 + 6 + 18 + \dots$ har differansene $4$ og $12$, så den er ikke aritmetisk. Forholdene er $\frac{6}{2} = 3$ og $\frac{18}{6} = 3$. Rekken er geometrisk med $k = 3$.

  Rekken $1 + 4 + 9 + 16 + \dots$ har differansene $3, 5, 7$ og forholdene $4$ og $\frac{9}{4}$. Den er verken aritmetisk eller geometrisk, så ingen av formlene passer.

  Vanlig feil: å sjekke bare de to første leddene. To tall har alltid en differanse og et forhold. Du trenger minst tre ledd for å se om mønsteret holder.
- Konvergensområde: når $k$ inneholder $x$, løser du ulikheten $-1 < k < 1$.

  Konvergensområdet er alle $x$ der rekken har en sum. En geometrisk rekke konvergerer bare når $-1 < k < 1$. Er kvotienten et uttrykk i $x$, blir dette en dobbel ulikhet i $x$.

  Slik gjør du det:
  1. Finn kvotienten $k = \frac{a_2}{a_1}$ uttrykt ved $x$.
  2. Løs $-1 < k < 1$. Begge ulikhetene må være oppfylt.
  3. Skriv summen $S(x) = \frac{a_1}{1 - k}$ og oppgi at den gjelder i konvergensområdet.

  Eksempel: $\ln x + (\ln x)^2 + (\ln x)^3 + \dots$ har $a_1 = \ln x$ og $k = \ln x$.

  $$-1 < \ln x < 1 \;\Rightarrow\; e^{-1} < x < e$$

  Konvergensområdet er $\langle e^{-1}, e \rangle$, og der er $S(x) = \frac{\ln x}{1 - \ln x}$.

  Vanlig feil: å ta med endepunktene. For $k = 1$ og $k = -1$ konvergerer ikke rekken, så intervallet er åpent.
- Krymper en lengde med 10 %, blir arealet ganget med $0{,}9^2 = 0{,}81$ for hvert steg.

  Når alle lengder i en figur ganges med en faktor, ganges arealet med faktoren i andre. Et kvadrat med side $s$ har areal $s^2$. Blir siden $0{,}9s$, blir arealet $(0{,}9s)^2 = 0{,}81s^2$. Arealene danner derfor en geometrisk rekke med $k = 0{,}81$, mens lengdene har $k = 0{,}9$. For volum blir faktoren $0{,}9^3$.

  Eksempel: Et kvadrat har side 10 m. Hvert nye kvadrat har 10 % kortere side. Omkretsene er $40 + 36 + \dots$ med $k = 0{,}9$, og arealene er $100 + 81 + \dots$ med $k = 0{,}81$:

  $$S_{\text{omkrets}} = \frac{40}{1 - 0{,}9} = 400 \qquad S_{\text{areal}} = \frac{100}{1 - 0{,}81} = \frac{100}{0{,}19} \approx 526{,}3$$

  Vanlig feil: å bruke $k = 0{,}9$ for arealene. Det gir $\frac{100}{0{,}1} = 1000$, som er altfor mye.
- I praktiske oppgaver må leddene ofte være positive. Det gir et største antall ledd.

  En lengde, en masse eller et beløp kan ikke være null eller negativ. I en avtagende aritmetisk rekke ($d < 0$) blir leddene til slutt negative. Da må du stoppe ved det siste positive leddet. Dette gir det største antall ledd $n$, og summen regner du ut for akkurat denne $n$.

  Slik gjør du det:
  1. Skriv uttrykket for $a_n$.
  2. Løs ulikheten $a_n > 0$ for $n$.
  3. Velg det største heltallet som oppfyller ulikheten.
  4. Regn ut $a_n$ og $S_n$ for denne $n$.

  Eksempel: Et tau kuttes i biter på 50 cm, 47 cm, 44 cm, og så videre. Da er $a_n = 50 - 3(n - 1)$, og

  $$50 - 3(n - 1) > 0 \;\Rightarrow\; n < \frac{53}{3} \approx 17{,}7$$

  Det blir høyst 17 biter, med $a_{17} = 2$ og $S_{17} = \frac{17(50 + 2)}{2} = 442$ cm.

  Vanlig feil: å runde $17{,}7$ opp til 18. Da er $a_{18} = -1$, og en bit kan ikke ha negativ lengde.

## Eksamensoppgaver
### eksamen-1: To tårn av treplater
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 6
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Mia bygger et tårn av kvadratiske plater. Den nederste har sidelengde 4 m, og hver ny plate har 0,2 m kortere side enn platen under. Sett opp en aritmetisk rekke for summen av sidelengdene. Hvor mange plater kan det høyst bli, og hva er summen av sidelengdene da?

##### Hint
Sidelengden må være positiv: $a_n = 4 - 0{,}2(n - 1) > 0$.

##### Løsning
$$4 + 3{,}8 + 3{,}6 + \dots \qquad a_n = 4 - 0{,}2(n - 1)$$
$$4 - 0{,}2(n - 1) > 0 \quad\Rightarrow\quad n < 21$$
Det kan bli høyst 20 plater. Da er $a_{20} = 0{,}2$ og
$$S_{20} = \frac{20(4 + 0{,}2)}{2} = 42$$
Summen av sidelengdene er 42 m.

#### b)
Ola bygger et annet tårn. Den nederste platen har areal $36 \text{ m}^2$, og hver ny plate har 20 % kortere side enn platen under. Hvor stort kan det samlede arealet av platene bli?

##### Hint
Når siden ganges med $0{,}8$, ganges arealet med $0{,}8^2$.

##### Løsning
Arealene danner en geometrisk rekke med $a_1 = 36$ og $k = 0{,}64$. Siden $|k| < 1$, er
$$S = \frac{36}{1 - 0{,}64} = \frac{36}{0{,}36} = 100$$
Det samlede arealet kan ikke bli større enn $100 \text{ m}^2$.

## Øvingsoppgaver
### oving-1: Ledd og sum i en aritmetisk rekke
- nivå: lett

#### a)
En aritmetisk rekke har $a_1 = 3$ og $d = 4$. Finn $a_{20}$ og $S_{20}$.

##### Hint
Bruk $a_n = a_1 + (n - 1)d$ først.

##### Løsning
$$a_{20} = 3 + 19 \cdot 4 = 79 \qquad S_{20} = \frac{20(3 + 79)}{2} = 820$$

### oving-2: Konvergensområde
- nivå: vanskelig

#### a)
For hvilke $x$ konvergerer den geometriske rekken $1 + (2x - 1) + (2x - 1)^2 + \dots$? Finn summen uttrykt ved $x$.

##### Hint
Kvotienten er $k = 2x - 1$.

##### Løsning
$$-1 < 2x - 1 < 1 \quad\Rightarrow\quad 0 < x < 1$$
$$S(x) = \frac{1}{1 - (2x - 1)} = \frac{1}{2 - 2x}$$

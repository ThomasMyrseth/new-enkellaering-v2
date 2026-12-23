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
- regel: aritmetisk-rekke, uendelig-geometrisk-rekke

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

##### Svar
[antall plater] tall: 20
[sum av sidelengdene (m)] tall: 42

#### b)
Ola bygger et annet tårn. Den nederste platen har areal $36 \text{ m}^2$, og hver ny plate har 20 % kortere side enn platen under. Hvor stort kan det samlede arealet av platene bli?

##### Hint
Når siden ganges med $0{,}8$, ganges arealet med $0{,}8^2$.

##### Løsning
Arealene danner en geometrisk rekke med $a_1 = 36$ og $k = 0{,}64$. Siden $|k| < 1$, er
$$S = \frac{36}{1 - 0{,}64} = \frac{36}{0{,}36} = 100$$
Det samlede arealet kan ikke bli større enn $100 \text{ m}^2$.

##### Svar
tall: 100

## Øvingsoppgaver
### oving-1: Ledd og sum i en aritmetisk rekke
- nivå: lett
- regel: aritmetisk-rekke

#### a)
En aritmetisk rekke har $a_1 = 3$ og $d = 4$. Finn $a_{20}$ og $S_{20}$.

##### Hint
Bruk $a_n = a_1 + (n - 1)d$ først.

##### Løsning
$$a_{20} = 3 + 19 \cdot 4 = 79 \qquad S_{20} = \frac{20(3 + 79)}{2} = 820$$

##### Svar
[a_20] tall: 79
[S_20] tall: 820

### oving-2: Konvergensområde
- nivå: vanskelig
- regel: uendelig-geometrisk-rekke

#### a)
For hvilke $x$ konvergerer den geometriske rekken $1 + (2x - 1) + (2x - 1)^2 + \dots$? Finn summen uttrykt ved $x$.

##### Hint
Kvotienten er $k = 2x - 1$.

##### Løsning
$$-1 < 2x - 1 < 1 \quad\Rightarrow\quad 0 < x < 1$$
$$S(x) = \frac{1}{1 - (2x - 1)} = \frac{1}{2 - 2x}$$

## Flervalg
### flervalg-1
- regel: aritmetisk-rekke

En aritmetisk rekke har $a_1 = 7$ og $d = 3$. Hva er $a_{12}$?

- [x] $a_{12} = 40$
  Riktig. $a_{12} = 7 + (12 - 1) \cdot 3 = 7 + 33 = 40$.
- [ ] $a_{12} = 43$
  Du har regnet $a_1 + n \cdot d$. Fra $a_1$ til $a_{12}$ er det bare 11 steg, så det er $(n - 1)d$.
- [ ] $a_{12} = 33$
  Du har glemt første ledd. $(n - 1)d = 33$ skal legges til $a_1 = 7$.
- [ ] $a_{12} = 36$
  Du har bare regnet $n \cdot d = 12 \cdot 3$. Formelen er $a_n = a_1 + (n - 1)d$.

### flervalg-2
- regel: aritmetisk-rekke

Finn summen av de 10 første leddene i rekken $2 + 5 + 8 + \dots$

- [x] $S_{10} = 155$
  Riktig. $a_{10} = 2 + 9 \cdot 3 = 29$, så $S_{10} = \frac{10(2 + 29)}{2} = 155$.
- [ ] $S_{10} = 310$
  Du har glemt å dele på 2. Hvert ledd er tatt med to ganger når du parer $a_1 + a_n$.
- [ ] $S_{10} = 170$
  Du har brukt $a_{10} = 2 + 10 \cdot 3 = 32$. Det er bare 9 steg fra $a_1$ til $a_{10}$, så $a_{10} = 29$.
- [ ] $S_{10} = 29$
  Det er ledd nummer 10, ikke summen. Sett $a_{10} = 29$ inn i $S_n = \frac{n(a_1 + a_n)}{2}$.

### flervalg-3
- regel: geometrisk-rekke

En geometrisk rekke har $a_1 = 5$ og $k = 2$. Hva er $a_6$?

- [x] $a_6 = 160$
  Riktig. $a_6 = 5 \cdot 2^{6 - 1} = 5 \cdot 32 = 160$.
- [ ] $a_6 = 320$
  Du har brukt $k^n = 2^6$. Fra $a_1$ til $a_6$ ganger du med $k$ bare 5 ganger, så det er $k^{n-1}$.
- [ ] $a_6 = 100\,000$
  Du har regnet $(5 \cdot 2)^5$. Bare $k$ skal opphøyes: $5 \cdot 2^5$.
- [ ] $a_6 = 15$
  Du har lagt til 2 i stedet for å gange med 2. I en geometrisk rekke ganger du med $k$ for hvert nytt ledd.

### flervalg-4
- regel: geometrisk-rekke

Finn summen av de 5 første leddene i rekken $3 + 6 + 12 + \dots$

- [x] $S_5 = 93$
  Riktig. $a_1 = 3$ og $k = 2$ gir $S_5 = 3 \cdot \frac{2^5 - 1}{2 - 1} = 3 \cdot 31 = 93$.
- [ ] $S_5 = 45$
  Du har brukt $k^{n-1}$ i sumformelen. Den har $k^n$: $3 \cdot \left(2^5 - 1\right)$.
- [ ] $S_5 = 48$
  Det er ledd nummer 5, $a_5 = 3 \cdot 2^4$, ikke summen av de fem leddene.
- [ ] $S_5 = 96$
  Du har glemt $-1$ i telleren. Formelen er $a_1 \cdot \frac{k^n - 1}{k - 1}$.

### flervalg-5
- regel: uendelig-geometrisk-rekke

Finn summen av den uendelige rekken $12 + 4 + \frac{4}{3} + \dots$

- [x] $S = 18$
  Riktig. $k = \frac{4}{12} = \frac{1}{3}$, og $|k| < 1$. Da er $S = \frac{12}{1 - \frac{1}{3}} = \frac{12}{\frac{2}{3}} = 18$.
- [ ] $S = 9$
  Du har regnet $\frac{12}{1 + \frac{1}{3}}$. Nevneren er $1 - k$, og her er $k$ positiv.
- [ ] $S = 36$
  Du har delt på $k$ i stedet for på $1 - k$. Formelen er $S = \frac{a_1}{1 - k}$.
- [ ] Rekken har ingen sum.
  Rekken konvergerer fordi $k = \frac{1}{3}$ ligger mellom $-1$ og $1$.

### flervalg-6
- regel: uendelig-geometrisk-rekke

Finn summen av den uendelige rekken $8 - 4 + 2 - \dots$

- [x] $S = \frac{16}{3}$
  Riktig. $k = \frac{-4}{8} = -\frac{1}{2}$, så $S = \frac{8}{1 - \left(-\frac{1}{2}\right)} = \frac{8}{\frac{3}{2}} = \frac{16}{3}$.
- [ ] $S = 16$
  Du har mistet fortegnet til $k$. Med $k = -\frac{1}{2}$ blir nevneren $1 + \frac{1}{2} = \frac{3}{2}$.
- [ ] $S = \frac{8}{3}$
  Du har regnet kvotienten som $\frac{a_1}{a_2} = -2$. Kvotienten er $\frac{a_2}{a_1} = -\frac{1}{2}$.
- [ ] Rekken har ingen sum fordi $k$ er negativ.
  En negativ kvotient er ingen hindring. Rekken konvergerer når $-1 < k < 1$, og det gjelder for $k = -\frac{1}{2}$.

### flervalg-7
- regel: uendelig-geometrisk-rekke

For hvilke $x$ konvergerer den geometriske rekken $1 + \frac{x}{2} + \left(\frac{x}{2}\right)^2 + \dots$?

- [x] $-2 < x < 2$
  Riktig. $k = \frac{x}{2}$, og $-1 < \frac{x}{2} < 1$ gir $-2 < x < 2$.
- [ ] $-1 < x < 1$
  Du har satt kravet på $x$ i stedet for på $k$. Det er kvotienten $k = \frac{x}{2}$ som må ligge mellom $-1$ og $1$.
- [ ] $-2 \leq x \leq 2$
  Endepunktene er ikke med. For $x = 2$ er $k = 1$, og da vokser summen uten grense.
- [ ] $x < 2$
  Du har bare løst den ene ulikheten. Også $\frac{x}{2} > -1$ må gjelde, så $x > -2$.

---
tittel: Uendelige geometriske rekker
rekkefølge: 3
---
En uendelig geometrisk rekke har en endelig sum bare når leddene blir mindre og mindre. Da sier vi at rekken konvergerer. Når kvotienten inneholder $x$, får vi et konvergensområde.

## Regler
- **Konvergens**: rekken konvergerer når $$-1 < k < 1$$

  En uendelig rekke konvergerer når summen nærmer seg et bestemt tall jo flere ledd du tar med. En geometrisk rekke gjør det bare når kvotienten ligger mellom $-1$ og $1$.

  Hvorfor: summen av de $n$ første leddene er $a_1 \cdot \frac{1 - k^n}{1 - k}$. Er $-1 < k < 1$, går $k^n$ mot $0$ når $n$ vokser. Da nærmer summen seg et fast tall. Er $k \geq 1$ eller $k \leq -1$, blir leddene ikke mindre, og summen vokser uten grense eller hopper fram og tilbake.

  Eksempel: $8 + 4 + 2 + 1 + \dots$ har $k = 0{,}5$ og konvergerer. Rekken $1 - 1 + 1 - 1 + \dots$ har $k = -1$. Delsummene veksler mellom $1$ og $0$, så rekken divergerer.

  Vanlig feil: å glemme den nedre grensen. Rekken $1 - 2 + 4 - 8 + \dots$ har $k = -2$. Den er mindre enn $1$, men rekken divergerer likevel.
- **Summen av en konvergent rekke**: $$S = \frac{a_1}{1 - k}$$

  Summen av alle leddene er det første leddet delt på $1 - k$. Formelen gjelder bare når $-1 < k < 1$.

  Hvorfor: summen av de $n$ første leddene er $a_1 \cdot \frac{1 - k^n}{1 - k}$. Når $n$ går mot uendelig, går $k^n$ mot $0$, og det står igjen $\frac{a_1}{1 - k}$.

  Eksempel: $8 + 4 + 2 + 1 + \dots$ har $a_1 = 8$ og $k = 0{,}5$:

  $$S = \frac{8}{1 - 0{,}5} = 16$$

  Med negativ $k$: $10 - 5 + 2{,}5 - \dots$ har $k = -0{,}5$ og $S = \frac{10}{1 + 0{,}5} = \frac{20}{3}$.

  Et økonomisk eksempel: å få $1000$ kroner hvert år i all framtid, med $5\,\%$ rente, har nåverdien $\frac{1000}{1{,}05} + \frac{1000}{1{,}05^2} + \dots$. Her er $a_1 = \frac{1000}{1{,}05}$ og $k = \frac{1}{1{,}05}$, og summen blir $20\,000$ kroner.

  Vanlig feil: å bruke det andre leddet som $a_1$, eller å skrive $1 + k$ i nevneren når $k$ er positiv.
- **Konvergensområde** (kvotienten er et uttrykk $k(x)$): løs $$-1 < k(x) < 1$$

  Når kvotienten inneholder $x$, konvergerer rekken for noen $x$ og ikke for andre. Konvergensområdet er alle $x$ som gir $-1 < k(x) < 1$. Du finner det ved å løse den doble ulikheten.

  Slik gjør du det: finn $k(x)$ ved å dele et ledd på leddet foran. Løs $-1 < k(x) < 1$ ved å gjøre det samme på alle tre sider. Skriv svaret som et åpent intervall.

  Eksempel: rekken $1 + \frac{x - 1}{2} + \left(\frac{x - 1}{2}\right)^2 + \dots$ har $k = \frac{x - 1}{2}$:

  $$-1 < \frac{x - 1}{2} < 1 \;\Rightarrow\; -2 < x - 1 < 2 \;\Rightarrow\; -1 < x < 3$$

  Konvergensområdet er $\langle -1, 3\rangle$.

  Vanlig feil: å ta med endepunktene. For $x = 3$ er $k = 1$, og for $x = -1$ er $k = -1$. Da divergerer rekken, så intervallet skal være åpent.

## Nøkkelpunkter
- Finn alltid kvotienten først, og sjekk at $-1 < k < 1$ før du bruker sumformelen.

  Sumformelen $\frac{a_1}{1 - k}$ gir et tall for alle $k \neq 1$, også når rekken ikke har noen sum. Derfor må du sjekke konvergensen selv. Formelen advarer deg ikke.

  Slik gjør du det:

  1. Regn ut $k = \frac{a_2}{a_1}$ og kontroller med $\frac{a_3}{a_2}$.
  2. Sjekk at $-1 < k < 1$.
  3. Bruk sumformelen bare hvis kravet er oppfylt.

  Eksempel: $2 + 3 + 4{,}5 + \dots$ har $k = \frac{3}{2} = 1{,}5$. Rekken divergerer, og summen vokser uten grense. Formelen ville gitt $\frac{2}{1 - 1{,}5} = -4$. Det er tull: en sum av positive tall kan ikke bli negativ.

  Vanlig feil: å bruke formelen uten å se på $k$. Skriv sjekken i besvarelsen, for eksempel «$k = 0{,}5$, så rekken konvergerer».
- Når $k = \frac{2}{x}$ eller lignende, må du løse en ulikhet med $x$ i nevneren. Del opp i $x > 0$ og $x < 0$, eller bruk $|k| < 1$.

  Når $x$ står i nevneren, kan du ikke bare gange ulikheten med $x$. Er $x$ negativ, snur ulikhetstegnet. Det er derfor tryggest å bruke tallverdi eller dele opp i to tilfeller.

  Slik gjør du det med tallverdi: $-1 < k < 1$ er det samme som $|k| < 1$. For $k = \frac{3}{x}$ gir det $\frac{3}{|x|} < 1$, altså $|x| > 3$.

  Slik gjør du det med to tilfeller:

  - $x > 0$: $\frac{3}{x} < 1$ gir $x > 3$.
  - $x < 0$: $\frac{3}{x}$ er negativ, så $\frac{3}{x} < 1$ gjelder alltid. $-1 < \frac{3}{x}$ gir $-x > 3$ når du ganger med $x$ og snur tegnet, altså $x < -3$.

  Eksempel: rekken med $k = \frac{3}{x}$ konvergerer for $x < -3$ eller $x > 3$. Husk også at $x = 0$ aldri er med.

  Vanlig feil: å gange med $x$ uten å snu tegnet. Da får du bare $x > 3$ og mister alle de negative løsningene.
- Har du funnet en $x$ som gir ønsket sum, må du sjekke at den ligger i konvergensområdet.

  Sumformelen gjelder bare inne i konvergensområdet. Løser du $S(x) = c$, kan du få en $x$ der rekken ikke konvergerer. En slik løsning er falsk og må forkastes.

  Slik gjør du det:

  1. Finn konvergensområdet.
  2. Sett opp $S(x) = \frac{a_1}{1 - k(x)}$ og løs $S(x) = c$.
  3. Sjekk hver løsning mot konvergensområdet.

  Eksempel: $1 + \frac{x - 1}{2} + \left(\frac{x - 1}{2}\right)^2 + \dots$ konvergerer for $-1 < x < 3$, og summen er $S(x) = \frac{1}{1 - \frac{x - 1}{2}} = \frac{2}{3 - x}$. $S(x) = 4$ gir $x = 2{,}5$. Den ligger i området og er gyldig. $S(x) = \frac{1}{3}$ gir $x = -3$. Der er $k = -2$, så rekken divergerer. Da finnes det ingen $x$ som gir summen $\frac{1}{3}$.

  Vanlig feil: å stoppe når likningen er løst, uten å sjekke konvergensområdet.
- En periodisk desimalbrøk som $0{,}363636\dots$ er en uendelig geometrisk rekke: $0{,}36 + 0{,}0036 + \dots$

  Et desimaltall der et mønster gjentar seg i det uendelige, kan skrives som en uendelig geometrisk rekke. Hver ny periode er den forrige flyttet like mange plasser til høyre. Det betyr at du ganger med $0{,}1$ for hvert siffer i perioden.

  Slik gjør du det:

  1. Skriv tallet som en sum av perioder.
  2. Finn $a_1$ og $k$. To siffer i perioden gir $k = 0{,}01$.
  3. Bruk sumformelen og forkort brøken.

  Eksempel: $0{,}272727\dots = 0{,}27 + 0{,}0027 + 0{,}000027 + \dots$ har $a_1 = 0{,}27$ og $k = 0{,}01$:

  $$S = \frac{0{,}27}{1 - 0{,}01} = \frac{27}{99} = \frac{3}{11}$$

  Med ett siffer i perioden: $0{,}555\dots = \frac{0{,}5}{1 - 0{,}1} = \frac{5}{9}$.

  Vanlig feil: å bruke $k = 0{,}1$ når perioden har to siffer.
- Ball-oppgaver: ballen går både ned og opp etter hvert sprett. Første fall telles én gang.

  En ball som slippes, faller først ned. Etter hvert sprett går den opp og så ned like langt. Bare det første fallet er en enkelt strekning. Alle de andre høydene telles to ganger.

  Slik gjør du det:

  1. Skriv opp det første fallet $h$.
  2. Finn den første spretthøyden $a_1$. Den er en prosent av $h$.
  3. Spretthøydene danner en geometrisk rekke med $k$ lik prosenten.
  4. Total strekning er $h + 2 \cdot \frac{a_1}{1 - k}$.

  Eksempel: en ball slippes fra 2 meter og spretter opp til $75\,\%$ av fallhøyden. Første sprett er $1{,}5$ meter, og

  $$2 + 2 \cdot \frac{1{,}5}{1 - 0{,}75} = 2 + 2 \cdot 6 = 14$$

  Ballen beveger seg 14 meter.

  Vanlig feil: å regne $2 \cdot \frac{2}{1 - 0{,}75} = 16$. Da telles det første fallet to ganger, som om ballen også ble kastet opp 2 meter.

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
- regel: konvergensomrade, summen-av-en-konvergent-rekke

#### a)
Bestem summen av den aritmetiske rekken $$-4 + 1 + 6 + \dots + 96$$

##### Hint
Finn $d$ og antall ledd $n$ før du bruker summeformelen.

##### Løsning
Her er $d = 5$, og antall ledd er
$$n = \frac{96 - (-4)}{5} + 1 = 20 + 1 = 21$$
$$S_{21} = \frac{21\,(-4 + 96)}{2} = 21 \cdot 46 = 966$$

##### Svar
tall: 966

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

##### Svar
tall: 12

## Øvingsoppgaver
### oving-3: Periodisk desimaltall som brøk
- nivå: middels
- regel: summen-av-en-konvergent-rekke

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
- regel: konvergensomrade, summen-av-en-konvergent-rekke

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

##### Svar
løsninger: 3

## Flervalg
### flervalg-1
- regel: konvergens

Hvilken av de uendelige geometriske rekkene konvergerer?

- [x] $9 + 3 + 1 + \frac{1}{3} + \dots$
  Riktig. $k = \frac{3}{9} = \frac{1}{3}$, og $-1 < \frac{1}{3} < 1$.
- [ ] $1 - 2 + 4 - 8 + \dots$
  $k = -2$ er mindre enn $1$, men også mindre enn $-1$. Kravet er $-1 < k < 1$, så rekken divergerer.
- [ ] $1 - 1 + 1 - 1 + \dots$
  $k = -1$. Grensen er ikke med, så rekken divergerer. Delsummene veksler mellom $1$ og $0$.
- [ ] $2 + 3 + 4{,}5 + \dots$
  $k = 1{,}5 > 1$. Leddene blir større og større, og summen vokser uten grense.

### flervalg-2
- regel: summen-av-en-konvergent-rekke

Hva er summen av den uendelige rekken $12 + 4 + \frac{4}{3} + \dots$?

- [x] $18$
  Riktig. $a_1 = 12$ og $k = \frac{1}{3}$ gir $S = \frac{12}{1 - \frac{1}{3}} = \frac{12}{\frac{2}{3}} = 18$.
- [ ] $9$
  Du har skrevet $1 + k$ i nevneren. Med positiv $k$ er nevneren $1 - k = \frac{2}{3}$.
- [ ] $6$
  Du har brukt det andre leddet, $4$, som $a_1$. Telleren skal være det første leddet, $12$.
- [ ] $36$
  Du har delt på $k$. Formelen er $S = \frac{a_1}{1 - k}$.

### flervalg-3
- regel: summen-av-en-konvergent-rekke, konvergens

Hva er summen av den uendelige rekken $6 - 3 + 1{,}5 - \dots$?

- [x] $4$
  Riktig. $k = \frac{-3}{6} = -0{,}5$, så $S = \frac{6}{1 - (-0{,}5)} = \frac{6}{1{,}5} = 4$.
- [ ] $12$
  Du har brukt $k = 0{,}5$ og mistet fortegnet. Leddene skifter fortegn, så $k = -0{,}5$ og nevneren blir $1{,}5$.
- [ ] $-2$
  Du har brukt det andre leddet, $-3$, som $a_1$. Telleren skal være det første leddet, $6$.
- [ ] Rekken divergerer, fordi $k$ er negativ.
  En negativ kvotient er ingen hindring. Kravet er $-1 < k < 1$, og $k = -0{,}5$ oppfyller det.

### flervalg-4
- regel: konvergens, summen-av-en-konvergent-rekke

Hva er summen av den uendelige rekken $2 + 3 + 4{,}5 + \dots$?

- [x] Rekken har ingen sum, fordi $k = 1{,}5$.
  Riktig. $k = \frac{3}{2} = 1{,}5 > 1$, så rekken divergerer og summen vokser uten grense.
- [ ] $-4$
  Det er hva formelen gir, $\frac{2}{1 - 1{,}5}$. Men formelen gjelder bare når $-1 < k < 1$. En sum av positive tall kan ikke bli negativ.
- [ ] $9{,}5$
  Det er summen av de tre første leddene. Rekken er uendelig, og leddene blir stadig større.
- [ ] $4$
  Du har regnet $\frac{2}{1{,}5 - 1}$. Rekken divergerer fordi $k > 1$, så den har ingen sum.

### flervalg-5
- regel: konvergensomrade

Rekken $1 + \frac{x - 1}{2} + \left(\frac{x - 1}{2}\right)^2 + \dots$ har kvotienten $k = \frac{x - 1}{2}$. Hva er konvergensområdet?

- [x] $\langle -1, 3\rangle$
  Riktig. $-1 < \frac{x - 1}{2} < 1$ gir $-2 < x - 1 < 2$, altså $-1 < x < 3$.
- [ ] $[-1, 3]$
  Endepunktene er ikke med. For $x = 3$ er $k = 1$, og for $x = -1$ er $k = -1$. Da divergerer rekken.
- [ ] $\langle -3, 1\rangle$
  Du har trukket fra $1$ i stedet for å legge til. Fra $-2 < x - 1 < 2$ legger du til $1$ på alle tre sider.
- [ ] $\langle 0, 2\rangle$
  Du har glemt å gange med $2$ på alle tre sider. $-1 < \frac{x - 1}{2} < 1$ gir $-2 < x - 1 < 2$.

### flervalg-6
- regel: konvergensomrade

En uendelig geometrisk rekke har kvotienten $k = \frac{3}{x}$. For hvilke $x$ konvergerer den?

- [x] $x < -3$ eller $x > 3$
  Riktig. $\left|\frac{3}{x}\right| < 1$ gir $|x| > 3$.
- [ ] $x > 3$
  Du har mistet de negative løsningene. For $x = -4$ er $k = -0{,}75$, og rekken konvergerer.
- [ ] $-3 < x < 3$
  Du har snudd ulikheten. Er $|x|$ liten, blir $\left|\frac{3}{x}\right|$ stor. Kravet $\left|\frac{3}{x}\right| < 1$ gir $|x| > 3$.
- [ ] Alle $x \neq 0$
  $x \neq 0$ trengs for at rekken skal være definert. Men den konvergerer bare når $\left|\frac{3}{x}\right| < 1$, altså $|x| > 3$.

### flervalg-7
- regel: summen-av-en-konvergent-rekke

Skriv $0{,}454545\dots$ som en brøk.

- [x] $\frac{5}{11}$
  Riktig. $0{,}45 + 0{,}0045 + \dots$ har $a_1 = 0{,}45$ og $k = 0{,}01$, så $S = \frac{0{,}45}{0{,}99} = \frac{45}{99} = \frac{5}{11}$.
- [ ] $\frac{1}{2}$
  Du har brukt $k = 0{,}1$. Perioden har to siffer, så hver periode er flyttet to plasser: $k = 0{,}01$.
- [ ] $\frac{9}{20}$
  Det er $0{,}45$, bare den første perioden. Du må summere alle periodene i den uendelige rekken.
- [ ] $\frac{4}{9}$
  Det er $0{,}444\dots$. Her gjentar perioden $45$ seg, ikke bare sifferet $4$.

### flervalg-8
- regel: summen-av-en-konvergent-rekke

En ball slippes fra 4 meter og spretter opp til $50\,\%$ av fallhøyden hver gang. Hvor langt beveger ballen seg totalt?

- [x] $12$ meter
  Riktig. Første fall er $4$ m. Spretthøydene $2 + 1 + 0{,}5 + \dots$ går både opp og ned: $4 + 2 \cdot \frac{2}{1 - 0{,}5} = 4 + 8 = 12$.
- [ ] $16$ meter
  Du har regnet $2 \cdot \frac{4}{1 - 0{,}5}$. Da telles det første fallet to ganger, som om ballen også ble kastet 4 m opp.
- [ ] $8$ meter
  Du har bare tatt med spretthøydene én gang. Etter hvert sprett går ballen både opp og ned like langt.
- [ ] $6$ meter
  Du har bare tatt med det første fallet og den første spretten. Ballen fortsetter å sprette i det uendelige, og strekningene danner en geometrisk rekke.

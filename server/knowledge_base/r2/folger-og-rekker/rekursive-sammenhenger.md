---
tittel: Rekursive sammenhenger og programmering
rekkefølge: 3
---
En rekursiv formel gir neste ledd ut fra det forrige. Den passer perfekt til en løkke i et program. En eksplisitt formel gir ledd nummer $n$ direkte og kan bevises med induksjon.

## Regler
- **Rekursiv formel**: $$a_{n+1} = f(a_n), \quad a_1 \text{ gitt}$$

  En rekursiv formel sier hvordan du finner neste ledd $a_{n+1}$ fra leddet før, $a_n$. Funksjonen $f$ er regelen du bruker hver gang. Du må også vite startverdien $a_1$, ellers vet du ikke hvor følgen begynner. En eksplisitt formel gir derimot $a_n$ direkte fra $n$.

  Aritmetiske og geometriske følger er enkle eksempler: $a_{n+1} = a_n + d$ og $a_{n+1} = k \cdot a_n$. Rekursive formler passer godt når noe endrer seg steg for steg, for eksempel et legemiddel i kroppen eller en bestand som vokser. De passer også perfekt i en løkke i et program.

  Eksempel: $a_1 = 2$ og $a_{n+1} = 3a_n - 1$ gir

  $$a_2 = 3 \cdot 2 - 1 = 5, \quad a_3 = 3 \cdot 5 - 1 = 14, \quad a_4 = 3 \cdot 14 - 1 = 41$$

  Vanlig feil: å telle steg feil. Fra $a_1$ til $a_4$ bruker du formelen tre ganger, ikke fire.
- **Sum rekursivt**: $$S_{n+1} = S_n + a_{n+1}$$

  $S_n$ er summen av de $n$ første leddene. Summen av ett ledd til er den gamle summen pluss det nye leddet $a_{n+1}$. Startverdien er $S_1 = a_1$, eller $S_0 = 0$ hvis du starter med en tom sum.

  Denne formelen er grunnlaget for alle programmer som summerer: du starter med `S = 0` og legger til ett ledd i hver runde av løkka. Den brukes også i induksjonsbevis for sumformler.

  Eksempel: Summen av de fire første leddene i $a_n = 2n + 1$:

  ```python
  S = 0
  for n in range(1, 5):
      S = S + 2*n + 1
  print(S)
  ```

  Delsummene blir $S_1 = 3$, $S_2 = 3 + 5 = 8$, $S_3 = 8 + 7 = 15$ og $S_4 = 15 + 9 = 24$. Programmet skriver ut 24.

  Vanlig feil: å starte med `S = a_1` og likevel la løkka begynne på $n = 1$. Da blir første ledd talt med to ganger.
- **Grenseverdi** (hvis følgen konvergerer mot $L$ og $f$ er kontinuerlig): $$L = f(L)$$

  Konvergerer følgen mot $L$, kommer $a_n$ så nær $L$ du vil når $n$ blir stor. Da gjør $a_{n+1}$ det samme. Siden $f$ er kontinuerlig, går $f(a_n)$ mot $f(L)$. I likningen $a_{n+1} = f(a_n)$ går derfor venstre side mot $L$ og høyre side mot $f(L)$. Altså må $L = f(L)$.

  Bruk regelen når du skal finne hva en rekursiv følge stabiliserer seg på. Et program eller en tabell kan vise at følgen ser ut til å konvergere. Likningen gir den eksakte verdien.

  Eksempel: $a_1 = 1$ og $a_{n+1} = \sqrt{a_n + 6}$ gir $1$, $2{,}646$, $2{,}940$, $2{,}990$, … Grenseverdien oppfyller

  $$L = \sqrt{L + 6} \;\Rightarrow\; L^2 = L + 6 \;\Rightarrow\; L = 3 \;\text{ eller }\; L = -2$$

  Leddene er kvadratrøtter og kan ikke være negative, så $L = 3$.

  Vanlig feil: å tro at likningen viser at følgen konvergerer. Den gir bare mulige grenseverdier. Følgen $a_1 = 1$, $a_{n+1} = 2a_n$ gir $L = 2L$, altså $L = 0$, men følgen $1, 2, 4, 8, \dots$ vokser uten grense.

## Nøkkelpunkter
- Les koden linje for linje og lag en tabell over verdiene til variablene i hver runde.

  På Del 1 må du finne ut hva et program gjør uten å kjøre det. Det er lett å miste oversikten i hodet. En tabell med én kolonne per variabel og én rad per runde viser nøyaktig hva som skjer. Rekkefølgen på linjene i løkka er viktig: en variabel som endres, har den nye verdien i linjene under.

  Slik gjør du det:
  1. Skriv startverdiene i første rad.
  2. Gå gjennom løkka linje for linje, og skriv ny verdi hver gang en variabel endres.
  3. Se etter et mønster i tabellen, og finn hva som skrives ut til slutt.

  Eksempel:

  ```python
  x = 2
  s = 0
  for i in range(1, 4):
      s = s + x
      x = 3*x
  print(s)
  ```

  $$\begin{array}{c|c|c} i & s & x \\ \hline \text{start} & 0 & 2 \\ 1 & 2 & 6 \\ 2 & 8 & 18 \\ 3 & 26 & 54 \end{array}$$

  Programmet skriver ut 26, som er summen $2 + 6 + 18$ av en geometrisk rekke. Vanlig feil: å oppdatere $x$ før $s$. Da blir svaret $6 + 18 + 54 = 78$.
- `while`-løkker stopper første gang betingelsen er usann. Sjekk om den siste verdien er med.

  En `while`-løkke sjekker betingelsen før hver runde. Er den sann, kjøres løkka én gang til. Er den usann, hopper programmet videre. Verdien som skrives ut etter løkka, er derfor den første som gjør betingelsen usann. Den er ikke den siste som gjorde den sann.

  Slik gjør du det: finn verdien der betingelsen skifter fra sann til usann. Sjekk så grensetilfellet nøye. Står det `<=`, fortsetter løkka også når verdien er lik grensen. Står det `<`, stopper den der.

  Eksempel:

  ```python
  n = 1
  while 2**n < 100:
      n = n + 1
  print(n)
  ```

  Her er $2^6 = 64 < 100$, så løkka øker $n$ til 7. Så er $2^7 = 128$, og betingelsen er usann. Programmet skriver ut 7, som er den minste $n$ med $2^n \geq 100$.

  Vanlig feil: å svare 6 fordi det var siste $n$ der $2^n < 100$.
- `range(1, n + 1)` gir $1, 2, \dots, n$.

  I Python gir `range(a, b)` heltallene fra og med `a` til, men ikke med, `b`. Det siste tallet er altså $b - 1$. Skal løkka gå gjennom $1, 2, \dots, n$, må du derfor skrive `range(1, n + 1)`. Skriver du bare `range(n)`, får du $0, 1, \dots, n - 1$. Det er også $n$ tall, men de starter på 0.

  Eksempel: Summen $1^2 + 2^2 + \dots + 5^2$:

  ```python
  S = 0
  for i in range(1, 6):
      S = S + i**2
  print(S)
  ```

  Løkka går gjennom $i = 1, 2, 3, 4, 5$, og programmet skriver ut 55.

  Vanlig feil: å skrive `range(1, 5)`. Da stopper løkka på $i = 4$, og svaret blir 30. Sjekk alltid første og siste verdi løkka får, ved å regne ut `a` og `b - 1`.
- En antatt eksplisitt formel kan sjekkes mot de første leddene og bevises med induksjon.

  Ofte regner du ut noen ledd med den rekursive formelen, ser et mønster og gjetter en eksplisitt formel. At gjetningen stemmer for de første leddene, er en god kontroll, men ikke et bevis. Beviset får du med induksjon. I induksjonstrinnet bruker du den rekursive formelen $a_{k+1} = f(a_k)$ og setter inn antakelsen for $a_k$.

  Slik gjør du det:
  1. Regn ut de første leddene fra den rekursive formelen.
  2. Gjett en formel og sjekk den mot alle leddene du har.
  3. Bevis formelen med induksjon.

  Eksempel: $a_1 = 1$ og $a_{n+1} = 2a_n + 1$ gir $1, 3, 7, 15, 31$. Det ligner $a_n = 2^n - 1$. Start: $2^1 - 1 = 1$. Trinn: anta $a_k = 2^k - 1$. Da er

  $$a_{k+1} = 2\left(2^k - 1\right) + 1 = 2^{k+1} - 1$$

  Det er formelen med $n = k + 1$, så den gjelder for alle $n \geq 1$.

  Vanlig feil: å stoppe etter at formelen stemmer for de første leddene. Oppgaven ber om et bevis, og det krever induksjonstrinnet.

## Eksamensoppgaver
### eksamen-3: Hva skriver programmet ut?
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 9
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING
- regel: sum-rekursivt

#### a)
En elev har laget dette programmet:

```python
n = 0
S = 0
while S <= 300:
    n = n + 1
    S = S + 6*n - 3
print(n)
```

Forklar hva eleven prøver å finne ut.

##### Hint
Hvilke tall legges til i $S$ i de første rundene?

##### Løsning
Programmet legger sammen leddene $3, 9, 15, 21, \dots$, altså $a_n = 6n - 3$. Det finner det minste antallet ledd $n$ som gir en sum større enn 300.

#### b)
Finn verdien som blir skrevet ut.

##### Hint
Den aritmetiske rekken har $S_n = \frac{n(3 + 6n - 3)}{2}$.

##### Løsning
$$S_n = \frac{n \cdot 6n}{2} = 3n^2$$
$S_{10} = 300$, som ikke er større enn 300, så løkka fortsetter. $S_{11} = 363 > 300$. Programmet skriver ut $11$.

##### Svar
tall: 11

### eksamen-4: Mønster, sum og induksjon
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING
- regel: rekursiv-formel, sum-rekursivt

#### a)
En elev har skrevet denne koden:

```python
a = 3
n = 5
for i in range(1, n + 1):
    print(a)
    a = a + 2*i + 3
```

Beskriv mønsteret i tallfølgen, og finn hva som skrives ut.

##### Hint
Lag en tabell med $i$ og $a$ for hver runde.

##### Løsning
Differansen mellom to ledd øker med 2 hver gang: $5, 7, 9, 11$. Programmet skriver ut
$$3, \; 8, \; 15, \; 24, \; 35$$

#### b)
Eleven endrer koden slik at den legger sammen tallene i stedet for å skrive dem ut, og skriver ut summen til slutt. Hva ønsker eleven å finne ut, og hva blir resultatet?

##### Hint
Legg sammen tallene fra a.

##### Løsning
Eleven finner summen av de fem første leddene:
$$3 + 8 + 15 + 24 + 35 = 85$$

#### c)
Bruk induksjon til å vise at $a_n = n(n + 2)$ for $n \geq 1$.

##### Hint
Den rekursive sammenhengen er $a_{n+1} = a_n + 2n + 3$.

##### Løsning
**Start:** $a_1 = 1 \cdot 3 = 3$. Stemmer.

**Induksjonstrinn:** Anta at $a_k = k(k + 2)$. Da er
$$a_{k+1} = a_k + 2k + 3 = k^2 + 2k + 2k + 3 = k^2 + 4k + 3 = (k + 1)(k + 3)$$
som er formelen med $n = k + 1$. Formelen gjelder derfor for alle $n \geq 1$.

## Øvingsoppgaver
### oving-4: Følge som stabiliserer seg
- nivå: vanskelig
- regel: rekursiv-formel, grenseverdi

#### a)
En følge er gitt ved $a_1 = 2$ og $a_{n+1} = 0{,}5\,a_n + 3$. Skriv et program som regner ut de 30 første leddene. Hva ser det ut til at følgen nærmer seg? Bekreft svaret med regning.

##### Hint
Hvis følgen konvergerer mot $L$, må $L = 0{,}5L + 3$.

##### Løsning
```python
a = 2
for n in range(29):
    a = 0.5*a + 3
print(a)
```
Programmet gir et tall svært nær 6. Regning:
$$L = 0{,}5L + 3 \quad\Rightarrow\quad 0{,}5L = 3 \quad\Rightarrow\quad L = 6$$

##### Svar
[grenseverdi] tall: 6

## Flervalg
### flervalg-1
- regel: rekursiv-formel

En følge er gitt ved $a_1 = 2$ og $a_{n+1} = 2a_n + 3$. Hva er $a_4$?

- [x] $a_4 = 37$
  Riktig. $a_2 = 2 \cdot 2 + 3 = 7$, $a_3 = 2 \cdot 7 + 3 = 17$ og $a_4 = 2 \cdot 17 + 3 = 37$.
- [ ] $a_4 = 77$
  Du har brukt formelen fire ganger og fått $a_5$. Fra $a_1$ til $a_4$ er det tre steg.
- [ ] $a_4 = 17$
  Det er $a_3$. Du har brukt formelen bare to ganger, men fra $a_1$ til $a_4$ er det tre steg.
- [ ] $a_4 = 11$
  Du har satt inn $n = 4$ i stedet for $a_n$: $2 \cdot 4 + 3$. Formelen regner ut neste ledd fra leddet før.

### flervalg-2
- regel: rekursiv-formel

Hvilken rekursiv formel gir følgen $5, 8, 11, 14, \dots$?

- [x] $a_1 = 5$ og $a_{n+1} = a_n + 3$
  Riktig. Startverdien er 5, og hvert nytt ledd er 3 mer enn leddet før.
- [ ] $a_1 = 5$ og $a_{n+1} = a_n + 5$
  Du har brukt første ledd som differanse. Differansen er $8 - 5 = 3$.
- [ ] $a_1 = 5$ og $a_{n+1} = 3a_n$
  Det gir $5, 15, 45, \dots$. Her legger vi til 3, vi ganger ikke med 3.
- [ ] $a_1 = 2$ og $a_{n+1} = a_n + 3$
  Startverdien er feil. Den gir $2, 5, 8, \dots$. Følgen starter på $a_1 = 5$.

### flervalg-3
- regel: sum-rekursivt

Hva skriver programmet ut?

```python
S = 0
for n in range(1, 5):
    S = S + 3*n
print(S)
```

- [x] 30
  Riktig. `range(1, 5)` gir $n = 1, 2, 3, 4$, så $S = 3 + 6 + 9 + 12 = 30$.
- [ ] 45
  Du har tatt med $n = 5$. `range(1, 5)` stopper før 5, så siste verdi er $n = 4$.
- [ ] 12
  Det er bare siste ledd, $3 \cdot 4$. $S$ samler opp alle leddene: $S_{n+1} = S_n + a_{n+1}$.
- [ ] 18
  Du har stoppet på $n = 3$. `range(1, 5)` gir fire verdier, fra 1 til og med 4.

### flervalg-4
- regel: sum-rekursivt

Summen av de $n$ første leddene i en følge er $S_n = n^2 + n$. Hva er $a_5$?

- [x] $a_5 = 10$
  Riktig. $S_5 = S_4 + a_5$, så $a_5 = S_5 - S_4 = 30 - 20 = 10$.
- [ ] $a_5 = 30$
  Det er $S_5$, summen av de fem første leddene. Leddet er $a_5 = S_5 - S_4$.
- [ ] $a_5 = 18$
  Du har regnet $S_5 - S_3$. Det er $a_4 + a_5$. Trekk fra $S_4$ for å få bare $a_5$.
- [ ] $a_5 = 6$
  Du har regnet $\frac{S_5}{5}$, gjennomsnittet av leddene. Leddet er $a_5 = S_5 - S_4$.

### flervalg-5
- regel: grenseverdi

Følgen $a_{n+1} = 0{,}5\,a_n + 4$ konvergerer. Hva er grenseverdien $L$?

- [x] $L = 8$
  Riktig. $L = 0{,}5L + 4$ gir $0{,}5L = 4$, så $L = 8$.
- [ ] $L = 4$
  Du har bare lest av konstantleddet. Løs likningen $L = 0{,}5L + 4$.
- [ ] $L = \frac{8}{3}$
  Du har lagt sammen $L + 0{,}5L$. Trekk $0{,}5L$ fra begge sider: $L - 0{,}5L = 0{,}5L$.
- [ ] $L = -8$
  Du har fått feil fortegn når du flyttet over. $0{,}5L = 4$ gir $L = 8$.

### flervalg-6
- regel: grenseverdi

Følgen $a_1 = 1$, $a_{n+1} = \sqrt{2a_n + 3}$ konvergerer. Hva er grenseverdien?

- [x] $3$
  Riktig. $L = \sqrt{2L + 3}$ gir $L^2 - 2L - 3 = 0$, altså $L = 3$ eller $L = -1$. Leddene er kvadratrøtter og kan ikke være negative, så $L = 3$.
- [ ] $-1$
  $-1$ løser $L^2 = 2L + 3$, men ikke $L = \sqrt{2L + 3}$. En kvadratrot er aldri negativ.
- [ ] Både $3$ og $-1$
  En følge har høyst én grenseverdi. Forkast $-1$, fordi alle leddene er positive.
- [ ] $\sqrt{3}$
  Du har satt $a_n = 0$ inni roten. Grenseverdien finner du ved å sette $L$ på begge sider: $L = \sqrt{2L + 3}$.

### flervalg-7
- regel: grenseverdi

Følgen $a_1 = 1$, $a_{n+1} = 3a_n$ gir likningen $L = 3L$. Hva kan du si om grenseverdien?

- [x] Følgen har ingen grenseverdi.
  Riktig. Følgen er $1, 3, 9, 27, \dots$ og vokser uten grense. Likningen gir bare mulige grenseverdier hvis følgen konvergerer.
- [ ] $L = 0$
  $L = 0$ løser likningen, men følgen nærmer seg ikke 0. Sjekk alltid med de første leddene at følgen konvergerer.
- [ ] $L = 3$
  3 er faktoren i formelen, ikke en grenseverdi. Og $3 = 3 \cdot 3$ stemmer ikke.
- [ ] $L = 1$
  1 er startverdien. Leddene blir større og større og nærmer seg ikke noe tall.

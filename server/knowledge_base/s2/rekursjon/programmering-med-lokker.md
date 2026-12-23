---
tittel: Programmering med løkker
rekkefølge: 2
---
En `for`-løkke gjentar noe et fast antall ganger. En `while`-løkke gjentar til en betingelse ikke lenger er sann, og passer når vi skal finne når en sum eller et ledd passerer en grense.

## Regler
- **Rekursjon i en løkke**: oppdater variabelen med den rekursive formelen i hver runde, for eksempel $$a_n = a_{n-1} \cdot 1{,}06 \quad\text{blir}\quad \texttt{a = a*1.06}$$

  I et program holder én variabel det leddet du er på nå. I hver runde av løkka regner du ut neste ledd fra det forrige og lagrer det i den samme variabelen. Slik følger programmet den rekursive formelen ett steg om gangen.

  Hvorfor det virker: `=` i Python er ikke et likhetstegn. Det betyr «regn ut høyresiden med den gamle verdien, og lagre svaret i variabelen». `a = a*1.06` er altså $a_n = a_{n-1} \cdot 1{,}06$.

  Eksempel: 5000 kroner vokser med $6\,\%$ per år. Etter 10 år:

  ```python
  a = 5000
  for n in range(10):
      a = a*1.06
  print(round(a, 2))
  ```

  Programmet skriver ut 8954.24. Det stemmer med $5000 \cdot 1{,}06^{10} \approx 8954{,}24$.

  Vanlig feil: å skrive `a = 5000*1.06` inne i løkka. Da regner programmet ut det samme tallet hver runde, i stedet for å bygge videre på forrige verdi.
- **Løpende sum**: $$S_n = S_{n-1} + a_n$$

  En løpende sum er en variabel som samler opp leddene. Den starter på $0$, eller på det første leddet. I hver runde legger du til det nye leddet. Etter $n$ runder er variabelen summen $S_n$.

  Bruk en løpende sum når oppgaven spør etter summen av mange ledd, og du ikke har eller ikke skal bruke en sumformel.

  Eksempel: summen av de 20 første leddene i $a_n = 3n + 1$:

  ```python
  s = 0
  for n in range(1, 21):
      s = s + 3*n + 1
  print(s)
  ```

  Programmet skriver ut 650. Summeformelen for aritmetiske rekker gir det samme: $\frac{20\,(4 + 61)}{2} = 650$.

  Vanlig feil: å sette `s = 0` inne i løkka. Da nullstilles summen i hver runde, og utskriften blir bare det siste leddet.
- **Stoppbetingelse**: en `while`-løkke kjører så lenge betingelsen er sann, så for å finne første $n$ med $S_n \geq G$ bruker vi $$\texttt{while s < G}$$

  En `while`-løkke kjører om igjen så lenge betingelsen er sann. Den stopper første gang betingelsen blir usann. Skal du finne den første $n$ der $S_n \geq G$, må løkka derfor kjøre så lenge $S_n < G$.

  Slik gjør du det: sett startverdier, skriv `while s < G:` og oppdater både $n$, leddet og summen inne i løkka. Skriv ut $n$ og summen etter løkka.

  Eksempel: hvor mange ledd av $3 + 6 + 12 + \dots$ trengs for at summen skal bli minst 1000?

  ```python
  a = 3
  s = 3
  n = 1
  while s < 1000:
      n = n + 1
      a = a*2
      s = s + a
  print(n, s)
  ```

  Programmet skriver ut `9 1533`. Kontroll: $S_8 = 3\left(2^8 - 1\right) = 765$, som er for lite.

  Vanlig feil: å skrive `while s > 1000`. Den betingelsen er usann fra start, så løkka kjører ikke i det hele tatt.

## Nøkkelpunkter
- Python bruker desimalpunktum: $1{,}06$ skrives `1.06`.

  I Python skilles heltall og desimaler med punktum. Kommaet betyr noe helt annet: det lager en liste av verdier, en såkalt tuppel. Et komma der det skal stå et desimaltall, gir derfor enten en feilmelding eller et meningsløst resultat.

  Slik gjør du det: skriv alle desimaltall med punktum i koden, men med komma i teksten og svaret ditt.

  - $1{,}06$ skrives `1.06`.
  - $0{,}8$ skrives `0.8`.

  Eksempel: `x = 5000*1,5` gir ikke 7500. Python leser det som de to verdiene `5000*1` og `5`, og skriver ut `(5000, 5)`. `a = a*1,06` gir feilmeldingen `SyntaxError`, fordi Python ikke godtar tallet `06`.

  Vanlig feil: å kopiere tall rett fra oppgaveteksten inn i koden. Les over koden og bytt hvert desimalkomma med punktum.
- Oppdater i riktig rekkefølge: øk telleren, regn ut nytt ledd, legg leddet til summen.

  Inne i løkka henger stegene sammen. Leddet du legger til summen, må høre til den samme $n$ som telleren viser. Bytter du rekkefølgen, kommer telleren ett steg foran eller bak summen.

  Slik gjør du det:

  1. Øk telleren: `n = n + 1`.
  2. Regn ut det nye leddet for denne $n$.
  3. Legg leddet til summen.

  Eksempel: hvor mange ledd av $1 + 4 + 9 + \dots$ trengs for at summen skal bli over 100?

  ```python
  s = 0
  n = 0
  while s <= 100:
      n = n + 1
      s = s + n**2
  print(n, s)
  ```

  Programmet skriver ut `7 140`, fordi $1 + 4 + \dots + 49 = 140$ og summen av de seks første er $91$. Bytter du de to linjene i løkka, skriver programmet ut `8 140`. Summen er den samme, men telleren er ett for høy.

  Vanlig feil: å stole på telleren uten å sjekke den mot summen.
- Sjekk programmet med de første leddene for hånd før du stoler på svaret.

  Et program kan kjøre uten feilmelding og likevel regne feil. Den raskeste kontrollen er å la programmet skrive ut de første verdiene og sammenligne med det du regner for hånd.

  Slik gjør du det:

  1. Legg inn `print` inne i løkka mens du tester.
  2. Regn ut de to–tre første verdiene for hånd.
  3. Sammenlign. Tell også om løkka kjører riktig antall ganger.

  Eksempel: i programmet der $5000$ kroner vokser med $6\,\%$ per år, skriver løkka ut $5300{,}0$ og $5618{,}0$ de to første rundene. For hånd er $5000 \cdot 1{,}06 = 5300$ og $5300 \cdot 1{,}06 = 5618$. Det stemmer. `range(10)` gir 10 runder, altså 10 år.

  Vanlig feil: å glemme at `range(1, 10)` bare gir 9 runder. Sluttverdien er ikke med.
- På eksamen skal både koden og utskriften vises. Forklar hva programmet gjør med ord.

  Koden viser hvordan du regnet, og utskriften viser hva programmet fant. Uten utskriften vet ikke sensor hvilket svar du fikk. Uten en forklaring er det vanskelig å se om du forstår programmet.

  Slik gjør du det:

  1. Lim inn hele koden.
  2. Vis utskriften.
  3. Skriv en kort forklaring av hva løkka gjør.
  4. Svar på spørsmålet med en setning.

  Eksempel: for programmet som summerer $3 + 6 + 12 + \dots$ kan forklaringen være: «Variabelen `a` er leddet, og `s` er summen. Løkka dobler leddet og legger det til summen så lenge summen er under 1000.» Svaret blir: «Utskriften `9 1533` viser at vi trenger 9 ledd.»

  Vanlig feil: å vise koden uten å tolke utskriften. Tallet 9 alene svarer ikke på spørsmålet før du sier hva det betyr.
- Når eleven skal forklare et gitt program, gå gjennom løkka for hånd for de to–tre første rundene.

  Den sikreste måten å forstå et program på er å spille datamaskin. Lag en tabell med én kolonne for hver variabel, og fyll inn verdiene etter hver runde. Da ser du mønsteret, og kan kjenne igjen en kjent formel.

  Slik gjør du det:

  1. Skriv startverdiene i første rad.
  2. Gå gjennom linjene i løkka i rekkefølge, og oppdater tabellen.
  3. Gjenta for to–tre runder, og beskriv mønsteret med ord.

  Eksempel:

  ```python
  a = 2
  s = 0
  for n in range(1, 4):
      s = s + a
      a = a*3
  print(s)
  ```

  Runde 1 gir `s = 2` og `a = 6`. Runde 2 gir `s = 8` og `a = 18`. Runde 3 gir `s = 26` og `a = 54`. Programmet skriver ut 26. Det er summen $2 + 6 + 18$ av de tre første leddene i en geometrisk rekke med $a_1 = 2$ og $k = 3$. Formelen gir det samme: $2 \cdot \frac{3^3 - 1}{3 - 1} = 26$.

  Vanlig feil: å lese linjene i feil rekkefølge. Her legges `a` til summen før `a` blir ganget med 3.

## Eksamensoppgaver
### eksamen-2: To tilbud om ukepenger
- eksamen: S2 vår 2023
- dato: 2023-05-24
- del: 2
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V23_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S2_2023_v%C3%A5r_L%C3%98SNING
- regel: rekursjon-i-en-lokke, stoppbetingelse, lopende-sum

#### a)
Emil får to tilbud om ukepenger. I begge får han 120 kroner den første uken.

- Tilbud 1: $a_n = a_{n-1} + 15$
- Tilbud 2: $b_n = b_{n-1} \cdot 1{,}06$

Bestem beløpene de fire første ukene med hvert tilbud.

##### Hint
Start med $a_1 = b_1 = 120$ og bruk formlene tre ganger.

##### Løsning
Tilbud 1: $120,\ 135,\ 150,\ 165$ kroner.

Tilbud 2: $120,\ 127{,}20,\ 134{,}83,\ 142{,}92$ kroner.

##### Svar
[a_2] tall: 135
[a_3] tall: 150
[a_4] tall: 165
[b_2] tall: 127,2
[b_3] tall: 134,83 ± 0,01
[b_4] tall: 142,92 ± 0,01

#### b)
Hvor mange uker tar det før tilbud 2 gir mer ukepenger enn tilbud 1?

##### Hint
Lag et program som regner ut neste uke så lenge $b_n \leq a_n$.

##### Løsning
```python
a = 120
b = 120
uke = 1
while b <= a:
    a = a + 15
    b = b*1.06
    uke = uke + 1
print(uke)
```
Programmet skriver ut 25. I uke 25 gir tilbud 2 omtrent 486 kroner, mens tilbud 1 gir 480 kroner.

##### Svar
tall: 25

#### c)
Hvor mange uker tar det før tilbud 2 til sammen har gitt mer enn tilbud 1?

##### Hint
Utvid programmet med to summer som oppdateres hver uke.

##### Løsning
```python
a = 120
b = 120
sum_a = 120
sum_b = 120
uke = 1
while sum_b <= sum_a:
    a = a + 15
    b = b*1.06
    sum_a = sum_a + a
    sum_b = sum_b + b
    uke = uke + 1
print(uke)
```
Programmet skriver ut 34. Etter 34 uker har tilbud 2 til sammen gitt mer enn tilbud 1.

##### Svar
tall: 34

### eksamen-3: Spareplan med økende beløp
- eksamen: S2 høst 2025
- dato: 2025-11-17
- del: 2
- oppgave: 5
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/S2_2025_h%C3%B8st_L%C3%98SNING
- regel: rekursjon-i-en-lokke, lopende-sum, stoppbetingelse

#### a)
Nora sparer 2, 5, 9, 14 og 20 kroner de fem første dagene, til sammen 50 kroner. Hun fortsetter i samme mønster. Beskriv den rekursive sammenhengen mellom sparebeløpene, og lag et program som finner hvor mange dager hun må spare før hun har minst 50 000 kroner.

##### Hint
Differansene er $3, 4, 5, 6$. Dag $n$ øker beløpet med $n + 1$ kroner.

##### Løsning
$$a_n = a_{n-1} + (n + 1), \qquad a_1 = 2$$
```python
belop = 2
total = 2
dag = 1
while total < 50000:
    dag = dag + 1
    belop = belop + dag + 1
    total = total + belop
print(dag, total)
```
Programmet skriver ut `65 50050`. Nora må spare i 65 dager.

##### Svar
tall: 65

## Øvingsoppgaver
### oving-2: Sum av kvadrattall
- nivå: middels
- regel: lopende-sum, stoppbetingelse

#### a)
Lag et program som finner hvor mange ledd i summen $1 + 4 + 9 + 16 + \dots$ vi må ta med for at summen skal bli større enn 10 000.

##### Hint
Ledd nummer $n$ er $n^2$. Bruk en `while`-løkke som kjører så lenge summen er høyst 10 000.

##### Løsning
```python
s = 0
n = 0
while s <= 10000:
    n = n + 1
    s = s + n**2
print(n, s)
```
Programmet skriver ut `31 10416`. Vi må ta med 31 ledd. Kontroll: summen av de 30 første er 9455.

##### Svar
tall: 31

## Flervalg
### flervalg-1
- regel: rekursjon-i-en-lokke

5000 kroner skal vokse med $6\,\%$ per år i 10 år. Programmet starter med `a = 5000` og `for n in range(10):`. Hvilken linje skal stå inne i løkka?

- [x] `a = a*1.06`
  Riktig. Hver runde regner ut neste ledd fra det forrige, slik som $a_n = a_{n-1} \cdot 1{,}06$.
- [ ] `a = 5000*1.06`
  Da regner programmet ut det samme tallet, $5300$, i hver runde. Du må bygge videre på forrige verdi av `a`.
- [ ] `a = a + 1.06`
  Da legger programmet til $1{,}06$ kroner hvert år. $6\,\%$ vekst betyr at du ganger med $1{,}06$.
- [ ] `a = a*1,06`
  Python bruker desimalpunktum. Med komma gir linjen en feilmelding. Skriv `1.06`.

### flervalg-2
- regel: rekursjon-i-en-lokke

Hva skriver programmet ut?

```python
a = 100
for n in range(3):
    a = a*2 + 10
print(a)
```

- [x] $870$
  Riktig. `range(3)` gir tre runder: $100 \to 210 \to 430 \to 870$.
- [ ] $430$
  Det er verdien etter to runder. `range(3)` gir tre runder, med $n = 0, 1, 2$.
- [ ] $1750$
  Det er verdien etter fire runder. `range(3)` gir bare tre runder, fordi sluttverdien ikke er med.
- [ ] $810$
  Du har doblet tre ganger og lagt til $10$ bare én gang. I hver runde dobles `a`, og så legges $10$ til.

### flervalg-3
- regel: lopende-sum

Hva skriver programmet ut?

```python
s = 0
for n in range(1, 5):
    s = s + 2*n
print(s)
```

- [x] $20$
  Riktig. `range(1, 5)` gir $n = 1, 2, 3, 4$, og summen er $2 + 4 + 6 + 8 = 20$.
- [ ] $8$
  Det er bare det siste leddet. `s = 0` står før løkka, så summen samler opp alle leddene.
- [ ] $30$
  Du har tatt med $n = 5$. `range(1, 5)` stopper ved $4$, fordi sluttverdien ikke er med.
- [ ] $10$
  Du har summert $n$, ikke $2n$. Leddet som legges til, er `2*n`.

### flervalg-4
- regel: stoppbetingelse

Et program skal finne første $n$ der summen $s$ er minst 1000. Hvilken løkke er riktig?

- [x] `while s < 1000:`
  Riktig. Løkka kjører så lenge summen er under 1000, og stopper første gang $s \geq 1000$.
- [ ] `while s > 1000:`
  Summen starter under 1000, så betingelsen er usann fra start. Løkka kjører ikke i det hele tatt.
- [ ] `while s >= 1000:`
  Også denne er usann fra start. Løkka skal kjøre så lenge målet ikke er nådd, altså mens $s < 1000$.
- [ ] `while s == 1000:`
  Summen blir neppe nøyaktig 1000, og den starter ikke der. Løkka kjører derfor ikke.

### flervalg-5
- regel: stoppbetingelse, lopende-sum

Hva skriver programmet ut?

```python
s = 0
n = 0
while s <= 100:
    n = n + 1
    s = s + n**2
print(n, s)
```

- [x] `7 140`
  Riktig. Etter 6 ledd er summen $91$, som er høyst 100. Løkka kjører én gang til og legger til $49$, så $n = 7$ og $s = 140$.
- [ ] `6 91`
  Etter 6 ledd er $s = 91 \leq 100$, så betingelsen er fortsatt sann. Løkka kjører én runde til.
- [ ] `8 204`
  Løkka stopper første gang betingelsen er usann. Det skjer allerede når $s = 140$, etter 7 ledd.
- [ ] `7 100`
  Summen blir ikke nøyaktig 100. Leddene er kvadrattall, og $1 + 4 + \dots + 49 = 140$.

### flervalg-6
- regel: lopende-sum, rekursjon-i-en-lokke

Hva skriver programmet ut?

```python
a = 2
s = 0
for n in range(1, 4):
    s = s + a
    a = a*3
print(s)
```

- [x] $26$
  Riktig. Leddene $2$, $6$ og $18$ legges til før `a` ganges med 3. Summen er $2 + 6 + 18 = 26$.
- [ ] $78$
  Du har ganget `a` med 3 før du la det til summen. Her legges `a` til først, så det første leddet er $2$.
- [ ] $54$
  Det er verdien av `a` etter løkka. Programmet skriver ut summen `s`.
- [ ] $80$
  Du har kjørt fire runder. `range(1, 4)` gir bare $n = 1, 2, 3$.

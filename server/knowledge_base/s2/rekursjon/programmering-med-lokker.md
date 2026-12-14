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

### eksamen-3: Spareplan med økende beløp
- eksamen: S2 høst 2025
- dato: 2025-11-17
- del: 2
- oppgave: 5
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/S2_2025_h%C3%B8st_L%C3%98SNING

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

## Øvingsoppgaver
### oving-2: Sum av kvadrattall
- nivå: middels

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

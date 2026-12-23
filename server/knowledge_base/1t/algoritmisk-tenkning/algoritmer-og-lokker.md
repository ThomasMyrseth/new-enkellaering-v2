---
tittel: Algoritmer, løkker og summer
rekkefølge: 1
---
En algoritme er en oppskrift i presise steg. En `for`-løkke gjentar steg et kjent antall ganger, mens en `while`-løkke gjentar så lenge en betingelse er sann.

## Regler
- **Summere med løkke** (startverdi 0): $$s \leftarrow s + a_i \quad\text{for } i = 1, 2, \ldots, n$$

  Pilen betyr «får ny verdi». I hver runde legger du neste ledd $a_i$ til summen $s$, og lagrer resultatet i $s$ igjen. Etter siste runde inneholder $s$ summen av alle leddene. Startverdien må være 0, fordi 0 ikke endrer en sum.

  Eksempel: Summen av de fire første oddetallene. Det $i$-te oddetallet er $a_i = 2i - 1$:

  ```python
  s = 0
  for i in range(1, 5):
      s = s + (2*i - 1)
  print(s)
  ```

  Summen vokser slik: $1$, $4$, $9$, $16$. Programmet skriver ut 16.

  Vanlig feil: å sette `s = 0` inne i løkka. Da nullstilles summen i hver runde, og du får bare det siste leddet, her 7.
- **Multiplisere med løkke** (startverdi 1): $$p \leftarrow p \cdot i \quad\text{for } i = 1, 2, \ldots, n$$

  Et produkt bygges opp på samme måte som en sum, men med ganging. I hver runde ganges $p$ med neste faktor. Startverdien må være 1, fordi 1 ikke endrer et produkt. Starter du med 0, blir produktet 0 uansett hva du ganger med.

  Eksempel: Med $n = 4$ gir løkka

  $$p = 1 \cdot 1 = 1, \quad p = 1 \cdot 2 = 2, \quad p = 2 \cdot 3 = 6, \quad p = 6 \cdot 4 = 24$$

  Det er $1 \cdot 2 \cdot 3 \cdot 4 = 24$.

  Samme idé brukes for vekst. Skal et beløp på 1000 kr øke med 5 % i 3 år, starter du med `p = 1000` og ganger med 1,05 i hver runde. Da får du $1000 \cdot 1{,}05^3 \approx 1157{,}63$ kr.

  Vanlig feil: å starte med `p = 0`. Da blir svaret 0.
- **Fakultet**: $$n! = 1 \cdot 2 \cdot 3 \cdots n$$

  $n!$ leses «$n$ fakultet». Det er produktet av alle hele tall fra 1 til $n$. Det er også antall måter å stille $n$ ulike ting i rekkefølge på. Den første plassen kan fylles på $n$ måter, den neste på $n - 1$ måter, og så videre.

  Fakultet vokser svært fort, fordi hvert nytt tall ganges med en større faktor: $n! = n \cdot (n - 1)!$. Derfor er det naturlig å regne det ut med en løkke med startverdi 1.

  Eksempel:

  $$5! = 1 \cdot 2 \cdot 3 \cdot 4 \cdot 5 = 120$$

  Fem personer kan altså stå i kø på 120 måter. Allerede $10! = 3\,628\,800$.

  Det er vanlig å definere $0! = 1$.

  Vanlig feil: å bruke `range(1, n)` i løkka. Da ganger du bare opp til $n - 1$ og får $(n - 1)!$.
- **Summen av de $n$ første partallene**: $$2 + 4 + \cdots + 2n = n(n + 1)$$

  Summen av de $n$ første partallene er produktet av $n$ og det neste tallet, $n + 1$.

  Hvorfor: Hvert ledd er 2 ganger et tall, så du kan sette 2 utenfor:

  $$2 + 4 + \cdots + 2n = 2(1 + 2 + \cdots + n)$$

  Skriv $1 + 2 + \cdots + n$ forlengs og baklengs under hverandre. Hvert par tall som står over hverandre har summen $n + 1$, og det er $n$ par. To slike summer er altså $n(n + 1)$. Det er nettopp $2(1 + 2 + \cdots + n)$.

  Eksempel: Med $n = 5$ er $2 + 4 + 6 + 8 + 10 = 30$, og $5 \cdot 6 = 30$. Med $n = 15$ blir summen $15 \cdot 16 = 240$.

  Vanlig feil: å bruke det siste partallet som $n$. Går summen til 20, er $n = 10$, og summen er $10 \cdot 11 = 110$.

## Nøkkelpunkter
- Skriv algoritmen med ord før du koder: hva er startverdiene, hva gjentas, og når skal løkken stoppe?

  Et program gjør nøyaktig det du skriver, ikke det du mener. Planlegger du med ord først, ser du lettere hva som mangler. Tre spørsmål dekker de fleste løkker:

  1. Startverdier: hvilke variabler trenger du, og hva er de før løkka? En sum starter på 0, et produkt på 1.
  2. Hva gjentas: hva skjer i hver runde?
  3. Stopp: skal løkka gå et kjent antall ganger (`for`), eller til en betingelse slår til (`while`)?

  Eksempel: «Hvor mange år tar det før 1000 kr blir mer enn 2000 kr med 7 % rente?» Med ord: Start med beløp 1000 og år 0. Gang beløpet med 1,07 og øk år med 1. Gjenta så lenge beløpet er høyst 2000. Antall runder er ukjent, så du bruker `while`. Svaret blir 11 år, fordi

  $$1{,}07^{10} \approx 1{,}97 \qquad \text{og} \qquad 1{,}07^{11} \approx 2{,}10$$

  Vanlig feil: å bruke `for` når du ikke vet hvor mange runder som trengs.
- `range(1, n + 1)` i Python gir tallene 1 til og med $n$. Glemmer du $+1$, mangler det siste tallet.

  `range(a, b)` i Python starter på $a$ og stopper før $b$. Sluttverdien er altså ikke med. Skal du ha tallene $1, 2, \ldots, n$, må du skrive `range(1, n + 1)`.

  Hvorfor: Python teller fra 0. `range(5)` gir $0, 1, 2, 3, 4$, altså fem tall. Med to argumenter gjelder samme regel: sluttverdien er ikke med. `range(a, b)` gir derfor $b - a$ tall.

  Eksempel: `range(1, 6)` gir $1, 2, 3, 4, 5$, mens `range(1, 5)` bare gir $1, 2, 3, 4$. Summerer du kvadrattallene med `range(1, 6)`, får du $55$. Med `range(1, 5)` får du $30$, fordi $25$ mangler.

  Vanlig feil: å skrive `range(1, n)` når oppgaven sier «til og med $n$».
- Et program som skriver ut mange verdier, er en god måte å finne et mønster på. Mønsteret må likevel begrunnes matematisk.

  En datamaskin kan regne ut hundrevis av tilfeller på et sekund. Det er nyttig for å se et mønster og lage en hypotese. Men programmet viser bare tilfellene du har testet, og mønsteret kan svikte senere. Derfor må du begrunne det med algebra eller en figur.

  Fremgangsmåte:

  1. Skriv ut $n$ og verdien side om side.
  2. Se etter en sammenheng, for eksempel ved å sammenligne med $n^2$ eller $n(n + 1)$.
  3. Skriv hypotesen som en formel.
  4. Begrunn formelen for alle $n$.

  Eksempel: Summen av de $n$ første oddetallene gir $1, 4, 9, 16, 25$. Det ser ut som $n^2$. Begrunnelse: Det neste oddetallet er $2n + 1$, og

  $$n^2 + (2n + 1) = (n + 1)^2$$

  Hvert nytt oddetall gjør altså ett kvadrattall om til det neste.

  Vanlig feil: å skrive «programmet viser at formelen stemmer» som begrunnelse.
- Når du skal forklare et program, følg variablene steg for steg i en tabell.

  Når du skal forklare hva et program gjør, går du gjennom det slik datamaskinen gjør. Lag en tabell med én kolonne for hver variabel og én rad for hver runde. Skriv inn verdiene etter hver runde. Da ser du både svaret og hva programmet regner ut.

  Eksempel:

  ```python
  s = 0
  for i in range(1, 5):
      s = s + i**2
  print(s)
  ```

  | $i$ | $s$ |
  |---|---|
  | start | 0 |
  | 1 | 1 |
  | 2 | 5 |
  | 3 | 14 |
  | 4 | 30 |

  Programmet skriver ut 30. Det er summen av de fire første kvadrattallene.

  Vanlig feil: å bare gi svaret. «Forklar hva programmet gjør» krever at du sier hva variablene betyr, for eksempel «$s$ er summen av kvadrattallene så langt».

## Eksamensoppgaver
### eksamen-1: Summen av partall
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 2
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING
- regel: summere-med-lokke, summen-av-de-n-forste-partallene

#### a)
La $T_1 = 2$, $T_2 = 2 + 4$, $T_3 = 2 + 4 + 6$ og så videre. Lag et program som regner ut og skriver ut $T_1, T_2, \ldots, T_{15}$.

##### Hint
Start med en sum lik 0. Legg til $2n$ i hver runde, og skriv ut summen.

##### Løsning
```python
s = 0
for n in range(1, 16):
    s = s + 2*n
    print(n, s)
```
Programmet skriver ut 2, 6, 12, 20, 30, 42, … og til slutt 240.

##### Svar
tekst

#### b)
Beskriv sammenhengen du ser mellom $n$ og $T_n$, og argumenter for at den alltid gjelder.

##### Hint
Sammenlign $T_n$ med produktet $n(n + 1)$. Tenk deg $T_n$ som prikker ordnet i et rektangel.

##### Løsning
$2 = 1 \cdot 2$, $6 = 2 \cdot 3$, $12 = 3 \cdot 4$, $20 = 4 \cdot 5$. Det ser ut som $T_n = n(n + 1)$.

Argument: et rektangel med $n \cdot (n + 1)$ prikker utvides til $(n + 1)(n + 2)$ prikker ved å legge til
$$(n + 1)(n + 2) - n(n + 1) = 2(n + 1)$$
prikker, som er nettopp det neste partallet. Siden $T_1 = 2 = 1 \cdot 2$, og hvert nytt ledd passer med neste rektangel, er $T_n = n(n + 1)$ for alle $n$.

##### Svar
tekst

### eksamen-2: Fakultet og nuller på slutten
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 4
- poeng: 4
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING
- regel: fakultet, multiplisere-med-lokke

#### a)
Lag et program som regner ut $n!$ for et naturlig tall $n$. Bruk programmet til å regne ut $6!$, $12!$ og $20!$.

##### Hint
Start med produktet lik 1, og multipliser med $i$ for $i = 1, 2, \ldots, n$.

##### Løsning
```python
def fakultet(n):
    p = 1
    for i in range(1, n + 1):
        p = p * i
    return p

print(fakultet(6), fakultet(12), fakultet(20))
```
$$6! = 720, \qquad 12! = 479\,001\,600, \qquad 20! = 2\,432\,902\,008\,176\,640\,000$$

##### Svar
[6!] tall: 720
[12!] tall: 479001600
[20!] tall: 2432902008176640000

#### b)
Forklar hvorfor tallet $50!$ slutter på nøyaktig 12 nuller.

##### Hint
Hver null på slutten kommer fra en faktor $10 = 2 \cdot 5$. Det er mange flere faktorer 2 enn 5.

##### Løsning
Antall nuller er antall faktorer 5 i $50!$. Tallene 5, 10, 15, …, 50 gir én faktor 5 hver, altså 10 faktorer. Tallene 25 og 50 inneholder $5^2$ og gir én faktor 5 ekstra hver. Til sammen $10 + 2 = 12$ faktorer 5, og det er nok faktorer 2 til å lage 12 tiere.

##### Svar
tekst

## Øvingsoppgaver
### oving-1: Følg programmet
- nivå: lett
- regel: summere-med-lokke

#### a)
Hva skriver programmet ut?
```python
s = 0
for i in range(1, 6):
    s = s + i**2
print(s)
```

##### Hint
`range(1, 6)` gir $i = 1, 2, 3, 4, 5$. Hva legges til hver gang?

##### Løsning
Programmet summerer kvadrattallene:
$$1 + 4 + 9 + 16 + 25 = 55$$
Det skriver ut 55.

##### Svar
tall: 55

## Flervalg
### flervalg-1
- regel: summere-med-lokke

Hva skriver programmet ut?

```python
for i in range(1, 5):
    s = 0
    s = s + 2*i
print(s)
```

- [x] 8
  Riktig. `s = 0` står inne i løkka, så summen nullstilles i hver runde. Etter siste runde er $s = 0 + 2 \cdot 4 = 8$.
- [ ] 20
  Det er $2 + 4 + 6 + 8$. Men `s = 0` står inne i løkka, så bare det siste leddet blir igjen. Startverdien skal stå før løkka.
- [ ] 6
  `range(1, 5)` gir $i = 1, 2, 3, 4$. Den siste runden har $i = 4$, ikke $3$.
- [ ] 10
  `range(1, 5)` stopper før 5. Den siste runden har $i = 4$, så $s = 2 \cdot 4 = 8$.

### flervalg-2
- regel: summere-med-lokke

Programmet skal regne ut $1^2 + 2^2 + 3^2 + 4^2 + 5^2$:

```python
s = 0
for i in ...:
    s = s + i**2
print(s)
```

Hva skal stå i stedet for `...`?

- [x] `range(1, 6)`
  Riktig. `range(1, 6)` gir $1, 2, 3, 4, 5$, og programmet skriver ut $1 + 4 + 9 + 16 + 25 = 55$.
- [ ] `range(1, 5)`
  Sluttverdien er ikke med. `range(1, 5)` gir bare $1, 2, 3, 4$, så summen blir $30$, fordi $25$ mangler.
- [ ] `range(5)`
  `range(5)` gir $0, 1, 2, 3, 4$. Summen blir $30$, fordi $5^2 = 25$ mangler.
- [ ] `range(1, 7)`
  `range(1, 7)` gir $1, 2, \ldots, 6$. Da kommer $6^2 = 36$ med, og summen blir $91$.

### flervalg-3
- regel: multiplisere-med-lokke

Hva skriver programmet ut?

```python
p = 0
for i in range(1, 5):
    p = p * i
print(p)
```

- [x] 0
  Riktig. Startverdien er 0, og $0 \cdot i = 0$ i hver runde. Et produkt må starte på 1.
- [ ] 24
  Det er $1 \cdot 2 \cdot 3 \cdot 4$, som du får med `p = 1`. Med `p = 0` blir produktet 0 uansett.
- [ ] 10
  Det er summen $1 + 2 + 3 + 4$. Programmet ganger, og starter dessuten på 0.
- [ ] 6
  `range(1, 5)` gir $i = 1, 2, 3, 4$. Uansett blir svaret 0, fordi startverdien er 0.

### flervalg-4
- regel: multiplisere-med-lokke

Et beløp på 1000 kr øker med 5 % hvert år. Hva skriver programmet ut, avrundet til to desimaler?

```python
p = 1000
for i in range(3):
    p = p * 1.05
print(p)
```

- [x] 1157,63
  Riktig. `range(3)` gir tre runder, så $p = 1000 \cdot 1{,}05^3 \approx 1157{,}63$.
- [ ] 1150,00
  Du har lagt til 5 % av 1000 kr hvert år, altså $3 \cdot 50$ kr. Programmet ganger med 1,05, så renten regnes av det nye beløpet.
- [ ] 1050,00
  Det er bare én runde. `range(3)` gir $i = 0, 1, 2$, altså tre runder.
- [ ] 1215,51
  Det er $1000 \cdot 1{,}05^4$, med fire runder. `range(3)` gir tre runder, fordi den starter på 0.

### flervalg-5
- regel: fakultet

Hva er $6!$?

- [x] $720$
  Riktig. $6! = 1 \cdot 2 \cdot 3 \cdot 4 \cdot 5 \cdot 6 = 720$.
- [ ] $120$
  Det er $5!$. Du har stoppet på 5, slik `range(1, 6)` gjør. $6! = 120 \cdot 6 = 720$.
- [ ] $21$
  Det er summen $1 + 2 + \cdots + 6$. Fakultet er et produkt.
- [ ] $5040$
  Det er $7!$. Du har ganget med ett tall for mye.

### flervalg-6
- regel: fakultet

På hvor mange måter kan 4 personer stille seg i kø?

- [x] $24$
  Riktig. Første plass kan fylles på 4 måter, neste på 3, så 2 og 1: $4! = 4 \cdot 3 \cdot 2 \cdot 1 = 24$.
- [ ] $10$
  Du har lagt sammen $1 + 2 + 3 + 4$. Antall rekkefølger er et produkt.
- [ ] $256$
  Det er $4^4$. Da kan samme person stå på flere plasser. Når én person har fått en plass, er det én mindre å velge mellom.
- [ ] $16$
  Det er $4 \cdot 4$. Antall rekkefølger er $4 \cdot 3 \cdot 2 \cdot 1 = 24$.

### flervalg-7
- regel: summen-av-de-n-forste-partallene

Hva er $2 + 4 + 6 + \cdots + 20$?

- [x] $110$
  Riktig. Det er de 10 første partallene, så $n = 10$ og summen er $10 \cdot 11 = 110$.
- [ ] $420$
  Du har brukt det siste partallet som $n$. Summen går til $20 = 2 \cdot 10$, så $n = 10$, ikke $20$.
- [ ] $100$
  $n^2$ er summen av de $n$ første oddetallene. For partallene er summen $n(n + 1)$.
- [ ] $55$
  Det er $1 + 2 + \cdots + 10$. Hvert partall er 2 ganger et slikt tall, så summen er $2 \cdot 55 = 110$.

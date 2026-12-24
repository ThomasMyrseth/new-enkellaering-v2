---
tittel: Hva er en algoritme?
rekkefølge: 1
---
En algoritme er en presis oppskrift med trinn som løser et problem. Et program er en algoritme skrevet slik at en datamaskin kan utføre den. Mange metoder i matematikken er algoritmer.

## Regler
- **Løkke som summerer** (gjenta $n$ ganger og legg til tallet hver gang): $$S = 1 + 2 + 3 + \ldots + n$$

  Summen $S$ er alle hele tall fra $1$ til $n$ lagt sammen. Et program finner den med en løkke. Du starter med $S = 0$. Så går du gjennom tallene $1, 2, 3, \ldots, n$ ett etter ett, og legger hvert tall til $S$. Når løkken er ferdig, er $S$ summen.

  En løkke passer fordi du gjør det samme steget mange ganger. Datamaskinen blir ikke lei, så den kan like gjerne summere til $1000$ som til $5$.

  Eksempel: Med $n = 5$ blir $S$ etter tur $1$, $3$, $6$, $10$ og $15$. I Python:

  ```python
  S = 0
  for i in range(1, 6):
      S = S + i
  print(S)
  ```

  Programmet skriver ut `15`, og $1 + 2 + 3 + 4 + 5 = 15$.

  Vanlig feil: å skrive `range(5)`. Det gir tallene $0$ til $4$, og summen blir $10$. En annen feil er å starte med $S = 1$, så det første tallet telles to ganger.
- **Valg med betingelse** (partall har rest 0 ved deling på 2): $$x \bmod 2 = 0 \;\Rightarrow\; x \text{ er et partall}$$

  Et valg lar algoritmen gjøre ulike ting avhengig av en betingelse. Betingelsen er et spørsmål med svaret ja eller nei. Her er spørsmålet: er resten $0$ når du deler $x$ på $2$?

  $x \bmod 2$ betyr resten når $x$ deles på $2$. Et partall kan deles i to like store deler uten noe til overs, så resten er $0$. Et oddetall har alltid $1$ til overs.

  Eksempel: $14 = 7 \cdot 2 + 0$, så $14 \bmod 2 = 0$, og $14$ er et partall. $17 = 8 \cdot 2 + 1$, så $17 \bmod 2 = 1$, og $17$ er et oddetall. I Python:

  ```python
  if x % 2 == 0:
      print("partall")
  else:
      print("oddetall")
  ```

  Samme idé virker for andre tall: $x \bmod 3 = 0$ betyr at $x$ er delelig med $3$.

  Vanlig feil: å tro at $14 \bmod 2$ er $7$. Svaret på delingen er $7$, men resten er $0$.
- **Gjentatt dobling** (start på 1 og doble $n$ ganger): $$1 \cdot \underbrace{2 \cdot 2 \cdot \ldots \cdot 2}_{n \text{ ganger}} = 2^n$$

  Å doble betyr å gange med $2$. Starter du på $1$ og dobler én gang, får du $2$. Dobler du igjen, får du $4$, så $8$, så $16$. Etter $n$ doblinger har du ganget med $2$ hele $n$ ganger. Det er nettopp det $2^n$ betyr.

  I et program er dette en løkke som kjører $n$ ganger og gjør `n = n * 2` hver gang. Det er programmet i den første øvingsoppgaven.

  Eksempel: En bakterie deler seg i to hvert $20$. minutt. Etter $3$ timer har den delt seg $9$ ganger, fordi $3$ timer er $180$ minutter. Da er det

  $$2^9 = 512$$

  bakterier.

  Vanlig feil: å tro at $2^n$ er $2 \cdot n$. Fem doblinger gir $2^5 = 32$, ikke $10$. En annen feil er å starte på $2$ i stedet for $1$. Da får du én dobling for mye.

## Nøkkelpunkter
- Byggeklossene er sekvens (trinn i rekkefølge), valg (`if`) og løkke (`for` og `while`).

  Alle algoritmer bygges av tre byggeklosser. Sekvens betyr at trinnene utføres i rekkefølge, ett etter ett, som i en oppskrift. Valg betyr at algoritmen gjør noe bare hvis en betingelse er sann: «hvis det regner, ta med paraply». Løkke betyr at noe gjentas.

  Det finnes to slags løkker. Bruk `for` når du vet hvor mange ganger noe skal gjentas: «rør $20$ ganger». Bruk `while` når du gjentar til noe skjer: «rør til deigen er jevn».

  Eksempel: Programmet som teller tall delelige med $3$ eller $5$ bruker alle tre. Sekvens: sett `antall = 0`, kjør løkken, skriv ut. Løkke: gå gjennom tallene fra $1$ til $30$. Valg: øk `antall` bare hvis tallet er delelig.

  Eksempel med `while`: finn den første toerpotensen over $1000$.

  ```python
  n = 1
  while n <= 1000:
      n = n * 2
  print(n)
  ```

  Programmet skriver ut `1024`.
- Skriv algoritmen med ord eller som et flytdiagram før du programmerer.

  Et program har to slags vanskeligheter. Den ene er å finne ut hva som skal gjøres. Den andre er å skrive det riktig i Python. Gjør det ene om gangen. Skriv først algoritmen med vanlige ord eller tegn et flytdiagram. Oversett til kode etterpå.

  I et flytdiagram er start og stopp ovaler, handlinger er rektangler, og spørsmål er ruter med pilene «ja» og «nei».

  Gjør det slik. Skriv hva som kommer inn, og hva som skal ut. Skriv trinnene nummerert. Oversett hvert trinn til én eller noen få linjer kode.

  Eksempel: Tell tallene fra $1$ til $30$ som er delelige med $3$ eller $5$.

  1. Sett antall til $0$.
  2. For hvert tall fra $1$ til $30$: hvis tallet er delelig med $3$ eller $5$, øk antall med $1$.
  3. Skriv ut antall.

  Hvert trinn blir en del av programmet i øvingsoppgaven. Feil i tankegangen ser du lettere i ord enn i kode.
- Kjør algoritmen for hånd med små tall («vær datamaskinen»), og før en tabell over verdiene til variablene.

  Å «være datamaskinen» betyr at du går gjennom programmet linje for linje, akkurat som datamaskinen gjør. Hver gang en variabel får en ny verdi, skriver du den i en tabell. Da ser du nøyaktig hva programmet gjør, og du kan finne feil før du kjører det.

  Bruk små tall, så tabellen blir kort.

  Eksempel: Summeløkken med $n = 4$. Før løkken er $S = 0$. Hver rad viser $i$ og $S$ etter én runde:

  $$\begin{array}{c|c} i & S \\ \hline - & 0 \\ 1 & 1 \\ 2 & 3 \\ 3 & 6 \\ 4 & 10 \end{array}$$

  Programmet skriver ut $10$. Det stemmer med $1 + 2 + 3 + 4 = 10$.

  Vanlig feil: å hoppe over en runde eller glemme hvilken verdi variabelen hadde. Skriv derfor en ny rad for hver runde, også når det føles unødvendig.
- Skriftlig addisjon, primtallsfaktorisering og å løse en ligning steg for steg er også algoritmer.

  En algoritme er en presis oppskrift. Mange metoder du kjenner fra matematikken er nettopp det. Du følger de samme trinnene hver gang, uansett hvilke tall det gjelder.

  Skriftlig addisjon: Start med enerne. Legg sammen sifrene. Hvis summen er $10$ eller mer, skriver du enersifferet og fører $1$ i mente. Gå så til neste kolonne. Her er både et valg (mente eller ikke) og en løkke (én kolonne om gangen).

  Primtallsfaktorisering: Del på det minste primtallet som går opp, og gjenta til du står igjen med $1$.

  Eksempel: $60 = 2 \cdot 30$, $30 = 2 \cdot 15$ og $15 = 3 \cdot 5$. Altså er

  $$60 = 2 \cdot 2 \cdot 3 \cdot 5$$

  Å løse en ligning følger også faste trinn: samle $x$-leddene på én side, tallene på den andre, og del til slutt.

  Når du ser en metode som en algoritme, kan du også programmere den.
- I Python gir `x % 2` resten når `x` deles på 2.

  I Python er `%` ikke prosent. Tegnet gir resten etter deling. `x % 2` er resten når `x` deles på $2$. Det er det samme som $x \bmod 2$ i matematikken.

  Resten forteller om et tall går opp i et annet. Er resten $0$, går delingen opp. Derfor sjekker `x % 2 == 0` om `x` er et partall, og `x % 3 == 0` sjekker om `x` er delelig med $3$.

  Eksempel: $17 = 3 \cdot 5 + 2$. Da er `17 % 5` lik $2$, og `17 % 2` er $1$. Tallet $2026$ gir `2026 % 2` lik $0$, så $2026$ er et partall.

  Et nyttig triks: `x % 10` gir det siste sifferet i `x`. For eksempel er `347 % 10` lik $7$.

  Vanlig feil: å skrive `=` i stedet for `==` i en betingelse. Ett likhetstegn gir en variabel en verdi. To likhetstegn spør om to verdier er like.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Vær datamaskinen
- nivå: lett
- regel: gjentatt-dobling

#### a)
Hva skriver programmet ut?

```python
n = 1
for i in range(5):
    n = n * 2
print(n)
```

##### Hint
`range(5)` gjør at løkken kjører 5 ganger. Før en tabell over verdien til `n`.

##### Løsning
`n` blir 2, 4, 8, 16 og 32. Programmet skriver ut `32`, fordi $2^5 = 32$.

##### Svar
tall: 32

### oving-2: Delelig med 3 eller 5
- nivå: middels
- regel: valg-med-betingelse

#### a)
Lag en algoritme som teller hvor mange av tallene fra 1 til 30 som er delelig med 3 eller med 5. Skriv den som et program, og finn svaret.

##### Hint
Gå gjennom alle tallene med en løkke. Bruk `%` til å sjekke om resten er 0.

##### Løsning
```python
antall = 0
for x in range(1, 31):
    if x % 3 == 0 or x % 5 == 0:
        antall = antall + 1
print(antall)
```
Programmet skriver ut `14`. Kontroll uten program: 10 tall er delelige med 3, og 6 er delelige med 5. Tallene 15 og 30 er telt to ganger, så svaret er $10 + 6 - 2 = 14$.

##### Svar
tall: 14

## Flervalg
### flervalg-1
- regel: lokke-som-summerer

Hva skriver programmet ut?

```python
S = 0
for i in range(1, 7):
    S = S + i
print(S)
```

- [x] $21$
  Riktig. `range(1, 7)` gir $1, 2, 3, 4, 5, 6$, og $1 + 2 + 3 + 4 + 5 + 6 = 21$.
- [ ] $28$
  Du har tatt med $7$. `range(1, 7)` stopper før $7$, så det siste tallet er $6$.
- [ ] $22$
  Du har startet med $S = 1$. Programmet starter med $S = 0$, ellers telles det første tallet to ganger.
- [ ] $6$
  $6$ er den siste verdien til `i`, ikke summen. Programmet skriver ut `S`, som er $21$.

### flervalg-2
- regel: lokke-som-summerer

Du vil summere $1 + 2 + \ldots + 10$ med en løkke `for i in ...`. Hvilken `range` gir riktig sum?

- [x] `range(1, 11)`
  Riktig. Den gir tallene $1$ til $10$, og summen blir $55$.
- [ ] `range(10)`
  Den gir tallene $0$ til $9$. Da mangler $10$, og summen blir $45$.
- [ ] `range(1, 10)`
  Den stopper før $10$, så den gir $1$ til $9$. Summen blir $45$.
- [ ] `range(2, 11)`
  Den starter på $2$, så $1$ mangler. Summen blir $54$.

### flervalg-3
- regel: valg-med-betingelse

Hva skriver Python ut for `23 % 5`?

- [x] $3$
  Riktig. $23 = 4 \cdot 5 + 3$, og `%` gir resten, altså $3$.
- [ ] $4$
  $4$ er svaret på delingen, ikke resten. $23 = 4 \cdot 5 + 3$, så resten er $3$.
- [ ] $4{,}6$
  Det er vanlig deling, $23 : 5$. `%` gir bare resten: $3$.
- [ ] $1{,}15$
  Du har lest `%` som prosent og regnet $23$ % av $5$. I Python gir `%` resten etter deling.

### flervalg-4
- regel: valg-med-betingelse

Hva skriver programmet ut?

```python
antall = 0
for x in range(1, 21):
    if x % 2 == 0:
        antall = antall + 1
print(antall)
```

- [x] $10$
  Riktig. Partallene fra $1$ til $20$ er $2, 4, \ldots, 20$. Det er $10$ tall.
- [ ] $20$
  Du har telt alle tallene. `antall` øker bare når betingelsen `x % 2 == 0` er sann, altså for partall.
- [ ] $9$
  Du har glemt $20$. `range(1, 21)` går til og med $20$, og $20$ er et partall.
- [ ] $110$
  Du har lagt sammen partallene: $2 + 4 + \ldots + 20 = 110$. Programmet legger til $1$ hver gang, så det teller dem.

### flervalg-5
- regel: gjentatt-dobling

En bakterie deler seg i to hvert $20$. minutt. Du starter med $1$ bakterie. Hvor mange bakterier er det etter $2$ timer?

- [x] $64$
  Riktig. $2$ timer er $120$ minutter, altså $6$ delinger. $2^6 = 64$.
- [ ] $12$
  Du har regnet $2 \cdot 6$. Seks doblinger er $2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 2^6 = 64$.
- [ ] $128$
  Du har startet på $2$ i stedet for $1$. Da får du én dobling for mye. Fra $1$ bakterie gir $6$ doblinger $64$.
- [ ] $4$
  Du har brukt $2$ timer som antall doblinger. Bakterien deler seg hvert $20$. minutt, så det blir $6$ doblinger.

### flervalg-6
- regel: gjentatt-dobling

Hva skriver programmet ut?

```python
n = 1
for i in range(7):
    n = n * 2
print(n)
```

- [x] $128$
  Riktig. Løkken kjører $7$ ganger, så $n = 2^7 = 128$.
- [ ] $14$
  Du har regnet $2 \cdot 7$. Programmet ganger med $2$ sju ganger: $2^7 = 128$.
- [ ] $64$
  Du har kjørt løkken $6$ ganger. `range(7)` gir $0, 1, \ldots, 6$, altså $7$ runder.
- [ ] $256$
  Du har kjørt løkken $8$ ganger. `range(7)` gir $7$ runder, så $n = 2^7 = 128$.

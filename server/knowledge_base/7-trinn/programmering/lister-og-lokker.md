---
tittel: Data i lister og løkker
rekkefølge: 1
---
Et program kan lagre et datasett i en liste og gå gjennom verdiene én etter én med en løkke. Slik kan vi summere, telle og finne største og minste verdi i store datasett.

## Regler
- **Summen med en løkke** (en variabel starter på 0, og hver verdi legges til): $$S = x_1 + x_2 + \ldots + x_n$$

  $S$ er summen. $x_1$ er den første verdien i listen, $x_2$ den andre og $x_n$ den siste. $n$ er antall verdier, og prikkene betyr «og så videre».

  Et program legger sammen slik du gjør i hodet: ett tall om gangen. Det har en variabel, `total`, som starter på 0. For hver verdi i listen legger programmet verdien til `total`. Når løkken er ferdig, er `total` lik summen. Vi starter på 0 fordi summen er 0 før du har lagt sammen noe.

  Eksempel: Summen av 5, 8, 3 og 10.

  ```python
  tall = [5, 8, 3, 10]
  total = 0
  for x in tall:
      total = total + x
  print(total)
  ```

  `total` blir 5, 13, 16 og til slutt 26. Programmet skriver ut `26`, og det stemmer:

  $$5 + 8 + 3 + 10 = 26$$

  Vanlig feil: å sette `total = 0` inne i løkken. Da starter summen på nytt i hver runde, og programmet skriver bare ut den siste verdien, 10.
- **Telle med en betingelse** (legg til 1 hver gang betingelsen er sann): $$\text{antall} = \text{antall verdier } x_i \text{ der } x_i < 0$$

  Noen ganger vil du ikke legge sammen verdiene, men telle hvor mange som oppfyller en betingelse. En betingelse er et spørsmål med svaret ja eller nei, for eksempel «er tallet under 0?». $x_i$ betyr en hvilken som helst verdi i listen.

  Programmet har en variabel `antall` som starter på 0. Løkken går gjennom listen. For hver verdi spør `if` om betingelsen er sann. Er svaret ja, legger programmet til 1. Er svaret nei, skjer ingenting.

  Eksempel: Hvor mange dager kom det mer enn 10 mm regn?

  ```python
  regn = [0, 12, 4, 15, 11, 0, 9]
  antall = 0
  for r in regn:
      if r > 10:
          antall = antall + 1
  print(antall)
  ```

  Programmet skriver ut `3`, for dagene med 12, 15 og 11 mm.

  Vanlig feil: å skrive `antall = antall + r`. Da legger du sammen verdiene i stedet for å telle dem. Når du teller, legger du alltid til 1.
- **Største verdi**: $$\max(x_1, x_2, \ldots, x_n)$$

  $\max$ betyr den største verdien. $\max(x_1, x_2, \ldots, x_n)$ er altså det største tallet i listen.

  Et program finner den største verdien slik du gjør med øynene. Det husker det største tallet så langt i en variabel. Så går det gjennom listen. Er en verdi større enn den det husker, bytter det til den nye verdien. Når listen er ferdig, husker programmet den største.

  Start med den første verdien i listen, ikke med 0. Er alle tallene negative, er 0 større enn alle, og da blir svaret feil.

  Eksempel: Temperaturene $-6$, $-2$, $-9$ og $-4$.

  ```python
  data = [-6, -2, -9, -4]
  storst = data[0]
  for x in data:
      if x > storst:
          storst = x
  print(storst)
  ```

  `storst` er først $-6$, så $-2$, og blir værende $-2$. Programmet skriver ut `-2`. Python har også en ferdig funksjon: `max(data)` gir det samme svaret.

  Vanlig feil: å starte med `storst = 0`. Da skriver programmet ut 0, som ikke engang er med i listen.

## Nøkkelpunkter
- En liste lagrer mange verdier under ett navn, for eksempel `temperaturer = [3, -2, 5, 8, -1, 4, 6]`. `len(temperaturer)` gir antall verdier.

  En vanlig variabel lagrer én verdi. En liste lagrer mange verdier under ett navn. I Python skriver du verdiene mellom hakeparenteser, med komma mellom. Rekkefølgen blir tatt vare på.

  Har du temperaturen for hver dag i en måned, slipper du å lage 30 variabler. Du lager én liste, og programmet kan gå gjennom alle verdiene.

  `len` er en funksjon som gir lengden av listen, altså hvor mange verdier den har. Det trenger du for eksempel når du skal regne ut gjennomsnittet.

  Eksempel:

  ```python
  temperaturer = [3, -2, 5, 8, -1, 4, 6]
  print(len(temperaturer))
  ```

  Programmet skriver ut `7`, fordi listen har sju verdier.

  Vanlig feil: å bruke desimalkomma i listen. I Python skiller komma verdiene fra hverandre, så $2{,}5$ må skrives `2.5`. Skriver du `[2,5]`, får du en liste med de to tallene 2 og 5.
- Løkken `for t in temperaturer:` gjør det samme med hver verdi. En variabel som `total` starter på 0 og vokser for hver runde.

  En løkke gjentar de samme linjene flere ganger. `for t in temperaturer:` betyr: «For hver verdi i listen, kall verdien `t` og gjør det som står under.» Linjene som hører til løkken, er rykket inn med fire mellomrom.

  I første runde er `t` den første verdien, i andre runde den andre, og så videre. Løkken stopper når det ikke er flere verdier igjen.

  En variabel som `total` husker noe fra runde til runde. Den starter på 0 før løkken, og i hver runde legger du til `t`. Er en verdi negativ, blir `total` mindre den runden.

  Eksempel: Listen er `[3, -2, 5]`, og i løkken står `total = total + t`. Følg `total` runde for runde:

  $$0 + 3 = 3 \qquad 3 + (-2) = 1 \qquad 1 + 5 = 6$$

  Etter løkken er `total` lik 6.

  Vanlig feil: å glemme innrykket. Linjer som ikke er rykket inn, hører ikke til løkken og kjøres bare én gang.
- Test programmet med en kort liste der du vet svaret, før du bruker det på et stort datasett.

  Et program kan ha feil selv om det kjører uten feilmelding. Med et stort datasett er det vanskelig å se om svaret er riktig. Derfor tester du først med en kort liste der du vet svaret.

  Slik gjør du det: Lag en liste med tre eller fire tall. Regn ut svaret i hodet. Kjør programmet med listen, og sammenlign svarene. Stemmer de, kan du bruke programmet på det store datasettet.

  Ta gjerne med spesielle tall i testlisten, som 0 og negative tall. Det er ofte der feilene gjemmer seg.

  Eksempel: Programmet skal telle dager under 0 grader. Test med `[2, -1, 0, -3]`. I hodet ser du at $-1$ og $-3$ er under 0, så svaret skal være 2. Skriver programmet ut 3, teller det også med 0. Da har du trolig skrevet `<=` i stedet for `<`.

  Tips: test med bare negative tall når programmet leter etter den største verdien. Starter `storst` på 0, gir listen `[-4, -2]` feil svar.
- I Scratch brukes lister og «gjenta»-blokker på samme måte. I regneark gjør formelen `SUMMER` det samme.

  Ideen med lister og løkker er den samme i alle verktøy. Det er bare skrivemåten som er ulik.

  I Scratch lager du en liste under «Variabler». Blokken «gjenta» kjører de samme blokkene mange ganger. Du lager en variabel `total` som starter på 0, og i hver runde legger du til neste element i listen. I et regneark står verdiene i en kolonne. Formelen `=SUMMER(A1:A4)` legger sammen cellene fra A1 til A4. Du trenger ingen løkke, for formelen går gjennom cellene for deg.

  Eksempel: Summen av 5, 8, 3 og 10 er 26 i alle tre verktøyene. I Python bruker du en `for`-løkke eller `sum(tall)`. I Scratch bruker du «gjenta 4 ganger». I regnearket skriver du tallene i A1 til A4 og bruker `=SUMMER(A1:A4)`.

  Tips: kan du løse en oppgave i ett verktøy, kan du overføre ideen til de andre.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Hva skriver programmet ut?
- nivå: lett
- regel: summen-med-en-lokke

#### a)
Hva skriver dette programmet ut?

```python
salg = [12, 7, 15, 9, 11]
total = 0
for s in salg:
    total = total + s
print(total)
```

##### Hint
Følg variabelen `total` runde for runde: 0, så 12, så …

##### Løsning
`total` blir 12, 19, 34, 43 og til slutt 54. Programmet skriver ut `54`, som er summen av salget:
$$12 + 7 + 15 + 9 + 11 = 54$$

##### Svar
tall: 54

### oving-2: Tell kalde dager
- nivå: middels
- regel: telle-med-en-betingelse

#### a)
Temperaturen klokken 7 en uke var `[3, -2, 5, -4, 0, -1, 6]`. Skriv et program som teller hvor mange dager temperaturen var under 0 grader. Hva blir svaret?

##### Hint
Bruk en variabel `antall = 0` og en `if`-setning inne i løkken.

##### Løsning
```python
temperaturer = [3, -2, 5, -4, 0, -1, 6]
antall = 0
for t in temperaturer:
    if t < 0:
        antall = antall + 1
print(antall)
```
Programmet skriver ut `3` (dagene med $-2$, $-4$ og $-1$ grader). Dagen med $0$ grader telles ikke, fordi $0$ ikke er under 0.

##### Svar
[programmet skriver ut] tall: 3

## Flervalg
### flervalg-1
- regel: summen-med-en-lokke

Hva skriver programmet ut?

```python
tall = [4, 7, 2, 6]
total = 0
for x in tall:
    total = total + x
print(total)
```

- [x] $19$
  Riktig. `total` blir $4$, $11$, $13$ og til slutt $19$. Det er summen $4 + 7 + 2 + 6$.
- [ ] $6$
  Det er bare den siste verdien. Det ville skjedd hvis `total = 0` stod inne i løkken. Her står den før løkken, så summen vokser.
- [ ] $4$
  Det er bare den første verdien. Løkken går gjennom alle fire tallene og legger hvert av dem til `total`.
- [ ] $0$
  `total` starter på $0$, men linjen `total = total + x` gjør den større i hver runde.

### flervalg-2
- regel: summen-med-en-lokke

Programmet skal finne summen av tallene i listen. Hva skriver det ut?

```python
tall = [5, 8, 3, 10]
for x in tall:
    total = 0
    total = total + x
print(total)
```

- [x] $10$
  Riktig. `total = 0` står inne i løkken, så summen starter på nytt i hver runde. Bare den siste verdien, $10$, blir igjen.
- [ ] $26$
  Det er summen programmet skulle finne. Men `total = 0` står inne i løkken, så `total` blir nullstilt i hver runde.
- [ ] $0$
  Etter `total = 0` kommer `total = total + x`. I siste runde blir `total` lik $0 + 10 = 10$.
- [ ] $5$
  Det er den første verdien. Løkken fortsetter, og i siste runde blir `total` lik $10$.

### flervalg-3
- regel: summen-med-en-lokke

Listen er `[3, -2, 5]`, og løkken har linjen `total = total + t`. `total` starter på $0$. Hva er `total` etter to runder?

- [x] $1$
  Riktig. Etter første runde er `total` lik $0 + 3 = 3$. Etter andre runde er den $3 + (-2) = 1$.
- [ ] $5$
  Du har regnet $3 + 2$. Den andre verdien er $-2$, så `total` blir mindre: $3 + (-2) = 1$.
- [ ] $6$
  Det er `total` etter alle tre rundene. Etter to runder er den $3 + (-2) = 1$.
- [ ] $-2$
  Det er verdien i andre runde, ikke summen. `total` husker summen fra før: $3 + (-2) = 1$.

### flervalg-4
- regel: telle-med-en-betingelse

Hva skriver programmet ut?

```python
regn = [0, 12, 4, 15, 11, 0, 9]
antall = 0
for r in regn:
    if r > 10:
        antall = antall + 1
print(antall)
```

- [x] $3$
  Riktig. Tre dager har mer enn $10$ mm: $12$, $15$ og $11$. For hver av dem legges $1$ til `antall`.
- [ ] $38$
  Det er summen $12 + 15 + 11$. Programmet legger til $1$, ikke `r`, så det teller dagene.
- [ ] $7$
  Det er antall dager i listen. Bare dagene der `r > 10` er sant, blir telt.
- [ ] $2$
  Du har glemt $11$. $11 > 10$ er sant, så den dagen telles med.

### flervalg-5
- regel: telle-med-en-betingelse

Programmet skal telle dager med temperatur under $0$ grader. Med listen `[2, -1, 0, -3]` skriver det ut $3$, men riktig svar er $2$. Hvilken linje er feil?

- [x] `if t <= 0:`
  Riktig. `<=` betyr «mindre enn eller lik», så $0$ blir også telt. Skriv `if t < 0:`.
- [ ] `antall = 0`
  Tellingen skal starte på $0$, så denne linjen er riktig.
- [ ] `antall = antall + 1`
  Når du teller, legger du til $1$ hver gang. Denne linjen er riktig.
- [ ] `for t in temperaturer:`
  Løkken skal gå gjennom alle verdiene. Feilen er i betingelsen: `<=` teller også med $0$.

### flervalg-6
- regel: storste-verdi

Hva skriver programmet ut?

```python
data = [-6, -2, -9, -4]
storst = 0
for x in data:
    if x > storst:
        storst = x
print(storst)
```

- [x] $0$
  Riktig. Ingen av tallene er større enn $0$, så `storst` blir aldri endret. Programmet har en feil: $0$ er ikke engang med i listen.
- [ ] $-2$
  Det er det største tallet i listen, men programmet finner det ikke. `storst` starter på $0$, og alle tallene er mindre enn $0$.
- [ ] $-9$
  Det er det minste tallet. Programmet bytter bare når `x > storst`, og det skjer aldri her.
- [ ] $-6$
  Det er den første verdien. `storst` starter på $0$, ikke på `data[0]`.

### flervalg-7
- regel: storste-verdi

Et program skal finne den største verdien i `data = [-6, -2, -9, -4]`. Hvilken startverdi for `storst` gir riktig svar?

- [x] `storst = data[0]`
  Riktig. Da starter `storst` på $-6$, som er med i listen. Løkken bytter til $-2$, og programmet skriver ut $-2$.
- [ ] `storst = 0`
  $0$ er større enn alle tallene i listen. Da blir `storst` aldri byttet, og programmet skriver ut $0$.
- [ ] `storst = len(data)`
  `len(data)` er $4$, som er større enn alle tallene. Programmet skriver ut $4$.
- [ ] `storst = -1`
  $-1$ er større enn alle tallene i listen. Programmet skriver ut $-1$, som ikke er med i listen.

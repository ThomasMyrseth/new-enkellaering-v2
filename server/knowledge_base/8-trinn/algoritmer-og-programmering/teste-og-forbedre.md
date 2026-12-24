---
tittel: Teste og forbedre algoritmer
rekkefølge: 2
---
En algoritme er ikke ferdig før den er testet. Gode tester finner feil i grensetilfeller, og en forbedret algoritme kan gi samme svar med langt færre steg.

## Regler
- **Summen av de $n$ første tallene** (én utregning i stedet for $n$ addisjoner): $$1 + 2 + \ldots + n = \frac{n(n + 1)}{2}$$

  Formelen gir summen $1 + 2 + \ldots + n$ med én utregning. En løkke trenger $n$ addisjoner. Formelen trenger bare én ganging, én addisjon og én deling, uansett hvor stor $n$ er.

  Hvorfor stemmer den? Skriv summen to ganger, én gang forlengs og én gang baklengs:

  $$\begin{array}{ccccccc} 1 & + & 2 & + & \ldots & + & n \\ n & + & (n - 1) & + & \ldots & + & 1 \end{array}$$

  Hvert par over hverandre har summen $n + 1$. Det er $n$ par, så de to radene har til sammen $n(n + 1)$. Det er summen to ganger, så du deler på $2$.

  Eksempel: Summen av tallene fra $1$ til $100$ er

  $$\frac{100 \cdot 101}{2} = 5050$$

  Sjekk med små tall: $n = 4$ gir $\frac{4 \cdot 5}{2} = 10$, og $1 + 2 + 3 + 4 = 10$.

  Vanlig feil: å glemme å dele på $2$. Da får du dobbelt så mye, for eksempel $10\,100$ i stedet for $5050$.
- **Primtallstest** (det holder å teste delere $d$ opp til kvadratroten av $n$): $$2 \leq d \leq \sqrt{n}$$

  Et primtall er et helt tall større enn $1$ som bare kan deles på $1$ og seg selv. For å teste et tall $n$ prøver du delere $d$ fra $2$ og oppover. Går ingen av dem opp, er $n$ et primtall. Regelen sier at du kan stoppe ved $\sqrt{n}$.

  Hvorfor? Delere kommer i par. Hvis $n = d \cdot e$, kan ikke både $d$ og $e$ være større enn $\sqrt{n}$. Da ville produktet blitt større enn $\sqrt{n} \cdot \sqrt{n} = n$. Minst én av dem er altså høyst $\sqrt{n}$. Finner du ingen deler opp til $\sqrt{n}$, finnes det ingen.

  Eksempel: Er $97$ et primtall? $\sqrt{97} \approx 9{,}8$, så du tester $d = 2, 3, \ldots, 9$. Ingen av dem går opp i $97$, så $97$ er et primtall. Tallet $91$ har $\sqrt{91} \approx 9{,}5$. Der går $7$ opp, fordi $91 = 7 \cdot 13$.

  Vanlig feil: å stoppe rett før $\sqrt{n}$. For $n = 49$ må du teste $d = 7$, ellers tror du at $49$ er et primtall. Derfor står det $d \leq \sqrt{n}$.

## Nøkkelpunkter
- Test med vanlige tall, med grensetilfeller (0, 1 og negative tall) og med tall der du vet svaret.

  Et program kan virke for vanlige tall og likevel feile for spesielle tall. Derfor tester du med tre typer tall. Vanlige tall viser at programmet virker i de fleste tilfeller. Grensetilfeller er tall der noe spesielt kan skje, som $0$, $1$ og negative tall. Tall der du vet svaret, lar deg se om programmet svarer riktig.

  Gjør det slik. Lag en liste med testtall før du kjører. Skriv ned svaret du forventer for hvert tall. Kjør programmet og sammenlign.

  Eksempel: Primtallsprogrammet i øvingsoppgaven. Du vet at $7$ er et primtall og at $9 = 3 \cdot 3$ ikke er det. Programmet svarer `True` og `False`, som er riktig. Grensetilfellet $1$ gir `True`. Det er feil, for $1$ er ikke et primtall. Løkken kjører aldri når $n = 1$, så svaret blir stående som `True`. Det samme skjer for $0$ og negative tall.

  Uten grensetilfellet ville du ikke funnet feilen.
- Når programmet gir feil svar: følg variablene steg for steg og finn hvor det går galt.

  Når et program gir feil svar, skal du ikke gjette på hva som er galt. Følg heller hva som skjer med variablene, steg for steg. Finn det første stedet der en variabel får en annen verdi enn du ventet. Der er feilen.

  Gjør det slik. Skriv ned hva variablene skal være etter hver runde. Legg inn `print(i, S)` inne i løkken, eller lag en tabell for hånd. Sammenlign med det du ventet.

  Eksempel: Programmet skal summere $1 + 2 + 3 + 4 + 5 = 15$, men skriver ut $10$:

  ```python
  S = 0
  for i in range(5):
      S = S + i
  print(S)
  ```

  Følger du variablene, ser du at $i$ blir $0, 1, 2, 3, 4$, og at $S$ blir $0, 1, 3, 6, 10$. Løkken starter på $0$ og stopper på $4$. Rett feilen med `range(1, 6)`, så $i$ går fra $1$ til $5$.
- Forbedre ved å bruke færre steg, skrive tydeligere kode eller la programmet tåle flere typer input.

  Et program som virker, kan ofte bli bedre. Det finnes tre vanlige måter.

  Færre steg: Finn en smartere metode. Summeformelen erstatter en lang løkke. Primtallstesten kan stoppe ved $\sqrt{n}$ i stedet for $n - 1$.

  Tydeligere kode: Gi variablene navn som sier hva de er, for eksempel `er_primtall` i stedet for `x`. Da er det lettere å finne feil, også for andre som leser koden.

  Flere typer input: Programmet skal gi riktig svar også for $0$, $1$ og negative tall.

  Eksempel: Primtallsprogrammet blir bedre med en sjekk for små tall og en kortere løkke:

  ```python
  er_primtall = True
  if n < 2:
      er_primtall = False
  for d in range(2, int(n ** 0.5) + 1):
      if n % d == 0:
          er_primtall = False
  ```

  For $n = 101$ kjører løkken nå $9$ ganger i stedet for $99$. Og $n = 1$ gir riktig svar, `False`.
- Sammenlign to algoritmer for samme problem: hvilken bruker færrest steg når $n$ blir stor?

  To algoritmer kan gi samme svar, men bruke svært ulikt antall steg. For små tall merker du knapt forskjellen. Når $n$ blir stor, kan den ene bruke sekunder og den andre timer. Derfor teller du steg og ser hvordan antallet vokser med $n$.

  Gjør det slik. Finn hvor mange ganger løkken kjører, uttrykt med $n$. Regn ut antallet for en liten og en stor $n$. Sammenlign.

  Eksempel: Summen $1 + 2 + \ldots + n$. Løkken bruker $n$ addisjoner, mens formelen alltid bruker tre regneoperasjoner. Med $n = 1\,000\,000$ gjør løkken en million addisjoner. Formelen gir svaret med en gang:

  $$\frac{1\,000\,000 \cdot 1\,000\,001}{2} = 500\,000\,500\,000$$

  Primtallstesten: For $n = 100$ tester den opprinnelige $98$ delere og den forbedrede $9$. For $n = 10\,007$ er det $10\,005$ mot $99$. Jo større $n$ er, desto mer vinner du.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Test primtallsprogrammet
- nivå: middels
- regel: primtallstest

#### a)
Programmet skal sjekke om et tall er et primtall:

```python
n = int(input("Tall: "))
er_primtall = True
for d in range(2, n):
    if n % d == 0:
        er_primtall = False
print(er_primtall)
```

Test programmet med $n = 7$, $n = 9$ og $n = 1$. Hvilken test avslører en feil, og hvordan kan du rette den?

##### Hint
For $n = 1$ kjører løkken ikke en eneste gang. Hva blir da skrevet ut? Er 1 et primtall?

##### Løsning
$n = 7$ gir `True`, og $n = 9$ gir `False`, som begge er riktige. $n = 1$ gir `True`, men 1 er ikke et primtall. Rett feilen med en sjekk før løkken:

```python
if n < 2:
    er_primtall = False
```

### oving-4: Færre steg
- nivå: vanskelig
- regel: primtallstest

#### a)
Hvor mange ganger kjører løkken i programmet over når $n = 101$? Hvor mange delere trenger du å teste hvis du bare tester opp til $\sqrt{n}$?

##### Hint
`range(2, n)` går fra 2 til og med $n - 1$. $\sqrt{101}$ er litt mer enn 10.

##### Løsning
Løkken tester $d = 2, 3, \ldots, 100$, altså $99$ ganger. Siden $10 < \sqrt{101} < 11$, holder det å teste $d = 2, 3, \ldots, 10$, altså $9$ delere.

##### Svar
[løkken i programmet] tall: 99
[delere opp til √n] tall: 9

#### b)
Forklar hvorfor det holder å teste delere opp til $\sqrt{n}$.

##### Hint
Hvis $n = d \cdot e$, kan både $d$ og $e$ være større enn $\sqrt{n}$?

##### Løsning
Hvis $n = d \cdot e$ og både $d > \sqrt{n}$ og $e > \sqrt{n}$, blir $d \cdot e > \sqrt{n} \cdot \sqrt{n} = n$. Det er umulig. Minst én av faktorene er derfor høyst $\sqrt{n}$, og den finner vi med den forbedrede testen.

#### c)
Tallet $10\,007$ er et primtall. Hvor mange delere tester den opprinnelige og den forbedrede algoritmen?

##### Hint
$\sqrt{10\,007} \approx 100{,}03$.

##### Løsning
Den opprinnelige tester $d = 2, \ldots, 10\,006$, altså $10\,005$ delere. Den forbedrede tester $d = 2, \ldots, 100$, altså $99$ delere. Den forbedrede er omtrent 100 ganger raskere.

##### Svar
[den opprinnelige] tall: 10005
[den forbedrede] tall: 99

## Flervalg
### flervalg-1
- regel: summen-av-de-n-forste-tallene

Hva er $1 + 2 + \ldots + 50$?

- [x] $1275$
  Riktig. $\frac{50 \cdot 51}{2} = \frac{2550}{2} = 1275$.
- [ ] $2550$
  Du har glemt å dele på $2$. $50 \cdot 51$ er summen to ganger.
- [ ] $1250$
  Du har brukt $n \cdot n$ i stedet for $n(n + 1)$. Riktig er $\frac{50 \cdot 51}{2} = 1275$.
- [ ] $1225$
  Du har brukt $(n - 1) \cdot n$. Riktig er $\frac{50 \cdot 51}{2} = 1275$.

### flervalg-2
- regel: summen-av-de-n-forste-tallene

Summen $1 + 2 + \ldots + n$ er $210$. Hva er $n$?

- [x] $20$
  Riktig. $\frac{n(n + 1)}{2} = 210$ gir $n(n + 1) = 420 = 20 \cdot 21$, så $n = 20$.
- [ ] $105$
  Du har delt $210$ på $2$. Formelen sier at $n(n + 1) = 2 \cdot 210 = 420$, og $20 \cdot 21 = 420$.
- [ ] $21$
  $21$ er $n + 1$. $20 \cdot 21 = 420$, så $n = 20$.
- [ ] $14$
  Du har tatt kvadratroten av $210$ og rundet av. Sjekk: $\frac{14 \cdot 15}{2} = 105$, ikke $210$.

### flervalg-3
- regel: summen-av-de-n-forste-tallene

Programmet skal summere $1 + 2 + 3 + 4 + 5 = 15$, men skriver ut $10$.

```python
S = 0
for i in range(5):
    S = S + i
print(S)
```

Hva må stå i stedet for `range(5)`?

- [x] `range(1, 6)`
  Riktig. Da går `i` fra $1$ til $5$, og summen blir $15$. Det stemmer med $\frac{5 \cdot 6}{2} = 15$.
- [ ] `range(1, 5)`
  Den gir $1$ til $4$, fordi `range` stopper før det siste tallet. Summen blir fortsatt $10$.
- [ ] `range(2, 6)`
  Den starter på $2$, så $1$ mangler. Summen blir $14$.
- [ ] `range(1, 7)`
  Den går til og med $6$. Summen blir $21$, som er ett tall for mye.

### flervalg-4
- regel: primtallstest

Du skal teste om $97$ er et primtall. Hva er den største deleren $d$ du må teste?

- [x] $9$
  Riktig. $\sqrt{97} \approx 9{,}8$, så det holder å teste $d = 2, 3, \ldots, 9$.
- [ ] $96$
  Det er det den opprinnelige løkken gjør. Det holder å teste opp til $\sqrt{97} \approx 9{,}8$.
- [ ] $48$
  Du har delt $97$ på $2$. Det holder å teste opp til kvadratroten, $\sqrt{97} \approx 9{,}8$.
- [ ] $10$
  $10$ er større enn $\sqrt{97} \approx 9{,}8$. Det holder å teste opp til $9$.

### flervalg-5
- regel: primtallstest

Ola tester delere $d = 2, 3, 4, \ldots$ så lenge $d < \sqrt{n}$. Han glemmer at det skal være $d \leq \sqrt{n}$. Hvilket tall vil Ola feilaktig kalle et primtall?

- [x] $49$
  Riktig. $\sqrt{49} = 7$, så Ola tester bare $d = 2, \ldots, 6$. Ingen av dem går opp, men $49 = 7 \cdot 7$.
- [ ] $47$
  $47$ er et primtall, så Ola svarer riktig her.
- [ ] $45$
  $3$ går opp i $45$, og $3 < \sqrt{45}$. Ola finner deleren og svarer riktig.
- [ ] $51$
  $3$ går opp i $51$, og $3 < \sqrt{51}$. Ola finner deleren og svarer riktig.

### flervalg-6
- regel: primtallstest

Er $91$ et primtall?

- [x] Nei, $91 = 7 \cdot 13$
  Riktig. $\sqrt{91} \approx 9{,}5$, så du tester $d$ opp til $9$. Der går $7$ opp.
- [ ] Ja, fordi $91 = 1 \cdot 91$
  Alle tall kan skrives som $1$ ganger seg selv. Et primtall har ingen andre delere, men $7$ går opp i $91$.
- [ ] Ja, fordi verken $2$, $3$ eller $5$ går opp
  Du har stoppet for tidlig. Du må teste alle $d$ opp til $\sqrt{91} \approx 9{,}5$, og $91 = 7 \cdot 13$.
- [ ] Nei, $91 = 3 \cdot 31$
  $3 \cdot 31 = 93$. $91$ er ikke delelig med $3$, fordi tverrsummen er $10$. Deleren er $7$: $91 = 7 \cdot 13$.

### flervalg-7
- regel: primtallstest

Den forbedrede algoritmen tester $d = 2, 3, \ldots$ opp til $\sqrt{n}$. Hvor mange delere tester den for $n = 200$?

- [x] $13$
  Riktig. $\sqrt{200} \approx 14{,}1$, så den tester $d = 2, 3, \ldots, 14$. Det er $13$ delere.
- [ ] $14$
  Du har telt fra $1$. Testen starter på $d = 2$, så $2, 3, \ldots, 14$ er $13$ delere.
- [ ] $198$
  Det er den opprinnelige algoritmen, som tester $d = 2, \ldots, 199$.
- [ ] $100$
  Du har delt $200$ på $2$. Det holder å teste opp til $\sqrt{200} \approx 14{,}1$.

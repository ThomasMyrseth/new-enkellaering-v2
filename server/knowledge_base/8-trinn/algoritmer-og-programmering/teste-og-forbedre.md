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

#### a)
Hvor mange ganger kjører løkken i programmet over når $n = 101$? Hvor mange delere trenger du å teste hvis du bare tester opp til $\sqrt{n}$?

##### Hint
`range(2, n)` går fra 2 til og med $n - 1$. $\sqrt{101}$ er litt mer enn 10.

##### Løsning
Løkken tester $d = 2, 3, \ldots, 100$, altså $99$ ganger. Siden $10 < \sqrt{101} < 11$, holder det å teste $d = 2, 3, \ldots, 10$, altså $9$ delere.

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

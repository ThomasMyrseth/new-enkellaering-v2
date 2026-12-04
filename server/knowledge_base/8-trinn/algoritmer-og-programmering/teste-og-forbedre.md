---
tittel: Teste og forbedre algoritmer
rekkefølge: 2
---
En algoritme er ikke ferdig før den er testet. Gode tester finner feil i grensetilfeller, og en forbedret algoritme kan gi samme svar med langt færre steg.

## Regler
- **Summen av de $n$ første tallene** (én utregning i stedet for $n$ addisjoner): $$1 + 2 + \ldots + n = \frac{n(n + 1)}{2}$$
- **Primtallstest** (det holder å teste delere $d$ opp til kvadratroten av $n$): $$2 \leq d \leq \sqrt{n}$$

## Nøkkelpunkter
- Test med vanlige tall, med grensetilfeller (0, 1 og negative tall) og med tall der du vet svaret.
- Når programmet gir feil svar: følg variablene steg for steg og finn hvor det går galt.
- Forbedre ved å bruke færre steg, skrive tydeligere kode eller la programmet tåle flere typer input.
- Sammenlign to algoritmer for samme problem: hvilken bruker færrest steg når $n$ blir stor?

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

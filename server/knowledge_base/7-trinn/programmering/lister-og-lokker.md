---
tittel: Data i lister og løkker
rekkefølge: 1
---
Et program kan lagre et datasett i en liste og gå gjennom verdiene én etter én med en løkke. Slik kan vi summere, telle og finne største og minste verdi i store datasett.

## Regler
- **Summen med en løkke** (en variabel starter på 0, og hver verdi legges til): $$S = x_1 + x_2 + \ldots + x_n$$
- **Telle med en betingelse** (legg til 1 hver gang betingelsen er sann): $$\text{antall} = \text{antall verdier } x_i \text{ der } x_i < 0$$
- **Største verdi**: $$\max(x_1, x_2, \ldots, x_n)$$

## Nøkkelpunkter
- En liste lagrer mange verdier under ett navn, for eksempel `temperaturer = [3, -2, 5, 8, -1, 4, 6]`. `len(temperaturer)` gir antall verdier.
- Løkken `for t in temperaturer:` gjør det samme med hver verdi. En variabel som `total` starter på 0 og vokser for hver runde.
- Test programmet med en kort liste der du vet svaret, før du bruker det på et stort datasett.
- I Scratch brukes lister og «gjenta»-blokker på samme måte. I regneark gjør formelen `SUMMER` det samme.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Hva skriver programmet ut?
- nivå: lett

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

### oving-2: Tell kalde dager
- nivå: middels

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

---
tittel: Hva er en algoritme?
rekkefølge: 1
---
En algoritme er en presis oppskrift med trinn som løser et problem. Et program er en algoritme skrevet slik at en datamaskin kan utføre den. Mange metoder i matematikken er algoritmer.

## Regler
- **Løkke som summerer** (gjenta $n$ ganger og legg til tallet hver gang): $$S = 1 + 2 + 3 + \ldots + n$$
- **Valg med betingelse** (partall har rest 0 ved deling på 2): $$x \bmod 2 = 0 \;\Rightarrow\; x \text{ er et partall}$$
- **Gjentatt dobling** (start på 1 og doble $n$ ganger): $$1 \cdot \underbrace{2 \cdot 2 \cdot \ldots \cdot 2}_{n \text{ ganger}} = 2^n$$

## Nøkkelpunkter
- Byggeklossene er sekvens (trinn i rekkefølge), valg (`if`) og løkke (`for` og `while`).
- Skriv algoritmen med ord eller som et flytdiagram før du programmerer.
- Kjør algoritmen for hånd med små tall («vær datamaskinen»), og før en tabell over verdiene til variablene.
- Skriftlig addisjon, primtallsfaktorisering og å løse en ligning steg for steg er også algoritmer.
- I Python gir `x % 2` resten når `x` deles på 2.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Vær datamaskinen
- nivå: lett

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

### oving-2: Delelig med 3 eller 5
- nivå: middels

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

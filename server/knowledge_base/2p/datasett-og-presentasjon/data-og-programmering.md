---
tittel: Data og programmering
rekkefølge: 3
---
Med et kort Python-program kan du regne ut statistikk for store datasett. På eksamen skal du ofte lese et program og forklare hva det regner ut.

## Regler
- **Antall og sum i en liste**: `len(L)` gir antall tall, og `sum(L)` gir summen. Gjennomsnittet er $$\bar{x} = \frac{\text{sum}(L)}{\text{len}(L)}$$
- **Telle verdier som oppfyller et krav**: gå gjennom lista med en `for`-løkke og øk en teller med 1 når kravet er oppfylt.
- **Relativ frekvens** fra en telling: $$\frac{\text{teller}}{\text{len}(L)}$$

## Nøkkelpunkter
- Les programmet linje for linje og skriv hva hver variabel inneholder.
- Kommentarer etter `#` forklarer koden og blir ikke kjørt.
- I Python er `/` deling og `**` potens. `round(x, 1)` runder av til én desimal.
- Sjekk et program ved å regne ut svaret for hånd for en liten liste.

## Eksamensoppgaver
### eksamen-4: Hva regner programmet ut?
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 12
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Marius har laget programmet nedenfor. Når det kjøres, skrives `Resultat: 12.0` ut. Hva forteller verdien?

```python
L = [4, 7, 10, 15, 24]
n = len(L)
s = sum(L)
m = s / n
print("Resultat:", m)
```

##### Hint
Hva er `n` og `s` for denne lista? Hva får du når du deler summen på antallet?

##### Løsning
`n` er antall tall i lista, 5, og `s` er summen, 60. Programmet regner ut
$$\frac{60}{5} = 12$$
Verdien 12 er gjennomsnittet av tallene i lista.

## Øvingsoppgaver
### oving-4: Tell verdier over en grense
- nivå: vanskelig

#### a)
Lista `T = [12, 5, 8, 17, 3, 9, 14, 6, 11, 15]` viser hvor mange minutter ti elever brukte på skoleveien. Skriv et program som teller hvor mange elever som brukte mer enn 10 minutter, og regner ut den relative frekvensen. Hva skrives ut?

##### Hint
Start med `antall = 0`. Gå gjennom lista med `for t in T:` og bruk `if t > 10:`.

##### Løsning
```python
T = [12, 5, 8, 17, 3, 9, 14, 6, 11, 15]
antall = 0
for t in T:
    if t > 10:
        antall = antall + 1
print(antall, antall / len(T))
```
Programmet skriver ut `5 0.5`. Fem elever brukte mer enn 10 minutter, som er en relativ frekvens på 0,5, altså 50 %.

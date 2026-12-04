---
tittel: Simulering med programmering
rekkefølge: 3
---
Med et program kan vi gjennomføre tusenvis av tilfeldige forsøk på et øyeblikk. Den relative frekvensen fra simuleringen gir et anslag for sannsynligheten, som vi kan sammenligne med den teoretiske.

## Regler
- **Tilfeldig heltall i Python** (`random.randint(a, b)`): $$\text{et tilfeldig tall i } \{a, a + 1, \dots, b\}$$
- **Anslag fra simulering** ($n$ gjentakelser): $$P(A) \approx \frac{\text{antall ganger } A \text{ skjedde}}{n}$$
- **Forventet antall** ($n$ forsøk): $$\text{forventet antall} = n \cdot P(A)$$

## Nøkkelpunkter
- En simulering erstatter mange virkelige forsøk. Jo flere gjentakelser, desto sikrere anslag.
- `random.random()` gir et desimaltall mellom 0 og 1, så `random.random() < 0.3` blir sant i omtrent 30 % av tilfellene.
- Kjør programmet flere ganger. Svaret varierer litt hver gang, fordi forsøkene er tilfeldige.
- Sammenlign alltid simuleringen med den teoretiske sannsynligheten når den kan regnes ut.
- Husk `import random` øverst i programmet.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Les simuleringen
- nivå: middels

#### a)
Forklar hva programmet nedenfor regner ut, og omtrent hvilket tall det skriver ut.

```python
import random

treff = 0
for i in range(10000):
    a = random.randint(1, 6)
    b = random.randint(1, 6)
    if a == b:
        treff = treff + 1

print(treff / 10000)
```

##### Hint
Hva betyr det at `a == b`? Tenk på to terninger.

##### Løsning
Programmet kaster to terninger 10 000 ganger og teller hvor mange ganger de viser det samme. Til slutt skriver det ut den relative frekvensen av «like terninger».

Teoretisk er det 6 like par av 36 mulige:
$$P(\text{like}) = \frac{6}{36} = \frac{1}{6} \approx 0{,}17$$
Programmet skriver ut et tall nær 0,17, men litt forskjellig fra gang til gang.

### oving-6: Lag en simulering
- nivå: vanskelig

#### a)
Skriv et program som simulerer 10 000 kast med tre mynter og finner andelen kast med minst to kron. Hvilket svar bør programmet gi?

##### Hint
Bruk `random.randint(0, 1)` for én mynt, der 1 betyr kron. Legg sammen de tre myntene og sjekk om summen er minst 2.

##### Løsning
```python
import random

treff = 0
for i in range(10000):
    kron = random.randint(0, 1) + random.randint(0, 1) + random.randint(0, 1)
    if kron >= 2:
        treff = treff + 1

print(treff / 10000)
```
Teoretisk: Det er $2^3 = 8$ like sannsynlige utfall. Fire av dem har minst to kron (KKM, KMK, MKK, KKK).
$$P(\text{minst to kron}) = \frac{4}{8} = \frac{1}{2}$$
Programmet bør gi et tall nær 0,5.

---
tittel: Trekning uten tilbakelegging
rekkefølge: 3
---
Når vi trekker kuler, sokker eller personer uten å legge tilbake, endres sannsynlighetene for hvert trekk. Vi kan regne med brøker trekk for trekk eller telle med kombinasjoner.

## Regler
- **Trekk for trekk**: $$P(\text{to røde}) = \frac{r}{N} \cdot \frac{r - 1}{N - 1}$$
- **Med kombinasjoner** ($k$ av $m$ spesielle når $n$ trekkes fra $N$): $$P = \frac{\binom{m}{k} \cdot \binom{N - m}{n - k}}{\binom{N}{n}}$$
- **Minst to like**: $$P(\text{minst to like}) = 1 - P(\text{alle forskjellige})$$

## Nøkkelpunkter
- Trekk for trekk passer når det er få trekk. Kombinasjoner passer når det er mange, eller når rekkefølgen er likegyldig.
- «Samme farge» betyr summen over alle fargene.
- Ukjente antall: sett opp sannsynligheten som et uttrykk og prøv systematisk, gjerne med et program.
- Dette er grunnlaget for den [hypergeometriske fordelingen](kb:s1/sannsynlighetsfordelinger/hypergeometrisk-fordeling).

## Eksamensoppgaver
### eksamen-5: Sokker i en skuff
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING

#### a)
I en skuff ligger 5 røde, 4 blå og 3 grønne sokker. Du tar 2 sokker tilfeldig. Bestem sannsynligheten for at begge er røde.

##### Hint
Det er 12 sokker. Regn trekk for trekk.

##### Løsning
$$P = \frac{5}{12} \cdot \frac{4}{11} = \frac{20}{132} = \frac{5}{33}$$

#### b)
Du tar 3 sokker tilfeldig. Bestem sannsynligheten for at minst 2 av dem har samme farge.

##### Hint
Bruk komplementet: alle tre har forskjellig farge.

##### Løsning
$$P(\text{alle forskjellige}) = \frac{5 \cdot 4 \cdot 3}{\binom{12}{3}} = \frac{60}{220} = \frac{3}{11}$$
$$P(\text{minst to like}) = 1 - \frac{3}{11} = \frac{8}{11}$$

### eksamen-6: Hvor mange kuler er det i boksen?
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING

#### a)
En boks inneholder et ukjent antall røde og hvite kuler. Du trekker tre kuler uten tilbakelegging. Hva er det minste antallet kuler boksen kan inneholde, og hvor mange er da hvite og røde, dersom sannsynligheten for at alle tre er hvite skal ligge mellom 20 % og 21 %?

##### Hint
Med $h$ hvite og $N$ kuler i alt er $P = \frac{h}{N} \cdot \frac{h - 1}{N - 1} \cdot \frac{h - 2}{N - 2}$. Prøv systematisk med et program.

##### Løsning
```python
from math import comb

funnet = False
for N in range(3, 100):
    for h in range(3, N + 1):
        p = comb(h, 3) / comb(N, 3)
        if 0.20 < p < 0.21 and not funnet:
            print(N, h, p)
            funnet = True
```
Programmet gir $N = 18$ og $h = 11$:
$$\frac{11}{18} \cdot \frac{10}{17} \cdot \frac{9}{16} = \frac{990}{4896} \approx 0{,}202$$
Boksen må inneholde minst 18 kuler: 11 hvite og 7 røde.

## Øvingsoppgaver
### oving-5: Gruppe med gutter og jenter
- nivå: middels

#### a)
Fra 6 gutter og 4 jenter trekkes 3 personer tilfeldig. Bestem sannsynligheten for at nøyaktig 2 er gutter.

##### Hint
Velg 2 av 6 gutter og 1 av 4 jenter, og del på antall måter å velge 3 av 10.

##### Løsning
$$P = \frac{\binom{6}{2} \cdot \binom{4}{1}}{\binom{10}{3}} = \frac{15 \cdot 4}{120} = \frac{1}{2}$$

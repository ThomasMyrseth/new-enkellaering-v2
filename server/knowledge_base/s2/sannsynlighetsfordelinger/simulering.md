---
tittel: Simulering
rekkefølge: 3
---
Når en sannsynlighet eller forventningsverdi er tung å regne ut, kan vi simulere forsøket mange ganger med et program. Den relative frekvensen nærmer seg sannsynligheten når antall forsøk blir stort.

## Regler
- **Sannsynlighet fra simulering** ($N$ forsøk): $$P(A) \approx \frac{\text{antall ganger } A \text{ skjer}}{N}$$
- **Forventningsverdi fra simulering**: $$E(X) \approx \frac{x_1 + x_2 + \dots + x_N}{N}$$
- **Usikkerhet i en simulert sannsynlighet**: $$\mathrm{SD} \approx \sqrt{\frac{p(1 - p)}{N}}$$

## Nøkkelpunkter
- I Python gir `random.randint(1, 6)` et terningkast, og `random.gauss(mu, sigma)` et normalfordelt tall.
- Flere simuleringer gir sikrere svar. Med $N = 100\,000$ er usikkerheten i en sannsynlighet rundt 0,002.
- To kjøringer gir litt ulike svar. Oppgi svaret med passe få desimaler.
- Sjekk programmet mot et tilfelle du kan regne ut eksakt.
- Når eleven skal forklare et gitt simuleringsprogram, beskriv forsøket, hva som telles, og hva som skrives ut.

## Eksamensoppgaver
### eksamen-4: Like kast på rad
- eksamen: S2 høst 2025
- dato: 2025-11-17
- del: 2
- oppgave: 6
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/S2_2025_h%C3%B8st_L%C3%98SNING

#### a)
Jonas kaster en terning med fire sider (1, 2, 3 og 4) til han får det samme tallet to kast på rad. Kast nummer 1 og 2 er alltid nødvendige. Kast nummer 3 er nødvendig med sannsynlighet $\frac{3}{4}$, kast nummer 4 med sannsynlighet $\left(\frac{3}{4}\right)^2$, og så videre. Forklar at $$1 + 1 + \frac{3}{4} + \left(\frac{3}{4}\right)^2 + \dots$$ gir det forventede antallet kast, og bestem verdien.

##### Hint
Hvert kast bidrar med 1 til antallet når det er nødvendig, og med 0 ellers. Forventningen til hvert bidrag er sannsynligheten for at kastet er nødvendig.

##### Løsning
Antall kast er summen av bidragene fra kast 1, 2, 3, … Bidraget fra kast nummer $n$ er 1 hvis kastet er nødvendig og 0 ellers, så forventningen er sannsynligheten for at kastet er nødvendig. Forventet antall kast er derfor summen av disse sannsynlighetene. Fra og med det andre leddet er rekken geometrisk med $k = \frac{3}{4}$:
$$1 + \frac{1}{1 - \frac{3}{4}} = 1 + 4 = 5$$
Jonas må i gjennomsnitt kaste 5 ganger.

#### b)
Bruk simulering til å bestemme forventningsverdien til summen av tallene Jonas får i alle kastene han gjør.

##### Hint
Lag en løkke som kaster til to like på rad og summerer tallene. Gjenta mange ganger og ta gjennomsnittet.

##### Løsning
```python
import random

N = 100000
total = 0
for i in range(N):
    forrige = random.randint(1, 4)
    s = forrige
    while True:
        kast = random.randint(1, 4)
        s = s + kast
        if kast == forrige:
            break
        forrige = kast
    total = total + s
print(total/N)
```
Programmet gir svar nær 12,5. Det stemmer med at forventet antall kast er 5 og hvert kast i snitt gir $2{,}5$: $5 \cdot 2{,}5 = 12{,}5$.

## Øvingsoppgaver
### oving-2: Simuler summen av to terninger
- nivå: middels

#### a)
Lag et program som simulerer 100 000 kast med to terninger og anslår sannsynligheten for at summen blir 10 eller mer. Sammenlign med den eksakte sannsynligheten.

##### Hint
Tell hvor mange ganger summen er minst 10, og del på antall kast. Eksakt: tell gunstige utfall av 36.

##### Løsning
```python
import random

N = 100000
treff = 0
for i in range(N):
    summen = random.randint(1, 6) + random.randint(1, 6)
    if summen >= 10:
        treff = treff + 1
print(treff/N)
```
Programmet gir et svar nær 0,167. Eksakt: summene 10, 11 og 12 kommer på $3 + 2 + 1 = 6$ måter, så
$$P = \frac{6}{36} = \frac{1}{6} \approx 0{,}167$$

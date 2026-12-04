---
tittel: Stokastiske variabler og simulering
rekkefølge: 1
---
En stokastisk variabel $X$ er et tall som bestemmes av utfallet i et tilfeldig forsøk, for eksempel antall seksere eller antall riktige svar. Med simulering lar vi datamaskinen gjenta forsøket mange ganger og bruker den relative frekvensen som et estimat for sannsynligheten.

## Regler
- **Sannsynlighetsfordeling**: $$\sum_{k} P(X = k) = 1$$
- **Relativ frekvens som estimat** ($N$ gjentak): $$P(A) \approx \frac{\text{antall ganger } A \text{ inntraff}}{N}$$
- **Store talls lov**: $$\frac{\text{antall ganger } A \text{ inntraff}}{N} \to P(A) \quad\text{når } N \to \infty$$

## Nøkkelpunkter
- Skriv opp hvilke verdier $X$ kan ha, og kontroller at sannsynlighetene summerer til 1.
- En simulering gir bare et estimat. Bruk mange gjentak (10 000 eller flere), og kjør gjerne programmet flere ganger for å se hvor mye svaret varierer.
- Bruk `random.randint(1, 6)` for en terning og `random.random() < p` for en hendelse med sannsynlighet $p$.
- Simulering er nyttig når forsøket har mange steg eller regler som er vanskelige å regne på. Sammenlign med eksakt utregning når det går.

## Eksamensoppgaver
### eksamen-1: Glemt kode på en lås
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 1
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Mari har glemt koden til sykkellåsen. Koden har fire sifre, og hun husker at sifrene 0 og 9 ikke er med. Sifre kan gjentas. Hun prøver en tilfeldig kode. Bestem sannsynligheten for at låsen går opp på første forsøk.

##### Hint
Hvor mange mulige sifre er det på hver plass? Dette er et ordnet utvalg med tilbakelegging.

##### Løsning
Det er 8 mulige sifre på hver av de fire plassene:
$$P = \frac{1}{8^4} = \frac{1}{4096} \approx 0{,}00024$$

#### b)
Bruk simulering til å bestemme sannsynligheten.

##### Hint
Trekk en tilfeldig riktig kode og en tilfeldig gjettet kode mange ganger, og tell hvor ofte de er like.

##### Løsning
```python
import random

sifre = [1, 2, 3, 4, 5, 6, 7, 8]
N = 1000000
treff = 0
for i in range(N):
    kode = [random.choice(sifre) for j in range(4)]
    gjett = [random.choice(sifre) for j in range(4)]
    if kode == gjett:
        treff = treff + 1
print(treff / N)
```
Programmet gir et svar nær 0,0002, i samsvar med $\frac{1}{4096} \approx 0{,}00024$. Fordi sannsynligheten er så liten, trengs svært mange gjentak.

### eksamen-2: Terningspill mellom to spillere
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Jonas og Ali spiller et spill med flere runder. I hver runde kaster Jonas én terning med åtte sider (1–8), og Ali kaster to vanlige terninger og bruker den som viser høyest. Jonas får poeng hvis han får høyere enn Ali, ellers får Ali poeng. Bestem sannsynligheten for at Jonas får poeng i en runde.

##### Hint
For hvert mulig kast $j$ hos Jonas: Ali sitt høyeste kast er mindre enn $j$ når begge terningene hans viser mindre enn $j$.

##### Løsning
Når Jonas får $j$, er sannsynligheten for at begge terningene til Ali viser mindre enn $j$ lik $\left(\frac{j - 1}{6}\right)^2$ for $j \leq 7$, og 1 for $j = 8$.
$$P = \frac{1}{8}\left(\frac{0 + 1 + 4 + 9 + 16 + 25}{36} + 1 + 1\right) = \frac{1}{8} \cdot \frac{127}{36} = \frac{127}{288} \approx 0{,}441$$

#### b)
Bruk simulering til å bestemme sannsynligheten for at Jonas når 50 poeng før Ali.

##### Hint
Simuler ett spill med en `while`-løkke som går til én av dem har 50 poeng. Gjenta mange ganger.

##### Løsning
```python
import random

def runde():
    jonas = random.randint(1, 8)
    ali = max(random.randint(1, 6), random.randint(1, 6))
    return jonas > ali

N = 10000
jonas_vant = 0
for i in range(N):
    j = 0
    a = 0
    while j < 50 and a < 50:
        if runde():
            j = j + 1
        else:
            a = a + 1
    if j == 50:
        jonas_vant = jonas_vant + 1
print(jonas_vant / N)
```
Programmet gir omtrent 0,12. Selv om Jonas vinner 44 % av rundene, vinner han et langt spill bare omtrent hver åttende gang.

## Øvingsoppgaver
### oving-1: Antall kron på to myntkast
- nivå: lett

#### a)
$X$ er antall kron når du kaster en mynt to ganger. Finn sannsynlighetsfordelingen til $X$.

##### Hint
De fire like sannsynlige utfallene er KK, KM, MK og MM.

##### Løsning
$$P(X = 0) = \frac{1}{4}, \qquad P(X = 1) = \frac{2}{4} = \frac{1}{2}, \qquad P(X = 2) = \frac{1}{4}$$
Summen er 1, som den skal være.

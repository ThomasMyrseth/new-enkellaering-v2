---
tittel: Utforske matematikk med programmering
rekkefølge: 2
---
Et program kan sjekke tusenvis av tilfeller på et øyeblikk: mange terningkast, mange tall eller mange år med rente. Slik kan vi finne mønstre og gjøre gode anslag, som vi så kan forklare med algebra eller sannsynlighetsregning.

## Regler
- **Ett terningkast** (`random.randint(1, 6)`), hvert utfall har sannsynlighet: $$P = \frac{1}{6}$$
- **Relativ frekvens** (utfallet kom $k$ ganger i $n$ forsøk): $$\frac{k}{n} \approx P$$
- **Sum av tallene fra 1 til $n$** (kan sjekkes med en `for`-løkke): $$1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2}$$
- **Vekst år for år** (`kapital = kapital * 1.045` i en løkke): $$K_n = K_0 \cdot 1{,}045^n$$

## Nøkkelpunkter
- Et program kan finne et mønster, men det beviser ikke at mønsteret gjelder for alle tall. Beviset gjør du med algebra.
- Simuleringer gir litt ulikt svar hver gang. Mange gjentakelser gir mer stabile svar (store talls lov).
- Skriv ut verdier underveis med `print` for å se hva programmet gjør.
- `while` passer når du ikke vet hvor mange runder som trengs, for eksempel «til beløpet er over 30 000».

## Eksamensoppgaver
### eksamen-3: Simuler kast med to terninger
- eksamen: 10. trinn vår 2023
- dato: 2023-05-22
- del: 2
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v23_del2.pdf
- side: 7
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_utrinn_V%C3%A5r_23

#### a)
Petter undersøker hvor ofte summen av to terninger blir 7. Han skriver dette programmet:

```python
import random

antall_kast = int(input("Antall kast: "))
sjuere = 0

for i in range(antall_kast):
    summen = random.randint(1, 6) + random.randint(1, 6)
    if summen == 7:
        sjuere = sjuere + 1

print(sjuere / antall_kast)
```

Forklar hva som skjer når programmet kjøres.

##### Hint
Gå gjennom linjene én for én. Hva teller variabelen `sjuere`?

##### Løsning
Brukeren skriver inn hvor mange kast programmet skal gjøre. For hvert kast trekker programmet to tilfeldige tall fra 1 til 6 og legger dem sammen. Hvis summen er 7, øker telleren `sjuere` med 1. Til slutt skriver programmet ut den relative frekvensen av summen 7, altså andelen av kastene som ga 7.

#### b)
Hva er den teoretiske sannsynligheten for å få summen 7?

##### Hint
Det er 36 mulige utfall med to terninger. Tell parene med sum 7.

##### Løsning
Parene (1, 6), (2, 5), (3, 4), (4, 3), (5, 2) og (6, 1) gir sum 7.
$$P(\text{sum } 7) = \frac{6}{36} = \frac{1}{6} \approx 0{,}167$$

#### c)
Hvilken verdi for `antall_kast` vil du anbefale Petter å velge hvis han vil sjekke at programmet gir et svar nær den teoretiske sannsynligheten? Begrunn svaret.

##### Hint
Tenk på store talls lov.

##### Løsning
Petter bør velge et stort tall, for eksempel 10 000 eller 100 000. Med få kast, for eksempel 12, kan andelen sjuere variere mye fra gang til gang. Med mange kast kommer den relative frekvensen nær $\frac{1}{6} \approx 0{,}167$ ifølge store talls lov. Programmet er raskt, så mange kast koster nesten ingenting.

## Øvingsoppgaver
### oving-3: Finn mønsteret med et program
- nivå: middels

#### a)
Hva skriver programmet ut?

```python
for n in range(1, 8):
    print(n, n**2 - (n - 1)**2)
```

##### Hint
Regn ut $n^2 - (n - 1)^2$ for $n = 1, 2, 3$ og se etter et mønster.

##### Løsning
Programmet skriver ut parene 1 1, 2 3, 3 5, 4 7, 5 9, 6 11 og 7 13. Det andre tallet er oddetallene i rekkefølge.

#### b)
Forklar mønsteret algebraisk.

##### Hint
Bruk andre kvadratsetning på $(n - 1)^2$.

##### Løsning
$$n^2 - (n - 1)^2 = n^2 - (n^2 - 2n + 1) = 2n - 1$$
$2n - 1$ er oddetall nummer $n$. Programmet viste mønsteret, og algebraen beviser at det gjelder for alle $n$.

### oving-4: Når passerer sparingen 30 000 kroner?
- nivå: vanskelig

#### a)
Du setter inn 20 000 kroner med 4,5 % rente per år. Skriv et program som finner hvor mange hele år det tar før beløpet er mer enn 30 000 kroner, og finn svaret.

##### Hint
Bruk en `while`-løkke som går så lenge beløpet er 30 000 eller mindre. Gang med 1.045 og tell årene.

##### Løsning
```python
kapital = 20000
år = 0

while kapital <= 30000:
    kapital = kapital * 1.045
    år = år + 1

print(år, round(kapital))
```
Programmet skriver ut at det tar 10 år. Kontroll:
$$20\,000 \cdot 1{,}045^9 \approx 29\,722, \qquad 20\,000 \cdot 1{,}045^{10} \approx 31\,059$$

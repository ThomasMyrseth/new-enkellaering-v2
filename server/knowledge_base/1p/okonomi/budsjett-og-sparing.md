---
tittel: Budsjett og sparing
rekkefølge: 2
---
Et budsjett er en plan for inntekter og utgifter. Sparing med rente gir eksponentiell vekst, og med regneark eller programmering kan du se hvor lang tid det tar å nå et sparemål.

## Regler
- **Budsjett**: $$\text{overskudd} = \text{inntekter} - \text{utgifter}$$
- **Sparing med rente** ($p$ % per år i $n$ år): $$K_n = K_0 \cdot \left(1 + \frac{p}{100}\right)^n$$
- **Fast sparebeløp $S$ ved starten av hvert år**: $$K_{\text{ny}} = \left(K_{\text{gammel}} + S\right) \cdot \left(1 + \frac{p}{100}\right)$$

## Nøkkelpunkter
- Et budsjett er en plan, og et regnskap viser hva som faktisk skjedde. Sammenlign dem for å se hvor planen ikke holdt.
- Bruk regneark med cellereferanser og formler, så oppdateres alt når du endrer ett tall.
- Programmering: en `while`-løkke kan regne ut hvor mange år det tar å nå et sparemål. Les koden linje for linje og si hva hver variabel betyr.
- «Gjør nødvendige antakelser»: skriv antakelsene tydelig, for eksempel priser og antall dager. Svaret er godt så lenge antakelsene er rimelige og utregningen stemmer.

## Eksamensoppgaver
### eksamen-3: Tolk et spareprogram
- eksamen: 1P vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 7
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1P_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Lea har 50 000 kroner på en sparekonto. Hun har laget programmet nedenfor.

```python
konto = 50000
sparebelop = 12000
vekstfaktor = 1.04
ar = 0

while konto < 200000:
    konto = konto + sparebelop
    konto = konto * vekstfaktor
    ar = ar + 1

print(ar)
print(konto)
```

Hva forteller programmet om spareplanen til Lea?

##### Hint
Se på hva som skjer med `konto` i hver runde av løkka, og når løkka stopper.

##### Løsning
Lea setter inn 12 000 kroner hvert år, og deretter får hele beløpet 4 % rente. Løkka går så lenge kontoen har mindre enn 200 000 kroner, og `ar` teller antall år.

#### b)
Hva forteller verdiene som skrives ut?

##### Hint
Hva er verdien av `ar` og `konto` når løkka stopper?

##### Løsning
Programmet skriver ut hvor mange år det tar før kontoen har minst 200 000 kroner, og hvor mye som står på kontoen da. Kjører du programmet, får du 9 år og omtrent 203 239 kroner.

### eksamen-4: Lag frokosten selv
- eksamen: 1P vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 7
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V25_LK20.pdf
- side: 25
- løsningsforslag: https://matematikk.net/side/1P_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Tobias kjøper kaffe og et rundstykke med ost på en kafé på vei til jobb hver arbeidsdag. Det koster 89 kroner. Han vurderer heller å lage frokosten hjemme og ta den med.

Gjør nødvendige antakelser og finn ut hvor mye Tobias kan spare i løpet av en måned.

##### Hint
Anta hvor mange arbeidsdager det er i en måned, og hva kaffe, rundstykke og pålegg koster per dag når han lager det selv.

##### Løsning
Antakelser: 21 arbeidsdager i måneden. Hjemmelaget: kaffe 5 kroner per kopp, rundstykke 8 kroner og ost og smør 7 kroner, altså 20 kroner per dag.
$$(89 - 20) \cdot 21 = 69 \cdot 21 = 1449$$
Med disse antakelsene sparer Tobias omtrent 1450 kroner i måneden. Andre rimelige antakelser gir et litt annet svar.

## Øvingsoppgaver
### oving-3: Månedsbudsjett
- nivå: middels

#### a)
Eline har en nettoinntekt på 24 500 kroner i måneden. Hun budsjetterer med husleie 9800 kr, mat 4200 kr, transport 900 kr, mobil 399 kr, sparing 2000 kr og andre utgifter 3500 kr. Hvor stort overskudd har hun?

##### Hint
Legg sammen alle utgiftene og trekk summen fra inntekten.

##### Løsning
$$9800 + 4200 + 900 + 399 + 2000 + 3500 = 20\,799$$
$$24\,500 - 20\,799 = 3701$$
Eline har et overskudd på 3701 kroner.

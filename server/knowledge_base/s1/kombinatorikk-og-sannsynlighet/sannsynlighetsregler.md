---
tittel: Sannsynlighetsregler
rekkefølge: 1
---
Når alle utfall er like sannsynlige, er sannsynligheten antall gunstige delt på antall mulige. Regnereglene lar oss kombinere hendelser.

## Regler
- **Uniform modell**: $$P(A) = \frac{\text{antall gunstige utfall}}{\text{antall mulige utfall}}$$
- **Komplementsetningen**: $$P(\overline{A}) = 1 - P(A)$$
- **Addisjonssetningen**: $$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$
- **Produktsetningen** ($A$ og $B$ uavhengige): $$P(A \cap B) = P(A) \cdot P(B)$$
- **Betinget sannsynlighet og Bayes' setning**: $$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{P(B \mid A) \cdot P(A)}{P(B)}$$

## Nøkkelpunkter
- «Minst én» løses nesten alltid lettest med komplementet: $1 - P(\text{ingen})$.
- Venndiagram eller krysstabell gir oversikt når to egenskaper overlapper.
- Ved medisinske tester: lag et valgtre eller en tabell med for eksempel 10 000 personer. Det gjør Bayes' setning konkret.
- Skriv opp hvilken hendelse du regner ut, med symboler. Det er en del av argumentasjonen.

## Eksamensoppgaver
### eksamen-1: Verken det ene eller det andre
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 7b
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
I en klasse med 25 elever har 9 valgt fransk og 12 valgt fysikk. 4 elever har valgt begge. Bestem sannsynligheten for at en tilfeldig valgt elev verken har valgt fransk eller fysikk.

##### Hint
Finn hvor mange som har valgt minst ett av fagene med addisjonssetningen.

##### Løsning
Minst ett av fagene: $9 + 12 - 4 = 17$. Verken fransk eller fysikk: $25 - 17 = 8$.
$$P = \frac{8}{25} = 0{,}32$$

### eksamen-2: Positiv test, er personen syk?
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 7
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
En hurtigtest for en sykdom har disse egenskapene:
- Er personen syk, viser testen det med sannsynlighet 0,95.
- Er personen frisk, viser testen det med sannsynlighet 0,97.

2 % av befolkningen er syke. En tilfeldig person tester positivt. Bestem sannsynligheten for at personen faktisk er syk.

##### Hint
Finn først $P(\text{positiv}) = P(\text{syk og positiv}) + P(\text{frisk og positiv})$.

##### Løsning
$$P(\text{positiv}) = 0{,}02 \cdot 0{,}95 + 0{,}98 \cdot 0{,}03 = 0{,}019 + 0{,}0294 = 0{,}0484$$
$$P(\text{syk} \mid \text{positiv}) = \frac{0{,}019}{0{,}0484} \approx 0{,}39$$
Bare omtrent 39 % av dem som tester positivt, er syke, fordi sykdommen er sjelden.

## Øvingsoppgaver
### oving-1: Terningkast
- nivå: lett

#### a)
Du kaster én terning. Hva er sannsynligheten for minst 5 øyne?

##### Hint
Hvilke utfall er gunstige?

##### Løsning
Gunstige utfall er 5 og 6:
$$P = \frac{2}{6} = \frac{1}{3}$$

### oving-2: Sum av to terninger
- nivå: middels

#### a)
Du kaster to terninger. Hva er sannsynligheten for at summen blir 8?

##### Hint
Det er $6 \cdot 6 = 36$ like sannsynlige utfall. Tell parene med sum 8.

##### Løsning
Parene er $(2,6)$, $(3,5)$, $(4,4)$, $(5,3)$ og $(6,2)$:
$$P = \frac{5}{36}$$

### oving-3: Minst én sekser
- nivå: vanskelig

#### a)
Du kaster en terning fire ganger. Hva er sannsynligheten for minst én sekser? Er det over eller under 50 %?

##### Hint
Bruk komplementet: ingen seksere på fire kast.

##### Løsning
$$P = 1 - \left(\frac{5}{6}\right)^4 = 1 - \frac{625}{1296} = \frac{671}{1296} \approx 0{,}518$$
Sannsynligheten er litt over 50 %.

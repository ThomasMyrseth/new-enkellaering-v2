---
tittel: Hypergeometrisk fordeling
rekkefølge: 3
---
Den hypergeometriske fordelingen beskriver trekning uten tilbakelegging fra en endelig populasjon med to typer elementer. Den brukes når populasjonen er så liten at sannsynligheten endrer seg merkbart for hvert trekk.

## Regler
- **Hypergeometrisk sannsynlighet** ($N$ i alt, $m$ av typen vi teller, $n$ trekkes): $$P(X = k) = \frac{\binom{m}{k} \cdot \binom{N - m}{n - k}}{\binom{N}{n}}$$
- **Minst $k$**: $$P(X \geq k) = \sum_{i = k}^{n} P(X = i)$$
- **Tilnærming med binomisk** ($N$ mye større enn $n$): $$p \approx \frac{m}{N}$$

## Nøkkelpunkter
- Velg hypergeometrisk når du trekker uten tilbakelegging fra en liten gruppe: søkere, elever i en klasse, lodd i en hatt.
- Velg binomisk når populasjonen er stor (velgere i hele landet) eller når det trekkes med tilbakelegging.
- I GeoGebra legger du inn populasjonsstørrelsen $N$, antall av typen $m$ og utvalgsstørrelsen $n$.
- Begrunn alltid valget av fordeling med ord fra oppgaveteksten.

## Eksamensoppgaver
### eksamen-6: Søkere til sommerjobb
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
En butikk har fått 60 søknader på sommerjobber. 12 av søkerne er under 18 år. Butikken trekker tilfeldig 8 søkere til intervju. Bestem sannsynligheten for at minst 6 av dem er 18 år eller eldre.

##### Hint
$N = 60$, og $m = 48$ søkere er 18 år eller eldre. $n = 8$ trekkes uten tilbakelegging.

##### Løsning
$$P(X \geq 6) = \sum_{k = 6}^{8} \frac{\binom{48}{k} \cdot \binom{12}{8 - k}}{\binom{60}{8}} \approx 0{,}809$$

#### b)
Hvor mange søkere må butikken minst trekke ut for å være 90 % sikker på at minst 8 av dem er 18 år eller eldre?

##### Hint
Øk antallet $n$ som trekkes, og regn ut $P(X \geq 8)$ for hvert.

##### Løsning
Med $n = 11$ er $P(X \geq 8) \approx 0{,}860$. Med $n = 12$ er $P(X \geq 8) \approx 0{,}949$. Butikken må trekke ut minst 12 søkere.

### eksamen-7: Binomisk eller hypergeometrisk?
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Ved et valg fikk parti A 25 % av stemmene i hele landet. Vi velger tilfeldig 8 personer som stemte. Bestem sannsynligheten for at minst 3 av dem stemte på parti A.

##### Hint
Populasjonen er svært stor, så sannsynligheten endrer seg nesten ikke fra trekk til trekk.

##### Løsning
Binomisk med $n = 8$ og $p = 0{,}25$:
$$P(X \geq 3) \approx 0{,}321$$

#### b)
I en liten valgkrets stemte 180 personer, og 54 av dem stemte på parti A. Vi velger tilfeldig 8 av dem. Bestem sannsynligheten for at minst 3 stemte på parti A, og begrunn valget av metode.

##### Hint
Her er populasjonen liten, og vi trekker uten tilbakelegging.

##### Løsning
Vi trekker uten tilbakelegging fra bare 180 personer, så vi bruker hypergeometrisk fordeling med $N = 180$, $m = 54$ og $n = 8$:
$$P(X \geq 3) = \sum_{k = 3}^{8} \frac{\binom{54}{k} \cdot \binom{126}{8 - k}}{\binom{180}{8}} \approx 0{,}449$$

## Øvingsoppgaver
### oving-4: Lodd med gevinst
- nivå: middels

#### a)
I en hatt ligger 20 lodd, og 5 av dem gir gevinst. Du trekker 4 lodd. Bestem sannsynligheten for minst én gevinst.

##### Hint
Bruk komplementet: ingen av de 4 loddene gir gevinst.

##### Løsning
$$P(\text{ingen}) = \frac{\binom{15}{4}}{\binom{20}{4}} = \frac{1365}{4845} = \frac{91}{323}$$
$$P(\text{minst én}) = 1 - \frac{91}{323} = \frac{232}{323} \approx 0{,}718$$

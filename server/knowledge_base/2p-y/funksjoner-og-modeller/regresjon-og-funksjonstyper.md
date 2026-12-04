---
tittel: Regresjon og funksjonstyper
rekkefølge: 2
---
Regresjon gir en funksjon som passer best mulig til en tabell med data. Du velger funksjonstype ut fra hvordan dataene vokser, og bruker et digitalt verktøy til å finne konstantene.

## Regler
- **Lineær funksjon** (lik økning per enhet, RegLin): $$f(x) = ax + b$$
- **Eksponentiell funksjon** (lik prosentvis økning, RegEksp): $$f(x) = a \cdot b^x$$
- **Potensfunksjon** (RegPot): $$f(x) = a \cdot x^b$$
- **Omvendt proporsjonalitet** er en potensfunksjon med $b = -1$: $$f(x) = a \cdot x^{-1} = \frac{a}{x}$$

## Nøkkelpunkter
- Like differanser mellom $y$-verdiene tyder på lineær vekst. Like forhold tyder på eksponentiell vekst.
- En potensfunksjon med $0 < b < 1$ vokser stadig langsommere, men uten tak.
- Skriv funksjonen med de avrundede tallene du bruker videre, og nevn verktøyet, for eksempel «RegPot i GeoGebra».
- Vurder modellen: passer den godt til punktene, og gir den rimelige svar utenfor tabellen?

## Eksamensoppgaver
### eksamen-2: Porsjoner frukt og grønt
- eksamen: 2P-Y vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 7
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v23-LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/2PY_2023_v%C3%A5r_L%C3%98SNING_LK20

#### a)
En skole registrerer hvor mange porsjoner frukt og grønt elevene har spist til sammen.

| Uke | 1 | 4 | 9 | 16 | 25 |
|---|---|---|---|---|---|
| Porsjoner | 1010 | 1990 | 3020 | 3980 | 5010 |

Bestem en modell på formen $P(x) = a \cdot x^b$.

##### Hint
Legg punktene inn i regnearket i GeoGebra og bruk RegPot.

##### Løsning
RegPot gir
$$P(x) \approx 1007 \cdot x^{0{,}497}$$
Det er nesten $1000 \cdot x^{0{,}5} = 1000\sqrt{x}$.

#### b)
Bestem stigningstallet til linjen gjennom $(1, P(1))$ og $(16, P(16))$. Gi en praktisk tolkning.

##### Hint
Regn ut $P(1)$ og $P(16)$ med modellen.

##### Løsning
$P(1) \approx 1007$ og $P(16) \approx 3995$.
$$a = \frac{3995 - 1007}{16 - 1} \approx 199$$
Fra uke 1 til uke 16 økte antall registrerte porsjoner med omtrent 200 per uke i gjennomsnitt.

#### c)
Bestem stigningstallet til tangenten i punktet $(4, P(4))$. Gi en praktisk tolkning.

##### Hint
Bruk verktøyet «Tangent» i GeoGebra, eller regn ut $P'(4)$ med CAS.

##### Løsning
Tangenten i $(4, P(4))$ har stigningstall omtrent 250. I uke 4 økte antall registrerte porsjoner med omtrent 250 per uke.

## Øvingsoppgaver
### oving-2: Lineær eller eksponentiell?
- nivå: middels

#### a)
Tabellen viser antall brukere av en app.

| År | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Brukere | 1200 | 1320 | 1452 | 1597 | 1757 |

Avgjør om en lineær eller en eksponentiell modell passer best. Lag modellen, og bruk den til å anslå antall brukere etter 10 år.

##### Hint
Regn ut differansene og forholdene mellom påfølgende år.

##### Løsning
Differansene er 120, 132, 145 og 160, som ikke er like. Forholdene er $\frac{1320}{1200} = 1{,}10$, $\frac{1452}{1320} = 1{,}10$ og så videre, som er like. En eksponentiell modell passer best:
$$B(x) = 1200 \cdot 1{,}1^x$$
$$B(10) = 1200 \cdot 1{,}1^{10} \approx 3112$$
Modellen gir omtrent 3100 brukere etter 10 år, hvis veksten fortsetter likt.

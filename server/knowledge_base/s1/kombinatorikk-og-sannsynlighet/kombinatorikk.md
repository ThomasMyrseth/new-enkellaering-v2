---
tittel: Ordnede og uordnede utvalg
rekkefølge: 2
---
Kombinatorikk er systematisk telling. Det avgjørende spørsmålet er om rekkefølgen betyr noe (ordnet utvalg) og om samme element kan velges flere ganger (med tilbakelegging).

## Regler
- **Multiplikasjonsprinsippet**: $$\text{antall måter} = n_1 \cdot n_2 \cdot \ldots \cdot n_k$$
- **Ordnet med tilbakelegging**: $$n^k$$
- **Ordnet uten tilbakelegging**: $$n \cdot (n - 1) \cdots (n - k + 1) = \frac{n!}{(n - k)!}$$
- **Uordnet uten tilbakelegging (kombinasjoner)**: $$\binom{n}{k} = \frac{n!}{k! \cdot (n - k)!}$$

## Nøkkelpunkter
- Spør: «Blir det et annet utfall om jeg bytter rekkefølge?» Ja gir ordnet, nei gir uordnet.
- Grupper, lag og komiteer er uordnede. Koder, passord og plasseringer er ordnede.
- $\binom{n}{k} = \binom{n}{n - k}$: å velge 2 til ett rom er det samme som å velge 4 til det andre.
- Når grupper er like store og ikke har navn, må du dele på antall måter å ordne gruppene på.

## Eksamensoppgaver
### eksamen-3: Arbeidsgruppe trukket fra en hatt
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Fra en klasse på 12 elever trekkes 5 tilfeldig til en arbeidsgruppe. På hvor mange måter kan gruppen settes sammen?

##### Hint
Rekkefølgen betyr ikke noe.

##### Løsning
$$\binom{12}{5} = 792$$

#### b)
8 av elevene er jenter og 4 er gutter. Bestem sannsynligheten for at minst to gutter kommer med i gruppen.

##### Hint
Bruk komplementet: ingen gutter eller nøyaktig én gutt.

##### Løsning
$$P(\text{0 gutter}) = \frac{\binom{8}{5}}{792} = \frac{56}{792}, \qquad P(\text{1 gutt}) = \frac{\binom{4}{1}\binom{8}{4}}{792} = \frac{280}{792}$$
$$P(\text{minst 2 gutter}) = 1 - \frac{336}{792} = \frac{19}{33} \approx 0{,}576$$

#### c)
Ida og Sara er to av jentene. Bestem sannsynligheten for at nøyaktig én av dem kommer med.

##### Hint
Velg hvem av de to som kommer med, og fyll de fire andre plassene med elever som ikke er Ida eller Sara.

##### Løsning
$$P = \frac{2 \cdot \binom{10}{4}}{792} = \frac{420}{792} = \frac{35}{66} \approx 0{,}530$$

### eksamen-4: Fordeling på soverom
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 8
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Seks venner skal sove i en hytte med ett rom for to og ett rom for fire. Det spiller ingen rolle hvem som får hvilken seng i rommet. På hvor mange måter kan de fordele seg?

##### Hint
Når du har valgt hvem som skal på tomannsrommet, er resten bestemt.

##### Løsning
$$\binom{6}{2} = 15$$

#### b)
Anna får velge rom først, og de fem andre trekker lodd om de resterende plassene. Anna vil helst ikke dele rom med Eva. Hvilket rom bør hun velge, og hva er da sannsynligheten for at hun likevel må dele rom med Eva?

##### Hint
Regn ut sannsynligheten for at Eva havner på samme rom som Anna for hvert av valgene.

##### Løsning
Velger Anna tomannsrommet, er det én ledig plass der av fem: $P = \frac{1}{5}$. Velger hun firemannsrommet, er det tre ledige plasser der av fem: $P = \frac{3}{5}$. Hun bør velge tomannsrommet, og da er sannsynligheten $\frac{1}{5} = 0{,}2$.

#### c)
Senere flytter de til en hytte med tre rom for to personer hver. Vi bryr oss bare om hvem som sover sammen med hvem. På hvor mange måter kan de dele seg i tre par?

##### Hint
Velg partneren til én bestemt person først, så partneren til en av de gjenværende.

##### Løsning
Den første personen kan få 5 ulike partnere. Blant de fire som er igjen, kan én bestemt person få 3 ulike partnere. De siste to blir et par.
$$5 \cdot 3 \cdot 1 = 15$$

## Øvingsoppgaver
### oving-4: Pallplasser og lag
- nivå: middels

#### a)
Åtte løpere stiller til start. På hvor mange måter kan gull, sølv og bronse fordeles? Hvor mange ulike tremannslag kan velges blant de åtte?

##### Hint
Medaljene er et ordnet utvalg. Et lag er et uordnet utvalg.

##### Løsning
$$8 \cdot 7 \cdot 6 = 336, \qquad \binom{8}{3} = 56$$
Hvert lag kan stå på pallen i $3! = 6$ rekkefølger, og $56 \cdot 6 = 336$.

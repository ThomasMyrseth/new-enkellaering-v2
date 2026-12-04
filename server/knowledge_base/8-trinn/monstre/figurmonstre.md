---
tittel: Geometriske mønstre
rekkefølge: 2
---
I et figurmønster vokser figurene etter en regel. Ved å telle hvordan figurene vokser, kan eleven finne et uttrykk for antallet i figur nummer $n$.

## Regler
- **Kvadrater på rekke med fyrstikker** (første kvadrat bruker 4, hvert nytt bruker 3): $$F(n) = 3n + 1$$
- **Rektangler med $n$ rader og $n + 1$ kolonner**: $$P(n) = n(n + 1) = n^2 + n$$
- **Ulike blikk gir like uttrykk**: $$4 + 3(n - 1) = 3n + 1$$

## Nøkkelpunkter
- Lag en tabell med figurnummer og antall før du lager formelen.
- Ulike måter å se figuren på gir ulike, men like gode, uttrykk. La elevene forklare sitt blikk og vise at uttrykkene er like.
- Sjekk formelen på figur 1, 2 og 3.
- Bruk formelen baklengs: hvilken figur bruker 64 fyrstikker? $3n + 1 = 64$ gir $n = 21$.
- Se figuren [Figurmønster med fyrstikker](kb:8-trinn/monstre/figur/figurmonster) for hvordan antallet vokser.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-4: Fyrstikkvadrater
- nivå: lett

#### a)
Figur 1 er ett kvadrat laget av 4 fyrstikker. Figur 2 er to kvadrater på rekke (7 fyrstikker), og figur 3 er tre kvadrater på rekke (10 fyrstikker). Hvor mange fyrstikker trengs i figur 4 og figur 5?

##### Hint
Hvor mange nye fyrstikker trengs for hvert nytt kvadrat?

##### Løsning
Hvert nytt kvadrat trenger 3 nye fyrstikker. Figur 4 trenger $10 + 3 = 13$, og figur 5 trenger $13 + 3 = 16$.

### oving-5: Ramme rundt et kvadrat
- nivå: middels

#### a)
Figur $n$ består av et kvadrat med $n \cdot n$ hvite fliser og en ramme av grå fliser rundt. Hvor mange grå fliser er det i figur 1, 2 og 3?

##### Hint
Hele figuren er et kvadrat med side $n + 2$. Trekk fra de hvite flisene.

##### Løsning
Figur 1: $3^2 - 1^2 = 8$. Figur 2: $4^2 - 2^2 = 12$. Figur 3: $5^2 - 3^2 = 16$.

#### b)
Finn et uttrykk for antall grå fliser i figur $n$, og bruk det til å finne antallet i figur 10.

##### Hint
Antallet øker med 4 for hver figur. Du kan også se rammen som fire sider med $n$ fliser og fire hjørner.

##### Løsning
Fire sider med $n$ fliser og fire hjørner gir
$$G(n) = 4n + 4$$
Figur 10: $G(10) = 4 \cdot 10 + 4 = 44$ grå fliser.

### oving-6: Prikker i rektangler
- nivå: vanskelig

#### a)
Figur $n$ er et rektangel av prikker med $n$ rader og $n + 1$ kolonner. Hvor mange prikker har figur 1, 2, 3, 4 og 15?

##### Hint
Antall prikker er rader ganger kolonner.

##### Løsning
$P(n) = n(n + 1)$ gir $2, 6, 12, 20$ for figur 1 til 4, og
$$P(15) = 15 \cdot 16 = 240$$

#### b)
Hvilken figur har 132 prikker?

##### Hint
Finn to tall som ligger etter hverandre og har produkt 132.

##### Løsning
$11 \cdot 12 = 132$, så $n(n + 1) = 132$ gir $n = 11$. Figur 11 har 132 prikker.

#### c)
Sammenlign med trekanttallene $1, 3, 6, 10, \ldots$ Hva legger du merke til?

##### Hint
Del antall prikker på 2.

##### Løsning
$2, 6, 12, 20$ er det dobbelte av $1, 3, 6, 10$. Et rektangel med $n$ rader og $n + 1$ kolonner kan deles i to like trapper, så
$$n(n + 1) = 2 \cdot \frac{n(n + 1)}{2}$$
er to ganger trekanttall nummer $n$.

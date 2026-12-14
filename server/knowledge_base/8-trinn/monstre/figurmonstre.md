---
tittel: Geometriske mønstre
rekkefølge: 2
---
I et figurmønster vokser figurene etter en regel. Ved å telle hvordan figurene vokser, kan eleven finne et uttrykk for antallet i figur nummer $n$.

## Regler
- **Kvadrater på rekke med fyrstikker** (første kvadrat bruker 4, hvert nytt bruker 3): $$F(n) = 3n + 1$$

  $F(n)$ er antall fyrstikker i figur nummer $n$, der figuren er $n$ kvadrater på rekke. Det første kvadratet trenger $4$ fyrstikker. Hvert nytt kvadrat deler én side med kvadratet før. Derfor trenger det bare $3$ nye fyrstikker: én oppe, én nede og én på høyre side.

  Du kan se det slik: Start med én loddrett fyrstikk helt til venstre. Hvert kvadrat legger så til $3$ fyrstikker. Med $n$ kvadrater blir det $1 + 3n$, altså $3n + 1$.

  Eksempel: Figur $4$ trenger

  $$F(4) = 3 \cdot 4 + 1 = 13$$

  fyrstikker. Figur $10$ trenger $3 \cdot 10 + 1 = 31$.

  Vanlig feil: å regne $4$ fyrstikker per kvadrat, altså $4n$. Da telles hver felles side to ganger. Figur $3$ ville fått $12$ fyrstikker, men den har bare $10$.
- **Rektangler med $n$ rader og $n + 1$ kolonner**: $$P(n) = n(n + 1) = n^2 + n$$

  Figuren er et rektangel av prikker med $n$ rader og $n + 1$ kolonner. Antall prikker er rader ganger kolonner, altså $n(n + 1)$. Ganger du ut parentesen, får du $n^2 + n$.

  Du kan også se $n^2 + n$ i figuren. Rektangelet er et kvadrat med $n$ rader og $n$ kolonner, altså $n^2$ prikker. I tillegg kommer én ekstra kolonne med $n$ prikker.

  Eksempel: Figur $7$ har $7$ rader og $8$ kolonner:

  $$P(7) = 7 \cdot 8 = 56 \qquad 7^2 + 7 = 49 + 7 = 56$$

  Mønsteret er ikke lineært. Figur $1$ til $4$ gir $2, 6, 12, 20$, og differansene $4, 6, 8$ øker.

  Vanlig feil: å skrive $n^2 + 1$. Den ekstra kolonnen har $n$ prikker, ikke $1$.
- **Ulike blikk gir like uttrykk**: $$4 + 3(n - 1) = 3n + 1$$

  To elever kan telle den samme figuren på ulike måter og få uttrykk som ser forskjellige ut. Er begge tellingene riktige, er uttrykkene like for alle $n$.

  Blikk 1: Det første kvadratet har $4$ fyrstikker. De andre $n - 1$ kvadratene har $3$ nye hver. Det gir $4 + 3(n - 1)$.

  Blikk 2: Én fyrstikk helt til venstre og $3$ for hvert kvadrat. Det gir $3n + 1$.

  Du viser at de er like ved å forenkle det første uttrykket:

  $$4 + 3(n - 1) = 4 + 3n - 3 = 3n + 1$$

  Blikk 3: Tell vannrette og loddrette fyrstikker for seg. Det er $n$ oppe, $n$ nede og $n + 1$ loddrette. Til sammen er det $n + n + (n + 1) = 3n + 1$.

  Eksempel: Figur $5$ gir $4 + 3 \cdot 4 = 16$, $3 \cdot 5 + 1 = 16$ og $5 + 5 + 6 = 16$.

## Nøkkelpunkter
- Lag en tabell med figurnummer og antall før du lager formelen.

  En tabell gjør mønsteret synlig. Du ser hvor mye antallet øker fra figur til figur, og den økningen er tallet som skal stå foran $n$.

  Gjør det i tre steg. Tell antallet i figur $1$, $2$, $3$ og gjerne $4$. Skriv figurnummer og antall i en tabell. Regn ut økningen fra kolonne til kolonne.

  Eksempel: Rammen av grå fliser rundt et kvadrat.

  $$\begin{array}{c|ccc} n & 1 & 2 & 3 \\ \hline G(n) & 8 & 12 & 16 \end{array}$$

  Antallet øker med $4$ hver gang, så formelen har $4n$. For $n = 1$ gir $4n$ bare $4$, men figuren har $8$. Du må legge til $4$:

  $$G(n) = 4n + 4$$

  Vanlig feil: å gjette formelen ut fra én figur. Med tabellen ser du både økningen og startverdien.
- Ulike måter å se figuren på gir ulike, men like gode, uttrykk. La elevene forklare sitt blikk og vise at uttrykkene er like.

  Det finnes ofte flere måter å telle en figur på. Hver måte gir sitt eget uttrykk. Når du forklarer hvordan du så figuren, viser du at du forstår hvor hvert tall i uttrykket kommer fra. Etterpå kan du forenkle uttrykkene og vise at de er like.

  Eksempel: Rammen av grå fliser rundt et kvadrat med $n \cdot n$ hvite fliser.

  Blikk A: Fire sider med $n$ fliser og fire hjørner. Det gir $4n + 4$.

  Blikk B: To lange sider med $n + 2$ fliser, som tar med hjørnene. I tillegg kommer to korte sider med $n$ fliser. Det gir $2(n + 2) + 2n$.

  Vis at de er like:

  $$2(n + 2) + 2n = 2n + 4 + 2n = 4n + 4$$

  For figur $10$ gir begge $44$ fliser.

  Vanlig feil: å tro at bare ett uttrykk kan være riktig. Er tellingen riktig og uttrykkene kan forenkles til det samme, er begge like gode.
- Sjekk formelen på figur 1, 2 og 3.

  En formel kan passe for én figur ved en tilfeldighet. Sjekker du tre figurer, er det svært lite sannsynlig at en feil formel passer på alle. Tell antallet i tegningen, og sammenlign med det formelen gir.

  Gjør det slik. Sett inn $n = 1$, $n = 2$ og $n = 3$ i formelen. Tell i figur $1$, $2$ og $3$. Alle tre må stemme.

  Eksempel: $F(n) = 3n + 1$ gir

  $$F(1) = 4 \qquad F(2) = 7 \qquad F(3) = 10$$

  Det er nøyaktig antallet fyrstikker i figurene.

  En feil formel som $4n$ gir $4$ for figur $1$, og det stemmer. Men figur $2$ gir $8$, og figuren har bare $7$. Uten sjekk på flere figurer ville du ikke sett feilen.
- Bruk formelen baklengs: hvilken figur bruker 64 fyrstikker? $3n + 1 = 64$ gir $n = 21$.

  Formelen kan også brukes baklengs. Du kjenner antallet og vil finne figurnummeret. Da setter du formelen lik antallet og løser ligningen.

  Gjør det i tre steg. Sett formelen lik antallet. Løs for $n$. Sjekk at $n$ er et positivt, helt tall.

  Eksempel: Hvilken figur bruker $64$ fyrstikker?

  $$3n + 1 = 64 \;\Rightarrow\; 3n = 63 \;\Rightarrow\; n = 21$$

  Sjekk: $3 \cdot 21 + 1 = 64$. Det er figur $21$.

  Er det en figur som bruker $50$ fyrstikker? $3n + 1 = 50$ gir $3n = 49$ og $n = 16{,}33\ldots$ Det er ikke et helt tall, så ingen figur bruker nøyaktig $50$.

  For prikkrektangelet er formelen $n(n + 1)$. Der kan du lete etter to tall etter hverandre med riktig produkt. $132 = 11 \cdot 12$ gir figur $11$.
- Se figuren [Figurmønster med fyrstikker](kb:8-trinn/monstre/figur/figurmonster) for hvordan antallet vokser.

  Figuren viser fyrstikkmønsteret. Du velger figurnummer $n$ fra $1$ til $10$ med en glidebryter. Tegningen viser $n$ kvadrater på rekke. Fra figur $2$ og oppover er de $3$ nye fyrstikkene i det siste kvadratet gule. Under tegningen står utregningen av $F(n)$, og en tabell viser antallet for alle figurene fra $1$ til $10$.

  Prøv dette. Gå fra figur $1$ til figur $2$. Se at bare tre gule fyrstikker kommer til: oppe, nede og til høyre. Venstre side deler det nye kvadratet med det gamle. Følg tabellen. Antallet øker med $3$ hver gang.

  Gjett før du drar: hvor mange fyrstikker har figur $7$? Én fyrstikk til venstre og $3$ for hvert kvadrat gir

  $$F(7) = 3 \cdot 7 + 1 = 22$$

  Dra til $7$ og sjekk.

  Bruk figuren når du skal forklare hvorfor formelen er $3n + 1$ og ikke $4n$.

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

---
tittel: Kvadratsetningene
rekkefølge: 2
---
Kvadratsetningene er tre snarveier for å gange ut spesielle parenteser. De kan forklares med arealet av kvadrater og rektangler, og de gjør hoderegning og faktorisering enklere.

## Regler
- **Første kvadratsetning**: $$(a + b)^2 = a^2 + 2ab + b^2$$

  Å kvadrere en sum betyr å gange summen med seg selv. Svaret har alltid tre ledd: kvadratet av det første leddet, pluss det dobbelte produktet av leddene, pluss kvadratet av det andre leddet.

  Du ser det ved å gange ut to parenteser:

  $$(a + b)(a + b) = a^2 + ab + ba + b^2 = a^2 + 2ab + b^2$$

  De to midterste leddene er like, og til sammen blir de $2ab$.

  Bruk setningen når du skal gange ut en parentes i andre, eller regne kvadrater i hodet.

  Eksempel: $(x + 3)^2 = x^2 + 2 \cdot x \cdot 3 + 3^2 = x^2 + 6x + 9$. Kontroll med $x = 2$: $5^2 = 25$ og $4 + 12 + 9 = 25$.

  Vanlig feil: å glemme leddet $2ab$. Pass også på å kvadrere hele første ledd: $(2x + 1)^2 = 4x^2 + 4x + 1$, ikke $2x^2 + 4x + 1$.
- **Andre kvadratsetning**: $$(a - b)^2 = a^2 - 2ab + b^2$$

  Andre kvadratsetning gjelder når det er minus mellom leddene. Svaret ligner det fra første kvadratsetning, men det midterste leddet får minus.

  Gang ut for å se hvorfor:

  $$(a - b)(a - b) = a^2 - ab - ab + b^2 = a^2 - 2ab + b^2$$

  Det siste leddet er pluss, fordi minus ganger minus gir pluss: $(-b) \cdot (-b) = b^2$.

  Eksempel: $(x - 5)^2 = x^2 - 2 \cdot x \cdot 5 + 25 = x^2 - 10x + 25$. Kontroll med $x = 7$: $2^2 = 4$ og $49 - 70 + 25 = 4$.

  Vanlig feil: å skrive minus foran det siste leddet, slik at du får $x^2 - 10x - 25$. En annen feil er å skrive $(x - 5)^2 = x^2 - 25$. Da mangler det midterste leddet, og fortegnet blir feil.
- **Tredje kvadratsetning** (konjugatsetningen): $$(a + b)(a - b) = a^2 - b^2$$

  Tredje kvadratsetning gjelder når du ganger en sum med en differanse av de samme to leddene. Svaret er kvadratet av første ledd minus kvadratet av andre ledd. Den kalles også konjugatsetningen.

  Gang ut for å se hvorfor de midterste leddene forsvinner:

  $$(a + b)(a - b) = a^2 - ab + ab - b^2 = a^2 - b^2$$

  $-ab$ og $+ab$ blir null til sammen. Derfor er det bare to ledd igjen.

  Bruk setningen til hoderegning og til å faktorisere uttrykk som $x^2 - 49$.

  Eksempel: $(x + 7)(x - 7) = x^2 - 49$. Og $(2x + 3)(2x - 3) = 4x^2 - 9$. Kontroll med $x = 3$: $9 \cdot 3 = 27$ og $36 - 9 = 27$.

  Vanlig feil: å skrive $a^2 + b^2$. Husk at det alltid står minus mellom kvadratene. Pass også på at begge parentesene har de samme leddene, bare med ulikt fortegn.

## Nøkkelpunkter
- Geometrisk: et kvadrat med side $a + b$ består av et kvadrat $a^2$, et kvadrat $b^2$ og to rektangler som hvert har arealet $ab$.

  Første kvadratsetning kan tegnes. Lag et kvadrat der hver side er $a + b$ lang. Del hver side i et stykke $a$ og et stykke $b$, og trekk linjer tvers over. Da får du fire deler.

  Øverst til venstre er et stort kvadrat med areal $a \cdot a = a^2$. Nederst til høyre er et lite kvadrat med areal $b \cdot b = b^2$. De to andre delene er rektangler med sidene $a$ og $b$, og hvert av dem har arealet $ab$.

  Hele kvadratet har arealet $(a + b)^2$. Delene har til sammen arealet $a^2 + ab + ab + b^2 = a^2 + 2ab + b^2$. Derfor må de to være like.

  Eksempel: med $a = 3$ og $b = 2$ er siden $5$, og arealet er $25$. Delene gir $9 + 4 + 6 + 6 = 25$.

  Figuren er nyttig når en oppgave ber deg vise en sammenheng både med figur og med regning. Den viser også tydelig hvor leddet $2ab$ kommer fra.
- Vanlig feil: $(a + b)^2 = a^2 + b^2$. Det dobbelte produktet $2ab$ mangler.

  Mange skriver $(a + b)^2 = a^2 + b^2$. Det er feil, fordi du ikke kan kvadrere hvert ledd for seg. $(a + b)^2$ betyr $(a + b)(a + b)$, og da skal hvert ledd ganges med hvert ledd. Det gir fire produkter, ikke to.

  Prøv med tall: $(3 + 4)^2 = 7^2 = 49$, men $3^2 + 4^2 = 9 + 16 = 25$. Det som mangler, er $49 - 25 = 24$, og det er nettopp $2 \cdot 3 \cdot 4$. I figuren med kvadratet er det de to rektanglene som er glemt.

  Slik unngår du feilen:

  1. Skriv $(a + b)^2$ som $(a + b)(a + b)$ hvis du er usikker.
  2. Gang ut alle fire produktene, eller bruk regelen $a^2 + 2ab + b^2$.
  3. Sjekk med et tall.

  Eksempel: $(x + 6)^2 = x^2 + 2 \cdot x \cdot 6 + 36 = x^2 + 12x + 36$.

  Den samme feilen skjer med minus: $(x - 6)^2$ er ikke $x^2 - 36$, men $x^2 - 12x + 36$.
- Som regnestrategi: $31^2 = (30 + 1)^2 = 900 + 60 + 1 = 961$, og $49 \cdot 51 = (50 - 1)(50 + 1) = 2500 - 1 = 2499$.

  Kvadratsetningene kan gjøre vanskelige gangestykker enkle. Skriv tallet som et runt tall pluss eller minus et lite tall. Så bruker du riktig setning.

  For et tall i andre: bruk første eller andre kvadratsetning. For to tall som ligger like langt fra et runt tall: bruk tredje kvadratsetning.

  Eksempel:

  $$39^2 = (40 - 1)^2 = 1600 - 80 + 1 = 1521$$

  $$62 \cdot 58 = (60 + 2)(60 - 2) = 3600 - 4 = 3596$$

  $$51^2 = (50 + 1)^2 = 2500 + 100 + 1 = 2601$$

  Dette er nyttig på del 1 av eksamen, der du ikke har kalkulator.

  Vanlig feil: å glemme det dobbelte produktet, slik at $31^2$ blir $900 + 1 = 901$. Riktig er $961$. Kontroller med et overslag: $31^2$ må være litt mer enn $30^2 = 900$.
- Kvadratsetningene baklengs brukes til å faktorisere: $x^2 - 9 = (x + 3)(x - 3)$ og $x^2 + 6x + 9 = (x + 3)^2$.

  Leser du kvadratsetningene fra høyre mot venstre, kan du faktorisere. Det betyr å skrive et uttrykk som et produkt av parenteser.

  Slik kjenner du dem igjen:

  1. To kvadrater med minus mellom, som $x^2 - 25$: bruk tredje kvadratsetning og skriv $(x + 5)(x - 5)$.
  2. Tre ledd der første og siste ledd er kvadrater: finn $a$ og $b$, og sjekk om det midterste leddet er $2ab$.
  3. Er det midterste leddet pluss, blir det $(a + b)^2$. Er det minus, blir det $(a - b)^2$.

  Eksempel: $x^2 + 14x + 49$. Her er $a = x$ og $b = 7$, og $2 \cdot x \cdot 7 = 14x$. Derfor er $x^2 + 14x + 49 = (x + 7)^2$. Og $4x^2 - 1 = (2x + 1)(2x - 1)$.

  Faktorisering trengs når du skal forkorte brøker med bokstaver.

  Vanlig feil: å faktorisere $x^2 + 9$ som $(x + 3)(x - 3)$. Det gir $x^2 - 9$. Og $x^2 + 10x + 9$ er ikke $(x + 3)^2$, fordi $2 \cdot x \cdot 3 = 6x$, ikke $10x$.

## Eksamensoppgaver
### eksamen-2: Arealet av et kvadrat på to måter
- eksamen: 10. trinn vår 2023
- dato: 2023-05-22
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v23_del1.pdf
- side: 5
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_utrinn_V%C3%A5r_23
- regel: forste-kvadratsetning

#### a)
Et kvadrat $ABCD$ har sider med lengde $x + 5$. Kvadratet er delt i fire deler: et kvadrat med side $x$, et kvadrat med side $5$ og to rektangler med sider $x$ og $5$. Asle påstår at arealet av $ABCD$ kan skrives som $x^2 + 10x + 25$.

Vis at Asle har rett, både ved å bruke delene av figuren og ved å regne.

##### Hint
Finn arealet av hver av de fire delene og legg dem sammen. Regn så ut $(x + 5)^2$ med første kvadratsetning.

##### Løsning
Med delene av figuren:
$$x^2 + 5x + 5x + 5^2 = x^2 + 10x + 25$$
Ved regning, med første kvadratsetning:
$$(x + 5)^2 = x^2 + 2 \cdot 5 \cdot x + 5^2 = x^2 + 10x + 25$$
Begge måtene gir samme uttrykk, så Asle har rett.

## Øvingsoppgaver
### oving-3: Bruk kvadratsetningene
- nivå: lett
- regel: forste-kvadratsetning, andre-kvadratsetning, tredje-kvadratsetning

#### a)
Regn ut $(x + 4)^2$.

##### Hint
Første kvadratsetning med $a = x$ og $b = 4$.

##### Løsning
$$(x + 4)^2 = x^2 + 8x + 16$$

##### Svar
uttrykk: x^2 + 8x + 16

#### b)
Regn ut $(3a - 2)^2$.

##### Hint
Andre kvadratsetning. Kvadratet av $3a$ er $9a^2$.

##### Løsning
$$(3a - 2)^2 = 9a^2 - 2 \cdot 3a \cdot 2 + 4 = 9a^2 - 12a + 4$$

##### Svar
uttrykk: 9a^2 - 12a + 4

#### c)
Regn ut $(x + 6)(x - 6)$.

##### Hint
Tredje kvadratsetning.

##### Løsning
$$(x + 6)(x - 6) = x^2 - 36$$

##### Svar
uttrykk: x^2 - 36

### oving-4: Hoderegning med kvadratsetningene
- nivå: middels
- regel: forste-kvadratsetning, andre-kvadratsetning, tredje-kvadratsetning

#### a)
Regn ut uten kalkulator: $41^2$, $29 \cdot 31$ og $98^2$.

##### Hint
Skriv $41 = 40 + 1$, $29 \cdot 31 = (30 - 1)(30 + 1)$ og $98 = 100 - 2$.

##### Løsning
$$41^2 = 40^2 + 2 \cdot 40 + 1 = 1600 + 80 + 1 = 1681$$
$$29 \cdot 31 = 30^2 - 1^2 = 900 - 1 = 899$$
$$98^2 = 100^2 - 2 \cdot 100 \cdot 2 + 2^2 = 10\,000 - 400 + 4 = 9604$$

##### Svar
[41²] tall: 1681
[29 · 31] tall: 899
[98²] tall: 9604

### oving-5: Faktoriser og forkort
- nivå: vanskelig
- regel: tredje-kvadratsetning, forste-kvadratsetning

#### a)
Forkort brøken $$\frac{x^2 - 16}{x^2 + 8x + 16}$$

##### Hint
Faktoriser telleren med tredje kvadratsetning og nevneren med første kvadratsetning.

##### Løsning
$$\frac{x^2 - 16}{x^2 + 8x + 16} = \frac{(x + 4)(x - 4)}{(x + 4)^2} = \frac{x - 4}{x + 4}$$
Dette gjelder for $x \neq -4$.

##### Svar
uttrykk: (x - 4)/(x + 4)

## Flervalg
### flervalg-1
- regel: forste-kvadratsetning

Regn ut $(x + 5)^2$.

- [x] $x^2 + 10x + 25$
  Riktig. $a^2 + 2ab + b^2$ med $a = x$ og $b = 5$: $x^2 + 2 \cdot x \cdot 5 + 25 = x^2 + 10x + 25$.
- [ ] $x^2 + 25$
  Du har glemt det dobbelte produktet $2ab = 2 \cdot x \cdot 5 = 10x$. Du kan ikke kvadrere hvert ledd for seg.
- [ ] $x^2 + 5x + 25$
  Du har tatt med $ab = 5x$ bare én gang. Det midterste leddet er $2ab = 10x$.
- [ ] $x^2 + 10x + 10$
  Du har regnet $5^2$ som $5 \cdot 2 = 10$. Riktig er $5^2 = 25$.

### flervalg-2
- regel: forste-kvadratsetning

Regn ut $(2x + 3)^2$.

- [x] $4x^2 + 12x + 9$
  Riktig. $(2x)^2 = 4x^2$, $2 \cdot 2x \cdot 3 = 12x$ og $3^2 = 9$.
- [ ] $2x^2 + 12x + 9$
  Du har ikke kvadrert hele første ledd. $(2x)^2 = 2x \cdot 2x = 4x^2$.
- [ ] $4x^2 + 6x + 9$
  Du har glemt å doble produktet. $2ab = 2 \cdot 2x \cdot 3 = 12x$.
- [ ] $4x^2 + 9$
  Det dobbelte produktet $2ab = 12x$ mangler. Sjekk med $x = 1$: $5^2 = 25$, men $4 + 9 = 13$.

### flervalg-3
- regel: andre-kvadratsetning

Regn ut $(x - 4)^2$.

- [x] $x^2 - 8x + 16$
  Riktig. $a^2 - 2ab + b^2 = x^2 - 2 \cdot x \cdot 4 + 16$. Det siste leddet er pluss, fordi $(-4) \cdot (-4) = 16$.
- [ ] $x^2 - 8x - 16$
  Det siste leddet skal være pluss. Minus ganger minus gir pluss: $(-4) \cdot (-4) = +16$.
- [ ] $x^2 - 16$
  Det midterste leddet $-2ab = -8x$ mangler, og fortegnet på $16$ er feil.
- [ ] $x^2 + 8x + 16$
  Dette er $(x + 4)^2$. Med minus i parentesen blir det midterste leddet $-8x$.

### flervalg-4
- regel: tredje-kvadratsetning

Regn ut $(x + 7)(x - 7)$.

- [x] $x^2 - 49$
  Riktig. Konjugatsetningen gir $a^2 - b^2 = x^2 - 7^2 = x^2 - 49$. De midterste leddene $-7x$ og $+7x$ blir borte.
- [ ] $x^2 + 49$
  Fortegnet er feil. $7 \cdot (-7) = -49$.
- [ ] $x^2 - 14$
  Du har regnet $7^2$ som $7 \cdot 2 = 14$. Riktig er $7^2 = 49$.
- [ ] $x^2 - 14x + 49$
  Dette er andre kvadratsetning, $(x - 7)^2$. Her er det én parentes med pluss og én med minus, og da forsvinner de midterste leddene.

### flervalg-5
- regel: forste-kvadratsetning

Regn ut $51^2$ uten kalkulator ved å skrive $51 = 50 + 1$.

- [x] $2601$
  Riktig. $(50 + 1)^2 = 50^2 + 2 \cdot 50 \cdot 1 + 1^2 = 2500 + 100 + 1 = 2601$.
- [ ] $2501$
  Du har glemt det dobbelte produktet $2 \cdot 50 \cdot 1 = 100$. Overslag: $51^2$ må være godt over $2500$.
- [ ] $2551$
  Du har tatt med $50 \cdot 1 = 50$ bare én gang. Det midterste leddet er $2 \cdot 50 \cdot 1 = 100$.
- [ ] $2600$
  Du har glemt det siste leddet, $1^2 = 1$.

### flervalg-6
- regel: tredje-kvadratsetning

Regn ut $39 \cdot 41$ uten kalkulator ved å skrive det som $(40 - 1)(40 + 1)$.

- [x] $1599$
  Riktig. $(40 - 1)(40 + 1) = 40^2 - 1^2 = 1600 - 1 = 1599$.
- [ ] $1601$
  Du har lagt til $1^2$. Konjugatsetningen gir $a^2 - b^2$, med minus.
- [ ] $1600$
  Du har glemt å trekke fra $1^2 = 1$.
- [ ] $1598$
  Du har trukket fra $2 \cdot 1$. Det skal være $1^2 = 1$.

### flervalg-7
- regel: tredje-kvadratsetning

Faktoriser $x^2 - 36$.

- [x] $(x + 6)(x - 6)$
  Riktig. To kvadrater med minus mellom: $x^2 - 6^2 = (x + 6)(x - 6)$. Sjekk: $x^2 - 6x + 6x - 36 = x^2 - 36$.
- [ ] $(x - 6)^2$
  Gang ut: $(x - 6)^2 = x^2 - 12x + 36$. Det er ikke det samme som $x^2 - 36$.
- [ ] $(x + 6)^2$
  Gang ut: $(x + 6)^2 = x^2 + 12x + 36$. Her trengs én parentes med pluss og én med minus.
- [ ] $(x + 18)(x - 18)$
  Du har delt $36$ på $2$. Du trenger tallet som ganget med seg selv gir $36$, altså $6$.

### flervalg-8
- regel: forste-kvadratsetning

Faktoriser $x^2 + 10x + 25$.

- [x] $(x + 5)^2$
  Riktig. $a = x$ og $b = 5$, og $2ab = 2 \cdot x \cdot 5 = 10x$ stemmer med det midterste leddet.
- [ ] $(x + 5)(x - 5)$
  Gang ut: det gir $x^2 - 25$. Det midterste leddet $10x$ forsvinner.
- [ ] $(x - 5)^2$
  Gang ut: det gir $x^2 - 10x + 25$. Med pluss i det midterste leddet blir det $(x + 5)^2$.
- [ ] $(x + 10)^2$
  Du har brukt tallet foran $x$ som $b$. Gang ut: $(x + 10)^2 = x^2 + 20x + 100$. Her er $b = 5$, fordi $5^2 = 25$.

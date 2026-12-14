---
tittel: Generalisering og tallmønstre
rekkefølge: 3
---
Å generalisere er å finne en regel som gjelder for alle tall, og vise at den alltid stemmer. Vi bruker bokstaver for å beskrive figurmønstre, tallmønstre og påstander om hele tall.

## Regler
- **Partall og oddetall** ($n$ er et heltall): $$\text{partall: } 2n, \qquad \text{oddetall: } 2n + 1$$

  Et partall kan deles på $2$ uten rest. Derfor kan alle partall skrives som $2n$, der $n$ er et heltall. Et oddetall er ett mer enn et partall, så det kan skrives som $2n + 1$.

  Med disse uttrykkene kan du vise at noe gjelder for alle partall eller alle oddetall, ikke bare for de tallene du har prøvd.

  Eksempel: med $n = 7$ får du partallet $14$ og oddetallet $15$.

  Vis at summen av to oddetall alltid er et partall. Kall tallene $2m + 1$ og $2n + 1$:

  $$(2m + 1) + (2n + 1) = 2m + 2n + 2 = 2(m + n + 1)$$

  Summen er $2$ ganger et heltall, og derfor et partall.

  Vanlig feil: å bruke samme bokstav for to ulike tall. Skriver du $(2n + 1) + (2n + 1)$, har du bare vist det for to like oddetall. Bruk to bokstaver, som $m$ og $n$.
- **Påfølgende heltall**: $$n,\ n + 1,\ n + 2$$

  Påfølgende heltall er tall som kommer rett etter hverandre, som $8$, $9$ og $10$. Kaller du det første tallet $n$, er det neste ett mer, altså $n + 1$, og det tredje er $n + 2$.

  Da trenger du bare én bokstav. Det gjør det lett å regne med tallene og forenkle.

  Bruk dette når en oppgave sier «tall som følger etter hverandre» eller «påfølgende tall».

  Eksempel: vis at summen av to påfølgende heltall alltid er et oddetall.

  $$n + (n + 1) = 2n + 1$$

  $2n + 1$ er alltid et oddetall. Sjekk med tall: $8 + 9 = 17$.

  Trenger du påfølgende partall, går du to steg om gangen: $2n$, $2n + 2$ og $2n + 4$.

  Vanlig feil: å kalle tallene $n$, $m$ og $k$. Da forsvinner opplysningen om at de følger etter hverandre, og du kommer ikke videre.
- **Lineært mønster** (første tall $a_1$, øker med $d$ hver gang): $$a_n = a_1 + (n - 1) \cdot d$$

  Et lineært mønster øker med like mye hver gang. $a_1$ er det første tallet, $d$ er hvor mye mønsteret øker med, og $a_n$ er tall nummer $n$.

  Hvorfor $n - 1$? For å komme fra tall nummer $1$ til tall nummer $n$ tar du $n - 1$ steg. Hvert steg legger til $d$. Til tall nummer $4$ tar du for eksempel $3$ steg.

  Bruk formelen når du skal finne et tall langt ut i mønsteret, uten å skrive opp alle tallene før.

  Eksempel: mønsteret $5, 9, 13, 17, \dots$ har $a_1 = 5$ og $d = 4$.

  $$a_n = 5 + (n - 1) \cdot 4 = 4n + 1$$

  Tall nummer $10$ er $a_{10} = 4 \cdot 10 + 1 = 41$. Kontroll: $a_4 = 17$, som stemmer med mønsteret.

  Vanlig feil: å skrive $a_1 + n \cdot d$. Da blir det første tallet $5 + 4 = 9$, og ikke $5$.
- **Kvadrattall og rektangeltall**: $$K_n = n^2, \qquad R_n = n(n + 1)$$

  Kvadrattallene er $1, 4, 9, 16, 25, \dots$. Kvadrattall nummer $n$ er antall prikker i et kvadrat med $n$ rader og $n$ kolonner, altså $n^2$.

  Rektangeltallene er $2, 6, 12, 20, 30, \dots$. De er antall prikker i et rektangel med $n$ rader og $n + 1$ kolonner. Derfor er $R_n = n(n + 1) = n^2 + n$.

  Mange tallmønstre er bygd på disse tallene. Sammenlign derfor et ukjent mønster med kvadrattallene. Er hvert tall for eksempel én mer, har du funnet formelen.

  Eksempel: $K_7 = 7^2 = 49$ og $R_7 = 7 \cdot 8 = 56$. Mønsteret $2, 5, 10, 17, \dots$ er kvadrattallene pluss én, så formelen er $n^2 + 1$.

  Vanlig feil: å skrive $R_n = n \cdot n + 1$ uten parentes. Det gir $n^2 + 1$, som er et annet mønster. For $n = 3$ gir det $10$, men $R_3 = 12$.
- **Tosifret tall** (sifrene $a$ og $b$): $$10a + b$$

  I et tosifret tall er det første sifferet tiere og det andre enere. Tallet $47$ betyr $4$ tiere og $7$ enere, altså $4 \cdot 10 + 7$. Med sifrene $a$ og $b$ blir tallet $10a + b$.

  Bytter du om sifrene, blir tallet $10b + a$. Med disse uttrykkene kan du vise sammenhenger som gjelder for alle tosifrede tall.

  Eksempel: vis at et tosifret tall pluss tallet med sifrene byttet om alltid er delelig med $11$.

  $$(10a + b) + (10b + a) = 11a + 11b = 11(a + b)$$

  Sjekk med tall: $47 + 74 = 121 = 11 \cdot 11$.

  Vanlig feil: å skrive tallet som $ab$ eller $a + b$. I algebra betyr $ab$ at $a$ ganges med $b$. Med sifrene $4$ og $7$ blir det $28$, ikke $47$.

## Nøkkelpunkter
- Å prøve med noen tall er utforsking, ikke bevis. Et bevis bruker bokstaver og gjelder derfor for alle tall.

  Når du prøver en påstand med noen tall, utforsker du. Det er lurt for å finne et mønster. Men det er ikke et bevis, fordi du aldri kan prøve alle tallene. En påstand kan stemme for de første tallene og likevel være feil.

  Eksempel på det: «alle oddetall er primtall». Det stemmer for $3$, $5$ og $7$, men $9 = 3 \cdot 3$ er ikke et primtall.

  Et bevis bruker bokstaver i stedet for tall. Da gjelder det for alle tall samtidig. Slik gjør du det:

  1. Prøv med noen tall for å se mønsteret.
  2. Skriv tallene med bokstaver, for eksempel $2n + 1$ eller $n + 1$.
  3. Regn ut og forenkle.
  4. Forklar med ord hva svaret viser.

  Eksempel: vis at summen av to påfølgende oddetall er delelig med $4$.

  $$(2n + 1) + (2n + 3) = 4n + 4 = 4(n + 1)$$

  Summen er $4$ ganger et heltall. Sjekk: $5 + 7 = 12 = 4 \cdot 3$.

  Vanlig feil: å skrive «jeg har prøvd fem tall, så det stemmer alltid».
- Se på differansene i et tallmønster: konstant differanse gir et lineært mønster. Differanser som øker jevnt (for eksempel 5, 7, 9) tyder på et $n^2$-ledd.

  Differansen er forskjellen mellom to tall som står ved siden av hverandre i mønsteret. Regn ut alle differansene. De forteller hva slags formel du skal se etter.

  Er differansen alltid den samme, er mønsteret lineært. Formelen har da formen $d \cdot n + \text{tall}$, der $d$ er differansen.

  Øker differansene jevnt, for eksempel med $2$ hver gang, er det et $n^2$-ledd i formelen. Sammenlign da med kvadrattallene $1, 4, 9, 16, \dots$.

  Eksempel 1: $7, 10, 13, 16$ har differansen $3$ hele veien. Formelen er $3n + 4$. Sjekk: $3 \cdot 1 + 4 = 7$.

  Eksempel 2: $2, 5, 10, 17, 26$ har differansene $3, 5, 7, 9$. De øker med $2$, så prøv $n^2$. Hvert tall er én mer enn et kvadrattall, så formelen er $n^2 + 1$.

  Vanlig feil: å lage en lineær formel uten å sjekke at differansene er like. Da passer formelen bare for noen av tallene.
- Sjekk alltid formelen mot tallene eller figurene du har fått.

  En formel kan se riktig ut og likevel være feil. Det er lett å bomme med én, for eksempel ved å blande $n$ og $n - 1$. Derfor bør du alltid sette inn $n = 1$, $n = 2$ og $n = 3$ og sammenligne med tallene eller figurene i oppgaven.

  Slik gjør du det:

  1. Sett inn $n = 1$ i formelen. Får du det første tallet?
  2. Gjør det samme for $n = 2$ og $n = 3$.
  3. Stemmer ett av dem ikke, må formelen rettes.

  Eksempel: mønsteret er $6, 11, 16, 21$. Differansen er $5$. Du gjetter $5n + 6$. Sjekk: $n = 1$ gir $11$, men første tall er $6$. Formelen er feil. Prøv $5n + 1$: det gir $6$, $11$ og $16$. Nå stemmer det.

  For figurmønstre teller du rutene eller fyrstikkene i de første figurene og sammenligner med formelen.
- Figurmønstre: se hvordan figuren er bygd opp (midtdel, armer, ramme), og skriv hver del med $n$.

  I et figurmønster vokser figuren på en bestemt måte fra figur til figur. Se etter hvilke deler som er like i alle figurene, og hvilke deler som vokser. Skriv så hver del med $n$ og legg sammen.

  Slik gjør du det:

  1. Finn delen som er lik i alle figurene, for eksempel en midtrute.
  2. Finn delene som vokser, for eksempel armer eller sider, og hvor mange ruter de har i figur $n$.
  3. Legg sammen delene og sjekk med figurene.

  Eksempel: figur $n$ er et kors med én rute i midten og fire armer med $n$ ruter hver. Antall ruter er $4n + 1$. Figur $1$ har $5$ ruter og figur $2$ har $9$, som stemmer.

  Eksempel med ramme: en kvadratisk ramme med $n$ ruter langs hver side har $4n - 4$ ruter. Fire sider gir $4n$, men hjørnene er telt to ganger, så du trekker fra $4$. Med $n = 3$ blir det $8$ ruter.

  Vanlig feil: å telle hjørnerutene to ganger.

## Eksamensoppgaver
### eksamen-3: Formel for et tallmønster
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del1.pdf
- side: 5
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_26

#### a)
Et tallmønster starter slik: 3, 8, 15, 24. Skriv de to neste tallene i mønsteret.

##### Hint
Se på differansene mellom tallene som står ved siden av hverandre.

##### Løsning
Differansene er 5, 7 og 9. De neste differansene blir 11 og 13:
$$24 + 11 = 35, \qquad 35 + 13 = 48$$

#### b)
Lag en formel for tall nummer $n$ i mønsteret, og vis at formelen stemmer for tall nummer 4.

##### Hint
Sammenlign tallene med kvadrattallene 1, 4, 9, 16, eller prøv å skrive hvert tall som et produkt av to tall.

##### Løsning
$3 = 1 \cdot 3$, $8 = 2 \cdot 4$, $15 = 3 \cdot 5$, $24 = 4 \cdot 6$. Tall nummer $n$ er
$$T_n = n(n + 2) = n^2 + 2n$$
Kontroll: $T_4 = 4 \cdot 6 = 24$. Formelen stemmer.

### eksamen-4: Hvorfor blir svaret alltid 9?
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del2.pdf
- side: 8
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_26

#### a)
Lina gjør dette:

1. Hun velger to ulike sifre fra 1 til 9.
2. Hun lager et tosifret tall av sifrene, med det største sifferet først.
3. Hun bytter om sifrene og får et nytt tosifret tall.
4. Hun trekker det minste tallet fra det største.
5. Hun deler svaret på differansen mellom de to sifrene.

Prøv med to sifre du velger selv.

##### Hint
Prøv for eksempel med 7 og 2.

##### Løsning
Med 7 og 2: $72 - 27 = 45$ og $7 - 2 = 5$, så
$$\frac{45}{5} = 9$$

#### b)
Generaliser framgangsmåten, og vis at svaret alltid blir 9.

##### Hint
Kall det største sifferet $a$ og det minste $b$. Det tosifrede tallet er da $10a + b$.

##### Løsning
$$(10a + b) - (10b + a) = 9a - 9b = 9(a - b)$$
$$\frac{9(a - b)}{a - b} = 9$$
Vi kan dele på $a - b$ fordi sifrene er ulike. Svaret blir derfor 9 uansett hvilke sifre vi velger.

## Øvingsoppgaver
### oving-6: Fyrstikkmønster
- nivå: middels

#### a)
Med fyrstikker lager Ola en rekke av kvadrater. Ett kvadrat krever 4 fyrstikker, to kvadrater i rekke krever 7, og tre kvadrater krever 10. Lag en formel for antall fyrstikker $F_n$ i figur $n$, og finn $F_{20}$.

##### Hint
Det første kvadratet krever 4 fyrstikker. Hvor mange nye fyrstikker trengs for hvert nytt kvadrat?

##### Løsning
Hvert nye kvadrat krever 3 fyrstikker, fordi det deler én side med kvadratet før.
$$F_n = 4 + 3(n - 1) = 3n + 1, \qquad F_{20} = 3 \cdot 20 + 1 = 61$$

#### b)
Hvilken figur bruker 100 fyrstikker?

##### Hint
Løs likningen $3n + 1 = 100$.

##### Løsning
$$3n + 1 = 100 \quad\Rightarrow\quad 3n = 99 \quad\Rightarrow\quad n = 33$$
Figur 33 bruker 100 fyrstikker.

### oving-7: Bevis med bokstaver
- nivå: vanskelig

#### a)
Vis at summen av tre påfølgende heltall alltid er delelig med 3.

##### Hint
Kall det første tallet $n$. Skriv summen og faktoriser.

##### Løsning
$$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$$
Summen er 3 ganger et heltall, og derfor alltid delelig med 3.

#### b)
Vis at differansen mellom kvadratene av to påfølgende heltall er lik summen av de to tallene. For eksempel er $6^2 - 5^2 = 11 = 5 + 6$.

##### Hint
Kall tallene $n$ og $n + 1$, og regn ut $(n + 1)^2 - n^2$ med første kvadratsetning.

##### Løsning
$$(n + 1)^2 - n^2 = n^2 + 2n + 1 - n^2 = 2n + 1 = n + (n + 1)$$
Differansen er lik summen av tallene.

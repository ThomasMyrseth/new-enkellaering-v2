---
tittel: Tallmønstre og generalisering
rekkefølge: 2
---
Når en figur eller en tallfølge vokser etter et fast mønster, kan du finne en formel for figur nummer $n$. Det kalles å generalisere.

## Regler
- **Lineært mønster** (øker med like mye $d$ hver gang): $$a_n = a_1 + (n - 1) \cdot d$$

  $a_n$ er tall nummer $n$ i mønsteret, og $a_1$ er det første tallet. $d$ er hvor mye mønsteret øker med hver gang. For å komme fra tall nummer 1 til tall nummer $n$ tar du $n - 1$ steg. Hvert steg legger til $d$. Derfor legger du til $(n - 1) \cdot d$.

  Eksempel: En rad med kvadrater av fyrstikker bruker 4, 7, 10, 13 fyrstikker. Da er $a_1 = 4$ og $d = 3$.

  $$a_n = 4 + (n - 1) \cdot 3 = 3n + 1$$

  Figur 20 har $3 \cdot 20 + 1 = 61$ fyrstikker.

  Vanlig feil: å gange med $n$ i stedet for $n - 1$. Da får du $a_1 = 4 + 3 = 7$, som er feil.
- **Kvadrattall**: $$K_n = n^2$$

  Kvadrattallene er antall små ruter i et kvadrat med $n$ ruter langs hver side. Det er $n$ rader med $n$ ruter i hver, altså $n \cdot n = n^2$. Tallene er $1, 4, 9, 16, 25, \dots$

  Differansene mellom kvadrattallene er $3, 5, 7, 9, \dots$. De øker med 2 hver gang. Det er et kjennetegn på mønstre med $n^2$.

  Eksempel: Kvadrattall nummer 12 er

  $$K_{12} = 12^2 = 144$$

  Mange mønstre er et kvadrattall pluss eller minus et fast tall. Mønsteret $3, 6, 11, 18, \dots$ er $n^2 + 2$.

  Vanlig feil: å skrive $2n$ i stedet for $n^2$. $2 \cdot 3 = 6$, men $3^2 = 9$.
- **Rektangeltall**: $$R_n = n \cdot (n + 1)$$

  Rektangeltall er antall ruter i et rektangel med $n$ ruter i den ene retningen og $n + 1$ i den andre. Rektangelet er altså én rute lengre enn det er høyt. Tallene er $2, 6, 12, 20, 30, \dots$

  Eksempel: Rektangeltall nummer 6 er

  $$R_6 = 6 \cdot 7 = 42$$

  Differansene er $4, 6, 8, 10, \dots$, og de øker med 2. Derfor har formelen et ledd med $n^2$. Ganger du ut, får du $R_n = n^2 + n$.

  Rektangeltallene er det dobbelte av trekanttallene. Det ser du hvis du deler rektangelet langs en trappeformet linje. Da får du to like trekanter.

  Vanlig feil: å bruke $n \cdot n$ og glemme at den ene siden er én rute lengre.
- **Trekanttall**: $$T_n = \frac{n \cdot (n + 1)}{2}$$

  Trekanttall er antall prikker i en trekant med 1 prikk i øverste rad, 2 i neste, og så videre ned til $n$ i nederste rad. Tallene er $1, 3, 6, 10, 15, \dots$ Trekanttall nummer $n$ er altså $1 + 2 + 3 + \dots + n$.

  Hvorfor holder formelen? Legg to like trekanter sammen, den ene snudd opp ned. Da får du et rektangel med $n$ rader og $n + 1$ prikker i hver rad. Det har $n \cdot (n + 1)$ prikker, og én trekant er halvparten.

  Eksempel: Du stabler bokser i en trekant med 8 bokser i nederste rad.

  $$T_8 = \frac{8 \cdot 9}{2} = 36$$

  Det trengs 36 bokser.

  Vanlig feil: å glemme å dele på 2. Da får du rektangeltallet, som er dobbelt så stort.

## Nøkkelpunkter
- Lag en tabell med figurnummer $n$ og antall. Se på differansene. Like differanser gir en lineær formel.

  En tabell gjør mønsteret synlig. Skriv figurnummeret $n$ i én rad og antallet i neste. Regn så ut differansen mellom hvert antall og det neste. Er alle differansene like, øker mønsteret med like mye hver gang. Da er formelen lineær, og differansen er tallet foran $n$.

  Eksempel: Antallene er 6, 10, 14, 18. Differansene er 4, 4, 4, så formelen er $a_n = 4n + b$. Figur 1 skal gi 6. Da er $4 + b = 6$, og $b = 2$:

  $$a_n = 4n + 2$$

  Sjekk: $4 \cdot 3 + 2 = 14$. Det stemmer med figur 3.

  Vanlig feil: å bruke det første antallet som konstantledd og skrive $a_n = 4n + 6$. Da får figur 1 antallet 10.
- Øker differansene med like mye hver gang, har formelen et ledd med $n^2$.

  Når differansene selv øker med like mye, vokser mønsteret raskere og raskere. Da er formelen kvadratisk og har et ledd med $n^2$. Øker differansene med 2 hver gang, er leddet $n^2$. Øker de med 4, er det $2n^2$.

  Slik gjør du det: Regn ut differansene. Regn så ut differansene mellom differansene. Er de like, prøver du med $n^2$ eller et multiplum av det. Trekk fra og se hva som blir igjen.

  Eksempel: Mønsteret er 0, 3, 8, 15, 24. Differansene er 3, 5, 7, 9, og de øker med 2. Prøv $n^2$, som gir $1, 4, 9, 16, 25$. Hvert tall i mønsteret er 1 mindre, så

  $$a_n = n^2 - 1$$

  Vanlig feil: å tro at mønsteret er lineært fordi tallene øker. Sjekk alltid om differansene er like.
- Se på hvordan figuren er bygd: en fast del pluss en del som vokser med $n$.

  Mange figurer er bygd av to deler. Den ene er lik i alle figurene. Den andre vokser når $n$ øker. Ser du hvordan figuren er bygd, kan du skrive formelen direkte, uten å regne ut differanser. Formelen forklarer da også hvorfor mønsteret er som det er.

  Slik gjør du det: Se på figur 1, 2 og 3. Marker det som er likt i alle. Tell hvor mye som kommer til for hver ny figur. Skriv formelen som fast del pluss voksende del.

  Eksempel: Kvadratiske bord settes på rad. Det er plass til én person på hver ende, og to personer ved hvert bord, én på hver side. Med $n$ bord er antall plasser

  $$P_n = 2 + 2n$$

  Med 5 bord er det $2 + 2 \cdot 5 = 12$ plasser.

  Vanlig feil: å telle den faste delen med i den voksende delen også, slik at noe blir talt to ganger.
- Sjekk formelen ved å sette inn $n = 1$, $2$ og $3$.

  En formel kan se riktig ut uten å være det. Setter du inn $n = 1$, $2$ og $3$, skal du få antallene i de tre første figurene. Stemmer alle tre, er formelen trolig riktig. Stemmer bare noen av dem, er den feil.

  Slik gjør du det: Sett inn hver verdi av $n$ i formelen. Sammenlign med tabellen eller figurene. Skriv sjekken i svaret.

  Eksempel: Mønsteret er 5, 9, 13, og du har funnet $a_n = 4n + 1$.

  $$4 \cdot 1 + 1 = 5 \qquad 4 \cdot 2 + 1 = 9 \qquad 4 \cdot 3 + 1 = 13$$

  Alle tre stemmer.

  Vanlig feil: å sjekke bare $n = 1$. Både $4n + 1$ og $n^2 + 4$ gir 5 når $n = 1$. Først ved $n = 2$ ser du forskjell: 9 mot 8.
- I programmering lager en løkke som legger til det samme hver runde, et lineært mønster.

  En løkke gjentar de samme kommandoene flere ganger. Legger løkka til det samme tallet hver runde, øker verdien med like mye hver gang. Det er nettopp et lineært mønster. Startverdien svarer til konstantleddet, og tallet som legges til, svarer til $d$.

  Eksempel: Et program starter med verdien 5 og legger til 3 i hver runde av løkka. Etter runde 1, 2 og 3 er verdien 8, 11 og 14. Etter $n$ runder er verdien

  $$5 + 3n$$

  Etter 10 runder er den $5 + 3 \cdot 10 = 35$.

  Vanlig feil: å telle rundene feil. Avgjør om startverdien er runde 0 eller tall nummer 1. Er den tall nummer 1, blir formelen $a_n = 5 + (n - 1) \cdot 3$.

## Eksamensoppgaver
### eksamen-3: Kvadrater i et mønster
- eksamen: 1P vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1P_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: kvadrattall

#### a)
Figurer er laget av små kvadrater. Hver figur består av et stort kvadrat bygd av små kvadrater, og i tillegg ett lite kvadrat midt på hver av de fire sidene. Figur 1 har 5 små kvadrater, figur 2 har 8, og figur 3 har 13.

Hvor mange små kvadrater er det i figur 5?

##### Hint
Hvor mange små kvadrater er det i det store kvadratet i figur $n$?

##### Løsning
Det store kvadratet i figur 5 har $5 \cdot 5 = 25$ små kvadrater. Med de fire ekstra blir det
$$25 + 4 = 29$$

##### Svar
tall: 29

#### b)
Lag en formel for antallet små kvadrater i figur $n$.

##### Hint
Skriv antallet som det store kvadratet pluss de fire ekstra.

##### Løsning
$$A_n = n^2 + 4$$
Sjekk: $1 + 4 = 5$, $4 + 4 = 8$ og $9 + 4 = 13$.

##### Svar
uttrykk: n^2 + 4

### eksamen-4: Formel for en tallfølge
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 10
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING
- regel: kvadrattall

#### a)
Jonas arbeider med tallfølgen $2, 5, 10, 17, 26, \ldots$ Han ser et mønster og skriver
$$0 \cdot 2 + 2 = 2 \qquad 1 \cdot 3 + 2 = 5 \qquad 2 \cdot 4 + 2 = 10 \qquad 3 \cdot 5 + 2 = 17$$
Bestem tall nummer 8 i tallfølgen.

##### Hint
For tall nummer $n$ ganger Jonas $n - 1$ med $n + 1$.

##### Løsning
$$7 \cdot 9 + 2 = 63 + 2 = 65$$

##### Svar
tall: 65

#### b)
Sett opp en formel for tall nummer $n$ i tallfølgen.

##### Hint
Bruk mønsteret fra a), og forenkle gjerne uttrykket.

##### Løsning
$$a_n = (n - 1) \cdot (n + 1) + 2 = n^2 - 1 + 2 = n^2 + 1$$

##### Svar
uttrykk: n^2 + 1

## Øvingsoppgaver
### oving-3: Trekanttall
- nivå: vanskelig
- regel: trekanttall

#### a)
Trekanttallene er $1, 3, 6, 10, \ldots$ Tall nummer $n$ er $T_n = \frac{n \cdot (n + 1)}{2}$. Finn trekanttall nummer 20.

##### Hint
Sett inn $n = 20$.

##### Løsning
$$T_{20} = \frac{20 \cdot 21}{2} = 210$$

##### Svar
tall: 210

#### b)
Hvilket nummer har trekanttallet 465?

##### Hint
Løs likningen $\frac{n \cdot (n + 1)}{2} = 465$, for eksempel med CAS eller ved å prøve deg fram. $n$ må være positivt.

##### Løsning
$$\frac{n \cdot (n + 1)}{2} = 465 \quad\Rightarrow\quad n \cdot (n + 1) = 930$$
$30 \cdot 31 = 930$, så $n = 30$. (Den andre løsningen, $n = -31$, gir ikke mening.)

##### Svar
tall: 30

## Flervalg
### flervalg-1
- regel: lineaert-monster

Et mønster har tallene $4, 7, 10, 13, \ldots$ Hvilken formel gir tall nummer $n$?

- [x] $a_n = 3n + 1$
  Riktig. $a_n = 4 + (n - 1) \cdot 3 = 3n + 1$. Sjekk: $n = 1$ gir 4, og $n = 2$ gir 7.
- [ ] $a_n = 3n + 4$
  Du har brukt det første tallet som konstantledd. Da gir $n = 1$ tallet 7. Det er $n - 1$ steg fra tall nummer 1.
- [ ] $a_n = 4n + 3$
  Du har byttet om tallene. Det er økningen, 3, som ganges med $n$.
- [ ] $a_n = n + 3$
  Mønsteret øker med 3 for hvert steg, ikke med 1. $n + 3$ gir 4, 5, 6, …

### flervalg-2
- regel: lineaert-monster

Et mønster har tallene $5, 9, 13, 17, \ldots$ Hva er tall nummer 20?

- [x] 81
  Riktig. $a_{20} = 5 + (20 - 1) \cdot 4 = 5 + 76 = 81$.
- [ ] 85
  Du har ganget med $n$ i stedet for $n - 1$. Fra tall nummer 1 til tall nummer 20 er det 19 steg.
- [ ] 80
  Du har regnet $20 \cdot 4$ og glemt starttallet. Formelen er $a_n = 4n + 1$.
- [ ] 100
  Du har ganget det første tallet med 20. Mønsteret øker med 4 for hvert steg.

### flervalg-3
- regel: kvadrattall

Hva er kvadrattall nummer 9?

- [x] 81
  Riktig. $K_9 = 9^2 = 81$.
- [ ] 18
  Du har regnet $2n$ i stedet for $n^2$. $9^2 = 9 \cdot 9$.
- [ ] 11
  Du har regnet $n + 2$. Kvadrattallet er $n \cdot n$.
- [ ] 90
  Det er rektangeltall nummer 9, $9 \cdot 10$. Kvadrattallet er $9 \cdot 9$.

### flervalg-4
- regel: rektangeltall

Hva er rektangeltall nummer 7?

- [x] 56
  Riktig. $R_7 = 7 \cdot 8 = 56$.
- [ ] 49
  Du har regnet $n \cdot n$ og glemt at den ene siden er én rute lengre.
- [ ] 28
  Du har delt på 2. Da får du trekanttallet. Rektangeltallet er $n \cdot (n + 1)$.
- [ ] 64
  Du har regnet $(n + 1)^2$. Bare den ene siden er én rute lengre: $7 \cdot 8$.

### flervalg-5
- regel: trekanttall

Hva er trekanttall nummer 10?

- [x] 55
  Riktig. $T_{10} = \frac{10 \cdot 11}{2} = \frac{110}{2} = 55$.
- [ ] 110
  Du har glemt å dele på 2. Da får du rektangeltallet, som er dobbelt så stort.
- [ ] 50
  Du har regnet $\frac{n \cdot n}{2}$. Formelen er $\frac{n \cdot (n + 1)}{2}$.
- [ ] 100
  Det er kvadrattallet $10^2$. Trekanttallet er $\frac{10 \cdot 11}{2}$.

### flervalg-6
- regel: kvadrattall

Tallfølgen er $2, 5, 10, 17, \ldots$ Hvilken formel gir tall nummer $n$?

- [x] $a_n = n^2 + 1$
  Riktig. Differansene er 3, 5, 7, så formelen har et ledd med $n^2$. Sjekk: $1 + 1 = 2$, $4 + 1 = 5$, $9 + 1 = 10$.
- [ ] $a_n = 3n - 1$
  Du har antatt et lineært mønster ut fra den første differansen. Differansene øker, så formelen må ha et ledd med $n^2$. $3n - 1$ gir 8 for $n = 3$.
- [ ] $a_n = n^2 + 2$
  Du har brukt det første tallet som konstantledd. Da gir $n = 1$ tallet 3, ikke 2.
- [ ] $a_n = 2n^2$
  $2n^2$ gir riktig første tall, men $n = 2$ gir 8, ikke 5. Sjekk formelen med flere verdier av $n$.

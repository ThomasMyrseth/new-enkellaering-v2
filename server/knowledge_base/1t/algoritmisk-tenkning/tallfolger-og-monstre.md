---
tittel: Tallfølger og figurmønstre
rekkefølge: 2
---
Et mønster i en tallfølge eller i en rekke figurer kan ofte beskrives med en formel for ledd nummer $n$. Med formelen kan vi regne ut langt ut i følgen, og med et program kan vi telle og summere.

## Regler
- **Lineært mønster** (fast økning $d$): $$a_n = a_1 + (n - 1) \cdot d$$

  I et lineært mønster øker hvert ledd med det samme tallet $d$. Fra ledd 1 til ledd $n$ er det $n - 1$ steg, og hvert steg legger til $d$. Derfor er $a_n = a_1 + (n - 1) \cdot d$. Formelen er en lineær funksjon av $n$ med stigningstall $d$.

  Bruk den når differansen mellom to påfølgende ledd er den samme hele veien.

  Eksempel: Følgen $5, 8, 11, 14, \ldots$ har $a_1 = 5$ og $d = 3$:

  $$a_n = 5 + (n - 1) \cdot 3 = 3n + 2$$

  Ledd nummer 20 er $a_{20} = 3 \cdot 20 + 2 = 62$.

  Vanlig feil: å skrive $a_1 + n \cdot d$. Da teller du ett steg for mye. Sjekk med $n = 1$, som skal gi $a_1$.
- **Andregradsmønster** (differansene øker med fast tall): $$a_n = pn^2 + qn + r$$

  Når differansene mellom leddene ikke er like, men selv øker med et fast tall, er mønsteret av andre grad. Formelen har da et $n^2$-ledd.

  Hvorfor: Med $a_n = pn^2 + qn + r$ er differansen

  $$a_{n + 1} - a_n = 2pn + p + q$$

  Den øker med $2p$ for hver ny $n$. Andre-differansen er altså $2p$, og $p$ er halvparten av den.

  Fremgangsmåte: Finn $p$ fra andre-differansen. Trekk $pn^2$ fra hvert ledd. Det som blir igjen, er lineært og gir $qn + r$.

  Eksempel: $5, 11, 19, 29, \ldots$ har differansene $6, 8, 10$ og andre-differansen $2$, så $p = 1$. Trekker du $n^2$ fra leddene, får du $4, 7, 10, 13$. Det er $3n + 1$, så

  $$a_n = n^2 + 3n + 1$$

  Vanlig feil: å sette $p$ lik andre-differansen. $p$ er halvparten av den.
- **Kvadrattall og rektangeltall**: $$n^2, \qquad n(n + 1)$$

  Kvadrattallene $1, 4, 9, 16, \ldots$ er antall prikker i et kvadrat med $n$ prikker langs hver side. Rektangeltallene $2, 6, 12, 20, \ldots$ er antall prikker i et rektangel med $n$ rader og $n + 1$ prikker i hver rad. Mange figurmønstre er slike tall pluss eller minus noe fast.

  Kjenner du disse tallene igjen, finner du formelen raskt. Sammenlign følgen med $n^2$ eller $n(n + 1)$, og se på forskjellen.

  Eksempel: Følgen $1, 5, 11, 19, \ldots$ er rektangeltallene minus 1:

  $$a_n = n(n + 1) - 1$$

  Kontroll: $a_4 = 4 \cdot 5 - 1 = 19$.

  Nyttig sammenheng: rektangeltallene er dobbelt så store som trekanttallene $1, 3, 6, 10, \ldots$. Derfor er $1 + 2 + \cdots + n = \frac{n(n + 1)}{2}$.

  Vanlig feil: å starte nummereringen feil. Følgen $4, 9, 16, \ldots$ er $(n + 1)^2$, ikke $n^2$, fordi første ledd er $4$.

## Nøkkelpunkter
- Regn ut differansene mellom leddene. Konstante differanser gir lineær formel. Konstante «andre-differanser» gir andregradsformel.

  Differansene viser hvordan følgen vokser. Er de konstante, øker følgen like mye hver gang, og formelen er lineær. Øker differansene med et fast tall, er andre-differansene konstante, og formelen er av andre grad.

  Fremgangsmåte:

  1. Skriv leddene på en linje.
  2. Skriv differansene mellom nabo-ledd på linjen under.
  3. Er differansene ikke like, tar du differansene en gang til.

  Eksempel: Følgen $2, 6, 12, 20, 30$ gir

  $$\text{differanser: } 4, 6, 8, 10 \qquad \text{andre-differanser: } 2, 2, 2$$

  Andre-differansen er konstant, så formelen er av andre grad med $p = \frac{2}{2} = 1$. Følgen er $a_n = n(n + 1) = n^2 + n$.

  Vanlig feil: å gi opp når de første differansene ikke er like. Ta én runde til.
- Kontroller formelen med minst ett ledd du ikke brukte da du lagde den.

  En formel som du lager fra noen ledd, er tilpasset nettopp de leddene. Den stemmer derfor alltid for dem. Et ledd du ikke brukte, er en ekte test. Stemmer det også, er formelen trolig riktig. Stemmer det ikke, har du gjort en feil.

  Fremgangsmåte: Lag formelen fra de første leddene. Sett så inn $n$ for et ledd du ikke brukte, og sammenlign med følgen.

  Eksempel: Følgen er $5, 11, 19, 29$. Du har funnet $a_n = n^2 + 3n + 1$ fra de tre første leddene. Sjekk ledd 4:

  $$a_4 = 4^2 + 3 \cdot 4 + 1 = 16 + 12 + 1 = 29$$

  Det stemmer.

  Vanlig feil: å kontrollere med $n = 1$ når du brukte $a_1$ til å lage formelen. Den testen kan ikke avsløre noen feil.
- Figurmønstre: tell hvordan figuren vokser fra én figur til den neste, og koble det til $n$.

  I en figurfølge vokser figuren etter et fast mønster. Se på hva som kommer til fra én figur til den neste. Prøv så å se figur $n$ som deler der $n$ inngår, for eksempel $n$ rader, en side med lengde $n$ eller et kvadrat med $n \cdot n$ ruter.

  Fremgangsmåte:

  1. Tell antall biter i figur 1, 2, 3 og 4.
  2. Finn økningene. Er de like, er mønsteret lineært. Øker de jevnt, er det av andre grad.
  3. Beskriv figur $n$ med $n$, gjerne ved å dele figuren i deler du kan telle.

  Eksempel: En rad med $n$ kvadrater er laget av fyrstikker. Figur 1 trenger 4 fyrstikker, og hvert nytt kvadrat trenger 3 til. Det gir

  $$a_n = 4 + (n - 1) \cdot 3 = 3n + 1$$

  Med figuren: én fyrstikk i starten, og så 3 nye for hvert kvadrat.

  Vanlig feil: å finne økningen, men glemme startfiguren.
- Når du skal finne hvor mange figurer du kan lage av et begrenset antall biter, passer en `while`-løkke.

  Når du har et fast antall biter og lager figur 1, figur 2 og så videre, vet du ikke på forhånd hvor mange figurer du rekker. En `while`-løkke fortsetter så lenge en betingelse er sann. Her er betingelsen at du har nok biter til neste figur.

  Fremgangsmåte:

  1. Start med `igjen` lik antall biter og `n = 0` figurer laget.
  2. Sjekk om `igjen` er minst like stort som antallet figur $n + 1$ trenger.
  3. Er det nok, lager du figuren: øk $n$ med 1, og trekk antallet fra `igjen`.
  4. Når løkka stopper, er $n$ antall figurer, og `igjen` er det som er til overs.

  Eksempel: Du har 60 fyrstikker, og figur $n$ trenger $3n + 1$. Figurene bruker 4, 7, 10, 13 og 16 fyrstikker, til sammen 50. Da er 10 igjen. Figur 6 trenger 19, så du rekker 5 figurer og har 10 fyrstikker til overs.

  Vanlig feil: å trekke fra før du sjekker. Da kan `igjen` bli negativ, og du teller én figur for mye.

## Eksamensoppgaver
### eksamen-3: Formel for en tallfølge
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING
- regel: kvadrattall-og-rektangeltall

#### a)
Ola ser på tallfølgen 3, 7, 13, 21, 31, … og skriver
$$1 \cdot 2 + 1 = 3, \quad 2 \cdot 3 + 1 = 7, \quad 3 \cdot 4 + 1 = 13, \quad 4 \cdot 5 + 1 = 21$$
Bestem tall nummer 8 i følgen.

##### Hint
Følg mønsteret: tall nummer $n$ er $n$ ganger neste tall, pluss 1.

##### Løsning
$$8 \cdot 9 + 1 = 73$$

##### Svar
tall: 73

#### b)
Sett opp en formel for tall nummer $n$ i følgen.

##### Hint
Skriv mønsteret fra a) med $n$ i stedet for tallene.

##### Løsning
$$a_n = n(n + 1) + 1 = n^2 + n + 1$$
Kontroll: $a_5 = 5 \cdot 6 + 1 = 31$.

##### Svar
uttrykk: n^2 + n + 1

### eksamen-4: Figurer av kvadrater
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 4
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: andregradsmonster

#### a)
Noen figurer er satt sammen av små kvadrater etter et fast mønster. Figur 1 har 5 små kvadrater, figur 2 har 11 og figur 3 har 19. Økningen fra én figur til den neste blir 2 større for hver figur. Sett opp en algoritme for et program som skriver ut hvor mange små kvadrater det er i hver av de 20 første figurene.

##### Hint
Økningene er 6, 8, 10, … Når økningen vokser med 2 hver gang, har formelen et $n^2$-ledd. Trekk $n^2$ fra antallet og se hva som blir igjen.

##### Løsning
$5 - 1 = 4$, $11 - 4 = 7$ og $19 - 9 = 10$. Det som blir igjen, øker med 3, så det er $3n + 1$. Figur $n$ har altså $n^2 + 3n + 1$ små kvadrater. Algoritme:
1. La $n$ gå fra 1 til 20.
2. Regn ut $n^2 + 3n + 1$.
3. Skriv ut $n$ og antallet.

##### Svar
tekst

#### b)
Lag programmet.

##### Hint
Bruk en `for`-løkke med `range(1, 21)`.

##### Løsning
```python
for n in range(1, 21):
    print(n, n**2 + 3*n + 1)
```
Programmet skriver ut 5, 11, 19, 29, … og til slutt 461 for figur 20.

##### Svar
tekst

#### c)
Du har 1000 små kvadrater og lager figur 1, figur 2, figur 3 og så videre. Lag et program som finner hvor mange figurer du kan lage, og hvor mange kvadrater du har igjen.

##### Hint
Bruk en `while`-løkke som fortsetter så lenge du har nok kvadrater til neste figur.

##### Løsning
```python
igjen = 1000
n = 0
while igjen >= (n + 1)**2 + 3*(n + 1) + 1:
    n = n + 1
    igjen = igjen - (n**2 + 3*n + 1)
print(n, igjen)
```
Programmet skriver ut 12 og 104. Du kan lage 12 figurer, og 104 kvadrater blir igjen. Figur 13 ville trengt 209.

##### Svar
[antall figurer] tall: 12
[kvadrater igjen] tall: 104

## Øvingsoppgaver
### oving-2: Finn formelen
- nivå: middels
- regel: kvadrattall-og-rektangeltall

#### a)
Finn en formel for ledd nummer $n$ i følgen 4, 9, 16, 25, 36, … og regn ut ledd nummer 10.

##### Hint
Kjenner du igjen tallene? Pass på at ledd nummer 1 er 4.

##### Løsning
Leddene er $2^2, 3^2, 4^2, \ldots$, så
$$a_n = (n + 1)^2, \qquad a_{10} = 11^2 = 121$$

##### Svar
[ledd nummer n] uttrykk: (n + 1)^2
[ledd nummer 10] tall: 121

## Flervalg
### flervalg-1
- regel: lineaert-monster

Hvilken formel gir ledd nummer $n$ i følgen $7, 11, 15, 19, \ldots$?

- [x] $a_n = 4n + 3$
  Riktig. $a_1 = 7$ og $d = 4$ gir $a_n = 7 + (n - 1) \cdot 4 = 4n + 3$. Sjekk: $a_1 = 7$ og $a_4 = 19$.
- [ ] $a_n = 4n + 7$
  Du har brukt $a_1 + n \cdot d$ og telt ett steg for mye. Sjekk med $n = 1$: $4 + 7 = 11$, ikke $7$.
- [ ] $a_n = 7n + 4$
  Du har byttet om første ledd og økningen. Følgen øker med 4 hver gang, så koeffisienten foran $n$ er 4.
- [ ] $a_n = 4n$
  Du har glemt startleddet. $4n$ gir $4, 8, 12, \ldots$, men første ledd er $7$.

### flervalg-2
- regel: lineaert-monster

Hva er ledd nummer 50 i følgen $5, 8, 11, 14, \ldots$?

- [x] $152$
  Riktig. $a_n = 5 + (n - 1) \cdot 3 = 3n + 2$, så $a_{50} = 3 \cdot 50 + 2 = 152$.
- [ ] $155$
  Du har regnet $5 + 50 \cdot 3$. Fra ledd 1 til ledd 50 er det bare 49 steg.
- [ ] $150$
  Du har regnet $50 \cdot 3$ og glemt startleddet. $a_{50} = 5 + 49 \cdot 3 = 152$.
- [ ] $250$
  Du har ganget første ledd med 50. Følgen øker med 3 for hvert ledd, ikke med 5.

### flervalg-3
- regel: lineaert-monster

En rad med $n$ kvadrater er laget av fyrstikker. Figur 1 trenger 4 fyrstikker, og hvert nytt kvadrat trenger 3 til. Hvor mange fyrstikker trenger figur 25?

- [x] $76$
  Riktig. $a_n = 4 + (n - 1) \cdot 3 = 3n + 1$, så $a_{25} = 3 \cdot 25 + 1 = 76$.
- [ ] $75$
  Du har glemt den første fyrstikken. Figur 1 har 4 fyrstikker, og $3 \cdot 1 = 3$.
- [ ] $100$
  Du har gitt hvert kvadrat 4 fyrstikker. Nabokvadratene deler én fyrstikk, så hvert nytt kvadrat trenger bare 3.
- [ ] $79$
  Du har regnet $4 + 25 \cdot 3$ og telt ett steg for mye. Fra figur 1 til figur 25 er det 24 steg.

### flervalg-4
- regel: andregradsmonster

Hvilken formel passer til følgen $3, 8, 15, 24, \ldots$?

- [x] $a_n = n^2 + 2n$
  Riktig. Differansene er $5, 7, 9$, og andre-differansen er $2$, så $p = 1$. Trekker du $n^2$ fra leddene, får du $2, 4, 6, 8$, altså $2n$.
- [ ] $a_n = 5n - 2$
  Du har bare brukt den første differansen. Den passer for ledd 1 og 2, men $a_3 = 13$, ikke $15$. Differansene øker, så formelen er av andre grad.
- [ ] $a_n = 2n^2 + 1$
  Du har satt $p$ lik andre-differansen. $p$ er halvparten av den. Sjekk: $a_2 = 9$, ikke $8$.
- [ ] $a_n = n^2 + 2$
  Den passer bare for første ledd. $a_2 = 6$, ikke $8$. Kontroller med et ledd du ikke brukte.

### flervalg-5
- regel: andregradsmonster

I en tallfølge er andre-differansen konstant lik $6$. Hva er koeffisienten $p$ i $a_n = pn^2 + qn + r$?

- [x] $p = 3$
  Riktig. Andre-differansen er $2p$, så $2p = 6$ og $p = 3$.
- [ ] $p = 6$
  Du har satt $p$ lik andre-differansen. Med $a_n = pn^2 + qn + r$ er andre-differansen $2p$.
- [ ] $p = 12$
  Du har ganget med 2 i stedet for å dele. $2p = 6$ gir $p = 3$.
- [ ] Det kan ikke avgjøres uten første ledd.
  Første ledd trengs for å finne $q$ og $r$, men ikke $p$. $p$ er alltid halvparten av andre-differansen.

### flervalg-6
- regel: kvadrattall-og-rektangeltall

Hvilken formel gir ledd nummer $n$ i følgen $0, 3, 8, 15, 24, \ldots$?

- [x] $a_n = n^2 - 1$
  Riktig. Leddene er kvadrattallene $1, 4, 9, 16, 25$ minus 1. Sjekk: $a_5 = 25 - 1 = 24$.
- [ ] $a_n = (n - 1)^2$
  Det gir $0, 1, 4, 9, \ldots$. Første ledd stemmer, men ikke det andre.
- [ ] $a_n = 3n - 3$
  Du har bare brukt den første differansen. $a_3 = 6$, ikke $8$. Differansene $3, 5, 7, 9$ øker, så formelen er av andre grad.
- [ ] $a_n = n(n + 1) - 2$
  Det gir $0, 4, 10, \ldots$. Følgen er kvadrattall minus 1, ikke rektangeltall minus 2.

### flervalg-7
- regel: kvadrattall-og-rektangeltall

Hva er $1 + 2 + 3 + \cdots + 20$?

- [x] $210$
  Riktig. Trekanttallene er halvparten av rektangeltallene: $\frac{20 \cdot 21}{2} = 210$.
- [ ] $420$
  Det er rektangeltallet $20 \cdot 21$. Summen $1 + 2 + \cdots + n$ er halvparten av det.
- [ ] $400$
  Det er kvadrattallet $20^2$. Summen er $\frac{n(n + 1)}{2}$, ikke $n^2$.
- [ ] $200$
  Du har regnet $\frac{20 \cdot 20}{2}$. Det skal være $n + 1 = 21$ i den ene faktoren.

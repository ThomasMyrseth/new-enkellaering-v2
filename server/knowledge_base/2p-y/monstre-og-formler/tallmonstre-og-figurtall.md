---
tittel: Tallmønstre og figurtall
rekkefølge: 1
---
Et figurmønster vokser etter en fast regel. Ved å telle i figur 1, 2 og 3 og se hvordan figuren er bygd opp, kan du lage en formel for figur $n$ og regne ut antallet i en figur du ikke har tegnet.

## Regler
- **Lineært mønster** (øker med $d$ hver gang, $a_1$ i figur 1): $$a_n = a_1 + (n - 1) \cdot d$$

  Et lineært mønster øker med like mye fra én figur til den neste. $a_n$ er antallet i figur $n$, $a_1$ er antallet i figur 1, og $d$ er økningen hver gang.

  Formelen sier: start med figur 1, og legg til $d$ én gang for hvert steg. Fra figur 1 til figur $n$ er det $n - 1$ steg. Derfor står det $n - 1$ og ikke $n$.

  Eksempel: et mønster av fyrstikker har 7, 10, 13 og 16 fyrstikker. Da er $a_1 = 7$ og $d = 3$:

  $$a_n = 7 + (n - 1) \cdot 3 = 3n + 4$$

  Figur 50 har $3 \cdot 50 + 4 = 154$ fyrstikker. Du kan alltid gange ut og skrive formelen som $d \cdot n$ pluss et fast tall. Det faste tallet er det figur 0 ville hatt.

  Vanlig feil: å bruke $a_1 + n \cdot d$. Da får figur 1 én økning for mye. Sjekk alltid at formelen gir $a_1$ når $n = 1$.
- **Kvadrattall**: $$n^2 = 1, 4, 9, 16, \ldots$$

  Kvadrattallene er antall prikker i et kvadrat med $n$ rader og $n$ prikker i hver rad. Figur $n$ har $n \cdot n = n^2$ prikker.

  For hver ny figur legger du til én rad og én søyle, pluss ett hjørne. Økningen er derfor 3, 5, 7, 9 og så videre. Den vokser med 2 hver gang, og det er typisk for mønstre med $n^2$.

  Eksempel: figur 6 har $6^2 = 36$ prikker. Figur 7 har $7^2 = 49$ prikker, altså $6 + 6 + 1 = 13$ flere.

  Bruk formelen når figuren er et kvadrat eller inneholder et kvadrat. Mange mønstre er et kvadrat pluss noe ekstra, for eksempel et kvadrat med en rad under.

  Vanlig feil: å lese $n^2$ som $2n$. For $n = 6$ er $n^2 = 36$, men $2n = 12$.
- **Rektangeltall**: $$n(n + 1) = 2, 6, 12, 20, \ldots$$

  Rektangeltallene er antall prikker i et rektangel med $n$ rader og $n + 1$ prikker i hver rad. Rektangelet er alltid én prikk bredere enn det er høyt.

  Antallet er rader ganger prikker per rad: $n(n + 1)$. Du kan også se det som et kvadrat med $n^2$ prikker og én ekstra søyle med $n$ prikker. Da blir det $n^2 + n$, som er det samme.

  Eksempel: figur 5 har $5 \cdot 6 = 30$ prikker. Figur 10 har $10 \cdot 11 = 110$ prikker.

  Økningen fra figur til figur er 4, 6, 8, 10 og så videre. Den vokser med 2 hver gang, akkurat som for kvadrattallene. Det viser at også rektangeltallene har et $n^2$-ledd.

  Vanlig feil: å skrive $n \cdot n + 1$. Det gir bare én ekstra prikk, ikke en hel søyle. Sett parentes: $n(n + 1)$.
- **Trekanttall**: $$\frac{n(n + 1)}{2} = 1, 3, 6, 10, \ldots$$

  Trekanttallene er antall prikker i en trekant med 1 prikk i øverste rad, 2 i neste og så videre ned til $n$ i nederste rad. Trekanttall nummer $n$ er altså summen $1 + 2 + 3 + \dots + n$.

  Du ser formelen slik. Legg to like trekanter mot hverandre, den ene opp ned. Da får du et rektangel med $n$ rader og $n + 1$ prikker i hver rad, altså $n(n + 1)$ prikker. Én trekant er halvparten av rektangelet.

  Eksempel: trekanttall nummer 10 er

  $$\frac{10 \cdot 11}{2} = 55$$

  Sjekk: $1 + 2 + 3 + \dots + 10 = 55$. Økningen fra figur til figur er 2, 3, 4, 5 og så videre, altså én mer hver gang.

  Bruk formelen når ting er stablet i en trekant, eller når du skal legge sammen alle tall fra 1 til $n$.

  Vanlig feil: å glemme å dele på 2. Da får du rektangeltallene i stedet.

## Nøkkelpunkter
- Se på hvordan figuren er bygd: et kvadrat, et rektangel, rader og søyler. Beskriv delene med $n$.

  Det blir lettere å finne en formel når du ser figuren som deler du kjenner. Se etter kvadrater, rektangler, rader og søyler. Beskriv hver del med $n$, og legg sammen.

  Slik gjør du det. Se på figur 1, 2 og 3. Finn en del som vokser på samme måte i alle figurene. Skriv hvor mange rader og søyler den har, uttrykt med $n$. Gjør det samme med resten av figuren, og legg sammen delene.

  Eksempel: figur $n$ er et rektangel med $n$ rader og $n + 3$ søyler, og over det ligger én rad med $n$ prikker. Rektangelet gir $n(n + 3)$ prikker, og raden gir $n$. Til sammen er det

  $$n(n + 3) + n = n^2 + 4n$$

  Figur 2 har $2 \cdot 5 + 2 = 12$ prikker. Fordelen er at du kan begrunne formelen, ikke bare gjette den ut fra tallene.

  Vanlig feil: å telle de samme prikkene to ganger, for eksempel et hjørne som hører til både en rad og en søyle.
- Lik økning hver gang gir et lineært uttrykk. Økende økning tyder på et ledd med $n^2$.

  Ser du på differansene mellom figurene, kan du ofte avgjøre hvilken type formel du trenger. Er økningen lik hver gang, er mønsteret lineært. Øker økningen med like mye hver gang, har formelen et ledd med $n^2$.

  Et lineært uttrykk vokser med det samme tallet for hvert steg. Et kvadrat vokser mer for hver figur, fordi den nye raden og søylen blir lengre og lengre.

  Slik gjør du det. Skriv antallene på en linje. Regn ut differansene mellom tallene som følger etter hverandre. Er de ulike, regner du ut differansene mellom differansene.

  Eksempel: 5, 8, 11, 14 har differansen 3 hver gang. Formelen er lineær: $3n + 2$. Mønsteret 3, 7, 13, 21, 31 har differansene 4, 6, 8, 10. De øker med 2, så det er et $n^2$-ledd. Formelen er $n^2 + n + 1$.

  Tips: øker differansene med 2, er leddet $n^2$. Øker de med 4, er det $2n^2$.

  Vanlig feil: å anta at mønsteret er lineært etter å ha sett bare to figurer. Du trenger minst tre.
- Kontroller formelen ved å sette inn $n = 1, 2, 3$ og sammenligne med figurene.

  En formel kan se riktig ut og likevel være feil. Den raskeste kontrollen er å sette inn $n = 1$, $n = 2$ og $n = 3$ og sammenligne med antallene du har talt i figurene. Stemmer alle tre, er formelen trolig riktig.

  Hvorfor tre verdier? To verdier kan alltid passe med en lineær formel. Den tredje viser om formelen også fanger opp at økningen endrer seg.

  Eksempel: du tror at mønsteret 3, 7, 13 har formelen $4n - 1$. Sjekk: $4 \cdot 1 - 1 = 3$ og $4 \cdot 2 - 1 = 7$. Det stemmer så langt. Men $4 \cdot 3 - 1 = 11$, ikke 13, så formelen er feil. Formelen $n^2 + n + 1$ gir 3, 7 og 13, og den passer.

  Vanlig feil: å kontrollere bare med $n = 1$. Mange feil formler gir riktig svar for den første figuren.
- Når noen ruter har en annen farge, finn ofte totalen først og trekk fra den andre fargen.

  Når en figur har to farger, er det ofte lettere å telle alle rutene enn å telle én farge direkte. Den andre fargen er gjerne en enkel del, som én rad eller et indre kvadrat. Da finner du det du søker som totalen minus den andre fargen.

  Slik gjør du det. Finn en formel for totalen, ofte bredde ganger høyde. Finn en formel for den enkle fargen. Trekk fra, og forenkle.

  Eksempel: figur $n$ er et kvadrat med $n + 2$ ruter i hver retning. Rutene langs kanten er blå, og resten er hvite. De hvite danner et kvadrat med $n$ ruter i hver retning. Antall blå er

  $$(n + 2)^2 - n^2$$

  For figur 3 blir det $5^2 - 3^2 = 25 - 9 = 16$ blå ruter. Sjekk: kanten rundt et kvadrat på 5 ganger 5 ruter har $4 \cdot 5 - 4 = 16$ ruter.

  Vanlig feil: å telle hjørnerutene to ganger når du teller kanten direkte. Med total minus resten slipper du det problemet.
- Se figuren [Figurtall](kb:2p-y/monstre-og-formler/figur/figurtall) for et mønster du kan bla gjennom.

  Figuren viser mønsteret fra eksamensoppgaven: et kvadrat med $n \cdot n$ sirkler og en rad med $n + 2$ sirkler under. Kvadratet er lyst gult, og raden under er mørkere gul. Under figuren står regnestykket for figuren du har valgt.

  Slik bruker du den. Dra i glideren fra $n = 1$ til $n = 10$. Se at kvadratet får én ny rad og én ny søyle, mens raden under får én sirkel til. Sammenlign med formelen $n^2 + n + 2$: kvadratet gir $n^2$, og raden gir $n + 2$.

  Eksempel: med $n = 5$ viser figuren $5 \cdot 5 + 7 = 32$ sirkler. Med $n = 6$ blir det $6 \cdot 6 + 8 = 44$.

  Tips: prøv å lage formelen selv før du åpner figuren. Bruk den deretter til å kontrollere svaret for flere verdier av $n$.

## Eksamensoppgaver
### eksamen-1: Kvadrat med en ekstra rad
- eksamen: 2P-Y vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v24-LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: kvadrattall

#### a)
Figurene er laget av små sirkler. Figur $n$ består av et kvadrat med $n$ rader og $n$ sirkler i hver rad, og under kvadratet ligger én rad med $n + 2$ sirkler. Figur 1 har 4 sirkler, figur 2 har 8 og figur 3 har 14. Hvor mange sirkler er det i figur 4 og i figur 9?

##### Hint
Tell kvadratet og den nederste raden hver for seg.

##### Løsning
Figur 4: $4 \cdot 4 + (4 + 2) = 16 + 6 = 22$ sirkler.

Figur 9: $9 \cdot 9 + (9 + 2) = 81 + 11 = 92$ sirkler.

##### Svar
[figur 4] tall: 22
[figur 9] tall: 92

#### b)
Beskriv mønsteret, og finn et uttrykk for antall sirkler i figur $n$.

##### Hint
Kvadratet har $n^2$ sirkler. Hvor mange ligger i raden under?

##### Løsning
Kvadratet vokser med én rad og én søyle for hver figur, og den nederste raden får én sirkel mer for hver figur.
$$S(n) = n^2 + (n + 2) = n^2 + n + 2$$
Kontroll: $S(1) = 4$, $S(2) = 8$ og $S(3) = 14$.

### eksamen-2: Grønne og hvite kvadrater
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 6
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING
- regel: lineaert-monster

#### a)
Figur $n$ er et rektangel av små kvadrater. Det er $2n + 1$ kvadrater i bredden og $n + 2$ i høyden. I nest nederste rad er alle kvadratene unntatt de to ytterste hvite. Alle de andre kvadratene er grønne. Hvor mange grønne kvadrater er det i figur 5?

##### Hint
Finn antall kvadrater totalt og antall hvite i figur 5.

##### Løsning
Figur 5 er $11 \cdot 7 = 77$ kvadrater. Nest nederste rad har 11 kvadrater, og $11 - 2 = 9$ av dem er hvite.
$$77 - 9 = 68$$
Det er 68 grønne kvadrater i figur 5.

##### Svar
tall: 68

#### b)
Lag en formel for antall hvite kvadrater i figur $n$.

##### Hint
Raden har $2n + 1$ kvadrater, og to av dem er grønne.

##### Løsning
$$H(n) = (2n + 1) - 2 = 2n - 1$$

##### Svar
uttrykk: 2n - 1

#### c)
Lag en formel for antall grønne kvadrater i figur $n$.

##### Hint
Totalt antall minus hvite.

##### Løsning
$$G(n) = (2n + 1)(n + 2) - (2n - 1) = 2n^2 + 5n + 2 - 2n + 1 = 2n^2 + 3n + 3$$
Kontroll: $G(1) = 8$, $G(2) = 17$ og $G(5) = 68$.

##### Svar
uttrykk: 2n^2 + 3n + 3

## Øvingsoppgaver
### oving-1: Fyrstikkmønster
- nivå: lett
- regel: lineaert-monster

#### a)
Et mønster av fyrstikker har 5, 9, 13 og 17 fyrstikker i figur 1 til 4. Finn en formel for figur $n$, og regn ut antallet i figur 20.

##### Hint
Hvor mange fyrstikker kommer til hver gang?

##### Løsning
Det kommer 4 fyrstikker til hver gang:
$$F(n) = 5 + (n - 1) \cdot 4 = 4n + 1$$
$$F(20) = 4 \cdot 20 + 1 = 81$$

##### Svar
[formel] uttrykk: 4n + 1
[figur 20] tall: 81

## Flervalg
### flervalg-1
- regel: lineaert-monster

Et mønster har 6, 11, 16 og 21 klosser i figur 1 til 4. Hvilken formel gir antall klosser i figur $n$?

- [x] $a_n = 5n + 1$
  Riktig. $a_1 = 6$ og $d = 5$, så $a_n = 6 + (n - 1) \cdot 5 = 5n + 1$. Sjekk: $a_1 = 6$.
- [ ] $a_n = 5n + 6$
  Du har brukt $a_1 + n \cdot d$. Da får figur 1 én økning for mye: $5 + 6 = 11$. Bruk $n - 1$ steg.
- [ ] $a_n = 6n + 5$
  Du har byttet om startverdien og økningen. Økningen er 5, så formelen har $5n$.
- [ ] $a_n = 5n$
  Du har glemt det faste tallet. $5 \cdot 1 = 5$, men figur 1 har 6 klosser.

### flervalg-2
- regel: lineaert-monster

Mønsteret har 6, 11, 16, 21, … klosser. Hvor mange klosser er det i figur 30?

- [x] 151
  Riktig. $a_{30} = 6 + (30 - 1) \cdot 5 = 6 + 145 = 151$.
- [ ] 156
  Du har regnet $6 + 30 \cdot 5$. Fra figur 1 til figur 30 er det bare 29 steg.
- [ ] 180
  Du har regnet $6 \cdot 30$. Mønsteret øker med 5 for hver figur, ikke med 6.
- [ ] 150
  Du har regnet $5 \cdot 30$ og glemt det faste tallet. Formelen er $5n + 1$, så svaret er 151.

### flervalg-3
- regel: kvadrattall

Figur $n$ er et kvadrat med $n$ rader og $n$ prikker i hver rad. Hvor mange prikker har figur 7?

- [x] 49
  Riktig. $7^2 = 7 \cdot 7 = 49$.
- [ ] 14
  Du har regnet $2 \cdot 7$. $n^2$ betyr $n \cdot n$, ikke $2n$.
- [ ] 13
  13 er økningen fra figur 6 til figur 7, $49 - 36$. Antallet i figur 7 er $7^2 = 49$.
- [ ] 64
  Det er $8^2$, altså figur 8. Figur 7 har $7^2 = 49$ prikker.

### flervalg-4
- regel: rektangeltall

Figur $n$ er et rektangel med $n$ rader og $n + 1$ prikker i hver rad. Hvor mange prikker har figur 6?

- [x] 42
  Riktig. $n(n + 1) = 6 \cdot 7 = 42$.
- [ ] 37
  Du har regnet $6 \cdot 6 + 1$. Det gir bare én ekstra prikk. Sett parentes: $6 \cdot (6 + 1)$.
- [ ] 21
  Du har delt på 2. Det gir trekanttallet. Rektangelet har $6 \cdot 7 = 42$ prikker.
- [ ] 36
  Det er kvadrattallet $6^2$. Rektangelet har én søyle til, så det er $6 \cdot 7$.

### flervalg-5
- regel: trekanttall

Hva er trekanttall nummer 8?

- [x] 36
  Riktig. $\frac{8 \cdot 9}{2} = \frac{72}{2} = 36$. Sjekk: $1 + 2 + \dots + 8 = 36$.
- [ ] 72
  Du har glemt å dele på 2. Da får du rektangeltallet $8 \cdot 9$.
- [ ] 32
  Du har regnet $\frac{8 \cdot 8}{2}$. Formelen er $\frac{n(n + 1)}{2}$, så det er $\frac{8 \cdot 9}{2}$.
- [ ] 28
  Du har regnet $\frac{7 \cdot 8}{2}$, som er trekanttall nummer 7. For nummer 8 er det $\frac{8 \cdot 9}{2}$.

### flervalg-6
- regel: trekanttall

Bokser stables i en trekant: 1 boks øverst, 2 i neste rad og så videre ned til 12 i nederste rad. Hvor mange bokser er det?

- [x] 78
  Riktig. $1 + 2 + \dots + 12 = \frac{12 \cdot 13}{2} = 78$.
- [ ] 156
  Du har glemt å dele på 2. $12 \cdot 13$ er to like trekanter lagt sammen.
- [ ] 72
  Du har regnet $\frac{12 \cdot 12}{2}$. Formelen er $\frac{n(n + 1)}{2}$, så det er $\frac{12 \cdot 13}{2}$.
- [ ] 66
  Du har regnet $\frac{11 \cdot 12}{2}$. Den nederste raden har 12 bokser, så $n = 12$.

### flervalg-7
- regel: rektangeltall

Et mønster har 2, 6, 12 og 20 prikker i figur 1 til 4. Hvilken formel passer?

- [x] $n(n + 1)$
  Riktig. $1 \cdot 2 = 2$, $2 \cdot 3 = 6$, $3 \cdot 4 = 12$ og $4 \cdot 5 = 20$.
- [ ] $n^2 + 1$
  Den gir 2, 5, 10, 17. Rektangelet har en hel ekstra søyle, altså $n^2 + n$.
- [ ] $4n - 2$
  Den passer bare for de to første figurene. Økningen er 4, 6, 8, så mønsteret er ikke lineært.
- [ ] $\frac{n(n + 1)}{2}$
  Det er trekanttallene, 1, 3, 6, 10. Her skal du ikke dele på 2.

### flervalg-8
- regel: lineaert-monster

Et mønster har 4, 7 og 10 fyrstikker i figur 1 til 3. Hvilken formel passer?

- [x] $3n + 1$
  Riktig. Den gir $4$, $7$ og $10$. $a_1 = 4$ og $d = 3$, så $4 + (n - 1) \cdot 3 = 3n + 1$.
- [ ] $4n$
  Den gir riktig svar for figur 1, men $4 \cdot 2 = 8$ for figur 2. Sjekk med flere enn én figur.
- [ ] $n^2 + 3$
  Den gir 4 og 7, men $3^2 + 3 = 12$ for figur 3. Mønsteret øker med 3 hver gang, så det er lineært.
- [ ] $3n + 4$
  Du har brukt $a_1 + n \cdot d$. Da gir figur 1 hele $7$. Bruk $n - 1$ steg: $4 + (n - 1) \cdot 3$.

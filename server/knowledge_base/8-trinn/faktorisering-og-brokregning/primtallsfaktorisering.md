---
tittel: Primtall og primtallsfaktorisering
rekkefølge: 1
---
Et primtall er et helt tall større enn 1 som bare kan deles på 1 og seg selv. Alle andre hele tall større enn 1 kan skrives som et produkt av primtall på nøyaktig én måte.

## Regler
- **Primtall** (bare delelig med 1 og seg selv): $$2,\ 3,\ 5,\ 7,\ 11,\ 13,\ 17,\ 19,\ 23,\ \ldots$$

  Et primtall har nøyaktig to delere: $1$ og tallet selv. Tenk deg at du skal legge et antall knapper i et rektangel med like mange i hver rad. $12$ knapper kan ligge som $3 \cdot 4$ eller $2 \cdot 6$. $7$ knapper kan bare ligge på én lang rad. Derfor er $7$ et primtall, mens $12$ ikke er det.

  Tall som ikke er primtall, kalles sammensatte tall. De kan deles opp i mindre faktorer. Primtallene er byggeklossene som alle andre hele tall er laget av.

  Eksempel: Er $13$ et primtall? Verken $2$ eller $3$ går opp, og $4 \cdot 4 = 16$ er allerede større enn $13$. Så $13$ er et primtall. Tallet $15$ er ikke et primtall, fordi $15 = 3 \cdot 5$.

  Vanlig feil: å tro at alle oddetall er primtall. $9 = 3 \cdot 3$, $15 = 3 \cdot 5$ og $21 = 3 \cdot 7$ er oddetall, men ikke primtall.
- **Primtallsfaktorisering** (skriv tallet som et produkt av primtall): $$360 = 2 \cdot 2 \cdot 2 \cdot 3 \cdot 3 \cdot 5 = 2^3 \cdot 3^2 \cdot 5$$

  Å primtallsfaktorisere betyr å skrive et tall som et produkt der alle faktorene er primtall. Hvert helt tall større enn $1$ har bare én slik faktorisering. Rekkefølgen kan variere, men faktorene er alltid de samme.

  Faktoriseringen viser hva tallet er bygd av. Den gjør det lett å forkorte brøker og finne fellesnevner.

  Du finner den ved å dele på primtall om og om igjen. $360$ deles på $2$ tre ganger: $180$, $90$ og $45$. Så deles $45$ på $3$ to ganger: $15$ og $5$. Til slutt er $5$ et primtall. Faktorene er $2, 2, 2, 3, 3$ og $5$.

  Eksempel: Faktoriser $150$.

  $$150 = 2 \cdot 75 = 2 \cdot 3 \cdot 25 = 2 \cdot 3 \cdot 5 \cdot 5 = 2 \cdot 3 \cdot 5^2$$

  Vanlig feil: å stoppe for tidlig. $360 = 2 \cdot 2 \cdot 2 \cdot 45$ er ikke ferdig, fordi $45$ ikke er et primtall.
- **Delelig med 3** (tverrsummen er delelig med 3): $$2451: \quad 2 + 4 + 5 + 1 = 12 \;\Rightarrow\; 2451 = 3 \cdot 817$$

  Tverrsummen er summen av sifrene i et tall. Er tverrsummen delelig med $3$, er tallet også delelig med $3$. Da slipper du å dele hele tallet for å sjekke.

  Hvorfor virker det? $10 = 9 + 1$, $100 = 99 + 1$ og $1000 = 999 + 1$. Tallene $9$, $99$ og $999$ er alle delelige med $3$. Hvert siffer gir derfor bare «sin egen verdi» til overs. Til sammen er det som blir til overs, nettopp tverrsummen.

  Eksempel: Er $471$ delelig med $3$? Tverrsummen er $4 + 7 + 1 = 12$, og $12$ er delelig med $3$. Altså er $471 = 3 \cdot 157$. Tallet $472$ har tverrsum $13$, så det er ikke delelig med $3$.

  Regelen virker også for $9$: er tverrsummen delelig med $9$, er tallet delelig med $9$.

  Vanlig feil: å bruke tverrsummen for å sjekke delelighet med $2$, $4$ eller $5$. Det virker ikke. Der ser du på de siste sifrene i stedet.
- **Delelig med 2 og 5** (se på siste siffer): $$2 \text{ når siste siffer er partall} \qquad 5 \text{ når siste siffer er } 0 \text{ eller } 5$$

  For å sjekke om et tall er delelig med $2$ eller $5$, holder det å se på det siste sifferet. Er det et partall ($0$, $2$, $4$, $6$ eller $8$), er tallet delelig med $2$. Er det $0$ eller $5$, er tallet delelig med $5$.

  Hvorfor? Del tallet i tiere og det siste sifferet. $3478$ er $3470 + 8$. Alle hele tiere er delelige med både $2$ og $5$, fordi $10 = 2 \cdot 5$. Derfor er det bare det siste sifferet som avgjør.

  Eksempel: $3478$ slutter på $8$. Det er delelig med $2$, men ikke med $5$. $2035$ slutter på $5$, så det er delelig med $5$: $2035 = 5 \cdot 407$. Det er ikke delelig med $2$. $1270$ slutter på $0$, så det er delelig med både $2$ og $5$, altså med $10$.

  Vanlig feil: å se på det første sifferet eller på tverrsummen. Bare det siste sifferet teller for $2$ og $5$.

## Nøkkelpunkter
- Bruk et faktortre, eller del med det minste primtallet som går opp, om og om igjen.

  Det finnes to vanlige metoder. Begge gir samme svar.

  Faktortre: Skriv tallet øverst. Del det i to faktorer, for eksempel $180 = 10 \cdot 18$. Fortsett å dele hver faktor som ikke er et primtall. Når alle grenene ender i primtall, er du ferdig. For $180$ får du $10 = 2 \cdot 5$, $18 = 2 \cdot 9$ og $9 = 3 \cdot 3$. Primtallene i endene er $2, 5, 2, 3$ og $3$.

  Deletrapp: Del med det minste primtallet som går opp. Gjenta med svaret til du kommer til $1$. Primtallene til høyre er faktorene:

  $$\begin{array}{r|l} 180 & 2 \\ 90 & 2 \\ 45 & 3 \\ 15 & 3 \\ 5 & 5 \\ 1 & \end{array}$$

  Begge metodene gir $180 = 2^2 \cdot 3^2 \cdot 5$.

  Deletrappen er grei når du vil være systematisk. Faktortreet er raskt når du ser en lett oppdeling.

  Vanlig feil: å stoppe en gren ved $9$ eller $15$, som ikke er primtall. Sjekk hver ende.
- 1 er ikke et primtall. 2 er det eneste primtallet som er et partall.

  Et primtall skal ha nøyaktig to ulike delere. Tallet $1$ har bare én deler, nemlig $1$. Derfor er $1$ ikke et primtall.

  Det er også en praktisk grunn. Hvis $1$ var et primtall, kunne du skrive $6 = 2 \cdot 3 = 1 \cdot 2 \cdot 3 = 1 \cdot 1 \cdot 2 \cdot 3$. Da ville ikke faktoriseringen vært entydig lenger.

  $2$ er et primtall, fordi bare $1$ og $2$ går opp i det. Alle andre partall kan deles på $2$. De har derfor minst tre delere: $1$, $2$ og tallet selv. Da er de ikke primtall.

  Eksempel: $4 = 2 \cdot 2$, $18 = 2 \cdot 9$ og $100 = 2 \cdot 50$. Ser du et partall større enn $2$, vet du med en gang at det ikke er et primtall.

  Vanlig feil: å tro at $2$ ikke er et primtall fordi det er et partall. Eller å ta med $1$ i en primtallsfaktorisering.
- Sjekk faktoriseringen ved å gange faktorene sammen igjen.

  En faktorisering er en omskriving av tallet. Ganger du faktorene sammen, skal du få tilbake tallet du startet med. Det er en rask måte å finne feil på.

  Gjør det i to steg. Gang sammen alle faktorene. Sjekk så at hver faktor er et primtall.

  Eksempel: Du har funnet $180 = 2^2 \cdot 3^2 \cdot 5$. Gang sammen:

  $$2^2 \cdot 3^2 \cdot 5 = 4 \cdot 9 \cdot 5 = 180$$

  Det stemmer, og $2$, $3$ og $5$ er primtall. Hadde du skrevet $2 \cdot 3 \cdot 3 \cdot 5$, ville produktet blitt $90$. Da vet du at du mangler en $2$-er.

  Tips: Velg en lur rekkefølge når du ganger. $4 \cdot 5 = 20$ og $20 \cdot 9 = 180$ er lettere enn $4 \cdot 9 \cdot 5$ fra venstre.
- Skriv svaret med potenser: $2 \cdot 2 \cdot 2 \cdot 3 \cdot 3 \cdot 5 = 2^3 \cdot 3^2 \cdot 5$.

  En potens er en kort måte å skrive gjentatt ganging. $2 \cdot 2 \cdot 2 = 2^3$, der eksponenten $3$ sier hvor mange ganger $2$ er ganget med seg selv. Faktoriseringen blir kortere, og det blir lettere å sammenligne tall.

  Gjør det slik. Skriv primtallene i stigende rekkefølge. Tell hvor mange det er av hvert primtall. Skriv antallet som eksponent. Et primtall som bare er med én gang, skrives uten eksponent.

  Eksempel:

  $$2 \cdot 2 \cdot 3 \cdot 3 \cdot 3 \cdot 7 = 2^2 \cdot 3^3 \cdot 7$$

  Sjekk: $4 \cdot 27 \cdot 7 = 756$.

  Vanlig feil: å blande $2^3$ og $2 \cdot 3$. $2^3 = 2 \cdot 2 \cdot 2 = 8$, mens $2 \cdot 3 = 6$.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Finn primtallene
- nivå: lett
- regel: primtall, delelig-med-3

#### a)
Hvilke av tallene $1$, $21$, $29$, $33$, $37$ og $51$ er primtall?

##### Hint
Prøv å dele hvert tall på 2, 3, 5 og 7. Husk regelen om tverrsum for 3.

##### Løsning
$1$ er ikke et primtall. $21 = 3 \cdot 7$, $33 = 3 \cdot 11$ og $51 = 3 \cdot 17$. Bare $29$ og $37$ er primtall.

##### Svar
løsninger: 29; 37

### oving-2: Faktoriser
- nivå: middels
- regel: primtallsfaktorisering

#### a)
Primtallsfaktoriser $84$ og $180$.

##### Hint
Del med 2 så lenge det går, så med 3, så med 5 og 7.

##### Løsning
$$84 = 2 \cdot 42 = 2 \cdot 2 \cdot 21 = 2 \cdot 2 \cdot 3 \cdot 7 = 2^2 \cdot 3 \cdot 7$$
$$180 = 2 \cdot 90 = 2 \cdot 2 \cdot 45 = 2 \cdot 2 \cdot 3 \cdot 3 \cdot 5 = 2^2 \cdot 3^2 \cdot 5$$

## Flervalg
### flervalg-1
- regel: primtall

Hvilket av tallene er et primtall?

- [x] $53$
  Riktig. Verken $2$, $3$, $5$ eller $7$ går opp i $53$, og $8 \cdot 8 = 64$ er større enn $53$. Da finnes det ingen andre delere.
- [ ] $51$
  $51 = 3 \cdot 17$. Tverrsummen er $6$, så $3$ går opp. Ikke alle oddetall er primtall.
- [ ] $57$
  $57 = 3 \cdot 19$. Tverrsummen er $12$, så $3$ går opp.
- [ ] $91$
  $91 = 7 \cdot 13$. Husk å teste $7$ også, ikke bare $2$, $3$ og $5$.

### flervalg-2
- regel: primtall

Hvor mange primtall er det fra $1$ til $20$?

- [x] $8$
  Riktig. Primtallene er $2, 3, 5, 7, 11, 13, 17$ og $19$.
- [ ] $9$
  Du har tatt med $1$. Et primtall har nøyaktig to ulike delere, og $1$ har bare én.
- [ ] $7$
  Du har glemt $2$. $2$ er et primtall, fordi bare $1$ og $2$ går opp. Det er det eneste primtallet som er et partall.
- [ ] $10$
  Du har telt alle oddetallene fra $1$ til $19$. Ikke alle oddetall er primtall: $1$, $9$ og $15$ er ikke det. Og $2$ er et primtall.

### flervalg-3
- regel: primtallsfaktorisering

Hva er primtallsfaktoriseringen av $72$?

- [x] $2^3 \cdot 3^2$
  Riktig. $72 = 2 \cdot 36 = 2 \cdot 2 \cdot 18 = 2 \cdot 2 \cdot 2 \cdot 9 = 2^3 \cdot 3^2$. Sjekk: $8 \cdot 9 = 72$.
- [ ] $2^3 \cdot 9$
  Du har stoppet for tidlig. $9$ er ikke et primtall, fordi $9 = 3 \cdot 3$.
- [ ] $2^2 \cdot 3^2$
  Du mangler en $2$-er. Sjekk ved å gange: $4 \cdot 9 = 36$, ikke $72$.
- [ ] $2^3 \cdot 3$
  Du mangler en $3$-er. Sjekk ved å gange: $8 \cdot 3 = 24$, ikke $72$.

### flervalg-4
- regel: primtallsfaktorisering

Hvilket tall har primtallsfaktoriseringen $2^3 \cdot 3 \cdot 5$?

- [x] $120$
  Riktig. $2^3 = 8$, og $8 \cdot 3 \cdot 5 = 120$.
- [ ] $90$
  Du har lest $2^3$ som $2 \cdot 3$. Da får du $2 \cdot 3 \cdot 3 \cdot 5 = 90$. Men $2^3 = 2 \cdot 2 \cdot 2 = 8$.
- [ ] $30$
  Du har glemt eksponenten og regnet $2 \cdot 3 \cdot 5$. $2^3$ betyr tre $2$-ere.
- [ ] $16$
  Du har lagt sammen $8 + 3 + 5$. Faktorene skal ganges: $8 \cdot 3 \cdot 5 = 120$.

### flervalg-5
- regel: delelig-med-3

Tallet $52\square$ mangler det siste sifferet. Hvilket siffer gjør tallet delelig med $3$?

- [x] $2$
  Riktig. $522$ har tverrsum $5 + 2 + 2 = 9$, og $9$ er delelig med $3$. Altså er $522 = 3 \cdot 174$.
- [ ] $3$
  Det hjelper ikke at tallet slutter på $3$. $523$ har tverrsum $10$, som ikke er delelig med $3$.
- [ ] $0$
  $520$ har tverrsum $7$, som ikke er delelig med $3$. For $3$ er det tverrsummen som teller, ikke det siste sifferet.
- [ ] $1$
  $521$ har tverrsum $8$, som ikke er delelig med $3$.

### flervalg-6
- regel: delelig-med-3

Hvilket tall er delelig med $3$?

- [x] $4572$
  Riktig. Tverrsummen er $4 + 5 + 7 + 2 = 18$, og $18$ er delelig med $3$. $4572 = 3 \cdot 1524$.
- [ ] $3125$
  Det første sifferet avgjør ikke. Tverrsummen er $3 + 1 + 2 + 5 = 11$, som ikke er delelig med $3$.
- [ ] $2573$
  Det siste sifferet avgjør ikke for $3$. Tverrsummen er $17$, som ikke er delelig med $3$.
- [ ] $1003$
  Tverrsummen er $1 + 0 + 0 + 3 = 4$, som ikke er delelig med $3$.

### flervalg-7
- regel: delelig-med-2-og-5

Hvilket tall er delelig med både $2$ og $5$?

- [x] $1270$
  Riktig. Det slutter på $0$. Da er det delelig med både $2$ og $5$, altså med $10$.
- [ ] $2035$
  Det slutter på $5$, så det er delelig med $5$. Men $5$ er ikke et partall, så det er ikke delelig med $2$.
- [ ] $3478$
  Det slutter på $8$, så det er delelig med $2$. Men for $5$ må det siste sifferet være $0$ eller $5$.
- [ ] $5102$
  Det første sifferet er $5$, men det er det siste sifferet som teller. $2$ til slutt gir delelig med $2$, men ikke med $5$.

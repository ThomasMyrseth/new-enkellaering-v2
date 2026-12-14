---
tittel: Tallmønstre
rekkefølge: 1
---
Et tallmønster er en følge av tall som er laget etter en regel. Eleven skal finne regelen, beskrive den med egne ord og skrive en formel for ledd nummer $n$.

## Regler
- **Fast differanse $d$** (lineært mønster): $$a_n = a_1 + (n - 1) \cdot d$$

  I et lineært mønster legger du til det samme tallet $d$ hver gang. $d$ kalles differansen. $a_n$ betyr ledd nummer $n$, og $a_1$ er det første leddet. Formelen gir et hvilket som helst ledd uten at du må skrive opp alle leddene før.

  Hvorfor står det $n - 1$? Tenk på en trapp. Fra trinn $1$ til trinn $5$ går du bare $4$ steg. På samme måte legger du til $d$ bare $n - 1$ ganger for å komme fra ledd $1$ til ledd $n$.

  Eksempel: Mønsteret $7, 12, 17, 22, \ldots$ har $a_1 = 7$ og $d = 5$. Ledd nummer $10$ er

  $$a_{10} = 7 + (10 - 1) \cdot 5 = 7 + 45 = 52$$

  Formelen kan forenkles til $a_n = 7 + 5n - 5 = 5n + 2$.

  Vanlig feil: å gange $d$ med $n$ i stedet for $n - 1$. Da blir $a_{10} = 7 + 10 \cdot 5 = 57$, som er ett steg for langt.
- **Kvadrattall**: $$1,\ 4,\ 9,\ 16,\ \ldots \qquad a_n = n^2$$

  Kvadrattallene er tallene du får når du ganger et tall med seg selv: $1 \cdot 1$, $2 \cdot 2$, $3 \cdot 3$ og så videre. Navnet kommer fra kvadrater av prikker. Med $n$ prikker langs hver side får du $n \cdot n = n^2$ prikker.

  Differansene mellom naboledd er $3, 5, 7, 9, \ldots$, altså oddetallene. Differansen er ikke lik hver gang, så mønsteret er ikke lineært. Fra ett kvadrat til det neste legger du til en ny rad og en ny kolonne, og de blir lengre og lengre.

  Eksempel: Kvadrattall nummer $12$ er

  $$a_{12} = 12^2 = 144$$

  Er $50$ et kvadrattall? $7^2 = 49$ og $8^2 = 64$, så $50$ ligger mellom to kvadrattall. Det er ikke et kvadrattall.

  Vanlig feil: å regne $n^2$ som $2 \cdot n$. Kvadrattall nummer $5$ er $5 \cdot 5 = 25$, ikke $10$.
- **Trekanttall**: $$1,\ 3,\ 6,\ 10,\ \ldots \qquad a_n = \frac{n(n + 1)}{2}$$

  Trekanttallene er antall prikker i en trekant der første rad har $1$ prikk, neste rad $2$, neste $3$ og så videre. Trekanttall nummer $n$ er altså $1 + 2 + \ldots + n$.

  Hvorfor formelen? Ta to like trekanter og legg den ene opp ned inntil den andre. Da får du et rektangel med $n$ rader og $n + 1$ prikker i hver rad. Rektangelet har $n(n + 1)$ prikker, og trekanten er halvparten.

  Eksempel: Trekanttall nummer $4$ er $\frac{4 \cdot 5}{2} = 10$, og $1 + 2 + 3 + 4 = 10$. Nummer $10$ er

  $$a_{10} = \frac{10 \cdot 11}{2} = 55$$

  Trekanttall dukker opp i hverdagen. $10$ personer hilser på hverandre én gang hver. Den første hilser på $9$, den neste på $8$ nye, og så videre. Det blir $9 + 8 + \ldots + 1 = \frac{9 \cdot 10}{2} = 45$ håndtrykk.

  Vanlig feil: å glemme å dele på $2$. Da får du rektangelet, ikke trekanten.
- **Fast faktor $k$** (hvert ledd ganges med $k$): $$a_n = a_1 \cdot k^{n-1}$$

  I et slikt mønster ganger du med det samme tallet $k$ hver gang. $a_1$ er det første leddet. For å komme til ledd nummer $n$ ganger du med $k$ i alt $n - 1$ ganger. Det er derfor det står $k^{n-1}$.

  Du kjenner igjen mønsteret ved at forholdet mellom naboledd er likt. Deler du et ledd på leddet før, får du $k$ hver gang.

  Eksempel: $3, 6, 12, 24, \ldots$ har $a_1 = 3$ og $k = 2$, fordi $\frac{6}{3} = 2$. Formelen er $a_n = 3 \cdot 2^{n-1}$. Ledd nummer $6$ er

  $$a_6 = 3 \cdot 2^5 = 3 \cdot 32 = 96$$

  Det stemmer med mønsteret: $48$ og så $96$.

  Vanlig feil: å bruke $k^n$ i stedet for $k^{n-1}$. Da får du $3 \cdot 2^6 = 192$, som er ett ledd for langt. En annen feil er å se etter lik differanse. Her er differansene $3, 6, 12$, og de er ikke like.

## Nøkkelpunkter
- Se på differansen mellom naboledd. Er den lik hver gang, er mønsteret lineært.

  Differansen mellom naboledd er hvor mye du må legge til for å komme fra ett ledd til det neste. Den avslører hva slags mønster du har.

  Gjør det i to steg. Trekk hvert ledd fra leddet etter. Skriv differansene på en egen rad og se på dem.

  Er differansen lik hver gang, er mønsteret lineært. $5, 9, 13, 17$ gir differansene $4, 4, 4$.

  Øker differansene med like mye hver gang, ligner mønsteret på kvadrattall eller trekanttall. $1, 4, 9, 16$ gir $3, 5, 7$. Differansene øker med $2$ hver gang.

  Dobles differansene, har mønsteret en fast faktor. $3, 6, 12, 24$ gir $3, 6, 12$.

  Eksempel: $2, 5, 8, 11, 14$ gir

  $$5 - 2 = 3 \qquad 8 - 5 = 3 \qquad 11 - 8 = 3 \qquad 14 - 11 = 3$$

  Differansen er alltid $3$, så mønsteret er lineært.
- Beskriv først med egne ord («legg til 4 hver gang»), så med en formel.

  Det er lettere å se et mønster med ord enn å skrive en formel med en gang. Ord beskriver steget fra ett ledd til det neste. En formel gir ledd nummer $n$ direkte, så du kan finne ledd nummer $100$ uten å skrive opp alle leddene før.

  Gjør det i tre steg. Si hvor mønsteret starter. Si hva som skjer fra ett ledd til det neste. Skriv formelen.

  Eksempel: $7, 12, 17, 22, \ldots$ Med ord: «Start på $7$ og legg til $5$ hver gang.» Steget er $5$, så formelen har $5n$. Femgangen gir $5, 10, 15, 20$. Mønsteret ligger $2$ over, så

  $$a_n = 5n + 2$$

  Nå kan du finne ledd nummer $100$ med en gang: $5 \cdot 100 + 2 = 502$.

  Vanlig feil: å stoppe ved beskrivelsen med ord. Den er fin for å finne de neste leddene, men tungvint for ledd langt ute.
- Sjekk formelen på minst to ledd du allerede kjenner.

  En formel kan passe for ett ledd ved en tilfeldighet. Derfor sjekker du den på minst to ledd du allerede kjenner. Passer begge, er det svært sannsynlig at formelen er riktig.

  Gjør det slik. Sett inn $n = 1$ og sammenlign med det første leddet. Sett inn en større $n$, for eksempel $n = 4$, og sammenlign med det leddet.

  Eksempel: Formelen $a_n = 4n + 1$ for $5, 9, 13, 17$:

  $$a_1 = 4 \cdot 1 + 1 = 5 \qquad a_4 = 4 \cdot 4 + 1 = 17$$

  Begge stemmer.

  Formelen $a_n = n + 4$ gir $a_1 = 5$, som stemmer. Men $a_2 = 6$, og ledd nummer $2$ er $9$. Uten den andre sjekken ville du ikke sett feilen.
- Vanlig feil: å skrive $a_n = n + 4$ for mønsteret $5, 9, 13, 17$. Differansen 4 skal ganges med $n$, så formelen er $a_n = 4n + 1$.

  Formelen $a_n = n + 4$ øker bare med $1$ for hvert ledd, fordi $n$ øker med $1$. Mønsteret $5, 9, 13, 17$ øker med $4$. Differansen må derfor stå foran $n$ som en faktor, ikke som et tall som legges til.

  Gjør det i tre steg. Finn differansen $d$. Skriv $d \cdot n$. Sammenlign med mønsteret og juster med et tall.

  For $5, 9, 13, 17$ er $d = 4$. Firegangen gir $4, 8, 12, 16$. Mønsteret ligger $1$ over, så $a_n = 4n + 1$.

  Eksempel: $2, 9, 16, 23, \ldots$ har $d = 7$. Syvgangen gir $7, 14, 21, 28$. Mønsteret ligger $5$ under, så

  $$a_n = 7n - 5$$

  Sjekk: $a_1 = 7 - 5 = 2$ og $a_4 = 28 - 5 = 23$. Det stemmer.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Fortsett mønsteret
- nivå: lett

#### a)
Finn de to neste tallene i hvert mønster, og beskriv regelen med ord: $$7,\ 12,\ 17,\ 22,\ \ldots \qquad 3,\ 6,\ 12,\ 24,\ \ldots$$

##### Hint
Se på hva som skjer fra ett tall til det neste: legges det til, eller ganges det?

##### Løsning
Det første mønsteret øker med 5 hver gang: $27$ og $32$.
Det andre mønsteret dobles hver gang: $48$ og $96$.

### oving-2: Formel for et lineært mønster
- nivå: middels

#### a)
Finn en formel for ledd nummer $n$ i mønsteret $5, 9, 13, 17, \ldots$

##### Hint
Differansen er 4. Sammenlign mønsteret med 4-gangen: $4, 8, 12, 16$.

##### Løsning
Hvert ledd er én mer enn 4-gangen, så $$a_n = 4n + 1$$
Kontroll: $a_1 = 5$ og $a_4 = 17$.

#### b)
Hva er ledd nummer 50?

##### Hint
Sett inn $n = 50$ i formelen.

##### Løsning
$$a_{50} = 4 \cdot 50 + 1 = 201$$

#### c)
Er 98 med i mønsteret?

##### Hint
Løs ligningen $4n + 1 = 98$. Må $n$ være et helt tall?

##### Løsning
$$4n + 1 = 98 \;\Rightarrow\; 4n = 97 \;\Rightarrow\; n = 24{,}25$$
$n$ er ikke et helt tall, så 98 er ikke med i mønsteret. Alle tallene i mønsteret gir rest 1 når de deles på 4, men 98 gir rest 2.

### oving-3: Trekanttall
- nivå: vanskelig

#### a)
Trekanttallene er $1, 3, 6, 10, 15, \ldots$ Beskriv med egne ord hvordan mønsteret vokser, og finn trekanttall nummer 20.

##### Hint
Se på differansene: $2, 3, 4, 5, \ldots$ Bruk formelen for trekanttall.

##### Løsning
Fra trekanttall nummer $n - 1$ til nummer $n$ legger vi til $n$. Trekanttall nummer $n$ er altså $1 + 2 + \ldots + n$.
$$a_{20} = \frac{20 \cdot 21}{2} = 210$$

#### b)
Regn ut $1 + 3$, $3 + 6$ og $6 + 10$. Hva legger du merke til? Vis at det alltid gjelder.

##### Hint
Svarene er kvadrattall. Legg sammen formlene for trekanttall nummer $n$ og nummer $n + 1$.

##### Løsning
$1 + 3 = 4 = 2^2$, $3 + 6 = 9 = 3^2$ og $6 + 10 = 16 = 4^2$. Summen av to naboledd er et kvadrattall:
$$\frac{n(n + 1)}{2} + \frac{(n + 1)(n + 2)}{2} = \frac{(n + 1)(n + n + 2)}{2} = \frac{(n + 1) \cdot 2(n + 1)}{2} = (n + 1)^2$$

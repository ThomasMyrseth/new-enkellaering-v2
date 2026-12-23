---
tittel: Identitet, likning, uttrykk og funksjon
rekkefølge: 2
---
Et algebraisk uttrykk har ingen likhetstegn. En likning er sann bare for noen verdier av $x$, mens en identitet er sann for alle. En funksjon er en regel som gir én verdi $f(x)$ for hver $x$ i definisjonsmengden.

## Regler
- **Algebraisk uttrykk** (kan forenkles, ikke løses): $$2x^2 - 3x + 1$$

  Et algebraisk uttrykk består av tall, bokstaver og regneoperasjoner, men har ikke likhetstegn. Det påstår ingenting, så det har heller ingen løsning. Du kan forenkle det, faktorisere det eller regne ut verdien for en gitt $x$.

  Eksempel: Uttrykket kan faktoriseres:

  $$2x^2 - 3x + 1 = (2x - 1)(x - 1)$$

  Sjekk ved å multiplisere ut: $2x^2 - 2x - x + 1 = 2x^2 - 3x + 1$. For $x = 3$ har uttrykket verdien $2 \cdot 9 - 9 + 1 = 10$.

  Vanlig feil: å sette uttrykket lik null og «løse» det når oppgaven bare ber deg forenkle eller faktorisere. Står det ikke noe likhetstegn, skal du ikke finne noen $x$.
- **Likning** (sann for noen $x$): $$2x - 3 = 5 \quad\Leftrightarrow\quad x = 4$$

  En likning sier at to uttrykk er like. Det stemmer bare for noen verdier av $x$, og de kalles løsningene. Å løse likningen betyr å finne alle disse verdiene. Hvert steg skal gi en ekvivalent likning, altså en med nøyaktig de samme løsningene. Derfor står det $\Leftrightarrow$.

  Eksempel: Legg til 3 på begge sider, og del så på 2:

  $$2x - 3 = 5 \;\Leftrightarrow\; 2x = 8 \;\Leftrightarrow\; x = 4$$

  Sett prøve: $2 \cdot 4 - 3 = 5$. Det stemmer.

  En likning kan også ha ingen løsning, som $x + 1 = x$, eller flere løsninger, som $x^2 = 4$.

  Vanlig feil: å dele på et uttrykk som kan være null. Deler du $x^2 = 3x$ på $x$, får du bare $x = 3$ og mister løsningen $x = 0$.
- **Identitet** (sann for alle $x$): $$x^2 - 9 = (x + 3)(x - 3)$$

  En identitet er en likhet som er sann for alle verdier av variabelen. De to sidene er samme uttrykk, bare skrevet på ulike måter. Du viser en identitet ved å regne om den ene siden til den andre, ikke ved å «løse» den.

  Her er høyre side konjugatsetningen:

  $$(x + 3)(x - 3) = x^2 - 3x + 3x - 9 = x^2 - 9$$

  Eksempel: Sjekk med $x = 5$. Venstre side gir $25 - 9 = 16$, og høyre side gir $8 \cdot 2 = 16$. Med $x = -1$ får du $-8$ på begge sider.

  Bruk identiteter til å forenkle, faktorisere og skrive om uttrykk. Kvadratsetningene er de viktigste.

  Vanlig feil: å tro at noen tall som stemmer, beviser en identitet. Innsetting kan bare avsløre at noe ikke er en identitet. Beviset er omregningen.
- **Funksjon** (én verdi for hver $x$): $$f(x) = 2x^2 - 3x + 1$$

  En funksjon er en regel som gir nøyaktig én verdi $f(x)$ for hver $x$ i definisjonsmengden. Tenk på den som en maskin: $x$ går inn, og $f(x)$ kommer ut. Grafen er alle punktene $(x, f(x))$.

  Uttrykket er det samme som i den første regelen. Forskjellen er at du nå bruker det som en regel. Du kan regne ut verdier, tegne grafen og løse likninger som $f(x) = 0$.

  Eksempel:

  $$f(2) = 2 \cdot 2^2 - 3 \cdot 2 + 1 = 8 - 6 + 1 = 3$$

  Grafen går altså gjennom punktet $(2, 3)$. Likningen $f(x) = 0$ har løsningene $x = \frac{1}{2}$ og $x = 1$, som er nullpunktene til $f$.

  Vanlig feil: å skrive $-1^2$ i stedet for $(-1)^2$. Det første er $-1$, det andre er $1$. Riktig er $f(-1) = 2 \cdot (-1)^2 - 3 \cdot (-1) + 1 = 6$.
- **Like polynomer** (identitet mellom polynomer): $$a_2x^2 + a_1x + a_0 = b_2x^2 + b_1x + b_0 \text{ for alle } x \quad\Leftrightarrow\quad a_2 = b_2,\ a_1 = b_1,\ a_0 = b_0$$

  To polynomer er like for alle $x$ bare når koeffisientene er like ledd for ledd. Det gjelder for polynomer av alle grader.

  Hvorfor: Flytt alt over på én side. Da får du $(a_2 - b_2)x^2 + (a_1 - b_1)x + (a_0 - b_0) = 0$ for alle $x$. Et andregradspolynom som ikke er null overalt, har høyst to nullpunkter. Det kan altså ikke være null for alle $x$. Derfor må hver koeffisient være $0$.

  Bruk regelen når en oppgave sier «bestem konstantene slik at likheten blir en identitet».

  Eksempel: Bestem $a$ og $b$ slik at $(x + a)^2 = x^2 + 6x + b$. Venstre side er $x^2 + 2ax + a^2$. Sammenlign:

  $$2a = 6 \;\Rightarrow\; a = 3, \qquad b = a^2 = 9$$

  Vanlig feil: å sette inn bare én verdi for $x$. Det gir én likning, men du har flere ukjente. Sammenlign heller koeffisientene.

## Nøkkelpunkter
- Et CAS-verktøy svarer «true» eller $x = x$ når du ber det løse en identitet. Det betyr at alle $x$ er løsninger.

  Når CAS løser en likning, forenkler det begge sider. Er likheten en identitet, blir sidene helt like. Da står det igjen noe som $x = x$ eller $0 = 0$, og CAS svarer «true». Det betyr at likheten er sann uansett hva $x$ er. Alle tall er altså løsninger.

  Svarer CAS «false» eller gir en tom løsningsmengde, finnes det ingen løsning. Gir det konkrete verdier, er det en vanlig likning.

  Eksempel: $(x - 3)^2 = x^2 - 6x + 9$ gir $x = x$ i CAS, fordi høyre side er venstre side multiplisert ut. Til sammenligning gir $(x - 3)^2 = x^2 + 9$ svaret $x = 0$:

  $$x^2 - 6x + 9 = x^2 + 9 \;\Leftrightarrow\; -6x = 0 \;\Leftrightarrow\; x = 0$$

  Vanlig feil: å tro at $x = x$ betyr at CAS ikke fant noe svar. Svaret er tvert imot at alle $x$ er løsninger.
- For å bestemme konstanter som gjør en likning til en identitet: multipliser ut og sammenlign koeffisientene ledd for ledd.

  Skal likheten være en identitet, må de to sidene være samme polynom. Da må koeffisientene foran $x^2$, koeffisientene foran $x$ og konstantleddene være like hver for seg. Hver potens av $x$ gir én likning.

  Fremgangsmåte:

  1. Multipliser ut siden med konstantene.
  2. Samle leddene etter potenser av $x$.
  3. Sett koeffisientene like, ett ledd om gangen.
  4. Løs likningene, gjerne fra den høyeste potensen og nedover.

  Eksempel: Bestem $a$, $b$ og $c$ slik at $2(x + b)^2 + c = ax^2 + 8x + 5$. Venstre side er $2x^2 + 4bx + 2b^2 + c$:

  $$a = 2, \qquad 4b = 8 \;\Rightarrow\; b = 2, \qquad 2b^2 + c = 5 \;\Rightarrow\; c = -3$$

  Vanlig feil: å glemme konstantleddet som kommer fra kvadratet, her $2b^2$.
- Når én faktor er kjent, kan du bruke [polynomdivisjon](kb:1t/polynomdivisjon/polynomdivisjon) for å finne resten av faktoriseringen.

  Vet du at $(x - a)$ er en faktor i et polynom, går divisjonen med $(x - a)$ opp. Kvotienten har én grad lavere enn polynomet. Er kvotienten et andregradsuttrykk, kan du faktorisere det videre med nullpunktene.

  Ofte finner du en faktor ved å prøve små hele tall. Er $P(a) = 0$, er $(x - a)$ en faktor.

  Eksempel: $P(x) = x^3 - 2x^2 - 5x + 6$ har $P(1) = 1 - 2 - 5 + 6 = 0$, så $(x - 1)$ er en faktor.

  $$(x^3 - 2x^2 - 5x + 6) : (x - 1) = x^2 - x - 6 = (x - 3)(x + 2)$$

  Altså er $P(x) = (x - 1)(x - 3)(x + 2)$.

  Vanlig feil: å stoppe etter divisjonen. Oppgaven ber som regel om full faktorisering, så faktoriser kvotienten også.
- Vis forskjellen med samme uttrykk: $x^2 - 9$ (uttrykk), $x^2 - 9 = 0$ (likning), $x^2 - 9 = (x + 3)(x - 3)$ (identitet), $f(x) = x^2 - 9$ (funksjon).

  De fire begrepene ser like ut, men betyr ulike ting. Med samme uttrykk blir forskjellen tydelig.

  $x^2 - 9$ er et uttrykk. Det har ingen løsning, men kan faktoriseres eller regnes ut for en gitt $x$. $x^2 - 9 = 0$ er en likning. Den er sann bare for $x = 3$ og $x = -3$. $x^2 - 9 = (x + 3)(x - 3)$ er en identitet. Den er sann for alle $x$. $f(x) = x^2 - 9$ er en funksjon. Den gir én verdi for hver $x$, for eksempel $f(4) = 7$, og den har en graf.

  Begrepene henger sammen. Løsningene av likningen $x^2 - 9 = 0$ er nullpunktene til $f$. Identiteten gjør dem lette å finne, fordi et produkt er null når en av faktorene er null.

  Eksempel: Får du spørsmålet «Hva er forskjellen på en likning og en identitet?», svarer du med ett eksempel på hver. Si for hvilke $x$ hver av dem er sann.

  Vanlig feil: å kalle alt med likhetstegn en likning.

## Eksamensoppgaver
### eksamen-3: Bestem konstanter i en identitet
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING
- regel: like-polynomer

#### a)
Bestem $a$, $b$ og $c$ slik at $$a(x - b)^2 = 3x^2 - 12x + c$$ blir en identitet.

##### Hint
Multipliser ut venstre side med andre kvadratsetning, og sammenlign koeffisientene foran $x^2$, foran $x$ og konstantleddet.

##### Løsning
$$a(x - b)^2 = ax^2 - 2abx + ab^2$$
Sammenligning med $3x^2 - 12x + c$ gir
$$a = 3, \qquad -2ab = -12 \;\Rightarrow\; b = 2, \qquad c = ab^2 = 3 \cdot 4 = 12$$

##### Svar
[a] tall: 3
[b] tall: 2
[c] tall: 12

### eksamen-4: Faktoriser et tredjegradspolynom som identitet
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING
- regel: identitet, like-polynomer

#### a)
Gitt likningen $$x^3 + 2x^2 - 5x - 6 = (x + 1)(x + a)(x - b)$$ Bestem $a$ og $b$ slik at likningen blir en identitet.

##### Hint
Del venstre side på $(x + 1)$ med polynomdivisjon, og faktoriser kvotienten.

##### Løsning
$$(x^3 + 2x^2 - 5x - 6) : (x + 1) = x^2 + x - 6$$
$$x^2 + x - 6 = (x + 3)(x - 2)$$
Altså er $x^3 + 2x^2 - 5x - 6 = (x + 1)(x + 3)(x - 2)$, så $a = 3$ og $b = 2$.

##### Svar
[a] tall: 3
[b] tall: 2

### eksamen-5: Forklar hva en identitet er
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 6
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: identitet

#### a)
Mia skriver $(x - 3)^2 = x^2 - 6x + 9$ inn i et CAS-verktøy og ber det løse likningen. Svaret blir $x = x$. Ta utgangspunkt i dette og forklar Mia hva en identitet er.

##### Hint
Hvilke verdier av $x$ gjør at $x = x$ er sant?

##### Løsning
$x = x$ er sant for alle $x$. CAS sier altså at alle tall er løsninger. En identitet er en likhet mellom to uttrykk som er sann for alle verdier av variabelen. Her er høyre side bare venstre side multiplisert ut med andre kvadratsetning. Til sammenligning har likningen $(x - 3)^2 = 0$ bare løsningen $x = 3$.

##### Svar
tekst

## Øvingsoppgaver
### oving-3: Identitet eller likning?
- nivå: middels
- regel: likning, identitet

#### a)
Avgjør om $(x + 1)^2 = x^2 + 1$ er en identitet eller en likning. Løs den hvis det er en likning.

##### Hint
Multipliser ut venstre side og sammenlign.

##### Løsning
$(x + 1)^2 = x^2 + 2x + 1$. Likheten blir $x^2 + 2x + 1 = x^2 + 1$, altså $2x = 0$. Den er bare sann for $x = 0$, så det er en likning med løsningen $x = 0$.

##### Svar
løsninger: 0

#### b)
Avgjør om $(x + 2)^2 - (x - 2)^2 = 8x$ er en identitet eller en likning.

##### Hint
Multipliser ut begge kvadratene.

##### Løsning
$$(x + 2)^2 - (x - 2)^2 = (x^2 + 4x + 4) - (x^2 - 4x + 4) = 8x$$
Venstre side er lik høyre side for alle $x$, så det er en identitet.

##### Svar
tekst

### oving-4: Fullstendig kvadrat og minste verdi
- nivå: vanskelig
- regel: like-polynomer

#### a)
Bestem $a$, $b$ og $c$ slik at $$2x^2 + 12x + 7 = a(x + b)^2 + c$$ er en identitet.

##### Hint
Multipliser ut høyre side og sammenlign koeffisientene.

##### Løsning
$$a(x + b)^2 + c = ax^2 + 2abx + ab^2 + c$$
$$a = 2, \qquad 2ab = 12 \;\Rightarrow\; b = 3, \qquad ab^2 + c = 7 \;\Rightarrow\; 18 + c = 7 \;\Rightarrow\; c = -11$$
$$2x^2 + 12x + 7 = 2(x + 3)^2 - 11$$

##### Svar
[a] tall: 2
[b] tall: 3
[c] tall: -11

#### b)
Bruk svaret i a) til å finne den minste verdien uttrykket $2x^2 + 12x + 7$ kan ha.

##### Hint
Hva er den minste verdien $(x + 3)^2$ kan ha?

##### Løsning
$(x + 3)^2 \geq 0$, med likhet når $x = -3$. Den minste verdien er derfor $2 \cdot 0 - 11 = -11$, når $x = -3$.

##### Svar
tall: -11

## Flervalg
### flervalg-1
- regel: algebraisk-uttrykk

Hvilket av disse er et algebraisk uttrykk, og ikke en likning, en identitet eller en funksjon?

- [x] $x^2 - 9$
  Riktig. Det har ikke noe likhetstegn. Du kan forenkle eller faktorisere det, men ikke løse det.
- [ ] $x^2 - 9 = 0$
  Dette er en likning. Den er sann bare for $x = 3$ og $x = -3$.
- [ ] $x^2 - 9 = (x + 3)(x - 3)$
  Dette er en identitet. Den er sann for alle $x$, fordi høyre side er konjugatsetningen.
- [ ] $f(x) = x^2 - 9$
  Dette er en funksjon. Den gir én verdi for hver $x$, for eksempel $f(4) = 7$.

### flervalg-2
- regel: likning

Løs likningen $x^2 = 3x$.

- [x] $x = 0$ eller $x = 3$
  Riktig. $x^2 - 3x = 0$ gir $x(x - 3) = 0$, så $x = 0$ eller $x = 3$.
- [ ] $x = 3$
  Du har delt på $x$ og mistet løsningen $x = 0$. Sjekk: $0^2 = 3 \cdot 0$ stemmer.
- [ ] $x = -\sqrt{3}$ eller $x = \sqrt{3}$
  Det er løsningene av $x^2 = 3$. Her står det $3x$ på høyre side, ikke $3$.
- [ ] $x = 0$ eller $x = -3$
  Fortegnsfeil. $x - 3 = 0$ gir $x = 3$. Sjekk: $(-3)^2 = 9$, mens $3 \cdot (-3) = -9$.

### flervalg-3
- regel: identitet

Hvilken av likhetene er en identitet?

- [x] $(x + 3)^2 = x^2 + 6x + 9$
  Riktig. Første kvadratsetning gir $(x + 3)^2 = x^2 + 2 \cdot 3 \cdot x + 3^2 = x^2 + 6x + 9$ for alle $x$.
- [ ] $(x + 3)^2 = x^2 + 9$
  Du har glemt det doble produktet $6x$. Likheten gir $6x = 0$, så den er en likning som bare stemmer for $x = 0$.
- [ ] $(x - 3)^2 = x^2 - 6x - 9$
  Det siste leddet er $(-3)^2 = +9$. Likheten gir $9 = -9$, som aldri stemmer.
- [ ] $(x + 3)(x - 3) = x^2 + 9$
  Konjugatsetningen gir $x^2 - 9$. Likheten gir $-9 = 9$, som aldri stemmer.

### flervalg-4
- regel: identitet

Mia ber et CAS-verktøy løse $(x - 3)^2 = x^2 - 6x + 9$. Svaret blir $x = x$. Hva betyr det?

- [x] Alle tall er løsninger, fordi likheten er en identitet.
  Riktig. Høyre side er venstre side multiplisert ut. $x = x$ er sant for alle $x$.
- [ ] CAS fant ingen løsning.
  Ingen løsning ville gitt «false» eller en tom løsningsmengde. $x = x$ betyr tvert imot at alle $x$ er løsninger.
- [ ] Likningen har bare løsningen $x = 3$.
  Det er løsningen av $(x - 3)^2 = 0$. Her er høyre side $x^2 - 6x + 9$, som er det samme uttrykket.
- [ ] Likningen har bare løsningen $x = 0$.
  Det er svaret CAS gir for $(x - 3)^2 = x^2 + 9$. Her er høyre side $x^2 - 6x + 9$, og da stemmer alle $x$. Sjekk med $x = 1$: $(1 - 3)^2 = 4$ og $1 - 6 + 9 = 4$.

### flervalg-5
- regel: funksjon

Funksjonen $f$ er gitt ved $f(x) = 2x^2 - 3x + 1$. Hva er $f(-1)$?

- [x] $6$
  Riktig. $f(-1) = 2 \cdot (-1)^2 - 3 \cdot (-1) + 1 = 2 + 3 + 1 = 6$.
- [ ] $2$
  Du har regnet $-1^2 = -1$. Med parentes er $(-1)^2 = 1$, så det første leddet er $2$, ikke $-2$.
- [ ] $0$
  Du har mistet fortegnet i det midterste leddet. $-3 \cdot (-1) = +3$, ikke $-3$.
- [ ] $8$
  Du har regnet $(2 \cdot (-1))^2 = 4$. Kvadratet gjelder bare $x$: $2 \cdot (-1)^2 = 2 \cdot 1 = 2$.

### flervalg-6
- regel: like-polynomer

Bestem $a$ og $b$ slik at $(x + a)^2 = x^2 + 10x + b$ blir en identitet.

- [x] $a = 5$ og $b = 25$
  Riktig. $(x + a)^2 = x^2 + 2ax + a^2$. Sammenligning gir $2a = 10$, så $a = 5$, og $b = a^2 = 25$.
- [ ] $a = 10$ og $b = 100$
  Du har glemt 2-tallet i det doble produktet. Leddet med $x$ er $2ax$, så $2a = 10$.
- [ ] $a = 5$ og $b = 5$
  Konstantleddet på venstre side er $a^2$, ikke $a$. Da er $b = 5^2 = 25$.
- [ ] $a = -5$ og $b = 25$
  Fortegnsfeil. $(x - 5)^2 = x^2 - 10x + 25$ har $-10x$, men høyre side har $+10x$.

### flervalg-7
- regel: like-polynomer

Bestem $a$, $b$ og $c$ slik at $2(x + b)^2 + c = ax^2 + 12x + 11$ blir en identitet.

- [x] $a = 2$, $b = 3$ og $c = -7$
  Riktig. Venstre side er $2x^2 + 4bx + 2b^2 + c$. Det gir $a = 2$, $4b = 12$ så $b = 3$, og $2 \cdot 9 + c = 11$ så $c = -7$.
- [ ] $a = 2$, $b = 3$ og $c = 2$
  Du har glemt å gange $b^2$ med 2. Konstantleddet er $2b^2 + c = 18 + c$, ikke $9 + c$.
- [ ] $a = 2$, $b = 3$ og $c = 11$
  Du har glemt konstantleddet $2b^2$ som kommer fra kvadratet. Det er $2b^2 + c$ som skal være lik $11$.
- [ ] $a = 2$, $b = 6$ og $c = -61$
  Leddet med $x$ er $2 \cdot 2bx = 4bx$, ikke $2bx$. Da er $4b = 12$ og $b = 3$.

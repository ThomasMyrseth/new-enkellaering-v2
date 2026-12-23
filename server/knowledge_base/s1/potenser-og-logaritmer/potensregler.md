---
tittel: Potensregler
rekkefølge: 1
---
En potens $a^n$ er grunntallet $a$ multiplisert med seg selv $n$ ganger. Reglene under gjelder også for negative og rasjonale eksponenter.

## Regler
- **Produkt med samme grunntall**: $$a^m \cdot a^n = a^{m + n}$$

  Når du ganger to potenser med samme grunntall $a$, legger du sammen eksponentene. $a^m$ er $m$ faktorer $a$, og $a^n$ er $n$ faktorer $a$. Til sammen blir det $m + n$ faktorer, altså $a^{m + n}$.

  Eksempel: $2^3 \cdot 2^4 = 2^{3 + 4} = 2^7 = 128$. Kontroll: $8 \cdot 16 = 128$.

  Med bokstaver: $x^2 \cdot x^5 = x^7$. Regelen gjelder også for negative eksponenter, for eksempel $x^5 \cdot x^{-2} = x^3$.

  Vanlig feil: å gange eksponentene og skrive $x^2 \cdot x^5 = x^{10}$. En annen feil er å gange grunntallene: $2^3 \cdot 2^4$ er ikke $4^7$. Regelen gjelder bare når grunntallet er det samme. $2^3 \cdot 3^4$ kan ikke slås sammen på denne måten.
- **Brøk med samme grunntall** ($a \neq 0$): $$\frac{a^m}{a^n} = a^{m - n}$$

  Når du deler to potenser med samme grunntall, trekker du eksponenten i nevneren fra eksponenten i telleren. Grunnen er at like faktorer i teller og nevner kan forkortes. I $\frac{a^m}{a^n}$ forsvinner $n$ faktorer $a$, og $m - n$ faktorer blir igjen.

  Kravet $a \neq 0$ kommer av at vi ikke kan dele på null.

  Eksempel: $\frac{5^6}{5^4} = 5^{6 - 4} = 5^2 = 25$.

  Blir differansen negativ, får du en negativ eksponent: $\frac{x^2}{x^5} = x^{2 - 5} = x^{-3} = \frac{1}{x^3}$.

  Vanlig feil: å dele eksponentene og skrive $\frac{x^6}{x^2} = x^3$. Riktig er $x^{6 - 2} = x^4$. Pass også på fortegnet når nevneren har negativ eksponent: $\frac{a}{a^{-1}} = a^{1 - (-1)} = a^2$.
- **Potens av en potens**: $$\left(a^m\right)^n = a^{m \cdot n}$$

  Når en potens opphøyes i en ny eksponent, ganger du eksponentene. $\left(a^m\right)^n$ betyr $n$ faktorer $a^m$. Hver av dem har $m$ faktorer $a$, så til sammen blir det $m \cdot n$ faktorer.

  Eksempel: $\left(2^3\right)^2 = 2^{3 \cdot 2} = 2^6 = 64$. Kontroll: $8^2 = 64$.

  Regelen gjelder også for negative eksponenter: $\left(x^{-2}\right)^3 = x^{-6}$.

  Bruk den når du skal forenkle en parentes med eksponent utenfor, som $\left(ab^{-1}\right)^{-3}$ i eksamensoppgaven. Der blir eksponenten $-1 \cdot (-3) = 3$ for $b$.

  Vanlig feil: å legge sammen eksponentene og skrive $\left(x^3\right)^2 = x^5$. Det er produktregelen, som gjelder for $x^3 \cdot x^2$. Ved potens av en potens skal eksponentene ganges.
- **Potens av et produkt**: $$(a \cdot b)^n = a^n \cdot b^n$$

  En eksponent utenfor en parentes gjelder for hver faktor inne i parentesen. $(a \cdot b)^n$ er $n$ faktorer $a \cdot b$. Vi kan bytte om rekkefølgen og samle alle $a$-ene og alle $b$-ene for seg. Da får vi $a^n \cdot b^n$.

  Eksempel: $(2 \cdot 5)^3 = 10^3 = 1000$, og $2^3 \cdot 5^3 = 8 \cdot 125 = 1000$.

  Med bokstaver: $(3x)^2 = 3^2 \cdot x^2 = 9x^2$. Har parentesen potenser inni, bruker du også regelen for potens av en potens: $\left(3a^2b\right)^2 = 9a^4b^2$.

  Det samme gjelder for en brøk: $\left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}$.

  Vanlig feil: å bruke regelen på en sum. $(a + b)^2$ er ikke $a^2 + b^2$. Regelen gjelder bare for produkter og brøker, ikke for ledd som legges sammen.
- **Null og negativ eksponent** ($a \neq 0$): $$a^0 = 1, \qquad a^{-n} = \frac{1}{a^n}$$

  Disse to definisjonene sørger for at brøkregelen alltid virker. Deler vi en potens på seg selv, får vi 1. Med brøkregelen får vi også

  $$\frac{a^n}{a^n} = a^{n - n} = a^0$$

  Derfor må $a^0 = 1$. På samme måte er $a^{-n} = a^{0 - n} = \frac{a^0}{a^n} = \frac{1}{a^n}$. En negativ eksponent betyr altså «én delt på».

  Kravet $a \neq 0$ trengs fordi vi ikke kan dele på null.

  Eksempel: $5^0 = 1$ og $2^{-3} = \frac{1}{2^3} = \frac{1}{8} = 0{,}125$.

  Vanlig feil: å tro at en negativ eksponent gir et negativt tall, for eksempel $2^{-3} = -8$. Svaret er positivt, bare mindre enn 1. En annen feil er $a^0 = 0$. Husk at $a^0 = 1$ for alle $a \neq 0$.
- **Rasjonal eksponent** ($a > 0$): $$a^{\frac{1}{n}} = \sqrt[n]{a}$$

  Eksponenten $\frac{1}{n}$ betyr $n$-te rot. Grunnen ser du med regelen for potens av en potens:

  $$\left(a^{\frac{1}{n}}\right)^n = a^{\frac{1}{n} \cdot n} = a^1 = a$$

  $a^{\frac{1}{n}}$ er altså tallet som gir $a$ når det opphøyes i $n$. Det er nettopp $\sqrt[n]{a}$. Kravet $a > 0$ sikrer at roten finnes, for eksempel har $\sqrt{-4}$ ingen reell verdi.

  Eksempel: $8^{\frac{1}{3}} = \sqrt[3]{8} = 2$, og $27^{\frac{2}{3}} = \left(27^{\frac{1}{3}}\right)^2 = 3^2 = 9$.

  Bruk regelen når du skal finne en årlig vekstfaktor. Øker en verdi med faktoren $1{,}21$ på to år, er den årlige vekstfaktoren $1{,}21^{\frac{1}{2}} = 1{,}1$. Det er en vekst på 10 % per år.

  Vanlig feil: å tro at $a^{\frac{1}{2}} = \frac{a}{2}$. For eksempel er $16^{\frac{1}{2}} = 4$, ikke 8.

## Nøkkelpunkter
- Samle like grunntall og bruk én regel om gangen. Skriv mellomregningene på del 1.

  Store potensuttrykk blir oversiktlige når du tar ett steg om gangen. Hvert steg bruker bare én regel. Da er det lett å se hvor en eventuell feil oppstår. På del 1 har du ingen hjelpemidler, og mellomregningene viser hvordan du har tenkt.

  Gjør det i denne rekkefølgen:

  1. Regn ut parentesene med potens av et produkt og potens av en potens.
  2. Samle like grunntall i telleren og i nevneren med produktregelen.
  3. Del med brøkregelen, ett grunntall om gangen.
  4. Skriv svaret uten negative eksponenter.

  Eksempel: Forenkle $\frac{\left(2x^2\right)^3 \cdot x^{-1}}{4x^3}$.

  Parentesen gir $\left(2x^2\right)^3 = 8x^6$. Telleren blir $8x^6 \cdot x^{-1} = 8x^5$. Til slutt deler du tall med tall og $x$ med $x$:

  $$\frac{8x^5}{4x^3} = 2x^{5 - 3} = 2x^2$$
- Vanlig feil: $(2a)^3 = 2a^3$. Riktig er $(2a)^3 = 8a^3$.

  Eksponenten utenfor parentesen gjelder for alt inne i parentesen, også tallet. Skriver du $2a^3$, er det bare $a$ som er opphøyd i tredje. Det er derfor $(2a)^3$ og $2a^3$ er forskjellige uttrykk.

  Skriv det ut for å se det:

  $$(2a)^3 = 2a \cdot 2a \cdot 2a = 2 \cdot 2 \cdot 2 \cdot a \cdot a \cdot a = 8a^3$$

  Raskere går det med regelen for potens av et produkt: $(2a)^3 = 2^3 \cdot a^3 = 8a^3$.

  Eksempel: $(-3x)^2 = (-3)^2 \cdot x^2 = 9x^2$, mens $-3x^2$ er noe annet.

  Tips: test svaret med et tall. Sett $a = 1$. Da er $(2 \cdot 1)^3 = 8$, men $2 \cdot 1^3 = 2$. Siden svarene er ulike, kan ikke $(2a)^3$ være lik $2a^3$.
- Negative eksponenter flyttes over eller under brøkstreken: $\frac{1}{b^{-3}} = b^3$.

  En faktor med negativ eksponent kan flyttes til den andre siden av brøkstreken. Samtidig skifter eksponenten fortegn. Det følger av at $b^{-3} = \frac{1}{b^3}$:

  $$\frac{1}{b^{-3}} = \frac{1}{\frac{1}{b^3}} = b^3$$

  Fremgangsmåte: finn hver faktor med negativ eksponent. Flytt den over eller under brøkstreken, og gjør eksponenten positiv. Faktorer med positiv eksponent blir stående.

  Eksempel: $\frac{3a^{-2}}{b^{-1}} = \frac{3b}{a^2}$. Her flyttet $a^{-2}$ ned og ble $a^2$, og $b^{-1}$ flyttet opp og ble $b$.

  Vanlig feil: å flytte koeffisienten også. $3a^{-2}$ er $\frac{3}{a^2}$, ikke $\frac{1}{3a^2}$. Det er bare $a$ som har eksponenten $-2$. Regelen gjelder dessuten bare for faktorer. I $\frac{1}{a^{-1} + b}$ kan du ikke flytte $a^{-1}$ alene.
- Svaret skal normalt være uten negative eksponenter når oppgaven sier «så enkelt som mulig».

  «Så enkelt som mulig» betyr at hvert grunntall står én gang, at tall er regnet ut, og at alle eksponenter er positive. Negative eksponenter skriver du om til brøk til slutt. Da blir svaret lett å lese og lett å sammenligne med fasiten.

  Fremgangsmåte: forenkle først med potensreglene, slik at du har én potens for hvert grunntall. Flytt deretter faktorer med negativ eksponent under brøkstreken.

  Eksempel: Forenkle $\frac{x^2y^{-3}}{x^5}$.

  Brøkregelen gir $x^{2 - 5} = x^{-3}$, så uttrykket er $x^{-3}y^{-3}$. Skriv det uten negative eksponenter:

  $$x^{-3}y^{-3} = \frac{1}{x^3y^3}$$

  Vanlig feil: å stoppe ved $x^{-3}y^{-3}$. Det er riktig regnet, men ikke ferdig forenklet. Står det $\frac{1}{x^{-2}}$ i svaret, skriver du $x^2$ i stedet.

## Eksamensoppgaver
### eksamen-1: Forenkle et potensuttrykk
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 1
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING
- regel: potens-av-et-produkt, potens-av-en-potens, brok-med-samme-grunntall, null-og-negativ-eksponent

#### a)
Skriv så enkelt som mulig $$\frac{(3a^2b)^2 \cdot \left(ab^{-1}\right)^{-3}}{9a^{-1}b^4}$$

##### Hint
Regn ut hver parentes for seg med reglene for potens av et produkt og potens av en potens. Samle så $a$ og $b$.

##### Løsning
$$(3a^2b)^2 = 9a^4b^2, \qquad \left(ab^{-1}\right)^{-3} = a^{-3}b^3$$
$$\frac{9a^4b^2 \cdot a^{-3}b^3}{9a^{-1}b^4} = \frac{9ab^5}{9a^{-1}b^4} = a^{1 - (-1)}b^{5 - 4} = a^2b$$

##### Svar
uttrykk: a^2b

## Øvingsoppgaver
### oving-1: Bruk potensreglene
- nivå: lett
- regel: produkt-med-samme-grunntall, brok-med-samme-grunntall, potens-av-en-potens, null-og-negativ-eksponent

#### a)
Regn ut $$\frac{2^5 \cdot 2^{-2}}{2^4}$$

##### Hint
Legg sammen eksponentene i telleren, og trekk fra eksponenten i nevneren.

##### Løsning
$$\frac{2^5 \cdot 2^{-2}}{2^4} = 2^{5 - 2 - 4} = 2^{-1} = \frac{1}{2}$$

##### Svar
tall: 0,5

#### b)
Skriv så enkelt som mulig $\left(x^3\right)^2 \cdot x^{-4}$.

##### Hint
$\left(x^3\right)^2 = x^6$.

##### Løsning
$$\left(x^3\right)^2 \cdot x^{-4} = x^6 \cdot x^{-4} = x^2$$

##### Svar
uttrykk: x^2

## Flervalg
### flervalg-1
- regel: produkt-med-samme-grunntall

Skriv $2^3 \cdot 2^4$ som én potens.

- [x] $2^7$
  Riktig. Samme grunntall, så eksponentene legges sammen: $2^{3 + 4} = 2^7 = 128$.
- [ ] $4^7$
  Du har ganget grunntallene. Grunntallet 2 skal stå uendret, og bare eksponentene legges sammen.
- [ ] $2^{12}$
  Du har ganget eksponentene. Ved produkt med samme grunntall skal de legges sammen: $3 + 4 = 7$.
- [ ] $4^{12}$
  Du har ganget både grunntallene og eksponentene. Riktig er $2^{3 + 4} = 2^7$.

### flervalg-2
- regel: brok-med-samme-grunntall

Skriv $\frac{x^8}{x^2}$ så enkelt som mulig.

- [x] $x^6$
  Riktig. Eksponenten i nevneren trekkes fra eksponenten i telleren: $x^{8 - 2} = x^6$.
- [ ] $x^4$
  Du har delt eksponentene, $8 : 2 = 4$. Ved brøk med samme grunntall skal de trekkes fra hverandre.
- [ ] $x^{10}$
  Du har lagt sammen eksponentene. Det gjør du ved produkt. Ved brøk trekker du fra: $8 - 2 = 6$.
- [ ] $x^{-6}$
  Du har trukket fra i feil rekkefølge. Det er tellerens eksponent minus nevnerens: $8 - 2 = 6$.

### flervalg-3
- regel: potens-av-en-potens

Skriv $\left(a^4\right)^3$ som én potens.

- [x] $a^{12}$
  Riktig. Potens av en potens: eksponentene ganges, $4 \cdot 3 = 12$.
- [ ] $a^7$
  Du har lagt sammen eksponentene. Det er regelen for $a^4 \cdot a^3$. Ved potens av en potens skal de ganges.
- [ ] $a^{64}$
  Du har regnet $4^3 = 64$. Eksponentene skal ganges, ikke opphøyes: $4 \cdot 3 = 12$.
- [ ] $3a^4$
  Eksponenten 3 betyr at $a^4$ ganges med seg selv tre ganger, ikke at den ganges med 3: $a^4 \cdot a^4 \cdot a^4 = a^{12}$.

### flervalg-4
- regel: potens-av-et-produkt

Regn ut $(2a)^3$.

- [x] $8a^3$
  Riktig. Begge faktorene opphøyes: $(2a)^3 = 2^3 \cdot a^3 = 8a^3$.
- [ ] $2a^3$
  Du har bare opphøyd $a$. Eksponenten gjelder hele parentesen, så også $2$ skal opphøyes: $2^3 = 8$.
- [ ] $6a^3$
  Du har regnet $2 \cdot 3 = 6$. Tallet skal opphøyes, ikke ganges med eksponenten: $2^3 = 8$.
- [ ] $8a$
  Du har bare opphøyd tallet. Også $a$ skal opphøyes: $(2a)^3 = 2^3 \cdot a^3$.

### flervalg-5
- regel: null-og-negativ-eksponent

Skriv $3a^{-2}$ uten negativ eksponent.

- [x] $\frac{3}{a^2}$
  Riktig. Det er bare $a$ som har eksponenten $-2$, så bare $a$ flyttes under brøkstreken.
- [ ] $\frac{1}{3a^2}$
  Du har flyttet koeffisienten 3 også. Eksponenten $-2$ hører bare til $a$, så 3 blir stående i telleren.
- [ ] $-3a^2$
  En negativ eksponent gir ikke et minus foran. Den betyr at faktoren flyttes under brøkstreken: $a^{-2} = \frac{1}{a^2}$.
- [ ] $\frac{1}{9a^2}$
  Det er svaret for $(3a)^{-2}$. Uten parentes gjelder eksponenten bare $a$, så svaret er $\frac{3}{a^2}$.

### flervalg-6
- regel: null-og-negativ-eksponent

Regn ut $4^0 + 4^{-1}$.

- [x] $\frac{5}{4}$
  Riktig. $4^0 = 1$ og $4^{-1} = \frac{1}{4}$, så summen er $1 + \frac{1}{4} = \frac{5}{4}$.
- [ ] $\frac{1}{4}$
  Du har brukt $4^0 = 0$. Men $a^0 = 1$ for alle $a \neq 0$, så svaret er $1 + \frac{1}{4}$.
- [ ] $-3$
  Du har brukt $4^{-1} = -4$. En negativ eksponent betyr «én delt på»: $4^{-1} = \frac{1}{4}$.
- [ ] $\frac{3}{4}$
  Du har tolket den negative eksponenten som et minus foran leddet. $4^{-1} = +\frac{1}{4}$, så det er $1 + \frac{1}{4}$.

### flervalg-7
- regel: rasjonal-eksponent

Hva er $64^{\frac{1}{3}}$?

- [x] $4$
  Riktig. $64^{\frac{1}{3}} = \sqrt[3]{64} = 4$, fordi $4^3 = 64$.
- [ ] $\frac{64}{3}$
  Du har delt på 3. Eksponenten $\frac{1}{3}$ betyr tredjeroten, ikke deling: $64^{\frac{1}{3}} = \sqrt[3]{64}$.
- [ ] $8$
  Du har tatt kvadratroten. $\frac{1}{3}$ i eksponenten betyr tredjeroten, og $8^3 = 512$, ikke 64.
- [ ] $\frac{1}{4}$
  Det er $64^{-\frac{1}{3}}$. Eksponenten her er positiv, så svaret er $\sqrt[3]{64} = 4$.

### flervalg-8
- regel: rasjonal-eksponent, produkt-med-samme-grunntall

Skriv $\sqrt{x} \cdot x^2$ som én potens, der $x > 0$.

- [x] $x^{\frac{5}{2}}$
  Riktig. $\sqrt{x} = x^{\frac{1}{2}}$, så $x^{\frac{1}{2}} \cdot x^2 = x^{\frac{1}{2} + 2} = x^{\frac{5}{2}}$.
- [ ] $x$
  Du har ganget eksponentene, $\frac{1}{2} \cdot 2 = 1$. Ved produkt med samme grunntall skal de legges sammen.
- [ ] $x^3$
  Du har brukt $\sqrt{x} = x^1$. Kvadratroten er $x^{\frac{1}{2}}$, så eksponenten blir $\frac{1}{2} + 2$.
- [ ] $x^{\frac{3}{2}}$
  Du har brukt $\sqrt{x} = x^{-\frac{1}{2}}$. Kvadratroten har eksponent $+\frac{1}{2}$, så summen blir $\frac{5}{2}$.

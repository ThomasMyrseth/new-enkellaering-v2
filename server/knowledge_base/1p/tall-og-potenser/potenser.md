---
tittel: Potenser
rekkefølge: 1
video-null-og-negative-eksponenter: https://www.youtube.com/watch?v=iLwMEcL1bgo
---
En potens $a^n$ er grunntallet $a$ ganget med seg selv $n$ ganger. Potensreglene lar deg regne med potenser uten å skrive ut alle faktorene.

## Regler
- **Produkt med samme grunntall**: $$a^m \cdot a^n = a^{m+n}$$

  $a^m$ betyr at grunntallet $a$ er ganget med seg selv $m$ ganger. Eksponenten $m$ teller altså faktorene. Ganger du $a^m$ med $a^n$, får du først $m$ faktorer og så $n$ faktorer til. Til sammen blir det $m + n$ faktorer. Derfor legger du sammen eksponentene.

  Eksempel:

  $$2^3 \cdot 2^2 = (2 \cdot 2 \cdot 2) \cdot (2 \cdot 2) = 2^5 = 32$$

  Bruk regelen når du skal forenkle et uttrykk med samme grunntall, for eksempel $10^4 \cdot 10^3 = 10^7$. Da slipper du å skrive ut alle faktorene.

  Vanlig feil: å gange eksponentene, slik at $2^3 \cdot 2^2$ blir $2^6$. Riktig er $2^5$. Du skal heller ikke gange grunntallene: $2^3 \cdot 2^2$ er ikke $4^5$.
- **Brøk med samme grunntall** ($a \neq 0$): $$\frac{a^m}{a^n} = a^{m-n}$$

  Når du deler $a^m$ på $a^n$, kan du stryke like faktorer over og under brøkstreken. Hver $a$ i nevneren stryker én $a$ i telleren. Da er det $m - n$ faktorer igjen. Derfor trekker du eksponenten i nevneren fra eksponenten i telleren. Kravet $a \neq 0$ er med fordi du ikke kan dele på null.

  Eksempel:

  $$\frac{3^5}{3^2} = \frac{3 \cdot 3 \cdot 3 \cdot 3 \cdot 3}{3 \cdot 3} = 3^3 = 27$$

  Regelen virker også når nevneren har den største eksponenten. Da blir eksponenten negativ: $\frac{10^5}{10^7} = 10^{-2} = 0{,}01$.

  Vanlig feil: å trekke fra i feil rekkefølge. Det er alltid eksponenten i telleren minus eksponenten i nevneren.
- **Potens av en potens**: $$\left(a^m\right)^n = a^{m \cdot n}$$

  $\left(a^m\right)^n$ betyr at du ganger $a^m$ med seg selv $n$ ganger. Hver av de $n$ faktorene inneholder $m$ faktorer $a$. Til sammen blir det $m \cdot n$ faktorer. Derfor ganger du eksponentene.

  Eksempel:

  $$\left(2^3\right)^2 = 2^3 \cdot 2^3 = 2^{3 \cdot 2} = 2^6 = 64$$

  Regelen er nyttig ved omregning av enheter. En kilometer er $10^3$ meter, så en kvadratkilometer er $\left(10^3\right)^2 = 10^6$ kvadratmeter.

  Vanlig feil: å legge sammen eksponentene, slik at $\left(2^3\right)^2$ blir $2^5$. Du legger sammen bare når to potenser står ganget med hverandre.
- **Potens av et produkt**: $$(a \cdot b)^n = a^n \cdot b^n$$

  Står et produkt i en parentes som er opphøyd i $n$, skal hver faktor opphøyes i $n$. Det er fordi $(a \cdot b)^n$ er $a \cdot b$ ganget med seg selv $n$ ganger. Du kan bytte rekkefølgen på faktorene og samle alle $a$-ene og alle $b$-ene for seg.

  Eksempel:

  $$(2 \cdot 5)^3 = 2^3 \cdot 5^3 = 8 \cdot 125 = 1000$$

  Det stemmer, for $10^3 = 1000$. Regelen brukes mye med standardform: $\left(3 \cdot 10^4\right)^2 = 3^2 \cdot 10^8 = 9 \cdot 10^8$.

  Vanlig feil: å bruke regelen på en sum. $(a + b)^2$ er ikke $a^2 + b^2$. For eksempel er $(1 + 2)^2 = 9$, mens $1^2 + 2^2 = 5$.
- **Null og negative eksponenter** ($a \neq 0$): $$a^0 = 1 \qquad a^{-n} = \frac{1}{a^n}$$

  Begge reglene følger av brøkregelen. Deler du et tall på seg selv, får du 1. Samtidig gir brøkregelen $\frac{a^n}{a^n} = a^{n-n} = a^0$. Derfor må $a^0 = 1$.

  På samme måte gir brøkregelen $\frac{a^0}{a^n} = a^{0-n} = a^{-n}$. Siden $a^0 = 1$, er dette $\frac{1}{a^n}$. En negativ eksponent betyr altså «1 delt på» potensen med positiv eksponent.

  Eksempel:

  $$5^0 = 1 \qquad 2^{-2} = \frac{1}{2^2} = \frac{1}{4} = 0{,}25 \qquad 10^{-3} = \frac{1}{1000} = 0{,}001$$

  Tierpotenser med negativ eksponent møter du igjen når du skriver små tall på standardform.

  Vanlig feil: å tro at $a^0 = 0$. Alle tall unntatt null blir 1 når de opphøyes i null.

## Nøkkelpunkter
- Reglene gjelder bare når grunntallet er det samme. $2^3 \cdot 3^2$ kan ikke skrives som én potens.

  Potensreglene bygger på at du teller like faktorer. $2^3$ er tre totall, og $3^2$ er to tretall. Faktorene er ulike, så du kan ikke samle dem i én potens. Du må regne ut hver potens for seg og gange svarene.

  Eksempel:

  $$2^3 \cdot 3^2 = 8 \cdot 9 = 72$$

  Unntaket er når eksponentene er like. Da kan du bruke regelen for potens av et produkt baklengs: $2^3 \cdot 5^3 = (2 \cdot 5)^3 = 10^3 = 1000$.

  Vanlig feil: å skrive $2^3 \cdot 3^2 = 6^5$. Sjekk: $6^5 = 7776$, som er langt fra 72.
- Vanlig feil: $-3^2 = -9$, men $(-3)^2 = 9$. Parentesen avgjør hva som opphøyes.

  Eksponenten virker bare på det som står rett foran den. I $-3^2$ er det bare 3 som opphøyes, og minustegnet kommer etterpå. I $(-3)^2$ står hele $-3$ i parentesen, så det er $-3$ som ganges med seg selv.

  $$-3^2 = -(3 \cdot 3) = -9 \qquad (-3)^2 = (-3) \cdot (-3) = 9$$

  Minus ganger minus gir pluss. Derfor blir et negativt tall positivt når det opphøyes i et partall. Med et oddetall blir det negativt: $(-2)^3 = -8$.

  Tips: Sett parentes rundt negative tall når du setter dem inn i en formel. Tast også parentesen selv på kalkulatoren, ellers kan du få feil fortegn.
- En negativ eksponent gir ikke et negativt tall: $2^{-3} = \frac{1}{8}$.

  Minustegnet i eksponenten sier ikke noe om fortegnet til svaret. Det betyr at du skal dele 1 på potensen. Svaret blir et lite tall når grunntallet er større enn 1, men det er fortsatt positivt.

  Eksempel:

  $$2^{-3} = \frac{1}{2^3} = \frac{1}{8} = 0{,}125$$

  Se på mønsteret: $2^2 = 4$, $2^1 = 2$, $2^0 = 1$ og $2^{-1} = \frac{1}{2}$. Hver gang eksponenten går ned med 1, halveres tallet. Du kommer aldri under null. Du nærmer deg bare null.

  Vanlig feil: å skrive $2^{-3} = -8$. Det er $-2^3$ som er $-8$, ikke $2^{-3}$.
- Skal du sortere tall, regn hvert tall om til et vanlig tall eller en brøk først. På eksamen må utregningen vises, ikke bare rekkefølgen.

  Det er vanskelig å sammenligne tall som står på ulike former, for eksempel en rot, en potens og en brøk. Regn derfor om hvert tall til et vanlig tall eller en brøk. Da ser du lett hvilket som er minst og størst.

  Gjør det i tre steg. Regn først ut hvert tall for seg, og skriv mellomregningen. Gjør så brøker om til desimaltall hvis det gjør sammenligningen lettere. Skriv til slutt de opprinnelige uttrykkene i riktig rekkefølge.

  Eksempel: Sorter $2^{-2}$, $\sqrt{16}$ og $3^0$.

  $$2^{-2} = \frac{1}{4} = 0{,}25 \qquad \sqrt{16} = 4 \qquad 3^0 = 1$$

  Rekkefølgen er $2^{-2} < 3^0 < \sqrt{16}$. Vis utregningen for hvert tall, ikke bare rekkefølgen.

  Vanlig feil: å tro at et stort grunntall alltid gir et stort tall. $10^{-2} = 0{,}01$ er mindre enn $2^{-2} = 0{,}25$, selv om 10 er større enn 2.

## Eksamensoppgaver
### eksamen-1: Sorter potenser og røtter
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING
- regel: null-og-negative-eksponenter, produkt-med-samme-grunntall

#### a)
Gjør beregninger og sorter tallene i stigende rekkefølge:
$$\sqrt{64} \qquad 2^{-2} \qquad 5^2 \qquad 10^{-2} \qquad \frac{1}{4^2} \qquad 3 \cdot 3^2 \qquad \sqrt{10^4}$$

##### Hint
Regn ut hvert tall. Husk at $a^{-n} = \frac{1}{a^n}$ og at $\sqrt{10^4} = 10^2$.

##### Løsning
$$\sqrt{64} = 8 \qquad 2^{-2} = \frac{1}{4} = 0{,}25 \qquad 5^2 = 25 \qquad 10^{-2} = 0{,}01$$
$$\frac{1}{4^2} = \frac{1}{16} = 0{,}0625 \qquad 3 \cdot 3^2 = 3^3 = 27 \qquad \sqrt{10^4} = 10^2 = 100$$
Stigende rekkefølge:
$$10^{-2} < \frac{1}{4^2} < 2^{-2} < \sqrt{64} < 5^2 < 3 \cdot 3^2 < \sqrt{10^4}$$

## Øvingsoppgaver
### oving-1: Regn ut med potensreglene
- nivå: lett
- regel: produkt-med-samme-grunntall, brok-med-samme-grunntall

#### a)
Regn ut $2^3 \cdot 2^2$.

##### Hint
Grunntallet er det samme, så du kan legge sammen eksponentene.

##### Løsning
$$2^3 \cdot 2^2 = 2^{3+2} = 2^5 = 32$$

##### Svar
tall: 32

#### b)
Regn ut $\frac{10^5}{10^7}$, og skriv svaret som desimaltall.

##### Hint
Trekk eksponenten i nevneren fra eksponenten i telleren.

##### Løsning
$$\frac{10^5}{10^7} = 10^{5-7} = 10^{-2} = \frac{1}{100} = 0{,}01$$

##### Svar
tall: 0,01

## Flervalg
### flervalg-1
- regel: produkt-med-samme-grunntall

Skriv $3^2 \cdot 3^3$ som én potens.

- [x] $3^5$
  Riktig. Samme grunntall, så du legger sammen eksponentene: $3^{2+3} = 3^5 = 243$.
- [ ] $3^6$
  Du har ganget eksponentene. Ved ganging av potenser med samme grunntall skal eksponentene legges sammen: $2 + 3 = 5$.
- [ ] $9^5$
  Du har ganget grunntallene. Grunntallet 3 står fast, bare eksponentene legges sammen.
- [ ] $9^6$
  Du har ganget både grunntallene og eksponentene. Riktig er $3^{2+3} = 3^5$.

### flervalg-2
- regel: brok-med-samme-grunntall

Regn ut $\frac{10^4}{10^6}$.

- [x] $0{,}01$
  Riktig. $\frac{10^4}{10^6} = 10^{4-6} = 10^{-2} = \frac{1}{100} = 0{,}01$.
- [ ] $100$
  Du har trukket fra i feil rekkefølge. Det er eksponenten i telleren minus eksponenten i nevneren: $4 - 6 = -2$.
- [ ] $-100$
  En negativ eksponent gir ikke et negativt tall. $10^{-2} = \frac{1}{10^2} = 0{,}01$.
- [ ] $1$
  Du har delt grunntallene, $\frac{10}{10} = 1$. Grunntallet står fast, og du trekker fra eksponentene.

### flervalg-3
- regel: potens-av-en-potens

En kilometer er $10^3$ meter. Hvor mange kvadratmeter er en kvadratkilometer?

- [x] $10^6$
  Riktig. $1 \text{ km}^2 = \left(10^3 \text{ m}\right)^2 = 10^{3 \cdot 2} \text{ m}^2 = 10^6 \text{ m}^2$.
- [ ] $10^5$
  Du har lagt sammen eksponentene. For en potens av en potens ganger du eksponentene: $3 \cdot 2 = 6$.
- [ ] $10^3$
  Du har glemt å kvadrere. En kvadratkilometer er en kilometer ganger en kilometer, altså $10^3 \cdot 10^3$.
- [ ] $2 \cdot 10^3$
  Du har ganget med 2 i stedet for å opphøye i 2. $\left(10^3\right)^2 = 10^3 \cdot 10^3 = 10^6$.

### flervalg-4
- regel: potens-av-et-produkt

Regn ut $\left(2 \cdot 10^3\right)^2$.

- [x] $4 \cdot 10^6$
  Riktig. Begge faktorene opphøyes: $2^2 \cdot \left(10^3\right)^2 = 4 \cdot 10^6$.
- [ ] $2 \cdot 10^6$
  Du har bare kvadrert tierpotensen. Også faktoren 2 skal opphøyes: $2^2 = 4$.
- [ ] $4 \cdot 10^3$
  Du har bare kvadrert 2. Også tierpotensen skal opphøyes: $\left(10^3\right)^2 = 10^6$.
- [ ] $4 \cdot 10^5$
  Du har lagt sammen eksponentene i $\left(10^3\right)^2$. Ved potens av en potens ganger du dem: $3 \cdot 2 = 6$.

### flervalg-5
- regel: null-og-negative-eksponenter

Regn ut $4^0 + 4^{-1}$.

- [x] $1{,}25$
  Riktig. $4^0 = 1$ og $4^{-1} = \frac{1}{4} = 0{,}25$, så summen er $1{,}25$.
- [ ] $0{,}25$
  Du har regnet $4^0 = 0$. Alle tall unntatt null blir 1 når de opphøyes i null.
- [ ] $-3$
  Du har regnet $4^{-1} = -4$. En negativ eksponent betyr «1 delt på»: $4^{-1} = \frac{1}{4}$.
- [ ] $-4$
  Her er to feil: $4^0$ er 1, ikke 0, og $4^{-1}$ er $\frac{1}{4}$, ikke $-4$.

### flervalg-6
- regel: null-og-negative-eksponenter

Hva er $2^{-3}$?

- [x] $\frac{1}{8}$
  Riktig. $2^{-3} = \frac{1}{2^3} = \frac{1}{8} = 0{,}125$.
- [ ] $-8$
  En negativ eksponent gir ikke et negativt tall. Det er $-2^3$ som er $-8$.
- [ ] $-6$
  Du har ganget grunntallet med eksponenten. Eksponenten teller faktorer: $2^{-3} = \frac{1}{2 \cdot 2 \cdot 2}$.
- [ ] $\frac{1}{6}$
  Du har regnet $2^3$ som $2 \cdot 3$. Men $2^3 = 2 \cdot 2 \cdot 2 = 8$, så svaret er $\frac{1}{8}$.

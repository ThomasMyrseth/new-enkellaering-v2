---
tittel: Potenser
rekkefølge: 1
---
En potens $a^n$ er $a$ ganget med seg selv $n$ ganger. Potensreglene gjør det mulig å regne med store og små tall uten kalkulator, og de forklarer hva negative eksponenter betyr.

## Regler
- **Produkt med lik grunntall**: $$a^m \cdot a^n = a^{m + n}$$

  Når du ganger to potenser med samme grunntall, legger du sammen eksponentene. Grunntallet $a$ er tallet som ganges med seg selv. Eksponentene $m$ og $n$ sier hvor mange ganger.

  Du ser hvorfor når du skriver potensene ut. $a^m$ er $m$ faktorer $a$, og $a^n$ er $n$ faktorer $a$. Ganger du dem, får du $m + n$ faktorer $a$ til sammen.

  Eksempel:

  $$2^3 \cdot 2^2 = (2 \cdot 2 \cdot 2) \cdot (2 \cdot 2) = 2^5 = 32$$

  Regelen gjelder også for negative eksponenter: $2^5 \cdot 2^{-2} = 2^{5 + (-2)} = 2^3 = 8$. Bruk den når du skal forenkle potensuttrykk uten kalkulator.

  Vanlig feil: å gange eksponentene, slik at $2^3 \cdot 2^2$ blir $2^6$. En annen feil er å bruke regelen når grunntallene er ulike. $2^3 \cdot 5^2$ kan ikke skrives som én potens.
- **Kvotient med lik grunntall** ($a \neq 0$): $$\frac{a^m}{a^n} = a^{m - n}$$

  Når du deler to potenser med samme grunntall, trekker du eksponenten i nevneren fra eksponenten i telleren. Kravet $a \neq 0$ står der fordi vi aldri kan dele på null.

  Skriv ut faktorene, så ser du hvorfor. Like faktorer i teller og nevner kan forkortes mot hverandre. Det som blir igjen, er $m - n$ faktorer $a$.

  Eksempel:

  $$\frac{5^4}{5^2} = \frac{5 \cdot 5 \cdot 5 \cdot 5}{5 \cdot 5} = 5^{4 - 2} = 5^2 = 25$$

  Er eksponenten i nevneren størst, blir svaret en negativ eksponent. $\frac{2^2}{2^5} = 2^{2 - 5} = 2^{-3}$. Forkorter du, står du igjen med $\frac{1}{2^3} = \frac{1}{8}$.

  Vanlig feil: å dele eksponentene. $\frac{3^6}{3^2}$ er $3^{6 - 2} = 3^4 = 81$, ikke $3^3$. Pass også på rekkefølgen: det er alltid telleren minus nevneren.
- **Potens av en potens**: $$\left(a^m\right)^n = a^{m \cdot n}$$

  Når en potens står i en parentes med en ny eksponent, ganger du eksponentene. $\left(a^m\right)^n$ betyr at $a^m$ ganges med seg selv $n$ ganger.

  Hver av de $n$ faktorene inneholder $m$ faktorer $a$. Til sammen blir det $m \cdot n$ faktorer. Du kan også bruke produktregelen: du legger sammen $m$ med seg selv $n$ ganger, og det er $m \cdot n$.

  Eksempel:

  $$\left(3^2\right)^3 = 3^2 \cdot 3^2 \cdot 3^2 = 3^{2 \cdot 3} = 3^6 = 729$$

  Bruk regelen når du ser en parentes med eksponent rundt en potens. I øvingsoppgaven blir $\left(3^2\right)^3 \cdot 3^{-4} = 3^6 \cdot 3^{-4} = 3^2 = 9$.

  Vanlig feil: å legge sammen eksponentene, slik at $\left(3^2\right)^3$ blir $3^5$. Husk forskjellen: du legger sammen ved $a^m \cdot a^n$, men ganger ved $\left(a^m\right)^n$.
- **Potens av et produkt**: $$(a \cdot b)^n = a^n \cdot b^n$$

  Når et produkt står i en parentes med en eksponent, får hver faktor eksponenten. Her er $a$ og $b$ to tall som ganges, og $n$ er eksponenten til hele parentesen.

  Det holder fordi rekkefølgen ikke spiller noen rolle når du ganger. $(a \cdot b)^2 = a \cdot b \cdot a \cdot b$, og det kan stokkes om til $a \cdot a \cdot b \cdot b = a^2 \cdot b^2$.

  Eksempel:

  $$(2 \cdot 5)^3 = 2^3 \cdot 5^3 = 8 \cdot 125 = 1000$$

  Det stemmer, for $2 \cdot 5 = 10$ og $10^3 = 1000$. Regelen er nyttig med standardform: $\left(3 \cdot 10^2\right)^2 = 3^2 \cdot \left(10^2\right)^2 = 9 \cdot 10^4$.

  Vanlig feil: å bruke regelen på en sum. $(a + b)^2$ er ikke $a^2 + b^2$. Prøv med $a = 1$ og $b = 2$: $(1 + 2)^2 = 9$, men $1^2 + 2^2 = 5$.
- **Null og negativ eksponent** ($a \neq 0$): $$a^0 = 1 \qquad a^{-n} = \frac{1}{a^n}$$

  Et tall (som ikke er null) opphøyd i null er alltid 1. En negativ eksponent betyr at du deler: $a^{-n}$ er 1 delt på $a^n$. Kravet $a \neq 0$ står der fordi vi ikke kan dele på null.

  Begge deler følger av kvotientregelen. $\frac{a^3}{a^3} = 1$, fordi et tall delt på seg selv er 1. Med regelen blir det $a^{3 - 3} = a^0$, så $a^0$ må være 1. På samme måte gir $\frac{a^2}{a^5}$ både $a^{-3}$ og $\frac{1}{a^3}$.

  Du kan også se et mønster med tierpotenser. $10^2 = 100$, $10^1 = 10$, $10^0 = 1$ og $10^{-1} = 0{,}1$. Hver gang eksponenten går ned med 1, blir tallet delt på 10.

  Eksempel:

  $$2^{-3} = \frac{1}{2^3} = \frac{1}{8} = 0{,}125$$

  Vanlig feil: å tro at $a^0 = 0$, eller at en negativ eksponent gir et negativt tall.

## Nøkkelpunkter
- $10^{-2} = \frac{1}{100} = 0{,}01$. En negativ eksponent gir ikke et negativt tall.

  Minustegnet i eksponenten betyr «del på», ikke «negativt tall». $10^{-2}$ er et lite, positivt tall mellom 0 og 1.

  Slik gjør du det steg for steg. Først skriver du potensen som en brøk med positiv eksponent i nevneren: $10^{-2} = \frac{1}{10^2}$. Så regner du ut nevneren: $10^2 = 100$. Til slutt skriver du brøken som desimaltall: $\frac{1}{100} = 0{,}01$.

  For tierpotenser finnes en snarvei. $10^{-n}$ har sifferet 1 på plass nummer $n$ etter kommaet. Derfor er $10^{-3} = 0{,}001$.

  Eksempel: $5^{-2} = \frac{1}{5^2} = \frac{1}{25} = 0{,}04$. Svaret er positivt og mindre enn 1.

  Vanlig feil: å skrive $10^{-2} = -100$ eller $10^{-2} = -20$. Sjekk deg selv: er grunntallet positivt, er potensen alltid positiv.
- $2^5$ er ikke $2 \cdot 5$. Skriv potensen ut som et produkt hvis du er usikker.

  Eksponenten sier hvor mange ganger grunntallet skal ganges med seg selv. $2^5$ betyr fem totall ganget sammen, ikke 2 ganget med 5.

  Når du er usikker, skriver du potensen ut som et produkt og regner trinn for trinn:

  $$2^5 = 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 32$$

  Det er langt fra $2 \cdot 5 = 10$. Forskjellen vokser raskt når eksponenten blir større. Det er derfor potenser passer til å beskrive vekst som dobles igjen og igjen.

  Eksempel: $3^4 = 3 \cdot 3 \cdot 3 \cdot 3 = 81$, mens $3 \cdot 4 = 12$. Og $4^3 = 4 \cdot 4 \cdot 4 = 64$, så $3^4$ og $4^3$ er heller ikke like.

  Vanlig feil: å taste $2 \cdot 5$ på kalkulatoren i stedet for $2^5$. Bruk potenstasten (ofte ^), og sjekk at svaret er rimelig.
- $3 \cdot 3^2 = 3^3 = 27$, men $(3 \cdot 3)^2 = 81$. Les rekkefølgen nøye.

  Eksponenten hører bare til det som står rett foran den. I $3 \cdot 3^2$ gjelder eksponenten bare den siste 3-eren. I $(3 \cdot 3)^2$ gjelder den hele parentesen.

  Regn i riktig rekkefølge: parenteser først, så potenser, så ganging og deling. Da ser du forskjellen:

  $$3 \cdot 3^2 = 3 \cdot 9 = 27 \qquad (3 \cdot 3)^2 = 9^2 = 81$$

  Med potensreglene får du det samme. $3 \cdot 3^2 = 3^1 \cdot 3^2 = 3^3 = 27$. $(3 \cdot 3)^2 = 3^2 \cdot 3^2 = 3^4 = 81$.

  Eksempel: $2 \cdot 5^2 = 2 \cdot 25 = 50$, men $(2 \cdot 5)^2 = 10^2 = 100$.

  Vanlig feil: å regne $3 \cdot 3^2$ som $9^2$. Da har du ganget før du tok potensen. Det samme gjelder fortegn: $-3^2 = -9$, men $(-3)^2 = 9$.
- Når du skal sortere tall skrevet på ulike måter, regn alle om til vanlige desimaltall først.

  Tall kan skrives som potenser, røtter, brøker eller produkter. Det er vanskelig å sammenligne dem slik de står. Regn derfor hvert tall om til et vanlig desimaltall først. Da kan du sortere dem som vanlige tall.

  Slik gjør du det. Regn ut hvert tall for seg, og skriv svaret ved siden av. Sorter så desimaltallene. Til slutt skriver du de opprinnelige uttrykkene i den rekkefølgen du fant.

  Eksempel: sorter $2^{-2}$, $\sqrt{16}$, $3^1$ og $\frac{1}{5}$ i stigende rekkefølge. Du får $2^{-2} = 0{,}25$, $\sqrt{16} = 4$, $3^1 = 3$ og $\frac{1}{5} = 0{,}2$. Da blir rekkefølgen

  $$\frac{1}{5} < 2^{-2} < 3^1 < \sqrt{16}$$

  Vanlig feil: å se på eksponenten og tro at en negativ eksponent gir det minste tallet. Les også oppgaven nøye: står det stigende eller synkende rekkefølge? Og skriv svaret med de opprinnelige uttrykkene, slik oppgaven ber om.

## Eksamensoppgaver
### eksamen-1: Sorter tallene
- eksamen: 2P-Y vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 8
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v26-LK20.pdf
- side: 4
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: null-og-negativ-eksponent

#### a)
Gjør beregninger og sorter tallene i stigende rekkefølge.
$$\sqrt{81} \qquad 2^4 \qquad 10^{-1} \qquad \sqrt{900} \qquad 4 \cdot 2^3 \qquad \frac{1}{2^3} \qquad 5^2$$

##### Hint
Regn ut hvert tall for seg. Husk at $10^{-1} = \frac{1}{10}$.

##### Løsning
$$\sqrt{81} = 9 \quad 2^4 = 16 \quad 10^{-1} = 0{,}1 \quad \sqrt{900} = 30 \quad 4 \cdot 2^3 = 32 \quad \frac{1}{2^3} = 0{,}125 \quad 5^2 = 25$$
Stigende rekkefølge:
$$10^{-1} < \frac{1}{2^3} < \sqrt{81} < 2^4 < 5^2 < \sqrt{900} < 4 \cdot 2^3$$

## Øvingsoppgaver
### oving-1: Forenkle potensuttrykk
- nivå: lett
- regel: produkt-med-lik-grunntall, kvotient-med-lik-grunntall, potens-av-en-potens

#### a)
Regn ut $$\frac{2^5 \cdot 2^{-2}}{2^2}$$

##### Hint
Legg sammen eksponentene i telleren, og trekk fra eksponenten i nevneren.

##### Løsning
$$\frac{2^5 \cdot 2^{-2}}{2^2} = \frac{2^3}{2^2} = 2^{3 - 2} = 2$$

##### Svar
tall: 2

#### b)
Regn ut $$\left(3^2\right)^3 \cdot 3^{-4}$$

##### Hint
Bruk $\left(a^m\right)^n = a^{m \cdot n}$ først.

##### Løsning
$$\left(3^2\right)^3 \cdot 3^{-4} = 3^6 \cdot 3^{-4} = 3^2 = 9$$

##### Svar
tall: 9

## Flervalg
### flervalg-1
- regel: produkt-med-lik-grunntall

Hva er $2^3 \cdot 2^4$ skrevet som én potens?

- [x] $2^7$
  Riktig. Samme grunntall, så du legger sammen eksponentene: $2^{3 + 4} = 2^7$.
- [ ] $2^{12}$
  Du har ganget eksponentene. Ved $a^m \cdot a^n$ legger du dem sammen: $3 + 4 = 7$.
- [ ] $4^7$
  Du har ganget grunntallene. Grunntallet skal stå uendret, bare eksponentene legges sammen: $2^7$.
- [ ] $2^{-1}$
  Du har trukket fra eksponentene. Det gjør du ved deling. Ved ganging legger du sammen: $2^{3 + 4}$.

### flervalg-2
- regel: kvotient-med-lik-grunntall

Hva er $\frac{3^6}{3^2}$?

- [x] $3^4 = 81$
  Riktig. Du trekker eksponenten i nevneren fra eksponenten i telleren: $3^{6 - 2} = 3^4 = 81$.
- [ ] $3^3 = 27$
  Du har delt eksponentene, $6 : 2 = 3$. Ved deling av potenser trekker du fra: $6 - 2 = 4$.
- [ ] $3^8$
  Du har lagt sammen eksponentene. Det gjør du ved ganging. Ved deling trekker du fra: $3^{6 - 2}$.
- [ ] $1$
  Du har delt grunntallene, $3 : 3 = 1$. Grunntallet skal stå uendret: $3^{6 - 2} = 3^4$.

### flervalg-3
- regel: potens-av-en-potens

Hva er $\left(5^2\right)^3$ skrevet som én potens?

- [x] $5^6$
  Riktig. En potens i en parentes med ny eksponent: gang eksponentene, $5^{2 \cdot 3} = 5^6$.
- [ ] $5^5$
  Du har lagt sammen eksponentene. Det gjelder $a^m \cdot a^n$. Ved $\left(a^m\right)^n$ ganger du: $2 \cdot 3 = 6$.
- [ ] $5^8$
  Du har regnet $2^3 = 8$. Eksponentene skal ganges, ikke opphøyes: $2 \cdot 3 = 6$.
- [ ] $10^3$
  Du har regnet $5^2$ som $5 \cdot 2 = 10$. Men $5^2 = 25$, og $\left(5^2\right)^3 = 5^6$.

### flervalg-4
- regel: potens-av-et-produkt

Hva er $(2 \cdot 5)^2$?

- [x] $2^2 \cdot 5^2 = 100$
  Riktig. Hver faktor i parentesen får eksponenten: $4 \cdot 25 = 100$. Kontroll: $10^2 = 100$.
- [ ] $2 \cdot 5^2 = 50$
  Du har gitt eksponenten bare til den siste faktoren. Parentesen betyr at begge faktorene skal opphøyes.
- [ ] $2^2 \cdot 5 = 20$
  Du har gitt eksponenten bare til den første faktoren. Begge faktorene skal opphøyes: $2^2 \cdot 5^2$.
- [ ] $2^2 + 5^2 = 29$
  Du har lagt sammen i stedet for å gange. I parentesen står et produkt, så svaret er $2^2 \cdot 5^2 = 100$.

### flervalg-5
- regel: null-og-negativ-eksponent

Hva er $10^{-2}$?

- [x] $0{,}01$
  Riktig. $10^{-2} = \frac{1}{10^2} = \frac{1}{100} = 0{,}01$.
- [ ] $-100$
  En negativ eksponent gir ikke et negativt tall. Den betyr at du deler: $10^{-2} = \frac{1}{100}$.
- [ ] $-20$
  Du har ganget $10$ med $-2$. Eksponenten sier hvor mange ganger du ganger, og minus betyr «del på»: $\frac{1}{10^2}$.
- [ ] $100$
  Du har oversett minustegnet. $10^2 = 100$, men $10^{-2} = \frac{1}{100} = 0{,}01$.

### flervalg-6
- regel: null-og-negativ-eksponent

Hva er $7^0$?

- [x] $1$
  Riktig. Et tall som ikke er null, opphøyd i null, er alltid 1. Det følger av $\frac{7^3}{7^3} = 7^{3 - 3} = 7^0$.
- [ ] $0$
  Eksponenten 0 gir ikke svaret 0. $7^0 = \frac{7^3}{7^3} = 1$.
- [ ] $7$
  Det er $7^1$. Når eksponenten er 0, er svaret 1.
- [ ] $\frac{1}{7}$
  Det er $7^{-1}$. Eksponenten 0 gir alltid 1.

### flervalg-7
- regel: produkt-med-lik-grunntall, kvotient-med-lik-grunntall

Hva er $\frac{3^4 \cdot 3^{-1}}{3^2}$?

- [x] $3$
  Riktig. Telleren er $3^{4 + (-1)} = 3^3$, og $\frac{3^3}{3^2} = 3^{3 - 2} = 3^1 = 3$.
- [ ] $27$
  Du har mistet minustegnet i $3^{-1}$ og fått $3^{4 + 1 - 2} = 3^3$. Riktig er $3^{4 - 1 - 2} = 3^1$.
- [ ] $\frac{1}{729}$
  Du har ganget eksponentene i telleren, $4 \cdot (-1) = -4$. Ved ganging av potenser legger du sammen: $4 + (-1) = 3$.
- [ ] $\frac{1}{3}$
  Du har trukket fra i feil rekkefølge, $2 - 3$. Det er alltid telleren minus nevneren: $3 - 2 = 1$.

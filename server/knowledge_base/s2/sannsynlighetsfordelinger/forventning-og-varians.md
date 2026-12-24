---
tittel: Forventningsverdi, varians og standardavvik
rekkefølge: 1
---
En sannsynlighetsfordeling gir sannsynligheten for hver verdi $X$ kan ha. Fra tabellen regner vi ut forventningsverdien $\mu = E(X)$ og variansen $\mathrm{Var}(X)$. Standardavviket er kvadratroten av variansen.

## Regler
- **Summen av sannsynlighetene**: $$\sum P(X = x_i) = 1$$

  Én av verdiene i tabellen må alltid inntreffe, og to verdier kan ikke inntreffe samtidig. Derfor er summen av alle sannsynlighetene nøyaktig $1$. Hver enkelt sannsynlighet må dessuten ligge mellom $0$ og $1$.

  Bruk regelen til å kontrollere en tabell, og til å finne en ukjent sannsynlighet.

  Eksempel: en bilforhandler selger $X$ biler på en dag:

  | $x$ | $0$ | $1$ | $2$ | $3$ |
  |---|---|---|---|---|
  | $P(X = x)$ | $0{,}2$ | $0{,}4$ | $0{,}3$ | $0{,}1$ |

  Kontroll: $0{,}2 + 0{,}4 + 0{,}3 + 0{,}1 = 1$. Tabellen er en gyldig sannsynlighetsfordeling.

  Vanlig feil: å godta en løsning som gir en negativ sannsynlighet eller en sannsynlighet over $1$. Da er det en regnefeil, eller tabellen er ikke gyldig.
- **Forventningsverdi**: $$E(X) = \sum x_i \cdot P(X = x_i)$$

  Forventningsverdien er et vektet gjennomsnitt av verdiene. Hver verdi teller like mye som sannsynligheten sin.

  Hvorfor: gjentar du forsøket mange ganger, kommer verdien $x_i$ i om lag en andel $P(X = x_i)$ av gangene. Gjennomsnittet av alle resultatene blir da $\sum x_i \cdot P(X = x_i)$.

  Bruk $E(X)$ når du skal si hva du kan vente i gjennomsnitt, for eksempel forventet salg, gevinst eller antall.

  Eksempel: for bilforhandleren er

  $$E(X) = 0 \cdot 0{,}2 + 1 \cdot 0{,}4 + 2 \cdot 0{,}3 + 3 \cdot 0{,}1 = 1{,}3$$

  Over 100 dager kan forhandleren vente å selge om lag 130 biler.

  Vanlig feil: å ta vanlig gjennomsnitt av verdiene, $\frac{0 + 1 + 2 + 3}{4} = 1{,}5$. Det overser at noen verdier er mer sannsynlige enn andre.
- **Varians**: $$\mathrm{Var}(X) = \sum \left(x_i - \mu\right)^2 \cdot P(X = x_i) = E\left(X^2\right) - \mu^2$$

  Variansen er det forventede kvadratet av avstanden fra $\mu$. Den måler hvor mye verdiene spres rundt forventningen. Stor varians betyr at resultatene ofte ligger langt fra $\mu$.

  Hvorfor de to formlene er like: gang ut $(x_i - \mu)^2 = x_i^2 - 2\mu x_i + \mu^2$ og summer med vektene. Det gir $E\left(X^2\right) - 2\mu \cdot \mu + \mu^2 = E\left(X^2\right) - \mu^2$.

  Eksempel: bilforhandleren har $\mu = 1{,}3$. Med den første formelen:

  $$\mathrm{Var}(X) = 1{,}69 \cdot 0{,}2 + 0{,}09 \cdot 0{,}4 + 0{,}49 \cdot 0{,}3 + 2{,}89 \cdot 0{,}1 = 0{,}81$$

  Med den andre: $E\left(X^2\right) = 0 + 0{,}4 + 1{,}2 + 0{,}9 = 2{,}5$, og $\mathrm{Var}(X) = 2{,}5 - 1{,}3^2 = 0{,}81$.

  Vanlig feil: å trekke fra $\mu$ i stedet for $\mu^2$ i den andre formelen. Det gir $2{,}5 - 1{,}3 = 1{,}2$, som er feil.
- **Standardavvik**: $$\mathrm{SD}(X) = \sqrt{\mathrm{Var}(X)}$$

  Standardavviket er kvadratroten av variansen. Det har samme enhet som $X$, og det er derfor lettere å tolke. Det sier omtrent hvor langt fra forventningen en typisk verdi ligger.

  Hvorfor kvadratroten: i variansen er avstandene kvadrert. Måles $X$ i biler, måles variansen i «biler i andre». Kvadratroten gir tilbake enheten biler.

  Bruk standardavviket når du skal sammenligne spredning, eller når du skal bruke normalfordeling.

  Eksempel: bilforhandleren har $\mathrm{Var}(X) = 0{,}81$, så

  $$\mathrm{SD}(X) = \sqrt{0{,}81} = 0{,}9$$

  Salget er i gjennomsnitt $1{,}3$ biler per dag, med et typisk avvik på om lag $0{,}9$ biler.

  Vanlig feil: å oppgi variansen når oppgaven spør etter standardavviket.
- **Sum av $n$ uavhengige variabler** med samme fordeling: $$E(S) = n\,\mu \qquad \mathrm{SD}(S) = \sqrt{n}\,\sigma$$

  Legger du sammen $n$ uavhengige variabler med samme fordeling, blir forventningen $n$ ganger så stor. Standardavviket vokser bare med $\sqrt{n}$.

  Hvorfor: forventninger kan alltid legges sammen. For uavhengige variabler kan også variansene legges sammen, så $\mathrm{Var}(S) = n\sigma^2$. Kvadratroten gir $\mathrm{SD}(S) = \sqrt{n}\,\sigma$.

  Eksempel: bilforhandleren selger $\mu = 1{,}3$ biler per dag med $\sigma = 0{,}9$. Over 30 uavhengige dager er

  $$E(S) = 30 \cdot 1{,}3 = 39 \qquad \mathrm{SD}(S) = \sqrt{30} \cdot 0{,}9 \approx 4{,}93$$

  Vanlig feil: å regne $\mathrm{SD}(S) = 30 \cdot 0{,}9 = 27$. Det ville betydd at gode og dårlige dager aldri jevner hverandre ut.

## Nøkkelpunkter
- En ukjent i tabellen finner du nesten alltid fra at sannsynlighetene summerer til 1.

  Når én sannsynlighet i tabellen er ukjent, gir regelen $\sum P(X = x_i) = 1$ en likning. Løs den, og du har hele fordelingen.

  Slik gjør du det:

  1. Legg sammen alle sannsynlighetene, også uttrykkene med den ukjente.
  2. Sett summen lik $1$ og løs.
  3. Sett svaret inn i tabellen og kontroller at alle verdiene ligger mellom $0$ og $1$.

  Eksempel: tabellen har $P(X = 0) = 0{,}1$, $P(X = 1) = 3a$, $P(X = 2) = 0{,}3$ og $P(X = 3) = a$. Da er

  $$0{,}1 + 3a + 0{,}3 + a = 1 \;\Rightarrow\; 4a = 0{,}6 \;\Rightarrow\; a = 0{,}15$$

  Sannsynlighetene blir $0{,}1$, $0{,}45$, $0{,}3$ og $0{,}15$.

  Er det to ukjente, trenger du én opplysning til, for eksempel verdien av $E(X)$.

  Vanlig feil: å telle $3a$ som $a$ når du samler leddene.
- Tolk $E(X)$ som gjennomsnittet over mange forsøk. I et spill betyr $E(X) < 0$ at du taper i det lange løp.

  $E(X)$ sier ikke hva som skjer i ett enkelt forsøk. Den sier hva gjennomsnittet blir hvis forsøket gjentas mange ganger. Den trenger ikke engang å være en verdi $X$ kan ha.

  I et spill er $X$ ofte nettogevinsten: utbetaling minus innsats. $E(X) < 0$ betyr at du taper penger i det lange løp. $E(X) = 0$ kalles et rettferdig spill.

  Eksempel: et lodd koster 50 kroner. Av 100 lodd gir ett en gevinst på 2000 kroner, og fem gir 200 kroner. Nettogevinsten er $1950$, $150$ eller $-50$ kroner:

  $$E(X) = 1950 \cdot 0{,}01 + 150 \cdot 0{,}05 - 50 \cdot 0{,}94 = -20$$

  Tolkning: «Kjøper du mange lodd, taper du i gjennomsnitt 20 kroner per lodd.»

  Vanlig feil: å si at du taper 20 kroner hver gang. Med ett lodd taper du enten 50 kroner, eller du vinner.
- Formelen $E\left(X^2\right) - \mu^2$ er raskest på del 1.

  Med definisjonen må du regne ut $x_i - \mu$ for hver verdi, kvadrere og gange. Er $\mu$ et desimaltall, blir det mye regning. Den andre formelen bruker bare kvadratene av verdiene, som ofte er hele tall.

  Slik gjør du det:

  1. Regn ut $\mu = E(X)$.
  2. Regn ut $E\left(X^2\right) = \sum x_i^2 \cdot P(X = x_i)$.
  3. Trekk fra: $\mathrm{Var}(X) = E\left(X^2\right) - \mu^2$.

  Eksempel: bilforhandleren har $\mu = 1{,}3$. Da er $E\left(X^2\right) = 0^2 \cdot 0{,}2 + 1^2 \cdot 0{,}4 + 2^2 \cdot 0{,}3 + 3^2 \cdot 0{,}1 = 2{,}5$, og

  $$\mathrm{Var}(X) = 2{,}5 - 1{,}69 = 0{,}81$$

  Vanlig feil: å regne ut $E\left(X^2\right)$ som $\left(E(X)\right)^2$. Det gir $1{,}69 - 1{,}69 = 0$. Husk at negative verdier blir positive når de kvadreres: $(-2)^2 = 4$.
- For en sum av $n$ variabler vokser standardavviket med $\sqrt{n}$, ikke med $n$. Det er en vanlig feil.

  Det er variansene som legges sammen, ikke standardavvikene. Derfor vokser standardavviket til summen med $\sqrt{n}$. Gode og dårlige utfall jevner hverandre delvis ut.

  Slik gjør du det: regn ut $\mathrm{Var}(S) = n \cdot \mathrm{Var}(X)$, og ta kvadratroten. Eller bruk $\mathrm{SD}(S) = \sqrt{n} \cdot \sigma$ direkte.

  Eksempel: bilsalget har $\sigma = 0{,}9$ biler per dag. For 30 dager er $\mathrm{SD}(S) = \sqrt{30} \cdot 0{,}9 \approx 4{,}93$ biler, ikke $27$. Den relative spredningen blir mindre: for én dag er $\frac{0{,}9}{1{,}3} \approx 0{,}69$, men for 30 dager bare $\frac{4{,}93}{39} \approx 0{,}13$.

  Skill mellom $X_1 + X_2 + \dots + X_{30}$ og $30X$. Det første er 30 uavhengige dager. Det andre er én dag ganget med 30, og da er standardavviket $30\sigma$.

  Vanlig feil: å gange $\sigma$ med $n$ for en sum av uavhengige variabler.

## Eksamensoppgaver
### eksamen-1: Tabell med ukjent sannsynlighet og en sum
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 1
- oppgave: 4
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING
- regel: summen-av-sannsynlighetene, forventningsverdi, varians, sum-av-n-uavhengige-variabler, standardavvik

#### a)
En stokastisk variabel $X$ har sannsynlighetsfordelingen

| $x$ | $-2$ | $0$ | $2$ | $8$ |
|---|---|---|---|---|
| $P(X = x)$ | $\frac{1}{4}$ | $3p$ | $\frac{1}{4}$ | $p$ |

Vis at $p = \frac{1}{8}$.

##### Hint
Alle sannsynlighetene til sammen er 1.

##### Løsning
$$\frac{1}{4} + 3p + \frac{1}{4} + p = 1 \quad\Rightarrow\quad 4p = \frac{1}{2} \quad\Rightarrow\quad p = \frac{1}{8}$$

#### b)
Vis at $E(X) = 1$.

##### Hint
Gang hver verdi med sannsynligheten sin, og legg sammen.

##### Løsning
$$E(X) = -2 \cdot \frac{1}{4} + 0 \cdot \frac{3}{8} + 2 \cdot \frac{1}{4} + 8 \cdot \frac{1}{8} = -\frac{1}{2} + 0 + \frac{1}{2} + 1 = 1$$

#### c)
Vis at $\mathrm{Var}(X) = 9$.

##### Hint
Bruk $\mathrm{Var}(X) = E\left(X^2\right) - \mu^2$.

##### Løsning
$$E\left(X^2\right) = 4 \cdot \frac{1}{4} + 0 + 4 \cdot \frac{1}{4} + 64 \cdot \frac{1}{8} = 1 + 1 + 8 = 10$$
$$\mathrm{Var}(X) = 10 - 1^2 = 9$$

#### d)
$X_1, X_2, \dots, X_{100}$ er uavhengige og har samme fordeling som $X$. Bestem $E(S)$ og $\mathrm{SD}(S)$ for $S = X_1 + X_2 + \dots + X_{100}$.

##### Hint
Forventningene legges sammen. Variansene legges sammen, så standardavviket ganges med $\sqrt{100}$.

##### Løsning
$$E(S) = 100 \cdot 1 = 100 \qquad \mathrm{SD}(S) = \sqrt{100} \cdot \sqrt{9} = 10 \cdot 3 = 30$$

##### Svar
[E(S)] tall: 100
[SD(S)] tall: 30

## Øvingsoppgaver
### oving-3: Er spillet rettferdig?
- nivå: vanskelig
- regel: forventningsverdi, varians, standardavvik

#### a)
Et spill koster 4 kroner. Du kaster to terninger og får utbetalt 18 kroner hvis summen er 10 eller mer, ellers ingenting. La $X$ være nettogevinsten. Bestem $E(X)$ og $\mathrm{SD}(X)$.

##### Hint
Summen 10, 11 eller 12 kan komme på 6 av 36 måter. Nettogevinsten er enten $18 - 4 = 14$ eller $-4$.

##### Løsning
$P(X = 14) = \frac{6}{36} = \frac{1}{6}$ og $P(X = -4) = \frac{5}{6}$.
$$E(X) = 14 \cdot \frac{1}{6} - 4 \cdot \frac{5}{6} = \frac{14 - 20}{6} = -1$$
$$\mathrm{Var}(X) = (14 + 1)^2 \cdot \frac{1}{6} + (-4 + 1)^2 \cdot \frac{5}{6} = \frac{225 + 45}{6} = 45$$
$$\mathrm{SD}(X) = \sqrt{45} \approx 6{,}71$$
I det lange løp taper du 1 krone per spill.

##### Svar
[E(X)] tall: -1
[SD(X)] uttrykk: sqrt(45)

#### b)
Hvor stor må utbetalingen være for at spillet skal bli rettferdig?

##### Hint
Rettferdig betyr $E(X) = 0$. Kall utbetalingen $y$.

##### Løsning
$$(y - 4) \cdot \frac{1}{6} - 4 \cdot \frac{5}{6} = 0 \quad\Rightarrow\quad y - 4 = 20 \quad\Rightarrow\quad y = 24$$
Utbetalingen må være 24 kroner.

##### Svar
tall: 24

## Flervalg
### flervalg-1
- regel: summen-av-sannsynlighetene

En stokastisk variabel har $P(X = 0) = 0{,}2$, $P(X = 1) = 2a$, $P(X = 2) = 0{,}2$ og $P(X = 3) = a$. Bestem $a$.

- [x] $a = 0{,}2$
  Riktig. $0{,}2 + 2a + 0{,}2 + a = 1$ gir $3a = 0{,}6$, så $a = 0{,}2$.
- [ ] $a = 0{,}3$
  Du har telt $2a$ som $a$ og fått $2a = 0{,}6$. Samlet er det $2a + a = 3a$.
- [ ] $a = 0{,}6$
  $0{,}6$ er det som er igjen til de ukjente, altså $3a$. Du må dele på $3$.
- [ ] $a = \frac{1}{3}$
  Du har satt $3a = 1$ og glemt de kjente sannsynlighetene. Alle fire skal til sammen være $1$.

### flervalg-2
- regel: forventningsverdi

$X$ har verdiene $0$, $1$, $2$ og $3$ med sannsynlighetene $0{,}1$, $0{,}3$, $0{,}4$ og $0{,}2$. Hva er $E(X)$?

- [x] $1{,}7$
  Riktig. $0 \cdot 0{,}1 + 1 \cdot 0{,}3 + 2 \cdot 0{,}4 + 3 \cdot 0{,}2 = 1{,}7$.
- [ ] $1{,}5$
  Det er vanlig gjennomsnitt av verdiene, $\frac{0 + 1 + 2 + 3}{4}$. Hver verdi skal vektes med sannsynligheten sin.
- [ ] $3{,}7$
  Det er $E\left(X^2\right)$. Du har kvadrert verdiene. Forventningen bruker verdiene selv.
- [ ] $6$
  Det er summen av verdiene. Hver verdi skal ganges med sannsynligheten sin før du legger sammen.

### flervalg-3
- regel: varians

$X$ har $E(X) = 1{,}7$ og $E\left(X^2\right) = 3{,}7$. Hva er $\mathrm{Var}(X)$?

- [x] $0{,}81$
  Riktig. $\mathrm{Var}(X) = E\left(X^2\right) - \mu^2 = 3{,}7 - 2{,}89 = 0{,}81$.
- [ ] $2$
  Du har trukket fra $\mu = 1{,}7$ i stedet for $\mu^2 = 2{,}89$.
- [ ] $0$
  Du har regnet $E\left(X^2\right)$ som $\left(E(X)\right)^2$. De er ikke like. $E\left(X^2\right) = 3{,}7$, mens $\mu^2 = 2{,}89$.
- [ ] $0{,}9$
  $0{,}9$ er standardavviket, $\sqrt{0{,}81}$. Variansen er $0{,}81$.

### flervalg-4
- regel: standardavvik

En stokastisk variabel har $\mathrm{Var}(X) = 0{,}81$. Hva er $\mathrm{SD}(X)$?

- [x] $0{,}9$
  Riktig. $\mathrm{SD}(X) = \sqrt{0{,}81} = 0{,}9$.
- [ ] $0{,}81$
  Det er variansen. Standardavviket er kvadratroten av variansen.
- [ ] $0{,}6561$
  Du har kvadrert variansen. Standardavviket er kvadratroten, ikke kvadratet.
- [ ] $0{,}405$
  Du har delt variansen på $2$. Standardavviket er kvadratroten av variansen.

### flervalg-5
- regel: forventningsverdi

Et spill koster 10 kroner. Med sannsynlighet $0{,}1$ får du utbetalt 50 kroner, ellers ingenting. Hva er forventet nettogevinst?

- [x] $-5$ kroner
  Riktig. Nettogevinsten er $40$ eller $-10$ kroner: $40 \cdot 0{,}1 - 10 \cdot 0{,}9 = 4 - 9 = -5$.
- [ ] $5$ kroner
  Det er forventet utbetaling, $50 \cdot 0{,}1$. Du må trekke fra innsatsen på 10 kroner.
- [ ] $-4$ kroner
  Du har brukt $50$ som nettogevinst når du vinner. Innsatsen er betalt, så nettogevinsten er $50 - 10 = 40$.
- [ ] $-10$ kroner
  Det er bare innsatsen. Med sannsynlighet $0{,}1$ vinner du, og det trekker forventningen opp.

### flervalg-6
- regel: forventningsverdi

For et lodd er forventet nettogevinst $E(X) = -20$ kroner. Hva betyr det?

- [x] Kjøper du mange lodd, taper du i gjennomsnitt 20 kroner per lodd.
  Riktig. $E(X)$ er gjennomsnittet over mange forsøk.
- [ ] Du taper 20 kroner hver gang du kjøper et lodd.
  $E(X)$ sier ingenting om ett enkelt lodd. Med ett lodd taper du hele innsatsen, eller du vinner.
- [ ] Spillet er rettferdig.
  Et rettferdig spill har $E(X) = 0$. Her er $E(X) < 0$, så du taper i det lange løp.
- [ ] Du vinner 20 kroner per lodd i det lange løp.
  Minustegnet betyr tap. Forventet nettogevinst er negativ.

### flervalg-7
- regel: sum-av-n-uavhengige-variabler

$X$ har $\mu = 2$ og $\sigma = 4$. $S$ er summen av 25 uavhengige variabler med samme fordeling som $X$. Hva er $\mathrm{SD}(S)$?

- [x] $20$
  Riktig. $\mathrm{SD}(S) = \sqrt{25} \cdot 4 = 20$.
- [ ] $100$
  Du har ganget $\sigma$ med $n = 25$. Det er variansene som legges sammen, så standardavviket vokser med $\sqrt{n}$.
- [ ] $400$
  Det er variansen, $25 \cdot 4^2$. Standardavviket er kvadratroten, $20$.
- [ ] $4$
  Standardavviket blir større når du legger sammen flere variabler. Det vokser med $\sqrt{n}$.

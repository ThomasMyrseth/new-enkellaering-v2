---
tittel: Direkte bevis og moteksempel
rekkefølge: 2
---
Et direkte bevis starter med det som er gitt og kommer fram til påstanden med gyldige steg. Eksempler kan aldri bevise en generell påstand, men ett moteksempel er nok til å motbevise den.

## Regler
- **Direkte bevis**: $$\text{antakelse} \Rightarrow \text{steg 1} \Rightarrow \dots \Rightarrow \text{påstand}$$

  I et direkte bevis starter du med det som er gitt, altså antakelsen. Så tar du ett steg om gangen, og hvert steg må følge logisk av det forrige. Pilen $\Rightarrow$ betyr «medfører». Når siste steg er selve påstanden, er beviset ferdig. Det holder for alle tilfeller fordi du bare har brukt det som er felles for alle tilfellene.

  Bruk direkte bevis når påstanden har formen «dersom $A$, så $B$», og du ser en vei fra $A$ til $B$ med algebra eller vektorregning.

  Eksempel: Påstand: summen av tre påfølgende heltall er delelig med 3. La $n$ være et vilkårlig heltall. Da er tallene $n$, $n + 1$ og $n + 2$, og

  $$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$$

  Summen er 3 ganger heltallet $n + 1$. Altså er den delelig med 3.

  Vanlig feil: å starte med påstanden og regne til noe som er sant, for eksempel $0 = 0$. Da har du vist feil retning. Du må gå fra antakelsen til påstanden.
- **Moteksempel**: $$\text{ett tilfelle der påstanden ikke stemmer} \Rightarrow \text{påstanden er usann}$$

  En generell påstand sier at noe gjelder for alle tilfeller. Finner du ett eneste tilfelle der den ikke stemmer, er påstanden usann. Dette tilfellet kalles et moteksempel. Du trenger ikke forklare hvorfor påstanden feiler generelt. Det holder å vise ett konkret tilfelle og regne det ut.

  Bruk moteksempel når du mistenker at påstanden er feil, eller når oppgaven ber deg vise at noe ikke alltid gjelder. Prøv små tall, null, negative tall og spesialtilfeller.

  Eksempel: Påstand: dersom $a^2 = b^2$, er $a = b$. Ta $a = 2$ og $b = -2$. Da er $a^2 = 4$ og $b^2 = 4$, så antakelsen er oppfylt. Men $a \ne b$. Påstanden er altså usann.

  Vanlig feil: å velge et moteksempel som ikke oppfyller antakelsen i påstanden. Sjekk alltid at «dersom»-delen stemmer, og at det bare er konklusjonen som feiler.
- **Nyttig regel for vektorer**: $$(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q}) = |\vec{p}|^2 - |\vec{q}|^2$$

  Dette er konjugatsetningen $(a + b)(a - b) = a^2 - b^2$, men for skalarprodukt av vektorer. Du ganger ut parentesene med den distributive regelen:

  $$(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q}) = \vec{p} \cdot \vec{p} - \vec{p} \cdot \vec{q} + \vec{q} \cdot \vec{p} - \vec{q} \cdot \vec{q}$$

  Siden $\vec{p} \cdot \vec{q} = \vec{q} \cdot \vec{p}$, faller de to midtleddene bort. Og $\vec{p} \cdot \vec{p} = |\vec{p}|^2$. Da står bare $|\vec{p}|^2 - |\vec{q}|^2$ igjen.

  Bruk regelen når du skal vise at to vektorer står vinkelrett. I et parallellogram utspent av $\vec{p}$ og $\vec{q}$ er diagonalene $\vec{p} + \vec{q}$ og $\vec{p} - \vec{q}$. Er $|\vec{p}| = |\vec{q}|$ (en rombe), blir skalarproduktet $0$, så diagonalene står vinkelrett.

  Eksempel: $\vec{p} = [1, 2, 2]$ og $\vec{q} = [2, 0, 1]$ gir $|\vec{p}|^2 = 9$ og $|\vec{q}|^2 = 5$. Regelen gir $9 - 5 = 4$. Kontroll: $[3, 2, 3] \cdot [-1, 2, 1] = -3 + 4 + 3 = 4$.

  Vanlig feil: å glemme kryssleddene når du ganger ut. De faller bort her, men i $(\vec{p} + \vec{q}) \cdot (\vec{p} + \vec{q})$ blir de $2\,\vec{p} \cdot \vec{q}$.

## Nøkkelpunkter
- Bruk generelle symboler, ikke konkrete tall: et partall er $2m$, et oddetall er $2m + 1$.

  Et bevis må dekke alle tilfeller på en gang. Derfor skriver du tallene med bokstaver som står for et vilkårlig heltall. Et partall er 2 ganger et heltall, altså $2m$. Et oddetall er ett mer enn et partall, altså $2m + 1$. Målet er ofte å skrive svaret på samme form: $2 \cdot (\text{heltall})$ eller $2 \cdot (\text{heltall}) + 1$.

  Slik gjør du det:
  1. Skriv hvert tall med en egen bokstav, for eksempel $2m + 1$ og $2n + 1$.
  2. Regn ut uttrykket i påstanden.
  3. Faktoriser ut 2 og vis at det som står igjen, er et heltall.

  Eksempel: Kvadratet av et oddetall er et oddetall:

  $$(2m + 1)^2 = 4m^2 + 4m + 1 = 2(2m^2 + 2m) + 1$$

  Siden $2m^2 + 2m$ er et heltall, er kvadratet et oddetall.

  Vanlig feil: å bruke samme bokstav for to ulike tall. Skriver du begge oddetallene som $2m + 1$, har du bare bevist påstanden for to like tall.
- Et bevis med ett eller flere eksempler er ikke et bevis. Det viser bare at påstanden stemmer i de tilfellene.

  En påstand som «for alle $n$» handler om uendelig mange tilfeller. Du kan aldri sjekke alle med eksempler. Selv om påstanden stemmer for de ti første tallene, kan den feile for det ellevte. Eksempler er likevel nyttige: de gir deg en idé, og de kan avsløre et moteksempel.

  Eksempel: Påstand: $n^2 - n + 11$ er et primtall for alle naturlige tall $n$. For $n = 1, 2, \dots, 10$ får du $11, 13, 17, 23, 31, 41, 53, 67, 83, 101$. Alle er primtall. Men for $n = 11$ får du

  $$11^2 - 11 + 11 = 121 = 11^2$$

  Det er ikke et primtall. Ti eksempler var altså ikke nok.

  Slik gjør du det i stedet: bruk eksemplene til å se et mønster. Skriv så beviset med generelle symboler, slik at hvert steg gjelder for alle tilfeller. Vanlig feil: å avslutte med «det stemmer for alle tallene jeg har prøvd, altså er påstanden sann».
- I vektorbevis: skriv lengder som skalarprodukter, $|\vec{p}|^2 = \vec{p} \cdot \vec{p}$, og bruk regnereglene.

  Lengder er vanskelige å regne med direkte, fordi $|\vec{a} + \vec{b}|$ ikke er lik $|\vec{a}| + |\vec{b}|$. Men kvadratet av en lengde er et skalarprodukt, og skalarprodukt kan du gange ut som vanlige parenteser. Da kan du bruke det som er gitt, for eksempel at $\vec{a} \cdot \vec{b} = 0$ når vektorene står vinkelrett.

  Slik gjør du det:
  1. Uttrykk sidene i figuren som vektorer.
  2. Skriv lengden i annen som skalarprodukt av vektoren med seg selv.
  3. Gang ut med de distributive og kommutative reglene.
  4. Sett inn det som er gitt, og forenkle.

  Eksempel: Pytagoras med vektorer. Er $\vec{a} \perp \vec{b}$, så er $\vec{a} \cdot \vec{b} = 0$, og

  $$|\vec{a} + \vec{b}|^2 = (\vec{a} + \vec{b}) \cdot (\vec{a} + \vec{b}) = |\vec{a}|^2 + 2\,\vec{a} \cdot \vec{b} + |\vec{b}|^2 = |\vec{a}|^2 + |\vec{b}|^2$$

  Vanlig feil: å skrive $|\vec{a} + \vec{b}| = |\vec{a}| + |\vec{b}|$. Med $\vec{a} = [3, 0, 0]$ og $\vec{b} = [0, 4, 0]$ er $|\vec{a} + \vec{b}| = 5$, ikke $7$.
- Forklar de bærende ideene med ord: hvorfor virker hvert steg?

  Et bevis skal overbevise en leser, ikke bare vise utregning. På eksamen gir sensor poeng for argumentasjonen. En regnekjede uten ord kan være riktig, men leseren ser ikke hvilken regel du bruker, eller hvorfor siste linje beviser påstanden.

  Slik gjør du det:
  1. Skriv hva som er gitt, og hva du skal vise.
  2. Skriv kort hvilken regel du bruker i hvert viktige steg, for eksempel «fordi $\vec{p} \cdot \vec{q} = \vec{q} \cdot \vec{p}$».
  3. Avslutt med en setning som knytter svaret til påstanden.

  Eksempel: «La $2m + 1$ og $2n + 1$ være to oddetall, der $m$ og $n$ er heltall. Summen er $2m + 2n + 2 = 2(m + n + 1)$. Siden $m + n + 1$ er et heltall, er summen 2 ganger et heltall. Altså er summen et partall.»

  Vanlig feil: å stoppe ved $2(m + n + 1)$ uten konklusjon. Skriv alltid hva uttrykket betyr, og at påstanden dermed er bevist.

## Eksamensoppgaver
### eksamen-2: Et ugyldig bevis med vektorer
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 8
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING
- regel: nyttig-regel-for-vektorer, direkte-bevis

#### a)
**Påstand:** Dersom $|\vec{p}| = |\vec{q}|$, er $\vec{p} + \vec{q}$ ortogonal på $\vec{p} - \vec{q}$.

En elev skriver: «Vi tar $\vec{p} = [3, 4, 0]$ og $\vec{q} = [0, 0, 5]$. Begge har lengde 5. Da er $\vec{p} + \vec{q} = [3, 4, 5]$ og $\vec{p} - \vec{q} = [3, 4, -5]$, og skalarproduktet er $9 + 16 - 25 = 0$. Altså er påstanden riktig.»

Forklar hvorfor dette ikke er et gyldig bevis.

##### Hint
Hvor mange tilfeller har eleven sjekket?

##### Løsning
Eleven har bare vist at påstanden stemmer for ett bestemt par vektorer. Påstanden handler om alle par med samme lengde. Et eksempel kan ikke vise at noe alltid gjelder.

#### b)
Bevis påstanden ved hjelp av vektorregning.

##### Hint
Gang ut $(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q})$ og bruk at $\vec{p} \cdot \vec{q} = \vec{q} \cdot \vec{p}$.

##### Løsning
$$(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q}) = \vec{p} \cdot \vec{p} - \vec{p} \cdot \vec{q} + \vec{q} \cdot \vec{p} - \vec{q} \cdot \vec{q} = |\vec{p}|^2 - |\vec{q}|^2$$
Når $|\vec{p}| = |\vec{q}|$, er dette $0$. Skalarproduktet er null, så vektorene er ortogonale (når ingen av dem er nullvektoren).

## Øvingsoppgaver
### oving-3: Sum av to oddetall
- nivå: lett
- regel: direkte-bevis

#### a)
Bevis at summen av to oddetall alltid er et partall.

##### Hint
Skriv oddetallene som $2m + 1$ og $2n + 1$ der $m$ og $n$ er heltall.

##### Løsning
$$(2m + 1) + (2n + 1) = 2m + 2n + 2 = 2(m + n + 1)$$
Summen er 2 ganger et heltall, altså et partall.

### oving-4: Finn et moteksempel
- nivå: middels
- regel: moteksempel

#### a)
**Påstand:** $n^2 + n + 41$ er et primtall for alle naturlige tall $n$. Vis at påstanden er usann.

##### Hint
Prøv en $n$ som gjør at alle leddene har en felles faktor 41.

##### Løsning
For $n = 40$ er
$$40^2 + 40 + 41 = 40(40 + 1) + 41 = 41 \cdot 40 + 41 = 41^2 = 1681$$
1681 er delelig med 41, så det er ikke et primtall. Ett moteksempel er nok: påstanden er usann.

## Flervalg
### flervalg-1
- regel: direkte-bevis

Hvilket av disse er et gyldig bevis for at produktet av to oddetall er et oddetall?

- [x] $(2m + 1)(2n + 1) = 4mn + 2m + 2n + 1 = 2(2mn + m + n) + 1$, der $m$ og $n$ er heltall.
  Riktig. Produktet er 2 ganger et heltall pluss 1, altså et oddetall. Beviset gjelder for alle par av oddetall.
- [ ] $3 \cdot 5 = 15$ og $7 \cdot 9 = 63$, og begge er oddetall.
  Eksempler er ikke et bevis. De viser bare at påstanden stemmer i to tilfeller.
- [ ] $(2m + 1)(2m + 1) = 4m^2 + 4m + 1 = 2(2m^2 + 2m) + 1$
  Du har brukt samme bokstav for begge tallene. Da har du bare bevist påstanden for et oddetall ganget med seg selv.
- [ ] Anta at $(2m + 1)(2n + 1)$ er et oddetall. Da er det lik $2k + 1$, og påstanden stemmer.
  Du har antatt det du skal bevise. Et direkte bevis starter med antakelsen og regner seg fram til påstanden.

### flervalg-2
- regel: direkte-bevis

Hvordan skriver du et vilkårlig partall og et vilkårlig oddetall i et bevis?

- [x] $2m$ og $2n + 1$, der $m$ og $n$ er heltall.
  Riktig. Med to ulike bokstaver kan tallene være hvilke som helst partall og oddetall.
- [ ] $2$ og $3$
  Det er konkrete tall. Et bevis med konkrete tall gjelder bare for de tallene.
- [ ] $2m$ og $2m + 1$, der $m$ er et heltall.
  Med samme bokstav er oddetallet alltid tallet rett etter partallet. Da har du ikke dekket alle tilfeller.
- [ ] $m$ og $m + 1$, der $m$ er et heltall.
  $m$ er ikke nødvendigvis et partall. Et partall må ha faktoren 2: $2m$.

### flervalg-3
- regel: moteksempel

**Påstand:** Dersom $a^2 > b^2$, er $a > b$. Hvilket valg er et moteksempel?

- [x] $a = -3$ og $b = 1$
  Riktig. $a^2 = 9 > 1 = b^2$, så antakelsen er oppfylt. Men $-3 < 1$, så konklusjonen feiler.
- [ ] $a = 3$ og $b = 1$
  Her stemmer påstanden: $9 > 1$ og $3 > 1$. Et moteksempel må gjøre konklusjonen usann.
- [ ] $a = 1$ og $b = -3$
  Antakelsen er ikke oppfylt, fordi $1 > 9$ er usant. Et moteksempel må oppfylle «dersom»-delen.
- [ ] $a = 2$ og $b = 2$
  Antakelsen er ikke oppfylt, fordi $4 > 4$ er usant.

### flervalg-4
- regel: moteksempel

**Påstand:** $2^n + 1$ er et primtall for alle naturlige tall $n$. Hvilken $n$ gir et moteksempel?

- [x] $n = 3$
  Riktig. $2^3 + 1 = 9 = 3 \cdot 3$, som ikke er et primtall. Ett moteksempel er nok.
- [ ] $n = 1$
  $2^1 + 1 = 3$ er et primtall. Her stemmer påstanden.
- [ ] $n = 2$
  $2^2 + 1 = 5$ er et primtall. Her stemmer påstanden.
- [ ] $n = 4$
  $2^4 + 1 = 17$ er et primtall. Her stemmer påstanden.

### flervalg-5
- regel: nyttig-regel-for-vektorer

$\vec{p} = [2, 1, 2]$ og $\vec{q} = [1, 0, 1]$. Hva er $(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q})$?

- [x] $7$
  Riktig. $|\vec{p}|^2 - |\vec{q}|^2 = 9 - 2 = 7$. Kontroll: $[3, 1, 3] \cdot [1, 1, 1] = 7$.
- [ ] $11$
  Du har lagt sammen kvadratene. Regelen er $|\vec{p}|^2 - |\vec{q}|^2$, med minus.
- [ ] $3 - \sqrt{2}$
  Du har brukt lengdene uten å kvadrere dem. Regelen gir $|\vec{p}|^2 - |\vec{q}|^2$.
- [ ] $19$
  Det er $(\vec{p} + \vec{q}) \cdot (\vec{p} + \vec{q})$. Med $\vec{p} - \vec{q}$ i den andre parentesen faller kryssleddene bort.

### flervalg-6
- regel: nyttig-regel-for-vektorer

$|\vec{p}| = 4$ og $|\vec{q}| = 3$. Hva er $(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q})$?

- [x] $7$
  Riktig. $|\vec{p}|^2 - |\vec{q}|^2 = 16 - 9 = 7$.
- [ ] $1$
  Du har trukket fra lengdene uten å kvadrere. Regelen er $|\vec{p}|^2 - |\vec{q}|^2$.
- [ ] $25$
  Du har lagt sammen kvadratene. Kryssleddene faller bort, og det står minus foran $|\vec{q}|^2$.
- [ ] $0$
  Skalarproduktet er bare 0 når $|\vec{p}| = |\vec{q}|$. Her er lengdene ulike.

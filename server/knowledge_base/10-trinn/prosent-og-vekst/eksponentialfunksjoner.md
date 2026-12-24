---
tittel: Eksponentiell vekst og eksponentialfunksjoner
rekkefølge: 2
---
Når en størrelse endres med samme prosent hver periode, ganges den med den samme vekstfaktoren hver gang. Etter $x$ perioder er startverdien ganget med vekstfaktoren $x$ ganger, og det gir en eksponentialfunksjon.

## Regler
- **Eksponentialfunksjon** (startverdi $c$, vekstfaktor $a$): $$f(x) = c \cdot a^x$$

  En eksponentialfunksjon beskriver noe som ganges med det samme tallet hver periode. $c$ er startverdien, $a$ er vekstfaktoren, og $x$ er antall perioder, for eksempel år.

  Hvorfor potens? Etter én periode har du $c \cdot a$. Etter to perioder har du ganget med $a$ én gang til, altså $c \cdot a^2$. Etter $x$ perioder har du ganget med $a$ $x$ ganger. Med $x = 0$ blir $a^0 = 1$, så $f(0) = c$.

  Eksempel: en kommune har $5000$ innbyggere, og folketallet øker med $2$ prosent per år.

  $$f(x) = 5000 \cdot 1{,}02^x$$

  Etter $10$ år er folketallet $f(10) \approx 6095$.

  Vanlig feil: å regne $(5000 \cdot 1{,}02)^{10}$. Potensen regnes før gangingen, så bare $1{,}02$ skal opphøyes. En annen feil er å blande med $c \cdot a \cdot x$, som er noe helt annet.
- **Vekst eller nedgang**: $$a > 1 \Rightarrow \text{vekst}, \qquad 0 < a < 1 \Rightarrow \text{nedgang}$$

  Vekstfaktoren avgjør om funksjonen vokser eller minker. Er $a$ større enn $1$, blir verdien større for hver periode. Er $a$ mellom $0$ og $1$, blir verdien mindre for hver periode. Med $a = 1$ står verdien stille.

  Ved nedgang blir verdien mindre og mindre, men den blir aldri null. Du tar jo alltid bare en del av det som er igjen.

  Eksempel: $a = 1{,}2$ betyr $20$ prosent vekst per periode. $a = 0{,}8$ betyr $20$ prosent nedgang.

  Et legemiddel i blodet: det er $200$ mg i starten, og $30$ prosent forsvinner hver time. Vekstfaktoren er $0{,}7$. Etter $3$ timer er det igjen

  $$200 \cdot 0{,}7^3 = 68{,}6 \text{ mg}$$

  Vanlig feil: å tro at nedgang krever en negativ vekstfaktor. Vekstfaktoren er alltid positiv. Ved nedgang ligger den mellom $0$ og $1$. Og $a = 0{,}5$ betyr halvering, ikke $50$ prosent vekst.
- **Verdi etter $n$ perioder**: $$K_n = K_0 \cdot V^n$$

  Denne formelen er den samme som $c \cdot a^x$, men med bokstaver som ofte brukes i økonomi. $K_0$ er startverdien, $V$ er vekstfaktoren, og $K_n$ er verdien etter $n$ perioder.

  Hver periode ganges verdien med $V$. Etter $n$ perioder har du ganget med $V$ $n$ ganger.

  Bruk formelen for rentes rente, prisøkning og verditap.

  Eksempel: en bolig koster $3\,000\,000$ kr, og prisen øker med $4$ prosent per år. Etter $5$ år er prisen

  $$3\,000\,000 \cdot 1{,}04^5 \approx 3\,649\,959$$

  Boligen koster omtrent $3{,}65$ millioner kroner.

  Vanlig feil: å regne $K_0 \cdot V \cdot n$. Det gir $3\,000\,000 \cdot 1{,}04 \cdot 5 = 15\,600\,000$ kr, som er helt urimelig. Vekstfaktoren skal opphøyes i $n$, ikke ganges med $n$.
- **Dobling hver periode**: $$f(x) = c \cdot 2^x$$

  Når noe dobles hver periode, er vekstfaktoren $2$. Det er det samme som $100$ prosent vekst per periode. Funksjonen blir da $c \cdot 2^x$.

  Dobling gir svært rask vekst etter hvert. Hver periode legges det til like mye som alt du hadde fra før.

  Eksempel: en bakteriekultur har $50$ bakterier og dobles hver time.

  $$f(x) = 50 \cdot 2^x$$

  Etter $10$ timer er det $50 \cdot 2^{10} = 50 \cdot 1024 = 51\,200$ bakterier.

  Det samme gjelder halvering, men da er vekstfaktoren $0{,}5$.

  Vanlig feil: å tenke lineært og regne $50 \cdot 2 \cdot 10 = 1000$. Det er altfor lite. Doblingen skjer på det nye antallet hver gang.

## Nøkkelpunkter
- Lineær vekst: samme tillegg i kroner hver periode. Eksponentiell vekst: samme prosent, altså samme faktor, hver periode.

  Ved lineær vekst legges det samme beløpet til hver periode, for eksempel $500$ kr per år. Ved eksponentiell vekst er det prosenten som er den samme. Da ganges verdien med den samme faktoren hver periode, og tillegget i kroner blir større og større.

  Eksempel: to kontoer starter med $10\,000$ kr. Konto A får $500$ kr hvert år. Konto B får $5$ prosent rente hvert år.

  Etter ett år har begge $10\,500$ kr. Etter to år har A $11\,000$ kr, mens B har $10\,500 \cdot 1{,}05 = 11\,025$ kr. B får mer fordi $5$ prosent nå regnes av et større beløp.

  I en tabell kjenner du dem igjen slik: lik differanse betyr lineær vekst, og likt forhold betyr eksponentiell vekst.

  Vanlig feil: å tro at $5$ prosent av $10\,000$ kr gir $500$ kr hvert år for alltid. Det gjelder bare uten rentes rente.
- Les startverdi og vekstfaktor rett fra uttrykket: $15\,000 \cdot 1{,}035^x$ betyr 15 000 i starten og 3,5 % vekst per periode.

  I uttrykket $c \cdot a^x$ kan du lese av startverdien og vekstfaktoren direkte. Tallet foran potensen er startverdien. Tallet som opphøyes, er vekstfaktoren.

  Slik finner du prosenten:

  1. Er vekstfaktoren større enn $1$, trekker du fra $1$. $1{,}035 - 1 = 0{,}035$, som er $3{,}5$ prosent vekst.
  2. Er vekstfaktoren mindre enn $1$, trekker du den fra $1$. $1 - 0{,}92 = 0{,}08$, som er $8$ prosent nedgang.

  Eksempel: $15\,000 \cdot 1{,}035^x$ betyr $15\,000$ i starten og $3{,}5$ prosent vekst per periode. $2400 \cdot 0{,}92^x$ betyr $2400$ i starten og $8$ prosent nedgang per periode.

  Vanlig feil: å lese $1{,}035$ som $35$ prosent eller $103{,}5$ prosent vekst. Desimalene etter komma gir prosenten: $0{,}035$ er $3{,}5$ prosent.
- Når vil verdien passere et visst beløp? Bruk skjæring med en vannrett linje i GeoGebra, eller prøv deg fram i et regneark.

  En vanlig oppgave er å finne når en verdi passerer et bestemt beløp. Da skal du finne $x$ slik at $f(x)$ blir lik beløpet. Grafisk er det skjæringspunktet mellom grafen og en vannrett linje i høyden til beløpet.

  Slik gjør du det i GeoGebra:

  1. Skriv `f(x) = 15000*1.035^x`. GeoGebra bruker punktum som desimaltegn.
  2. Skriv `g(x) = 20000`. Det er en vannrett linje.
  3. Skriv `Skjæring(f, g)`.

  Eksempel: skjæringspunktet har $x \approx 8{,}36$. Legges renten til én gang per år, må du runde opp til $9$ hele år. Sjekk: $15\,000 \cdot 1{,}035^8 \approx 19\,752$ kr og $15\,000 \cdot 1{,}035^9 \approx 20\,443$ kr.

  I et regneark lager du én rad per år og ser hvilket år verdien først er over beløpet.

  Vanlig feil: å runde ned til $8$ år. Da er beløpet ennå ikke passert.
- Eksponentiell vekst starter ofte sakte, men går til slutt forbi all lineær vekst. Se figuren [Lineær og eksponentiell vekst](kb:10-trinn/prosent-og-vekst/figur/lineaer-og-eksponentiell-vekst).

  Figuren sammenligner to kontoer som begge starter med $1000$ kr. Konto A får et fast tillegg i kroner hvert år. Det er lineær vekst. Konto B får en fast prosent i rente hvert år. Det er eksponentiell vekst. Med glidebryterne endrer du tillegget fra $50$ til $300$ kr og renten fra $1$ til $15$ prosent. En loddrett strek viser året da B går forbi A.

  Eksempel: med $100$ kr i tillegg og $5$ prosent rente går B forbi A etter $27$ år. Da har A $3700$ kr og B omtrent $3733$ kr.

  Prøv selv:

  1. Øk tillegget til $200$ kr. Nå tar det $49$ år før B går forbi.
  2. Sett tillegget tilbake til $100$ kr og øk renten til $10$ prosent. Nå går B forbi etter bare $2$ år.

  Hvorfor vinner B til slutt? Når B har mer enn $2000$ kr, er $5$ prosent rente mer enn $100$ kr. Fra da av vokser B mer enn A hvert år, og forspranget til A krymper til B går forbi.

  Vanlig feil: å se bare på de første årene og konkludere med at fast tillegg alltid er best.

## Eksamensoppgaver
### eksamen-2: Tolk en sparemodell
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 2
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_25
- regel: eksponentialfunksjon, verdi-etter-n-perioder

#### a)
Sara setter 15 000 kroner på en sparekonto. Hun regner ut hvor mange kroner hun har på kontoen etter $x$ år med funksjonen
$$f(x) = 15\,000 \cdot 1{,}035^x$$
Hva forteller tallet 15 000, vekstfaktoren 1,035 og $x$ om sparingen?

##### Hint
Hva er $f(0)$? Hvilken prosent svarer vekstfaktoren 1,035 til?

##### Løsning
- 15 000 er beløpet Sara setter inn, altså startverdien: $f(0) = 15\,000$.
- 1,035 er vekstfaktoren. Beløpet øker med 3,5 % hvert år, så renten er 3,5 %.
- $x$ er antall år pengene har stått på kontoen.

#### b)
Hvor mange kroner har Sara på kontoen etter 12 år?

##### Hint
Regn ut $f(12)$ med kalkulator eller CAS.

##### Løsning
$$f(12) = 15\,000 \cdot 1{,}035^{12} \approx 22\,666$$
Etter 12 år har Sara omtrent 22 666 kroner på kontoen.

##### Svar
[kroner etter 12 år] tall: 22666 ± 1

### eksamen-3: Dobling eller fast beløp?
- eksamen: 10. trinn vår 2023
- dato: 2023-05-22
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v23_del2.pdf
- side: 8
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_utrinn_V%C3%A5r_23
- regel: dobling-hver-periode

#### a)
Bestemor gir Emil to valg. Valg A: 50 000 kroner i dag. Valg B: en sparegris med 1 krone i dag, der beløpet blir doblet ved slutten av hver dag i 16 dager.

Hvilket valg gir mest penger? Begrunn svaret med utregninger.

##### Hint
Beløpet etter $x$ dager er $2^x$. Regn ut $2^{16}$, eller lag en tabell i regneark.

##### Løsning
Etter $x$ dager har Emil $f(x) = 1 \cdot 2^x$ kroner.
$$f(15) = 2^{15} = 32\,768, \qquad f(16) = 2^{16} = 65\,536$$
Etter 16 dager har Emil 65 536 kroner, som er mer enn 50 000 kroner. Dobling lønner seg best. Legg merke til at beløpet bare er 32 768 kroner dagen før: hele 32 768 kroner kommer den siste dagen.

##### Svar
[valg B etter 16 dager (kr)] tall: 65536

## Øvingsoppgaver
### oving-3: Verditap på bil
- nivå: middels
- regel: verdi-etter-n-perioder, vekst-eller-nedgang

#### a)
En bil koster 280 000 kroner og taper 15 % av verdien hvert år. Hva er bilen verdt etter 4 år?

##### Hint
Vekstfaktoren ved 15 % nedgang er 0,85.

##### Løsning
$$280\,000 \cdot 0{,}85^4 \approx 146\,162$$
Bilen er verdt omtrent 146 000 kroner etter 4 år.

##### Svar
[verdi etter 4 år (kr)] tall: 146162 ± 200

### oving-4: Når er beløpet doblet?
- nivå: vanskelig
- regel: verdi-etter-n-perioder

#### a)
Du setter 10 000 kroner i banken med 6 % rente per år. Etter hvor mange hele år er beløpet mer enn doblet?

##### Hint
Finn den minste $n$ der $1{,}06^n > 2$. Prøv deg fram med kalkulator, eller bruk regneark eller GeoGebra.

##### Løsning
$$1{,}06^{11} \approx 1{,}898, \qquad 1{,}06^{12} \approx 2{,}012$$
Etter 12 år er beløpet mer enn doblet: $10\,000 \cdot 1{,}06^{12} \approx 20\,122$ kroner.

##### Svar
[år] tall: 12

### oving-5: Les av uttrykket
- nivå: lett
- regel: eksponentialfunksjon, vekst-eller-nedgang

#### a)
Antall elever i en skolekrets er gitt ved $f(x) = 800 \cdot 0{,}9^x$, der $x$ er antall år fra nå. Hvor mange elever er det nå, og hvor mange prosent synker elevtallet med per år? Regn ut $f(2)$.

##### Hint
Startverdien er tallet foran potensen. Vekstfaktoren $0{,}9 = 1 - 0{,}1$.

##### Løsning
Det er 800 elever nå, og elevtallet synker med 10 % per år.
$$f(2) = 800 \cdot 0{,}9^2 = 800 \cdot 0{,}81 = 648$$

##### Svar
[elever nå] tall: 800
[nedgang per år (%)] tall: 10
[f(2)] tall: 648

## Flervalg
### flervalg-1
- regel: eksponentialfunksjon

Funksjonen er $f(x) = 4000 \cdot 1{,}05^x$. Regn ut $f(2)$.

- [x] $4410$
  Riktig. Potensen først: $1{,}05^2 = 1{,}1025$. Så $4000 \cdot 1{,}1025 = 4410$.
- [ ] $4400$
  Du har lagt til $200$ to ganger, som ved lineær vekst. Andre gang er det $5$ % av $4200$, altså $210$.
- [ ] $8400$
  Du har regnet $4000 \cdot 1{,}05 \cdot 2$. Eksponenten betyr at du ganger med $1{,}05$ to ganger.
- [ ] $17\,640\,000$
  Du har regnet $(4000 \cdot 1{,}05)^2$. Bare $1{,}05$ skal opphøyes.

### flervalg-2
- regel: eksponentialfunksjon

En kommune har $2000$ innbyggere, og folketallet øker med $3$ % per år. Hvilken modell gir folketallet etter $x$ år?

- [x] $2000 \cdot 1{,}03^x$
  Riktig. Startverdien er $2000$, og $3$ % vekst gir vekstfaktoren $1{,}03$.
- [ ] $2000 \cdot 1{,}3^x$
  $1{,}3$ betyr $30$ % vekst. $3$ % gir $1{,}03$.
- [ ] $2000 \cdot 0{,}03^x$
  $0{,}03$ er bare økningen. Med den som vekstfaktor ville folketallet nesten forsvunnet etter ett år.
- [ ] $2000 + 60x$
  Det er en lineær modell, der folketallet øker med $60$ hvert år. Med fast prosent blir økningen større for hvert år.

### flervalg-3
- regel: vekst-eller-nedgang

Hvilken funksjon beskriver en nedgang?

- [x] $500 \cdot 0{,}8^x$
  Riktig. Vekstfaktoren $0{,}8$ ligger mellom $0$ og $1$, så verdien blir mindre for hver periode.
- [ ] $500 \cdot 1{,}2^x$
  $1{,}2 > 1$ gir vekst på $20$ % per periode.
- [ ] $500 \cdot 1{,}08^x$
  $1{,}08 > 1$ gir vekst på $8$ % per periode.
- [ ] $0{,}5 \cdot 3^x$
  Startverdien er liten, men vekstfaktoren $3 > 1$ gir vekst. Det er vekstfaktoren som avgjør.

### flervalg-4
- regel: vekst-eller-nedgang

Hva betyr vekstfaktoren $0{,}92$?

- [x] En nedgang på $8$ % per periode
  Riktig. $1 - 0{,}92 = 0{,}08$, altså $8$ % nedgang. Det er $92$ % igjen etter hver periode.
- [ ] En nedgang på $92$ % per periode
  $0{,}92$ er den delen som er igjen. Nedgangen er $1 - 0{,}92 = 0{,}08$.
- [ ] En vekst på $8$ % per periode
  En vekstfaktor under $1$ betyr nedgang. Vekst på $8$ % gir $1{,}08$.
- [ ] En vekst på $92$ % per periode
  Vekst på $92$ % ville gitt vekstfaktoren $1{,}92$. $0{,}92$ er under $1$, så det er nedgang.

### flervalg-5
- regel: verdi-etter-n-perioder

En bil koster $200\,000$ kr og taper $10$ % av verdien hvert år. Hva er den verdt etter $3$ år?

- [x] $145\,800$ kr
  Riktig. $200\,000 \cdot 0{,}9^3 = 200\,000 \cdot 0{,}729 = 145\,800$ kr.
- [ ] $140\,000$ kr
  Du har trukket fra $20\,000$ kr hvert år. Hvert år taper bilen $10$ % av verdien den har da, og tapet blir mindre.
- [ ] $540\,000$ kr
  Du har regnet $200\,000 \cdot 0{,}9 \cdot 3$. Vekstfaktoren skal opphøyes i $3$, ikke ganges med $3$.
- [ ] $200$ kr
  Du har brukt $0{,}1$ som vekstfaktor. Den delen som er igjen hvert år, er $0{,}9$.

### flervalg-6
- regel: eksponentialfunksjon

Sara har $f(x) = 15\,000 \cdot 1{,}035^x$ kroner på kontoen etter $x$ år. Hvor mange prosent rente får hun per år?

- [x] $3{,}5$ %
  Riktig. Vekstfaktoren er $1{,}035$, og $1{,}035 - 1 = 0{,}035$, altså $3{,}5$ %.
- [ ] $35$ %
  $35$ % ville gitt vekstfaktoren $1{,}35$. Desimalene etter komma gir prosenten: $0{,}035 = 3{,}5$ %.
- [ ] $103{,}5$ %
  $103{,}5$ % er hvor mye hun har etter ett år i forhold til starten. Renten er $103{,}5 - 100 = 3{,}5$ %.
- [ ] $1{,}035$ %
  $1{,}035$ er vekstfaktoren, ikke prosenten. Trekk fra $1$ og gang med $100$.

### flervalg-7
- regel: dobling-hver-periode

En bakteriekultur har $30$ bakterier og dobles hver time. Hvor mange bakterier er det etter $5$ timer?

- [x] $960$
  Riktig. $30 \cdot 2^5 = 30 \cdot 32 = 960$.
- [ ] $300$
  Du har regnet $30 \cdot 2 \cdot 5$, som om veksten er lineær. Doblingen skjer på det nye antallet hver gang.
- [ ] $480$
  Du har regnet $30 \cdot 2^4$. Etter $5$ timer er antallet doblet $5$ ganger.
- [ ] $1920$
  Du har regnet $30 \cdot 2^6$. Etter $5$ timer er antallet doblet $5$ ganger, ikke $6$.

### flervalg-8
- regel: dobling-hver-periode

En sparegris har $1$ krone, og beløpet dobles hver dag. Etter hvor mange dager er det første gang over $1000$ kroner?

- [x] $10$ dager
  Riktig. $2^9 = 512$ og $2^{10} = 1024$. Etter $10$ dager er beløpet over $1000$ kr.
- [ ] $9$ dager
  Etter $9$ dager er det $2^9 = 512$ kr. Det er ikke over $1000$ kr ennå.
- [ ] $500$ dager
  Du har regnet som om beløpet øker med $2$ kr per dag. Ved dobling ganges beløpet med $2$ hver dag.
- [ ] $11$ dager
  Etter $11$ dager er det $2048$ kr, men allerede etter $10$ dager er det $1024$ kr, som er over $1000$.

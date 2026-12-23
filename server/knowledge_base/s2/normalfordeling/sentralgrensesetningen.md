---
tittel: Sentralgrensesetningen
rekkefølge: 2
---
Sentralgrensesetningen sier at summen og gjennomsnittet av mange uavhengige variabler med samme fordeling er tilnærmet normalfordelt. Gjennomsnittet sprer seg mindre enn enkeltmålingene, og spredningen avtar med $\sqrt{n}$.

## Regler
- **Summen** $S = X_1 + \dots + X_n$: $$E(S) = n\,\mu \qquad \mathrm{SD}(S) = \sqrt{n}\,\sigma$$

  $S$ er summen av $n$ uavhengige variabler, og hver av dem har forventning $\mu$ og standardavvik $\sigma$. Forventningen til summen er $n$ ganger forventningen til én variabel. Standardavviket vokser bare med $\sqrt{n}$.

  Hvorfor: forventninger kan alltid legges sammen. For uavhengige variabler kan også variansene legges sammen. Da er $\mathrm{Var}(S) = n\sigma^2$, og standardavviket blir $\sqrt{n\sigma^2} = \sqrt{n}\,\sigma$. Tilfeldige avvik i hver sin retning nuller hverandre delvis ut.

  Bruk formlene når oppgaven spør om en total: samlet vekt, samlet salg eller summen av poeng.

  Eksempel: hver kunde i en kafé handler for $\mu = 60$ kr med $\sigma = 20$ kr. For 100 kunder er

  $$E(S) = 100 \cdot 60 = 6000 \qquad \mathrm{SD}(S) = \sqrt{100} \cdot 20 = 200$$

  Vanlig feil: å regne $\mathrm{SD}(S) = n\sigma = 2000$. Det ville bare stemt om alle kundene handlet nøyaktig likt, og da er de ikke uavhengige.
- **Gjennomsnittet** $\bar X = \frac{S}{n}$: $$E\left(\bar X\right) = \mu \qquad \mathrm{SD}\left(\bar X\right) = \frac{\sigma}{\sqrt{n}}$$

  Gjennomsnittet $\bar X$ har samme forventning som én måling. Men det sprer seg mindre: standardavviket er delt på $\sqrt{n}$.

  Hvorfor: $\bar X = \frac{S}{n}$. Når du deler en variabel på $n$, deles både forventningen og standardavviket på $n$:

  $$E\left(\bar X\right) = \frac{n\mu}{n} = \mu \qquad \mathrm{SD}\left(\bar X\right) = \frac{\sqrt{n}\,\sigma}{n} = \frac{\sigma}{\sqrt{n}}$$

  Bruk formlene når oppgaven spør om gjennomsnittet av flere målinger.

  Eksempel: i kafeen er $\mu = 60$ kr og $\sigma = 20$ kr. Gjennomsnittet for 100 kunder har forventning $60$ kr og standardavvik $\frac{20}{\sqrt{100}} = 2$ kr.

  Merk at du må firedoble $n$ for å halvere standardavviket. Det er derfor store utvalg er dyre å få presise.

  Vanlig feil: å bruke $\sigma$ som standardavvik for gjennomsnittet. Da overser du at gjennomsnittet er mye mer stabilt enn én måling.
- **Sentralgrensesetningen** (stor $n$): $$S \text{ og } \bar X \text{ er tilnærmet normalfordelt}$$

  Setningen sier at summen og gjennomsnittet av mange uavhengige variabler med samme fordeling blir tilnærmet normalfordelt. Det gjelder uansett hvilken fordeling hver enkelt variabel har. Den kan være flat, skjev eller bare ha to verdier.

  Hvorfor: store tilfeldige avvik i samme retning er sjeldne. De fleste summer havner nær midten, og fordelingen blir klokkeformet. Hvor stor $n$ må være, avhenger av hvor skjev fordelingen er. $n \geq 30$ er en vanlig tommelfingerregel.

  Bruk setningen når du skal finne sannsynligheter for en sum eller et gjennomsnitt, og fordelingen til hver variabel ikke er normal.

  Eksempel: i kafeen er beløpet per kunde skjevt fordelt, men summen for 100 kunder er tilnærmet normalfordelt med forventning $6000$ og standardavvik $200$. Da er

  $$P(S > 6400) \approx 1 - G\left(\frac{6400 - 6000}{200}\right) = 1 - G(2) = 0{,}0228$$

  Vanlig feil: å tro at hver enkelt $X_i$ blir normalfordelt. Det er bare summen og gjennomsnittet som blir det.
- **Normaltilnærming til binomisk fordeling** (tommelfingerregel: $np$ og $n(1 - p)$ større enn 5): $$\mu = np \qquad \sigma = \sqrt{np(1 - p)}$$

  En binomisk fordeling med stor $n$ kan erstattes med en normalfordeling med samme forventning og standardavvik. Da kan du bruke tabellen for $G$ i stedet for å summere mange binomiske sannsynligheter.

  Hvorfor: binomisk fordelt $X$ er en sum av $n$ uavhengige forsøk. Sentralgrensesetningen gir da at $X$ er tilnærmet normalfordelt. Tommelfingerregelen sikrer at fordelingen ikke er for skjev.

  Eksempel: 30 % av kundene kjøper dessert. Av 400 kunder er antallet $X$ binomisk med $np = 120$ og $n(1 - p) = 280$. Begge er større enn 5, og

  $$\mu = 120 \qquad \sigma = \sqrt{400 \cdot 0{,}3 \cdot 0{,}7} \approx 9{,}17$$

  Da er $P(X > 140) \approx 1 - G\left(\frac{140 - 120}{9{,}17}\right) = 1 - G(2{,}18) \approx 0{,}015$. Den binomiske fordelingen gir om lag $0{,}014$, nesten det samme.

  Vanlig feil: å glemme kvadratroten og bruke $\sigma = np(1 - p) = 84$. Det er variansen.

## Nøkkelpunkter
- Argument for setningen: simuler summen av mange terningkast og lag histogram. Fordelingen til ett kast er flat, men histogrammet for summen blir klokkeformet.

  Du kan se sentralgrensesetningen virke ved å simulere. Ett terningkast er jevnt fordelt: alle tallene $1$ til $6$ har sannsynlighet $\frac{1}{6}$, så histogrammet er flatt. Summen av to kast er trekantformet, med 7 som vanligste sum. Summen av ti kast er tydelig klokkeformet.

  Slik gjør du det:

  1. Simuler for eksempel 10 terningkast og regn ut summen.
  2. Gjenta mange ganger, for eksempel 10 000.
  3. Lag et histogram av summene.

  I Python kan det se slik ut:

  ```python
  import random
  summer = [sum(random.randint(1, 6) for _ in range(10)) for _ in range(10000)]
  ```

  Eksempel: ett kast har $\mu = 3{,}5$ og $\sigma \approx 1{,}71$. Summen av 10 kast har $E(S) = 35$ og $\mathrm{SD}(S) = \sqrt{10} \cdot 1{,}71 \approx 5{,}4$. Histogrammet blir en klokke med toppen ved 35, og de fleste summene ligger mellom om lag 24 og 46.

  Vanlig feil: å simulere for få summer. Med bare 20 gjentakelser blir histogrammet ujevnt, og formen er vanskelig å se.
- Er hver $X_i$ normalfordelt fra før, er $S$ og $\bar X$ normalfordelt for alle $n$.

  Summen av uavhengige normalfordelte variabler er alltid nøyaktig normalfordelt. Da trenger du ikke sentralgrensesetningen, og $n$ trenger ikke være stor. Formlene for forventning og standardavvik gjelder som før.

  Bruk dette når oppgaven sier at hver måling er normalfordelt, og spør om summen eller gjennomsnittet av noen få målinger.

  Eksempel: bremselengden er normalfordelt med $\mu = 45$ m og $\sigma = 2{,}5$ m. Gjennomsnittet av bare 4 målinger er normalfordelt med standardavvik $\frac{2{,}5}{\sqrt{4}} = 1{,}25$ m. Da er

  $$P\left(\bar X > 47\right) = 1 - G\left(\frac{47 - 45}{1{,}25}\right) = 1 - G(1{,}6) \approx 0{,}055$$

  Svaret er eksakt, ikke en tilnærming.

  Vanlig feil: å si at normalfordeling ikke kan brukes fordi $n$ er liten. Det gjelder bare når enkeltmålingene ikke er normalfordelt.
- Bruk $\frac{\sigma}{\sqrt{n}}$ for gjennomsnitt og $\sqrt{n}\,\sigma$ for sum. Å blande dem er den vanligste feilen.

  Summen og gjennomsnittet har svært ulik spredning. Summen sprer seg mer jo flere ledd den har. Gjennomsnittet sprer seg mindre. Velger du feil formel, blir $z$-verdien og sannsynligheten helt feil.

  Slik gjør du det: les spørsmålet og avgjør om det gjelder en total eller et gjennomsnitt. Skriv så opp forventning og standardavvik for akkurat den størrelsen før du standardiserer.

  Eksempel: en heis er godkjent for 800 kg. Personer veier $\mu = 80$ kg med $\sigma = 12$ kg. For 9 personer har summen forventning $720$ kg og standardavvik $\sqrt{9} \cdot 12 = 36$ kg:

  $$P(S > 800) = 1 - G\left(\frac{800 - 720}{36}\right) = 1 - G(2{,}22) \approx 0{,}013$$

  Gjennomsnittet har standardavvik $\frac{12}{\sqrt{9}} = 4$ kg. Det gir samme svar: $P\left(\bar X > \frac{800}{9}\right)$ er den samme hendelsen.

  Vanlig feil: å bruke $4$ kg som standardavvik for summen. Da blir $z = 20$, og sannsynligheten blir feilaktig null.
- Binomisk fordeling er en sum av $n$ variabler som er 0 eller 1. Derfor kan den tilnærmes med en normalfordeling når $n$ er stor.

  Tenk på hvert forsøk som en variabel $X_i$ som er $1$ ved suksess og $0$ ellers. Da er antall suksesser $X = X_1 + X_2 + \dots + X_n$. En binomisk variabel er altså en sum.

  Hver $X_i$ har forventning $p$ og varians $p(1 - p)$. Formlene for en sum gir da

  $$E(X) = np \qquad \mathrm{SD}(X) = \sqrt{n \cdot p(1 - p)}$$

  Det er akkurat formlene for binomisk fordeling. Siden $X$ er en sum av mange uavhengige ledd, sier sentralgrensesetningen at $X$ er tilnærmet normalfordelt når $n$ er stor.

  Eksempel: du kaster en mynt 100 ganger. Antall kron har $\mu = 50$ og $\sigma = \sqrt{100 \cdot 0{,}5 \cdot 0{,}5} = 5$. Med tommelfingerregelen for $\pm 2\sigma$ får du mellom 40 og 60 kron i om lag $95\,\%$ av seriene.

  Vanlig feil: å bruke tilnærmingen når $np$ er liten. Med $n = 50$ og $p = 0{,}02$ er $np = 1$, og fordelingen er for skjev.

## Eksamensoppgaver
### eksamen-3: Hvor mange spinn trengs?
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 6
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING
- regel: summen, sentralgrensesetningen

#### a)
Et lykkehjul gir 0 eller 6 poeng, med like stor sannsynlighet. La $X$ være poengene i ett spinn. Bestem $E(X)$, og vis at $\mathrm{SD}(X) = 3$.

##### Hint
Bruk $E(X) = \sum x \cdot P(X = x)$ og $\mathrm{Var}(X) = \sum (x - \mu)^2 \cdot P(X = x)$.

##### Løsning
$$E(X) = 0 \cdot \frac{1}{2} + 6 \cdot \frac{1}{2} = 3$$
$$\mathrm{Var}(X) = (0 - 3)^2 \cdot \frac{1}{2} + (6 - 3)^2 \cdot \frac{1}{2} = 9 \qquad \mathrm{SD}(X) = 3$$

##### Svar
[E(X)] tall: 3

#### b)
Ola spinner mange ganger og summerer poengene. Hvor mange spinn må han gjøre for at det skal være omtrent 5 % sannsynlighet for at summen avviker mer enn 48 poeng fra forventet sum?

##### Hint
Summen er tilnærmet normalfordelt. Omtrent 95 % ligger innenfor to standardavvik, så 48 poeng må være $2\,\mathrm{SD}(S)$.

##### Løsning
$$2 \cdot \mathrm{SD}(S) = 48 \quad\Rightarrow\quad \sqrt{n} \cdot 3 = 24 \quad\Rightarrow\quad \sqrt{n} = 8 \quad\Rightarrow\quad n = 64$$
Ola må spinne omtrent 64 ganger.

##### Svar
tall: 64

### eksamen-4: Bremselengde for vinterdekk
- eksamen: S2 høst 2023
- dato: 2023-11-20
- del: 2
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H23_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2023_h%C3%B8st_L%C3%98SNING
- regel: gjennomsnittet

#### a)
Bremselengden $X$ for en type dekk under bestemte forhold er normalfordelt med $\mu = 45$ m og $\sigma = 2{,}5$ m. Bestem sannsynligheten for at bremselengden i en tilfeldig måling er lengre enn 49 meter.

##### Hint
Bruk CAS eller standardiser: $z = \frac{49 - 45}{2{,}5}$.

##### Løsning
$$P(X > 49) = 1 - G(1{,}6) \approx 0{,}055$$

##### Svar
tall: 0,055 ± 0,001

#### b)
Bestem $k$ slik at $P(X < k) = 0{,}9$. Gi en praktisk tolkning.

##### Hint
Finn $z$ med $G(z) = 0{,}9$, eller bruk invers normalfordeling i CAS.

##### Løsning
$$G(z) = 0{,}9 \quad\Rightarrow\quad z \approx 1{,}2816 \qquad k = 45 + 1{,}2816 \cdot 2{,}5 \approx 48{,}2$$
I 90 % av målingene er bremselengden kortere enn omtrent 48,2 meter.

#### c)
Bestem sannsynligheten for at gjennomsnittet av 20 målinger er mindre enn 46 meter.

##### Hint
Gjennomsnittet er normalfordelt med forventning 45 og standardavvik $\frac{2{,}5}{\sqrt{20}}$.

##### Løsning
$$\mathrm{SD}\left(\bar X\right) = \frac{2{,}5}{\sqrt{20}} \approx 0{,}559$$
$$P\left(\bar X < 46\right) = G\left(\frac{46 - 45}{0{,}559}\right) = G(1{,}79) \approx 0{,}963$$

##### Svar
tall: 0,963 ± 0,002

## Øvingsoppgaver
### oving-3: Hvor stort utvalg trengs?
- nivå: vanskelig
- regel: gjennomsnittet

#### a)
En maskin fyller juice i kartonger. Fyllmengden har standardavvik 4 ml. Hvor mange kartonger må vi måle for at det skal være minst 95 % sannsynlighet for at gjennomsnittet avviker mindre enn 1 ml fra den virkelige forventningen?

##### Hint
$P\left(|\bar X - \mu| < 1{,}96 \cdot \mathrm{SD}(\bar X)\right) = 0{,}95$. Krev at $1{,}96 \cdot \frac{4}{\sqrt{n}} \leq 1$.

##### Løsning
$$1{,}96 \cdot \frac{4}{\sqrt{n}} \leq 1 \quad\Rightarrow\quad \sqrt{n} \geq 7{,}84 \quad\Rightarrow\quad n \geq 61{,}5$$
Vi må måle minst 62 kartonger.

##### Svar
tall: 62

## Flervalg
### flervalg-1
- regel: summen

Hver kunde i en kafé handler for $\mu = 60$ kr med $\sigma = 20$ kr, uavhengig av de andre. Hva er standardavviket til summen $S$ for 100 kunder?

- [x] $200$ kr
  Riktig. $\mathrm{SD}(S) = \sqrt{100} \cdot 20 = 200$.
- [ ] $2000$ kr
  Du har ganget $\sigma$ med $n$. For uavhengige kunder legges variansene sammen, så standardavviket vokser med $\sqrt{n}$.
- [ ] $2$ kr
  Det er standardavviket til gjennomsnittet, $\frac{20}{\sqrt{100}}$. Summen sprer seg mer, ikke mindre.
- [ ] $40\,000$ kr
  Det er variansen til summen, $100 \cdot 20^2$. Standardavviket er kvadratroten, $200$.

### flervalg-2
- regel: gjennomsnittet

Personer veier $\mu = 80$ kg med $\sigma = 12$ kg. Hva er standardavviket til gjennomsnittsvekten $\bar X$ for 9 tilfeldige personer?

- [x] $4$ kg
  Riktig. $\mathrm{SD}\left(\bar X\right) = \frac{12}{\sqrt{9}} = 4$.
- [ ] $36$ kg
  Det er standardavviket til summen, $\sqrt{9} \cdot 12$. Gjennomsnittet har $\frac{\sigma}{\sqrt{n}}$.
- [ ] $12$ kg
  Det er standardavviket for én person. Gjennomsnittet av flere sprer seg mindre.
- [ ] Omtrent $1{,}33$ kg
  Du har delt på $n = 9$. Du skal dele på $\sqrt{n} = 3$.

### flervalg-3
- regel: summen, sentralgrensesetningen

En heis er godkjent for 800 kg. Personer veier $\mu = 80$ kg med $\sigma = 12$ kg. Hvilken $z$-verdi bruker du for $P(S > 800)$ når 9 personer går inn?

- [x] $z \approx 2{,}22$
  Riktig. $E(S) = 720$ og $\mathrm{SD}(S) = \sqrt{9} \cdot 12 = 36$, så $z = \frac{800 - 720}{36} \approx 2{,}22$.
- [ ] $z = 20$
  Du har brukt $4$ kg, standardavviket til gjennomsnittet, for summen. Summen har $\sqrt{n}\,\sigma = 36$.
- [ ] $z \approx 0{,}74$
  Du har brukt $n\sigma = 108$. Standardavviket til summen er $\sqrt{n}\,\sigma = 36$.
- [ ] $z \approx 6{,}67$
  Du har brukt $\sigma = 12$ for én person. Summen av 9 personer har standardavvik $36$.

### flervalg-4
- regel: sentralgrensesetningen

Hva sier sentralgrensesetningen?

- [x] Summen av mange uavhengige variabler med samme fordeling er tilnærmet normalfordelt, uansett fordelingen til hver variabel.
  Riktig. Det gjelder også gjennomsnittet. Hver enkelt variabel kan være flat, skjev eller bare ha to verdier.
- [ ] Hver enkelt variabel $X_i$ blir normalfordelt når $n$ er stor.
  Fordelingen til hver $X_i$ endrer seg ikke. Det er summen og gjennomsnittet som blir tilnærmet normalfordelt.
- [ ] Den gjelder bare når hver $X_i$ er normalfordelt.
  Da er summen nøyaktig normalfordelt, og du trenger ikke setningen. Styrken er at den gjelder for alle fordelinger.
- [ ] Standardavviket til summen blir mindre når $n$ øker.
  Standardavviket til summen vokser med $\sqrt{n}$. Det er gjennomsnittet som får mindre spredning.

### flervalg-5
- regel: sentralgrensesetningen, gjennomsnittet

Bremselengden er normalfordelt med $\mu = 45$ m og $\sigma = 2{,}5$ m. Kan du bruke normalfordeling for gjennomsnittet av bare 4 målinger?

- [x] Ja. Hver måling er normalfordelt, så gjennomsnittet er nøyaktig normalfordelt.
  Riktig. Summen av uavhengige normalfordelte variabler er alltid normalfordelt. Standardavviket er $\frac{2{,}5}{\sqrt{4}} = 1{,}25$ m.
- [ ] Nei, $n = 4$ er for lite for sentralgrensesetningen.
  Kravet om stor $n$ gjelder bare når enkeltmålingene ikke er normalfordelt.
- [ ] Ja, men bare tilnærmet, ifølge sentralgrensesetningen.
  Her er svaret eksakt, ikke en tilnærming. Hver måling er normalfordelt fra før.
- [ ] Nei, et gjennomsnitt er aldri normalfordelt.
  Gjennomsnittet av normalfordelte målinger er normalfordelt, og for stor $n$ blir det tilnærmet normalfordelt uansett.

### flervalg-6
- regel: normaltilnaerming-til-binomisk-fordeling

$X$ er binomisk med $n = 400$ og $p = 0{,}3$. Hvilket standardavvik bruker du i normaltilnærmingen?

- [x] $\sigma = \sqrt{84} \approx 9{,}17$
  Riktig. $\sigma = \sqrt{np(1 - p)} = \sqrt{400 \cdot 0{,}3 \cdot 0{,}7} = \sqrt{84}$.
- [ ] $\sigma = 84$
  Det er variansen $np(1 - p)$. Standardavviket er kvadratroten av den.
- [ ] $\sigma = 120$
  Det er forventningen $np$, ikke standardavviket.
- [ ] $\sigma = \sqrt{120} \approx 10{,}95$
  Du har glemt faktoren $1 - p = 0{,}7$ under rottegnet.

### flervalg-7
- regel: normaltilnaerming-til-binomisk-fordeling

Hvilken binomisk fordeling kan tilnærmes med en normalfordeling etter tommelfingerregelen?

- [x] $n = 100$ og $p = 0{,}5$
  Riktig. $np = 50$ og $n(1 - p) = 50$, begge større enn 5.
- [ ] $n = 50$ og $p = 0{,}02$
  $np = 1$ er mindre enn 5. Fordelingen er for skjev til å tilnærmes med en normalfordeling.
- [ ] $n = 20$ og $p = 0{,}1$
  $np = 2$ er mindre enn 5, så tommelfingerregelen er ikke oppfylt.
- [ ] $n = 200$ og $p = 0{,}01$
  $n$ er stor, men $np = 2$ er mindre enn 5. Begge kravene må være oppfylt.

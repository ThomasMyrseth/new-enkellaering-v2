---
tittel: Binomisk og hypergeometrisk fordeling
rekkefølge: 2
---
Binomisk fordeling brukes når vi gjentar det samme uavhengige forsøket $n$ ganger. Hypergeometrisk fordeling brukes når vi trekker uten tilbakelegging fra en liten gruppe, slik at sannsynlighetene endrer seg underveis.

## Regler
- **Binomisk fordeling** ($n$ uavhengige forsøk, sannsynlighet $p$ hver gang): $$P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}$$

  Formelen gir sannsynligheten for nøyaktig $k$ suksesser i $n$ uavhengige forsøk, når hvert forsøk lykkes med sannsynlighet $p$.

  Hvorfor: én bestemt rekkefølge med $k$ suksesser og $n - k$ fiaskoer har sannsynlighet $p^k (1 - p)^{n - k}$. Vi ganger fordi forsøkene er uavhengige. Binomialkoeffisienten $\binom{n}{k}$ er antall ulike rekkefølger suksessene kan komme i. Alle rekkefølgene er like sannsynlige, så vi ganger med antallet.

  Eksempel: $5\,\%$ av varene fra en fabrikk er defekte. Du kontrollerer 20 varer. Sannsynligheten for nøyaktig 2 defekte er

  $$P(X = 2) = \binom{20}{2} \cdot 0{,}05^2 \cdot 0{,}95^{18} = 190 \cdot 0{,}0025 \cdot 0{,}3972 \approx 0{,}189$$

  Vanlig feil: å glemme $\binom{n}{k}$. Da regner du bare ut sannsynligheten for én bestemt rekkefølge, for eksempel at de to første varene er defekte.
- **Forventning og varians, binomisk**: $$E(X) = np \qquad \mathrm{Var}(X) = np(1 - p)$$

  Forventningen $np$ er hvor mange suksesser du får i gjennomsnitt, hvis forsøksserien gjentas mange ganger. Variansen måler spredningen. Standardavviket er $\sqrt{np(1 - p)}$.

  Hvorfor: hvert forsøk er en variabel som er $1$ ved suksess og $0$ ellers. Den har forventning $p$ og varians $p(1 - p)$. $X$ er summen av $n$ slike uavhengige variabler, så forventningene og variansene kan legges sammen.

  Eksempel: med 20 varer og $5\,\%$ defekte er

  $$E(X) = 20 \cdot 0{,}05 = 1 \qquad \mathrm{Var}(X) = 20 \cdot 0{,}05 \cdot 0{,}95 = 0{,}95$$

  Standardavviket er $\sqrt{0{,}95} \approx 0{,}97$. I snitt finner du én defekt vare per kontroll.

  Vanlig feil: å bruke variansen som standardavvik. Husk kvadratroten når oppgaven spør etter $\mathrm{SD}(X)$.
- **Hypergeometrisk fordeling** ($m$ «gode» av $N$, trekker $n$ uten tilbakelegging): $$P(X = k) = \frac{\binom{m}{k}\binom{N - m}{n - k}}{\binom{N}{n}}$$

  Du trekker $n$ elementer fra en gruppe på $N$, uten å legge tilbake. $m$ av elementene i gruppen er «gode». Formelen gir sannsynligheten for å få nøyaktig $k$ gode.

  Hvorfor: alle utvalg av $n$ elementer er like sannsynlige, og det er $\binom{N}{n}$ av dem. De gunstige utvalgene har $k$ av de $m$ gode og $n - k$ av de $N - m$ andre. Det kan skje på $\binom{m}{k}\binom{N - m}{n - k}$ måter. Gunstige delt på mulige gir sannsynligheten.

  Eksempel: 10 søkere, 4 kvinner og 6 menn. 3 velges tilfeldig. Sannsynligheten for 2 kvinner og 1 mann er

  $$P(X = 2) = \frac{\binom{4}{2}\binom{6}{1}}{\binom{10}{3}} = \frac{6 \cdot 6}{120} = 0{,}3$$

  Kontroll: de øverste tallene i telleren, $4 + 6$, skal bli $N = 10$. De nederste, $2 + 1$, skal bli $n = 3$.

  Vanlig feil: å bruke binomisk fordeling her. Etter hver trekning endrer andelen kvinner seg, så $p$ er ikke fast.

## Nøkkelpunkter
- Binomisk krever fire ting: fast antall forsøk, to utfall, samme $p$ og uavhengighet. Nevn dem når oppgaven spør «hvilke antakelser gjør du?».

  Den binomiske modellen bygger på fire antakelser. Spør oppgaven hvilke antakelser du gjør, skal du nevne dem og knytte dem til situasjonen.

  De fire kravene:

  1. Fast antall forsøk, $n$.
  2. To utfall i hvert forsøk: suksess eller ikke.
  3. Samme sannsynlighet $p$ i hvert forsøk.
  4. Forsøkene er uavhengige av hverandre.

  Eksempel: kontroll av 20 varer der $5\,\%$ er defekte. Svar slik: «Vi kontrollerer 20 varer. Hver vare er defekt eller ikke. Sannsynligheten for defekt er $0{,}05$ for alle varene. At én vare er defekt, påvirker ikke de andre.»

  Vurder gjerne om antakelsene er rimelige. Kommer feil i grupper, for eksempel fordi en maskin svikter en hel time, er varene ikke uavhengige.

  Vanlig feil: å bare skrive «binomisk fordeling» uten å nevne antakelsene, eller å nevne dem uten å knytte dem til oppgaven.
- Hypergeometrisk passer når vi trekker fra en liten mengde uten å legge tilbake, for eksempel kandidater til intervju eller kuler fra en kurv.

  Når du trekker uten å legge tilbake, endrer sammensetningen av det som er igjen seg for hver trekning. I en liten mengde merkes det godt. Da er ikke $p$ fast, og den binomiske modellen passer ikke.

  Slik avgjør du: spør om elementene legges tilbake, og om gruppen er liten. Trekkes det uten tilbakelegging fra en liten gruppe, bruk hypergeometrisk fordeling.

  Eksempel: en kurv har 5 røde og 7 blå kuler. Du trekker 4 uten tilbakelegging. Sannsynligheten for nøyaktig 2 røde er

  $$\frac{\binom{5}{2}\binom{7}{2}}{\binom{12}{4}} = \frac{10 \cdot 21}{495} \approx 0{,}424$$

  Binomisk med $p = \frac{5}{12}$ ville gitt om lag $0{,}354$. Forskjellen er stor fordi kurven har få kuler.

  Vanlig feil: å bruke $p = \frac{5}{12}$ for alle fire trekningene. Etter at en rød kule er trukket, er bare 4 av 11 kuler røde.
- Er gruppen stor i forhold til utvalget, er hypergeometrisk og binomisk nesten like.

  Trekker du få elementer fra en stor gruppe, endrer sammensetningen seg nesten ikke underveis. Da er $p$ tilnærmet fast, og den hypergeometriske fordelingen blir nesten lik den binomiske.

  Bruk dette når gruppen er mye større enn utvalget, for eksempel når utvalget er under $10\,\%$ av gruppen. Den binomiske formelen er enklere å regne med.

  Eksempel: i en by med $10\,000$ innbyggere mener $30\,\%$ at bussene går for sjelden. Du spør 10 tilfeldige personer. Hypergeometrisk gir $P(X = 3) \approx 0{,}26696$. Binomisk med $p = 0{,}3$ gir

  $$P(X = 3) = \binom{10}{3} \cdot 0{,}3^3 \cdot 0{,}7^7 \approx 0{,}26683$$

  Svarene er like med tre desimaler.

  Vanlig feil: å bruke binomisk tilnærming når utvalget er en stor del av gruppen, som 4 kuler av 12.
- Eksempler fra virkeligheten: kvalitetskontroll av produkter (binomisk), Lotto og utvalg av personer (hypergeometrisk).

  Det som skiller de to fordelingene, er om sannsynligheten endrer seg underveis. Det hjelper å kjenne noen typiske situasjoner.

  Binomisk: kvalitetskontroll av varer fra en stor produksjon, antall seksere på terningkast, antall kunder som kjøper noe, antall dager med regn. Hvert forsøk har samme $p$ og påvirker ikke de andre.

  Hypergeometrisk: Lotto, kort fra en kortstokk, utvalg til en komité eller et intervju. Det som er trukket, kan ikke trekkes igjen.

  Eksempel: i Lotto trekkes 7 tall av 34. Dine 7 tall er de «gode». Sannsynligheten for 7 rette er

  $$\frac{\binom{7}{7}\binom{27}{0}}{\binom{34}{7}} = \frac{1}{5\,379\,616}$$

  Vanlig feil: å se på ordlyden i stedet for situasjonen. Ordet «tilfeldig» sier ikke om du skal bruke binomisk eller hypergeometrisk. Det er tilbakeleggingen og størrelsen på gruppen som avgjør.
- På del 2 bruker eleven sannsynlighetskalkulatoren i GeoGebra.

  Sannsynlighetskalkulatoren i GeoGebra regner ut binomiske og hypergeometriske sannsynligheter direkte. Det sparer tid når du skal summere mange ledd, for eksempel $P(X \leq 2)$ eller $P(X \geq 10)$.

  Slik gjør du det:

  1. Velg fordeling: binomisk eller hypergeometrisk.
  2. Skriv inn parametrene: $n$ og $p$, eller populasjon, antall gode og utvalg.
  3. Velg venstre side, høyre side eller et intervall, og skriv inn grensene.
  4. Skriv i besvarelsen hvilken fordeling, hvilke parametre og hvilken sannsynlighet du regnet ut.

  Eksempel: $X$ er binomisk med $n = 20$ og $p = 0{,}05$. Kalkulatoren gir $P(X \leq 2) \approx 0{,}9245$. Skriv: «$X$ er binomisk fordelt med $n = 20$ og $p = 0{,}05$. Sannsynlighetskalkulatoren gir $P(X \leq 2) \approx 0{,}925$.»

  Vanlig feil: å velge feil side. «Minst 3» er $P(X \geq 3)$, og «færre enn 3» er $P(X \leq 2)$.

## Eksamensoppgaver
### eksamen-2: Billettkontroll på bussen
- eksamen: S2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 4
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2026_v%C3%A5r_L%C3%98SNING
- regel: forventning-og-varians-binomisk, binomisk-fordeling

#### a)
Amir tar bussen 25 ganger. Sannsynligheten for billettkontroll på en tur er 4 %. La $X$ være antall kontroller på de 25 turene. Bestem $E(X)$ og $\mathrm{Var}(X)$.

##### Hint
$X$ er binomisk fordelt med $n = 25$ og $p = 0{,}04$.

##### Løsning
$$E(X) = 25 \cdot 0{,}04 = 1 \qquad \mathrm{Var}(X) = 25 \cdot 0{,}04 \cdot 0{,}96 = 0{,}96$$

##### Svar
[E(X)] tall: 1
[Var(X)] tall: 0,96

#### b)
En billett koster 50 kroner, og boten er 1500 kroner hvis han blir tatt uten billett. Vis at det trolig lønner seg for Amir å kjøpe billett.

##### Hint
Sammenlign hva 25 billetter koster med forventet sum av bøter.

##### Løsning
25 billetter koster $25 \cdot 50 = 1250$ kroner. Uten billett er forventet antall bøter $E(X) = 1$, som gir forventet bot $1 \cdot 1500 = 1500$ kroner. Siden $1500 > 1250$, lønner det seg i gjennomsnitt å kjøpe billett.

### eksamen-3: Hvor mange perler lå i posen?
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING
- regel: hypergeometrisk-fordeling

#### a)
En pose inneholder like mange hvite og svarte perler. Kari trekker 17 perler tilfeldig og får 10 hvite og 7 svarte. Bestem sannsynligheten for dette resultatet dersom posen inneholdt 24 perler.

##### Hint
Det er 12 hvite og 12 svarte perler. Trekningen er uten tilbakelegging, så bruk hypergeometrisk fordeling.

##### Løsning
$$P = \frac{\binom{12}{10}\binom{12}{7}}{\binom{24}{17}} = \frac{66 \cdot 792}{346\,104} = \frac{66}{437} \approx 0{,}151$$

##### Svar
uttrykk: 66/437

#### b)
Hva er det mest sannsynlige antallet perler i posen?

##### Hint
La posen ha $m$ hvite og $m$ svarte perler. Regn ut sannsynligheten for ulike $m$ i en tabell i regneark eller CAS, og finn den største.

##### Løsning
$$P(m) = \frac{\binom{m}{10}\binom{m}{7}}{\binom{2m}{17}}$$

| Perler i posen | 30 | 32 | 34 | 36 | 38 |
|---|---|---|---|---|---|
| Sannsynlighet | 0,16136 | 0,16194 | 0,16208 | 0,16197 | 0,16173 |

Sannsynligheten er størst når posen har 34 perler, 17 av hver farge.

##### Svar
tall: 34

## Øvingsoppgaver
### oving-1: Antall seksere
- nivå: lett
- regel: binomisk-fordeling, forventning-og-varians-binomisk

#### a)
Du kaster en vanlig terning 10 ganger. La $X$ være antall seksere. Bestem $P(X = 2)$ og $E(X)$.

##### Hint
$X$ er binomisk med $n = 10$ og $p = \frac{1}{6}$.

##### Løsning
$$P(X = 2) = \binom{10}{2}\left(\frac{1}{6}\right)^2\left(\frac{5}{6}\right)^8 \approx 0{,}291$$
$$E(X) = 10 \cdot \frac{1}{6} = \frac{5}{3} \approx 1{,}67$$

##### Svar
[P(X = 2)] tall: 0,291 ± 0,001
[E(X)] uttrykk: 5/3

## Flervalg
### flervalg-1
- regel: binomisk-fordeling

$X$ er binomisk fordelt med $n = 5$ og $p = 0{,}2$. Hva er $P(X = 1)$?

- [x] $0{,}4096$
  Riktig. $\binom{5}{1} \cdot 0{,}2 \cdot 0{,}8^4 = 5 \cdot 0{,}2 \cdot 0{,}4096 = 0{,}4096$.
- [ ] $0{,}08192$
  Du har glemt $\binom{5}{1} = 5$. Da har du bare regnet ut sannsynligheten for én bestemt rekkefølge.
- [ ] $0{,}2$
  Det er sannsynligheten for suksess i ett forsøk. Du må også ha med at de fire andre forsøkene mislykkes.
- [ ] $0{,}32768$
  Det er $0{,}8^5 = P(X = 0)$, sannsynligheten for ingen suksesser.

### flervalg-2
- regel: binomisk-fordeling

Du gjør 3 uavhengige forsøk, og hvert lykkes med sannsynlighet $0{,}1$. Hva er sannsynligheten for minst én suksess?

- [x] $0{,}271$
  Riktig. $P(X \geq 1) = 1 - P(X = 0) = 1 - 0{,}9^3 = 0{,}271$.
- [ ] $0{,}243$
  Det er $P(X = 1)$, nøyaktig én suksess. «Minst én» tar også med to og tre suksesser.
- [ ] $0{,}3$
  Du har lagt sammen $0{,}1$ tre ganger. Da teller du utfallene med flere suksesser mer enn én gang. Bruk komplementet.
- [ ] $0{,}729$
  Det er $P(X = 0)$, ingen suksesser. «Minst én» er komplementet, $1 - 0{,}729$.

### flervalg-3
- regel: forventning-og-varians-binomisk

$X$ er binomisk fordelt med $n = 50$ og $p = 0{,}1$. Hva er $\mathrm{Var}(X)$?

- [x] $4{,}5$
  Riktig. $\mathrm{Var}(X) = np(1 - p) = 50 \cdot 0{,}1 \cdot 0{,}9 = 4{,}5$.
- [ ] $5$
  Det er forventningen $np$. Variansen har også faktoren $1 - p = 0{,}9$.
- [ ] Omtrent $2{,}12$
  Det er standardavviket, $\sqrt{4{,}5}$. Variansen er $4{,}5$.
- [ ] $0{,}09$
  Du har glemt å gange med $n = 50$. $p(1 - p) = 0{,}09$ gjelder ett forsøk.

### flervalg-4
- regel: forventning-og-varians-binomisk

Du kaster et pengestykke 100 ganger. $X$ er antall kron. Hva er $\mathrm{SD}(X)$?

- [x] $5$
  Riktig. $\mathrm{SD}(X) = \sqrt{np(1 - p)} = \sqrt{100 \cdot 0{,}5 \cdot 0{,}5} = \sqrt{25} = 5$.
- [ ] $25$
  Det er variansen $np(1 - p)$. Standardavviket er kvadratroten av den.
- [ ] $50$
  Det er forventningen $np$, ikke standardavviket.
- [ ] $0{,}25$
  Du har glemt å gange med $n = 100$ og ta kvadratroten. $p(1 - p) = 0{,}25$ gjelder ett kast.

### flervalg-5
- regel: hypergeometrisk-fordeling

En kurv har 3 røde og 5 blå kuler. Du trekker 2 kuler uten tilbakelegging. Hva er sannsynligheten for at begge er røde?

- [x] $\frac{3}{28}$
  Riktig. $\frac{\binom{3}{2}\binom{5}{0}}{\binom{8}{2}} = \frac{3 \cdot 1}{28} = \frac{3}{28}$.
- [ ] $\frac{9}{64}$
  Du har brukt binomisk fordeling med $p = \frac{3}{8}$ begge gangene. Uten tilbakelegging er bare 2 av 7 kuler røde ved andre trekning.
- [ ] $\frac{15}{28}$
  Det er sannsynligheten for nøyaktig én rød, $\frac{\binom{3}{1}\binom{5}{1}}{\binom{8}{2}}$. Begge røde gir $\binom{3}{2}\binom{5}{0}$ i telleren.
- [ ] $\frac{6}{64}$
  Du har redusert antall røde, men ikke antall kuler. Ved andre trekning er det 7 kuler igjen: $\frac{3}{8} \cdot \frac{2}{7}$.

### flervalg-6
- regel: hypergeometrisk-fordeling

En kurv har 5 røde og 7 blå kuler. Du trekker 4 uten tilbakelegging. Hvilket uttrykk gir sannsynligheten for nøyaktig 2 røde?

- [x] $\frac{\binom{5}{2}\binom{7}{2}}{\binom{12}{4}}$
  Riktig. De øverste tallene i telleren summerer til $N = 12$, og de nederste til $n = 4$.
- [ ] $\frac{\binom{5}{2}\binom{7}{2}}{\binom{12}{2}}$
  Nevneren skal være antall måter å trekke alle 4 kulene på, $\binom{12}{4}$.
- [ ] $\binom{4}{2}\left(\frac{5}{12}\right)^2\left(\frac{7}{12}\right)^2$
  Det er binomisk fordeling med fast $p = \frac{5}{12}$. Uten tilbakelegging fra en liten kurv endrer $p$ seg for hver trekning.
- [ ] $\frac{\binom{5}{2}\binom{7}{4}}{\binom{12}{4}}$
  De nederste tallene i telleren skal summere til $n = 4$. Med 2 røde blir det $4 - 2 = 2$ blå, altså $\binom{7}{2}$.

### flervalg-7
- regel: hypergeometrisk-fordeling, binomisk-fordeling

Hvilken situasjon passer best med en hypergeometrisk fordeling?

- [x] 3 elever trekkes til en komité fra en klasse på 25, og vi teller antall jenter.
  Riktig. Vi trekker uten tilbakelegging fra en liten gruppe, så andelen jenter endrer seg for hver trekning.
- [ ] Vi kaster en terning 10 ganger og teller antall seksere.
  Hvert kast har samme $p = \frac{1}{6}$ og er uavhengig av de andre. Det er binomisk.
- [ ] Vi kontrollerer 20 varer fra en stor produksjon der $5\,\%$ er defekte.
  Produksjonen er stor, så $p$ er tilnærmet fast. Da passer binomisk fordeling.
- [ ] Vi teller antall regndager i en uke når sannsynligheten for regn er $0{,}3$ hver dag.
  Fast antall dager, samme $p$ hver dag og to utfall gir en binomisk modell.

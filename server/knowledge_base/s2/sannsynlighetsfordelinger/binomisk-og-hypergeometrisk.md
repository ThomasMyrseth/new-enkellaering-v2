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

#### a)
Amir tar bussen 25 ganger. Sannsynligheten for billettkontroll på en tur er 4 %. La $X$ være antall kontroller på de 25 turene. Bestem $E(X)$ og $\mathrm{Var}(X)$.

##### Hint
$X$ er binomisk fordelt med $n = 25$ og $p = 0{,}04$.

##### Løsning
$$E(X) = 25 \cdot 0{,}04 = 1 \qquad \mathrm{Var}(X) = 25 \cdot 0{,}04 \cdot 0{,}96 = 0{,}96$$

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

#### a)
En pose inneholder like mange hvite og svarte perler. Kari trekker 17 perler tilfeldig og får 10 hvite og 7 svarte. Bestem sannsynligheten for dette resultatet dersom posen inneholdt 24 perler.

##### Hint
Det er 12 hvite og 12 svarte perler. Trekningen er uten tilbakelegging, så bruk hypergeometrisk fordeling.

##### Løsning
$$P = \frac{\binom{12}{10}\binom{12}{7}}{\binom{24}{17}} = \frac{66 \cdot 792}{346\,104} = \frac{66}{437} \approx 0{,}151$$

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

## Øvingsoppgaver
### oving-1: Antall seksere
- nivå: lett

#### a)
Du kaster en vanlig terning 10 ganger. La $X$ være antall seksere. Bestem $P(X = 2)$ og $E(X)$.

##### Hint
$X$ er binomisk med $n = 10$ og $p = \frac{1}{6}$.

##### Løsning
$$P(X = 2) = \binom{10}{2}\left(\frac{1}{6}\right)^2\left(\frac{5}{6}\right)^8 \approx 0{,}291$$
$$E(X) = 10 \cdot \frac{1}{6} = \frac{5}{3} \approx 1{,}67$$

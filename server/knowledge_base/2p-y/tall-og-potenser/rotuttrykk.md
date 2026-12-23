---
tittel: Rotuttrykk
rekkefølge: 2
---
Kvadratroten av $a$ er det positive tallet som ganget med seg selv gir $a$. Røtter kan skrives som potenser med brøk som eksponent, og da gjelder potensreglene.

## Regler
- **Kvadratrot** ($a \geq 0$): $$\sqrt{a} \cdot \sqrt{a} = a \qquad \sqrt{a} = a^{\frac{1}{2}}$$

  $\sqrt{a}$ er det positive tallet som ganget med seg selv gir $a$. Derfor er $\sqrt{a} \cdot \sqrt{a} = a$. Kravet $a \geq 0$ står der fordi ingen vanlige tall ganget med seg selv gir et negativt svar.

  Skrivemåten $a^{\frac{1}{2}}$ passer med potensreglene. Ganger du $a^{\frac{1}{2}} \cdot a^{\frac{1}{2}}$, legger du sammen eksponentene og får $a^{\frac{1}{2} + \frac{1}{2}} = a^1 = a$. Det er nettopp det kvadratroten skal gjøre.

  Eksempel: $\sqrt{49} = 7$, fordi $7 \cdot 7 = 49$. På samme måte er $49^{\frac{1}{2}} = 7$, og $\sqrt{5} \cdot \sqrt{5} = 5$.

  Bruk potensformen når du skal kombinere røtter med potensreglene, eller når kalkulatoren ikke har en egen rottast.

  Vanlig feil: å tro at $\sqrt{49}$ er både 7 og $-7$. Riktignok er $(-7)^2 = 49$, men rottegnet betyr alltid den positive verdien. En annen feil er å lese $a^{\frac{1}{2}}$ som $\frac{a}{2}$. $16^{\frac{1}{2}} = 4$, mens $\frac{16}{2} = 8$.
- **n-te rot**: $$\sqrt[n]{a} = a^{\frac{1}{n}}$$

  $\sqrt[n]{a}$ er tallet som ganget med seg selv $n$ ganger gir $a$. Tallet $n$ forteller hvilken rot det er. Kvadratroten er tilfellet $n = 2$, og da skriver vi ikke 2-tallet.

  Potensformen følger av regelen for potens av en potens. $\left(a^{\frac{1}{n}}\right)^n = a^{\frac{1}{n} \cdot n} = a^1 = a$. Altså gir $a^{\frac{1}{n}}$ ganget med seg selv $n$ ganger tallet $a$, akkurat som roten skal.

  Eksempel:

  $$\sqrt[3]{27} = 27^{\frac{1}{3}} = 3 \quad\text{fordi}\quad 3 \cdot 3 \cdot 3 = 27$$

  På samme måte er $\sqrt[4]{16} = 2$, fordi $2^4 = 16$. Tredjeroten dukker opp når du kjenner volumet av en kube og vil finne siden.

  Vanlig feil: å dele på $n$ i stedet for å ta roten. $\sqrt[3]{27}$ er 3, men $\frac{27}{3} = 9$. På kalkulatoren må du sette parentes rundt brøken i eksponenten. Ellers regner den ut $27^1$ og deler svaret på 3.
- **Produkt under rottegnet** ($a, b \geq 0$): $$\sqrt{a \cdot b} = \sqrt{a} \cdot \sqrt{b}$$

  Roten av et produkt er lik produktet av røttene. Du kan dele et tall under rottegnet i to faktorer og ta roten av hver for seg. Det går også motsatt vei: to røtter kan slås sammen under ett rottegn.

  Det holder fordi $\left(\sqrt{a} \cdot \sqrt{b}\right)^2 = \left(\sqrt{a}\right)^2 \cdot \left(\sqrt{b}\right)^2 = a \cdot b$. Altså er $\sqrt{a} \cdot \sqrt{b}$ det positive tallet som i andre gir $a \cdot b$. Det er nettopp $\sqrt{a \cdot b}$.

  Bruk regelen begge veier. Slå sammen når produktet blir et kvadrattall:

  $$\sqrt{12} \cdot \sqrt{3} = \sqrt{12 \cdot 3} = \sqrt{36} = 6$$

  Del opp når du vil forenkle: $\sqrt{28} = \sqrt{4 \cdot 7} = \sqrt{4} \cdot \sqrt{7} = 2\sqrt{7}$.

  Vanlig feil: å bruke regelen på en sum. Den gjelder bare ganging. $\sqrt{9 + 16}$ kan ikke deles opp i $\sqrt{9} + \sqrt{16}$.
- **Kvotient under rottegnet** ($a \geq 0$, $b > 0$): $$\sqrt{\frac{a}{b}} = \frac{\sqrt{a}}{\sqrt{b}}$$

  Roten av en brøk er roten av telleren delt på roten av nevneren. Kravet $b > 0$ står der fordi nevneren ikke kan være null. Kravet $a \geq 0$ sikrer at roten finnes.

  Grunnen er den samme som for produkt. Kvadrerer du høyresiden, får du $\left(\frac{\sqrt{a}}{\sqrt{b}}\right)^2 = \frac{a}{b}$. Altså er $\frac{\sqrt{a}}{\sqrt{b}}$ den positive roten av $\frac{a}{b}$.

  Regelen er nyttig når teller og nevner er kvadrattall hver for seg.

  Eksempel:

  $$\sqrt{\frac{9}{25}} = \frac{\sqrt{9}}{\sqrt{25}} = \frac{3}{5} = 0{,}6$$

  Sjekk: $0{,}6 \cdot 0{,}6 = 0{,}36 = \frac{9}{25}$. Regelen virker også motsatt vei: $\frac{\sqrt{72}}{\sqrt{2}} = \sqrt{\frac{72}{2}} = \sqrt{36} = 6$.

  Vanlig feil: å ta roten bare av telleren. $\sqrt{\frac{9}{25}}$ er ikke $\frac{3}{25}$.

## Nøkkelpunkter
- Kjenn kvadrattallene opp til $15^2 = 225$. Da kan du regne mange røtter i hodet.

  Et kvadrattall er et helt tall ganget med seg selv. Kvadrattallene opp til $15^2$ er

  $$1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225$$

  Kjenner du dem, ser du straks at $\sqrt{169} = 13$. Det sparer tid på oppgaver uten kalkulator. Du trenger dem også når du skal forenkle røtter, for da må du finne en kvadratfaktor.

  Kvadrattallene hjelper deg også å anslå røtter som ikke går opp. $\sqrt{50}$ ligger mellom $\sqrt{49} = 7$ og $\sqrt{64} = 8$, nær 7. Kalkulatoren gir $\sqrt{50} \approx 7{,}07$.

  Eksempel: $\sqrt{196} = 14$, fordi $14^2 = 196$. Og $\sqrt{900} = 30$, fordi $30^2 = 900$. Her hjelper det å kjenne $3^2 = 9$ og legge til to nuller.

  Tips: regn ut tabellen selv én gang, særlig de vanskelige: $13^2 = 169$, $14^2 = 196$ og $15^2 = 225$.
- $\sqrt{a + b}$ er ikke det samme som $\sqrt{a} + \sqrt{b}$. Prøv med $a = 9$ og $b = 16$.

  Rottegnet kan deles opp ved ganging, men ikke ved pluss eller minus. Står det en sum under rottegnet, regner du ut summen først. Så tar du roten.

  Prøv med $a = 9$ og $b = 16$. Riktig vei: $9 + 16 = 25$, og $\sqrt{25} = 5$. Feil vei: $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$.

  $$\sqrt{9 + 16} = 5 \qquad \sqrt{9} + \sqrt{16} = 7$$

  Svarene er ulike, så de to uttrykkene er ikke det samme.

  Tenk på en rettvinklet trekant med kateter 3 og 4. Hypotenusen er $\sqrt{3^2 + 4^2} = \sqrt{25} = 5$. Den er kortere enn $3 + 4 = 7$, fordi snarveien på skrå er kortere enn å gå langs begge katetene.

  Vanlig feil: å forenkle $\sqrt{x^2 + 9}$ til $x + 3$. Sjekk med et tall, for eksempel $x = 4$: $\sqrt{16 + 9} = 5$, men $4 + 3 = 7$.
- Forenkle ved å finne en kvadratfaktor: $\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}$.

  Å forenkle en rot betyr å flytte så mye som mulig ut foran rottegnet. Du skriver tallet under rottegnet som et kvadrattall ganget med et annet tall. Så tar du roten av kvadrattallet.

  Slik gjør du det steg for steg. Finn det største kvadrattallet som går opp i tallet. Prøv 4, 9, 16, 25, 36 og så videre. Skriv tallet som et produkt. Bruk så $\sqrt{a \cdot b} = \sqrt{a} \cdot \sqrt{b}$, og regn ut roten av kvadrattallet.

  Eksempel:

  $$\sqrt{72} = \sqrt{36 \cdot 2} = \sqrt{36} \cdot \sqrt{2} = 6\sqrt{2}$$

  Sjekk med kalkulator: $\sqrt{72} \approx 8{,}49$ og $6\sqrt{2} \approx 8{,}49$.

  Vanlig feil: å velge en for liten kvadratfaktor. $\sqrt{72} = \sqrt{4 \cdot 18} = 2\sqrt{18}$ er riktig, men ikke ferdig forenklet, for 18 inneholder kvadrattallet 9. En annen feil er å glemme roten av kvadratfaktoren, slik at $\sqrt{25 \cdot 2}$ blir $25\sqrt{2}$ i stedet for $5\sqrt{2}$.
- Sidelengden i et kvadrat med areal $A$ er $\sqrt{A}$.

  Arealet av et kvadrat med side $s$ er $A = s \cdot s = s^2$. Kjenner du arealet og vil finne siden, går du baklengs. Det motsatte av å opphøye i andre er å ta kvadratroten. Derfor er $s = \sqrt{A}$.

  Det er her navnet kvadratrot kommer fra: roten er siden i kvadratet.

  Eksempel: en kvadratisk plen har areal $81\text{ m}^2$. Siden er $\sqrt{81} = 9$ m. Har plenen areal $150\text{ m}^2$, blir siden

  $$\sqrt{150} = \sqrt{25 \cdot 6} = 5\sqrt{6} \approx 12{,}2\text{ m}$$

  Sjekk svaret ved å gange tilbake: $12{,}2 \cdot 12{,}2 \approx 149$, som er nær 150.

  Vanlig feil: å dele arealet på 4. Det blander areal og omkrets: omkretsen er $4s$, men arealet er $s^2$. Pass også på enheten. Arealet er i $\text{m}^2$, men siden er i m.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-2: Regn med røtter
- nivå: middels
- regel: produkt-under-rottegnet, n-te-rot

#### a)
Forenkle $\sqrt{50}$ og regn ut $\sqrt{12} \cdot \sqrt{3}$.

##### Hint
Finn et kvadrattall som går opp i 50. Gang sammen tallene under rottegnet i det andre uttrykket.

##### Løsning
$$\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}$$
$$\sqrt{12} \cdot \sqrt{3} = \sqrt{36} = 6$$

##### Svar
[√50] uttrykk: 5sqrt(2)
[√12 · √3] tall: 6

#### b)
Regn ut $8^{\frac{1}{3}}$.

##### Hint
$8^{\frac{1}{3}}$ er tredjeroten av 8. Hvilket tall ganget med seg selv tre ganger gir 8?

##### Løsning
$$8^{\frac{1}{3}} = \sqrt[3]{8} = 2 \quad\text{fordi}\quad 2 \cdot 2 \cdot 2 = 8$$

##### Svar
tall: 2

### oving-3: Kvadratisk tomt
- nivå: vanskelig
- regel: kvadratrot, produkt-under-rottegnet

#### a)
En kvadratisk tomt har areal $200\text{ m}^2$. Skriv sidelengden som et forenklet rotuttrykk, og finn den med én desimal. Hvor lang blir diagonalen?

##### Hint
$200 = 100 \cdot 2$. Diagonalen i et kvadrat med side $s$ er $\sqrt{s^2 + s^2}$.

##### Løsning
$$s = \sqrt{200} = \sqrt{100 \cdot 2} = 10\sqrt{2} \approx 14{,}1$$
Diagonalen er
$$\sqrt{200 + 200} = \sqrt{400} = 20$$
Sidelengden er omtrent 14,1 m, og diagonalen er 20 m.

##### Svar
[side] uttrykk: 10sqrt(2)
[diagonal] tall: 20

## Flervalg
### flervalg-1
- regel: kvadratrot

Hva er $\sqrt{49}$?

- [x] $7$
  Riktig. $7 \cdot 7 = 49$, og rottegnet betyr den positive verdien.
- [ ] $7$ og $-7$
  Riktignok er $(-7)^2 = 49$, men $\sqrt{49}$ betyr alltid den positive verdien, altså 7.
- [ ] $24{,}5$
  Du har delt på 2. Kvadratroten er tallet som ganget med seg selv gir 49: $7 \cdot 7 = 49$.
- [ ] $2401$
  Du har regnet $49^2$. Kvadratroten går motsatt vei: hvilket tall i andre gir 49?

### flervalg-2
- regel: kvadratrot

Hva er $16^{\frac{1}{2}}$?

- [x] $4$
  Riktig. Eksponenten $\frac{1}{2}$ betyr kvadratrot: $16^{\frac{1}{2}} = \sqrt{16} = 4$.
- [ ] $8$
  Du har lest $16^{\frac{1}{2}}$ som $\frac{16}{2}$. Eksponenten $\frac{1}{2}$ betyr kvadratroten, $\sqrt{16} = 4$.
- [ ] $256$
  Du har regnet $16^2$. Eksponenten er $\frac{1}{2}$, og det betyr kvadratroten.
- [ ] $32$
  Du har ganget med 2. Eksponenten $\frac{1}{2}$ betyr kvadratroten: $\sqrt{16} = 4$.

### flervalg-3
- regel: n-te-rot

Hva er $\sqrt[3]{27}$?

- [x] $3$
  Riktig. $3 \cdot 3 \cdot 3 = 27$, så $\sqrt[3]{27} = 27^{\frac{1}{3}} = 3$.
- [ ] $9$
  Du har delt på 3. Tredjeroten er tallet som ganget med seg selv tre ganger gir 27, altså 3.
- [ ] $81$
  Du har ganget med 3. Tredjeroten går motsatt vei: hvilket tall ganget tre ganger med seg selv gir 27?
- [ ] Omtrent $5{,}2$
  Det er kvadratroten, $\sqrt{27} \approx 5{,}2$. Tallet 3 i $\sqrt[3]{\phantom{x}}$ betyr tredjerot: $3^3 = 27$.

### flervalg-4
- regel: n-te-rot

En kubeformet eske har volum $64\text{ cm}^3$. Hvor lang er hver side?

- [x] $4$ cm
  Riktig. Volumet er $s^3$, så $s = \sqrt[3]{64} = 4$, fordi $4 \cdot 4 \cdot 4 = 64$.
- [ ] $8$ cm
  Du har tatt kvadratroten, $\sqrt{64} = 8$. Volumet av en kube er $s^3$, så du trenger tredjeroten.
- [ ] Omtrent $21{,}3$ cm
  Du har delt på 3. Tredjeroten er ikke det samme som å dele på 3: $\sqrt[3]{64} = 4$.
- [ ] $16$ cm
  Du har delt på 4. Volumet er $s \cdot s \cdot s$, så siden er $\sqrt[3]{64} = 4$.

### flervalg-5
- regel: produkt-under-rottegnet

Hva er $\sqrt{12} \cdot \sqrt{3}$?

- [x] $6$
  Riktig. $\sqrt{12} \cdot \sqrt{3} = \sqrt{12 \cdot 3} = \sqrt{36} = 6$.
- [ ] $36$
  Du har slått sammen til $12 \cdot 3 = 36$, men glemt å ta roten til slutt: $\sqrt{36} = 6$.
- [ ] $\sqrt{15}$
  Du har lagt sammen tallene under rottegnet. Regelen gjelder ganging: $\sqrt{12 \cdot 3} = \sqrt{36}$.
- [ ] $3$
  Du har regnet $\sqrt{12 - 3} = \sqrt{9}$. Røttene skal ganges: $\sqrt{12 \cdot 3} = 6$.

### flervalg-6
- regel: produkt-under-rottegnet

Hva er $\sqrt{50}$ skrevet så enkelt som mulig?

- [x] $5\sqrt{2}$
  Riktig. $\sqrt{50} = \sqrt{25 \cdot 2} = \sqrt{25} \cdot \sqrt{2} = 5\sqrt{2}$.
- [ ] $25\sqrt{2}$
  Du har glemt å ta roten av kvadratfaktoren. $\sqrt{25} = 5$, så svaret er $5\sqrt{2}$.
- [ ] $2\sqrt{5}$
  Du har byttet om tallene. $2\sqrt{5} = \sqrt{20}$. Kvadratfaktoren i 50 er 25, så $\sqrt{50} = 5\sqrt{2}$.
- [ ] $10\sqrt{5}$
  Du har skrevet $50 = 10 \cdot 5$ og tatt 10 ut uten å ta roten. 10 er ikke et kvadrattall. Bruk $50 = 25 \cdot 2$.

### flervalg-7
- regel: kvadratrot, produkt-under-rottegnet

Hva er $\sqrt{9 + 16}$?

- [x] $5$
  Riktig. Regn ut summen først: $9 + 16 = 25$, og $\sqrt{25} = 5$.
- [ ] $7$
  Du har regnet $\sqrt{9} + \sqrt{16} = 3 + 4$. Roten kan deles opp ved ganging, men ikke ved pluss.
- [ ] $25$
  Du har regnet ut summen, men glemt å ta roten: $\sqrt{25} = 5$.
- [ ] $12{,}5$
  Du har delt summen på 2. Kvadratroten av 25 er 5, fordi $5 \cdot 5 = 25$.

### flervalg-8
- regel: kvotient-under-rottegnet

Hva er $\sqrt{\frac{9}{25}}$?

- [x] $\frac{3}{5}$
  Riktig. $\sqrt{\frac{9}{25}} = \frac{\sqrt{9}}{\sqrt{25}} = \frac{3}{5} = 0{,}6$.
- [ ] $\frac{3}{25}$
  Du har tatt roten bare av telleren. Ta roten av både teller og nevner: $\frac{\sqrt{9}}{\sqrt{25}}$.
- [ ] $\frac{9}{5}$
  Du har tatt roten bare av nevneren. Ta roten av både teller og nevner: $\frac{3}{5}$.
- [ ] $\frac{81}{625}$
  Du har kvadrert teller og nevner. Roten går motsatt vei: $\sqrt{9} = 3$ og $\sqrt{25} = 5$.

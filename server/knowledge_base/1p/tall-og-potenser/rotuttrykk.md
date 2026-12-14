---
tittel: Kvadratrot og rotuttrykk
rekkefølge: 3
---
Kvadratroten av $a$ er det positive tallet som ganget med seg selv gir $a$. Røtter brukes for eksempel når du skal finne sidelengden i et kvadrat ut fra arealet.

## Regler
- **Kvadratrot** ($a \geq 0$): $$\sqrt{a} \cdot \sqrt{a} = a \qquad \sqrt{a^2} = a$$

  Kvadratroten av $a$ er det tallet som ganget med seg selv gir $a$. Derfor er $\sqrt{a} \cdot \sqrt{a} = a$. Den andre regelen sier det samme baklengs: tar du roten av et tall i andre, får du tilbake tallet du startet med. Kravet $a \geq 0$ er med fordi kvadratroten av et negativt tall ikke finnes blant tallene du bruker, og fordi roten aldri er negativ.

  Eksempel:

  $$\sqrt{49} = 7 \quad \text{fordi} \quad 7 \cdot 7 = 49$$

  Regelen gjelder også når roten ikke går opp. $\sqrt{5} \approx 2{,}24$, men $\sqrt{5} \cdot \sqrt{5} = 5$ nøyaktig.

  Bruk kvadratroten når du skal finne sidelengden i et kvadrat ut fra arealet. Et kvadrat med areal $49 \text{ m}^2$ har sider på 7 m.

  Vanlig feil: å tro at $\sqrt{a}$ betyr $a$ delt på 2. $\sqrt{36} = 6$, ikke 18.
- **Rot av et produkt** ($a \geq 0$, $b \geq 0$): $$\sqrt{a \cdot b} = \sqrt{a} \cdot \sqrt{b}$$

  Roten av et produkt er lik produktet av røttene. Det stemmer fordi $\sqrt{a} \cdot \sqrt{b}$ ganget med seg selv blir $\sqrt{a} \cdot \sqrt{a} \cdot \sqrt{b} \cdot \sqrt{b} = a \cdot b$. Regelen lar deg dele et stort tall i faktorer der du kjenner roten.

  Eksempel:

  $$\sqrt{400} = \sqrt{4 \cdot 100} = \sqrt{4} \cdot \sqrt{100} = 2 \cdot 10 = 20$$

  Regelen virker også baklengs: $\sqrt{2} \cdot \sqrt{8} = \sqrt{16} = 4$. Det er nyttig når to røtter som ikke går opp, blir et kvadrattall sammen.

  Vanlig feil: å bruke regelen på en sum. Den gjelder bare ganging. $\sqrt{9 + 16}$ er ikke $\sqrt{9} + \sqrt{16}$.
- **Rot av en brøk** ($a \geq 0$, $b > 0$): $$\sqrt{\frac{a}{b}} = \frac{\sqrt{a}}{\sqrt{b}}$$

  Roten av en brøk er roten av telleren delt på roten av nevneren. Det følger av samme tankegang som for et produkt: $\frac{\sqrt{a}}{\sqrt{b}}$ ganget med seg selv gir $\frac{a}{b}$. Kravet $b > 0$ er med fordi du ikke kan dele på null.

  Eksempel:

  $$\sqrt{\frac{9}{25}} = \frac{\sqrt{9}}{\sqrt{25}} = \frac{3}{5} = 0{,}6$$

  Sjekk: $0{,}6 \cdot 0{,}6 = 0{,}36$, og $\frac{9}{25} = 0{,}36$.

  Regelen hjelper også med desimaltall. Skriv tallet som en brøk med 100 i nevneren: $\sqrt{0{,}49} = \sqrt{\frac{49}{100}} = \frac{7}{10} = 0{,}7$.

  Vanlig feil: å ta roten av telleren og glemme nevneren.
- **Rot som potens** ($a \geq 0$): $$\sqrt{a} = a^{\frac{1}{2}}$$

  Kvadratroten kan skrives som en potens med eksponent $\frac{1}{2}$. Det passer med regelen for produkt av potenser: $a^{\frac{1}{2}} \cdot a^{\frac{1}{2}} = a^{\frac{1}{2} + \frac{1}{2}} = a^1 = a$. To like faktorer som gir $a$, er nettopp det som kjennetegner kvadratroten.

  Skrivemåten er nyttig på kalkulator og i regneark. Der kan du regne ut roten som en potens med eksponent $0{,}5$.

  Eksempel:

  $$16^{\frac{1}{2}} = \sqrt{16} = 4 \qquad 100^{0{,}5} = \sqrt{100} = 10$$

  Vanlig feil: å tro at $a^{\frac{1}{2}}$ er det samme som $\frac{a}{2}$. $16^{\frac{1}{2}} = 4$, men $\frac{16}{2} = 8$.
- **Kubikkrot**: $$\sqrt[3]{a^3} = a$$

  Kubikkroten av et tall er det tallet som ganget med seg selv tre ganger gir tallet. Regelen sier at kubikkroten opphever det å opphøye i tredje. Volumet av en kube med kant $k$ er $k^3$. Kjenner du volumet, finner du derfor kanten med kubikkrot.

  I motsetning til kvadratroten kan du ta kubikkroten av et negativt tall: $\sqrt[3]{-8} = -2$, fordi $(-2)^3 = -8$. Derfor står det ingen krav på $a$.

  Eksempel: En kubeformet tank rommer $27 \text{ m}^3$.

  $$k = \sqrt[3]{27} = 3 \quad \text{fordi} \quad 3 \cdot 3 \cdot 3 = 27$$

  Kanten er 3 m. Lær deg kubikktallene $1, 8, 27, 64, 125$ og $1000$. Da kjenner du igjen kubikkrøttene uten kalkulator.

  Vanlig feil: å dele volumet på 3. $\frac{27}{3} = 9$, men kanten er 3 m.

## Nøkkelpunkter
- Kan du kvadrattallene opp til $15^2 = 225$, kan du anslå røtter: $\sqrt{50}$ ligger mellom 7 og 8.

  Kvadrattallene er $1, 4, 9, 16, 25, \dots, 225$. Kjenner du dem, vet du roten av hvert av dem med en gang. For andre tall finner du de to kvadrattallene som ligger på hver side. Roten ligger da mellom de to røttene.

  Eksempel: $\sqrt{50}$. Vi har $7^2 = 49$ og $8^2 = 64$. Siden 50 ligger mellom 49 og 64, ligger $\sqrt{50}$ mellom 7 og 8. Fordi 50 er svært nær 49, er $\sqrt{50}$ bare litt over 7. Kalkulatoren gir $\sqrt{50} \approx 7{,}07$.

  Slike overslag er nyttige når du regner uten hjelpemidler. De er også en rask kontroll av svaret fra kalkulatoren.

  Vanlig feil: å halvere tallet i stedet for å ta roten, for eksempel å tro at $\sqrt{50} = 25$. Sjekk ved å gange svaret med seg selv: $25 \cdot 25 = 625$, ikke 50.
- $\sqrt{a + b}$ er ikke $\sqrt{a} + \sqrt{b}$. Sjekk: $\sqrt{9 + 16} = 5$, men $\sqrt{9} + \sqrt{16} = 7$.

  Roten kan deles opp ved ganging og deling, men ikke ved pluss og minus. Eksempelet i punktet viser det: $\sqrt{9 + 16} = \sqrt{25} = 5$, mens $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$. De to svarene er ulike, så regelen kan ikke gjelde.

  Regn derfor alltid ut det som står inne i roten først. Ta roten til slutt.

  Eksempel:

  $$\sqrt{36 + 64} = \sqrt{100} = 10$$

  Svaret blir ikke $6 + 8 = 14$.

  Vanlig feil: å «forenkle» $\sqrt{x^2 + 9}$ til $x + 3$. Sett inn et tall for å sjekke. Med $x = 4$ blir $\sqrt{16 + 9} = 5$, men $4 + 3 = 7$.
- Sidelengden i et kvadrat med areal $A$ er $\sqrt{A}$. Kantlengden i en kube med volum $V$ er $\sqrt[3]{V}$.

  Arealet av et kvadrat med side $s$ er $A = s \cdot s = s^2$. For å gå baklengs fra areal til side tar du kvadratroten. Volumet av en kube med kant $k$ er $V = k^3$. Der tar du kubikkroten for å finne kanten.

  Eksempel: En kvadratisk terrasse har areal $36 \text{ m}^2$. Siden er $\sqrt{36} = 6$ m. En kubeformet eske rommer $125 \text{ dm}^3$. Kanten er $\sqrt[3]{125} = 5$ dm.

  Pass på enhetene. Står arealet i $\text{m}^2$, blir siden i m. Står volumet i liter, er det $\text{dm}^3$, og kanten blir i dm.

  Vanlig feil: å dele arealet på 4 for å finne siden. Det er omkretsen som er $4s$. Arealet er $s^2$.
- $\sqrt{10^{2n}} = 10^n$, så røtter av tierpotenser er lette å regne ut uten hjelpemidler.

  Når eksponenten er et partall, tar du roten ved å halvere eksponenten. Det er fordi $10^n \cdot 10^n = 10^{n+n} = 10^{2n}$. Altså er $10^n$ det tallet som ganget med seg selv gir $10^{2n}$.

  Eksempel:

  $$\sqrt{10^6} = 10^3 = 1000 \qquad \sqrt{10\,000} = \sqrt{10^4} = 10^2 = 100$$

  Det samme gjelder små tall: $\sqrt{10^{-4}} = 10^{-2} = 0{,}01$.

  Bruk dette når du får tall med mange nuller. Tell nullene, og sjekk at antallet er et partall. Halvparten av nullene blir igjen i svaret.

  Vanlig feil: å bruke regelen når eksponenten er et oddetall. $\sqrt{10^3} = \sqrt{1000} \approx 31{,}6$, og det er ingen tierpotens.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-4: Regn ut uten hjelpemidler
- nivå: lett

#### a)
Regn ut $\sqrt{144} - \sqrt{9} \cdot \sqrt{4}$.

##### Hint
Regn ut hver rot først, og husk at ganging kommer før minus.

##### Løsning
$$\sqrt{144} - \sqrt{9} \cdot \sqrt{4} = 12 - 3 \cdot 2 = 12 - 6 = 6$$

### oving-5: Kvadratisk tomt og kubisk kasse
- nivå: middels

#### a)
En kvadratisk tomt har arealet 2025 m². Hvor mange meter gjerde trengs rundt hele tomta?

##### Hint
Finn sidelengden med kvadratrot. Omkretsen er fire sider.

##### Løsning
$$s = \sqrt{2025} = 45$$
Sidene er 45 m, og gjerdet blir $4 \cdot 45 = 180$ m.

#### b)
En kubeformet kasse rommer 64 liter. Hvor lang er hver kant i centimeter?

##### Hint
1 liter er 1 dm³. Bruk kubikkrot.

##### Løsning
$$V = 64 \text{ dm}^3 \qquad k = \sqrt[3]{64} = 4$$
Kanten er 4 dm, altså 40 cm.

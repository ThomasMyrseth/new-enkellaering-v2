---
tittel: Pytagoras i praksis
rekkefølge: 3
---
Mange praktiske problemer inneholder en skjult rettvinklet trekant: en stige mot en vegg, diagonalen i en skjerm, avstanden mellom to punkter eller den lengste stangen som får plass i en eske.

## Regler
- **Diagonal i et rektangel**: $$d = \sqrt{l^2 + b^2}$$

  En diagonal går fra ett hjørne til det motsatte hjørnet. Den deler rektangelet i to rettvinklede trekanter. Lengden $l$ og bredden $b$ er katetene, og diagonalen $d$ er hypotenusen. Derfor gir Pytagoras $d = \sqrt{l^2 + b^2}$.

  Bruk formelen når du skal finne den lengste avstanden på tvers av en flate, for eksempel et gulv, et bord eller en skjerm.

  Eksempel: En plate er 120 cm lang og 50 cm bred.

  $$d = \sqrt{120^2 + 50^2} = \sqrt{14\,400 + 2500} = \sqrt{16\,900} = 130 \text{ cm}$$

  Vanlig feil: å legge sammen lengden og bredden, $120 + 50 = 170$ cm. Diagonalen er kortere enn å gå langs to sider.
- **Romdiagonal i en eske** (rett firkantet prisme): $$d = \sqrt{l^2 + b^2 + h^2}$$

  Romdiagonalen går fra et nedre hjørne i esken til det motsatte øvre hjørnet, tvers gjennom esken. $l$, $b$ og $h$ er lengde, bredde og høyde. Romdiagonalen er den lengste rette linjen som får plass i esken.

  Hvorfor stemmer formelen? Diagonalen i bunnen har lengde $\sqrt{l^2 + b^2}$. Den danner en rettvinklet trekant sammen med høyden $h$ og romdiagonalen $d$. Pytagoras gir

  $$d^2 = \left(\sqrt{l^2 + b^2}\right)^2 + h^2 = l^2 + b^2 + h^2$$

  Eksempel: En eske er 12 cm lang, 4 cm bred og 3 cm høy.

  $$d = \sqrt{12^2 + 4^2 + 3^2} = \sqrt{144 + 16 + 9} = \sqrt{169} = 13 \text{ cm}$$

  Vanlig feil: å glemme høyden og bare regne ut diagonalen i bunnen.
- **Avstand mellom to punkter i et koordinatsystem**: $$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

  To punkter $(x_1, y_1)$ og $(x_2, y_2)$ i et koordinatsystem ligger ofte på skrå fra hverandre. Tegn en vannrett og en loddrett strek mellom dem. Da får du en rettvinklet trekant. Den vannrette kateten er $x_2 - x_1$, og den loddrette er $y_2 - y_1$. Avstanden $d$ mellom punktene er hypotenusen.

  Eksempel: Finn avstanden mellom $(1, 2)$ og $(7, 10)$.

  $$d = \sqrt{(7 - 1)^2 + (10 - 2)^2} = \sqrt{6^2 + 8^2} = \sqrt{100} = 10$$

  Det spiller ingen rolle hvilket punkt du kaller nummer 1. Differansen kan bli negativ, men når du opphøyer i andre, blir den positiv.

  Vanlig feil: å glemme parentesen ved negative tall. $(-2 - 3)^2 = (-5)^2 = 25$, ikke $-25$.
- **Høyden i en likesidet trekant** (side $s$): $$h = \sqrt{s^2 - \left(\frac{s}{2}\right)^2}$$

  I en likesidet trekant er alle sidene like lange, $s$. Høyden $h$ går fra toppen og rett ned på midten av grunnlinjen. Den deler trekanten i to like, rettvinklede trekanter. I hver av dem er hypotenusen $s$, den ene kateten er halve grunnlinjen $\frac{s}{2}$, og den andre kateten er høyden.

  Derfor gir Pytagoras $h = \sqrt{s^2 - \left(\frac{s}{2}\right)^2}$. Du trekker fra fordi du skal finne en katet.

  Eksempel: En likesidet trekant har side 10 cm.

  $$h = \sqrt{10^2 - 5^2} = \sqrt{100 - 25} = \sqrt{75} \approx 8{,}66 \text{ cm}$$

  Nå kan du finne arealet: $\frac{10 \cdot 8{,}66}{2} \approx 43{,}3$ cm².

  Vanlig feil: å bruke hele siden $s$ som den korte kateten. Høyden treffer midten, så kateten er $\frac{s}{2}$.

## Nøkkelpunkter
- Lag en skisse og marker den rette vinkelen før du regner.

  I praktiske oppgaver står trekanten sjelden tegnet. En skisse gjør det lettere å se hvilke sider du kjenner, og hvilken side som er hypotenusen.

  Slik gjør du det:

  1. Tegn situasjonen enkelt, med streker.
  2. Marker den rette vinkelen med et lite kvadrat.
  3. Skriv på lengdene du kjenner, og kall den ukjente $x$.
  4. Finn hypotenusen: siden rett overfor den rette vinkelen.
  5. Bruk Pytagoras.

  Eksempel: Et tau går fra toppen av en 8 m høy flaggstang ned til et punkt på bakken 6 m fra foten. Flaggstangen står rett opp, så den rette vinkelen er ved foten. Tauet er hypotenusen.

  $$x = \sqrt{8^2 + 6^2} = \sqrt{64 + 36} = \sqrt{100} = 10 \text{ m}$$
- Stige mot vegg: stigen er hypotenusen, veggen og bakken er katetene.

  En stige som står mot en vegg, danner en rettvinklet trekant. Veggen står rett opp fra bakken, så den rette vinkelen er der veggen møter bakken. Stigen ligger rett overfor dette hjørnet og er derfor hypotenusen. Høyden opp på veggen og avstanden langs bakken er katetene.

  Eksempel: En stige er 6,5 m lang og når 6 m opp på veggen. Hvor langt fra veggen står foten?

  $$x = \sqrt{6{,}5^2 - 6^2} = \sqrt{42{,}25 - 36} = \sqrt{6{,}25} = 2{,}5 \text{ m}$$

  Du trekker fra, fordi du skal finne en katet.

  Vanlig feil: å legge sammen kvadratene. Da blir svaret lengre enn stigen, og det er umulig.
- Størrelsen på en skjerm i tommer er lengden av diagonalen.

  Når en skjerm selges som en 55-tommers TV, er det diagonalen som er 55 tommer. Det er avstanden fra et hjørne til det motsatte hjørnet. Bredden og høyden er katetene, og diagonalen er hypotenusen. En tomme er 2,54 cm.

  Eksempel: En skjerm er 40 cm bred og 30 cm høy.

  $$d = \sqrt{40^2 + 30^2} = \sqrt{1600 + 900} = \sqrt{2500} = 50 \text{ cm}$$

  I tommer blir det $\frac{50}{2{,}54} \approx 19{,}7$ tommer.

  En 55-tommers TV har diagonal $55 \cdot 2{,}54 = 139{,}7$ cm.

  Vanlig feil: å tro at størrelsen i tommer er bredden på skjermen.
- Romdiagonalen finnes med Pytagoras to ganger: først diagonalen i bunnen, så diagonalen opp til motsatt hjørne.

  Romdiagonalen går tvers gjennom esken. Den er vanskelig å se i én trekant, så du deler opp i to steg.

  Slik gjør du det:

  1. Finn diagonalen i bunnen med $\sqrt{l^2 + b^2}$.
  2. Tenk deg en trekant som står på høykant. Bunndiagonalen er den ene kateten, og høyden i esken er den andre.
  3. Bruk Pytagoras igjen for å finne hypotenusen. Det er romdiagonalen.

  Eksempel: En eske er 6 cm lang, 8 cm bred og 24 cm høy.

  $$d_{\text{bunn}} = \sqrt{6^2 + 8^2} = \sqrt{100} = 10 \text{ cm}$$

  $$d = \sqrt{10^2 + 24^2} = \sqrt{100 + 576} = \sqrt{676} = 26 \text{ cm}$$

  Vanlig feil: å stoppe etter første steg. Bunndiagonalen er bare veien over bunnen, ikke opp til det øverste hjørnet.
- Kombiner med formlikhet når to trekanter har like vinkler.

  Noen oppgaver har to trekanter, der den ene er en forstørring av den andre. Da trenger du begge verktøyene. Pytagoras finner en manglende side i én rettvinklet trekant. Formlikhet overfører lengder fra den ene trekanten til den andre.

  Slik gjør du det:

  1. Finn de manglende sidene i den store trekanten med Pytagoras.
  2. Sjekk at trekantene har like vinkler, så de er formlike.
  3. Finn forholdet $k$ mellom samsvarende sider.
  4. Gang eller del med $k$ for å finne sidene i den andre trekanten.

  Eksempel: En rampe stiger 1 m over en vannrett lengde på 2,4 m. Lengden av rampen er

  $$\sqrt{1^2 + 2{,}4^2} = \sqrt{6{,}76} = 2{,}6 \text{ m}$$

  En støtte står loddrett under rampen, 1,2 m fra starten. Den lille trekanten er formlik med den store, med $k = \frac{1{,}2}{2{,}4} = 0{,}5$. Støtten er derfor $0{,}5 \cdot 1 = 0{,}5$ m høy.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Stige mot vegg
- nivå: middels
- regel: diagonal-i-et-rektangel

#### a)
En stige er 5 m lang. Foten av stigen står 1,4 m fra veggen. Hvor høyt opp på veggen når stigen?

##### Hint
Stigen er hypotenusen. Finn kateten langs veggen.

##### Løsning
$$h = \sqrt{5^2 - 1{,}4^2} = \sqrt{25 - 1{,}96} = \sqrt{23{,}04} = 4{,}8$$
Stigen når 4,8 m opp på veggen.

##### Svar
tall: 4,8

### oving-6: Får stangen plass i esken?
- nivå: vanskelig
- regel: diagonal-i-et-rektangel, romdiagonal-i-en-eske

#### a)
En eske har målene 60 cm, 40 cm og 45 cm. Får en 85 cm lang stang plass flatt på bunnen av esken?

##### Hint
Den lengste linjen på bunnen er diagonalen i bunnrektangelet.

##### Løsning
$$d = \sqrt{60^2 + 40^2} = \sqrt{3600 + 1600} = \sqrt{5200} \approx 72{,}1$$
Diagonalen i bunnen er omtrent 72 cm, så stangen får ikke plass flatt på bunnen.

##### Svar
[diagonal i bunnen (cm)] tall: 72,1 ± 0,1

#### b)
Får stangen plass hvis den ligger på skrå fra et nedre hjørne til motsatt øvre hjørne?

##### Hint
Bruk romdiagonalen $\sqrt{l^2 + b^2 + h^2}$.

##### Løsning
$$d = \sqrt{60^2 + 40^2 + 45^2} = \sqrt{3600 + 1600 + 2025} = \sqrt{7225} = 85$$
Romdiagonalen er nøyaktig 85 cm. I teorien får stangen akkurat plass, men i praksis blir det for trangt hvis stangen har en viss tykkelse.

##### Svar
[romdiagonal (cm)] tall: 85

## Flervalg
### flervalg-1
- regel: diagonal-i-et-rektangel

En dør er 2 m høy og 0,8 m bred. Hvor lang er diagonalen?

- [x] 2,15 m
  Riktig. $d = \sqrt{2^2 + 0{,}8^2} = \sqrt{4 + 0{,}64} = \sqrt{4{,}64} \approx 2{,}15$ m.
- [ ] 2,8 m
  Du har lagt sammen høyden og bredden. Diagonalen er kortere enn å gå langs to sider.
- [ ] 4,64 m
  Du har glemt å ta kvadratroten. $\sqrt{4{,}64} \approx 2{,}15$.
- [ ] 1,83 m
  Du har trukket fra kvadratene. Diagonalen er hypotenusen, så du legger dem sammen.

### flervalg-2
- regel: diagonal-i-et-rektangel

En skjerm er 48 cm bred og 36 cm høy. Hvor lang er diagonalen?

- [x] 60 cm
  Riktig. $d = \sqrt{48^2 + 36^2} = \sqrt{2304 + 1296} = \sqrt{3600} = 60$ cm.
- [ ] 84 cm
  Du har lagt sammen bredden og høyden. Diagonalen er kortere enn to sider til sammen.
- [ ] 3600 cm
  Du har glemt å ta kvadratroten. $\sqrt{3600} = 60$.
- [ ] 31,7 cm
  Du har trukket fra kvadratene. Diagonalen er hypotenusen, så du legger dem sammen.

### flervalg-3
- regel: romdiagonal-i-en-eske

En eske er 2 dm lang, 3 dm bred og 6 dm høy. Hvor lang er romdiagonalen?

- [x] 7 dm
  Riktig. $d = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7$ dm.
- [ ] 3,6 dm
  Det er bare diagonalen i bunnen, $\sqrt{2^2 + 3^2}$. Ta med høyden også.
- [ ] 11 dm
  Du har lagt sammen lengden, bredden og høyden. Romdiagonalen er kortere enn det.
- [ ] 49 dm
  Du har glemt å ta kvadratroten. $\sqrt{49} = 7$.

### flervalg-4
- regel: avstand-mellom-to-punkter-i-et-koordinatsystem

Hva er avstanden mellom punktene $(1, 2)$ og $(4, 6)$?

- [x] 5
  Riktig. $d = \sqrt{(4 - 1)^2 + (6 - 2)^2} = \sqrt{9 + 16} = \sqrt{25} = 5$.
- [ ] 7
  Du har lagt sammen $3 + 4$. Avstanden er hypotenusen: $\sqrt{3^2 + 4^2}$.
- [ ] 25
  Du har glemt å ta kvadratroten. $\sqrt{25} = 5$.
- [ ] 9,4
  Du har lagt sammen koordinatene, $(4 + 1)$ og $(6 + 2)$. Du skal trekke fra: $(4 - 1)$ og $(6 - 2)$.

### flervalg-5
- regel: avstand-mellom-to-punkter-i-et-koordinatsystem

Hva er avstanden mellom punktene $(-2, 1)$ og $(3, 13)$?

- [x] 13
  Riktig. $d = \sqrt{(3 - (-2))^2 + (13 - 1)^2} = \sqrt{5^2 + 12^2} = \sqrt{169} = 13$.
- [ ] 10,9
  Du har regnet $(-2 - 3)^2$ som $-25$. Men $(-5)^2 = 25$. Et kvadrat er aldri negativt.
- [ ] 12,0
  Du har regnet $3 - 2 = 1$ og glemt minustegnet. $3 - (-2) = 5$.
- [ ] 17
  Du har lagt sammen $5 + 12$. Avstanden er $\sqrt{5^2 + 12^2}$.

### flervalg-6
- regel: hoyden-i-en-likesidet-trekant

En likesidet trekant har sider på 6 cm. Hvor høy er trekanten?

- [x] 5,2 cm
  Riktig. $h = \sqrt{6^2 - 3^2} = \sqrt{36 - 9} = \sqrt{27} \approx 5{,}2$ cm.
- [ ] 0 cm
  Du har brukt hele siden som den korte kateten, $\sqrt{6^2 - 6^2}$. Høyden treffer midten, så kateten er $\frac{6}{2} = 3$ cm.
- [ ] 6,7 cm
  Du har lagt sammen kvadratene. Siden på 6 cm er hypotenusen, så høyden må være kortere.
- [ ] 3 cm
  3 cm er halve grunnlinjen. Høyden finner du med Pytagoras: $\sqrt{6^2 - 3^2}$.

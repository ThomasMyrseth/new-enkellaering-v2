---
tittel: Beregne sider og vinkler
rekkefølge: 2
---
Kjenner du én side og én vinkel, eller to sider, kan du finne resten av den rettvinklede trekanten. For å finne en vinkel bruker du de omvendte funksjonene på kalkulatoren.

## Regler
- **Finn en side** (kjent vinkel $v$ og hypotenus $c$): $$\text{motstående} = c \cdot \sin v \qquad \text{hosliggende} = c \cdot \cos v$$

  Formlene kommer rett fra definisjonene. $\sin v = \frac{\text{motstående}}{c}$, og ganger du med $c$ på begge sider, står motstående katet alene. Det samme gjelder cosinus og hosliggende katet. Kjenner du hypotenusen og en vinkel, kan du altså finne begge katetene.

  Eksempel: En takspærre er 5,5 m lang og har takvinkel $30^\circ$.

  $$\text{høyde} = 5{,}5 \cdot \sin 30^\circ = 2{,}75 \text{ m} \qquad \text{vannrett lengde} = 5{,}5 \cdot \cos 30^\circ \approx 4{,}76 \text{ m}$$

  Vanlig feil: å bytte om sinus og cosinus. Høyden ligger rett overfor takvinkelen, så den bruker sinus.
- **Finn hypotenusen** (kjent hosliggende katet): $$c = \frac{\text{hosliggende}}{\cos v}$$

  Her kjenner du en katet og vil finne hypotenusen. Start med $\cos v = \frac{\text{hosliggende}}{c}$. Gang med $c$ og del på $\cos v$, så står $c$ alene. Kjenner du motstående katet i stedet, blir det $c = \frac{\text{motstående}}{\sin v}$.

  Eksempel: En rampe skal dekke 3 m langs bakken og ha vinkelen $25^\circ$. Hvor lang må rampen være?

  $$c = \frac{3}{\cos 25^\circ} \approx 3{,}31 \text{ m}$$

  Vanlig feil: å gange i stedet for å dele. $3 \cdot \cos 25^\circ \approx 2{,}72$ m er kortere enn kateten, og det er umulig for en hypotenus.
- **Finn en vinkel**: $$v = \sin^{-1}\left(\frac{\text{motstående}}{\text{hypotenus}}\right) \qquad v = \tan^{-1}\left(\frac{\text{motstående}}{\text{hosliggende}}\right)$$

  Sinus gjør en vinkel om til et forhold mellom sider. $\sin^{-1}$ går motsatt vei: fra forholdet tilbake til vinkelen. På kalkulatoren finner du den ofte som SHIFT og sin. Det samme gjelder $\cos^{-1}$ og $\tan^{-1}$. Velg funksjon etter hvilke to sider du kjenner.

  Eksempel: Et tak stiger 1,5 m over en vannrett lengde på 4 m. Du kjenner begge katetene, så bruk tangens.

  $$v = \tan^{-1}\left(\frac{1{,}5}{4}\right) \approx 20{,}6^\circ$$

  Vanlig feil: å trykke sin i stedet for $\sin^{-1}$. Da får du et lite desimaltall, ikke en vinkel.
- **Vinkelsum i en trekant**: $$A + B + C = 180^\circ$$

  De tre vinklene i en trekant er alltid $180^\circ$ til sammen. Klipper du av hjørnene og legger dem inntil hverandre, danner de en rett linje. I en rettvinklet trekant er én vinkel $90^\circ$. De to andre er derfor $90^\circ$ til sammen.

  Eksempel: En rampe danner $23{,}6^\circ$ med bakken. Den rette vinkelen er $90^\circ$. Den tredje vinkelen, øverst ved rampen, er

  $$180^\circ - 90^\circ - 23{,}6^\circ = 66{,}4^\circ$$

  Bruk vinkelsummen når du har funnet én spiss vinkel og trenger den andre. Da slipper du å regne med trigonometri én gang til.

## Nøkkelpunkter
- Tegn en skisse og marker hvilken side som er motstående, hosliggende og hypotenus for vinkelen du bruker.

  De fleste feil i trigonometri kommer av at man velger feil side eller feil funksjon. En skisse gjør det tydelig. Den trenger ikke være nøyaktig, men den må ha rett vinkel og alle mål.

  Slik gjør du det:
  - Tegn trekanten, og marker den rette vinkelen.
  - Skriv på målene du kjenner, og sett et spørsmålstegn ved det du skal finne.
  - Marker vinkelen du bruker, og skriv H, M og K for hypotenus, motstående og hosliggende.
  - Velg funksjon: motstående og hypotenus gir sinus, hosliggende og hypotenus gir cosinus, og de to katetene gir tangens.

  Eksempel: En stige er 4 m og står med $65^\circ$ mot bakken. Du skal finne hvor høyt den når. Stigen er hypotenusen, og høyden er motstående katet. Da bruker du sinus.
- Sjekk at kalkulatoren regner i grader, ikke radianer.

  Kalkulatoren kan måle vinkler i grader eller radianer. I 1P-Y bruker du alltid grader. Står kalkulatoren i radianer, får du helt feil svar uten at du merker det.

  Slik sjekker du: Regn ut $\sin 30^\circ$. Får du 0,5, står kalkulatoren i grader (DEG). Får du omtrent $-0{,}988$, står den i radianer (RAD), og du må endre innstillingen.

  I GeoGebra må du skrive gradtegnet, for eksempel sin(30°). Uten gradtegnet tolkes tallet som radianer.
- Takvinkel, rampe og stigning: høyden er motstående katet, og den vannrette lengden er hosliggende katet.

  Takvinkelen og vinkelen til en rampe måles mellom det skrå og det vannrette. Den loddrette høyden ligger da rett overfor vinkelen, og den vannrette lengden ligger inntil. Selve taket eller rampen er hypotenusen.

  Eksempel: En takvinkel er $30^\circ$, og den vannrette lengden er 2,5 m.

  $$\text{høyde} = 2{,}5 \cdot \tan 30^\circ \approx 1{,}44 \text{ m} \qquad \text{sperre} = \frac{2{,}5}{\cos 30^\circ} \approx 2{,}89 \text{ m}$$

  Stigning i prosent er høyden delt på den vannrette lengden, ganget med 100. En rampe som stiger 0,5 m over 6 m vannrett, har stigning $\frac{0{,}5}{6} \cdot 100 \approx 8{,}3$ %.

  Vanlig feil: å bruke lengden av rampen som vannrett lengde. Rampen er hypotenusen.
- Kontroller med Pytagoras når du har funnet alle sidene.

  Når du har regnet ut sidene med sinus, cosinus eller tangens, kan du sjekke dem med Pytagoras. Katetene i andre skal til sammen bli hypotenusen i andre. Stemmer det, har du trolig valgt riktige funksjoner. Stemmer det ikke, har du kanskje byttet om sinus og cosinus.

  Eksempel: Spærren på 5,5 m med takvinkel $30^\circ$ ga katetene 2,75 m og 4,76 m.

  $$2{,}75^2 + 4{,}76^2 \approx 30{,}22 \qquad 5{,}5^2 = 30{,}25$$

  Tallene er nesten like. Den lille forskjellen kommer av avrunding, så svaret stemmer.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Vinkel på en rampe
- nivå: middels

#### a)
En rampe er 4,5 m lang og går 0,5 m opp. Hvor stor vinkel danner rampen med bakken?

##### Hint
Rampen er hypotenusen, og høyden er motstående katet. Bruk $\sin^{-1}$.

##### Løsning
$$v = \sin^{-1}\left(\frac{0{,}5}{4{,}5}\right) \approx 6{,}4^\circ$$

### oving-4: Takhøyde og sperrelengde
- nivå: middels

#### a)
Et saltak har takvinkel $35^\circ$. Den vannrette avstanden fra veggen til mønet er 4 m. Hvor høyt er mønet over veggen, og hvor lang er sperren?

##### Hint
Høyden er motstående katet, og den vannrette avstanden er hosliggende katet. Sperren er hypotenusen.

##### Løsning
$$h = 4 \cdot \tan 35^\circ \approx 2{,}80 \text{ m}$$
$$\text{sperre} = \frac{4}{\cos 35^\circ} \approx 4{,}88 \text{ m}$$

---
tittel: Eksponentielle modeller
rekkefølge: 3
---
En eksponentiell modell $f(x) = a \cdot b^x$ beskriver noe som endrer seg med samme prosent hver periode. Med digitale verktøy kan du lage modellen, regne ut verdier, løse likninger og summere beløp over flere perioder.

## Regler
- **Eksponentiell modell** ($a$ = startverdi, $b$ = vekstfaktor): $$f(x) = a \cdot b^x$$

  En eksponentiell modell beskriver noe som endres med samme prosent hver periode. $a$ er startverdien, altså verdien når $x = 0$. $b$ er vekstfaktoren per periode, og $x$ er antall perioder.

  Er $b > 1$, vokser størrelsen. Er $b$ mellom 0 og 1, avtar den. Modellen er den samme som regelen $\text{gammel verdi} \cdot V^n$, bare skrevet som en funksjon av tiden.

  Eksempel: en bil koster 350 000 kroner som ny og taper 12 % av verdien hvert år. Vekstfaktoren er $0{,}88$, så modellen er

  $$f(x) = 350\,000 \cdot 0{,}88^x$$

  Etter 4 år er verdien $f(4) = 350\,000 \cdot 0{,}88^4 \approx 209\,893$, altså omtrent 210 000 kroner.

  I GeoGebra skriver du modellen inn som en funksjon. Da kan du tegne grafen og regne ut verdier som $f(4)$.

  Vanlig feil: å skrive prosenten i stedet for vekstfaktoren, for eksempel $0{,}12^x$. En annen feil er å bytte om $a$ og $b$.
- **Vekstfaktor fra halveringstid $T$**: $$b = 0{,}5^{\frac{1}{T}}$$

  Halveringstiden $T$ er tiden det tar før en størrelse er halvert. Etter $T$ perioder er startverdien ganget med $b^T$, og det skal være $0{,}5$. Altså må $b^T = 0{,}5$. Da er $b = 0{,}5^{\frac{1}{T}}$.

  Å opphøye i $\frac{1}{T}$ er det samme som å ta $T$-te roten. Du finner altså tallet som ganget med seg selv $T$ ganger gir $0{,}5$.

  Eksempel: et legemiddel i blodet halveres hver fjerde time.

  $$b = 0{,}5^{\frac{1}{4}} \approx 0{,}841$$

  Hver time er omtrent 84,1 % igjen. Mengden synker altså med omtrent 15,9 % per time.

  Bruk regelen når oppgaven oppgir halveringstid i stedet for prosent. Samme idé virker for doblingstid: da er $b = 2^{\frac{1}{T}}$.

  Vanlig feil: å regne $b = \frac{0{,}5}{T}$ eller å dele 50 % likt på periodene. Pass også på parentesen rundt $\frac{1}{T}$ på kalkulatoren.
- **Når er verdien $c$?** Løs grafisk eller med CAS: $$a \cdot b^x = c$$

  Ofte vil du vite når modellen når en bestemt verdi $c$. Da setter du modellen lik $c$ og løser likningen for $x$. Den ukjente står i eksponenten, så du løser likningen med et digitalt verktøy.

  Grafisk: tegn $f(x) = a \cdot b^x$ og den vannrette linjen $y = c$ i GeoGebra. Finn skjæringspunktet. $x$-koordinaten til punktet er svaret. Med CAS skriver du inn likningen og bruker «Løs».

  Eksempel: en sparekonto har 20 000 kroner og vokser med 3 % per år. Når står det 30 000 kroner på kontoen?

  $$20\,000 \cdot 1{,}03^x = 30\,000 \quad\Rightarrow\quad x \approx 13{,}7$$

  Etter omtrent 13,7 år ifølge modellen. Legger banken til renter én gang i året, er beløpet over 30 000 kroner først etter 14 år.

  Vanlig feil: å stoppe ved tallet fra verktøyet. Rund av fornuftig, og skriv med ord hva svaret betyr i situasjonen.

## Nøkkelpunkter
- Kontroller modellen: etter $T$ år skal $b^T$ være omtrent $0{,}5$ ved halvering.

  Når du har funnet en vekstfaktor fra halveringstiden, bør du sjekke den. Regn ut $b^T$. Blir svaret omtrent $0{,}5$, halverer modellen verdien på $T$ år, slik den skal.

  Kontrollen avslører regnefeil og for grov avrunding. Den er også en god måte å svare på når oppgaven ber deg vise at en modell passer.

  Eksempel: halveringstiden er 10 år. Du finner $b = 0{,}5^{\frac{1}{10}} \approx 0{,}933$. Kontroll:

  $$0{,}933^{10} \approx 0{,}50$$

  Modellen halverer altså verdien hvert tiende år. Hadde du rundet av til $b = 0{,}93$, ville du fått $0{,}93^{10} \approx 0{,}48$. Det er litt for lite, så bruk minst tre desimaler.

  Vanlig feil: å regne $b \cdot T$ i stedet for $b^T$.
- «Redusert med 40 %» betyr at 60 % er igjen. Løs $b^x = 0{,}6$.

  Når en mengde er redusert med 40 %, er 60 % av den igjen. Du skal derfor finne når modellen er 60 % av startverdien: $a \cdot b^x = 0{,}6 \cdot a$. Deler du på $a$ på begge sider, får du $b^x = 0{,}6$. Startverdien forsvinner.

  Slik gjør du det. Gjør om reduksjonen til det som er igjen: $1 - 0{,}40 = 0{,}60$. Sett opp $b^x = 0{,}6$. Løs likningen grafisk eller med CAS.

  Eksempel: en bil taper 12 % av verdien per år, så $b = 0{,}88$. Når har verdien sunket med 40 %?

  $$0{,}88^x = 0{,}6 \quad\Rightarrow\quad x \approx 4{,}0$$

  Etter omtrent 4 år er verdien redusert med 40 %.

  Vanlig feil: å løse $b^x = 0{,}4$. Da finner du når 40 % er igjen, altså når verdien er redusert med 60 %.
- Summen av beløp over flere måneder finner du med regneark eller med en løkke i et program.

  Noen ganger skal du ikke finne én verdi, men legge sammen mange. Du kan for eksempel spare et beløp hver måned, eller en utgift kan øke med samme prosent hver måned. Da må du regne ut beløpet for hver periode og summere.

  Med regneark skriver du månedsnummer i kolonne A og beløpet i kolonne B. Første beløp skriver du inn selv. I cellen under ganger du cellen over med vekstfaktoren, for eksempel `=B2*1,02`. Kopier formelen nedover, og summer til slutt med `=SUMMER(B2:B13)`.

  Med et program lager du én variabel for beløpet og én for summen. I en løkke legger du beløpet til summen og ganger beløpet med vekstfaktoren. Løkken går én gang per måned.

  Eksempel: en strømregning er 1000 kroner i januar og øker med 2 % per måned. Hva betaler du for 12 måneder?

  $$1000 + 1000 \cdot 1{,}02 + 1000 \cdot 1{,}02^2 + \dots + 1000 \cdot 1{,}02^{11} \approx 13\,412$$

  Du betaler omtrent 13 412 kroner.

  Vanlig feil: å ta med ett ledd for mye eller for lite. 12 måneder gir eksponenter fra 0 til 11, ikke fra 1 til 12.
- En modell er en forenkling. Kommenter om den er rimelig langt fram i tid.

  En eksponentiell modell antar at prosenten er den samme hele tiden. I virkeligheten endrer forholdene seg. Renter går opp og ned, og en bestand kan ikke vokse uten grenser fordi mat og plass tar slutt.

  Derfor bør du vurdere modellen når den brukes langt fram i tid. Spør deg selv: gir svaret mening i virkeligheten? Hva kan endre seg?

  Eksempel: en by har 40 000 innbyggere og vokser med 2 % per år. Modellen $f(x) = 40\,000 \cdot 1{,}02^x$ gir $f(50) \approx 107\,664$, altså omtrent 108 000 innbyggere om 50 år. Det krever mange nye boliger og skoler, og veksten vil trolig endre seg lenge før det.

  En avtagende modell kommer heller aldri helt ned til null. Gir modellen 0,3 fisk i et vann, kan den ikke brukes så langt fram.

  Vanlig feil: å regne ut et tall uten å kommentere det. Når oppgaven ber deg vurdere modellen, skal du gi en kort begrunnelse med ord.

## Eksamensoppgaver
### eksamen-5: Fiskebestand som halveres
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 6
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 26
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
En fiskebestand i et vann er halvert de seks siste årene. I dag er det 20 000 fisk. Forskerne tror bestanden fortsetter å halveres hvert sjette år. Vis at $F(x) = 20\,000 \cdot 0{,}891^x$ er en god modell for antall fisk etter $x$ år.

##### Hint
Hvilken vekstfaktor $b$ gir $b^6 = 0{,}5$?

##### Løsning
$$b = 0{,}5^{\frac{1}{6}} \approx 0{,}891$$
Kontroll: $0{,}891^6 \approx 0{,}50$. Modellen halverer bestanden hvert sjette år.

#### b)
Hvor stor er bestanden etter 9 år ifølge modellen?

##### Hint
Sett inn $x = 9$.

##### Løsning
$$F(9) = 20\,000 \cdot 0{,}891^9 \approx 7\,078$$
Bestanden er omtrent 7 100 fisk.

#### c)
Hvor mange år tar det før bestanden er redusert med 40 %?

##### Hint
Da er 60 % igjen, altså 12 000 fisk.

##### Løsning
$$20\,000 \cdot 0{,}891^x = 12\,000 \quad\Rightarrow\quad 0{,}891^x = 0{,}6 \quad\Rightarrow\quad x \approx 4{,}4$$
Det tar omtrent 4,4 år.

## Øvingsoppgaver
### oving-3: Når er lånet doblet?
- nivå: vanskelig

#### a)
En ubetalt gjeld på 10 000 kroner vokser med 2 % per måned. Lag en modell, og finn ut hvor mange måneder det tar før gjelden er doblet.

##### Hint
Modellen er $G(x) = 10\,000 \cdot 1{,}02^x$. Løs $G(x) = 20\,000$ med CAS eller grafisk.

##### Løsning
$$10\,000 \cdot 1{,}02^x = 20\,000 \quad\Rightarrow\quad 1{,}02^x = 2 \quad\Rightarrow\quad x \approx 35{,}0$$
Gjelden er doblet etter omtrent 35 måneder, altså nesten tre år.

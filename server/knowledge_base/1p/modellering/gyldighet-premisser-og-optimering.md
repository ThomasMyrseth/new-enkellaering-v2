---
tittel: Gyldighet, premisser og optimering
rekkefølge: 2
---
En modell bygger på antakelser og gjelder bare for noen verdier. I optimeringsoppgaver bruker du modellen til å finne det beste valget, for eksempel størst mulig volum.

## Regler
- **Modelleringsprosessen**: $$\text{situasjon} \;\to\; \text{antakelser} \;\to\; \text{modell} \;\to\; \text{løsning} \;\to\; \text{vurdering}$$
- **Volum av en eske** (kvadrater med side $x$ skjæres bort i hjørnene av en plate $l \times b$): $$V(x) = x \cdot (l - 2x) \cdot (b - 2x)$$
- **Gyldighetsområde for esken** ($b \leq l$): $$0 < x < \frac{b}{2}$$

## Nøkkelpunkter
- En modell er en forenkling. Skriv hvilke antakelser (premisser) du gjør, og vurder hvordan svaret endres om en antakelse endres.
- Gyldighetsområdet er verdiene der modellen gir mening. Lengder kan ikke være negative, og antall må ofte være hele tall.
- Systematisk oversikt: lag en tabell i regneark med jevne steg i $x$. Den viser omtrent hvor det beste valget ligger, før du tegner grafen.
- Bruk av modellen langt utenfor dataene er usikkert. Si fra om det i svaret.
- I selvstendig arbeid: still et tydelig spørsmål, samle data, lag modellen, presenter resultatet og drøft svakheter.

## Eksamensoppgaver
### eksamen-3: Eske av en pappplate
- eksamen: 1P høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 8
- poeng: 7
- pdf: https://www.matematikk.net/res/eksamen/1P/eks/LK20/1P_H24_LK20.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/1P_2024_h%C3%B8st_LK20_L%C3%98SNING

#### a)
Mia lager esker av rektangulære pappplater som er 60 cm lange og 40 cm brede. Hun skjærer bort et kvadrat med side $x$ cm i hvert hjørne og bretter opp kantene.

Vis at esken rommer 7,5 liter når $x = 5$.

##### Hint
Bunnen blir $60 - 2x$ lang og $40 - 2x$ bred, og høyden er $x$.

##### Løsning
$$V = 5 \cdot (60 - 10) \cdot (40 - 10) = 5 \cdot 50 \cdot 30 = 7500 \text{ cm}^3$$
$7500$ cm³ er $7{,}5$ dm³, altså 7,5 liter.

#### b)
Lag en systematisk oversikt over volumet for ulike verdier av $x$, og bruk den til å anslå hvilken $x$ som gir størst volum.

##### Hint
Bruk regneark og la $x$ gå fra 0 til 20 med steg på 2.

##### Løsning
| $x$ (cm) | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| $V$ (cm³) | 4032 | 6656 | 8064 | 8448 | 8000 | 6912 |

Volumet er størst omtrent ved $x = 8$.

#### c)
Sett opp et funksjonsuttrykk for volumet, og tegn grafen.

##### Hint
Bruk regelen for volum av en eske med $l = 60$ og $b = 40$.

##### Løsning
$$V(x) = x \cdot (60 - 2x) \cdot (40 - 2x), \quad 0 < x < 20$$
Grafen starter i 0, stiger til et toppunkt og synker til 0 ved $x = 20$.

#### d)
Hvor store kvadrater må Mia skjære bort for at volumet skal bli størst mulig? Hvor stort blir volumet?

##### Hint
Bruk Ekstremalpunkt på grafen i c).

##### Løsning
Toppunktet er omtrent $(7{,}85; 8450)$. Mia bør skjære bort kvadrater med side omtrent 7,9 cm. Esken rommer da omtrent 8450 cm³, altså omtrent 8,5 liter.

#### e)
Hva er gyldighetsområdet til modellen? Begrunn svaret.

##### Hint
Hva skjer med bredden på bunnen når $x$ nærmer seg 20?

##### Løsning
$x$ må være større enn 0 for at esken skal få høyde, og bredden $40 - 2x$ må være større enn 0, så $x < 20$. Gyldighetsområdet er $0 < x < 20$.

## Øvingsoppgaver
### oving-2: Høyden til et barn
- nivå: middels

#### a)
Høyden til et barn er modellert med $h(x) = 6x + 80$ cm, der $x$ er alderen i år. Modellen passer godt fra 1 til 10 år. Hvorfor kan modellen ikke brukes når $x = 40$?

##### Hint
Regn ut $h(40)$ og vurder svaret.

##### Løsning
$$h(40) = 6 \cdot 40 + 80 = 320$$
En voksen er ikke 320 cm høy. Barn slutter å vokse i tenårene, så en lineær modell gjelder bare i perioden der dataene er hentet fra.

### oving-3: Sykkel eller buss?
- nivå: vanskelig

#### a)
Sofie bruker et månedskort på bussen som koster 700 kroner. Hun vurderer å kjøpe en sykkel til 6000 kroner. Vedlikehold av sykkelen koster omtrent 1200 kroner per år. Anta at hun sykler hele året. Etter hvor mange måneder har sykkelen lønt seg?

##### Hint
Finn vedlikehold per måned. Hvor mye sparer hun da hver måned?

##### Løsning
Vedlikehold per måned er $\frac{1200}{12} = 100$ kroner, så hun sparer $700 - 100 = 600$ kroner per måned.
$$\frac{6000}{600} = 10$$
Sykkelen har lønt seg etter 10 måneder.

#### b)
Endre premisset: Sofie sykler bare 8 måneder i året og tar buss de andre 4 månedene. Hvor lang tid tar det nå før sykkelen har lønt seg?

##### Hint
Regn ut hvor mye hun sparer per år når hun bare slipper 8 månedskort.

##### Løsning
Per år sparer hun $8 \cdot 700 - 1200 = 4400$ kroner.
$$\frac{6000}{4400} \approx 1{,}36$$
Det tar nå omtrent 1,4 år, altså mer enn 16 måneder. Premisset om hvor mye hun sykler endrer svaret mye.

---
tittel: Areal av trekanter
rekkefølge: 3
---
Når du kjenner to sider og vinkelen mellom dem, kan du finne arealet av trekanten uten å kjenne høyden. Det kalles arealsetningen.

## Regler
- **Areal med grunnlinje og høyde**: $$A = \frac{g \cdot h}{2}$$

  En trekant er halvparten av et rektangel med samme grunnlinje $g$ og høyde $h$. Derfor deler du $g \cdot h$ på 2. Høyden er den loddrette avstanden fra grunnlinjen opp til det motsatte hjørnet. Den står vinkelrett på grunnlinjen.

  Bruk formelen når du kjenner høyden. Kjenner du den ikke, kan du regne den ut med sinus eller bruke arealsetningen.

  Eksempel: En gavl har grunnlinje 7 m og høyde 3,2 m.

  $$A = \frac{7 \cdot 3{,}2}{2} = 11{,}2 \text{ m}^2$$

  Vanlig feil: å bruke en skrå side som høyde.
- **Arealsetningen** (sidene $a$ og $b$ med vinkelen $C$ mellom seg): $$A = \frac{1}{2} \cdot a \cdot b \cdot \sin C$$

  Arealsetningen gir arealet når du kjenner to sider og vinkelen mellom dem. Du trenger ikke å kjenne høyden. Det er nyttig i praksis, fordi høyden ofte er vanskelig å måle. To sider og en vinkel kan du måle direkte, for eksempel på en tomt.

  Eksempel: Et trekantet blomsterbed har to sider på 12 m og 7 m. Vinkelen mellom dem er $40^\circ$.

  $$A = \frac{1}{2} \cdot 12 \cdot 7 \cdot \sin 40^\circ \approx 27{,}0 \text{ m}^2$$

  Vanlig feil: å glemme $\frac{1}{2}$, eller å ha kalkulatoren i radianer.
- **Høyden fra en side og en vinkel**: $$h = b \cdot \sin C$$

  Trekk høyden fra toppen av siden $b$ ned på siden $a$. Da får du en rettvinklet trekant der $b$ er hypotenusen og $h$ er kateten rett overfor vinkelen $C$. Etter definisjonen av sinus er da $\sin C = \frac{h}{b}$. Ganger du med $b$, får du $h = b \cdot \sin C$.

  Eksempel: I blomsterbedet over er $b = 7$ m og $C = 40^\circ$.

  $$h = 7 \cdot \sin 40^\circ \approx 4{,}50 \text{ m}$$

  Med grunnlinje 12 m blir arealet $\frac{12 \cdot 4{,}50}{2} = 27{,}0$ m², det samme som med arealsetningen.

  Vanlig feil: å bruke cosinus. Høyden ligger rett overfor vinkelen, så det er sinus.

## Nøkkelpunkter
- Vinkelen i arealsetningen må ligge mellom de to sidene du bruker.

  Arealsetningen bygger på at høyden regnes ut fra den ene siden og vinkelen ved samme hjørne som den andre siden. Det virker bare når vinkelen ligger der de to sidene møtes. Bruker du en annen vinkel, blir høyden og arealet feil.

  Slik sjekker du: Tegn en skisse. Følg de to sidene du skal bruke til hjørnet der de møtes. Vinkelen i det hjørnet er den du skal bruke.

  Eksempel: En rettvinklet trekant har katetene 8 m og 6 m. Vinkelen mellom dem er $90^\circ$, og $\sin 90^\circ = 1$.

  $$A = \frac{1}{2} \cdot 8 \cdot 6 \cdot \sin 90^\circ = 24 \text{ m}^2$$

  Det er det samme som $\frac{8 \cdot 6}{2}$. Velger du i stedet en av de spisse vinklene, får du feil svar.
- Arealsetningen er formelen $\frac{g \cdot h}{2}$ der høyden er regnet ut med sinus.

  Du trenger ikke å huske arealsetningen som en ny formel. Den er den vanlige arealformelen for trekanter. Bruk den ene siden som grunnlinje, og regn ut høyden med sinus. Setter du $h = b \cdot \sin C$ inn i $\frac{a \cdot h}{2}$, får du arealsetningen.

  Slik gjør du det i to steg:
  - Regn ut høyden: $h = b \cdot \sin C$.
  - Regn ut arealet: $A = \frac{a \cdot h}{2}$.

  Eksempel: En trekant har sidene 10 m og 9 m med vinkelen $50^\circ$ mellom seg. Høyden er $9 \cdot \sin 50^\circ \approx 6{,}89$ m. Arealet er

  $$A = \frac{10 \cdot 6{,}89}{2} \approx 34{,}5 \text{ m}^2$$
- Tomter og takflater som ikke er rektangler kan deles i trekanter. Regn ut hver trekant for seg.

  En tomt med fire skjeve sider har ingen enkel arealformel. Men en diagonal deler den i to trekanter. For hver trekant måler du to sider og vinkelen mellom dem. Så bruker du arealsetningen på hver trekant og legger sammen.

  Eksempel: En diagonal deler en tomt i to trekanter.
  - Trekant 1: sidene 30 m og 25 m med vinkelen $60^\circ$ mellom seg gir $\frac{1}{2} \cdot 30 \cdot 25 \cdot \sin 60^\circ \approx 324{,}8$ m².
  - Trekant 2: sidene 20 m og 35 m med vinkelen $70^\circ$ mellom seg gir $\frac{1}{2} \cdot 20 \cdot 35 \cdot \sin 70^\circ \approx 328{,}9$ m².

  Tomta er til sammen omtrent 654 m².

  Vanlig feil: å bruke samme vinkel i begge trekantene. Hver trekant har sine egne vinkler.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Areal av en tomt
- nivå: vanskelig

#### a)
En trekantet tomt har to sider på 40 m og 55 m. Vinkelen mellom dem er $70^\circ$. Hvor stort er arealet av tomta?

##### Hint
Bruk arealsetningen med $a = 40$, $b = 55$ og $C = 70^\circ$.

##### Løsning
$$A = \frac{1}{2} \cdot 40 \cdot 55 \cdot \sin 70^\circ \approx 1034$$
Tomta er omtrent 1034 m².

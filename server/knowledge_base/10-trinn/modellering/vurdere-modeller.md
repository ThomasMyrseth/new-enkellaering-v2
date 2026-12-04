---
tittel: Vurdere hvor gyldige modellene er
rekkefølge: 2
---
En modell er en forenkling av virkeligheten. Den gjelder ofte bare for noen verdier av $x$, og den kan gi meningsløse svar hvis vi bruker den langt utenfor dataene den bygger på.

## Regler
- **Definisjonsområde** (de $x$-verdiene modellen gjelder for), for eksempel: $$D_f = [0,\ 250]$$
- **Ekstrapolering** (å bruke modellen utenfor dataene, største $x$ i dataene er $x_{\text{maks}}$): $$x > x_{\text{maks}}$$
- **Avvik mellom data og modell**: $$\text{avvik} = \text{målt verdi} - \text{modellverdi}$$

## Nøkkelpunkter
- Spør alltid: Gjelder modellen for alle $x$? Kan verdiene bli negative eller urimelig store?
- Velg definisjonsområdet ut fra situasjonen: antall plasser i et lokale, antall timer, antall år med data.
- En lineær nedgang kan ikke fortsette for alltid. Et antall kan ikke bli negativt.
- Små avvik mellom modell og data er normalt. Store eller systematiske avvik betyr at modellen bør endres.
- Et råd som bygger på en modell, er bare så godt som modellen. Vurder både modellen og bruken av den.

## Eksamensoppgaver
### eksamen-3: Overskudd og definisjonsområde
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 2
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del2.pdf
- side: 7
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_26

#### a)
Elevrådet arrangerer en konsert for å tjene penger til en skoletur. De bruker modellen
$$O(x) = 150x - 18\,000, \qquad 0 \leq x \leq 250$$
der $O(x)$ er overskuddet i kroner når $x$ personer kjøper billett. Hva blir overskuddet hvis 180 personer kommer?

##### Hint
Regn ut $O(180)$.

##### Løsning
$$O(180) = 150 \cdot 180 - 18\,000 = 27\,000 - 18\,000 = 9000$$
Overskuddet blir 9 000 kroner.

#### b)
Det viser seg at lokalet bare har plass til 160 personer, og elevrådet trenger et overskudd på minst 15 000 kroner.

- Lise foreslår å øke billettprisen fra 150 til 210 kroner.
- Jonas foreslår å beholde prisen og heller leie et lokale med plass til 300 personer for 24 000 kroner. Han tror de kan selge 270 billetter.

Vurder forslagene. Lag en ny modell med definisjonsområde for forslaget du velger.

##### Hint
Lag én modell for hvert forslag, og finn hvor mange billetter som må selges for å få 15 000 kroner i overskudd.

##### Løsning
Lise: $O_L(x) = 210x - 18\,000$, $0 \leq x \leq 160$.
$$O_L(160) = 33\,600 - 18\,000 = 15\,600, \qquad 210x - 18\,000 \geq 15\,000 \;\Rightarrow\; x \geq 157{,}1$$
De må selge minst 158 av 160 billetter.

Jonas: $O_J(x) = 150x - 24\,000$, $0 \leq x \leq 300$.
$$O_J(270) = 16\,500, \qquad 150x - 24\,000 \geq 15\,000 \;\Rightarrow\; x \geq 260$$
De må selge minst 260 av 300 billetter.

Begge forslagene gir nok overskudd bare hvis nesten alle billettene blir solgt. Lise sitt forslag har lavere kostnader, så de taper mindre hvis få kommer: de går i null allerede ved 86 solgte billetter, mot 160 hos Jonas. Jeg velger Lise sitt forslag med modellen $O_L(x) = 210x - 18\,000$, $0 \leq x \leq 160$. Et annet valg kan også være riktig, så lenge det begrunnes med utregninger.

### eksamen-4: Gir modellen et gyldig råd?
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 2
- oppgave: 7b
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_25

#### a)
Et skolekorps hadde 64 medlemmer i 2021, 58 i 2022, 53 i 2023 og 46 i 2024. Kari lager modellen
$$M(x) = -6x + 64$$
der $x$ er antall år etter 2021. Hun sier: «Om ti år har korpset ingen medlemmer, så det er ikke vits å kjøpe nye instrumenter.»

Hvor godt passer modellen med dataene?

##### Hint
Regn ut $M(0)$, $M(1)$, $M(2)$ og $M(3)$, og sammenlign med de målte tallene.

##### Løsning
$M(0) = 64$, $M(1) = 58$, $M(2) = 52$ og $M(3) = 46$. Modellen treffer tre av fire år nøyaktig og bommer med ett medlem i 2023. Den passer godt for årene 2021 til 2024.

#### b)
Vurder om rådet til Kari bygger på en gyldig bruk av modellen.

##### Hint
Når blir $M(x) = 0$? Hvor langt utenfor dataene er det?

##### Løsning
$$-6x + 64 = 0 \quad\Rightarrow\quad x = \frac{64}{6} \approx 10{,}7$$
Modellen gir null medlemmer rundt 2032. Det er langt utenfor de fire årene med data, så Kari ekstrapolerer. Nedgangen kan flate ut, for eksempel hvis korpset rekrutterer nye medlemmer. Et antall medlemmer kan heller ikke bli negativt, så modellen kan ikke gjelde for alle $x$. Rådet bygger derfor ikke på en gyldig bruk av modellen.

## Øvingsoppgaver
### oving-3: Velg definisjonsområde
- nivå: middels

#### a)
Et basseng med 45 000 liter vann tømmes med 1 500 liter per minutt. Lag en modell for vannmengden $V(t)$ etter $t$ minutter, og bestem et passende definisjonsområde.

##### Hint
Når er bassenget tomt?

##### Løsning
$$V(t) = 45\,000 - 1500t$$
$$45\,000 - 1500t = 0 \quad\Rightarrow\quad t = 30$$
Definisjonsområdet er $0 \leq t \leq 30$. Etter 30 minutter er bassenget tomt, og modellen ville gitt negative verdier.

### oving-4: Følgere på nett
- nivå: vanskelig

#### a)
En ny konto på sosiale medier hadde 200 følgere i uke 0, 260 i uke 1, 338 i uke 2 og 439 i uke 3. Vis at en eksponentiell modell passer, og lag modellen.

##### Hint
Regn ut forholdet mellom antall følgere i to uker som kommer etter hverandre.

##### Løsning
$$\frac{260}{200} = 1{,}3, \qquad \frac{338}{260} = 1{,}3, \qquad \frac{439}{338} \approx 1{,}3$$
Antallet ganges med omtrent 1,3 hver uke, så en eksponentiell modell passer:
$$F(x) = 200 \cdot 1{,}3^x$$

#### b)
Hva sier modellen om antall følgere etter 20 uker? Vurder om modellen er gyldig så langt fram.

##### Hint
Regn ut $F(20)$, og tenk på hvor mange som kan være interessert i kontoen.

##### Løsning
$$F(20) = 200 \cdot 1{,}3^{20} \approx 38\,000$$
Modellen bygger på bare fire uker med data. Vekst på 30 % hver uke kan ikke fortsette lenge, fordi antallet mulige følgere er begrenset og interessen ofte avtar. Modellen er neppe gyldig så langt fram, og svaret bør bare brukes som et grovt anslag.

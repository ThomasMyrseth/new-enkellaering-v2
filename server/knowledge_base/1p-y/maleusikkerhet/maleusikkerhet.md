---
tittel: Måleusikkerhet
rekkefølge: 1
---
Et måleresultat oppgis som en verdi pluss eller minus usikkerheten. Usikkerheten kan oppgis absolutt, i samme enhet som målingen, eller relativt, i prosent.

## Regler
- **Måleresultat med absolutt usikkerhet**: $$x \pm \Delta x$$

  Ingen måling er helt nøyaktig. Derfor oppgir du både den målte verdien $x$ og usikkerheten $\Delta x$. Symbolet $\Delta x$ leses «delta x». Det er den absolutte usikkerheten, og den har samme enhet som målingen. Den virkelige verdien ligger mellom $x - \Delta x$ og $x + \Delta x$.

  Eksempel: En planke er målt med tommestokk til $1845 \pm 1$ mm. Den virkelige lengden ligger mellom 1844 mm og 1846 mm.

  Vanlig feil: å oppgi usikkerheten i en annen enhet enn målingen, for eksempel $1{,}845 \pm 1$ når målingen er i meter og usikkerheten i mm.
- **Relativ usikkerhet**: $$\frac{\Delta x}{x} \cdot 100\,\%$$

  Den relative usikkerheten sier hvor stor usikkerheten er i forhold til selve målingen. Du deler den absolutte usikkerheten på den målte verdien og ganger med 100 %. Svaret er i prosent og har ingen annen enhet.

  En usikkerhet på 2 mm er mye på en skrue, men lite på en vegg. Den relative usikkerheten viser forskjellen.

  Eksempel: Et rør er målt til $400 \pm 2$ mm.

  $$\frac{2}{400} \cdot 100\,\% = 0{,}5\,\%$$

  Vanlig feil: å dele målingen på usikkerheten, $\frac{400}{2}$. Usikkerheten skal stå i telleren.
- **Sum og differanse** (absolutte usikkerheter legges sammen): $$\Delta(a + b) = \Delta a + \Delta b$$

  Legger du sammen to usikre mål, kan begge feilene gå samme vei. I verste fall er begge målene for store, eller begge for små. Derfor legger du sammen de absolutte usikkerhetene.

  Det gjelder også når du trekker fra. Differansen blir størst når det første målet er størst og det andre minst.

  Eksempel: En list på $1200 \pm 2$ mm og en list på $800 \pm 1$ mm legges etter hverandre. Til sammen blir det $2000 \pm 3$ mm.

  Kapper du $800 \pm 1$ mm av $1200 \pm 2$ mm, blir resten $400 \pm 3$ mm. Sjekk: største rest er $1202 - 799 = 403$ mm, og minste er $1198 - 801 = 397$ mm.

  Vanlig feil: å trekke fra usikkerhetene når du trekker fra målene.
- **Produkt** (største og minste verdi): $$\text{minst} = (a - \Delta a)(b - \Delta b) \qquad \text{størst} = (a + \Delta a)(b + \Delta b)$$

  Når du ganger to usikre mål, for eksempel for å finne et areal, er det enklest å regne ut ytterpunktene. Produktet blir minst når begge målene er så små som mulig. Det blir størst når begge er så store som mulig.

  Eksempel: Et gulv er målt til $4{,}20 \pm 0{,}01$ m og $3{,}10 \pm 0{,}01$ m. Det målte arealet er $4{,}20 \cdot 3{,}10 = 13{,}02$ m².

  $$\text{minst} = 4{,}19 \cdot 3{,}09 \approx 12{,}95 \qquad \text{størst} = 4{,}21 \cdot 3{,}11 \approx 13{,}09$$

  Arealet ligger mellom omtrent 12,95 m² og 13,09 m², altså omtrent $13{,}02 \pm 0{,}07$ m².

  Vanlig feil: å gange de absolutte usikkerhetene, $0{,}01 \cdot 0{,}01$. Det gir en altfor liten usikkerhet.

## Nøkkelpunkter
- Usikkerheten avhenger av måleverktøyet: en tommestokk gir omtrent $\pm 1$ mm, et skyvelære omtrent $\pm 0{,}05$ mm.

  Et måleverktøy kan ikke måle mer nøyaktig enn den fineste inndelingen sin. En tommestokk har millimeterstreker, så du kan lese av til nærmeste millimeter. Et skyvelære har en finere skala og kan lese av til omtrent 0,05 mm. Velg verktøy etter hvor nøyaktig målet må være.

  Eksempel: Du skal måle diameteren på en bolt som er omtrent 8 mm.
  - Med tommestokk blir den relative usikkerheten $\frac{1}{8} \cdot 100\,\% = 12{,}5\,\%$.
  - Med skyvelære blir den $\frac{0{,}05}{8} \cdot 100\,\% \approx 0{,}6\,\%$.

  For en bolt holder ikke tommestokken. For en vegg i et hus holder den godt.
- Relativ usikkerhet gjør det mulig å sammenligne målinger av ulik størrelse.

  Den absolutte usikkerheten alene sier lite om hvor god en måling er. 1 mm er mye på en liten del og lite på en stor. Den relative usikkerheten setter usikkerheten i forhold til målingen. Den laveste prosenten er den mest nøyaktige målingen.

  Eksempel: Måling A er $2000 \pm 2$ mm, og måling B er $20 \pm 1$ mm.

  $$\text{A: } \frac{2}{2000} \cdot 100\,\% = 0{,}1\,\% \qquad \text{B: } \frac{1}{20} \cdot 100\,\% = 5\,\%$$

  A har størst absolutt usikkerhet, men er likevel den mest nøyaktige målingen.
- Når du regner med usikre mål, blir resultatet også usikkert. Regn ut største og minste mulige verdi.

  Et svar regnet ut fra usikre mål kan ikke være mer sikkert enn målene. Den tryggeste metoden er å regne ut svaret tre ganger: med de målte verdiene, med de minste verdiene og med de største verdiene. Da ser du hvor stort spennet er.

  Eksempel: En bordplate er målt til $150 \pm 0{,}5$ cm og $90 \pm 0{,}5$ cm.
  - Målt areal: $150 \cdot 90 = 13\,500$ cm².
  - Minste areal: $149{,}5 \cdot 89{,}5 \approx 13\,380$ cm².
  - Største areal: $150{,}5 \cdot 90{,}5 \approx 13\,620$ cm².

  Arealet er omtrent $13\,500 \pm 120$ cm².
- Ikke oppgi flere desimaler i svaret enn målingene gir grunnlag for.

  Kalkulatoren viser mange sifre, men de er ikke alle til å stole på. Hvis usikkerheten er i andre desimal, betyr tredje desimal ingenting. Rund av slik at det siste sifferet står omtrent der usikkerheten ligger.

  Eksempel: Et rom er målt til $2{,}35 \pm 0{,}01$ m og $1{,}78 \pm 0{,}01$ m. Kalkulatoren gir arealet $4{,}183$ m². Største og minste areal er omtrent $4{,}22$ og $4{,}14$ m², så usikkerheten er omtrent $0{,}04$ m². Svar derfor $4{,}18$ m².

  Vanlig feil: å skrive alle sifrene fra kalkulatoren. Det gir inntrykk av en nøyaktighet som ikke finnes.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Største og minste lengde
- nivå: lett
- regel: maleresultat-med-absolutt-usikkerhet, relativ-usikkerhet

#### a)
En stang er målt til $250 \pm 0{,}5$ mm. Hva er største og minste mulige lengde, og hva er den relative usikkerheten?

##### Hint
Legg til og trekk fra usikkerheten. Del usikkerheten på målingen.

##### Løsning
Største lengde er $250{,}5$ mm, og minste lengde er $249{,}5$ mm.
$$\frac{0{,}5}{250} \cdot 100\,\% = 0{,}2\,\%$$

##### Svar
[største (mm)] tall: 250,5
[minste (mm)] tall: 249,5
[relativ usikkerhet (%)] tall: 0,2

### oving-2: Usikkerhet i et areal
- nivå: middels
- regel: produkt

#### a)
En rektangulær plate er målt til $120 \pm 1$ mm og $80 \pm 1$ mm. Regn ut det målte arealet og største og minste mulige areal.

##### Hint
Gang de målte verdiene. Gang så de største verdiene og de minste verdiene.

##### Løsning
$$120 \cdot 80 = 9600 \text{ mm}^2$$
$$\text{størst: } 121 \cdot 81 = 9801 \text{ mm}^2 \qquad \text{minst: } 119 \cdot 79 = 9401 \text{ mm}^2$$
Arealet er omtrent $9600 \pm 200$ mm², altså en usikkerhet på omtrent 2 %.

##### Svar
[målt areal (mm²)] tall: 9600
[største (mm²)] tall: 9801
[minste (mm²)] tall: 9401

## Flervalg
### flervalg-1
- regel: maleresultat-med-absolutt-usikkerhet

En bjelke er målt til $2450 \pm 2$ mm. Mellom hvilke verdier ligger den virkelige lengden?

- [x] Mellom 2448 mm og 2452 mm
  Riktig. $2450 - 2 = 2448$ og $2450 + 2 = 2452$.
- [ ] Mellom 2449 mm og 2451 mm
  Du har delt usikkerheten på to. $\pm 2$ betyr at lengden kan være 2 mm mindre og 2 mm større.
- [ ] Mellom 2450 mm og 2452 mm
  Du har bare lagt til usikkerheten. Lengden kan også være 2 mm mindre enn den målte verdien.
- [ ] Mellom 2430 mm og 2470 mm
  Du har lest usikkerheten som 2 cm. Usikkerheten har samme enhet som målingen, altså 2 mm.

### flervalg-2
- regel: relativ-usikkerhet

Et rør er målt til $500 \pm 2$ mm. Hva er den relative usikkerheten?

- [x] 0,4 %
  Riktig. $\frac{2}{500} \cdot 100\,\% = 0{,}4\,\%$.
- [ ] 250 %
  Du har delt målingen på usikkerheten. Usikkerheten skal stå i telleren: $\frac{2}{500}$.
- [ ] 0,004 %
  Du har glemt å gange med 100 %. $\frac{2}{500} = 0{,}004$, som er 0,4 %.
- [ ] 2 %
  Det er den absolutte usikkerheten, 2 mm. Den relative får du ved å dele på målingen.

### flervalg-3
- regel: relativ-usikkerhet

En skrue er målt til $20 \pm 0{,}1$ mm, og en vegg til $4000 \pm 5$ mm. Hvilken måling er mest nøyaktig sett i forhold til størrelsen?

- [x] Veggen, med 0,125 % relativ usikkerhet
  Riktig. Skruen: $\frac{0{,}1}{20} \cdot 100\,\% = 0{,}5\,\%$. Veggen: $\frac{5}{4000} \cdot 100\,\% = 0{,}125\,\%$. Veggen har minst relativ usikkerhet.
- [ ] Skruen, fordi 0,1 mm er mindre enn 5 mm
  Du har sammenlignet de absolutte usikkerhetene. Målingene er svært ulike store, så sammenlign de relative usikkerhetene.
- [ ] Skruen, med 0,5 % relativ usikkerhet
  Skruen har 0,5 %, men veggen har bare 0,125 %. Lavest relativ usikkerhet betyr mest nøyaktig.
- [ ] Begge er like nøyaktige
  De relative usikkerhetene er 0,5 % og 0,125 %. De er ikke like.

### flervalg-4
- regel: sum-og-differanse

En list på $1500 \pm 2$ mm og en list på $900 \pm 1$ mm legges etter hverandre. Hva blir den samlede lengden?

- [x] $2400 \pm 3$ mm
  Riktig. Målene legges sammen, og de absolutte usikkerhetene legges sammen: $2 + 1 = 3$ mm.
- [ ] $2400 \pm 1$ mm
  Du har trukket fra usikkerhetene. I verste fall går begge feilene samme vei, så du legger dem sammen.
- [ ] $2400 \pm 2$ mm
  Du har tatt med bare den største usikkerheten. Begge listene kan være for lange samtidig, så legg sammen $2 + 1$.
- [ ] $2400 \pm 1{,}5$ mm
  Du har tatt gjennomsnittet av usikkerhetene. De absolutte usikkerhetene legges sammen.

### flervalg-5
- regel: sum-og-differanse

Du kapper $700 \pm 1$ mm av en planke på $2000 \pm 2$ mm. Hvor lang er resten?

- [x] $1300 \pm 3$ mm
  Riktig. $2000 - 700 = 1300$, og usikkerhetene legges sammen også ved differanse. Største rest er $2002 - 699 = 1303$, og minste er $1998 - 701 = 1297$.
- [ ] $1300 \pm 1$ mm
  Du har trukket fra usikkerhetene fordi du trekker fra målene. Usikkerhetene legges alltid sammen.
- [ ] $2700 \pm 3$ mm
  Du har lagt sammen målene. Du kapper av, så resten er $2000 - 700$.
- [ ] $1300 \pm 2$ mm
  Du har tatt med bare usikkerheten til planken. Også kappet har usikkerhet, så det blir $2 + 1 = 3$ mm.

### flervalg-6
- regel: produkt

En plate er målt til $2{,}00 \pm 0{,}01$ m og $1{,}50 \pm 0{,}01$ m. Hva er det største mulige arealet?

- [x] 3,04 m²
  Riktig. Største areal får du når begge målene er størst: $2{,}01 \cdot 1{,}51 \approx 3{,}04$ m².
- [ ] 3,0001 m²
  Du har ganget usikkerhetene, $0{,}01 \cdot 0{,}01$, og lagt til arealet. Det gir en altfor liten usikkerhet. Gang de største målene: $2{,}01 \cdot 1{,}51$.
- [ ] 3,02 m²
  Du har lagt usikkerhetene til arealet, $3 + 0{,}01 + 0{,}01$. Hvert mål ganges med det andre, så usikkerheten i arealet blir større. Regn ut $2{,}01 \cdot 1{,}51$.
- [ ] 2,97 m²
  Det er det minste mulige arealet, $1{,}99 \cdot 1{,}49$. Det største får du når begge målene er størst.

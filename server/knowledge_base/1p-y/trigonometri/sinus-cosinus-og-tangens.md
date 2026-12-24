---
tittel: Sinus, cosinus og tangens
rekkefølge: 1
---
I en rettvinklet trekant er forholdet mellom to sider bestemt av vinkelen. Disse forholdene heter sinus, cosinus og tangens.

## Regler
- **Sinus** (vinkel $v$ i en rettvinklet trekant): $$\sin v = \frac{\text{motstående katet}}{\text{hypotenus}}$$

  Alle rettvinklede trekanter med samme vinkel $v$ har samme form. De er bare forstørrelser av hverandre. Derfor er forholdet mellom to sider alltid det samme for en gitt vinkel. Sinus er forholdet mellom kateten rett overfor vinkelen og hypotenusen. Kalkulatoren kjenner dette forholdet for alle vinkler.

  Ganger du med hypotenusen på begge sider, får du $\text{motstående katet} = \text{hypotenus} \cdot \sin v$. Slik finner du en side.

  Eksempel: En stige på 6 m står mot en vegg og danner $70^\circ$ med bakken. Høyden opp til toppen av stigen er motstående katet.

  $$\text{høyde} = 6 \cdot \sin 70^\circ \approx 5{,}64 \text{ m}$$

  Vanlig feil: at kalkulatoren står i radianer. Da blir svaret feil. Sjekk at den står i grader (DEG).
- **Cosinus**: $$\cos v = \frac{\text{hosliggende katet}}{\text{hypotenus}}$$

  Cosinus er forholdet mellom kateten som ligger inntil vinkelen og hypotenusen. Bruk cosinus når du kjenner eller skal finne den hosliggende kateten, og hypotenusen er med i regnestykket. Som for sinus er $\text{hosliggende katet} = \text{hypotenus} \cdot \cos v$.

  Eksempel: Stigen på 6 m med vinkel $70^\circ$ mot bakken. Hvor langt fra veggen står foten?

  $$\text{avstand} = 6 \cdot \cos 70^\circ \approx 2{,}05 \text{ m}$$

  Sjekk med Pytagoras: $5{,}64^2 + 2{,}05^2 \approx 36 = 6^2$. Det stemmer.

  Vanlig feil: å bruke sinus når siden ligger inntil vinkelen. Se på skissen hvilken katet du skal finne.
- **Tangens**: $$\tan v = \frac{\text{motstående katet}}{\text{hosliggende katet}}$$

  Tangens er forholdet mellom de to katetene. Hypotenusen er ikke med. Bruk tangens når du kjenner den ene kateten og skal finne den andre. Det er vanlig når du måler en avstand langs bakken og en vinkel opp mot toppen av noe.

  Eksempel: Du står 20 m fra et tårn. Vinkelen opp til toppen er $32^\circ$. Høyden er motstående katet, og avstanden er hosliggende katet.

  $$\text{høyde} = 20 \cdot \tan 32^\circ \approx 12{,}5 \text{ m}$$

  Toppen er omtrent 12,5 m over øyehøyden din.

  Vanlig feil: å bruke tangens når en av sidene er hypotenusen. Da skal du bruke sinus eller cosinus.
- **Grafisk tolkning** (hypotenus lik 1): $$\text{punktet på enhetssirkelen er } (\cos v, \sin v)$$

  Tenk deg en rettvinklet trekant der hypotenusen er 1. Da er $\sin v = \frac{\text{motstående}}{1}$, altså høyden. Og $\cos v$ er lengden langs bakken. Legger du vinkelen i origo, ligger toppen av hypotenusen på en sirkel med radius 1. Denne sirkelen kalles enhetssirkelen. Punktet har koordinatene $(\cos v, \sin v)$.

  Eksempel: For $v = 35^\circ$ er $\cos 35^\circ \approx 0{,}819$ og $\sin 35^\circ \approx 0{,}574$. Punktet er omtrent $(0{,}819; 0{,}574)$.

  Er hypotenusen 4 i stedet for 1, blir alle sidene 4 ganger så lange. Høyden blir da $4 \cdot 0{,}574 \approx 2{,}29$.

## Nøkkelpunkter
- Motstående katet ligger rett overfor vinkelen, og hosliggende katet er den kateten som danner vinkelen sammen med hypotenusen.

  Hvilken katet som er motstående og hosliggende, avhenger av hvilken vinkel du ser fra. Hypotenusen er alltid den samme, den lengste siden rett overfor den rette vinkelen.

  Slik finner du sidene:
  - Marker vinkelen $v$ du skal bruke.
  - Finn hypotenusen rett overfor den rette vinkelen.
  - Den andre siden som går ut fra $v$, er hosliggende katet.
  - Siden som ikke berører $v$, er motstående katet.

  Eksempel: En trekant har katetene 3 og 4 og hypotenusen 5. Vinkelen $v$ ligger mellom siden 4 og hypotenusen. Da er 4 hosliggende og 3 motstående, så $\sin v = \frac{3}{5} = 0{,}6$ og $\cos v = \frac{4}{5} = 0{,}8$. For den andre spisse vinkelen bytter katetene roller.
- Når hypotenusen er 1, er $\cos v$ lengden langs bakken og $\sin v$ høyden. Det er den grafiske tolkningen.

  Med hypotenus 1 blir brøkene i definisjonene delt på 1. Da er sinus og cosinus selve sidelengdene. Det gir et bilde av hva tallene betyr. Øker vinkelen, blir trekanten høyere og smalere. Da øker $\sin v$, og $\cos v$ minker. Ved $45^\circ$ er de like store, omtrent 0,707.

  Er hypotenusen $c$ i stedet for 1, blir alle sidene $c$ ganger så lange: høyden er $c \cdot \sin v$, og lengden langs bakken er $c \cdot \cos v$.

  Eksempel: En rampe er 3 m lang og har vinkelen $10^\circ$ med bakken.

  $$\text{høyde} = 3 \cdot \sin 10^\circ \approx 0{,}52 \text{ m} \qquad \text{lengde langs bakken} = 3 \cdot \cos 10^\circ \approx 2{,}95 \text{ m}$$
- Sinus og cosinus ligger alltid mellom 0 og 1 for vinkler i en rettvinklet trekant. Tangens kan bli større enn 1.

  En katet er alltid kortere enn hypotenusen. Brøken katet delt på hypotenus blir derfor alltid mindre enn 1. Tangens sammenligner de to katetene med hverandre. Er vinkelen over $45^\circ$, er motstående katet lengst, og da blir tangens større enn 1.

  Eksempel: $\tan 45^\circ = 1$, mens $\tan 60^\circ \approx 1{,}73$. Til sammenligning er $\sin 60^\circ \approx 0{,}87$.

  Bruk dette som kontroll. Får du $\sin v = 1{,}2$ eller $\cos v = 1{,}5$, har du delt feil vei, for eksempel hypotenusen på kateten.
- I elektro beskriver sinuskurven vekselspenning, og cosinus til fasevinkelen er effektfaktoren.

  Spenningen i en vanlig stikkontakt er vekselspenning. Den går opp og ned i en jevn bølge 50 ganger i sekundet. Bølgen har samme form som grafen til sinus.

  I en vekselstrømskrets kan effekten tegnes som en rettvinklet trekant, effekttrekanten. Hypotenusen er den tilsynelatende effekten $S$ i kVA. Den hosliggende kateten er den aktive effekten $P$ i kW, som gjør nyttig arbeid. Den motstående kateten er den reaktive effekten $Q$ i kVAr. Vinkelen $\varphi$ mellom $S$ og $P$ er fasevinkelen. Effektfaktoren er $\cos \varphi = \frac{P}{S}$.

  Eksempel: En motor har $S = 10$ kVA og effektfaktor $\cos \varphi = 0{,}85$.

  $$P = 10 \cdot 0{,}85 = 8{,}5 \text{ kW}$$

  Vanlig feil: å bruke sinus for å finne $P$. $P$ ligger inntil fasevinkelen, så du bruker cosinus.
- Se figuren [Rettvinklet trekant](kb:1p-y/trigonometri/figur/rettvinklet-trekant) og se hvordan sidene endres med vinkelen.

  Figuren viser en rettvinklet trekant der hypotenusen alltid er 1, med vinkelen $v$ nede til venstre. Den loddrette kateten er $\sin v$, og den vannrette er $\cos v$. Med glideren endrer du vinkelen fra $5^\circ$ til $85^\circ$. En tabell under viser verdiene av sinus, cosinus og tangens.

  Slik kan du bruke den:
  - Sett $v = 30^\circ$. Sjekk at $\sin v = 0{,}500$, altså at høyden er halve hypotenusen.
  - Sett $v = 45^\circ$. Da er $\sin v$ og $\cos v$ like, og $\tan v = 1$.
  - Dra mot $85^\circ$. Høyden nærmer seg 1, bakken nærmer seg 0, og tangens blir svært stor, omtrent 11,4.

  Sammenlign med kalkulatoren, så ser du at den gir de samme tallene.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Finn en katet
- nivå: lett
- regel: sinus

#### a)
I en rettvinklet trekant er hypotenusen 10 cm og en av vinklene $30^\circ$. Hvor lang er kateten som ligger rett overfor vinkelen?

##### Hint
Motstående katet og hypotenus gir sinus.

##### Løsning
$$\text{motstående} = 10 \cdot \sin 30^\circ = 10 \cdot 0{,}5 = 5$$
Kateten er 5 cm.

##### Svar
tall: 5

### oving-2: Effekttrekanten
- nivå: vanskelig
- regel: cosinus, sinus

#### a)
I en vekselstrømskrets er den tilsynelatende effekten $S = 5$ kVA og fasevinkelen $36{,}9^\circ$. Den aktive effekten $P$ og den reaktive effekten $Q$ er katetene i en rettvinklet trekant der $S$ er hypotenusen og fasevinkelen ligger mellom $S$ og $P$. Finn $P$ og $Q$.

##### Hint
$P$ er hosliggende katet til fasevinkelen, og $Q$ er motstående katet.

##### Løsning
$$P = 5 \cdot \cos 36{,}9^\circ \approx 4{,}0 \text{ kW}$$
$$Q = 5 \cdot \sin 36{,}9^\circ \approx 3{,}0 \text{ kVAr}$$
Effektfaktoren er $\cos 36{,}9^\circ \approx 0{,}80$.

##### Svar
[P (kW)] tall: 4,0 ± 0,05
[Q (kVAr)] tall: 3,0 ± 0,05

## Flervalg
### flervalg-1
- regel: sinus

En stige på 5 m står mot en vegg og danner $60^\circ$ med bakken. Hvor høyt opp på veggen når stigen, omtrent?

- [x] 4,33 m
  Riktig. Høyden er motstående katet, og stigen er hypotenusen: $5 \cdot \sin 60^\circ \approx 4{,}33$ m.
- [ ] 2,5 m
  Du har brukt cosinus. Det gir avstanden fra veggen langs bakken. Høyden ligger rett overfor vinkelen, så du bruker sinus.
- [ ] −1,52 m
  Kalkulatoren står i radianer. Sett den i grader (DEG), så får du $5 \cdot \sin 60^\circ \approx 4{,}33$ m.
- [ ] 8,66 m
  Du har brukt tangens. Stigen er hypotenusen, så du bruker sinus. Høyden kan ikke være lengre enn stigen.

### flervalg-2
- regel: cosinus

En takspærre er 6 m lang og har takvinkel $25^\circ$. Hvor lang er sperren målt vannrett, omtrent?

- [x] 5,44 m
  Riktig. Den vannrette lengden er hosliggende katet: $6 \cdot \cos 25^\circ \approx 5{,}44$ m.
- [ ] 2,54 m
  Du har brukt sinus. Det gir høyden. Den vannrette lengden ligger inntil vinkelen, så du bruker cosinus.
- [ ] 2,80 m
  Du har brukt tangens. Sperren er hypotenusen, så du bruker cosinus for den hosliggende kateten.
- [ ] 6,62 m
  Du har delt på $\cos 25^\circ$. Den hosliggende kateten er $6 \cdot \cos 25^\circ$, og den må være kortere enn sperren.

### flervalg-3
- regel: tangens

Du står 15 m fra et tre. Vinkelen opp til toppen er $40^\circ$. Hvor høyt over øyehøyden din er toppen, omtrent?

- [x] 12,6 m
  Riktig. Høyden er motstående katet og avstanden hosliggende: $15 \cdot \tan 40^\circ \approx 12{,}6$ m.
- [ ] 9,6 m
  Du har brukt sinus. Du kjenner ingen hypotenus her, bare de to katetene. Da bruker du tangens.
- [ ] 11,5 m
  Du har brukt cosinus. Avstanden langs bakken er en katet, ikke hypotenusen. Bruk tangens.
- [ ] 17,9 m
  Du har delt på $\tan 40^\circ$. Høyden er $15 \cdot \tan 40^\circ$.

### flervalg-4
- regel: sinus

I en rettvinklet trekant er kateten overfor vinkelen $v$ 3 cm, den andre kateten 4 cm og hypotenusen 5 cm. Hva er $\sin v$?

- [x] 0,6
  Riktig. $\sin v = \frac{\text{motstående}}{\text{hypotenus}} = \frac{3}{5} = 0{,}6$.
- [ ] 0,8
  Det er $\cos v = \frac{4}{5}$. Sinus bruker kateten rett overfor vinkelen.
- [ ] 0,75
  Det er $\tan v = \frac{3}{4}$. Sinus bruker hypotenusen i nevneren.
- [ ] 1,67
  Du har snudd brøken. Sinus er motstående delt på hypotenus, og den er aldri større enn 1.

### flervalg-5
- regel: grafisk-tolkning

Hvilket punkt på enhetssirkelen hører til vinkelen $v = 50^\circ$? Verdiene er avrundet.

- [x] $(0{,}643;\ 0{,}766)$
  Riktig. Punktet er $(\cos 50^\circ, \sin 50^\circ) \approx (0{,}643;\ 0{,}766)$.
- [ ] $(0{,}766;\ 0{,}643)$
  Du har byttet om koordinatene. Førstekoordinaten er $\cos v$, lengden langs bakken. Andrekoordinaten er $\sin v$, høyden.
- [ ] $(0{,}643;\ 1{,}192)$
  Andrekoordinaten er $\tan 50^\circ$. Punktet ligger på en sirkel med radius 1, så høyden er $\sin 50^\circ$.
- [ ] $(0{,}965;\ -0{,}262)$
  Kalkulatoren står i radianer. Sett den i grader (DEG). For en vinkel mellom $0^\circ$ og $90^\circ$ er begge koordinatene positive.

### flervalg-6
- regel: grafisk-tolkning

For $v = 30^\circ$ er $\sin v = 0{,}5$. Hvor høy er en rettvinklet trekant med vinkel $30^\circ$ og hypotenus 3 i stedet for 1?

- [x] 1,5
  Riktig. Med hypotenus 1 er høyden $\sin 30^\circ = 0{,}5$. Med hypotenus 3 blir alle sidene 3 ganger så lange: $3 \cdot 0{,}5 = 1{,}5$.
- [ ] 0,5
  Det er høyden når hypotenusen er 1. Gang med 3 når hypotenusen er 3.
- [ ] 2,6
  Du har brukt cosinus. $3 \cdot \cos 30^\circ \approx 2{,}6$ er lengden langs bakken, ikke høyden.
- [ ] 6
  Du har delt 3 på $\sin 30^\circ$. Høyden er $3 \cdot \sin 30^\circ$.

### flervalg-7
- regel: cosinus

I en vekselstrømskrets er den tilsynelatende effekten $S = 10$ kVA og fasevinkelen $30^\circ$. Den aktive effekten $P$ ligger inntil fasevinkelen, og $S$ er hypotenusen. Hva er $P$, omtrent?

- [x] 8,66 kW
  Riktig. $P = S \cdot \cos 30^\circ = 10 \cdot \cos 30^\circ \approx 8{,}66$ kW.
- [ ] 5 kW
  Du har brukt sinus. Det gir den reaktive effekten $Q$. $P$ ligger inntil fasevinkelen, så du bruker cosinus.
- [ ] 5,77 kW
  Du har brukt tangens. $S$ er hypotenusen, så du bruker cosinus.
- [ ] 11,55 kW
  Du har delt på $\cos 30^\circ$. $P$ er en katet, så den må være mindre enn $S$.

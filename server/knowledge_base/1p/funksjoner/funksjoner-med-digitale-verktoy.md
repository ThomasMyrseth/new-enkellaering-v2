---
tittel: Funksjoner med digitale verktøy
rekkefølge: 3
---
På del 2 bruker du graftegner eller CAS til å finne egenskaper ved funksjoner. Det viktigste er å velge riktig kommando, lese av svaret og tolke det i situasjonen.

## Regler
- **Gjennomsnittlig vekstfart** fra $x_1$ til $x_2$ (stigningstallet til linja gjennom punktene): $$\frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

  Gjennomsnittlig vekstfart er hvor mye funksjonsverdien endrer seg per enhet i $x$, i gjennomsnitt over et intervall. Det er stigningstallet til den rette linjen gjennom de to punktene på grafen. Grafen kan gå opp og ned underveis, men vekstfarten ser bare på start og slutt.

  Eksempel: Temperaturen er 4 °C klokka 06 og 13 °C klokka 12.

  $$\frac{f(12) - f(6)}{12 - 6} = \frac{13 - 4}{6} = 1{,}5$$

  Temperaturen steg i gjennomsnitt med 1,5 grader per time.

  I GeoGebra kan du regne ut $f(x_1)$ og $f(x_2)$ i CAS og sette dem inn i formelen.

  Vanlig feil: å dele på $x_2$ i stedet for på differansen $x_2 - x_1$.
- **Toppunkt og bunnpunkt** (GeoGebra): $$\text{Ekstremalpunkt}(f, \text{start}, \text{slutt})$$

  Et toppunkt er der grafen snur fra å stige til å synke. Et bunnpunkt er der den snur fra å synke til å stige. I GeoGebra finner du dem med Ekstremalpunkt. Du skriver navnet på funksjonen og et intervall med start og slutt for $x$. GeoGebra gir punktet, og $y$-verdien er den største eller minste verdien der.

  Eksempel: En bedrift har overskuddet $O(x) = -2x^2 + 80x - 300$ tusen kroner når den lager $x$ enheter, med $0 \leq x \leq 40$. Kommandoen

  $$\text{Ekstremalpunkt}(O, 0, 40)$$

  gir punktet $(20, 500)$. Produksjon av 20 enheter gir størst overskudd, 500 000 kroner.

  Har grafen både et toppunkt og et bunnpunkt, kan du bruke kommandoen med et intervall rundt hvert av dem.

  Vanlig feil: å velge et intervall som ikke inneholder punktet. Bruk definisjonsområdet, eller et intervall du ser på grafen.
- **Når er $f(x)$ lik en verdi $c$** (GeoGebra): $$\text{Skjæring}(f, y = c)$$

  Spørsmålet «når er $f(x)$ lik $c$?» betyr at du skal løse likningen $f(x) = c$. Grafisk tegner du den vannrette linjen $y = c$ og finner hvor den skjærer grafen. $x$-koordinaten til skjæringspunktet er svaret. Det kan være flere skjæringspunkter, og da er det flere svar.

  Eksempel: En ball har høyden $h(x) = -5x^2 + 20x$ meter etter $x$ sekunder. Når er ballen 15 meter over bakken? Kommandoen

  $$\text{Skjæring}(h, y = 15)$$

  gir $(1, 15)$ og $(3, 15)$. Ballen er 15 meter over bakken etter 1 sekund på vei opp og etter 3 sekunder på vei ned.

  Du kan også løse likningen $h(x) = 15$ i CAS.

  Vanlig feil: å oppgi bare ett av skjæringspunktene. Se på hele grafen i definisjonsområdet.
- **Nullpunkter** (GeoGebra): $$\text{Nullpunkt}(f, \text{start}, \text{slutt})$$

  Et nullpunkt er en $x$-verdi der $f(x) = 0$. På grafen er det der grafen krysser eller berører $x$-aksen. I praksis betyr det ofte at noe er tomt, at et overskudd skifter til underskudd, eller at en ball treffer bakken.

  Med start og slutt gir kommandoen ett nullpunkt i intervallet. Har grafen flere nullpunkter, bruker du kommandoen én gang for hvert, med et intervall rundt hvert nullpunkt.

  Eksempel: For ballen $h(x) = -5x^2 + 20x$ gir

  $$\text{Nullpunkt}(h, 2, 5)$$

  punktet $(4, 0)$. Ballen lander etter 4 sekunder. Kontroll: $h(4) = -80 + 80 = 0$.

  Vanlig feil: å velge et intervall med to nullpunkter og tro at du har fått alle. Se på grafen først.

## Nøkkelpunkter
- Tegn grafen bare i definisjonsområdet, med navn og enheter på aksene.

  Definisjonsområdet er de $x$-verdiene modellen gjelder for. Tegner du grafen utenfor, viser den verdier som ikke har noen mening, og leseren kan bli lurt. Navn og enheter på aksene forteller hva grafen viser.

  Slik gjør du det i GeoGebra: Begrens funksjonen til definisjonsområdet når du skriver den inn, og tilpass visningen. Gi aksene navn, for eksempel «timer etter midnatt» og «temperatur (°C)». Velg en skala som viser hele grafen.

  Eksempel: En modell for temperaturen gjennom ett døgn gjelder for $0 \leq x \leq 24$. Grafen skal starte ved $x = 0$ og stoppe ved $x = 24$.

  Vanlig feil: å tegne grafen langt utenfor definisjonsområdet, for eksempel til $x = 50$ for en modell som gjelder ett døgn.
- Høyeste og laveste verdi: sjekk både toppunkter, bunnpunkter og endepunktene i definisjonsområdet. Endepunktene kan gi den største eller minste verdien.

  Et toppunkt er den største verdien i nærheten av punktet, men ikke alltid den største verdien i hele definisjonsområdet. Grafen kan stige eller synke helt ut til kanten. Da kan et endepunkt gi den største eller minste verdien.

  Slik gjør du det steg for steg. Finn alle toppunkter og bunnpunkter med Ekstremalpunkt. Regn ut funksjonsverdien i begge endepunktene. Sammenlign alle verdiene. Den største er høyeste verdi, og den minste er laveste verdi.

  Eksempel: En funksjon har toppunkt $(5, 12)$ i definisjonsområdet $0 \leq x \leq 10$. Endepunktene gir $f(0) = 15$ og $f(10) = 3$. Den høyeste verdien er derfor 15, ved $x = 0$, ikke 12.

  Vanlig feil: å svare med toppunktet uten å sjekke endepunktene.
- «Hvor lenge var temperaturen under 3 °C?» Finn skjæringspunktene med linja $y = 3$, og legg sammen lengdene av intervallene der grafen ligger under linja.

  Spørsmålet ber om en lengde i tid, ikke et tidspunkt. Grafen ligger under linjen $y = 3$ i ett eller flere intervaller. Du må finne hvor hvert intervall starter og slutter, og legge sammen lengdene.

  Slik gjør du det steg for steg. Tegn grafen og linjen $y = 3$. Finn alle skjæringspunktene med Skjæring. Se på grafen hvor den ligger under linjen. Regn ut lengden av hvert intervall som slutt minus start. Legg sammen.

  Eksempel: Skjæringspunktene er ved $x = 2$ og $x = 9$, og grafen ligger under linjen mellom dem. Den ligger også under fra $x = 22$ til slutten av døgnet ved $x = 24$.

  $$(9 - 2) + (24 - 22) = 7 + 2 = 9$$

  Temperaturen var under 3 °C i 9 timer.

  Vanlig feil: å glemme et intervall som går helt ut til endepunktet.
- Gjennomsnittlig vekstfart har enhet, for eksempel grader per time eller kroner per enhet. Tolk fortegnet: negativt betyr nedgang.

  Gjennomsnittlig vekstfart er en endring i $y$ delt på en endring i $x$. Enheten blir derfor enheten til $y$ per enhet av $x$. Fortegnet viser retningen. Positivt betyr økning, og negativt betyr nedgang.

  Slik gjør du det: Regn ut vekstfarten. Finn enhetene til $y$ og $x$. Skriv en setning med «økte» eller «sank» og med enhet.

  Eksempel: Verdien til en aksje er 250 kroner etter 2 dager og 214 kroner etter 8 dager.

  $$\frac{214 - 250}{8 - 2} = \frac{-36}{6} = -6$$

  Aksjen falt i gjennomsnitt med 6 kroner per dag.

  Vanlig feil: å skrive «vekstfarten er $-6$» uten enhet og uten å si at det er en nedgang.
- Ta med et skjermbilde av grafen og kommandoene du brukte.

  På del 2 bruker du digitale verktøy, og da må leseren kunne se hva du har gjort. Et skjermbilde av grafen og kommandoene viser metoden din. Hvis du har gjort en liten feil, kan skjermbildet vise at metoden var riktig.

  Slik gjør du det: Ta skjermbilde av grafvinduet og algebrafeltet med kommandoene. Sørg for at punktene du bruker, er merket og synlige. Lim inn bildet i besvarelsen, og skriv svaret med ord under.

  Eksempel: Du finner toppunktet med Ekstremalpunkt. Skjermbildet viser grafen, punktet $(20, 500)$ og kommandoen du skrev. Under skriver du: «20 enheter gir størst overskudd, 500 000 kroner.»

  Vanlig feil: å lime inn skjermbildet uten en setning som svarer på spørsmålet.

## Eksamensoppgaver
### eksamen-3: Utslipp fra en bil
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING
- regel: toppunkt-og-bunnpunkt

#### a)
Når en bil kjører med farten $x$ km/h, slipper den ut $C(x)$ gram CO₂ per kilometer, der
$$C(x) = \frac{4800}{x} + 0{,}006x^2 + 60, \quad 30 < x < 110$$
Hvor mange gram CO₂ slipper bilen ut per kilometer når farten er 60 km/h?

##### Hint
Regn ut $C(60)$.

##### Løsning
$$C(60) = \frac{4800}{60} + 0{,}006 \cdot 60^2 + 60 = 80 + 21{,}6 + 60 = 161{,}6$$
Bilen slipper ut 161,6 gram CO₂ per kilometer.

##### Svar
tall: 161,6

#### b)
Hvilken fart gir minst utslipp per kilometer? Hvor stort er utslippet da?

##### Hint
Tegn grafen for $30 < x < 110$ og bruk kommandoen Ekstremalpunkt.

##### Løsning
Bunnpunktet er omtrent $(73{,}7; 157{,}7)$. En fart på omtrent 74 km/h gir minst utslipp, omtrent 158 gram CO₂ per kilometer.

##### Svar
[fart i km/h] tall: 73,7 ± 0,5
[utslipp i gram per km] tall: 157,7 ± 0,5

#### c)
Bilen kjører med 80 km/h i 15 minutter. Hvor mange gram CO₂ slipper den ut?

##### Hint
Finn hvor langt bilen kjører, og gang med $C(80)$.

##### Løsning
På 15 minutter kjører bilen $80 \cdot 0{,}25 = 20$ km.
$$C(80) = \frac{4800}{80} + 0{,}006 \cdot 80^2 + 60 = 60 + 38{,}4 + 60 = 158{,}4$$
$$20 \cdot 158{,}4 = 3168$$
Bilen slipper ut omtrent 3168 gram, altså omtrent 3,2 kg CO₂.

##### Svar
tall: 3168 ± 1

### eksamen-4: Temperaturen gjennom et døgn
- eksamen: 1P høst 2026
- dato: 2026-11-27
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/MAT1019%20Matematikk%201P%20H26%20pdfx.pdf
- side: 22
- løsningsforslag: https://matematikk.net/side/1P_2026_h%C3%B8st_LK20_L%C3%98SNING
- regel: nar-er-f-x-lik-en-verdi-c, toppunkt-og-bunnpunkt, gjennomsnittlig-vekstfart

#### a)
Funksjonen $T$ gitt ved
$$T(x) = -0{,}003x^3 + 0{,}12x^2 - 1{,}3x + 6, \quad 0 \leq x \leq 24$$
er en modell for utetemperaturen i grader celsius et sted $x$ timer etter midnatt et vinterdøgn.

Hvor mange timer var temperaturen lavere enn 3 °C dette døgnet, ifølge modellen?

##### Hint
Tegn grafen og linja $y = 3$. Finn skjæringspunktene med kommandoen Skjæring.

##### Løsning
Grafen skjærer linja $y = 3$ når $x \approx 3{,}15$, $x \approx 13{,}70$ og $x \approx 23{,}14$. Grafen ligger under linja mellom de to første og fra den tredje til $x = 24$.
$$(13{,}70 - 3{,}15) + (24 - 23{,}14) = 10{,}55 + 0{,}86 = 11{,}41$$
Temperaturen var lavere enn 3 °C i omtrent 11,4 timer.

##### Svar
tall: 11,4 ± 0,05

#### b)
Når var temperaturen på sitt høyeste, og når var den på sitt laveste?

##### Hint
Finn toppunkt og bunnpunkt med Ekstremalpunkt, og sammenlign med verdiene i endepunktene $x = 0$ og $x = 24$.

##### Løsning
Bunnpunktet er omtrent $(7{,}56; 1{,}73)$, og toppunktet er omtrent $(19{,}1; 4{,}04)$. I endepunktene er $T(0) = 6$ og $T(24) \approx 2{,}45$.

Temperaturen var høyest ved midnatt i starten av døgnet, 6 °C. Den var lavest omtrent klokka 07.30, omtrent 1,7 °C.

##### Svar
[høyest, timer etter midnatt] tall: 0
[lavest, timer etter midnatt] tall: 7,56 ± 0,1

#### c)
Bestem stigningstallet til linja gjennom punktene $(1, T(1))$ og $(6, T(6))$. Gi en praktisk tolkning av svaret.

##### Hint
Regn ut $T(1)$ og $T(6)$ med CAS, og bruk formelen for gjennomsnittlig vekstfart.

##### Løsning
$$T(1) = 4{,}817 \qquad T(6) = 1{,}872$$
$$\frac{T(6) - T(1)}{6 - 1} = \frac{1{,}872 - 4{,}817}{5} = -0{,}589$$
Fra klokka 01 til klokka 06 sank temperaturen i gjennomsnitt med omtrent 0,6 grader per time.

##### Svar
tall: -0,589 ± 0,015

## Øvingsoppgaver
### oving-3: Størst mulig overskudd
- nivå: vanskelig
- regel: toppunkt-og-bunnpunkt, nullpunkter

#### a)
En bedrift har overskuddet $O(x) = -0{,}5x^2 + 40x - 350$ tusen kroner når den produserer $x$ enheter. Bruk et digitalt verktøy til å finne hvor mange enheter som gir størst overskudd, og hvor stort overskuddet er da.

##### Hint
Tegn grafen og bruk Ekstremalpunkt.

##### Løsning
Toppunktet er $(40, 450)$. Produksjon av 40 enheter gir størst overskudd, 450 000 kroner.

##### Svar
[antall enheter] tall: 40
[overskudd i tusen kroner] tall: 450

#### b)
For hvilke produksjonsmengder går bedriften med overskudd?

##### Hint
Finn nullpunktene til $O$. Overskudd betyr $O(x) > 0$.

##### Løsning
Nullpunktene er $x = 10$ og $x = 70$. Grafen ligger over $x$-aksen mellom dem, så bedriften går med overskudd når den produserer mellom 10 og 70 enheter.

##### Svar
[fra] tall: 10
[til] tall: 70

## Flervalg
### flervalg-1
- regel: gjennomsnittlig-vekstfart

Temperaturen er 4 °C klokka 06 og 13 °C klokka 12. Hva er den gjennomsnittlige vekstfarten i denne perioden?

- [x] $1{,}5$ grader per time
  Riktig. $\frac{13 - 4}{12 - 6} = \frac{9}{6} = 1{,}5$.
- [ ] $0{,}75$ grader per time
  Du har delt på $x_2 = 12$ i stedet for på differansen $12 - 6 = 6$.
- [ ] 9 grader per time
  9 grader er hele økningen. Del på antall timer, $12 - 6 = 6$.
- [ ] $-1{,}5$ grader per time
  Temperaturen stiger, så vekstfarten er positiv. Trekk fra i samme rekkefølge i teller og nevner.

### flervalg-2
- regel: gjennomsnittlig-vekstfart

En aksje er verdt 250 kroner etter 2 dager og 214 kroner etter 8 dager. Hva er den gjennomsnittlige vekstfarten?

- [x] $-6$ kroner per dag
  Riktig. $\frac{214 - 250}{8 - 2} = \frac{-36}{6} = -6$. Verdien synker med 6 kroner per dag i snitt.
- [ ] $6$ kroner per dag
  Du har mistet minustegnet. Verdien synker, så vekstfarten er negativ.
- [ ] $-4{,}5$ kroner per dag
  Du har delt på $x_2 = 8$ i stedet for på differansen $8 - 2 = 6$.
- [ ] $-36$ kroner per dag
  $-36$ kroner er hele nedgangen. Del på antall dager, 6.

### flervalg-3
- regel: toppunkt-og-bunnpunkt

En funksjon $f$ har definisjonsområdet $0 \leq x \leq 10$ og toppunktet $(5, 12)$. Endepunktene gir $f(0) = 15$ og $f(10) = 3$. Hva er den høyeste verdien til $f$?

- [x] 15
  Riktig. Endepunktet $f(0) = 15$ er høyere enn toppunktet. Sjekk alltid endepunktene.
- [ ] 12
  Du har svart med toppunktet uten å sjekke endepunktene. $f(0) = 15$ er større.
- [ ] 5
  5 er $x$-verdien til toppunktet. Den høyeste verdien er en $y$-verdi.
- [ ] 3
  3 er den laveste av verdiene i endepunktene, ikke den høyeste.

### flervalg-4
- regel: toppunkt-og-bunnpunkt

Overskuddet til en bedrift er $O(x)$ for $0 \leq x \leq 40$. Hvilken GeoGebra-kommando gir toppunktet?

- [x] $\text{Ekstremalpunkt}(O, 0, 40)$
  Riktig. Ekstremalpunkt finner toppunkt eller bunnpunkt i intervallet, her hele definisjonsområdet.
- [ ] $\text{Nullpunkt}(O, 0, 40)$
  Nullpunkt gir der grafen krysser $x$-aksen, altså der overskuddet er 0.
- [ ] $\text{Skjæring}(O, y = 0)$
  Det gir også punktene der overskuddet er 0, ikke der det er størst.
- [ ] $\text{Ekstremalpunkt}(O, 50, 100)$
  Intervallet ligger utenfor definisjonsområdet. Velg et intervall som inneholder punktet.

### flervalg-5
- regel: nar-er-f-x-lik-en-verdi-c

En ball har høyden $h(x) = -5x^2 + 20x$ meter etter $x$ sekunder. Når er ballen 15 meter over bakken?

- [x] Etter 1 sekund og etter 3 sekunder
  Riktig. $-5x^2 + 20x = 15$ gir $x^2 - 4x + 3 = 0$, altså $x = 1$ eller $x = 3$. Ballen passerer 15 m både på vei opp og ned.
- [ ] Bare etter 1 sekund
  Du har bare tatt med ett skjæringspunkt. Linja $y = 15$ skjærer grafen to ganger.
- [ ] Etter 2 sekunder
  Ved $x = 2$ er ballen på toppen, $h(2) = 20$ meter.
- [ ] Etter 0 sekunder og etter 4 sekunder
  Det er nullpunktene, der ballen er på bakken. Du skal finne der $h(x) = 15$.

### flervalg-6
- regel: nar-er-f-x-lik-en-verdi-c

En graf for temperaturen gjennom et døgn, $0 \leq x \leq 24$, skjærer linja $y = 3$ ved $x = 2$, $x = 9$ og $x = 22$. Grafen ligger under linja mellom $x = 2$ og $x = 9$, og fra $x = 22$ til $x = 24$. Hvor mange timer var temperaturen under 3 °C?

- [x] 9 timer
  Riktig. $(9 - 2) + (24 - 22) = 7 + 2 = 9$.
- [ ] 7 timer
  Du har glemt intervallet som går helt ut til endepunktet $x = 24$.
- [ ] 2 timer
  Du har bare tatt med det siste intervallet. Legg også til de 7 timene fra $x = 2$ til $x = 9$.
- [ ] 20 timer
  Du har regnet $22 - 2$. Grafen ligger over linja mellom $x = 9$ og $x = 22$.

### flervalg-7
- regel: nullpunkter

Hva er nullpunktene til $h(x) = -5x^2 + 20x$?

- [x] $x = 0$ og $x = 4$
  Riktig. $-5x(x - 4) = 0$ gir $x = 0$ eller $x = 4$.
- [ ] Bare $x = 4$
  Med $\text{Nullpunkt}(h, 2, 5)$ får du bare nullpunktet i det intervallet. Se på hele grafen: også $h(0) = 0$.
- [ ] $x = 2$
  $x = 2$ er toppunktet, der $h(2) = 20$. Nullpunktene er der grafen krysser $x$-aksen.
- [ ] $x = 0$ og $x = 20$
  20 er tallet foran $x$, ikke et nullpunkt. Sjekk: $h(20) = -2000 + 400 = -1600$.

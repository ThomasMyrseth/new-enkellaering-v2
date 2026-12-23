---
tittel: Standardform og svært store og små tall
rekkefølge: 4
---
Med standardform skriver vi svært store og svært små tall kort, ved hjelp av tierpotenser. Det er nyttig når vi regner med måleenheter som lysår, nanometer eller masse til molekyler.

## Regler
- **Standardform** ($n$ er et helt tall): $$a \cdot 10^n, \quad 1 \leq a < 10$$

  Et tall på standardform er et tall $a$ ganget med en tierpotens $10^n$. Tallet $a$ skal ha nøyaktig ett siffer foran kommaet, så det er minst 1 og mindre enn 10. Eksponenten $n$ forteller hvor stort tallet er.

  Store tall har mange nuller, og det er lett å telle feil. På standardform ser du størrelsen med en gang. $10^9$ er en milliard, så det bor omtrent $8 \cdot 10^9$ mennesker på jorda.

  Eksempel:

  $$45\,000 = 4{,}5 \cdot 10^4, \qquad 0{,}0032 = 3{,}2 \cdot 10^{-3}$$

  Bruk standardform når tallene er svært store, som avstander i verdensrommet, eller svært små, som størrelsen på et virus.

  Vanlig feil: å skrive $45 \cdot 10^3$. Det har riktig verdi, men 45 er større enn 10, så det er ikke standardform.
- **Negative eksponenter** gir små tall: $$10^{-n} = \frac{1}{10^n}, \quad \text{for eksempel } 10^{-3} = 0{,}001$$

  En negativ eksponent betyr at du deler på tieren i stedet for å gange. $10^{-n}$ er 1 delt på $10^n$. Det gir et lite, positivt tall.

  Se på mønsteret. Hver gang eksponenten blir én mindre, deler du på 10:

  $$10^2 = 100, \quad 10^1 = 10, \quad 10^0 = 1, \quad 10^{-1} = 0{,}1, \quad 10^{-2} = 0{,}01$$

  Eksponenten forteller hvilken plass sifferet 1 står på etter kommaet. $10^{-3} = 0{,}001$ har 1-tallet på tredje plass.

  Eksempel: En nanometer er $10^{-9}$ m. Det er $0{,}000\,000\,001$ m, altså en milliarddel av en meter.

  Vanlig feil: å tro at $10^{-3}$ er et negativt tall, som $-1000$. Minustegnet i eksponenten gjør tallet lite, ikke negativt.
- **Gange på standardform**: $$\left(a \cdot 10^m\right) \cdot \left(b \cdot 10^n\right) = (a \cdot b) \cdot 10^{m+n}$$

  Når du ganger to tall på standardform, ganger du tallene foran for seg. Tierpotensene ganger du ved å legge sammen eksponentene. Rekkefølgen spiller ingen rolle når du bare ganger.

  Hvorfor legger du sammen eksponentene? $10^3 \cdot 10^2$ er tre tiere ganget med to tiere. Det er fem tiere, altså $10^5$.

  Eksempel:

  $$\left(5 \cdot 10^4\right) \cdot \left(3 \cdot 10^2\right) = 15 \cdot 10^6$$

  Her er 15 større enn 10. Skriv $15 = 1{,}5 \cdot 10$, og legg til 1 i eksponenten:

  $$15 \cdot 10^6 = 1{,}5 \cdot 10^7$$

  Vanlig feil: å gange eksponentene, slik at $10^4 \cdot 10^2$ blir $10^8$. Riktig er $10^6$.
- **Dele på standardform**: $$\frac{a \cdot 10^m}{b \cdot 10^n} = \frac{a}{b} \cdot 10^{m-n}$$

  Når du deler to tall på standardform, deler du tallene foran for seg. Tierpotensene deler du ved å trekke eksponenten i nevneren fra eksponenten i telleren.

  Hvorfor? I $\frac{10^5}{10^2}$ står det fem tiere over brøkstreken og to under. To og to tiere forkortes bort, og tre tiere blir igjen. Det er $10^3$.

  Eksempel:

  $$\frac{3 \cdot 10^5}{6 \cdot 10^2} = \frac{3}{6} \cdot 10^{5-2} = 0{,}5 \cdot 10^3 = 5 \cdot 10^2$$

  0,5 er mindre enn 1. Skriv $0{,}5 = 5 \cdot 10^{-1}$, og trekk 1 fra eksponenten.

  Vær nøye med negative eksponenter. $\frac{10^4}{10^{-2}} = 10^{4-(-2)} = 10^6$.

  Vanlig feil: å dele eksponentene og få $10^{\frac{5}{2}}$. Eksponentene skal trekkes fra hverandre.

## Nøkkelpunkter
- Noen skoler tar standardform i 8. trinn, andre i 9. trinn. Se også [Regneregler for potenser og standardform](kb:8-trinn/potenser-og-kvadratrotter/regneregler-for-potenser) i 8. trinn.

  Standardform bygger på potenser. $10^n$ betyr at du ganger 10 med seg selv $n$ ganger. Kan du ikke dette sikkert, bør du repetere potenser fra 8. trinn før du går videre.

  Det viktigste å huske er:

  - $10^4 = 10 \cdot 10 \cdot 10 \cdot 10 = 10\,000$. Eksponenten teller nullene.
  - $10^0 = 1$.
  - Når du ganger potenser med samme grunntall, legger du sammen eksponentene.

  Eksempel: $10^6$ er 1 med seks nuller bak, altså $1\,000\,000$, en million. Da er $3 \cdot 10^6$ tre millioner.
- Tell plassene du flytter kommaet: til venstre gir positiv eksponent, til høyre gir negativ eksponent.

  Tierpotensen forteller hvor mange plasser kommaet må flyttes for å få tilbake det vanlige tallet. Et stort tall har kommaet langt til høyre. Du flytter det til venstre for å få ett siffer foran kommaet. Da blir eksponenten positiv. Et lite tall under 1 har nuller foran. Du flytter kommaet til høyre, og eksponenten blir negativ.

  Slik gjør du det:

  1. Flytt kommaet til det står ett siffer, som ikke er 0, foran kommaet.
  2. Tell hvor mange plasser du flyttet.
  3. Venstre gir pluss, høyre gir minus.

  Eksempel: I 72 000 flytter du kommaet 4 plasser til venstre. I 0,0061 flytter du det 3 plasser til høyre.

  $$72\,000 = 7{,}2 \cdot 10^4, \qquad 0{,}0061 = 6{,}1 \cdot 10^{-3}$$

  Tips: Er tallet større enn 10, er eksponenten positiv. Er tallet mindre enn 1, er den negativ.
- Sjekk alltid at tallet foran tierpotensen er minst $1$ og mindre enn $10$. $15 \cdot 10^{10}$ er riktig verdi, men ikke standardform: $1{,}5 \cdot 10^{11}$.

  Et tall kan skrives på mange måter med tierpotenser, men bare én av dem er standardform. Tallet foran skal ha nøyaktig ett siffer før kommaet. Etter at du har ganget eller delt, må du ofte justere.

  Slik gjør du det:

  1. Er tallet foran 10 eller større, flytter du kommaet én plass til venstre. Legg til 1 i eksponenten.
  2. Er tallet foran mindre enn 1, flytter du kommaet én plass til høyre. Trekk fra 1 i eksponenten.

  Eksempel: $15 \cdot 10^{10}$: Skriv 15 som $1{,}5 \cdot 10$. Da blir det $1{,}5 \cdot 10^{11}$.

  Eksempel: $32 \cdot 10^{-6} = 3{,}2 \cdot 10^{-5}$. Eksponenten går fra $-6$ til $-5$, fordi du legger til 1.

  Vanlig feil: å flytte kommaet uten å endre eksponenten. Da endrer du verdien til tallet.
- Kalkulatorer og regneark viser ofte standardform som `1.5E11`. Det betyr $1{,}5 \cdot 10^{11}$.

  Kalkulatorer og regneark har ikke plass til å skrive tierpotenser. De bruker bokstaven E i stedet. E betyr «ganger 10 opphøyd i». Tallet bak E er eksponenten. Kalkulatoren bruker punktum som desimaltegn, der vi bruker komma.

  Eksempel: `1.5E11` betyr $1{,}5 \cdot 10^{11}$, og `2.4E-7` betyr $2{,}4 \cdot 10^{-7}$.

  Bruk dette når kalkulatoren gir deg et svar med E. Skriv det om med komma og tierpotens før du fører det inn i svaret.

  Vanlig feil: å skrive E-en rett inn i svaret, eller å lese `1.5E11` som $1{,}5^{11}$. Det er tieren som opphøyes, ikke 1,5.
- Ta med enhetene hele veien, og gjør om til samme enhet før du regner (for eksempel minutter til sekunder).

  Standardform endrer ikke reglene for enheter. Skal du gange fart med tid, må tidsenheten i farten og i tiden være den samme. Er farten i meter per sekund, må tiden være i sekunder. Skriv enhetene med i hver linje, så ser du om de passer.

  Eksempel: Lyd går omtrent $3{,}4 \cdot 10^2$ m/s. Hvor langt går lyden på 2 minutter? Gjør først om tiden: 2 min er 120 s, altså $1{,}2 \cdot 10^2$ s.

  $$s = \left(3{,}4 \cdot 10^2 \ \frac{\text{m}}{\text{s}}\right) \cdot \left(1{,}2 \cdot 10^2 \text{ s}\right) = 4{,}08 \cdot 10^4 \text{ m}$$

  Lyden går omtrent 40 800 m, eller 40,8 km.

  Vanlig feil: å gange farten med 2 og få $6{,}8 \cdot 10^2$ m. Da har du blandet sekunder og minutter.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-7: Skriv på standardform
- nivå: lett
- regel: standardform, negative-eksponenter

#### a)
Skriv $3\,800\,000$ på standardform.

##### Hint
Flytt kommaet til det står ett siffer foran det. Tell hvor mange plasser du flyttet.

##### Løsning
Kommaet flyttes 6 plasser til venstre:
$$3\,800\,000 = 3{,}8 \cdot 10^6$$

##### Svar
tall: 3800000

#### b)
Skriv $0{,}000\,52$ på standardform.

##### Hint
Her flytter du kommaet til høyre. Da blir eksponenten negativ.

##### Løsning
Kommaet flyttes 4 plasser til høyre:
$$0{,}000\,52 = 5{,}2 \cdot 10^{-4}$$

##### Svar
tall: 0,00052

### oving-8: Hvor langt går lyset?
- nivå: middels
- regel: gange-pa-standardform

#### a)
Lyset går omtrent $3 \cdot 10^8$ meter per sekund. Det tar omtrent 8 minutter for lyset å komme fra sola til jorda. Hvor langt er det fra sola til jorda? Skriv svaret på standardform.

##### Hint
Gjør om 8 minutter til sekunder først. Bruk så vei $=$ fart $\cdot$ tid.

##### Løsning
$$8 \text{ min} = 8 \cdot 60 \text{ s} = 480 \text{ s} = 4{,}8 \cdot 10^2 \text{ s}$$
$$s = \left(3 \cdot 10^8 \, \frac{\text{m}}{\text{s}}\right) \cdot \left(4{,}8 \cdot 10^2 \text{ s}\right) = 14{,}4 \cdot 10^{10} \text{ m} = 1{,}44 \cdot 10^{11} \text{ m}$$
Det er omtrent $1{,}44 \cdot 10^{11}$ meter, altså omtrent $144$ millioner kilometer.

##### Svar
tall: 144000000000

### oving-9: Hvor mange molekyler?
- nivå: vanskelig
- regel: dele-pa-standardform, negative-eksponenter

#### a)
Ett vannmolekyl har en masse på omtrent $3{,}0 \cdot 10^{-26}$ kg. Hvor mange vannmolekyler er det i $1{,}5$ kg vann? Skriv svaret på standardform.

##### Hint
Del den totale massen på massen til ett molekyl. Del tallene for seg og tierpotensene for seg.

##### Løsning
$$\frac{1{,}5}{3{,}0 \cdot 10^{-26}} = \frac{1{,}5}{3{,}0} \cdot 10^{0-(-26)} = 0{,}5 \cdot 10^{26} = 5{,}0 \cdot 10^{25}$$
Det er omtrent $5{,}0 \cdot 10^{25}$ vannmolekyler i $1{,}5$ kg vann.

##### Svar
tall: 50000000000000000000000000

## Flervalg
### flervalg-1
- regel: standardform

Hvordan skrives $6\,300\,000$ på standardform?

- [x] $6{,}3 \cdot 10^6$
  Riktig. Kommaet flyttes 6 plasser til venstre, og $1 \leq 6{,}3 < 10$.
- [ ] $63 \cdot 10^5$
  Verdien er riktig, men 63 er større enn 10. På standardform står det ett siffer foran kommaet.
- [ ] $6{,}3 \cdot 10^5$
  Du har talt feil plasser. $6{,}3 \cdot 10^5 = 630\,000$. Kommaet flyttes 6 plasser.
- [ ] $6{,}3 \cdot 10^7$
  Du har talt én plass for mye. $6{,}3 \cdot 10^7 = 63\,000\,000$.

### flervalg-2
- regel: standardform, negative-eksponenter

Hvordan skrives $0{,}0036$ på standardform?

- [x] $3{,}6 \cdot 10^{-3}$
  Riktig. Kommaet flyttes 3 plasser til høyre. Da blir eksponenten $-3$.
- [ ] $3{,}6 \cdot 10^3$
  Du har glemt minustegnet. $3{,}6 \cdot 10^3 = 3600$. Et lite tall får negativ eksponent.
- [ ] $36 \cdot 10^{-4}$
  Verdien er riktig, men 36 er større enn 10. På standardform står det ett siffer foran kommaet.
- [ ] $3{,}6 \cdot 10^{-4}$
  Du har talt én plass for mye. $3{,}6 \cdot 10^{-4} = 0{,}00036$.

### flervalg-3
- regel: negative-eksponenter

Hva er $10^{-3}$?

- [x] $0{,}001$
  Riktig. $10^{-3} = \frac{1}{10^3} = \frac{1}{1000} = 0{,}001$.
- [ ] $-1000$
  Minustegnet i eksponenten gjør tallet lite, ikke negativt. $10^{-3} = \frac{1}{1000}$.
- [ ] $0{,}0001$
  Du har skrevet én null for mye. $\frac{1}{1000} = 0{,}001$ har tre desimaler.
- [ ] $1000$
  Du har sett bort fra minustegnet. $10^3 = 1000$, men $10^{-3} = \frac{1}{1000}$.

### flervalg-4
- regel: gange-pa-standardform

Regn ut $\left(2 \cdot 10^4\right) \cdot \left(3 \cdot 10^2\right)$.

- [x] $6 \cdot 10^6$
  Riktig. $2 \cdot 3 = 6$ og $10^{4+2} = 10^6$.
- [ ] $6 \cdot 10^8$
  Du har ganget eksponentene. Når du ganger tierpotenser, legger du sammen eksponentene: $4 + 2 = 6$.
- [ ] $5 \cdot 10^6$
  Du har lagt sammen 2 og 3. Tallene foran skal ganges: $2 \cdot 3 = 6$.
- [ ] $6 \cdot 10^2$
  Du har trukket fra eksponentene. Det gjør du når du deler. Når du ganger, legger du dem sammen.

### flervalg-5
- regel: gange-pa-standardform

Regn ut $\left(4 \cdot 10^5\right) \cdot \left(5 \cdot 10^3\right)$ og skriv svaret på standardform.

- [x] $2 \cdot 10^9$
  Riktig. $4 \cdot 5 = 20$ og $10^{5+3} = 10^8$. $20 \cdot 10^8 = 2 \cdot 10^9$.
- [ ] $2 \cdot 10^8$
  Du har gjort om 20 til 2 uten å endre eksponenten. $20 = 2 \cdot 10$, så eksponenten blir én større.
- [ ] $2 \cdot 10^{15}$
  Du har ganget eksponentene. Når du ganger, legger du sammen eksponentene: $5 + 3 = 8$.
- [ ] $9 \cdot 10^8$
  Du har lagt sammen 4 og 5. Tallene foran skal ganges: $4 \cdot 5 = 20$.

### flervalg-6
- regel: dele-pa-standardform

Regn ut $\dfrac{8 \cdot 10^9}{2 \cdot 10^3}$.

- [x] $4 \cdot 10^6$
  Riktig. $\frac{8}{2} = 4$ og $10^{9-3} = 10^6$.
- [ ] $4 \cdot 10^3$
  Du har delt eksponentene, $\frac{9}{3} = 3$. Når du deler, trekker du fra: $9 - 3 = 6$.
- [ ] $4 \cdot 10^{12}$
  Du har lagt sammen eksponentene. Det gjør du når du ganger. Når du deler, trekker du fra.
- [ ] $6 \cdot 10^6$
  Du har trukket 2 fra 8. Tallene foran skal deles: $\frac{8}{2} = 4$.

### flervalg-7
- regel: dele-pa-standardform, negative-eksponenter

Regn ut $\dfrac{3 \cdot 10^4}{6 \cdot 10^{-2}}$ og skriv svaret på standardform.

- [x] $5 \cdot 10^5$
  Riktig. $\frac{3}{6} = 0{,}5$ og $10^{4-(-2)} = 10^6$. $0{,}5 \cdot 10^6 = 5 \cdot 10^5$.
- [ ] $5 \cdot 10^1$
  Du har regnet $4 - 2$. Eksponenten i nevneren er $-2$, og $4 - (-2) = 6$.
- [ ] $2 \cdot 10^6$
  Du har delt 6 på 3. Det er telleren som deles på nevneren: $\frac{3}{6} = 0{,}5$.
- [ ] $5 \cdot 10^6$
  Du har gjort om 0,5 til 5 uten å endre eksponenten. $0{,}5 = 5 \cdot 10^{-1}$, så eksponenten blir én mindre.

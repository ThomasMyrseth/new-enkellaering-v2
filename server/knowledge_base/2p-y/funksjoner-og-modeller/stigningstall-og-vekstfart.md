---
tittel: Stigningstall og vekstfart
rekkefølge: 1
---
Stigningstallet til en rett linje forteller hvor mye $y$ endrer seg når $x$ øker med 1. For en kurve gir linjen mellom to punkter den gjennomsnittlige vekstfarten, og tangenten i et punkt gir vekstfarten akkurat der.

## Regler
- **Stigningstall** mellom $(x_1, y_1)$ og $(x_2, y_2)$: $$a = \frac{y_2 - y_1}{x_2 - x_1}$$

  Stigningstallet sier hvor mye $y$ endrer seg når $x$ øker med 1. Du finner det ved å dele endringen i $y$ på endringen i $x$ mellom to punkter $(x_1, y_1)$ og $(x_2, y_2)$.

  Tenk på en bakke. Stigningstallet er hvor mye du går opp for hvert steg bortover. På en rett linje er stigningen lik overalt, så det spiller ingen rolle hvilke to punkter du velger.

  Eksempel: en linje går gjennom $(1, 40)$ og $(5, 100)$.

  $$a = \frac{100 - 40}{5 - 1} = \frac{60}{4} = 15$$

  Er $x$ antall minutter og $y$ antall liter vann i et basseng, renner det inn 15 liter per minutt.

  Vanlig feil: å dele endringen i $x$ på endringen i $y$. Endringen i $y$ står alltid i telleren. Bruk også samme rekkefølge på punktene i teller og nevner.
- **Gjennomsnittlig vekstfart** for $f$ fra $x_1$ til $x_2$: $$\frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

  For en kurve endrer stigningen seg hele tiden. Den gjennomsnittlige vekstfarten er stigningstallet til linjen mellom to punkter på grafen. Den sier hvor mye $f$ i gjennomsnitt endrer seg per enhet av $x$ fra $x_1$ til $x_2$.

  Det er som gjennomsnittsfarten på en biltur. Du kjører fort og sakte underveis, men hele strekningen delt på hele tiden gir et gjennomsnitt.

  Eksempel: $f(x) = 200 \cdot 1{,}2^x$ er antall brukere av en app etter $x$ måneder. Fra $x = 0$ til $x = 5$ er

  $$\frac{f(5) - f(0)}{5 - 0} \approx \frac{497{,}7 - 200}{5} \approx 60$$

  De første fem månedene øker antall brukere i gjennomsnitt med omtrent 60 per måned. I GeoGebra kan du lage de to punktene, tegne linjen gjennom dem og lese av stigningstallet.

  Vanlig feil: å regne ut $\frac{f(x_2)}{x_2}$. Du må trekke fra startverdiene både i telleren og i nevneren.
- **Momentan vekstfart**: stigningstallet til tangenten i punktet, som du finner med verktøyet «Tangent» i GeoGebra eller med $$f'(x)$$

  Den momentane vekstfarten er hvor fort funksjonen endrer seg i ett bestemt punkt. Det er stigningstallet til tangenten, den rette linjen som akkurat berører grafen i punktet og har samme retning som grafen der.

  Tenk på speedometeret i en bil. Det viser farten akkurat nå, ikke gjennomsnittet for hele turen. Tangenten er grafens speedometer.

  Slik finner du den i GeoGebra. Tegn grafen til $f$, og lag punktet, for eksempel $A = (5, f(5))$. Bruk verktøyet «Tangent», og klikk på punktet og grafen. Stigningstallet ser du i likningen til tangenten. Du kan også skrive $f'(5)$ i CAS eller i inntastingsfeltet.

  Eksempel: for $f(x) = 200 \cdot 1{,}2^x$ er $f'(5) \approx 90{,}7$. Ved 5 måneder øker antall brukere med omtrent 91 per måned. Det er mer enn gjennomsnittet på 60 de første fem månedene, fordi veksten blir raskere og raskere.

  Vanlig feil: å bruke en linje mellom to punkter når oppgaven spør etter vekstfarten i ett punkt. «I punktet» eller «akkurat da» betyr tangent.

## Nøkkelpunkter
- Tolk alltid med enheter: «utslippet går i gjennomsnitt ned med 264 tonn per år».

  Et stigningstall er alltid «noe per noe». Enheten er enheten til $y$ per enhet av $x$, for eksempel tonn per år, kroner per kilometer eller brukere per måned. Et tall uten enhet sier lite.

  Slik gjør du det. Finn enheten til $y$ og enheten til $x$ i oppgaven. Sett dem sammen som «$y$-enhet per $x$-enhet». Si om det er en økning eller en nedgang, og om det er et gjennomsnitt. Ta med intervallet.

  Eksempel: $y$ er vekten til en baby i kg, og $x$ er alder i måneder. Den gjennomsnittlige vekstfarten fra $x = 0$ til $x = 6$ er $0{,}8$. Tolkning: «De første seks månedene øker vekten i gjennomsnitt med 0,8 kg per måned.»

  Vanlig feil: å skrive bare «stigningstallet er 0,8». Når oppgaven ber om en praktisk tolkning, er ikke svaret ferdig før du har sagt hva tallet betyr i situasjonen.
- Negativt stigningstall betyr nedgang.

  Er stigningstallet negativt, synker $y$ når $x$ øker. Linjen går nedover fra venstre mot høyre. Tallverdien sier hvor fort det går nedover.

  Det følger av formelen. Er $y_2$ mindre enn $y_1$, blir telleren negativ. Nevneren er positiv når $x_2 > x_1$. Da blir brøken negativ.

  Eksempel: en bil er verdt 300 000 kroner etter 1 år og 210 000 kroner etter 4 år.

  $$a = \frac{210\,000 - 300\,000}{4 - 1} = \frac{-90\,000}{3} = -30\,000$$

  Verdien synker i gjennomsnitt med 30 000 kroner per år.

  Når du tolker, bruker du ordet «synker» og skriver tallet uten minus. «Synker med $-30\,000$» er dobbelt negativt og betyr egentlig en økning.

  Vanlig feil: å skrive «øker med $-30\,000$ kroner per år». Det er ikke regnefeil, men det er en uklar tolkning.
- Den gjennomsnittlige vekstfarten avhenger av intervallet. Skriv alltid hvilket intervall du har brukt.

  For en kurve endrer stigningen seg langs grafen. Derfor gir to ulike intervaller ulik gjennomsnittlig vekstfart. Et svar uten intervall kan ikke tolkes, for leseren vet ikke hvilken periode det gjelder.

  Skriv derfor intervallet sammen med svaret, for eksempel «fra måned 0 til måned 5». Bruk det i tolkningen også.

  Eksempel: $f(x) = 200 \cdot 1{,}2^x$. Fra $x = 0$ til $x = 5$ er den gjennomsnittlige vekstfarten omtrent 60 per måned. Fra $x = 5$ til $x = 10$ er den

  $$\frac{f(10) - f(5)}{10 - 5} \approx \frac{1238{,}3 - 497{,}7}{5} \approx 148$$

  Samme funksjon gir nesten 2,5 ganger så stor vekstfart. Ved eksponentiell vekst er gjennomsnittet større jo senere intervallet ligger.

  Vanlig feil: å sammenligne vekstfarter fra ulike intervaller uten å si det. Skriv alltid begge endepunktene.
- Med en modell som $a \cdot b^x + c$ kommer verdien aldri under $c$ når $b < 1$.

  Når $0 < b < 1$, blir $b^x$ mindre og mindre når $x$ øker, men den blir aldri null. Med $a > 0$ krymper leddet $a \cdot b^x$ mot null uten å forsvinne helt. Hele funksjonen nærmer seg derfor $c$ ovenfra, men kommer aldri under. Linjen $y = c$ er et gulv for grafen.

  Leddet $c$ er en fast del som modellen holder konstant. Det kan være et utslipp, en kostnad eller en temperatur.

  Eksempel: temperaturen i en kopp kaffe er $T(x) = 70 \cdot 0{,}95^x + 20$ grader etter $x$ minutter. Kaffen starter på 90 grader og kjøles ned mot romtemperaturen, 20 grader. Etter 60 minutter er

  $$T(60) = 70 \cdot 0{,}95^{60} + 20 \approx 23{,}2$$

  Modellen sier at kaffen aldri blir kaldere enn 20 grader.

  Bruk dette når oppgaven spør om modellen kan nå et bestemt nivå. Ligger nivået under $c$, er svaret nei.

  Vanlig feil: å tro at verdien til slutt går mot null. Den går mot $c$, ikke mot 0.
- På del 2: tegn grafen, marker punktene og vis linjen eller tangenten i GeoGebra. Ta med skjermbilde eller beskrivelse.

  Når du bruker et digitalt verktøy, må leseren kunne se hva du har gjort. Et tall uten figur eller forklaring er vanskelig å følge. Vis derfor grafen, punktene og linjen eller tangenten du har brukt.

  Slik gjør du det i GeoGebra. Skriv inn funksjonen, og avgrens den til definisjonsmengden. Lag punktene, for eksempel $A = (0, f(0))$ og $B = (5, f(5))$. Tegn linjen gjennom dem, eller bruk «Tangent» i ett punkt. Les av stigningstallet. Ta skjermbilde av grafikkfeltet, og lim det inn i besvarelsen.

  Kan du ikke lime inn bilde, beskriver du med ord: «Jeg tegnet grafen til $f$ i GeoGebra, markerte punktene $A$ og $B$ og fant stigningstallet til linjen gjennom dem.»

  Eksempel: for $f(x) = 200 \cdot 1{,}2^x$ markerer du $A = (0, 200)$ og $B = (5, f(5))$, der $f(5) \approx 497{,}7$. Linjen gjennom $A$ og $B$ har stigningstall omtrent 60. Skriv det, og tolk det med enhet.

  Vanlig feil: å skrive bare svaret fra GeoGebra uten å vise hvordan du fant det.

## Eksamensoppgaver
### eksamen-1: Utslipp fra to prosesser
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 1
- poeng: 7
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 22
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING
- regel: gjennomsnittlig-vekstfart

#### a)
En bedrift har to prosesser som slipper ut 6000 og 1500 tonn per år. Ledelsen mener at
$$U(x) = 6000 \cdot 0{,}9^x + 1500$$
er en god modell for utslippet $U(x)$ tonn per år etter $x$ år. Forklar hva modellen forteller om planen.

##### Hint
Se på hvert ledd for seg.

##### Løsning
Utslippet fra den første prosessen skal reduseres med 10 % per år. Utslippet fra den andre prosessen skal holdes konstant på 1500 tonn per år.

#### b)
Hvor lang tid tar det før det årlige utslippet er halvert?

##### Hint
$U(0) = 7500$. Løs $U(x) = 3750$ med CAS eller grafisk.

##### Løsning
$$6000 \cdot 0{,}9^x + 1500 = 3750 \quad\Rightarrow\quad 0{,}9^x = 0{,}375 \quad\Rightarrow\quad x \approx 9{,}3$$
Det tar omtrent 9,3 år.

##### Svar
tall: 9,3 ± 0,05

#### c)
Hvor mange prosent er utslippet redusert med etter 10 år?

##### Hint
Sammenlign $U(10)$ med $U(0)$.

##### Løsning
$$U(10) = 6000 \cdot 0{,}9^{10} + 1500 \approx 3592$$
$$\frac{3592 - 7500}{7500} \cdot 100\,\% \approx -52{,}1\,\%$$
Utslippet er redusert med omtrent 52 %.

##### Svar
tall: 52,1 ± 0,15

#### d)
Bestem stigningstallet til linjen gjennom $(0, U(0))$ og $(20, U(20))$. Gi en praktisk tolkning.

##### Hint
Regn ut $U(20)$ først.

##### Løsning
$$U(20) = 6000 \cdot 0{,}9^{20} + 1500 \approx 2229$$
$$a = \frac{2229 - 7500}{20 - 0} \approx -264$$
De første 20 årene går utslippet i gjennomsnitt ned med omtrent 264 tonn per år.

#### e)
Myndighetene krever at utslippet skal ned til 1200 tonn per år. Vurder om modellen kan oppfylle kravet.

##### Hint
Hva er den minste verdien $U(x)$ kan nærme seg?

##### Løsning
Leddet $6000 \cdot 0{,}9^x$ blir aldri negativt, så $U(x) > 1500$ for alle $x$. Kravet på 1200 tonn kan ikke oppfylles uten å redusere utslippet fra den andre prosessen.

## Øvingsoppgaver
### oving-1: Stigningstall fra to punkter
- nivå: lett
- regel: stigningstall

#### a)
En linje går gjennom $(2, 150)$ og $(6, 270)$. Finn stigningstallet. Hvis $x$ er antall måneder og $y$ er antall medlemmer i en klubb, hva betyr svaret?

##### Hint
Del endringen i $y$ på endringen i $x$.

##### Løsning
$$a = \frac{270 - 150}{6 - 2} = \frac{120}{4} = 30$$
Klubben får i gjennomsnitt 30 nye medlemmer per måned.

## Flervalg
### flervalg-1
- regel: stigningstall

En linje går gjennom $(1, 20)$ og $(4, 50)$. Hva er stigningstallet?

- [x] $10$
  Riktig. $a = \frac{50 - 20}{4 - 1} = \frac{30}{3} = 10$.
- [ ] $0{,}1$
  Du har delt endringen i $x$ på endringen i $y$. Endringen i $y$ står i telleren: $\frac{30}{3}$.
- [ ] $12{,}5$
  Du har regnet $\frac{50}{4}$. Trekk fra startverdiene både i teller og nevner: $\frac{50 - 20}{4 - 1}$.
- [ ] $-10$
  Du har trukket fra i ulik rekkefølge: $\frac{50 - 20}{1 - 4}$. Bruk samme rekkefølge på punktene i teller og nevner.

### flervalg-2
- regel: stigningstall

Kostnaden for å leie en henger i $x$ timer er $y = 25x + 100$ kroner. Hva forteller tallet 25?

- [x] Kostnaden øker med 25 kroner for hver time.
  Riktig. 25 er stigningstallet. Når $x$ øker med 1, øker $y$ med 25.
- [ ] Det koster 25 kroner uansett hvor lenge du leier.
  Det faste beløpet er konstantleddet, 100 kroner. 25 er økningen per time.
- [ ] Det koster 25 kroner å leie i 25 timer.
  25 timer koster $25 \cdot 25 + 100 = 725$ kroner. Tallet 25 er økningen per time.
- [ ] Kostnaden øker med 25 % per time.
  Stigningstallet er en økning i kroner, ikke i prosent. Hver time koster 25 kroner ekstra.

### flervalg-3
- regel: gjennomsnittlig-vekstfart

Gitt $f(x) = 100 \cdot 2^x$. Hva er den gjennomsnittlige vekstfarten fra $x = 1$ til $x = 3$?

- [x] $300$
  Riktig. $f(1) = 200$ og $f(3) = 800$, så $\frac{800 - 200}{3 - 1} = \frac{600}{2} = 300$.
- [ ] Omtrent $266{,}7$
  Du har regnet $\frac{f(3)}{3}$. Trekk fra startverdiene: $\frac{f(3) - f(1)}{3 - 1}$.
- [ ] $400$
  Du har glemt å trekke fra $f(1)$ i telleren. Endringen i $f$ er $800 - 200 = 600$.
- [ ] $600$
  Det er endringen i $f$. Del på endringen i $x$, som er $3 - 1 = 2$.

### flervalg-4
- regel: gjennomsnittlig-vekstfart

Klokka 6 er temperaturen 4 °C. Klokka 14 er den 20 °C. Hva er den gjennomsnittlige vekstfarten?

- [x] 2 °C per time
  Riktig. $\frac{20 - 4}{14 - 6} = \frac{16}{8} = 2$.
- [ ] 16 °C per time
  16 °C er hele økningen. Del på antall timer, $14 - 6 = 8$.
- [ ] $0{,}5$ °C per time
  Du har delt tiden på temperaturen. Endringen i temperatur står i telleren: $\frac{16}{8}$.
- [ ] Omtrent $1{,}4$ °C per time
  Du har regnet $\frac{20}{14}$. Trekk fra startverdiene: $\frac{20 - 4}{14 - 6}$.

### flervalg-5
- regel: momentan-vekstfart

Du skal finne hvor fort $f$ vokser akkurat når $x = 5$. Hva skal du regne ut?

- [x] Stigningstallet til tangenten i punktet $(5, f(5))$
  Riktig. «Akkurat når» betyr i ett punkt. Det er stigningstallet til tangenten, $f'(5)$.
- [ ] Stigningstallet til linjen mellom $(0, f(0))$ og $(5, f(5))$
  Det gir den gjennomsnittlige vekstfarten fra 0 til 5. I ett punkt bruker du tangenten.
- [ ] Funksjonsverdien $f(5)$
  $f(5)$ er verdien i punktet, ikke hvor fort den endrer seg. Vekstfarten er stigningstallet til tangenten.
- [ ] $\frac{f(5)}{5}$
  Det er verken gjennomsnittlig eller momentan vekstfart. I ett punkt bruker du tangenten.

### flervalg-6
- regel: momentan-vekstfart, gjennomsnittlig-vekstfart

Antall brukere av en app er $f(x) = 200 \cdot 1{,}2^x$ etter $x$ måneder. GeoGebra gir $f'(5) \approx 90{,}7$. Hva betyr det?

- [x] Ved 5 måneder øker antall brukere med omtrent 91 per måned.
  Riktig. $f'(5)$ er den momentane vekstfarten, altså hvor fort antallet øker akkurat da.
- [ ] Etter 5 måneder har appen omtrent 91 brukere.
  Det er funksjonsverdien, og $f(5) \approx 498$. $f'(5)$ sier hvor fort antallet vokser.
- [ ] De første 5 månedene øker antallet i gjennomsnitt med 91 per måned.
  Det er den gjennomsnittlige vekstfarten, og den er omtrent 60. $f'(5)$ gjelder bare i punktet $x = 5$.
- [ ] Antallet øker med 90,7 % per måned.
  Vekstfarten er i brukere per måned, ikke i prosent. Vekstfaktoren 1,2 viser at økningen er 20 % per måned.

### flervalg-7
- regel: momentan-vekstfart, stigningstall

Tangenten til grafen til $f$ i punktet $(3, 40)$ går også gjennom $(5, 52)$. Hva er den momentane vekstfarten for $x = 3$?

- [x] $6$
  Riktig. Stigningstallet til tangenten er $\frac{52 - 40}{5 - 3} = \frac{12}{2} = 6$.
- [ ] Omtrent $13{,}3$
  Du har regnet $\frac{40}{3}$. Den momentane vekstfarten er stigningstallet til tangenten: $\frac{52 - 40}{5 - 3}$.
- [ ] $10{,}4$
  Du har regnet $\frac{52}{5}$. Trekk fra koordinatene til punktet: $\frac{52 - 40}{5 - 3}$.
- [ ] Omtrent $0{,}17$
  Du har delt endringen i $x$ på endringen i $y$. Endringen i $y$ står i telleren: $\frac{12}{2}$.

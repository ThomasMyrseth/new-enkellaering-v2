---
tittel: Lineære funksjoner og stigningstall
rekkefølge: 1
---
En lineær funksjon har en rett linje som graf. Stigningstallet forteller hvor mye funksjonsverdien endrer seg når $x$ øker med 1, og konstantleddet er verdien når $x = 0$.

## Regler
- **Lineær funksjon**: $$f(x) = ax + b$$

  En lineær funksjon har en rett linje som graf. Tallet $a$ foran $x$ er stigningstallet. Det sier hvor mye $f(x)$ endrer seg når $x$ øker med $1$. Tallet $b$ er konstantleddet, som er verdien når $x = 0$.

  Grafen blir rett fordi funksjonen øker like mye for hvert steg. Hvert steg på $1$ til høyre gir $a$ opp eller ned, hele veien.

  Bruk en lineær funksjon når noe har et fast startbeløp og så øker eller minker med like mye per enhet.

  Eksempel: en taxitur koster $50$ kr i startpris og $20$ kr per kilometer. Prisen for $x$ kilometer er

  $$f(x) = 20x + 50$$

  En tur på $5$ km koster $f(5) = 20 \cdot 5 + 50 = 150$ kr.

  Vanlig feil: å tro at $a$ alltid er det første tallet. I $f(x) = 50 + 20x$ er stigningstallet fortsatt $20$, fordi det er tallet som står sammen med $x$.
- **Stigningstall** (to punkter på linjen): $$a = \frac{y_2 - y_1}{x_2 - x_1} = \frac{\Delta y}{\Delta x}$$

  Stigningstallet sier hvor bratt linjen er. Du finner det ved å dele hvor mye linjen går opp, på hvor langt den går til høyre. $(x_1, y_1)$ og $(x_2, y_2)$ er to punkter på linjen. $\Delta$ er den greske bokstaven delta og betyr «endring i».

  Siden linjen er rett, gir alle par av punkter samme svar. Derfor kan du velge de punktene som er enklest å lese av.

  Eksempel: linjen går gjennom $(2, 3)$ og $(6, 11)$.

  $$a = \frac{11 - 3}{6 - 2} = \frac{8}{4} = 2$$

  Linjen stiger $2$ for hvert steg på $1$ til høyre.

  Vanlig feil: å bytte rekkefølge i bare telleren eller bare nevneren. Da får du $\frac{11 - 3}{2 - 6} = -2$, som har feil fortegn. Start med samme punkt både oppe og nede. En annen feil er å dele $\Delta x$ på $\Delta y$.
- **Konstantledd**: $$b = f(0)$$

  Konstantleddet $b$ er funksjonsverdien når $x = 0$. På grafen er det der linjen skjærer $y$-aksen, i punktet $(0, b)$.

  Det følger av formelen: $f(0) = a \cdot 0 + b = b$. Leddet med $x$ blir borte når $x = 0$.

  Eksempel: $f(x) = -2x + 7$ har $b = 7$. Linjen skjærer $y$-aksen i $(0, 7)$.

  Kjenner du stigningstallet og ett punkt, kan du finne $b$ ved regning. Linjen har $a = 2$ og går gjennom $(3, 10)$:

  $$10 = 2 \cdot 3 + b \quad\Rightarrow\quad b = 4$$

  Vanlig feil: å lese av $b$ der linjen skjærer $x$-aksen. $b$ leser du alltid av på $y$-aksen.
- **Gjennomsnittsfart** (strekning $s$ som funksjon av tid $t$): $$\text{gjennomsnittsfart} = \frac{\Delta s}{\Delta t}$$

  Gjennomsnittsfart er hvor langt du har kommet, delt på hvor lang tid det tok. $\Delta s$ er endringen i strekning, og $\Delta t$ er endringen i tid. Den kalles gjennomsnittsfart fordi farten kan variere underveis.

  Enheten blir strekningsenhet per tidsenhet. Kilometer og timer gir kilometer per time, km/h.

  Eksempel: en bil kjører $150$ km på $2$ timer. Gjennomsnittsfarten er $\frac{150}{2} = 75$ km/h.

  Fra en graf: etter $1$ time er strekningen $40$ km, og etter $3$ timer er den $160$ km.

  $$\frac{\Delta s}{\Delta t} = \frac{160 - 40}{3 - 1} = \frac{120}{2} = 60$$

  Gjennomsnittsfarten er $60$ km/h.

  Vanlig feil: å regne i minutter og skrive km/h. Sykler du $30$ km på $20$ minutter, er det $1{,}5$ km per minutt. Gang med $60$ for å få $90$ km/h.

## Nøkkelpunkter
- Stigningstallet er endring per enhet. Ta med enheten når du tolker det, for eksempel liter per minutt eller kilometer per time.

  Stigningstallet forteller hvor mye $y$ endrer seg når $x$ øker med én enhet. Derfor har det en enhet: $y$-enheten per $x$-enhet. Et tall uten enhet sier lite. Med enhet blir det en forklaring.

  Slik tolker du stigningstallet:

  1. Se hvilken enhet som står på $y$-aksen, for eksempel liter.
  2. Se hvilken enhet som står på $x$-aksen, for eksempel minutter.
  3. Si svaret som «$a$ liter per minutt».

  Eksempel: et basseng har $200$ liter vann ved start og $800$ liter etter $30$ minutter.

  $$a = \frac{800 - 200}{30 - 0} = \frac{600}{30} = 20$$

  Det fylles $20$ liter vann per minutt.

  Vanlig feil: å svare bare «$20$», eller å bytte om enhetene til «minutter per liter».
- En synkende linje har negativt stigningstall.

  En linje som går nedover når du leser fra venstre mot høyre, er synkende. Da blir $\Delta y$ negativ mens $\Delta x$ er positiv. Brøken $\frac{\Delta y}{\Delta x}$ blir derfor negativ.

  Et negativt stigningstall betyr at noe minker med like mye hver gang. Jo større tallet er uten fortegn, jo brattere faller linjen.

  Eksempel: et stearinlys er $24$ cm og brenner $3$ cm per time. Høyden etter $t$ timer er

  $$h(t) = -3t + 24$$

  Etter $5$ timer er lyset $24 - 15 = 9$ cm. Det har brent ned etter $8$ timer.

  Tolk det slik: «lyset blir $3$ cm kortere per time».

  Vanlig feil: å telle ruter nedover på grafen og glemme minus, slik at du skriver $a = 3$. Sjekk alltid om linjen stiger eller synker.
- Velg to punkter som ligger langt fra hverandre og nøyaktig på rutenettet.

  Når du leser av punkter på en graf, blir det alltid litt unøyaktig. Ligger punktene nøyaktig der rutenettets linjer krysser, kan du lese dem av helt presist. Ligger de langt fra hverandre, betyr en liten lesefeil mindre for svaret.

  Slik gjør du det:

  1. Finn to punkter der linjen går nøyaktig gjennom et kryss i rutenettet.
  2. Velg dem så langt fra hverandre som mulig.
  3. Regn ut $\frac{\Delta y}{\Delta x}$.

  Eksempel: en linje går gjennom $(0, 1)$ og $(4, 4)$, begge på rutenettet.

  $$a = \frac{4 - 1}{4 - 0} = \frac{3}{4} = 0{,}75$$

  Velger du $(0, 1)$ og punktet der $x = 1$, må du lese av $y = 1{,}75$ midt mellom to linjer. Det er lett å bomme.

  Vanlig feil: å bruke et punkt som bare ser ut til å ligge på rutenettet.
- Konstantleddet er startverdien, altså verdien når $x = 0$.

  Konstantleddet $b$ er verdien når $x = 0$. Er $x$ tid, er $x = 0$ starten. Da er $b$ det du har før noe har skjedd, for eksempel et startbeløp, en startpris eller en starthøyde.

  På grafen finner du startverdien der linjen skjærer $y$-aksen.

  Eksempel: du har $500$ kr på en konto og setter inn $200$ kr hver måned. Beløpet etter $x$ måneder er

  $$f(x) = 200x + 500$$

  Startverdien er $500$ kr.

  Vanlig feil: å lese startverdien fra første rad i en tabell som ikke starter på $0$. Står det $700$ kr etter $1$ måned og $900$ kr etter $2$ måneder, er stigningstallet $200$. Startverdien er da $700 - 200 = 500$ kr, ikke $700$.
- Når grafen viser strekning som funksjon av tid, er stigningstallet farten.

  Når $x$ er tid og $y$ er strekning, er stigningstallet strekning per tid. Det er nettopp farten. En bratt graf betyr høy fart. En vannrett graf betyr at du står stille.

  Er grafen en rett linje, er farten konstant. Består grafen av flere rette stykker, har hvert stykke sin egen fart.

  Eksempel: en tur starter i $(0, 0)$ og er i $(2, 10)$, der $x$ er timer og $y$ er kilometer.

  $$a = \frac{10 - 0}{2 - 0} = 5$$

  Farten er $5$ km/h. Blir grafen vannrett etter det, tar personen en pause.

  Vanlig feil: å lese av $y$-verdien og kalle den farten. $y$-verdien er hvor langt du har kommet. Farten er hvor fort $y$ øker.
- Utforsk hvordan $a$ og $b$ endrer grafen i figuren [Lineær funksjon](kb:10-trinn/funksjoner/figur/lineaer-funksjon).

  Figuren viser grafen til $f(x) = ax + b$ med to glidebrytere. Den ene endrer stigningstallet $a$ fra $-3$ til $3$. Den andre endrer konstantleddet $b$ fra $-5$ til $5$.

  Dra i $a$ og se hva som skjer. Større $a$ gir en brattere linje. Med $a = 0$ blir linjen vannrett. Med negativ $a$ synker linjen. Den gule trekanten viser ett steg til høyre og $a$ steg opp eller ned.

  Dra i $b$. Da flytter linjen seg opp eller ned uten å bli brattere. Punktet på $y$-aksen er alltid $(0, b)$.

  Eksempel: still inn $a = 2$ og $b = -3$. Linjen skal gå gjennom $(0, -3)$ og $(1, -1)$, fordi $f(1) = 2 \cdot 1 - 3 = -1$. Sjekk det i figuren.

  Prøv også dette: finn $a$ og $b$ slik at linjen går gjennom $(2, 5)$. Én løsning er $a = 2$ og $b = 1$.

## Eksamensoppgaver
### eksamen-1: Stigningstallet til en synkende graf
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 1
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 6
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_25
- regel: stigningstall

#### a)
En vanntank tømmes. Grafen som viser antall liter vann i tanken etter $x$ minutter, er en rett linje som går gjennom punktene $(0, 240)$ og $(16, 0)$.

Regn ut stigningstallet, og forklar hva det betyr.

##### Hint
Bruk $a = \frac{y_2 - y_1}{x_2 - x_1}$. Tenk på enhetene: liter på $y$-aksen og minutter på $x$-aksen.

##### Løsning
$$a = \frac{0 - 240}{16 - 0} = \frac{-240}{16} = -15$$
Stigningstallet er $-15$. Tanken tømmes med 15 liter per minutt.

##### Svar
tall: -15

### eksamen-2: Stigningstall og gjennomsnittsfart
- eksamen: 10. trinn vår 2023
- dato: 2023-05-22
- del: 1
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v23_del1.pdf
- side: 8
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_utrinn_V%C3%A5r_23
- regel: stigningstall, gjennomsnittsfart

#### a)
Ole sykler til trening. Grafen som viser hvor mange kilometer $y$ han har syklet etter $x$ timer, er en rett linje gjennom $(0, 0)$ og $(0{,}75;\ 18)$.

Bestem stigningstallet, og forklar sammenhengen mellom stigningstallet og gjennomsnittsfarten til Ole.

##### Hint
Stigningstallet er endringen i kilometer delt på endringen i timer.

##### Løsning
$$a = \frac{18 - 0}{0{,}75 - 0} = 24$$
Stigningstallet er 24 km per time. Det betyr at Ole sykler 24 km hver time, altså er gjennomsnittsfarten 24 km/h. Når grafen viser strekning som funksjon av tid, er stigningstallet lik gjennomsnittsfarten.

##### Svar
tall: 24

## Øvingsoppgaver
### oving-1: Les av en lineær funksjon
- nivå: lett
- regel: lineaer-funksjon, konstantledd

#### a)
Funksjonen $f$ er gitt ved $f(x) = 3x - 2$. Hva er stigningstallet og konstantleddet? Regn ut $f(4)$.

##### Hint
Sammenlign med $f(x) = ax + b$.

##### Løsning
Stigningstallet er $a = 3$ og konstantleddet er $b = -2$.
$$f(4) = 3 \cdot 4 - 2 = 10$$

##### Svar
[stigningstall] tall: 3
[konstantledd] tall: -2
[f(4)] tall: 10

### oving-2: Linjen gjennom to punkter
- nivå: middels
- regel: stigningstall, konstantledd

#### a)
Finn funksjonsuttrykket til den rette linjen som går gjennom $(1, 5)$ og $(4, 14)$.

##### Hint
Finn stigningstallet først. Sett så inn ett av punktene i $y = ax + b$ for å finne $b$.

##### Løsning
$$a = \frac{14 - 5}{4 - 1} = \frac{9}{3} = 3$$
$$5 = 3 \cdot 1 + b \quad\Rightarrow\quad b = 2$$
$$f(x) = 3x + 2$$

##### Svar
uttrykk: 3x + 2

## Flervalg
### flervalg-1
- regel: lineaer-funksjon

En taxitur koster $f(x) = 50 + 20x$ kroner for $x$ kilometer. Hva er stigningstallet?

- [x] $20$
  Riktig. Stigningstallet er tallet som står sammen med $x$. Prisen øker med $20$ kr per kilometer.
- [ ] $50$
  $50$ er konstantleddet, altså startprisen. Stigningstallet er ikke alltid det første tallet, men tallet foran $x$.
- [ ] $70$
  Du har lagt sammen startprisen og prisen per kilometer. Stigningstallet er bare tallet foran $x$: $20$.
- [ ] $2{,}5$
  Du har delt $50$ på $20$. Stigningstallet leser du rett av: det er tallet foran $x$.

### flervalg-2
- regel: lineaer-funksjon

Funksjonen er $f(x) = 20x + 50$. Regn ut $f(5)$.

- [x] $150$
  Riktig. $f(5) = 20 \cdot 5 + 50 = 100 + 50 = 150$.
- [ ] $350$
  Du har regnet $(20 + 50) \cdot 5$. Bare $20$ skal ganges med $5$: $20 \cdot 5 + 50 = 150$.
- [ ] $270$
  Du har byttet om tallene og regnet $50 \cdot 5 + 20$. Det er $20$ som står sammen med $x$.
- [ ] $100$
  Du har glemt konstantleddet. $20 \cdot 5 = 100$, og så kommer $+50$.

### flervalg-3
- regel: stigningstall

En rett linje går gjennom $(2, 3)$ og $(6, 11)$. Hva er stigningstallet?

- [x] $2$
  Riktig. $a = \frac{11 - 3}{6 - 2} = \frac{8}{4} = 2$.
- [ ] $-2$
  Du har byttet rekkefølge bare i nevneren: $\frac{11 - 3}{2 - 6}$. Start med samme punkt både oppe og nede.
- [ ] $0{,}5$
  Du har delt $\Delta x$ på $\Delta y$: $\frac{4}{8}$. Stigningstallet er $\frac{\Delta y}{\Delta x} = \frac{8}{4}$.
- [ ] $8$
  $8$ er bare endringen i $y$. Du må dele på endringen i $x$, som er $4$.

### flervalg-4
- regel: stigningstall

En rett linje går gjennom $(0, 30)$ og $(5, 10)$. Hva er stigningstallet?

- [x] $-4$
  Riktig. $a = \frac{10 - 30}{5 - 0} = \frac{-20}{5} = -4$. Linjen synker, så stigningstallet er negativt.
- [ ] $4$
  Du har glemt minus. $y$ går ned fra $30$ til $10$, så $\Delta y = -20$, og linjen er synkende.
- [ ] $-0{,}25$
  Du har delt $\Delta x$ på $\Delta y$: $\frac{5}{-20}$. Riktig er $\frac{\Delta y}{\Delta x} = \frac{-20}{5}$.
- [ ] $-20$
  $-20$ er bare endringen i $y$. Del på endringen i $x$, som er $5$.

### flervalg-5
- regel: konstantledd

En rett linje har stigningstall $3$ og går gjennom $(2, 11)$. Hva er konstantleddet $b$?

- [x] $5$
  Riktig. $11 = 3 \cdot 2 + b$ gir $b = 11 - 6 = 5$.
- [ ] $11$
  $11$ er $y$-verdien når $x = 2$. Konstantleddet er verdien når $x = 0$.
- [ ] $17$
  Du har lagt til $6$ i stedet for å trekke fra. $11 = 6 + b$ gir $b = 5$.
- [ ] $9$
  Du har trukket fra $x = 2$. Du må trekke fra $a \cdot x = 3 \cdot 2 = 6$.

### flervalg-6
- regel: konstantledd

Du setter inn like mye på en konto hver måned. Etter $1$ måned er det $700$ kr på kontoen, og etter $2$ måneder er det $900$ kr. Hva var startbeløpet?

- [x] $500$ kr
  Riktig. Kontoen øker med $200$ kr per måned. Startbeløpet er verdien når $x = 0$: $700 - 200 = 500$ kr.
- [ ] $700$ kr
  $700$ kr er beløpet etter $1$ måned. Tabellen starter ikke på $x = 0$, så du må gå ett steg tilbake.
- [ ] $200$ kr
  $200$ kr er stigningstallet, altså hvor mye kontoen øker per måned.
- [ ] $1100$ kr
  Du har gått ett steg feil vei. $900 + 200 = 1100$ er beløpet etter $3$ måneder.

### flervalg-7
- regel: gjennomsnittsfart

Mia sykler $30$ km på $20$ minutter. Hva er gjennomsnittsfarten i km/h?

- [x] $90$ km/h
  Riktig. $\frac{30}{20} = 1{,}5$ km per minutt. En time har $60$ minutter: $1{,}5 \cdot 60 = 90$ km/h.
- [ ] $1{,}5$ km/h
  $1{,}5$ er km per minutt, ikke per time. Gang med $60$ for å få km/h.
- [ ] $10$ km/h
  Du har regnet $30 \cdot \frac{20}{60}$. Fart er strekning delt på tid: $\frac{30}{\frac{1}{3}} = 90$ km/h.
- [ ] $0{,}67$ km/h
  Du har delt tiden på strekningen: $\frac{20}{30}$. Fart er $\frac{\Delta s}{\Delta t}$.

### flervalg-8
- regel: gjennomsnittsfart

En graf viser strekning som funksjon av tid. Etter $1$ time er strekningen $40$ km, og etter $3$ timer er den $160$ km. Hva er gjennomsnittsfarten mellom de to tidspunktene?

- [x] $60$ km/h
  Riktig. $\frac{\Delta s}{\Delta t} = \frac{160 - 40}{3 - 1} = \frac{120}{2} = 60$ km/h.
- [ ] $53{,}3$ km/h
  Du har regnet $\frac{160}{3}$. Det er farten fra start. Mellom de to tidspunktene er $\Delta s = 120$ og $\Delta t = 2$.
- [ ] $120$ km/h
  $120$ km er strekningen. Du må dele på tiden, $2$ timer.
- [ ] $80$ km/h
  Du har delt $160$ på $2$. Bruk endringen i strekning, $160 - 40 = 120$ km.

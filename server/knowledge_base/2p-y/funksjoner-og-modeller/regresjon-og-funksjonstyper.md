---
tittel: Regresjon og funksjonstyper
rekkefølge: 2
---
Regresjon gir en funksjon som passer best mulig til en tabell med data. Du velger funksjonstype ut fra hvordan dataene vokser, og bruker et digitalt verktøy til å finne konstantene.

## Regler
- **Lineær funksjon** (lik økning per enhet, RegLin): $$f(x) = ax + b$$

  En lineær funksjon passer når $y$ øker eller synker med omtrent like mye for hver enhet av $x$. $a$ er stigningstallet, altså endringen per enhet. $b$ er konstantleddet, verdien når $x = 0$.

  Regresjon finner linjen som passer best til punktene, også når de ikke ligger nøyaktig på en linje. I GeoGebra legger du dataene inn i regnearket, lager en liste med punkter og bruker RegLin på listen.

  Eksempel: en løper har løpt til sammen 12, 19, 27 og 34 km etter 1, 2, 3 og 4 uker. Differansene er 7, 8 og 7, altså omtrent like. RegLin gir

  $$f(x) = 7{,}4x + 4{,}5$$

  Løperen legger i gjennomsnitt til omtrent 7,4 km per uke.

  Vanlig feil: å velge lineær modell bare fordi den er enkel. Sjekk først at differansene er omtrent like.
- **Eksponentiell funksjon** (lik prosentvis økning, RegEksp): $$f(x) = a \cdot b^x$$

  En eksponentiell funksjon passer når $y$ endrer seg med omtrent samme prosent for hver enhet av $x$. $a$ er startverdien, og $b$ er vekstfaktoren. Er $b = 1{,}08$, vokser størrelsen med 8 % per enhet.

  RegEksp finner de verdiene av $a$ og $b$ som passer best til dataene. Du bruker den på samme måte som RegLin.

  Eksempel: en bakteriekultur har 500, 740, 1095 og 1621 bakterier etter 0, 1, 2 og 3 timer. Forholdene mellom tallene som følger etter hverandre, er omtrent $1{,}48$ hver gang. RegEksp gir

  $$f(x) = 500 \cdot 1{,}48^x$$

  Antall bakterier øker med omtrent 48 % per time.

  Vanlig feil: å lese $b$ som prosenten. $b = 1{,}48$ betyr 48 % økning, ikke 1,48 %. Og $b = 0{,}9$ betyr 10 % nedgang per enhet.
- **Potensfunksjon** (RegPot): $$f(x) = a \cdot x^b$$

  I en potensfunksjon står $x$ i grunntallet og konstanten $b$ i eksponenten. Det er motsatt av en eksponentiell funksjon, der $x$ står i eksponenten. $a$ er funksjonsverdien når $x = 1$.

  Formen på grafen avhenger av $b$. Er $b > 1$, vokser grafen fortere og fortere. Er $b$ mellom 0 og 1, vokser den stadig langsommere. Er $b$ negativ, synker grafen. Med $b > 0$ er $f(0) = 0$, så grafen starter i origo.

  Potensfunksjoner dukker opp når en størrelse henger sammen med en annen gjennom areal, volum eller kvadratrot.

  Eksempel: punktene $(1, 3)$, $(2, 12)$, $(3, 27)$ og $(4, 48)$ gir med RegPot

  $$f(x) = 3 \cdot x^2$$

  Sjekk: $3 \cdot 4^2 = 48$.

  Vanlig feil: å blande $a \cdot x^b$ og $a \cdot b^x$. Se hvor $x$ står. Husk også at RegPot bare virker når alle $x$- og $y$-verdiene er positive.
- **Omvendt proporsjonalitet** er en potensfunksjon med $b = -1$: $$f(x) = a \cdot x^{-1} = \frac{a}{x}$$

  En potensfunksjon med eksponent $-1$ er det samme som omvendt proporsjonalitet. Det følger av potensregelen $x^{-1} = \frac{1}{x}$. Da er $a \cdot x^{-1} = \frac{a}{x}$, og $a$ er det konstante produktet $x \cdot y$.

  Derfor kan du bruke RegPot på data som ser omvendt proporsjonale ut. Gir regresjonen en eksponent nær $-1$, tyder det på omvendt proporsjonalitet.

  Eksempel: 6000 kroner deles likt på $x$ personer. Punktene $(2, 3000)$, $(3, 2000)$, $(4, 1500)$ og $(6, 1000)$ gir med RegPot

  $$f(x) = 6000 \cdot x^{-1} = \frac{6000}{x}$$

  Sjekk: $x \cdot y = 6000$ for alle punktene.

  Med ekte data får du sjelden nøyaktig $-1$. Får du for eksempel $-0{,}98$, kan du runde til $-1$ hvis situasjonen tilsier omvendt proporsjonalitet.

  Vanlig feil: å lese $a \cdot x^{-1}$ som $-a \cdot x$. Den negative eksponenten betyr «del på», ikke «minus».

## Nøkkelpunkter
- Like differanser mellom $y$-verdiene tyder på lineær vekst. Like forhold tyder på eksponentiell vekst.

  Når $x$-verdiene øker med like mye, kan du se på $y$-verdiene for å velge modell. Like differanser betyr at det kommer like mye til hver gang. Det er lineær vekst. Like forhold betyr at verdien ganges med det samme tallet hver gang. Det er eksponentiell vekst.

  Slik gjør du det. Regn ut differansene $y_2 - y_1$, $y_3 - y_2$ og så videre. Regn ut forholdene $\frac{y_2}{y_1}$, $\frac{y_3}{y_2}$ og så videre. Se hvilke av dem som er omtrent like.

  Eksempel: tabellen har $y$-verdiene 2000, 2160, 2333 og 2519 for $x = 0, 1, 2, 3$. Differansene er 160, 173 og 186, og de øker. Forholdene er

  $$\frac{2160}{2000} = 1{,}08 \qquad \frac{2333}{2160} \approx 1{,}08 \qquad \frac{2519}{2333} \approx 1{,}08$$

  Forholdene er like, så en eksponentiell modell med $b = 1{,}08$ passer.

  Vanlig feil: å velge eksponentiell modell bare fordi tallene vokser. Begge typer vokser. Pass også på at $x$-verdiene har like store sprang før du sammenligner.
- En potensfunksjon med $0 < b < 1$ vokser stadig langsommere, men uten tak.

  Når eksponenten $b$ ligger mellom 0 og 1, vokser $a \cdot x^b$ hele tiden, men økningen per enhet blir mindre og mindre. Grafen bøyer seg flatere og flatere. Likevel finnes det ikke noe tak. Blir $x$ stor nok, passerer funksjonen ethvert tall.

  Det vanligste eksempelet er kvadratroten, $x^{0{,}5} = \sqrt{x}$. Fra $x = 1$ til $x = 4$ øker $\sqrt{x}$ med 1. Fra $x = 4$ til $x = 9$ øker den også med 1, og fra 9 til 16 likeså. Det trengs stadig større sprang i $x$ for hver økning. Men $\sqrt{10\,000} = 100$ og $\sqrt{1\,000\,000} = 1000$, så funksjonen vokser fortsatt.

  Eksempel: $f(x) = 50 \cdot x^{0{,}5}$ gir

  $$f(4) = 100 \qquad f(16) = 200 \qquad f(100) = 500$$

  Vanlig feil: å si at grafen flater ut mot en grense. Det stemmer ikke for en potensfunksjon. Den vokser sakte, men uten grense.
- Skriv funksjonen med de avrundede tallene du bruker videre, og nevn verktøyet, for eksempel «RegPot i GeoGebra».

  Regresjon gir ofte tall med mange desimaler. Skriv funksjonen med de avrundede tallene du faktisk bruker videre. Da kan leseren regne etter og få samme svar som deg. Nevn også verktøyet og kommandoen du brukte.

  Slik gjør du det. Legg dataene inn i regnearket i GeoGebra, og bruk regresjonskommandoen. Skriv av funksjonen med passe mange desimaler. Skriv en setning som «Jeg brukte RegEksp i GeoGebra og fikk ...».

  Eksempel: GeoGebra gir $f(x) = 2{,}4917 \cdot 1{,}0832^x$. Skriv $f(x) = 2{,}49 \cdot 1{,}083^x$, og bruk denne videre.

  Rund vekstfaktoren med flere desimaler enn startverdien. En liten endring i $b$ gir stor forskjell når $x$ er stor:

  $$1{,}08^{30} \approx 10{,}1 \qquad 1{,}083^{30} \approx 10{,}9$$

  Vanlig feil: å runde av vekstfaktoren til for få desimaler, eller å bruke ett sett med tall i formelen og et annet i utregningene.
- Vurder modellen: passer den godt til punktene, og gir den rimelige svar utenfor tabellen?

  En regresjon gir alltid en funksjon, også når den passer dårlig. Derfor må du vurdere den. Spør deg to ting: ligger punktene nær grafen? Og gir modellen rimelige svar utenfor tabellen?

  Slik gjør du det. Tegn punktene og grafen i samme koordinatsystem. Se om punktene ligger tett rundt grafen, eller om de bøyer av på en systematisk måte. Regn ut modellen for en $x$ langt utenfor dataene, og vurder om svaret kan stemme.

  Eksempel: en lineær modell for vekten til et barn er $f(x) = 0{,}6x + 3{,}5$ kg, der $x$ er alder i måneder. Den kan passe fint det første året. For 20 år, altså $x = 240$, gir den

  $$f(240) = 0{,}6 \cdot 240 + 3{,}5 = 147{,}5$$

  Det er urimelig mye. Modellen gjelder bare for de første månedene.

  Vanlig feil: å stole blindt på modellen langt utenfor dataene. Skriv en kort vurdering med ord, også når modellen passer godt.

## Eksamensoppgaver
### eksamen-2: Porsjoner frukt og grønt
- eksamen: 2P-Y vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 7
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v23-LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/2PY_2023_v%C3%A5r_L%C3%98SNING_LK20
- regel: potensfunksjon

#### a)
En skole registrerer hvor mange porsjoner frukt og grønt elevene har spist til sammen.

| Uke | 1 | 4 | 9 | 16 | 25 |
|---|---|---|---|---|---|
| Porsjoner | 1010 | 1990 | 3020 | 3980 | 5010 |

Bestem en modell på formen $P(x) = a \cdot x^b$.

##### Hint
Legg punktene inn i regnearket i GeoGebra og bruk RegPot.

##### Løsning
RegPot gir
$$P(x) \approx 1007 \cdot x^{0{,}497}$$
Det er nesten $1000 \cdot x^{0{,}5} = 1000\sqrt{x}$.

#### b)
Bestem stigningstallet til linjen gjennom $(1, P(1))$ og $(16, P(16))$. Gi en praktisk tolkning.

##### Hint
Regn ut $P(1)$ og $P(16)$ med modellen.

##### Løsning
$P(1) \approx 1007$ og $P(16) \approx 3995$.
$$a = \frac{3995 - 1007}{16 - 1} \approx 199$$
Fra uke 1 til uke 16 økte antall registrerte porsjoner med omtrent 200 per uke i gjennomsnitt.

#### c)
Bestem stigningstallet til tangenten i punktet $(4, P(4))$. Gi en praktisk tolkning.

##### Hint
Bruk verktøyet «Tangent» i GeoGebra, eller regn ut $P'(4)$ med CAS.

##### Løsning
Tangenten i $(4, P(4))$ har stigningstall omtrent 250. I uke 4 økte antall registrerte porsjoner med omtrent 250 per uke.

## Øvingsoppgaver
### oving-2: Lineær eller eksponentiell?
- nivå: middels
- regel: eksponentiell-funksjon, lineaer-funksjon

#### a)
Tabellen viser antall brukere av en app.

| År | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Brukere | 1200 | 1320 | 1452 | 1597 | 1757 |

Avgjør om en lineær eller en eksponentiell modell passer best. Lag modellen, og bruk den til å anslå antall brukere etter 10 år.

##### Hint
Regn ut differansene og forholdene mellom påfølgende år.

##### Løsning
Differansene er 120, 132, 145 og 160, som ikke er like. Forholdene er $\frac{1320}{1200} = 1{,}10$, $\frac{1452}{1320} = 1{,}10$ og så videre, som er like. En eksponentiell modell passer best:
$$B(x) = 1200 \cdot 1{,}1^x$$
$$B(10) = 1200 \cdot 1{,}1^{10} \approx 3112$$
Modellen gir omtrent 3100 brukere etter 10 år, hvis veksten fortsetter likt.

##### Svar
[modell] uttrykk: 1200*1,1^x
[brukere etter 10 år] tall: 3112 ± 20

## Flervalg
### flervalg-1
- regel: lineaer-funksjon

For $x = 0, 1, 2, 3$ har fire tabeller disse $y$-verdiene. Hvilken passer best med en lineær modell?

- [x] 10, 15, 20, 25
  Riktig. Differansene er 5, 5 og 5. Lik økning per enhet betyr lineær modell.
- [ ] 10, 15, 22,5, 33,75
  Differansene er 5, 7,5 og 11,25. Forholdet er $1{,}5$ hver gang, så her passer en eksponentiell modell.
- [ ] 10, 20, 40, 80
  Tallene dobles hver gang. Lik prosentvis økning betyr eksponentiell modell, ikke lineær.
- [ ] 10, 11, 14, 19
  Differansene er 1, 3 og 5. De er ikke like, så en lineær modell passer dårlig.

### flervalg-2
- regel: lineaer-funksjon

RegLin gir $f(x) = 7{,}4x + 4{,}5$ for hvor mange km en løper har løpt til sammen etter $x$ uker. Hva betyr $7{,}4$?

- [x] Løperen legger til omtrent 7,4 km per uke.
  Riktig. $7{,}4$ er stigningstallet, altså økningen per uke.
- [ ] Løperen hadde løpt 7,4 km ved start.
  Verdien ved start er konstantleddet, $f(0) = 4{,}5$. $7{,}4$ er økningen per uke.
- [ ] Distansen øker med 7,4 % per uke.
  Stigningstallet er en økning i km, ikke i prosent. En lineær modell legger til like mange km hver uke.
- [ ] Løperen har løpt 7,4 km etter én uke.
  Etter én uke er $f(1) = 7{,}4 + 4{,}5 = 11{,}9$ km. $7{,}4$ er økningen per uke.

### flervalg-3
- regel: eksponentiell-funksjon

En tabell har verdiene 500, 600, 720 og 864 for $x = 0, 1, 2, 3$. Hvilken modell passer?

- [x] $f(x) = 500 \cdot 1{,}2^x$
  Riktig. Forholdet er $\frac{600}{500} = \frac{720}{600} = \frac{864}{720} = 1{,}2$ hver gang, og startverdien er 500.
- [ ] $f(x) = 500 \cdot 0{,}2^x$
  Du har brukt prosenten i stedet for vekstfaktoren. 20 % økning gir $b = 1{,}2$.
- [ ] $f(x) = 100x + 500$
  Den passer bare for de to første verdiene. Differansene er 100, 120 og 144, så veksten er ikke lineær.
- [ ] $f(x) = 1{,}2 \cdot 500^x$
  Du har byttet om $a$ og $b$. Startverdien står foran, og vekstfaktoren står i potensen: $500 \cdot 1{,}2^x$.

### flervalg-4
- regel: eksponentiell-funksjon

RegEksp gir $f(x) = 2000 \cdot 0{,}9^x$. Hva forteller $0{,}9$?

- [x] Størrelsen synker med 10 % per enhet.
  Riktig. $(0{,}9 - 1) \cdot 100\,\% = -10\,\%$.
- [ ] Størrelsen synker med 90 % per enhet.
  90 % er det som er igjen, ikke det som forsvinner. Nedgangen er $100\,\% - 90\,\% = 10\,\%$.
- [ ] Størrelsen synker med 0,9 % per enhet.
  $0{,}9$ er vekstfaktoren, ikke prosenten. Nedgangen er $(1 - 0{,}9) \cdot 100\,\% = 10\,\%$.
- [ ] Størrelsen øker med 10 % per enhet.
  En økning på 10 % gir $b = 1{,}1$. Når $b$ er mindre enn 1, synker størrelsen.

### flervalg-5
- regel: potensfunksjon

Hvilken funksjon er en potensfunksjon?

- [x] $f(x) = 3x^2$
  Riktig. Formen er $a \cdot x^b$ med $a = 3$ og $b = 2$. $x$ står i grunntallet.
- [ ] $f(x) = 3 \cdot 2^x$
  Her står $x$ i eksponenten. Det er en eksponentiell funksjon, $a \cdot b^x$.
- [ ] $f(x) = 2x + 3$
  Det er en lineær funksjon, $ax + b$. En potensfunksjon har $x$ opphøyd i en konstant.
- [ ] $f(x) = 3 + x^2$
  Her er 3 lagt til, ikke ganget med. En potensfunksjon har formen $a \cdot x^b$.

### flervalg-6
- regel: potensfunksjon

Gitt $f(x) = 2x^3$. Hva er $f(3)$?

- [x] $54$
  Riktig. $f(3) = 2 \cdot 3^3 = 2 \cdot 27 = 54$.
- [ ] $18$
  Du har regnet $2 \cdot 3 \cdot 3$. $3^3$ betyr $3 \cdot 3 \cdot 3 = 27$.
- [ ] $216$
  Du har regnet $(2 \cdot 3)^3$. Eksponenten hører bare til $x$: $2 \cdot 3^3$.
- [ ] $16$
  Du har regnet $2 \cdot 2^3$ og byttet om $x$ og eksponenten. I $a \cdot x^b$ setter du inn for $x$: $2 \cdot 3^3$.

### flervalg-7
- regel: omvendt-proporsjonalitet, potensfunksjon

RegPot gir $f(x) = 6000 \cdot x^{-1}$. Hva er $f(4)$?

- [x] $1500$
  Riktig. $x^{-1} = \frac{1}{x}$, så $f(4) = \frac{6000}{4} = 1500$.
- [ ] $-24\,000$
  Du har lest $6000 \cdot x^{-1}$ som $-6000x$. Den negative eksponenten betyr «del på», ikke «minus».
- [ ] $24\,000$
  Du har oversett minustegnet i eksponenten. $x^{-1}$ betyr $\frac{1}{x}$, så du deler: $\frac{6000}{4}$.
- [ ] $-1500$
  Den negative eksponenten gjør ikke svaret negativt. $4^{-1} = \frac{1}{4}$, så $f(4) = 1500$.

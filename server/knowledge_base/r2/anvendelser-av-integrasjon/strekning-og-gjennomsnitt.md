---
tittel: Strekning, samlet endring og gjennomsnitt
rekkefølge: 2
---
Når vi kjenner farten eller vekstfarten, gir integralet den samlede endringen. Delt på lengden av intervallet gir det gjennomsnittsverdien.

## Regler
- **Strekning fra fart**: $$s = \int_a^b v(t)\,dt$$

  Farten $v(t)$ er den deriverte av posisjonen $s(t)$. Integralet av farten gir derfor endringen i posisjon fra $t = a$ til $t = b$. Det følger av analysens fundamentalteorem: $\int_a^b v(t)\,dt = s(b) - s(a)$.

  Intuisjonen: over et kort tidsrom $\Delta t$ er strekningen omtrent $v(t) \cdot \Delta t$. Summerer du alle bitene, får du integralet. Enhetene stemmer også: m/s ganger s gir meter.

  Eksempel: $v(t) = 3t^2 + 2$ (m/s) gir strekningen de to første sekundene:

  $$s = \int_0^2 \left(3t^2 + 2\right)dt = \Big[t^3 + 2t\Big]_0^2 = 12$$

  Gjenstanden beveger seg 12 meter.

  Vanlig feil: å glemme at negativ fart trekkes fra. For $v(t) = 2t - 2$ på $[0, 2]$ er integralet $0$. Gjenstanden går 1 meter bakover og 1 meter fram igjen, så den samlede strekningen er 2 meter.
- **Akselerasjon**: $$a(t) = v'(t)$$

  Akselerasjonen er hvor fort farten endrer seg, målt i m/s². Den deriverte er den momentane vekstfarten, så akselerasjonen er den deriverte av farten. Siden $v = s'$, er også $a = s''$.

  Er $a(t) > 0$, øker farten. Er $a(t) < 0$, avtar farten. Bruk regelen når du skal finne når farten øker, avtar eller er størst.

  Eksempel: $v(t) = 20 - 20e^{-0{,}5t}$ gir

  $$a(t) = v'(t) = 20 \cdot 0{,}5e^{-0{,}5t} = 10e^{-0{,}5t}$$

  Ved start er $a(0) = 10$ m/s². Akselerasjonen er alltid positiv, så farten øker hele tiden, men stadig langsommere.

  Vanlig feil: å glemme kjerneregelen. Den deriverte av $e^{kt}$ er $k \cdot e^{kt}$, så faktoren $-0{,}5$ må med.
- **Gjennomsnittsverdi** av $f$ på $[a, b]$: $$\bar{f} = \frac{1}{b - a}\int_a^b f(x)\,dx$$

  Gjennomsnittsverdien er den konstante høyden som gir samme areal som grafen til $f$ over $[a, b]$. Et rektangel med bredde $b - a$ og høyde $\bar{f}$ har altså samme areal som integralet. Det ligner vanlig gjennomsnitt: summen av verdiene delt på hvor mange de er. Her er summen et integral, og «antallet» er lengden $b - a$.

  Bruk regelen for gjennomsnittlig fart, temperatur, effekt og lignende over et tidsrom.

  Eksempel: $f(x) = x^2$ på $[0, 3]$:

  $$\bar{f} = \frac{1}{3}\int_0^3 x^2\,dx = \frac{1}{3} \cdot 9 = 3$$

  Vanlig feil: å ta gjennomsnittet av endepunktene. Her gir $\frac{f(0) + f(3)}{2} = 4{,}5$, som er feil. Det stemmer bare når $f$ er lineær.

## Nøkkelpunkter
- Akselerasjon null betyr at farten har et toppunkt eller bunnpunkt. Tolk hva det betyr i situasjonen.

  Siden $a(t) = v'(t)$, er $a(t) = 0$ det samme som at farten har et stasjonært punkt. Der går farten fra å øke til å avta, eller omvendt.

  Slik gjør du det:

  1. Finn $v'(t)$ og løs $v'(t) = 0$.
  2. Sjekk fortegnet til $v'$ på hver side, så du vet om det er toppunkt eller bunnpunkt.
  3. Regn ut farten i punktet.
  4. Skriv en setning med enheter om hva det betyr.

  Eksempel: $v(t) = 6t - t^2$ (m/s) for $t \in [0, 6]$. Da er $a(t) = 6 - 2t = 0$ for $t = 3$. Akselerasjonen er positiv før og negativ etter, så $v(3) = 9$ er størst. Etter 3 sekunder har gjenstanden sin største fart, 9 m/s. Deretter bremser den.

  Vanlig feil: å tro at gjenstanden står stille når $a = 0$. Den står stille når $v = 0$.
- Gjennomsnittsfart er tilbakelagt strekning delt på tiden, ikke gjennomsnittet av start- og sluttfarten.

  Gjennomsnittsfarten er gjennomsnittsverdien av $v$:

  $$\bar{v} = \frac{1}{b - a}\int_a^b v(t)\,dt = \frac{s}{b - a}$$

  Gjennomsnittet av start- og sluttfarten gir bare samme svar når farten endrer seg lineært. Ellers bruker gjenstanden mer tid på noen farter enn andre.

  Slik gjør du det: regn ut strekningen med integralet, og del på tiden.

  Eksempel: $v(t) = 3t^2$ (m/s) for $t \in [0, 2]$. Strekningen er $\int_0^2 3t^2\,dt = 8$ meter, så $\bar{v} = \frac{8}{2} = 4$ m/s. Start- og sluttfarten er $0$ og $12$, og gjennomsnittet av dem er $6$ m/s. Det er feil.
- «De første 200 meterne»: finn først tiden $T$ der $\int_0^T v(t)\,dt = 200$.

  Her er intervallet gitt som en strekning, ikke som en tid. Du må derfor finne ut hvor lang tid det tar å tilbakelegge strekningen. Den øvre grensen $T$ er den ukjente i likningen.

  Slik gjør du det:

  1. Sett opp $\int_0^T v(t)\,dt$ lik strekningen.
  2. Løs for $T$, med CAS i Del 2.
  3. Gjennomsnittsfarten er strekningen delt på $T$.

  Eksempel: $v(t) = 2t + 5$ (m/s). Finn gjennomsnittsfarten de første 50 meterne.

  $$\int_0^T (2t + 5)\,dt = T^2 + 5T = 50 \quad\Rightarrow\quad T = 5$$

  Den negative løsningen $T = -10$ forkaster du. Gjennomsnittsfarten er $\frac{50}{5} = 10$ m/s.

  Vanlig feil: å sette inn $t = 200$, eller å dele på 200 sekunder.
- Bruk CAS på del 2, men skriv opp integralet du regner ut.

  Sensor gir poeng for metoden, ikke bare for tallet. Et svar uten oppsett viser ikke hva du har regnet ut. Da er det vanskelig å gi poeng hvis tallet er feil.

  Slik gjør du det:

  1. Skriv integralet med funksjon og grenser.
  2. Regn det ut i CAS, og ta med CAS-utskriften.
  3. Skriv svaret med enhet og en setning om hva det betyr.

  Eksempel: farten er $v(t) = 8\left(1 - e^{-0{,}5t}\right)$ m/s. Strekningen de fire første sekundene er

  $$s = \int_0^4 8\left(1 - e^{-0{,}5t}\right)dt \approx 18{,}2$$

  Gjenstanden beveger seg omtrent 18 meter de fire første sekundene.

## Eksamensoppgaver
### eksamen-3: En hare på flukt
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING
- regel: akselerasjon, strekning-fra-fart, gjennomsnittsverdi

#### a)
Farten til en hare som løper fra en rev, er
$$v(t) = 7{,}5 - 15e^{-4t} + 7{,}5e^{-0{,}1t}$$
der $v$ er målt i meter per sekund og $t$ i sekunder etter at haren starter. Når er akselerasjonen null, og hva forteller det?

##### Hint
Løs $v'(t) = 0$ med CAS, og se på $v$ der.

##### Løsning
$$v'(t) = 60e^{-4t} - 0{,}75e^{-0{,}1t} = 0 \quad\Rightarrow\quad t \approx 1{,}12$$
$$v(1{,}12) \approx 14{,}0$$
Etter omtrent 1,1 sekunder slutter haren å øke farten. Da har den sin største fart, omtrent 14 m/s. Deretter avtar farten.

#### b)
Hvor langt løper haren de første 7 sekundene?

##### Hint
Strekningen er integralet av farten.

##### Løsning
$$s = \int_0^7 v(t)\,dt \approx 86{,}5$$
Haren løper omtrent 87 meter.

##### Svar
tall: 86,5 ± 0,5

#### c)
Bestem gjennomsnittsfarten til haren de første 200 meterne.

##### Hint
Finn $T$ slik at $\int_0^T v(t)\,dt = 200$.

##### Løsning
$$\int_0^T v(t)\,dt = 200 \quad\Rightarrow\quad T \approx 18{,}7$$
$$\bar{v} = \frac{200}{18{,}7} \approx 10{,}7$$
Gjennomsnittsfarten er omtrent 10,7 m/s.

##### Svar
tall: 10,7 ± 0,05

## Øvingsoppgaver
### oving-3: Gjennomsnittsverdi av sinus
- nivå: middels
- regel: gjennomsnittsverdi

#### a)
Finn gjennomsnittsverdien av $f(x) = \sin x$ på $[0, \pi]$.

##### Hint
$\bar{f} = \frac{1}{\pi}\int_0^{\pi} \sin x\,dx$.

##### Løsning
$$\bar{f} = \frac{1}{\pi}\Big[-\cos x\Big]_0^{\pi} = \frac{1}{\pi}(1 + 1) = \frac{2}{\pi} \approx 0{,}64$$

##### Svar
uttrykk: 2/pi

## Flervalg
### flervalg-1
- regel: strekning-fra-fart

Farten er $v(t) = 2t + 3$ (m/s). Hvor langt beveger gjenstanden seg fra $t = 0$ til $t = 4$?

- [x] $28$ m
  Riktig. $\int_0^4 (2t + 3)\,dt = \Big[t^2 + 3t\Big]_0^4 = 16 + 12 = 28$.
- [ ] $11$ m
  Det er farten $v(4)$. Strekningen er integralet av farten, ikke farten i sluttpunktet.
- [ ] $2$ m
  Det er akselerasjonen $v'(t) = 2$. Du har derivert i stedet for å integrere.
- [ ] $16$ m
  Du har glemt leddet $3$. Det gir $3t$ i den antideriverte.

### flervalg-2
- regel: strekning-fra-fart

Farten er $v(t) = t - 2$ (m/s) for $t \in [0, 4]$. Hvor lang strekning tilbakelegger gjenstanden til sammen?

- [x] $4$ m
  Riktig. Farten er negativ på $[0, 2]$ og positiv på $[2, 4]$. Hver del gir 2 m, så strekningen er $2 + 2 = 4$ m.
- [ ] $0$ m
  Det er endringen i posisjon. Gjenstanden går 2 m bakover og 2 m fram igjen. Del opp der $v = 0$ og legg sammen tallverdiene.
- [ ] $2$ m
  Du har bare tatt med den ene delen. Både turen bakover og turen fram teller.
- [ ] $8$ m
  Du har glemt leddet $-2$ og integrert $t$. Integrer hele farten $t - 2$.

### flervalg-3
- regel: akselerasjon

Farten er $v(t) = 30 - 30e^{-0{,}2t}$ (m/s). Hva er akselerasjonen ved start?

- [x] $6$ m/s²
  Riktig. $a(t) = v'(t) = 30 \cdot 0{,}2e^{-0{,}2t} = 6e^{-0{,}2t}$, så $a(0) = 6$.
- [ ] $30$ m/s²
  Du har glemt den indre deriverte $-0{,}2$. Den deriverte av $e^{kt}$ er $k e^{kt}$.
- [ ] $-6$ m/s²
  Fortegnsfeil. $-30 \cdot (-0{,}2) = 6$, så akselerasjonen er positiv.
- [ ] $0$ m/s²
  Det er farten ved start, $v(0) = 0$. Akselerasjonen er $v'(0)$.

### flervalg-4
- regel: akselerasjon

Farten er $v(t) = -t^2 + 6t$ (m/s) for $t \in [0, 6]$. Når er farten størst?

- [x] Ved $t = 3$
  Riktig. $a(t) = -2t + 6 = 0$ gir $t = 3$. Akselerasjonen skifter fra positiv til negativ der, så farten har et toppunkt.
- [ ] Ved $t = 6$
  Der er $v = 0$, og gjenstanden står stille. Farten er størst der akselerasjonen er null.
- [ ] Ved $t = 0$
  Der er farten 0. Farten øker så lenge $a(t) > 0$, altså fram til $t = 3$.
- [ ] Ved $t = 9$
  $9$ er den største farten $v(3)$ i m/s, ikke tidspunktet. Og $t = 9$ ligger utenfor intervallet.

### flervalg-5
- regel: gjennomsnittsverdi

Hva er gjennomsnittsverdien av $f(x) = 3x^2$ på $[0, 2]$?

- [x] $4$
  Riktig. $\frac{1}{2 - 0}\int_0^2 3x^2\,dx = \frac{1}{2} \cdot 8 = 4$.
- [ ] $6$
  Du har tatt gjennomsnittet av endepunktene, $\frac{0 + 12}{2}$. Det stemmer bare når $f$ er lineær.
- [ ] $8$
  Du har glemt å dele på lengden av intervallet, $b - a = 2$.
- [ ] $3$
  Det er $f(1)$, verdien i midtpunktet. Gjennomsnittsverdien er $\frac{1}{b - a}\int_a^b f(x)\,dx$.

### flervalg-6
- regel: gjennomsnittsverdi

En bil starter fra ro og kjører 200 m på 20 s. Etter 20 s er farten 16 m/s. Hva er gjennomsnittsfarten?

- [x] $10$ m/s
  Riktig. Gjennomsnittsfarten er strekningen delt på tiden: $\frac{200}{20} = 10$.
- [ ] $8$ m/s
  Du har tatt gjennomsnittet av start- og sluttfarten, $\frac{0 + 16}{2}$. Det stemmer bare når farten øker jevnt.
- [ ] $16$ m/s
  Det er farten ved slutten. Gjennomsnittsfarten er strekningen delt på tiden.
- [ ] $0{,}1$ m/s
  Du har delt tiden på strekningen. Det er strekningen som skal stå i telleren.

---
tittel: Vekstfart i praksis
rekkefølge: 3
---
Når $f(t)$ er en størrelse som endrer seg med tiden, er $f'(t)$ vekstfarten: hvor mye størrelsen endrer seg per tidsenhet akkurat da. Eksamen spør ofte etter verdien av $f'$, når $f'$ har en gitt verdi, og tolkningen.

## Regler
- **Momentan vekstfart** i $t_0$: $$f'(t_0)$$

  Den momentane vekstfarten er hvor fort størrelsen endrer seg akkurat i tidspunktet $t_0$. Den er lik $f'(t_0)$, altså stigningstallet til tangenten i punktet $\left(t_0, f(t_0)\right)$.

  Hvorfor: regn ut gjennomsnittlig vekstfart over et stadig kortere intervall som starter i $t_0$. Når intervallet krymper mot null, nærmer svaret seg $f'(t_0)$.

  Eksempel: det er $f(t) = 0{,}5t^2 + 2t$ liter vann i en tank etter $t$ minutter. Da er $f'(t) = t + 2$ og $f'(4) = 6$. Fra $t = 4$ til $t = 5$ er gjennomsnittet $6{,}5$ liter per minutt. Fra $t = 4$ til $t = 4{,}1$ er det $6{,}05$. Gjennomsnittene nærmer seg $6$ liter per minutt.

  Bruk $f'(t_0)$ når oppgaven spør hvor fort noe endrer seg «i», «ved» eller «etter» et bestemt tidspunkt.

  Vanlig feil: å svare med $f(t_0)$. Det er størrelsen selv, ikke hvor fort den endrer seg.
- **Eksponentiell modell**: $$f(t) = a\,e^{kt + c} \quad\Rightarrow\quad f'(t) = k \cdot a\,e^{kt + c} = k \cdot f(t)$$

  I en eksponentiell modell er vekstfarten proporsjonal med størrelsen selv: $f'(t) = k \cdot f(t)$. Jo større størrelsen er, desto raskere vokser den. Tallet $k$ kalles den relative vekstfarten.

  Hvorfor: kjernen $kt + c$ har derivert $k$. Kjerneregelen gir derfor $f'(t) = k \cdot a\,e^{kt + c}$, og det er $k$ ganger $f(t)$. Konstantene $a$ og $c$ bestemmer bare startverdien, $f(0) = a\,e^{c}$.

  Eksempel: $f(t) = 500\,e^{0{,}04t}$ gir $f'(t) = 0{,}04 \cdot f(t)$. Når $f(t) = 800$, er vekstfarten $0{,}04 \cdot 800 = 32$ enheter per tidsenhet. Du trenger ikke å vite $t$.

  $k > 0$ gir vekst, og $k < 0$ gir nedgang.

  Vanlig feil: å tro at $k = 0{,}08$ betyr nøyaktig $8\,\%$ vekst per tidsenhet. Vekstfaktoren er $e^{0{,}08} \approx 1{,}0833$, altså om lag $8{,}3\,\%$ per tidsenhet.
- **Gjennomsnittlig vekstfart** fra $t_1$ til $t_2$: $$\frac{f(t_2) - f(t_1)}{t_2 - t_1}$$

  Gjennomsnittlig vekstfart er den totale endringen delt på tiden endringen tok. Det er stigningstallet til linjen gjennom punktene $\left(t_1, f(t_1)\right)$ og $\left(t_2, f(t_2)\right)$. Den linjen kalles en sekant.

  Bruk den når oppgaven spør om endringen «fra» ett tidspunkt «til» et annet. Svaret sier hvor mye størrelsen endret seg per tidsenhet i snitt over hele perioden.

  Eksempel: temperaturen i en kaffekopp er $T(t) = 20 + 70e^{-0{,}05t}$. Da er $T(0) = 90$ og $T(10) \approx 62{,}46$. Den gjennomsnittlige vekstfarten de første 10 minuttene er

  $$\frac{T(10) - T(0)}{10 - 0} \approx \frac{62{,}46 - 90}{10} \approx -2{,}75$$

  Temperaturen sank i snitt med om lag $2{,}75$ grader per minutt. Den momentane vekstfarten etter 10 minutter er bare $T'(10) \approx -2{,}12$. Kaffen kjøles altså saktere og saktere.

  Vanlig feil: å bytte rekkefølge i bare telleren eller bare nevneren. Begge må gå fra $t_1$ til $t_2$, ellers får du feil fortegn.

## Nøkkelpunkter
- Enheten til $f'(t)$ er enheten til $f$ per enhet av $t$, for eksempel «millioner bakterier per døgn».

  $f'(t)$ er en grense for brøken $\frac{f(t_2) - f(t_1)}{t_2 - t_1}$. Telleren har enheten til $f$, og nevneren har enheten til $t$. Derfor blir enheten til $f'$ «enheten til $f$ per enhet av $t$».

  Slik gjør du det: finn enheten til funksjonsverdien og enheten til variabelen i oppgaveteksten. Sett «per» mellom dem.

  Eksempel:

  - $f(t)$ i millioner bakterier og $t$ i døgn gir $f'(t)$ i millioner bakterier per døgn.
  - $T(t)$ i grader og $t$ i minutter gir $T'(t)$ i grader per minutt.
  - $K(x)$ i kroner og $x$ i antall enheter gir $K'(x)$ i kroner per enhet.

  Vanlig feil: å gi $f'(t)$ samme enhet som $f(t)$. Svaret «0,91 millioner bakterier» sier hvor mange bakterier det er, ikke hvor fort de øker.
- En tolkning skal ha tall, enhet og tidspunkt: «Etter 10 døgn vokser kulturen med omtrent 0,91 millioner bakterier per døgn.»

  En praktisk tolkning oversetter et matematisk svar til en setning om situasjonen. Sensor ser etter tre ting: tallet, enheten med «per», og når det gjelder.

  Bruk gjerne denne malen: «Etter [tidspunkt] [øker/avtar] [størrelsen] med [tall] [enhet] per [tidsenhet].»

  Eksempel: $T(t) = 20 + 70e^{-0{,}05t}$ gir $T'(10) \approx -2{,}12$. Tolkningen blir: «Etter 10 minutter synker temperaturen med omtrent 2,1 grader per minutt.» Tallet er positivt i setningen fordi ordet «synker» tar seg av fortegnet.

  Rund av til et fornuftig antall siffer, og bruk «omtrent» når du har rundet av.

  Vanlig feil: å skrive at temperaturen synker med 2,1 grader de neste 10 minuttene. $T'(10)$ gjelder bare akkurat i $t = 10$. Vekstfarten endrer seg hele tiden.
- Likninger som $f'(t) = 8$ eller $f'(t) = g'(t)$ løses med CAS på del 2.

  Når oppgaven spør «når vokser størrelsen med 8 per tidsenhet?», er det $f'(t)$ som skal være $8$. Spør den når to størrelser vokser like raskt, løser du $f'(t) = g'(t)$. Slike likninger er ofte tunge for hånd, så på del 2 bruker du CAS.

  Slik gjør du det: definer $f$ i CAS, deriver, og løs likningen med den deriverte. Sett løsningen inn i $f'$ hvis du også skal oppgi hvor rask veksten er.

  En enkel eksponentiell likning kan du også løse for hånd. Eksempel: $f(t) = 200\,e^{0{,}05t}$ gir $f'(t) = 10\,e^{0{,}05t}$. Da er

  $$10\,e^{0{,}05t} = 15 \;\Rightarrow\; e^{0{,}05t} = 1{,}5 \;\Rightarrow\; t = \frac{\ln 1{,}5}{0{,}05} \approx 8{,}1$$

  Vanlig feil: å løse $f(t) = 8$ i stedet for $f'(t) = 8$. Den første sier når størrelsen er $8$, den andre når den vokser med $8$ per tidsenhet.
- Negativ $f'(t)$ betyr at størrelsen avtar.

  Er $f'(t) < 0$, minker størrelsen akkurat da. Fortegnet sier om det er vekst eller nedgang. Tallverdien sier hvor fort det skjer.

  I en tolkning bruker du ordet «synker» eller «avtar» og skriver tallet uten minustegn. «Øker med $-2$» er riktig matematikk, men dårlig språk.

  Eksempel: $T(t) = 20 + 70e^{-0{,}05t}$ har $T'(t) = -3{,}5\,e^{-0{,}05t}$. Når synker temperaturen med 1 grad per minutt? Det betyr $T'(t) = -1$:

  $$e^{-0{,}05t} = \frac{1}{3{,}5} \;\Rightarrow\; t = \frac{\ln 3{,}5}{0{,}05} \approx 25{,}1$$

  Vanlig feil: å sette $T'(t) = 1$. Likningen $-3{,}5\,e^{-0{,}05t} = 1$ har ingen løsning, fordi venstresiden alltid er negativ. Får du ingen løsning, sjekk fortegnet.

## Eksamensoppgaver
### eksamen-1: Vekstfart i to bakteriekulturer
- eksamen: S2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V26_LK20.pdf
- side: 22
- løsningsforslag: https://matematikk.net/side/S2_2026_v%C3%A5r_L%C3%98SNING
- regel: momentan-vekstfart, eksponentiell-modell

#### a)
Antall millioner bakterier i en kultur $t$ døgn etter at forsøket startet, er $$f(t) = 3{,}1 \cdot e^{0{,}08t + 0{,}5}$$ Bestem $f'(10)$, og løs likningen $f'(t) = 1$. Gi en praktisk tolkning av svarene.

##### Hint
Kjernen er $0{,}08t + 0{,}5$, med derivert $0{,}08$. Løs likningen med CAS.

##### Løsning
$$f'(t) = 3{,}1 \cdot 0{,}08 \cdot e^{0{,}08t + 0{,}5} = 0{,}248\,e^{0{,}08t + 0{,}5}$$
$$f'(10) = 0{,}248\,e^{1{,}3} \approx 0{,}91$$
CAS gir at $f'(t) = 1$ når $t \approx 11{,}2$.

Etter 10 døgn vokser kulturen med omtrent 0,91 millioner bakterier per døgn. Etter omtrent 11,2 døgn vokser den med 1 million bakterier per døgn.

#### b)
I en annen kultur er antall millioner bakterier $$g(t) = 1{,}4 \cdot e^{0{,}15t - 0{,}3}$$ Når vokser de to kulturene like raskt, og hvor rask er veksten da?

##### Hint
Løs $f'(t) = g'(t)$ med CAS, og sett løsningen inn i $f'$.

##### Løsning
$$g'(t) = 1{,}4 \cdot 0{,}15 \cdot e^{0{,}15t - 0{,}3} = 0{,}21\,e^{0{,}15t - 0{,}3}$$
CAS gir at $f'(t) = g'(t)$ når $t \approx 13{,}8$, og da er $f'(13{,}8) \approx 1{,}23$.

Etter omtrent 13,8 døgn vokser begge kulturene med omtrent 1,23 millioner bakterier per døgn.

##### Svar
[t (døgn)] tall: 13,8 ± 0,1
[vekstfart] tall: 1,23 ± 0,01

## Øvingsoppgaver
### oving-4: Kaffe som avkjøles
- nivå: middels
- regel: momentan-vekstfart

#### a)
Temperaturen i en kopp kaffe er $T(t) = 20 + 70e^{-0{,}05t}$ grader celsius $t$ minutter etter at den ble skjenket. Bestem $T'(10)$, og gi en praktisk tolkning.

##### Hint
Konstanten 20 forsvinner når du deriverer. Bruk $\left(e^{kt}\right)' = k\,e^{kt}$.

##### Løsning
$$T'(t) = 70 \cdot (-0{,}05)\,e^{-0{,}05t} = -3{,}5\,e^{-0{,}05t}$$
$$T'(10) = -3{,}5\,e^{-0{,}5} \approx -2{,}12$$
Etter 10 minutter synker temperaturen med omtrent 2,1 grader per minutt.

#### b)
Når synker temperaturen med 1 grad per minutt?

##### Hint
«Synker med 1 grad per minutt» betyr $T'(t) = -1$.

##### Løsning
$$-3{,}5\,e^{-0{,}05t} = -1 \quad\Rightarrow\quad e^{-0{,}05t} = \frac{1}{3{,}5} \quad\Rightarrow\quad t = \frac{\ln 3{,}5}{0{,}05} \approx 25{,}1$$
Etter omtrent 25 minutter synker temperaturen med 1 grad per minutt.

##### Svar
tall: 25,1 ± 0,1

## Flervalg
### flervalg-1
- regel: momentan-vekstfart

Det er $f(t) = 0{,}5t^2 + 2t$ liter vann i en tank etter $t$ minutter. Hvor fort øker vannmengden etter 4 minutter?

- [x] $6$ liter per minutt
  Riktig. $f'(t) = t + 2$, så $f'(4) = 6$.
- [ ] $16$ liter per minutt
  $f(4) = 16$ er hvor mye vann det er i tanken, ikke hvor fort mengden øker. Vekstfarten er $f'(4)$.
- [ ] $6{,}5$ liter per minutt
  Det er den gjennomsnittlige vekstfarten fra $t = 4$ til $t = 5$. «Etter 4 minutter» spør etter den momentane vekstfarten $f'(4)$.
- [ ] $4$ liter per minutt
  Det er den gjennomsnittlige vekstfarten fra $t = 0$ til $t = 4$, $\frac{16 - 0}{4}$. Den momentane vekstfarten er $f'(4) = 6$.

### flervalg-2
- regel: momentan-vekstfart, eksponentiell-modell

Antall millioner bakterier i en kultur er $f(t) = 2e^{0{,}1t}$, der $t$ er antall døgn. Hva er $f'(0)$, med riktig enhet?

- [x] $0{,}2$ millioner bakterier per døgn
  Riktig. $f'(t) = 0{,}1 \cdot 2e^{0{,}1t} = 0{,}2e^{0{,}1t}$, så $f'(0) = 0{,}2$. Enheten er enheten til $f$ per enhet av $t$.
- [ ] $0{,}2$ millioner bakterier
  Tallet er riktig, men enheten mangler «per døgn». $f'$ sier hvor fort antallet øker, ikke hvor mange bakterier det er.
- [ ] $2$ millioner bakterier per døgn
  $f(0) = 2$ er antallet ved start. Vekstfarten er $f'(0) = 0{,}1 \cdot 2 = 0{,}2$.
- [ ] $0{,}1$ millioner bakterier per døgn
  $0{,}1$ er den relative vekstfarten $k$. Vekstfarten er $k \cdot f(0) = 0{,}1 \cdot 2 = 0{,}2$.

### flervalg-3
- regel: eksponentiell-modell

En størrelse følger modellen $f(t) = 500e^{0{,}04t}$. Hvor stor er vekstfarten i det øyeblikket $f(t) = 800$?

- [x] $32$ per tidsenhet
  Riktig. I en eksponentiell modell er $f'(t) = k \cdot f(t) = 0{,}04 \cdot 800 = 32$. Du trenger ikke å finne $t$.
- [ ] $20$ per tidsenhet
  Du har brukt startverdien: $0{,}04 \cdot 500$. Vekstfarten er $k$ ganger verdien akkurat nå, altså $0{,}04 \cdot 800$.
- [ ] $0{,}04$ per tidsenhet
  $k = 0{,}04$ er den relative vekstfarten. Vekstfarten er $k \cdot f(t) = 0{,}04 \cdot 800 = 32$.
- [ ] Omtrent $32{,}7$ per tidsenhet
  Du har regnet ut økningen over en hel tidsenhet, $800\left(e^{0{,}04} - 1\right)$. Den momentane vekstfarten er $k \cdot f(t) = 32$.

### flervalg-4
- regel: eksponentiell-modell

En modell er $f(t) = 300e^{0{,}08t}$. Med hvor mange prosent vokser $f$ per tidsenhet?

- [x] Omtrent $8{,}3\,\%$
  Riktig. Vekstfaktoren er $e^{0{,}08} \approx 1{,}0833$, så veksten er om lag $8{,}3\,\%$ per tidsenhet.
- [ ] $8\,\%$
  $k = 0{,}08$ er ikke vekstraten. Vekstfaktoren er $e^{0{,}08} \approx 1{,}0833$, som gir om lag $8{,}3\,\%$.
- [ ] $0{,}08\,\%$
  Du har lest $k = 0{,}08$ som prosent. Vekstfaktoren er $e^{0{,}08} \approx 1{,}0833$, som gir om lag $8{,}3\,\%$.
- [ ] Omtrent $108{,}3\,\%$
  $1{,}0833$ er vekstfaktoren. Veksten i prosent er $1{,}0833 - 1 = 0{,}0833$, altså om lag $8{,}3\,\%$.

### flervalg-5
- regel: gjennomsnittlig-vekstfart

Hva er den gjennomsnittlige vekstfarten til $f(t) = t^2 + 3t$ fra $t = 1$ til $t = 4$?

- [x] $8$
  Riktig. $\frac{f(4) - f(1)}{4 - 1} = \frac{28 - 4}{3} = 8$.
- [ ] $-8$
  Du har byttet rekkefølgen bare i telleren. Både teller og nevner skal gå fra $t_1 = 1$ til $t_2 = 4$.
- [ ] $24$
  Det er den totale endringen. Du må også dele på tiden, $4 - 1 = 3$.
- [ ] $11$
  Det er den momentane vekstfarten $f'(4)$. «Fra $t = 1$ til $t = 4$» spør etter gjennomsnittet over hele intervallet.

### flervalg-6
- regel: gjennomsnittlig-vekstfart

En størrelse er $f(2) = 50$ og $f(6) = 30$. Hva er den gjennomsnittlige vekstfarten fra $t = 2$ til $t = 6$?

- [x] $-5$ per tidsenhet
  Riktig. $\frac{30 - 50}{6 - 2} = \frac{-20}{4} = -5$. Størrelsen avtok i snitt med 5 per tidsenhet.
- [ ] $5$ per tidsenhet
  Du har mistet fortegnet. Størrelsen gikk ned fra 50 til 30, så vekstfarten er negativ.
- [ ] $-20$ per tidsenhet
  Det er den totale endringen. Du må dele på tiden, $6 - 2 = 4$.
- [ ] $-2{,}5$ per tidsenhet
  Du har delt på $6 + 2 = 8$. Nevneren er tiden endringen tok, $6 - 2 = 4$.

### flervalg-7
- regel: momentan-vekstfart, eksponentiell-modell

En størrelse er $f(t) = 200e^{0{,}05t}$. Når vokser den med 15 per tidsenhet?

- [x] Når $t \approx 8{,}1$
  Riktig. $f'(t) = 10e^{0{,}05t} = 15$ gir $e^{0{,}05t} = 1{,}5$, så $t = \frac{\ln 1{,}5}{0{,}05} \approx 8{,}1$.
- [ ] Når $t \approx -51{,}8$
  Du har løst $f(t) = 15$. Det sier når størrelsen er 15. «Vokser med 15» betyr $f'(t) = 15$.
- [ ] Når $t \approx 114{,}1$
  Du har glemt faktoren $200$ og brukt $f'(t) = 0{,}05e^{0{,}05t}$. Riktig er $f'(t) = 0{,}05 \cdot 200e^{0{,}05t} = 10e^{0{,}05t}$.
- [ ] Når $t = 30$
  Du har glemt logaritmen. Fra $e^{0{,}05t} = 1{,}5$ får du $0{,}05t = \ln 1{,}5$, ikke $0{,}05t = 1{,}5$.

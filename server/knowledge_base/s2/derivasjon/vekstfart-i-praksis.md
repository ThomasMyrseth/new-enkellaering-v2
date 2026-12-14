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

## Øvingsoppgaver
### oving-4: Kaffe som avkjøles
- nivå: middels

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

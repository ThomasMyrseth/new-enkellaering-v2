---
tittel: Kontinuitet og delt forskrift
rekkefølge: 2
---
En funksjon er kontinuerlig i et punkt når grafen henger sammen der. For funksjoner med delt forskrift må vi sjekke skjøtene mellom delene.

## Regler
- **Kontinuitet i $x = a$** ($a$ i definisjonsmengden): $$\lim_{x \to a} f(x) = f(a)$$

  En funksjon er kontinuerlig i $x = a$ når grenseverdien og funksjonsverdien er det samme tallet. Det betyr tre ting på en gang: $f(a)$ finnes, $\lim_{x \to a} f(x)$ finnes, og de to er like. Med ord: grafen henger sammen i $a$, og du kan tegne den gjennom punktet uten å løfte blyanten.

  Er $a$ ikke i definisjonsmengden, gir det ikke mening å spørre om kontinuitet der.

  Eksempel: $f(x) = x^2 + 1$ i $x = 2$. Grenseverdien er $4 + 1 = 5$, og $f(2) = 5$. Funksjonen er kontinuerlig i $x = 2$.

  I eksamensoppgaven er grenseverdien til $g$ i $x = 0$ lik 3, men $g(0) = 1$. Grafen har et hull i $(0, 3)$ og et løsrevet punkt i $(0, 1)$. Da er $g$ ikke kontinuerlig i $x = 0$.

  Vanlig feil: å tro at det holder at $f(a)$ finnes, eller at det holder at grenseverdien finnes. Begge må finnes, og de må være like.
- **Ved en skjøt** (venstre og høyre grenseverdi): $$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = f(a)$$

  $x \to a^-$ betyr at $x$ nærmer seg $a$ fra venstre, altså med verdier litt mindre enn $a$. $x \to a^+$ betyr fra høyre, med verdier litt større enn $a$. I en skjøt gjelder ulike formler på hver side. Derfor må du regne ut grenseverdien fra hver side for seg. Grenseverdien i $a$ finnes bare når de to er like. Funksjonen er kontinuerlig når de i tillegg er lik $f(a)$.

  Eksempel: $f(x) = 2x + 1$ for $x < 1$ og $f(x) = x^2 + 2$ for $x \geq 1$.

  $$\lim_{x \to 1^-} (2x + 1) = 3, \qquad \lim_{x \to 1^+} \left(x^2 + 2\right) = 3, \qquad f(1) = 1 + 2 = 3$$

  Alle tre er 3, så $f$ er kontinuerlig i $x = 1$.

  Vanlig feil: å bruke feil formel på en av sidene. For venstre grenseverdi bruker du formelen som gjelder for $x < a$. For høyre bruker du formelen for $x > a$.
- **Delt forskrift**: $$f(x) = \begin{cases} g(x), & x < a \\ h(x), & x \geq a \end{cases}$$

  En funksjon med delt forskrift har ulike formler på ulike intervaller. Punktet $a$ der formelen bytter, kalles en skjøt. Du leser forskriften slik: for $x < a$ regner du med $g(x)$, og for $x \geq a$ regner du med $h(x)$. Ulikhetstegnet med likhet viser hvilken del som bestemmer $f(a)$. Her er $f(a) = h(a)$.

  Delt forskrift passer når en regel endrer seg ved en grense, for eksempel en pris som endrer seg etter et visst antall kilometer.

  Eksempel: En taxitur koster $T(x)$ kroner for $x$ km:

  $$T(x) = \begin{cases} 60 + 15x, & 0 \leq x \leq 10 \\ 10x + 110, & x > 10 \end{cases}$$

  En tur på 4 km koster $T(4) = 60 + 60 = 120$ kr. En tur på 15 km koster $T(15) = 150 + 110 = 260$ kr. I skjøten gir begge delene 210 kr, så $T$ er kontinuerlig.

  Vanlig feil: å bruke feil del i selve skjøten. Se etter hvilken del som har likhetstegnet.

## Nøkkelpunkter
- Polynomer, eksponentialfunksjoner og logaritmefunksjoner er kontinuerlige i hele definisjonsmengden. Problemene oppstår i skjøtene.

  Disse funksjonene har grafer uten hopp eller hull, så lenge du holder deg i definisjonsmengden. Det samme gjelder summer, produkter og brøker av dem, der nevneren ikke er 0. I en funksjon med delt forskrift er hver del derfor kontinuerlig inne i sitt eget intervall. Det eneste som kan gå galt, er overgangen fra én formel til en annen.

  Fremgangsmåte: se på hver del og konstater at den er kontinuerlig. Bruk så tiden på skjøtene.

  Eksempel: I eksamensoppgaven er $3 - x^2$ et polynom og $3e^{-x}$ en eksponentialfunksjon. Begge er kontinuerlige. Bare $x = 0$ må undersøkes.

  Merk at $\ln x$ bare er definert for $x > 0$. Den er kontinuerlig der, men du kan ikke spørre om kontinuitet for $x \leq 0$.

  Vanlig feil: å bruke tid på å vise at hver del er kontinuerlig, og glemme skjøten. Det er skjøten oppgaven spør om.
- Sjekk tre ting: grenseverdien fra venstre, grenseverdien fra høyre og funksjonsverdien i punktet.

  En graf kan brytes på to måter i en skjøt. Den kan hoppe, slik at venstre og høyre grenseverdi er ulike. Eller den kan ha et løsrevet punkt, slik at grenseverdien finnes, men $f(a)$ er noe annet. De tre sjekkene fanger begge tilfellene.

  Fremgangsmåte:

  1. Grenseverdi fra venstre: sett $a$ inn i formelen for $x < a$.
  2. Grenseverdi fra høyre: sett $a$ inn i formelen for $x > a$.
  3. Funksjonsverdi: sett $a$ inn i formelen som gjelder for $x = a$.

  Er alle tre like, er funksjonen kontinuerlig i $a$.

  Eksempel: $f(x) = 2x$ for $x < 3$ og $f(x) = x + 4$ for $x \geq 3$. Fra venstre får du 6, fra høyre 7, og $f(3) = 7$. Grafen hopper fra 6 til 7, så $f$ er ikke kontinuerlig i $x = 3$.

  Vanlig feil: å hoppe over sjekk 3. I eksamensoppgaven er begge grenseverdiene 3, men $g(0) = 1$ er definert for seg. Da er funksjonen ikke kontinuerlig.
- Bestem ukjente konstanter ved å kreve at delene møtes i skjøten.

  Er det en ukjent konstant i forskriften, kan du velge den slik at grafen henger sammen. Hver del er kontinuerlig, så grenseverdien fra hver side får du ved å sette $a$ inn i hver formel. Krever du at de to verdiene er like, får du en likning for konstanten.

  Fremgangsmåte:

  1. Sett skjøtpunktet inn i formelen til venstre.
  2. Sett det samme punktet inn i formelen til høyre.
  3. Sett de to uttrykkene like, og løs for konstanten.

  Med to ukjente trenger du to likninger. Da har funksjonen gjerne to skjøter.

  Eksempel: $f(x) = kx + 1$ for $x < 2$ og $f(x) = x^2 - 1$ for $x \geq 2$. I $x = 2$ gir venstre del $2k + 1$ og høyre del $4 - 1 = 3$:

  $$2k + 1 = 3 \quad\Rightarrow\quad k = 1$$

  Vanlig feil: å sette de to formlene like og løse for $x$. Du vet allerede at $x = a$. Det er konstanten du skal finne.
- Diskontinuerlige funksjoner i praksis: porto etter vektklasser, parkering per påbegynte time, trinnskatt og strømstøtte med grenseverdier.

  Mange priser og avgifter endrer seg i sprang. Da gir en liten endring i $x$ en stor endring i $f(x)$, og grafen ser ut som en trapp. Slike funksjoner skriver du med delt forskrift, og de er ikke kontinuerlige der trappen hopper.

  Eksempel: En pakke koster 60 kr opptil 1 kg og 90 kr over 1 kg, opptil 5 kg:

  $$P(x) = \begin{cases} 60, & 0 < x \leq 1 \\ 90, & 1 < x \leq 5 \end{cases}$$

  $P(1) = 60$, men grenseverdien fra høyre er 90. $P$ er ikke kontinuerlig i $x = 1$.

  Parkering per påbegynte time virker på samme måte. Ved trinnskatt er det skattesatsen som hopper: inntekt over hver grense skattlegges med en høyere sats. Felles for eksemplene er at en regel endrer seg ved en grense. Da undersøker du skjøtene.

  Vanlig feil: å tegne trappen som en sammenhengende linje. Marker hoppet med et fylt punkt der funksjonsverdien er, og et åpent punkt der den ikke er.

## Eksamensoppgaver
### eksamen-5: Er funksjonene kontinuerlige i null?
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Avgjør om $f$ er kontinuerlig i $x = 0$:
$$f(x) = \begin{cases} 3 - x^2, & x < 0 \\ 3e^{-x}, & x \geq 0 \end{cases}$$

##### Hint
Regn ut grenseverdien fra venstre og $f(0)$.

##### Løsning
$$\lim_{x \to 0^-} \left(3 - x^2\right) = 3, \qquad f(0) = 3e^0 = 3, \qquad \lim_{x \to 0^+} 3e^{-x} = 3$$
Alle tre er like, så $f$ er kontinuerlig i $x = 0$.

#### b)
Avgjør om $g$ er kontinuerlig i $x = 0$:
$$g(x) = \begin{cases} 3 - x^2, & x < 0 \\ 1, & x = 0 \\ 3e^{-x}, & x > 0 \end{cases}$$

##### Hint
Sammenlign grenseverdien med funksjonsverdien $g(0)$.

##### Løsning
Grenseverdien fra begge sider er 3, men $g(0) = 1$. Siden $\lim_{x \to 0} g(x) \neq g(0)$, er $g$ ikke kontinuerlig i $x = 0$.

## Øvingsoppgaver
### oving-4: Bestem en konstant
- nivå: middels

#### a)
Bestem $a$ slik at $f$ blir kontinuerlig:
$$f(x) = \begin{cases} x^2 + a, & x \leq 2 \\ 3x - 1, & x > 2 \end{cases}$$

##### Hint
Krev at begge delene gir samme verdi i $x = 2$.

##### Løsning
$$2^2 + a = 3 \cdot 2 - 1 \quad\Rightarrow\quad 4 + a = 5 \quad\Rightarrow\quad a = 1$$

### oving-5: To konstanter og tre deler
- nivå: vanskelig

#### a)
Bestem $a$ og $b$ slik at $f$ blir kontinuerlig for alle $x$:
$$f(x) = \begin{cases} x^2, & x < 1 \\ ax + b, & 1 \leq x \leq 3 \\ 18 - 3x, & x > 3 \end{cases}$$

##### Hint
Det gir to likninger: én for skjøten i $x = 1$ og én for $x = 3$.

##### Løsning
$$x = 1: \quad 1 = a + b, \qquad x = 3: \quad 3a + b = 18 - 9 = 9$$
Trekker vi likningene fra hverandre, får vi $2a = 8$, altså $a = 4$ og $b = -3$.

### oving-6: Parkering per påbegynte time
- nivå: lett

#### a)
Et parkeringshus tar 30 kr for hver påbegynte time. La $P(t)$ være prisen når du står parkert i $t$ timer, $0 < t \leq 3$. Hva koster 1 time og 1,1 time? Hvor er $P$ ikke kontinuerlig?

##### Hint
Tegn grafen. Den ser ut som en trapp.

##### Løsning
$P(1) = 30$ kr og $P(1{,}1) = 60$ kr. Grafen hopper i $t = 1$ og $t = 2$, så $P$ er ikke kontinuerlig der. Grenseverdien fra høyre er 30 kr høyere enn funksjonsverdien.

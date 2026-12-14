---
tittel: Drøfting av funksjoner
rekkefølge: 3
---
Å drøfte en funksjon betyr å finne nullpunkter, hvor den vokser og avtar, og topp- og bunnpunkter. Nøkkelen er en faktorisert $f'(x)$ og en fortegnslinje.

## Regler
- **Nullpunkter**: $$f(x) = 0$$

  Nullpunktene er de $x$-verdiene der grafen skjærer eller berører $x$-aksen. Der er funksjonsverdien 0, så du finner dem ved å løse $f(x) = 0$. Bruk faktorisering, abc-formelen, eller regelen om at et produkt er 0 når én faktor er 0.

  I økonomi er nullpunktene til overskuddet viktige. Der går bedriften fra underskudd til overskudd, eller motsatt.

  Eksempel: Overskuddet er $O(x) = -x^2 + 60x - 500$ kroner. Løs $O(x) = 0$:

  $$x^2 - 60x + 500 = 0 \quad\Rightarrow\quad (x - 10)(x - 50) = 0 \quad\Rightarrow\quad x = 10 \text{ eller } x = 50$$

  Bedriften går med overskudd når den produserer mellom 10 og 50 enheter.

  Vanlig feil: å blande nullpunktene til $f$ og $f'$. Nullpunktene til $f$ er der grafen treffer $x$-aksen. Nullpunktene til $f'$ er der tangenten er vannrett.
- **Monotoni**: $$f'(x) > 0 \Rightarrow f \text{ vokser}, \qquad f'(x) < 0 \Rightarrow f \text{ avtar}$$

  Fortegnet til $f'(x)$ forteller om grafen går opp eller ned. Er $f'(x) > 0$, har tangentene positivt stigningstall, og grafen stiger. Er $f'(x) < 0$, synker grafen. Monotoni betyr nettopp dette: hvor funksjonen vokser og hvor den avtar.

  Fremgangsmåte: deriver og faktoriser $f'$. Lag fortegnslinje. Les av intervallene der $f'$ er positiv og negativ.

  Eksempel: $f(x) = x^3 - 3x$ gir $f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$. Fortegnslinjen viser at $f'$ er positiv for $x < -1$ og $x > 1$, og negativ mellom. Altså vokser $f$ i $\langle \leftarrow, -1]$ og i $[1, \rightarrow\rangle$, og avtar i $[-1, 1]$.

  Vanlig feil: å se på fortegnet til $f$ i stedet for $f'$. At $f(x)$ er positiv, betyr at grafen ligger over $x$-aksen. Det sier ingenting om den stiger.
- **Ekstremalpunkt** ($f'(a) = 0$ og fortegnsskifte): $$(a, f(a))$$

  Et ekstremalpunkt er et toppunkt eller et bunnpunkt. Der er tangenten vannrett, så $f'(a) = 0$. Men det er ikke nok. $f'$ må også skifte fortegn i $a$. Går fortegnet fra pluss til minus, stiger grafen først og synker etterpå: et toppunkt. Fra minus til pluss gir et bunnpunkt.

  Fremgangsmåte: løs $f'(x) = 0$. Sjekk fortegnsskiftet på fortegnslinjen. Regn ut $y$-koordinaten med $f(a)$.

  Eksempel: $f(x) = x^3 - 3x$ har $f'(x) = 3(x - 1)(x + 1)$. I $x = -1$ skifter $f'$ fra pluss til minus. $f(-1) = -1 + 3 = 2$, så $(-1, 2)$ er et toppunkt. I $x = 1$ skifter $f'$ fra minus til pluss. $f(1) = -2$, så $(1, -2)$ er et bunnpunkt.

  Vanlig feil: å sette $a$ inn i $f'$ for å finne $y$-koordinaten. Da får du alltid 0. Bruk den opprinnelige funksjonen $f$.
- **Produkt med eksponentialfaktor** ($e^x > 0$ for alle $x$): $$e^x \cdot p(x) = 0 \quad\Leftrightarrow\quad p(x) = 0$$

  Et produkt er 0 bare når minst én faktor er 0. $e^x$ er aldri 0, så den faktoren kan aldri gjøre produktet til 0. Likningen er derfor den samme som $p(x) = 0$. Det samme gjelder for $e^{kx}$ og $e^{-x}$.

  Fremgangsmåte: faktoriser slik at $e^x$ står som en egen faktor. Løs $p(x) = 0$, og skriv en kort begrunnelse: «$e^x$ er aldri 0».

  Eksempel: $(x^2 - 4)e^{-x} = 0$ gir $x^2 - 4 = 0$, altså $x = -2$ eller $x = 2$.

  I eksamensoppgaven gir $e^x(x - 2)^2 = 0$ bare $x = 2$.

  Vanlig feil: å prøve å løse $e^x = 0$ med logaritmer og skrive $x = \ln 0$. $\ln 0$ finnes ikke. Den faktoren gir ingen løsning.

## Nøkkelpunkter
- $e^x$ er aldri 0 og alltid positiv. Den påvirker verken nullpunktene eller fortegnet.

  $e^x$ er en potens med positivt grunntall. Den blir aldri 0 og aldri negativ. Grafen ligger hele tiden over $x$-aksen. Den nærmer seg 0 når $x \to -\infty$, men når aldri ned.

  Det har to følger. For det første gir faktoren $e^x$ ingen nullpunkter. For det andre er fortegnet til $e^x \cdot p(x)$ det samme som fortegnet til $p(x)$.

  Fremgangsmåte: faktoriser $f'(x)$ som $e^x \cdot p(x)$. Lag fortegnslinje bare for $p(x)$, og skriv at $e^x > 0$.

  Eksempel: $f(x) = xe^x$ gir $f'(x) = e^x + xe^x = (x + 1)e^x$. Fortegnet bestemmes av $x + 1$. Det er negativt for $x < -1$ og positivt for $x > -1$. Grafen har et bunnpunkt i $\left(-1, -\frac{1}{e}\right)$.

  Vanlig feil: å tro at $e^x = 0$ når $x = 0$. Men $e^0 = 1$.
- «Vis at $f'(x) = \ldots$»: deriver og faktoriser til du får nøyaktig uttrykket som står i oppgaven.

  Når oppgaven sier «vis at», kjenner du svaret på forhånd. Det du skal vise, er veien dit. Fasiten forteller deg også hvilke faktorer du skal sette utenfor. Et pluss er at du kan bruke uttrykket i neste deloppgave selv om du ikke får vist det.

  Fremgangsmåte:

  1. Deriver med riktig regel.
  2. Se hvilke faktorer som står i uttrykket fra oppgaven.
  3. Sett dem utenfor en parentes, og trekk sammen det som er igjen.

  Eksempel: $f(x) = (x + 1)^2 e^x$. Vis at $f'(x) = (x + 1)(x + 3)e^x$.

  $$f'(x) = 2(x + 1)e^x + (x + 1)^2 e^x = (x + 1)e^x\big(2 + (x + 1)\big) = (x + 1)(x + 3)e^x$$

  Vanlig feil: å skrive opp uttrykket fra oppgaven og regne baklengs uten å derivere. Du må vise at derivasjonen fører fram. Alternativt kan du gange ut begge uttrykkene og vise at de er like.
- Lag fortegnslinje for hver faktor. Avgjør topp eller bunn ut fra fortegnsskiftet, ikke ut fra en skisse alene.

  Fortegnet til et produkt avhenger av hvor mange faktorer som er negative. Et partall negative faktorer gir pluss, et oddetall gir minus. Med én linje per faktor ser du dette tydelig. En skisse alene kan lure deg, for eksempel når grafen er nesten flat eller vinduet på kalkulatoren er dårlig valgt.

  Fremgangsmåte:

  1. Faktoriser $f'(x)$.
  2. Lag én linje per faktor. Marker nullpunktet og fortegnet på hver side.
  3. Lag en nederste linje for $f'(x)$ ved å gange fortegnene.
  4. Les av fortegnsskiftene.

  Eksempel: $g'(x) = e^x \cdot x \cdot (x - 2)$. $e^x$ er alltid positiv. $x$ skifter fra minus til pluss i 0. $x - 2$ skifter fra minus til pluss i 2. Produktet blir pluss, minus, pluss. Da er det et toppunkt i $x = 0$ og et bunnpunkt i $x = 2$.

  Vanlig feil: å tro at hvert nullpunkt gir fortegnsskifte. En faktor i andre, som $(x - 2)^2$, er aldri negativ. Den gir ikke noe fortegnsskifte, og da er det ikke et ekstremalpunkt.
- I uttrykk med $e^x$ inni andre uttrykk, som $e^x(4 - e^x)$, er det lurt å se på $e^x$ som én størrelse.

  Står $e^x$ flere steder, blir uttrykket oversiktlig når du ser på $e^x$ som én størrelse. Kall den gjerne $u$. Da blir $e^x\left(4 - e^x\right)$ til $u(4 - u)$, og $e^{2x}$ blir $u^2$. Til slutt går du tilbake til $x$ med $\ln$.

  Fremgangsmåte for fortegn: $e^x$ vokser. Derfor er $e^x < 2$ når $x < \ln 2$, og $e^x > 2$ når $x > \ln 2$.

  Eksempel: $f(x) = e^{2x} - 6e^x$ gir

  $$f'(x) = 2e^{2x} - 6e^x = 2e^x\left(e^x - 3\right)$$

  $f'(x) = 0$ når $e^x = 3$, altså $x = \ln 3$. For $x < \ln 3$ er $e^x - 3$ negativ, og for $x > \ln 3$ er den positiv. Det er et bunnpunkt. $f(\ln 3) = 9 - 18 = -9$, så bunnpunktet er $(\ln 3, -9)$.

  Vanlig feil: å skrive $e^{2x} = 2e^x$. Riktig er $e^{2x} = \left(e^x\right)^2$.

## Eksamensoppgaver
### eksamen-6: Drøft en funksjon med e og et kvadrat
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
En funksjon $g$ er gitt ved $g(x) = e^x(x - 2)^2$. Bestem eventuelle nullpunkter til $g$.

##### Hint
$e^x$ er aldri 0.

##### Løsning
$g(x) = 0$ bare når $(x - 2)^2 = 0$, altså $x = 2$.

#### b)
Vis at $g'(x) = e^x \cdot x \cdot (x - 2)$.

##### Hint
Bruk produktregelen og sett $e^x(x - 2)$ utenfor parentes.

##### Løsning
$$g'(x) = e^x(x - 2)^2 + e^x \cdot 2(x - 2) = e^x(x - 2)\big((x - 2) + 2\big) = e^x \cdot x \cdot (x - 2)$$

#### c)
Finn koordinatene til eventuelle topp- og bunnpunkter på grafen til $g$.

##### Hint
Lag fortegnslinje for $x$ og $x - 2$.

##### Løsning
$g'$ er positiv for $x < 0$, negativ for $0 < x < 2$ og positiv for $x > 2$.
$$g(0) = 1 \cdot 4 = 4, \qquad g(2) = 0$$
Toppunkt $(0, 4)$ og bunnpunkt $(2, 0)$.

### eksamen-7: Funksjon med e^x som byggekloss
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
En funksjon $f$ er gitt ved $f(x) = e^x\left(4 - e^x\right)$. Bestem eventuelle nullpunkter.

##### Hint
$e^x \neq 0$, så se på den andre faktoren.

##### Løsning
$$4 - e^x = 0 \quad\Rightarrow\quad e^x = 4 \quad\Rightarrow\quad x = \ln 4$$

#### b)
Vis at $f'(x) = 2e^x\left(2 - e^x\right)$.

##### Hint
Multipliser ut først: $f(x) = 4e^x - e^{2x}$.

##### Løsning
$$f'(x) = 4e^x - 2e^{2x} = 2e^x\left(2 - e^x\right)$$

#### c)
Bestem koordinatene til eventuelle topp- eller bunnpunkter, og avgjør hvilken type punkt det er.

##### Hint
Løs $2 - e^x = 0$ og se på fortegnet til $2 - e^x$ på hver side.

##### Løsning
$2 - e^x = 0$ gir $x = \ln 2$. For $x < \ln 2$ er $e^x < 2$, så $f' > 0$. For $x > \ln 2$ er $f' < 0$.
$$f(\ln 2) = 2 \cdot (4 - 2) = 4$$
Grafen har et toppunkt i $(\ln 2, 4)$.

## Øvingsoppgaver
### oving-5: Toppunktet til ln x delt på x
- nivå: vanskelig

#### a)
Funksjonen $f$ er gitt ved $f(x) = \frac{\ln x}{x}$, $x > 0$. Finn toppunktet på grafen.

##### Hint
Bruk brøkregelen. Nevneren $x^2$ er alltid positiv, så fortegnet bestemmes av telleren.

##### Løsning
$$f'(x) = \frac{\frac{1}{x} \cdot x - \ln x \cdot 1}{x^2} = \frac{1 - \ln x}{x^2}$$
$f'(x) = 0$ når $\ln x = 1$, altså $x = e$. $f'$ er positiv for $x < e$ og negativ for $x > e$.
$$f(e) = \frac{1}{e}$$
Toppunktet er $\left(e, \frac{1}{e}\right)$.

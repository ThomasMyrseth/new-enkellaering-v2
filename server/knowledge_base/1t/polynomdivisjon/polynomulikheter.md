---
tittel: Polynomulikheter og rasjonale ulikheter
rekkefølge: 3
---
Når et polynom er faktorisert, gir en fortegnslinje svaret på ulikheten. Rasjonale ulikheter løses på samme måte, men nevneren kan aldri være 0.

## Regler
- **Fortegnslinje**: $$\text{fortegnet til et produkt eller en brøk} = \text{produktet av fortegnene til faktorene}$$

  Fortegnet til et produkt avhenger bare av fortegnene til faktorene. Et partall antall negative faktorer gir et positivt produkt, og et oddetall antall gir et negativt. Det samme gjelder for en brøk, fordi divisjon følger de samme fortegnsreglene som multiplikasjon.

  Fremgangsmåte:

  1. Faktoriser uttrykket helt.
  2. Lag én fortegnslinje for hver faktor. En faktor $x - a$ er negativ til venstre for $a$ og positiv til høyre.
  3. Lag linjen for hele uttrykket ved å telle minustegn i hvert intervall.

  Eksempel: $(x + 2)(x - 1)(x - 3)$.

  | Intervall | $x < -2$ | $-2 < x < 1$ | $1 < x < 3$ | $x > 3$ |
  |---|---|---|---|---|
  | Negative faktorer | 3 | 2 | 1 | 0 |
  | Fortegn | $-$ | $+$ | $-$ | $+$ |

  Vanlig feil: å tro at fortegnet alltid skifter i hvert nullpunkt. En faktor i andre potens, som $(x - 1)^2$, skifter ikke fortegn.
- **Rasjonal ulikhet** ($q(x) \neq 0$): $$\frac{p(x)}{q(x)} \leq 0 \quad\Rightarrow\quad \text{nullpunkter i } q \text{ er aldri med}$$

  I en rasjonal ulikhet står det en brøk. Brøken er ikke definert der nevneren er 0. De verdiene kan derfor aldri være med i løsningen, selv om tegnet er $\leq$ eller $\geq$. Nullpunktene til telleren gir brøken verdien 0, og de er med når tegnet er $\leq$ eller $\geq$.

  Fremgangsmåte:

  1. Samle alt på én side, og skriv det som én brøk.
  2. Faktoriser teller og nevner.
  3. Lag fortegnslinje for alle faktorene, både i teller og nevner.
  4. Les av. Ta med tellerens nullpunkter ved $\leq$ og $\geq$, men aldri nevnerens.

  Eksempel:

  $$\frac{x + 3}{x - 2} \leq 0$$

  Telleren er 0 for $x = -3$, og nevneren er 0 for $x = 2$. Brøken er negativ mellom dem. Svaret er $-3 \leq x < 2$, altså $x \in [-3, 2\rangle$.

  Vanlig feil: å skrive $-3 \leq x \leq 2$. For $x = 2$ er brøken ikke definert.
- **Parameter fra faktorsetningen**: $$x - a \text{ er en faktor} \quad\Leftrightarrow\quad P(a) = 0$$

  Når et polynom inneholder en ukjent konstant, kan faktorsetningen bestemme den. Skal $x - a$ være en faktor, må $P(a) = 0$. Det gir en likning der konstanten er den eneste ukjente.

  Fremgangsmåte:

  1. Sett inn $x = a$ i $P(x)$.
  2. Sett uttrykket lik 0, og løs for konstanten.
  3. Sett konstanten inn i $P(x)$, og fortsett med polynomdivisjon.

  Eksempel: Bestem $k$ slik at $x - 2$ er en faktor i $P(x) = x^3 + kx^2 + 3x - 10$:

  $$P(2) = 8 + 4k + 6 - 10 = 4k + 4 = 0 \;\Rightarrow\; k = -1$$

  Divisjon gir $(x^3 - x^2 + 3x - 10) : (x - 2) = x^2 + x + 5$. Denne har $D = 1 - 20 < 0$, så $x = 2$ er eneste løsning av $P(x) = 0$.

  Vanlig feil: å sette inn $x = -2$ når faktoren er $x - 2$.

## Nøkkelpunkter
- Faktoriser helt før du lager fortegnslinje. Bruk [tredjegradslikninger](kb:1t/polynomdivisjon/tredjegradslikninger) for å finne faktorene.

  Fortegnslinjen virker bare når hver faktor er av første grad, eller har kjent fortegn. En andregradsfaktor som ikke er faktorisert, kan skifte fortegn to steder uten at du ser det. Faktoriser derfor helt før du lager linjen.

  Fremgangsmåte for et tredjegradspolynom:

  1. Finn ett nullpunkt $a$ ved å prøve tall som går opp i konstantleddet.
  2. Del på $x - a$.
  3. Faktoriser andregradskvotienten med nullpunktene.
  4. Lag fortegnslinje for de tre faktorene.

  Eksempel: $x^3 - 2x^2 - 5x + 6 > 0$. Her er $P(1) = 0$, og divisjon gir

  $$x^3 - 2x^2 - 5x + 6 = (x - 1)(x^2 - x - 6) = (x - 1)(x - 3)(x + 2)$$

  Fortegnslinjen gir $-2 < x < 1$ eller $x > 3$.

  Har andregradsfaktoren ingen nullpunkter, har den samme fortegn overalt, og da kan den stå som den er.

  Vanlig feil: å lage én linje for $x^2 - x - 6$ som om den bare skiftet fortegn ett sted.
- Gang aldri opp med nevneren i en ulikhet. Den kan være negativ, og da snur tegnet.

  I en likning kan du gange med nevneren på begge sider. I en ulikhet går ikke det, fordi du ikke vet fortegnet til nevneren. Er nevneren negativ, skal tegnet snus, og er den positiv, skal det ikke snus. Nevneren skifter fortegn, så svaret blir feil for noen $x$.

  Fremgangsmåte: Flytt alt over på én side. Skriv det som én brøk med felles nevner. Lag fortegnslinje for teller og nevner.

  Eksempel: $\frac{3}{x - 1} > 1$. Ganger du med $x - 1$, får du $x < 4$. Men $x = 0$ gir $\frac{3}{-1} = -3$, som ikke er større enn 1. Riktig er

  $$\frac{3}{x - 1} - 1 > 0 \;\Leftrightarrow\; \frac{3 - (x - 1)}{x - 1} > 0 \;\Leftrightarrow\; \frac{4 - x}{x - 1} > 0$$

  Fortegnslinjen gir $1 < x < 4$.

  Vanlig feil: å glemme parentesen rundt $x - 1$ når du lager felles nevner.
- Marker nullpunktene til nevneren med et kryss på fortegnslinjen.

  På fortegnslinjen markerer du nullpunktene til telleren med 0. Der er uttrykket lik null. Der nevneren er null, er uttrykket ikke definert. Det markerer du med et kryss. Krysset minner deg om at den verdien aldri skal være med i svaret.

  Fremgangsmåte: Tegn linjene for alle faktorene. På linjen for hele brøken skriver du 0 under tellerens nullpunkter og et kryss under nevnerens.

  Eksempel: $\frac{(x + 2)(x - 2)}{x - 1}$. Svarlinjen får 0 i $x = -2$ og $x = 2$, og et kryss i $x = 1$. Brøken er negativ for $x < -2$ og for $1 < x < 2$. Ulikheten med $\leq 0$ gir derfor

  $$x \leq -2 \quad \text{eller} \quad 1 < x \leq 2$$

  Vanlig feil: å markere nevnerens nullpunkt med 0. Da kommer det lett med i svaret når tegnet er $\leq$.
- Skissen av grafen er en god kontroll: der grafen er under $x$-aksen, er $f(x) < 0$.

  Fortegnslinjen og grafen viser det samme. $f(x) < 0$ betyr at punktet $(x, f(x))$ ligger under $x$-aksen. En rask skisse viser hvilke intervaller som ligger under og over. Stemmer ikke skissen med fortegnslinjen, har du gjort en feil.

  Fremgangsmåte for en skisse av et polynom:

  1. Marker nullpunktene på $x$-aksen.
  2. Bruk fortegnet til leddet med høyest grad. Er $x^3$-leddet positivt, kommer grafen nedenfra til venstre. Er det negativt, kommer den ovenfra.
  3. La grafen krysse aksen i hvert nullpunkt.

  Eksempel: $f(x) = -(x + 1)(x - 2)(x - 4)$ har negativt $x^3$-ledd. Grafen kommer ovenfra, krysser i $-1$, går under aksen, krysser i $2$, går over og krysser igjen i $4$. Derfor er $f(x) < 0$ for $-1 < x < 2$ eller $x > 4$. Kontroll: $f(0) = -(1)(-2)(-4) = -8 < 0$.

  Vanlig feil: å skissere en tredjegradsgraf som en parabel.

## Eksamensoppgaver
### eksamen-4: Tredjegradsulikhet med skisse
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING
- regel: fortegnslinje

#### a)
Funksjonen $f$ er gitt ved $f(x) = x^3 - 2x^2 - 5x + 6$. Løs ulikheten $f(x) < 0$, og illustrer løsningen med en skisse av grafen.

##### Hint
$f(1) = 0$. Del med $x - 1$, faktoriser videre og lag fortegnslinje.

##### Løsning
$f(1) = 1 - 2 - 5 + 6 = 0$.
$$(x^3 - 2x^2 - 5x + 6) : (x - 1) = x^2 - x - 6 = (x - 3)(x + 2)$$
$$f(x) = (x + 2)(x - 1)(x - 3)$$
Fortegnslinjen gir at $f(x) < 0$ når
$$x < -2 \quad\text{eller}\quad 1 < x < 3$$
Skissen: grafen kommer nedenfra, skjærer $x$-aksen i $-2$, går gjennom $(0, 6)$, skjærer i $1$, går under aksen og skjærer igjen i $3$. Den ligger under $x$-aksen akkurat på intervallene over.

##### Svar
tekst

## Øvingsoppgaver
### oving-4: Rasjonal ulikhet
- nivå: vanskelig
- regel: rasjonal-ulikhet, fortegnslinje

#### a)
Løs ulikheten $$\frac{x^2 - 4}{x - 1} \leq 0$$

##### Hint
Faktoriser telleren. Lag fortegnslinje for $x + 2$, $x - 2$ og $x - 1$. Husk at $x = 1$ ikke kan være med.

##### Løsning
$$\frac{(x + 2)(x - 2)}{x - 1} \leq 0$$
Fortegnslinjen gir negativ brøk for $x < -2$ og for $1 < x < 2$. Brøken er 0 for $x = -2$ og $x = 2$, mens $x = 1$ ikke er definert.
$$x \leq -2 \quad\text{eller}\quad 1 < x \leq 2$$

##### Svar
tekst

### oving-5: Bestem en parameter
- nivå: vanskelig
- regel: parameter-fra-faktorsetningen

#### a)
Bestem $k$ slik at $x - 2$ er en faktor i $P(x) = x^3 + kx^2 - 4x + 12$.

##### Hint
Bruk faktorsetningen: $P(2) = 0$.

##### Løsning
$$P(2) = 8 + 4k - 8 + 12 = 4k + 12 = 0 \quad\Rightarrow\quad k = -3$$

##### Svar
tall: -3

#### b)
Løs likningen $P(x) = 0$ med denne verdien av $k$.

##### Hint
Del $P(x)$ på $x - 2$.

##### Løsning
$$(x^3 - 3x^2 - 4x + 12) : (x - 2) = x^2 - x - 6 = (x - 3)(x + 2)$$
Løsningene er $x = -2$, $x = 2$ og $x = 3$.

##### Svar
løsninger: -2; 2; 3

## Flervalg
### flervalg-1
- regel: fortegnslinje

Løs ulikheten $(x + 1)(x - 2)(x - 4) > 0$.

- [x] $-1 < x < 2$ eller $x > 4$
  Riktig. Antall negative faktorer er 3, 2, 1 og 0 i de fire intervallene. Produktet er positivt der antallet er partall: $-1 < x < 2$ og $x > 4$.
- [ ] $x < -1$ eller $2 < x < 4$
  Det er der produktet er negativt. Til venstre for $-1$ er alle tre faktorene negative, og da er produktet negativt.
- [ ] $x > 4$
  Du har bare tatt med intervallet der alle faktorene er positive. Også med to negative faktorer er produktet positivt.
- [ ] $-1 < x < 4$
  Du har glemt at fortegnet skifter i $x = 2$. For $x = 3$ er produktet $4 \cdot 1 \cdot (-1) = -4 < 0$.

### flervalg-2
- regel: fortegnslinje

Løs ulikheten $(x - 1)^2(x + 3) < 0$.

- [x] $x < -3$
  Riktig. $(x - 1)^2 \geq 0$ og skifter ikke fortegn. Produktet er negativt der $x + 3 < 0$, og det er 0 for $x = 1$.
- [ ] $x < -3$ eller $x > 1$
  Du har antatt at fortegnet skifter i $x = 1$. En faktor i andre potens skifter ikke fortegn. For $x = 2$ er uttrykket $1 \cdot 5 = 5 > 0$.
- [ ] $-3 < x < 1$
  Der er $x + 3 > 0$ og $(x - 1)^2 > 0$, så produktet er positivt.
- [ ] $x < 1$
  Du har behandlet $(x - 1)^2$ som negativ til venstre for 1. Et kvadrat er aldri negativt. For $x = 0$ er uttrykket $1 \cdot 3 = 3 > 0$.

### flervalg-3
- regel: fortegnslinje

Løs ulikheten $x(x - 3) \leq 0$.

- [x] $0 \leq x \leq 3$
  Riktig. Produktet er negativt mellom nullpunktene og 0 i $x = 0$ og $x = 3$. Med $\leq$ er nullpunktene med.
- [ ] $0 < x < 3$
  Med $\leq$ er også nullpunktene med, for der er produktet 0.
- [ ] $x \leq 0$ eller $x \geq 3$
  Der er produktet positivt eller 0. For $x = -1$ er $x(x - 3) = 4 > 0$.
- [ ] $x \leq 3$
  Du har delt på $x$. Det er ikke lov i en ulikhet, for $x$ kan være negativ. For $x = -1$ er $x(x - 3) = 4$, som ikke er $\leq 0$.

### flervalg-4
- regel: rasjonal-ulikhet

Løs ulikheten $\frac{x - 4}{x + 1} \geq 0$.

- [x] $x < -1$ eller $x \geq 4$
  Riktig. Brøken er positiv utenfor nullpunktene og 0 for $x = 4$. For $x = -1$ er nevneren 0, så den verdien er aldri med.
- [ ] $x \leq -1$ eller $x \geq 4$
  For $x = -1$ er nevneren 0, og brøken er ikke definert. Nevnerens nullpunkt er aldri med.
- [ ] $-1 < x \leq 4$
  Der er brøken negativ eller 0. For $x = 0$ er brøken $\frac{-4}{1} = -4 < 0$.
- [ ] $x \geq 4$
  Du har glemt intervallet til venstre. For $x = -2$ er brøken $\frac{-6}{-1} = 6 > 0$.

### flervalg-5
- regel: rasjonal-ulikhet

Løs ulikheten $\frac{2}{x - 3} > 1$.

- [x] $3 < x < 5$
  Riktig. $\frac{2}{x - 3} - 1 = \frac{2 - (x - 3)}{x - 3} = \frac{5 - x}{x - 3} > 0$. Fortegnslinjen gir positiv brøk mellom 3 og 5.
- [ ] $x < 5$
  Du har ganget opp med nevneren. Den er negativ for $x < 3$, og da skulle tegnet snus. For $x = 0$ er $\frac{2}{-3} < 1$.
- [ ] $x < 3$ eller $x > 5$
  Der er $\frac{5 - x}{x - 3}$ negativ. For $x = 6$ er $\frac{2}{3} < 1$.
- [ ] $3 \leq x \leq 5$
  For $x = 3$ er brøken ikke definert, og for $x = 5$ er $\frac{2}{2} = 1$, som ikke er større enn 1.

### flervalg-6
- regel: parameter-fra-faktorsetningen

Bestem $k$ slik at $x - 3$ er en faktor i $P(x) = x^3 - 2x^2 + kx - 6$.

- [x] $k = -1$
  Riktig. $P(3) = 27 - 18 + 3k - 6 = 3 + 3k = 0$, så $k = -1$.
- [ ] $k = -17$
  Du har satt inn $x = -3$. Faktoren $x - 3$ er null for $x = 3$.
- [ ] $k = 1$
  Fortegnsfeil. $3 + 3k = 0$ gir $3k = -3$, altså $k = -1$.
- [ ] $k = -5$
  Du har mistet minustegnet foran 6: $27 - 18 + 3k + 6 = 0$. Riktig er $3 + 3k = 0$.

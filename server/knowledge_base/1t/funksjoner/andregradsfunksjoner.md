---
tittel: Andregradsfunksjoner
rekkefølge: 1
---
Grafen til en andregradsfunksjon er en parabel. Den er symmetrisk om en loddrett linje gjennom topp- eller bunnpunktet, midt mellom nullpunktene.

## Regler
- **Standardform** ($a \neq 0$): $$f(x) = ax^2 + bx + c$$

  I standardform er funksjonen en sum av et $x^2$-ledd, et $x$-ledd og et konstantledd. Kravet $a \neq 0$ sikrer at $x^2$-leddet finnes. Ellers er funksjonen lineær. Grafen er en parabel.

  Hvert tall forteller noe. $a$ bestemmer om parabelen vender den hule siden opp eller ned, og hvor smal den er. $c$ er skjæringen med $y$-aksen. $a$ og $b$ gir sammen symmetrilinjen.

  Standardformen er nyttig når du skal finne $f(0)$, finne symmetrilinjen eller derivere. Nullpunktform og toppunktform er bedre når du skal lese av nullpunkter eller ekstremalpunkt.

  Eksempel: $f(x) = 2x^2 - 8x + 6$ har $a = 2$, $b = -8$ og $c = 6$. Parabelen vender den hule siden opp og skjærer $y$-aksen i $(0, 6)$.

  Vanlig feil: å lese av feil fortegn. Her er $b = -8$, ikke $8$.
- **Symmetrilinje**: $$x = -\frac{b}{2a}$$

  Parabelen er symmetrisk om en loddrett linje. Topp- eller bunnpunktet ligger på linjen, og nullpunktene ligger like langt fra den på hver side.

  Hvorfor: Med $D = b^2 - 4ac$ er nullpunktene $x = \frac{-b \pm \sqrt{D}}{2a}$. Midt mellom dem er gjennomsnittet, og rot-leddene faller bort:

  $$x = \frac{1}{2}\left(\frac{-b + \sqrt{D}}{2a} + \frac{-b - \sqrt{D}}{2a}\right) = -\frac{b}{2a}$$

  Formelen gjelder også når parabelen ikke har nullpunkter. Du får samme svar ved å løse $f'(x) = 0$.

  Eksempel: $f(x) = 2x^2 - 8x + 6$ gir

  $$x = -\frac{-8}{2 \cdot 2} = 2$$

  Siden $f(2) = 8 - 16 + 6 = -2$, er bunnpunktet $(2, -2)$.

  Vanlig feil: å miste et minustegn når $b$ er negativ. Her er $-\frac{-8}{4} = 2$, ikke $-2$.
- **Nullpunktform** (nullpunkter $x_1$ og $x_2$): $$f(x) = a(x - x_1)(x - x_2)$$

  Er $x_1$ og $x_2$ nullpunktene, kan funksjonen skrives som et produkt. Et produkt er null når én av faktorene er null. Derfor er $f(x_1) = 0$ og $f(x_2) = 0$, og du leser nullpunktene rett av. Tallet $a$ er det samme som i standardformen.

  Bruk formen når du kjenner nullpunktene og skal finne funksjonsuttrykket, eller når du løser ulikheter med fortegnslinje.

  Eksempel: $f(x) = 2x^2 - 8x + 6$ har nullpunktene $x = 1$ og $x = 3$, så

  $$f(x) = 2(x - 1)(x - 3)$$

  Kontroll: $2(x^2 - 4x + 3) = 2x^2 - 8x + 6$.

  Formen finnes bare når parabelen skjærer eller berører $x$-aksen.

  Vanlig feil: å glemme $a$ foran parentesene. $(x - 1)(x - 3)$ har de samme nullpunktene, men er en annen funksjon. Pass også på fortegnet: nullpunktet $x = -2$ gir faktoren $(x + 2)$.
- **Toppunktform** (ekstremalpunkt $(p, q)$): $$f(x) = a(x - p)^2 + q$$

  I toppunktformen leser du ekstremalpunktet $(p, q)$ rett av. Siden $(x - p)^2 \geq 0$, er $a(x - p)^2$ aldri negativt når $a > 0$. Da er $f(x) \geq q$, med likhet bare for $x = p$. Altså er $(p, q)$ et bunnpunkt. Når $a < 0$, er $(p, q)$ et toppunkt av samme grunn.

  Du får formen fra standardformen med fullstendig kvadrat, eller ved å regne ut $p = -\frac{b}{2a}$ og $q = f(p)$.

  Eksempel:

  $$2x^2 - 8x + 6 = 2(x^2 - 4x) + 6 = 2\left((x - 2)^2 - 4\right) + 6 = 2(x - 2)^2 - 2$$

  Bunnpunktet er $(2, -2)$.

  Vanlig feil: å lese av feil fortegn for $p$. $f(x) = (x + 3)^2 + 1$ har ekstremalpunktet $(-3, 1)$, ikke $(3, 1)$.

## Nøkkelpunkter
- $a > 0$ gir bunnpunkt (hul side opp), $a < 0$ gir toppunkt.

  Langt ut til begge sider er $ax^2$ det leddet som dominerer. Er $a > 0$, blir $f(x)$ stor og positiv både for store positive og store negative $x$. Grafen går da opp på begge sider og har et bunnpunkt. Er $a < 0$, går grafen ned på begge sider og har et toppunkt.

  Sjekk fortegnet til $a$ først. Da vet du om du leter etter største eller minste verdi, og du kan kontrollere en skisse.

  Eksempel: $f(x) = -x^2 + 4x$ har $a = -1 < 0$, så grafen har et toppunkt. Symmetrilinjen er

  $$x = -\frac{4}{2 \cdot (-1)} = 2$$

  og $f(2) = -4 + 8 = 4$. Toppunktet er $(2, 4)$.

  Tips: Jo større tallverdien til $a$ er, jo smalere er parabelen.

  Vanlig feil: å se på fortegnet til $b$ eller $c$ i stedet for $a$.
- Konstantleddet $c$ er skjæringen med $y$-aksen: $f(0) = c$.

  Grafen skjærer $y$-aksen der $x = 0$. Setter du inn $x = 0$ i standardformen, blir $ax^2$ og $bx$ null, og bare $c$ står igjen. Derfor er $f(0) = c$, og grafen går gjennom $(0, c)$.

  Bruk dette som en rask kontroll av et funksjonsuttrykk. Det er også nyttig når du skal finne $a$ fra nullpunktene og skjæringen med $y$-aksen.

  Eksempel: $f(x) = 3x^2 - 2x - 5$ skjærer $y$-aksen i $(0, -5)$.

  Er funksjonen gitt i en annen form, må du regne ut $f(0)$. For $f(x) = 2(x - 1)(x - 3)$ er $f(0) = 2 \cdot (-1) \cdot (-3) = 6$.

  Vanlig feil: å tro at det siste tallet i enhver form er skjæringen med $y$-aksen. I $f(x) = 2(x - 2)^2 - 2$ er $f(0) = 8 - 2 = 6$, ikke $-2$.
- Med nullpunktene og ett punkt til kan du bestemme $a$ i nullpunktformen.

  Nullpunktene bestemmer parabelen nesten helt. Alle funksjoner $a(x - x_1)(x - x_2)$ har de samme nullpunktene, men de er strukket ulikt. Ett punkt til låser $a$, fordi det gir én likning med én ukjent.

  Fremgangsmåte:

  1. Skriv $f(x) = a(x - x_1)(x - x_2)$ med de kjente nullpunktene.
  2. Sett inn koordinatene til det andre punktet.
  3. Løs likningen for $a$.
  4. Multipliser ut hvis oppgaven ber om standardform.

  Eksempel: Nullpunktene er $x = -1$ og $x = 3$, og grafen går gjennom $(1, 8)$:

  $$f(1) = a(1 + 1)(1 - 3) = -4a = 8 \;\Rightarrow\; a = -2$$

  Altså er $f(x) = -2(x + 1)(x - 3) = -2x^2 + 4x + 6$.

  Vanlig feil: å bruke et av nullpunktene som det ekstra punktet. Det gir $0 = 0$ og sier ingenting om $a$.
- Én dobbel rot betyr at ekstremalpunktet ligger på $x$-aksen: $f(x) = a(x - p)^2$.

  En dobbel rot betyr at $x_1 = x_2 = p$. Nullpunktformen blir da $a(x - p)(x - p) = a(x - p)^2$. Det er toppunktformen med $q = 0$. Ekstremalpunktet er altså $(p, 0)$, og det ligger på $x$-aksen. Grafen berører $x$-aksen der uten å krysse den. I abc-formelen svarer dette til $b^2 - 4ac = 0$.

  Eksempel: Finn en andregradsfunksjon med ett nullpunkt i $x = 3$ og $f(0) = 18$. Skriv $f(x) = a(x - 3)^2$. Da er $f(0) = 9a = 18$, så $a = 2$:

  $$f(x) = 2(x - 3)^2 = 2x^2 - 12x + 18$$

  Kontroll: $b^2 - 4ac = 144 - 4 \cdot 2 \cdot 18 = 0$.

  Vanlig feil: å tro at grafen krysser $x$-aksen i en dobbel rot. Fortegnet til $f(x)$ skifter ikke der.
- Koble til [ulikheter](kb:1t/likninger-og-ulikheter/ulikheter): $f(x) > k$ løses ved å finne hvor grafen ligger over linjen $y = k$.

  $f(x) > k$ spør hvilke $x$ som gir en funksjonsverdi over $k$. På grafen er det der parabelen ligger over den vannrette linjen $y = k$. Skjæringspunktene mellom grafen og linjen er grensene, og dem finner du ved å løse $f(x) = k$.

  Fremgangsmåte:

  1. Løs $f(x) = k$ for å finne skjæringspunktene.
  2. Bruk formen til parabelen. Med $a > 0$ ligger grafen over linjen utenfor skjæringspunktene. Med $a < 0$ ligger den over mellom dem.
  3. Skriv svaret som intervaller, eller bruk en fortegnslinje.

  Eksempel: $f(x) = x^2 - 2x$ og $f(x) > 3$. Likningen $x^2 - 2x - 3 = 0$ gir $x = -1$ og $x = 3$. Parabelen vender den hule siden opp, så den ligger over linjen utenfor skjæringspunktene:

  $$x < -1 \quad \text{eller} \quad x > 3$$

  Vanlig feil: å svare med skjæringspunktene alene. Svaret på en ulikhet er ett eller flere intervaller.

## Eksamensoppgaver
### eksamen-1: Funksjonsuttrykk fra nullpunkter og en ulikhet
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Grafen til en andregradsfunksjon $f$ skjærer $x$-aksen i $(-2, 0)$ og $(5, 0)$ og $y$-aksen i $(0, 20)$. Bestem $f(x)$.

##### Hint
Start med nullpunktformen $f(x) = a(x + 2)(x - 5)$, og bruk $f(0) = 20$ til å finne $a$.

##### Løsning
$$f(0) = a \cdot 2 \cdot (-5) = -10a = 20 \quad\Rightarrow\quad a = -2$$
$$f(x) = -2(x + 2)(x - 5) = -2x^2 + 6x + 20$$

#### b)
Løs ulikheten $f(x) > 12$.

##### Hint
Flytt 12 over, del på $-2$ (husk å snu tegnet) og faktoriser.

##### Løsning
$$-2x^2 + 6x + 20 > 12 \quad\Rightarrow\quad -2x^2 + 6x + 8 > 0 \quad\Rightarrow\quad x^2 - 3x - 4 < 0$$
$$(x - 4)(x + 1) < 0 \quad\Rightarrow\quad -1 < x < 4$$

### eksamen-2: Bunnpunktet fra nullpunktformen
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = (x + 5)(x - 1)$. Bestem koordinatene til bunnpunktet på grafen til $f$.

##### Hint
Symmetrilinjen ligger midt mellom nullpunktene.

##### Løsning
Nullpunktene er $x = -5$ og $x = 1$. Symmetrilinjen er $x = \frac{-5 + 1}{2} = -2$.
$$f(-2) = 3 \cdot (-3) = -9$$
Bunnpunktet er $(-2, -9)$.

### eksamen-3: Andregradsfunksjon med ett nullpunkt
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 3
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En andregradsfunksjon har nøyaktig ett nullpunkt, og grafen skjærer $y$-aksen i $(0, 4)$. Bestem et mulig funksjonsuttrykk.

##### Hint
Ett nullpunkt betyr at funksjonen kan skrives $a(x - p)^2$.

##### Løsning
Vi velger $a = 1$. Da må $p^2 = 4$, for eksempel $p = 2$:
$$f(x) = (x - 2)^2 = x^2 - 4x + 4$$
Kontroll: $f(0) = 4$, og $f(x) = 0$ bare for $x = 2$. Også for eksempel $(x + 2)^2$ eller $4(x - 1)^2$ er riktige svar.

## Øvingsoppgaver
### oving-1: Finn bunnpunktet
- nivå: lett

#### a)
Finn bunnpunktet på grafen til $f(x) = x^2 - 6x + 5$.

##### Hint
Bruk $x = -\frac{b}{2a}$.

##### Løsning
$$x = -\frac{-6}{2 \cdot 1} = 3, \qquad f(3) = 9 - 18 + 5 = -4$$
Bunnpunktet er $(3, -4)$.

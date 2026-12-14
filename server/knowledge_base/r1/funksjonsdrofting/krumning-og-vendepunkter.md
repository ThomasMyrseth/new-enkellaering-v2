---
tittel: Krumning og vendepunkter
rekkefølge: 2
---
Den andrederiverte forteller hvordan grafen krummer. Et vendepunkt er der krumningen skifter, og der vokser eller avtar funksjonen raskest.

## Regler
- **Krumning**: $$f''(x) > 0 \Rightarrow \text{hul side opp} \qquad f''(x) < 0 \Rightarrow \text{hul side ned}$$

  $f''$ er den deriverte av $f'$. Er $f''(x) > 0$, vokser $f'$, så tangentene blir brattere og brattere oppover. Grafen bøyer seg da oppover som en skål: hul side opp. Er $f''(x) < 0$, avtar $f'$, og grafen bøyer seg nedover: hul side ned.

  Bruk en fortegnslinje for $f''$ når oppgaven spør hvor grafen krummer opp eller ned.

  Eksempel: $f(x) = x^3 - 3x$ har $f''(x) = 6x$. Grafen har hul side ned for $x < 0$ og hul side opp for $x > 0$.

  Vanlig feil: å blande krumning med vekst. $f(x) = e^{-x}$ avtar overalt, men har hul side opp, fordi $f''(x) = e^{-x} > 0$.
- **Vendepunkt** ($f''$ skifter fortegn i $a$): $$f''(a) = 0$$

  Et vendepunkt er et punkt på grafen der krumningen skifter, fra hul side opp til hul side ned eller omvendt. Der skifter $f''$ fortegn, og da må $f''(a) = 0$. Likningen gir kandidatene. Fortegnslinjen avgjør hvilke som er vendepunkter.

  Slik gjør du det: løs $f''(x) = 0$, lag fortegnslinje for $f''$, og regn ut $f(a)$.

  Eksempel: $f(x) = x^3 - 3x^2 + 1$ gir $f''(x) = 6x - 6$. Den er 0 for $x = 1$, negativ til venstre og positiv til høyre. Med $f(1) = 1 - 3 + 1 = -1$ er vendepunktet $(1, -1)$.

  Vanlig feil: å stoppe når $f''(a) = 0$ uten å sjekke fortegnsskiftet.
- **Vendetangent**: $$y = f'(a)(x - a) + f(a)$$

  Vendetangenten er tangenten i vendepunktet $(a, f(a))$. Formelen er den vanlige tangentformelen, med $a$ lik $x$-verdien til vendepunktet. Den spesielle egenskapen er at tangenten krysser grafen der, fordi grafen skifter side av tangenten når krumningen skifter.

  Eksempel: $f(x) = x^3 - 3x^2 + 1$ har vendepunktet $(1, -1)$. Vi har $f'(x) = 3x^2 - 6x$, så $f'(1) = -3$. Vendetangenten er

  $$y = -3(x - 1) - 1 = -3x + 2$$

  Vanlig feil: å bruke $f''(a)$ som stigningstall. Den er alltid 0 i vendepunktet. Stigningstallet er $f'(a)$.

## Nøkkelpunkter
- I et vendepunkt har $f'$ et ekstremalpunkt. Det er der veksten er størst eller minst, for eksempel i en logistisk modell.

  $f''$ er den deriverte av $f'$. Når $f''$ skifter fortegn i $a$, går $f'$ fra å vokse til å avta eller omvendt. Da har $f'$ et toppunkt eller et bunnpunkt i $a$. Grafen til $f$ er altså brattest i vendepunktet.

  Slik bruker du det: Spør oppgaven når noe vokser raskest, finner du vendepunktet. Spør den hvor raskt, regner du ut $f'(a)$ i vendepunktet.

  Eksempel: $f(x) = x^3 - 3x^2 + 1$ har vendepunkt i $x = 1$. Der har $f'(x) = 3x^2 - 6x$ sitt bunnpunkt, $f'(1) = -3$. Grafen faller altså raskest i $x = 1$. I en logistisk modell vokser bestanden raskest i vendepunktet, når den er halvparten av bæreevnen.

  Vanlig feil: å svare med toppunktet til $f$. Der er veksten 0, ikke størst.
- $f''(a) = 0$ er ikke nok: $f(x) = x^4$ har $f''(0) = 0$, men intet vendepunkt. Sjekk fortegnsskiftet.

  For $f(x) = x^4$ er $f''(x) = 12x^2$. Den er 0 i $x = 0$, men positiv på begge sider. Grafen har hul side opp hele veien, og $(0, 0)$ er et bunnpunkt, ikke et vendepunkt.

  Slik gjør du det: faktoriser $f''(x)$ og lag en fortegnslinje. En faktor som $(x - a)^2$ skifter ikke fortegn i $a$, så den gir ikke vendepunkt.

  Eksempel: $f(x) = x^4 - 4x^3$ har

  $$f''(x) = 12x^2 - 24x = 12x(x - 2)$$

  Fortegnet er $+$, $-$, $+$, så begge nullpunktene gir vendepunkter. Med $f(0) = 0$ og $f(2) = 16 - 32 = -16$ blir de $(0, 0)$ og $(2, -16)$.
- Oppgi vendepunktet som et punkt $(a, f(a))$.

  Et vendepunkt er et punkt på grafen. Svaret skal derfor ha både $x$- og $y$-koordinat. $y$-verdien finner du ved å sette $a$ inn i den opprinnelige funksjonen $f$.

  Eksempel: $f(x) = x^3 + 3x^2 - 2$ har $f''(x) = 6x + 6$. Den skifter fortegn i $x = -1$. Da er

  $$f(-1) = -1 + 3 - 2 = 0$$

  så vendepunktet er $(-1, 0)$.

  Vanlig feil: å bare svare $x = -1$, eller å sette $a$ inn i $f''$ eller $f'$. $f''(a)$ er alltid 0 i et vendepunkt og sier ingenting om hvor punktet ligger.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-2: Full drøfting av et tredjegradspolynom
- nivå: middels

#### a)
Finn topp-, bunn- og vendepunktet til $f(x) = x^3 - 6x^2 + 9x + 1$.

##### Hint
Faktoriser $f'(x) = 3x^2 - 12x + 9$, og løs $f''(x) = 0$.

##### Løsning
$$f'(x) = 3(x - 1)(x - 3) \qquad f''(x) = 6x - 12$$
$f'$ skifter fra $+$ til $-$ i $x = 1$ og fra $-$ til $+$ i $x = 3$. $f''$ skifter fortegn i $x = 2$.
$$f(1) = 5 \qquad f(3) = 1 \qquad f(2) = 3$$
Toppunkt $(1, 5)$, bunnpunkt $(3, 1)$ og vendepunkt $(2, 3)$.

### oving-3: Vendetangent
- nivå: vanskelig

#### a)
Finn vendepunktet og likningen for vendetangenten til $f(x) = x e^{-x}$.

##### Hint
$f'(x) = (1 - x)e^{-x}$. Deriver én gang til med produktregelen.

##### Løsning
$$f''(x) = -e^{-x} - (1 - x)e^{-x} = (x - 2)e^{-x}$$
$f''$ skifter fortegn i $x = 2$, så vendepunktet er $\left(2, 2e^{-2}\right)$.
$$f'(2) = -e^{-2}$$
$$y = -e^{-2}(x - 2) + 2e^{-2} = -e^{-2}x + 4e^{-2}$$

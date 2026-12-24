---
tittel: Rasjonale funksjoner og asymptoter
rekkefølge: 2
---
En rasjonal funksjon er en brøk med polynomer i teller og nevner. Grafen har ofte en vertikal asymptote der nevneren er 0 og en horisontal asymptote når $x$ blir stor.

## Regler
- **Vertikal asymptote** ($q(a) = 0$ og $p(a) \neq 0$): $$f(x) = \frac{p(x)}{q(x)} \quad\Rightarrow\quad x = a$$

  Nær $x = a$ blir nevneren et svært lite tall, mens telleren nærmer seg et tall som ikke er null. Å dele et vanlig tall på noe nær null gir et svært stort tall, positivt eller negativt. Grafen skyter derfor opp eller ned langs den loddrette linjen $x = a$ uten å nå den. I selve punktet er $f$ ikke definert.

  Fremgangsmåte: Finn nullpunktene til nevneren. Sjekk at telleren ikke er 0 i de samme punktene.

  Eksempel: $f(x) = \frac{2x + 1}{x - 3}$. Nevneren er 0 for $x = 3$, og telleren er $2 \cdot 3 + 1 = 7 \neq 0$. Vertikal asymptote: $x = 3$. Like ved asymptoten er

  $$f(3{,}01) = \frac{7{,}02}{0{,}01} = 702$$

  Vanlig feil: å lete etter vertikale asymptoter der telleren er 0. Der ligger nullpunktene.
- **Horisontal asymptote for $\frac{ax + b}{cx + d}$** ($c \neq 0$): $$y = \frac{a}{c}$$

  Når $x$ blir svært stor, betyr konstantleddene $b$ og $d$ nesten ingenting i forhold til $ax$ og $cx$. Da er $f(x) \approx \frac{ax}{cx} = \frac{a}{c}$. Det ser du også ved å dele teller og nevner på $x$:

  $$\frac{ax + b}{cx + d} = \frac{a + \frac{b}{x}}{c + \frac{d}{x}}$$

  Når $x$ blir stor, går $\frac{b}{x}$ og $\frac{d}{x}$ mot 0, og brøken går mot $\frac{a}{c}$. Det gjelder både for store positive og store negative $x$.

  Eksempel: $f(x) = \frac{6x + 4}{3x - 6}$ har horisontal asymptote $y = \frac{6}{3} = 2$. For $x = 1000$ er $f(x) = \frac{6004}{2994} \approx 2{,}005$.

  Vanlig feil: å bruke konstantleddene og skrive $y = \frac{b}{d}$. Det er $f(0)$, altså skjæringen med $y$-aksen.
- **Nullpunkt** ($q(x) \neq 0$): $$\frac{p(x)}{q(x)} = 0 \quad\Leftrightarrow\quad p(x) = 0$$

  En brøk er null bare når telleren er null. Nevneren kan ikke gjøre brøken til null, og den kan ikke være null, for da er brøken ikke definert. Derfor finner du nullpunktene ved å løse $p(x) = 0$. Så sjekker du at nevneren ikke er null i de samme punktene.

  Eksempel: $f(x) = \frac{x^2 - 4}{x + 1}$. Telleren er null for $x = 2$ og $x = -2$. Nevneren er $3$ og $-1$ der, altså ikke null. Begge er nullpunkter.

  Vanlig feil: å ta med en verdi der også nevneren er null. $\frac{x - 2}{x^2 - 4}$ har ikke nullpunkt i $x = 2$, fordi funksjonen ikke er definert der.

## Nøkkelpunkter
- Sjekk at telleren ikke også er 0 der nevneren er 0. Da kan det være et hull i grafen i stedet for en asymptote.

  Er både telleren og nevneren null for $x = a$, har de en felles faktor $(x - a)$. Den kan forkortes bort. Funksjonen er da lik en enklere funksjon overalt unntatt i $x = a$, der den ikke er definert. Grafen har et hull i stedet for en asymptote.

  Fremgangsmåte: Faktoriser teller og nevner, og forkort felles faktorer. Bare nullpunkter i nevneren som blir igjen, gir vertikale asymptoter.

  Eksempel:

  $$f(x) = \frac{x^2 - 1}{x - 1} = \frac{(x + 1)(x - 1)}{x - 1} = x + 1, \quad x \neq 1$$

  Grafen er linjen $y = x + 1$ med et hull i punktet $(1, 2)$. Den har ingen asymptote.

  Vanlig feil: å svare «$x = 1$ er vertikal asymptote» bare fordi nevneren er null der.
- Når teller og nevner har samme grad, er den horisontale asymptoten forholdet mellom koeffisientene foran høyeste potens.

  Når $x$ blir stor, er det leddene med høyest potens som bestemmer verdien til teller og nevner. Har teller og nevner samme grad, blir forholdet mellom disse leddene et fast tall. Det tallet er den horisontale asymptoten.

  Hvorfor: Del teller og nevner på den høyeste potensen av $x$. Alle andre ledd går da mot 0, og bare koeffisientene står igjen.

  Eksempel:

  $$f(x) = \frac{4x^2 - 1}{2x^2 + x}$$

  har horisontal asymptote $y = \frac{4}{2} = 2$. For $x = 100$ er $f(100) = \frac{39\,999}{20\,100} \approx 1{,}99$.

  Vanlig feil: å glemme fortegnet eller ta feil ledd. $\frac{3 - 2x}{x + 1}$ har asymptoten $y = \frac{-2}{1} = -2$, ikke $y = 3$.
- Når nevneren har høyere grad enn telleren, er $y = 0$ horisontal asymptote.

  Når nevneren har høyere grad, vokser den mye raskere enn telleren. Brøken blir da mindre og mindre når $x$ blir stor, og nærmer seg 0. Linjen $y = 0$, altså $x$-aksen, er da horisontal asymptote.

  Eksempel: $f(x) = \frac{4}{x^2 - 4}$ har en teller av grad 0 og en nevner av grad 2. Asymptoten er $y = 0$. For $x = 10$ er $f(10) = \frac{4}{96} \approx 0{,}04$. For $x = 100$ er $f(100) = \frac{4}{9996} \approx 0{,}0004$.

  Grafen kan krysse en horisontal asymptote for små $x$. Asymptoten sier bare hva som skjer når $x$ blir stor.

  Vanlig feil: å tro at $y = 0$ betyr at funksjonen ikke har noen horisontal asymptote.
- To vertikale asymptoter krever en nevner med to nullpunkter, for eksempel $(x - 2)(x + 2)$. En nevner uten nullpunkter, som $x^2 + 1$, gir ingen vertikal asymptote.

  Hver vertikal asymptote kommer fra et nullpunkt i nevneren. Skal grafen ha to, trenger nevneren to nullpunkter, og telleren må ikke være 0 der. En nevner som aldri er 0, gir ingen vertikale asymptoter. Da er funksjonen definert for alle $x$.

  Fremgangsmåte: Vil du ha asymptotene $x = a$ og $x = b$, bruker du nevneren $(x - a)(x - b)$. Vil du unngå vertikale asymptoter, velger du en nevner som alltid er positiv, som $x^2 + 1$.

  Eksempel: $f(x) = \frac{1}{x^2 - 9} = \frac{1}{(x - 3)(x + 3)}$ har de vertikale asymptotene $x = 3$ og $x = -3$. $g(x) = \frac{3}{x^2 + 1}$ har ingen, fordi $x^2 + 1 \geq 1$ for alle $x$.

  Vanlig feil: å tro at $x^2 + 1 = 0$ gir $x = \pm 1$. Likningen har ingen løsning, fordi $x^2$ aldri er negativ.
- Skriv asymptoter som likninger: $x = 2$ og $y = 2$, ikke bare tall.

  En asymptote er en linje, og en linje beskrives med en likning. En vertikal asymptote består av alle punkter med samme $x$-verdi, altså $x = a$. En horisontal asymptote består av alle punkter med samme $y$-verdi, altså $y = k$. Skriver du bare «2», vet ikke leseren om du mener $x = 2$ eller $y = 2$.

  Eksempel: For $f(x) = \frac{6x + 4}{3x - 6}$ skriver du: «Vertikal asymptote: $x = 2$. Horisontal asymptote: $y = 2$.» Her er begge tallene 2, så uten likningene ville svaret vært tvetydig.

  Vanlig feil: å skrive den vertikale asymptoten som $y = 2$. En loddrett linje har fast $x$-verdi, så likningen er $x = 2$.

## Eksamensoppgaver
### eksamen-4: Finn asymptotene
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: vertikal-asymptote, horisontal-asymptote-for-frac-ax-b-cx-d

#### a)
En funksjon $f$ er gitt ved $$f(x) = \frac{6x + 4}{3x - 6}$$ Bestem likningene for eventuelle asymptoter til grafen til $f$.

##### Hint
Finn hvor nevneren er 0, og sjekk at telleren ikke er 0 der. Se på forholdet mellom $x$-leddene for den horisontale.

##### Løsning
Nevneren er 0 for $x = 2$, og telleren er $6 \cdot 2 + 4 = 16 \neq 0$. Vertikal asymptote: $x = 2$.

Når $x$ blir stor, nærmer $f(x)$ seg $\frac{6}{3} = 2$. Horisontal asymptote: $y = 2$.

##### Svar
[vertikal asymptote] tall: 2
[horisontal asymptote] tall: 2

### eksamen-5: Lag en rasjonal funksjon
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 3
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING
- regel: vertikal-asymptote, horisontal-asymptote-for-frac-ax-b-cx-d, nullpunkt

#### a)
En rasjonal funksjon $f$ har asymptotene $x = -1$ og $y = 3$, og nullpunktet $x = 2$. Bestem et mulig funksjonsuttrykk, og forklar hvordan du tenkte.

##### Hint
Nevneren bestemmer den vertikale asymptoten og telleren nullpunktet. Velg koeffisienten foran $x$ i telleren slik at den horisontale asymptoten blir riktig.

##### Løsning
- Vertikal asymptote $x = -1$: nevneren kan være $x + 1$.
- Nullpunkt $x = 2$: telleren må være 0 for $x = 2$, for eksempel $k(x - 2)$.
- Horisontal asymptote $y = 3$: forholdet mellom $x$-leddene må være 3, så $k = 3$.

$$f(x) = \frac{3(x - 2)}{x + 1} = \frac{3x - 6}{x + 1}$$

##### Svar
tekst

## Øvingsoppgaver
### oving-2: Asymptoter, nullpunkt og skjæring med y-aksen
- nivå: middels
- regel: vertikal-asymptote, horisontal-asymptote-for-frac-ax-b-cx-d, nullpunkt

#### a)
Funksjonen $f$ er gitt ved $f(x) = \frac{2x - 4}{x + 1}$. Finn asymptotene, nullpunktet og skjæringspunktet med $y$-aksen.

##### Hint
Se på nevneren, telleren og $f(0)$ hver for seg.

##### Løsning
- Vertikal asymptote: $x = -1$ (telleren er $-6 \neq 0$ der).
- Horisontal asymptote: $y = \frac{2}{1} = 2$.
- Nullpunkt: $2x - 4 = 0$ gir $x = 2$.
- Skjæring med $y$-aksen: $f(0) = \frac{-4}{1} = -4$, altså $(0, -4)$.

##### Svar
[vertikal asymptote] tall: -1
[horisontal asymptote] tall: 2
[nullpunkt] tall: 2
[f(0)] tall: -4

### oving-3: To vertikale asymptoter eller ingen
- nivå: vanskelig
- regel: vertikal-asymptote

#### a)
Finn et mulig uttrykk for en rasjonal funksjon $f$ med vertikale asymptoter $x = -2$ og $x = 2$, horisontal asymptote $y = 0$ og $f(0) = -1$.

##### Hint
Bruk nevneren $(x - 2)(x + 2) = x^2 - 4$ og en konstant teller.

##### Løsning
Prøv $f(x) = \frac{a}{x^2 - 4}$. Nevneren har høyere grad enn telleren, så $y = 0$ er horisontal asymptote.
$$f(0) = \frac{a}{-4} = -1 \quad\Rightarrow\quad a = 4, \qquad f(x) = \frac{4}{x^2 - 4}$$

##### Svar
tekst

#### b)
Finn et mulig uttrykk for en rasjonal funksjon $g$ uten vertikale asymptoter, med horisontal asymptote $y = 0$ og $g(0) = 2$.

##### Hint
Velg en nevner som aldri er 0.

##### Løsning
$x^2 + 1 \geq 1$ for alle $x$, så $g(x) = \frac{a}{x^2 + 1}$ har ingen vertikal asymptote. $g(0) = a = 2$ gir
$$g(x) = \frac{2}{x^2 + 1}$$

##### Svar
tekst

## Flervalg
### flervalg-1
- regel: vertikal-asymptote

Hva er den vertikale asymptoten til grafen til $f(x) = \frac{x + 4}{2x - 6}$?

- [x] $x = 3$
  Riktig. Nevneren $2x - 6 = 0$ gir $x = 3$, og telleren er $3 + 4 = 7 \neq 0$ der.
- [ ] $x = -4$
  Der er telleren 0, så $x = -4$ er et nullpunkt. Den vertikale asymptoten finner du der nevneren er 0.
- [ ] $x = -3$
  Fortegnsfeil. $2x - 6 = 0$ gir $2x = 6$, altså $x = 3$.
- [ ] $y = \frac{1}{2}$
  Det er den horisontale asymptoten, $y = \frac{1}{2}$. En vertikal asymptote har likningen $x = a$.

### flervalg-2
- regel: horisontal-asymptote-for-frac-ax-b-cx-d

Hva er den horisontale asymptoten til grafen til $f(x) = \frac{6x - 3}{2x + 1}$?

- [x] $y = 3$
  Riktig. $y = \frac{a}{c} = \frac{6}{2} = 3$.
- [ ] $y = -3$
  Du har brukt konstantleddene, $\frac{-3}{1}$. Det er $f(0)$, altså skjæringen med $y$-aksen. For store $x$ er det $x$-leddene som teller.
- [ ] $y = \frac{1}{3}$
  Du har snudd brøken. Telleren sitt $x$-ledd står øverst: $\frac{6}{2} = 3$.
- [ ] $x = -\frac{1}{2}$
  Det er den vertikale asymptoten, der nevneren $2x + 1$ er 0. Den horisontale har likningen $y = \frac{a}{c}$.

### flervalg-3
- regel: horisontal-asymptote-for-frac-ax-b-cx-d

Hva er den horisontale asymptoten til grafen til $f(x) = \frac{3 - 2x}{x + 1}$?

- [x] $y = -2$
  Riktig. $x$-leddet i telleren er $-2x$, så $y = \frac{-2}{1} = -2$.
- [ ] $y = 3$
  Du har brukt konstantleddene, $\frac{3}{1}$. Det er $f(0)$. Når $x$ blir stor, er det $x$-leddene $-2x$ og $x$ som bestemmer.
- [ ] $y = 2$
  Du har mistet fortegnet. Koeffisienten foran $x$ i telleren er $-2$.
- [ ] $x = -1$
  Det er den vertikale asymptoten. Den horisontale har likningen $y = k$.

### flervalg-4
- regel: nullpunkt

Hvilke nullpunkter har $f(x) = \frac{x^2 - 9}{x - 3}$?

- [x] Bare $x = -3$
  Riktig. Telleren $(x - 3)(x + 3)$ er 0 for $x = 3$ og $x = -3$. Men for $x = 3$ er også nevneren 0, så $f$ er ikke definert der. For $x = -3$ er nevneren $-6 \neq 0$.
- [ ] $x = 3$ og $x = -3$
  For $x = 3$ er nevneren 0, så $f(3)$ finnes ikke. Et nullpunkt krever at nevneren ikke er 0.
- [ ] Bare $x = 3$
  Nevneren er 0 for $x = 3$, så $f$ er ikke definert der. Nullpunktet er $x = -3$.
- [ ] $x = 9$
  $x^2 - 9 = 0$ gir $x^2 = 9$, og da er $x = 3$ eller $x = -3$. Du har glemt å ta kvadratroten.

### flervalg-5
- regel: vertikal-asymptote

Hvilke vertikale asymptoter har grafen til $f(x) = \frac{x^2 - 1}{x^2 - x}$?

- [x] Bare $x = 0$
  Riktig. $f(x) = \frac{(x - 1)(x + 1)}{x(x - 1)} = \frac{x + 1}{x}$ for $x \neq 1$. I $x = 1$ har grafen et hull, ikke en asymptote.
- [ ] $x = 0$ og $x = 1$
  Nevneren er 0 i begge, men i $x = 1$ er også telleren 0. Faktoren $x - 1$ forkortes bort, og der blir det et hull i grafen.
- [ ] $x = 1$ og $x = -1$
  Der er telleren 0. Vertikale asymptoter finner du der nevneren er 0 og telleren ikke er det.
- [ ] Ingen
  Nevneren er 0 for $x = 0$, og telleren er $-1 \neq 0$ der. Da er $x = 0$ en vertikal asymptote.

### flervalg-6
- regel: vertikal-asymptote

Hvilke vertikale asymptoter har grafen til $f(x) = \frac{5}{x^2 + 4}$?

- [x] Ingen
  Riktig. $x^2 + 4 \geq 4$ for alle $x$, så nevneren er aldri 0.
- [ ] $x = -2$ og $x = 2$
  $x^2 + 4 = 0$ gir $x^2 = -4$, som ikke har noen løsning. Det er $x^2 - 4$ som er 0 for $x = \pm 2$.
- [ ] $x = -4$
  Du har løst $x + 4 = 0$. Nevneren er $x^2 + 4$, og den er aldri 0.
- [ ] $y = 0$
  $y = 0$ er den horisontale asymptoten, fordi nevneren har høyere grad enn telleren. Spørsmålet gjelder vertikale asymptoter.

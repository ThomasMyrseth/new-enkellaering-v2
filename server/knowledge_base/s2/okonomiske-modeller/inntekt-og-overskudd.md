---
tittel: Inntekt, grenseinntekt og overskudd
rekkefølge: 2
---
Inntekten $I(x)$ er pris ganger antall solgte enheter. Overskuddet er inntekt minus kostnad, og det er størst der grenseinntekten er lik grensekostnaden.

## Regler
- **Inntekt** (pris $p(x)$ per enhet): $$I(x) = p(x) \cdot x$$

  Inntekten er det bedriften får inn ved salg: prisen per enhet ganger antall solgte enheter. Ofte avhenger prisen av hvor mye bedriften vil selge. For å selge flere må den sette ned prisen, og da er $p(x)$ en avtakende funksjon.

  Bruk formelen når oppgaven gir en prisfunksjon og spør etter inntekten.

  Eksempel: en bedrift kan selge $x$ enheter per uke til prisen $p(x) = 120 - 0{,}4x$ kroner. Da er

  $$I(x) = (120 - 0{,}4x) \cdot x = 120x - 0{,}4x^2$$

  Ved 100 enheter er prisen $p(100) = 80$ kroner, og inntekten er $I(100) = 80 \cdot 100 = 8000$ kroner.

  Vanlig feil: å bruke $p(x)$ som inntekt uten å gange med $x$. $p(x)$ er det én enhet koster, ikke det alle enhetene til sammen gir.
- **Pris fra inntekt**: $$p(x) = \frac{I(x)}{x}$$

  Siden inntekt er pris ganger antall, får du prisen tilbake ved å dele inntekten på antall enheter. Prisen er altså gjennomsnittsinntekten per solgte enhet.

  Bruk formelen når oppgaven gir $I(x)$ og spør hva varen koster ved et bestemt salg.

  Eksempel: $I(x) = 200x - 2x^2$ gir

  $$p(x) = \frac{200x - 2x^2}{x} = 200 - 2x$$

  Ved salg av 30 enheter er prisen $p(30) = 200 - 60 = 140$ kroner per enhet.

  Formelen er den samme som for enhetskostnad, $E(x) = \frac{K(x)}{x}$. Begge er en total delt på antall.

  Vanlig feil: å tro at prisen er grenseinntekten $I'(x)$. Her er $I'(30) = 200 - 4 \cdot 30 = 80$, men prisen er $140$.
- **Grenseinntekt**: $$I'(x) \approx I(x + 1) - I(x)$$

  Grenseinntekten $I'(x)$ er omtrent hvor mye inntekten øker når du selger én enhet til. Det er stigningstallet til tangenten på inntektsgrafen.

  Hvorfor den kan være lavere enn prisen: for å selge én enhet til må prisen ned. Du får prisen for den nye enheten, men taper litt på alle de andre enhetene som nå selges billigere.

  Eksempel: $I(x) = 120x - 0{,}4x^2$ gir $I'(x) = 120 - 0{,}8x$ og $I'(100) = 40$. Den nøyaktige økningen er

  $$I(101) - I(100) = 8039{,}6 - 8000 = 39{,}6$$

  Prisen er $80$ kroner, men inntekten øker bare med om lag $40$ kroner.

  Tolkning: «Ved salg av 100 enheter gir én enhet til omtrent 40 kroner mer i inntekt.»

  Vanlig feil: å regne ut $I(100)$ når oppgaven spør etter grenseinntekten.
- **Overskudd**: $$O(x) = I(x) - K(x)$$

  Overskuddet er det som blir igjen av inntekten når kostnadene er betalt. Er $O(x)$ negativt, går bedriften med underskudd.

  Bruk formelen til å sette opp overskuddsfunksjonen før du finner det største overskuddet, eller når du skal finne hvilke $x$ som gir overskudd.

  Eksempel: $I(x) = 120x - 0{,}4x^2$ og $K(x) = 0{,}2x^2 + 24x + 3000$. Da er

  $$O(x) = 120x - 0{,}4x^2 - \left(0{,}2x^2 + 24x + 3000\right) = -0{,}6x^2 + 96x - 3000$$

  Ved 100 enheter er overskuddet $O(100) = -6000 + 9600 - 3000 = 600$ kroner.

  Bedriften går med overskudd der $O(x) > 0$. Skjæringspunktene mellom grafene til $I$ og $K$ er grensene.

  Vanlig feil: å glemme parentesen rundt $K(x)$. Da får bare det første leddet i kostnaden minustegn.
- **Størst overskudd** ($O'$ skifter fra positiv til negativ): $$I'(x) = K'(x)$$

  Overskuddet er størst der grenseinntekten er lik grensekostnaden. Så lenge én enhet til gir mer inntekt enn den koster, øker overskuddet. Når den koster mer enn den gir, synker overskuddet.

  Hvorfor: $O'(x) = I'(x) - K'(x)$. I toppunktet er $O'(x) = 0$, og det gir $I'(x) = K'(x)$.

  Slik gjør du det: sett $I'(x) = K'(x)$ eller $O'(x) = 0$, løs, og sjekk med fortegnslinje at $O'$ går fra $+$ til $-$. Regn til slutt ut $O(x)$ hvis oppgaven spør etter overskuddet.

  Eksempel: med $O(x) = -0{,}6x^2 + 96x - 3000$ er $O'(x) = -1{,}2x + 96 = 0$ for $x = 80$. Kontroll: $I'(80) = 120 - 64 = 56$ og $K'(80) = 0{,}4 \cdot 80 + 24 = 56$. Det største overskuddet er $O(80) = 840$ kroner.

  Vanlig feil: å finne størst inntekt i stedet for størst overskudd. $I'(x) = 0$ gir $x = 150$, men da er kostnadene for høye.

## Nøkkelpunkter
- Fast pris $p$ gir $I(x) = px$ og grenseinntekt $I'(x) = p$.

  Selger bedriften alle enhetene til samme pris, gir hver ny enhet nøyaktig $p$ kroner mer i inntekt. Inntektsgrafen er en rett linje gjennom origo med stigningstall $p$. Derfor er $I'(x) = p$.

  Slik finner du størst overskudd med fast pris: sett $K'(x) = p$ og løs for $x$. Sjekk at $O'$ skifter fra $+$ til $-$.

  Eksempel: prisen er $90$ kroner, og $K(x) = 0{,}2x^2 + 24x + 3000$. Da er $K'(x) = 0{,}4x + 24$, og

  $$0{,}4x + 24 = 90 \;\Rightarrow\; x = 165$$

  Overskuddet er da $O(165) = 90 \cdot 165 - K(165) = 14\,850 - 12\,405 = 2445$ kroner.

  Vanlig feil: å bruke $I'(x) = p(x)$ også når prisen avhenger av $x$. Da må du derivere $I(x) = p(x) \cdot x$ med produktregelen.
- Grafisk: overskuddet er størst der tangenten til $K$ er parallell med tangenten til $I$.

  Overskuddet $O(x) = I(x) - K(x)$ er den loddrette avstanden mellom inntektsgrafen og kostnadsgrafen. Avstanden er størst der grafene går parallelt, altså der tangentene har samme stigningstall. Da er $I'(x) = K'(x)$.

  Slik gjør du det:

  1. Tegn grafene til $I$ og $K$ i samme koordinatsystem.
  2. Se hvor $I$ ligger over $K$. Der er det overskudd.
  3. Finn $x$ der avstanden er størst. Tangentene i de to punktene er parallelle.

  Eksempel: med $I(x) = 120x - 0{,}4x^2$ og $K(x) = 0{,}2x^2 + 24x + 3000$ har begge tangentene stigningstall $56$ ved $x = 80$. Der er avstanden $840$ kroner.

  Med fast pris er $I$ en rett linje. Da leter du etter punktet på $K$ der tangenten er parallell med den linjen.

  Vanlig feil: å velge $x$ der grafene skjærer hverandre. Der er overskuddet $0$. Det er grensene for lønnsomhet.
- Grenseinntekt kan være negativ: da gir én solgt enhet til lavere samlet inntekt, fordi prisen må ned.

  Når prisen avhenger av mengden, må prisen ned for å selge mer. Prisreduksjonen gjelder alle enhetene, ikke bare den nye. Er salget allerede stort, kan tapet på de gamle enhetene bli større enn det den nye enheten gir. Da er $I'(x) < 0$.

  Inntekten er størst der $I'(x) = 0$. Etter det synker inntekten selv om bedriften selger mer.

  Eksempel: $I(x) = 120x - 0{,}4x^2$ gir $I'(x) = 120 - 0{,}8x$. Ved 200 enheter er $I'(200) = -40$. Å selge 201 enheter i stedet for 200 gir om lag 40 kroner mindre i inntekt. Inntekten er størst ved $x = 150$, med $I(150) = 9000$. Ved 200 enheter er den bare $I(200) = 8000$.

  Tolkning av negativ grenseinntekt: «Ved salg av 200 enheter gir én enhet til omtrent 40 kroner mindre i samlet inntekt.»

  Vanlig feil: å tro at mer salg alltid gir mer inntekt. Det gjelder bare med fast pris.
- Sjekk at du har et toppunkt, ikke et bunnpunkt, med fortegnslinje for $O'$.

  Likningen $I'(x) = K'(x)$ sier bare at $O'(x) = 0$. Det kan være et toppunkt, et bunnpunkt eller et terrassepunkt. Bare fortegnslinja for $O'$ viser om overskuddet virkelig er størst der.

  Slik gjør du det: faktoriser $O'(x)$, lag fortegnslinje og se etter skiftet fra $+$ til $-$. Er $O'$ lineær med negativ stigning, er nullpunktet alltid et toppunkt.

  Eksempel: $K(x) = 0{,}01x^3 - 1{,}5x^2 + 100x + 1000$ og fast pris $52$ kroner. Da er

  $$O'(x) = 52 - \left(0{,}03x^2 - 3x + 100\right) = -0{,}03(x - 20)(x - 80)$$

  $O'$ er negativ for $x < 20$, positiv mellom 20 og 80, og negativ etter 80. Altså er $x = 20$ et bunnpunkt og $x = 80$ toppunktet.

  Vanlig feil: å velge den første løsningen av $I'(x) = K'(x)$. Her ville $x = 20$ gitt det minste overskuddet i nærheten, ikke det største.

## Eksamensoppgaver
### eksamen-3: Elevbedrift med inntekt og kostnad
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 1
- oppgave: 5
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING

#### a)
En elevbedrift selger $x$ enheter av en vare. Inntekten i kroner er $$I(x) = -\frac{x^2}{4} + 80x$$ Bestem grenseinntekten ved salg av 100 enheter, og gi en praktisk tolkning.

##### Hint
Grenseinntekten er $I'(x)$.

##### Løsning
$$I'(x) = -\frac{x}{2} + 80 \qquad I'(100) = -50 + 80 = 30$$
Når bedriften selger 100 enheter, gir én enhet til omtrent 30 kroner mer i inntekt.

#### b)
Bestem et uttrykk for prisen $p(x)$ kroner per enhet.

##### Hint
Inntekt er pris ganger antall, så $p(x) = \frac{I(x)}{x}$.

##### Løsning
$$p(x) = \frac{-\frac{x^2}{4} + 80x}{x} = -\frac{x}{4} + 80$$

#### c)
Kostnaden i kroner ved produksjon av $x$ enheter er $K(x) = 0{,}5x^2 + 20x + 200$. Bestem det største mulige overskuddet.

##### Hint
Sett opp $O(x) = I(x) - K(x)$ og løs $O'(x) = 0$.

##### Løsning
$$O(x) = -\frac{x^2}{4} + 80x - 0{,}5x^2 - 20x - 200 = -0{,}75x^2 + 60x - 200$$
$$O'(x) = -1{,}5x + 60 = 0 \quad\Rightarrow\quad x = 40$$
$$O(40) = -1200 + 2400 - 200 = 1000$$
Det største overskuddet er 1000 kroner, ved 40 enheter.

## Øvingsoppgaver
### oving-1: Fast pris og største overskudd
- nivå: lett

#### a)
En bedrift har kostnaden $K(x) = 0{,}1x^2 + 30x + 5000$ kroner og selger varen for 90 kroner per enhet. Bestem grensekostnaden ved 100 enheter, og finn hvor mange enheter som gir størst overskudd.

##### Hint
$K'(x) = 0{,}2x + 30$. Med fast pris er grenseinntekten 90.

##### Løsning
$$K'(100) = 0{,}2 \cdot 100 + 30 = 50$$
$$90 = 0{,}2x + 30 \quad\Rightarrow\quad x = 300$$
$$O(300) = 90 \cdot 300 - \left(0{,}1 \cdot 300^2 + 30 \cdot 300 + 5000\right) = 27\,000 - 23\,000 = 4000$$
Grensekostnaden ved 100 enheter er 50 kroner. Overskuddet er størst ved 300 enheter, og er da 4000 kroner.

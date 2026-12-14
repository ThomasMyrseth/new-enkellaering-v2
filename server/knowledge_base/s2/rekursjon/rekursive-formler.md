---
tittel: Rekursive og eksplisitte formler
rekkefølge: 1
---
En rekursiv formel sier hvordan vi kommer fra $a_{n-1}$ til $a_n$, og trenger et startledd. En eksplisitt formel gir $a_n$ direkte fra $n$. Figurtall er typiske eksamensoppgaver: se på hvor mye som kommer til fra én figur til den neste.

## Regler
- **Aritmetisk** (legg til $d$): $$a_n = a_{n-1} + d \quad\Leftrightarrow\quad a_n = a_1 + (n - 1)d$$

  Den rekursive formelen sier at du får neste ledd ved å legge til $d$. Den eksplisitte formelen gir ledd nummer $n$ direkte. Fra $a_1$ til $a_n$ legger du til $d$ i alt $n - 1$ ganger, og derfor er de to formlene like.

  Bruk den rekursive formelen til å beskrive en situasjon med fast tilvekst. Bruk den eksplisitte når du skal finne et ledd langt ut, uten å regne ut alle leddene før.

  Eksempel: et treningssenter har 120 medlemmer den første måneden og får 15 nye hver måned. Rekursivt er $a_n = a_{n-1} + 15$ med $a_1 = 120$. Eksplisitt er

  $$a_n = 120 + 15(n - 1) = 15n + 105$$

  Måned 12 gir $a_{12} = 285$ medlemmer, både med formelen og ved å legge til 15 elleve ganger.

  Vanlig feil: å skrive den rekursive formelen uten startleddet $a_1 = 120$.
- **Geometrisk** (gang med $k$): $$a_n = k \cdot a_{n-1} \quad\Leftrightarrow\quad a_n = a_1 \cdot k^{n - 1}$$

  Den rekursive formelen sier at du får neste ledd ved å gange med $k$. Fra $a_1$ til $a_n$ ganger du med $k$ i alt $n - 1$ ganger, og det gir den eksplisitte formelen.

  Bruk den når noe endrer seg med en fast prosent per periode. En økning på $p\,\%$ gir $k = 1 + \frac{p}{100}$.

  Eksempel: en bestand på 2000 dyr vokser med $4\,\%$ per år. Rekursivt er $a_n = 1{,}04 \cdot a_{n-1}$ med $a_1 = 2000$. Eksplisitt er

  $$a_n = 2000 \cdot 1{,}04^{n - 1}$$

  I år 6 er bestanden $a_6 = 2000 \cdot 1{,}04^5 \approx 2433$ dyr.

  Vanlig feil: å skrive $a_n = a_{n-1} + 0{,}04$. Det legger til et fast tall, ikke $4\,\%$ av bestanden.
- **Tillegg som avhenger av $n$**: $$a_n = a_{n-1} + g(n) \quad\Leftrightarrow\quad a_n = a_1 + \sum_{i=2}^{n} g(i)$$

  Her er tillegget ikke fast. Det avhenger av hvilket ledd du er på, for eksempel $g(n) = 2n - 1$. Den eksplisitte formelen får du ved å legge sammen alle tilleggene fra ledd 2 til ledd $n$.

  Hvorfor: skriv ut de første leddene. $a_2 = a_1 + g(2)$, $a_3 = a_1 + g(2) + g(3)$, og så videre. Ledd nummer $n$ har fått med alle tilleggene $g(2)$ til $g(n)$.

  Bruk regelen på figurtall der hver ny figur får flere nye elementer enn den forrige.

  Eksempel: $a_1 = 1$ og $a_n = a_{n-1} + 2n - 1$ gir $1, 4, 9, 16, 25$. Det er kvadrattallene. Summen av tilleggene gir

  $$a_n = 1 + \sum_{i=2}^{n} (2i - 1) = n^2$$

  Vanlig feil: å starte summen på $i = 1$. Da får du med $g(1)$, som ikke er et tillegg, fordi $a_1$ allerede er gitt.
- **Nyttig sum**: $$1 + 2 + \dots + m = \frac{m(m + 1)}{2}$$

  Summen av de $m$ første positive heltallene er $\frac{m(m + 1)}{2}$. Du trenger den når tillegget $g(n)$ er lineært i $n$.

  Hvorfor: $1 + 2 + \dots + m$ er en aritmetisk rekke med $a_1 = 1$ og $a_m = m$. Summeformelen gir $\frac{m(1 + m)}{2}$. Du kan også skrive summen forlengs og baklengs og se at hvert par blir $m + 1$.

  Eksempel: trekanttallene er gitt ved $T_1 = 1$ og $T_n = T_{n-1} + n$. Da er

  $$T_n = 1 + 2 + \dots + n = \frac{n(n + 1)}{2}$$

  Figur 10 har $T_{10} = \frac{10 \cdot 11}{2} = 55$ prikker.

  Vanlig feil: å bruke $m = n$ når summen bare går til $n - 1$. Summen $1 + 2 + \dots + (n - 1)$ er $\frac{(n - 1)n}{2}$.

## Nøkkelpunkter
- Lag en tabell med $n$, $a_n$ og differansen $a_n - a_{n-1}$. Ofte er differansene aritmetiske.

  En tabell gjør mønsteret synlig. Differansen $a_n - a_{n-1}$ er tillegget fra én figur til den neste. Det er nettopp det den rekursive formelen skal beskrive.

  Slik gjør du det:

  1. Skriv $n$ i første rad og $a_n$ i andre.
  2. Regn ut differansene i tredje rad.
  3. Er differansene like, er følgen aritmetisk. Øker differansene med et fast tall, er tillegget lineært i $n$.

  Eksempel: figurtallene $2, 6, 12, 20, 30$ har differansene $4, 6, 8, 10$. Fra figur $n - 1$ til figur $n$ kommer det $2n$ nye. Det gir

  $$a_n = a_{n-1} + 2n, \qquad a_1 = 2$$

  Er forholdet $\frac{a_n}{a_{n-1}}$ fast i stedet, er følgen geometrisk.

  Vanlig feil: å knytte differansen til feil $n$. Differansen $4$ står mellom figur 1 og 2. Den hører derfor til $n = 2$, og $2n = 4$ stemmer.
- En rekursiv formel er ufullstendig uten startledd, for eksempel $a_1 = 1$.

  Den rekursive formelen sier bare hvordan du går fra ett ledd til det neste. Den sier ikke hvor du starter. Uten startledd kan den samme formelen gi uendelig mange ulike følger.

  Slik gjør du det: skriv alltid startleddet sammen med formelen, for eksempel $a_n = a_{n-1} + 3$, $a_1 = 1$. Pass på om oppgaven starter med $a_0$ eller $a_1$.

  Eksempel: $a_n = a_{n-1} + 3$ med $a_1 = 1$ gir $1, 4, 7, 10$. Med $a_1 = 10$ gir den $10, 13, 16, 19$. Formelen er den samme, men følgene er forskjellige.

  Startindeksen betyr også noe. Starter du sparing med $a_0 = 1000$ kroner, er beløpet etter $n$ år $1000 \cdot k^n$. Med $a_1 = 1000$ blir det $1000 \cdot k^{n - 1}$.

  Vanlig feil: å bare skrive $a_n = a_{n-1} + 3$ når oppgaven ber om en rekursiv formel. Da mangler halve svaret.
- Sjekk den eksplisitte formelen ved å sette inn $n = 1, 2, 3$.

  Det er lett å bomme med én når du går fra rekursiv til eksplisitt formel. En rask kontroll fanger slike feil: sett inn de første verdiene av $n$ og sammenlign med de kjente leddene.

  Slik gjør du det:

  1. Regn ut formelen for $n = 1$, $n = 2$ og $n = 3$.
  2. Sammenlign med de tre første leddene i følgen.
  3. Stemmer ett av dem ikke, er formelen feil.

  Eksempel: figurtallene $2, 6, 12, 20$ ser ut til å passe med $a_n = n(n + 1)$. Kontroll: $1 \cdot 2 = 2$, $2 \cdot 3 = 6$ og $3 \cdot 4 = 12$. Alle stemmer. En elev som foreslår $a_n = 2n^2$, får $2$ og $8$. Den andre verdien er feil, så formelen forkastes.

  Vanlig feil: å bare sjekke $n = 1$. Mange gale formler gir riktig første ledd.
- På eksamen skal programmet bruke den rekursive sammenhengen, ikke den eksplisitte formelen, når oppgaven sier det.

  Når oppgaven ber om et program som bruker den rekursive sammenhengen, skal løkka regne ut ett ledd om gangen fra det forrige. Programmet viser da at du forstår sammenhengen. Bruker du den eksplisitte formelen, svarer du ikke på det oppgaven spør om.

  Slik gjør du det:

  1. Sett en variabel lik startleddet.
  2. La en løkke gå fra det andre leddnummeret til det leddet du skal finne.
  3. Oppdater variabelen med den rekursive formelen i hver runde.

  Eksempel: $a_1 = 2$ og $a_n = a_{n-1} + 2n$. For å finne $a_{50}$:

  ```python
  a = 2
  for n in range(2, 51):
      a = a + 2*n
  print(a)
  ```

  Programmet skriver ut 2550. Kontroll: $a_{50} = 50 \cdot 51 = 2550$.

  Vanlig feil: å skrive `range(2, 50)`. Da stopper løkka ved $n = 49$, fordi sluttverdien ikke er med.

## Eksamensoppgaver
### eksamen-1: Figurtall med sekskanter
- eksamen: S2 høst 2023
- dato: 2023-11-20
- del: 2
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H23_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/S2_2023_h%C3%B8st_L%C3%98SNING

#### a)
Kuler legges i sekskanter rundt én midtkule. Antall kuler $H_n$ i figur $n$ er 1, 7, 19, 37, 61, … Hver ny figur får en ny ytre sekskant der hver side har én kule mer enn i figuren før. Beskriv en rekursiv sammenheng mellom $H_n$ og $H_{n-1}$.

##### Hint
Regn ut differansene $7 - 1$, $19 - 7$, $37 - 19$, … Hva er mønsteret?

##### Løsning
Differansene er $6, 12, 18, 24$, altså $6(n - 1)$ fra figur $n - 1$ til figur $n$.
$$H_n = H_{n-1} + 6(n - 1), \qquad H_1 = 1$$

#### b)
Lag et program som regner ut $H_{100}$ ved å bruke den rekursive sammenhengen.

##### Hint
Start med `h = 1` og la en løkke gå fra $n = 2$ til $n = 100$.

##### Løsning
```python
h = 1
for n in range(2, 101):
    h = h + 6*(n - 1)
print(h)
```
Programmet skriver ut 29701, så $H_{100} = 29\,701$.

Kontroll med eksplisitt formel: $H_n = 1 + 6 \cdot \frac{(n - 1)n}{2} = 3n(n - 1) + 1$, og $3 \cdot 100 \cdot 99 + 1 = 29\,701$.

## Øvingsoppgaver
### oving-1: Fra rekursiv til eksplisitt formel
- nivå: lett

#### a)
En tallfølge er gitt ved $a_1 = 4$ og $a_n = a_{n-1} + 3$. Skriv opp de fem første leddene, og finn en eksplisitt formel for $a_n$.

##### Hint
Legg til 3 hver gang. Følgen er aritmetisk med $d = 3$.

##### Løsning
De fem første leddene er $4, 7, 10, 13, 16$.
$$a_n = 4 + (n - 1) \cdot 3 = 3n + 1$$

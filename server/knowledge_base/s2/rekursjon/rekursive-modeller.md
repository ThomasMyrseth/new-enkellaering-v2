---
tittel: Rekursive modeller
rekkefølge: 3
---
Mange praktiske situasjoner følger mønsteret «en fast andel blir igjen, og et fast beløp kommer til»: legemidler i kroppen, fisk i et vann eller penger på en konto. Slike modeller nærmer seg en likevektsverdi.

## Regler
- **Lineær rekursiv modell** (andel $r$ blir igjen, $c$ kommer til): $$a_n = r \cdot a_{n-1} + c$$

  Modellen beskriver en mengde der en fast andel $r$ blir igjen fra én periode til den neste, og et fast beløp $c$ kommer til. $a_{n-1}$ er mengden i forrige periode, og $a_n$ er mengden nå.

  Bruk modellen når en oppgave beskriver både en prosentvis nedgang og et fast påfyll. Eksempler er medisin i kroppen, fisk i et vann og kunder i en bedrift.

  Eksempel: en bedrift har 1000 kunder. Hvert år blir $90\,\%$ av kundene værende, og 300 nye kommer til. Da er

  $$a_n = 0{,}9 \cdot a_{n-1} + 300, \qquad a_0 = 1000$$

  Etter ett år er det $a_1 = 0{,}9 \cdot 1000 + 300 = 1200$ kunder, og etter to år $a_2 = 1380$.

  Vanlig feil: å bruke andelen som forsvinner, $0{,}1$, i stedet for andelen som blir igjen, $0{,}9$.
- **Likevektsverdi** ($0 < r < 1$): $$L = \frac{c}{1 - r}$$

  Likevektsverdien $L$ er den mengden der tapet i én periode er akkurat like stort som påfyllet. Da endrer mengden seg ikke lenger. Modellen nærmer seg $L$ over tid, enten den starter over eller under.

  Hvorfor: ved mengden $L$ forsvinner andelen $1 - r$, altså $(1 - r)L$. Det er lik påfyllet $c$ når $L = \frac{c}{1 - r}$. Avstanden til $L$ blir ganget med $r$ hver periode, og den går mot null når $0 < r < 1$.

  Eksempel: kundemodellen har $r = 0{,}9$ og $c = 300$:

  $$L = \frac{300}{1 - 0{,}9} = 3000$$

  Kontroll: $10\,\%$ av 3000 kunder er 300. Det er like mange som kommer til.

  Vanlig feil: å skrive $L = \frac{c}{r}$. Det gir $\frac{300}{0{,}9} \approx 333$, som er altfor lite.
- **Eksplisitt formel**: $$a_n = L + \left(a_0 - L\right) \cdot r^n$$

  Den eksplisitte formelen gir $a_n$ direkte, uten å regne ut alle leddene før. $a_0 - L$ er avstanden fra likevekten ved start. Den avstanden krymper med faktoren $r$ hver periode.

  Hvorfor: trekk $L = rL + c$ fra $a_n = r\,a_{n-1} + c$. Da får du $a_n - L = r\left(a_{n-1} - L\right)$. Avstanden til $L$ er altså en geometrisk følge, og $a_n - L = \left(a_0 - L\right)r^n$.

  Bruk formelen når du skal finne et ledd langt fram, eller når du skal løse en ulikhet med logaritmer.

  Eksempel: kundemodellen med $a_0 = 1000$ og $L = 3000$ gir

  $$a_n = 3000 + (1000 - 3000) \cdot 0{,}9^n = 3000 - 2000 \cdot 0{,}9^n$$

  Etter 10 år er det $a_{10} = 3000 - 2000 \cdot 0{,}9^{10} \approx 2303$ kunder.

  Vanlig feil: å bruke $r^{n - 1}$. Formelen starter på $a_0$, så eksponenten er $n$.
- **Som geometrisk rekke** (start på $0$): $$a_n = c + c\,r + \dots + c\,r^{n-1} = c \cdot \frac{1 - r^n}{1 - r}$$

  Starter mengden på $0$, er den etter $n$ perioder en sum av påfyll. Det siste påfyllet er helt. Det forrige er ganget med $r$ én gang, og det første med $r^{n-1}$. Summen er en geometrisk rekke med $n$ ledd, $a_1 = c$ og kvotient $r$.

  Formelen kan også skrives $a_n = L\left(1 - r^n\right)$, fordi $\frac{c}{1 - r} = L$.

  Bruk denne formen når modellen starter på $0$, for eksempel med første tablett, første innskudd eller en tom tank.

  Eksempel: en ny bedrift starter uten kunder. Hvert år blir $90\,\%$ værende, og 300 nye kommer til. Etter 5 år er det

  $$a_5 = 300 \cdot \frac{1 - 0{,}9^5}{1 - 0{,}9} = 3000\left(1 - 0{,}9^5\right) \approx 1229$$

  kunder.

  Vanlig feil: å bruke denne formelen når modellen ikke starter på $0$. Da må du bruke den eksplisitte formelen med $a_0$.

## Nøkkelpunkter
- 20 % brytes ned betyr at $r = 0{,}8$ blir igjen.

  I modellen står $r$ for andelen som blir igjen, ikke andelen som forsvinner. Forsvinner $p\,\%$, blir $100 - p$ prosent igjen.

  Slik gjør du det:

  1. Finn prosenten som forsvinner, brytes ned eller går tapt.
  2. Regn ut $r = 1 - \frac{p}{100}$.
  3. Sett $r$ inn foran $a_{n-1}$.

  Eksempel:

  - $20\,\%$ brytes ned gir $r = 0{,}8$.
  - $35\,\%$ av fisken forsvinner gir $r = 0{,}65$.
  - $3\,\%$ rente på en konto gir $r = 1{,}03$. Da er $r > 1$, og det finnes ingen likevekt. Beløpet vokser uten grense.

  Kontroll: med $a_{n-1} = 100$ og $20\,\%$ nedbrytning skal det være $80$ igjen. $0{,}8 \cdot 100 = 80$ stemmer.

  Vanlig feil: å skrive $r = 0{,}2$. Da sier modellen at bare $20\,\%$ blir igjen.
- Likevektsverdien finner vi ved å sette $a_n = a_{n-1} = L$ i den rekursive formelen.

  I likevekt er mengden den samme fra én periode til den neste. Da kan du sette både $a_n$ og $a_{n-1}$ lik den samme ukjente $L$ og løse en vanlig likning.

  Slik gjør du det:

  1. Skriv den rekursive formelen.
  2. Bytt ut $a_n$ og $a_{n-1}$ med $L$.
  3. Samle $L$ på én side og løs.

  Eksempel: $a_n = 0{,}9\,a_{n-1} + 300$ gir

  $$L = 0{,}9L + 300 \;\Rightarrow\; 0{,}1L = 300 \;\Rightarrow\; L = 3000$$

  Tolk svaret: på lang sikt nærmer antall kunder seg 3000.

  Metoden virker for alle lineære modeller og gir det samme som formelen $L = \frac{c}{1 - r}$. Den er lettere å huske, og den viser hvorfor formelen gjelder.

  Vanlig feil: å sette $a_n = 0$ i stedet for $a_n = a_{n-1}$. Likevekt betyr ingen endring, ikke ingen mengde.
- Den geometriske rekken viser at $a_n$ alltid er mindre enn $L$ når vi starter på 0. Det er argumentet på del 1.

  Når modellen starter på $0$, er $a_n = L\left(1 - r^n\right)$. Siden $0 < r < 1$, er $r^n$ alltid et positivt tall. Da er $1 - r^n < 1$, og derfor er $a_n < L$ for alle $n$. Mengden nærmer seg $L$, men når den aldri.

  Slik bruker du argumentet på del 1:

  1. Skriv $a_n$ som en geometrisk sum.
  2. Bruk sumformelen og skriv $a_n = L\left(1 - r^n\right)$.
  3. Forklar at $r^n > 0$, så $a_n < L$.
  4. Sammenlign $L$ med grensen i oppgaven.

  Eksempel: en pasient tar 10 mg hver dag, og $25\,\%$ brytes ned per døgn. Like etter dose nummer $n$ er mengden

  $$a_n = 10 \cdot \frac{1 - 0{,}75^n}{1 - 0{,}75} = 40\left(1 - 0{,}75^n\right) < 40$$

  Er grensen for skadelig mengde 50 mg, kommer pasienten aldri over den.

  Vanlig feil: å regne ut noen få ledd og si at de er under grensen. Det viser ikke at alle de senere leddene også er det.
- Programmer gjerne modellen og se at verdiene flater ut.

  Et lite program regner ut mange ledd raskt med den rekursive formelen. Da ser du at endringene blir mindre og mindre, og at verdiene nærmer seg likevekten.

  Slik gjør du det:

  ```python
  a = 1000
  for n in range(1, 31):
      a = 0.9*a + 300
      print(n, round(a))
  ```

  Eksempel: programmet gir $1200$ etter 1 år, $2303$ etter 10 år og $2915$ etter 30 år. Verdiene øker stadig saktere mot $L = 3000$. Det stemmer med den eksplisitte formelen $3000 - 2000 \cdot 0{,}9^n$.

  Programmet kan også svare på spørsmål som «når passerer antallet 2900?». Legg inn en test i løkka og skriv ut $n$ første gang $a$ er over grensen.

  Vanlig feil: å skrive `a = 0.9*(a + 300)`. Da blir også påfyllet redusert med $10\,\%$, og likevekten blir en annen.

## Eksamensoppgaver
### eksamen-4: Virkestoff i kroppen
- eksamen: S2 vår 2023
- dato: 2023-05-24
- del: 1
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V23_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S2_2023_v%C3%A5r_L%C3%98SNING

#### a)
Ida tar hver dag en tablett med 8 mg av et virkestoff. Kroppen bryter ned 20 % av virkestoffet hvert døgn. Mer enn 45 mg i kroppen kan være skadelig. Legen sier at Ida aldri vil få så mye med denne dosen. Avgjør om legen har rett.

##### Hint
Like etter tablett nummer $n$ er mengden $8 + 8 \cdot 0{,}8 + 8 \cdot 0{,}8^2 + \dots + 8 \cdot 0{,}8^{n-1}$. Hva er summen av den uendelige rekken?

##### Løsning
Mengden like etter tablett nummer $n$ er en geometrisk sum med $a_1 = 8$ og $k = 0{,}8$:
$$a_n = 8 \cdot \frac{1 - 0{,}8^n}{1 - 0{,}8} = 40\left(1 - 0{,}8^n\right) < 40$$
Mengden nærmer seg 40 mg, men kommer aldri over. Siden $40 < 45$, har legen rett.

## Øvingsoppgaver
### oving-3: Fisk i et vann
- nivå: vanskelig

#### a)
Det er 2000 fisk i et vann. Hvert år forsvinner 15 % av fisken, og 600 nye fisk settes ut. La $a_n$ være antall fisk etter $n$ år. Sett opp en rekursiv formel og finn likevektsverdien.

##### Hint
85 % blir igjen hvert år. Sett $a_n = a_{n-1} = L$ og løs.

##### Løsning
$$a_n = 0{,}85\,a_{n-1} + 600, \qquad a_0 = 2000$$
$$L = 0{,}85L + 600 \quad\Rightarrow\quad L = \frac{600}{0{,}15} = 4000$$

#### b)
Vis at $a_n = 4000 - 2000 \cdot 0{,}85^n$, og finn hvor mange år det tar før det er mer enn 3900 fisk i vannet.

##### Hint
Bruk den eksplisitte formelen med $L = 4000$ og $a_0 = 2000$. Løs ulikheten med logaritmer.

##### Løsning
$$a_n = L + (a_0 - L) \cdot 0{,}85^n = 4000 + (2000 - 4000) \cdot 0{,}85^n = 4000 - 2000 \cdot 0{,}85^n$$
Kontroll: $a_1 = 4000 - 1700 = 2300 = 0{,}85 \cdot 2000 + 600$.
$$4000 - 2000 \cdot 0{,}85^n > 3900 \quad\Rightarrow\quad 0{,}85^n < 0{,}05 \quad\Rightarrow\quad n > \frac{\ln 0{,}05}{\ln 0{,}85} \approx 18{,}4$$
Etter 19 år er det mer enn 3900 fisk i vannet.

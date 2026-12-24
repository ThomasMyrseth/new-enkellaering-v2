---
tittel: Geometriske rekker
rekkefølge: 2
---
I en geometrisk rekke får vi neste ledd ved å gange med det samme tallet $k$, kvotienten. Geometriske rekker dukker opp overalt der noe vokser eller avtar med en fast prosent.

## Regler
- **Ledd nummer $n$** (fast kvotient $k$): $$a_n = a_1 \cdot k^{n - 1}$$

  I en geometrisk rekke ganger du med den samme kvotienten $k$ for hvert nytt ledd. $a_1$ er det første leddet, og $a_n$ er ledd nummer $n$.

  Hvorfor $n - 1$: fra $a_1$ til $a_n$ ganger du med $k$ i alt $n - 1$ ganger. $a_2 = a_1 k$, $a_3 = a_1 k^2$, og så videre.

  Bruk formelen når noe vokser eller avtar med en fast prosent hvert år, hver måned eller hver gang.

  Eksempel: en lønn er $500\,000$ kroner det første året og øker med $3\,\%$ per år. Det femte året er lønnen

  $$a_5 = 500\,000 \cdot 1{,}03^4 \approx 562\,754$$

  kroner.

  Vanlig feil: å bruke $k^n$ i stedet for $k^{n - 1}$. Da får du lønnen i år 6, om lag $579\,637$ kroner.
- **Sum av de $n$ første leddene** ($k \neq 1$): $$S_n = a_1 \cdot \frac{k^n - 1}{k - 1}$$

  Formelen summerer $n$ ledd uten at du legger dem sammen ett og ett. Den gjelder når $k \neq 1$. Er $k = 1$, er alle leddene like, og summen er $n \cdot a_1$.

  Hvorfor: skriv $S_n = a_1 + a_1 k + \dots + a_1 k^{n - 1}$. Gang med $k$:

  $$k S_n = a_1 k + a_1 k^2 + \dots + a_1 k^n$$

  Trekk $S_n$ fra $k S_n$. Nesten alle leddene forsvinner, og du får $(k - 1)S_n = a_1 k^n - a_1$. Del på $k - 1$.

  Eksempel: lønnen på $500\,000$ kroner som øker med $3\,\%$ per år, gir til sammen over 5 år

  $$S_5 = 500\,000 \cdot \frac{1{,}03^5 - 1}{1{,}03 - 1} \approx 2\,654\,568$$

  kroner.

  Vanlig feil: å bruke $k^{n - 1}$ i summeformelen. I summen står det $k^n$, selv om det siste leddet har $k^{n - 1}$.
- **Kvotienten**: $$k = \frac{a_2}{a_1} = \frac{a_3}{a_2}$$

  Kvotienten er forholdet mellom et ledd og leddet foran. Du finner den ved å dele et ledd på det forrige. I en geometrisk rekke er dette forholdet det samme for alle par.

  $k > 1$ betyr at leddene vokser, og $0 < k < 1$ betyr at de avtar. Er $k$ negativ, skifter leddene fortegn annenhver gang.

  Bruk kvotienten når rekken er gitt med tall, og du trenger $k$ til formlene.

  Eksempel: i rekken $800 + 600 + 450 + \dots$ er

  $$k = \frac{600}{800} = 0{,}75 \qquad \frac{450}{600} = 0{,}75$$

  Hvert ledd er $75\,\%$ av det forrige, altså en nedgang på $25\,\%$.

  Vanlig feil: å dele det første leddet på det andre. $\frac{800}{600} \approx 1{,}33$ ville betydd vekst, men rekken avtar.

## Nøkkelpunkter
- Sjekk at rekken er geometrisk: $\frac{a_2}{a_1}$ og $\frac{a_3}{a_2}$ skal være like.

  Formlene gjelder bare når forholdet mellom ledd som følger etter hverandre, er det samme hele veien. Kontroller det før du bruker dem.

  Slik gjør du det:

  1. Regn ut $\frac{a_2}{a_1}$.
  2. Regn ut $\frac{a_3}{a_2}$, og gjerne $\frac{a_4}{a_3}$.
  3. Er alle like, er rekken geometrisk med denne $k$.

  Eksempel: i $5 + 15 + 45 + 135$ er forholdene $3$, $3$ og $3$. Rekken er geometrisk med $k = 3$. I $5 + 15 + 35$ er forholdene $3$ og $\frac{35}{15} = \frac{7}{3}$. Den er ikke geometrisk.

  Vanlig feil: å se på differansen i stedet for forholdet. $5 + 15 + 45$ har differansene $10$ og $30$, men den er geometrisk. Geometrisk betyr fast forhold, aritmetisk betyr fast differanse.
- Når $n$ er ukjent i $k^n$, løser vi med logaritmer: $k^n = c$ gir $n = \frac{\ln c}{\ln k}$.

  Står den ukjente i eksponenten, får du den ned med logaritmer. Regelen $\ln k^n = n \ln k$ gjør eksponenten til en faktor.

  Slik gjør du det:

  1. Isoler potensen: $k^n = c$.
  2. Ta $\ln$ på begge sider: $n \ln k = \ln c$.
  3. Del på $\ln k$: $n = \frac{\ln c}{\ln k}$.

  Eksempel: hvor lenge tar det før et beløp dobles med $5\,\%$ rente? $1{,}05^n = 2$ gir

  $$n = \frac{\ln 2}{\ln 1{,}05} \approx 14{,}2$$

  Det tar litt over 14 år.

  Er $k < 1$, er $\ln k$ negativ. Deler du en ulikhet på et negativt tall, snur ulikhetstegnet. $0{,}8^n < 0{,}1$ gir derfor $n > \frac{\ln 0{,}1}{\ln 0{,}8} \approx 10{,}3$.

  Vanlig feil: å skrive $\ln\left(\frac{c}{k}\right)$. Det er $\frac{\ln c}{\ln k}$, to logaritmer delt på hverandre.
- Spør oppgaven etter «hvor mange ledd», må svaret være et helt tall. Rund oppover og sjekk med ett ledd mindre.

  Logaritmene gir som regel et desimaltall. Men antall ledd, år eller betalinger er et helt tall. Du må derfor velge det minste hele tallet som oppfyller kravet.

  Slik gjør du det:

  1. Løs ulikheten med logaritmer.
  2. Rund oppover til nærmeste hele tall, også om desimalen er liten.
  3. Kontroller med det hele tallet og med ett mindre.

  Eksempel: lønnen $500\,000 \cdot 1{,}03^{n - 1}$ skal bli over $700\,000$. Det gir $1{,}03^{n - 1} > 1{,}4$, altså $n - 1 > \frac{\ln 1{,}4}{\ln 1{,}03} \approx 11{,}38$. Da må $n - 1 = 12$, og $n = 13$. Kontroll: år 12 gir om lag $692\,117$ kroner, og år 13 gir om lag $712\,880$ kroner.

  Vanlig feil: å runde $11{,}38$ ned til $11$ etter vanlige avrundingsregler. Da er kravet ennå ikke oppfylt.
- En vekstfaktor på $p$ prosent gir kvotienten $k = 1 + \frac{p}{100}$.

  Øker noe med $p\,\%$, har du det opprinnelige beløpet pluss $p$ hundredeler av det. Det er det samme som å gange med $1 + \frac{p}{100}$. Ved nedgang på $p\,\%$ ganger du med $1 - \frac{p}{100}$.

  Bruk vekstfaktoren som kvotient når en oppgave beskriver fast prosentvis vekst eller nedgang.

  Eksempel:

  - $2{,}5\,\%$ rente gir $k = 1{,}025$.
  - $15\,\%$ verditap gir $k = 0{,}85$.

  En bil koster $300\,000$ kroner og taper $15\,\%$ av verdien hvert år. Verdien i det fjerde året er

  $$a_4 = 300\,000 \cdot 0{,}85^3 \approx 184\,238$$

  kroner.

  Vanlig feil: å skrive $k = 1{,}25$ for $2{,}5\,\%$ vekst. Riktig er $1 + \frac{2{,}5}{100} = 1{,}025$.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-2: Hvor mange ledd trengs?
- nivå: middels
- regel: kvotienten, sum-av-de-n-forste-leddene

#### a)
Rekken $3 + 6 + 12 + 24 + \dots$ er geometrisk. Hvor mange ledd må vi ta med for at summen skal bli større enn 10 000?

##### Hint
Finn $k$ og sett opp $S_n$. Løs ulikheten $S_n > 10\,000$, og husk at $n$ er et helt tall.

##### Løsning
Her er $a_1 = 3$ og $k = 2$, så
$$S_n = 3 \cdot \frac{2^n - 1}{2 - 1} = 3\left(2^n - 1\right)$$
$$3\left(2^n - 1\right) > 10\,000 \quad\Rightarrow\quad 2^n > 3334{,}3 \quad\Rightarrow\quad n > \frac{\ln 3334{,}3}{\ln 2} \approx 11{,}7$$
Kontroll: $S_{11} = 6141$ og $S_{12} = 12\,285$. Vi må ta med 12 ledd.

##### Svar
tall: 12

## Flervalg
### flervalg-1
- regel: ledd-nummer-n

En lønn er $500\,000$ kroner det første året og øker med $3\,\%$ per år. Omtrent hva er lønnen det femte året?

- [x] Omtrent $562\,754$ kroner
  Riktig. $a_5 = 500\,000 \cdot 1{,}03^{5 - 1} = 500\,000 \cdot 1{,}03^4 \approx 562\,754$.
- [ ] Omtrent $579\,637$ kroner
  Du har brukt $k^n = 1{,}03^5$. Det er lønnen i år 6. Ledd nummer $n$ har $k^{n - 1}$.
- [ ] $560\,000$ kroner
  Du har lagt til $3\,\%$ av $500\,000$ hvert år. Det er lineær vekst. Hvert år skal du gange med $1{,}03$.
- [ ] Omtrent $2\,654\,568$ kroner
  Det er summen av lønnen de fem første årene, ikke lønnen det femte året.

### flervalg-2
- regel: sum-av-de-n-forste-leddene

Hva er summen av de 6 første leddene i den geometriske rekken $3 + 6 + 12 + \dots$?

- [x] $189$
  Riktig. $a_1 = 3$ og $k = 2$ gir $S_6 = 3 \cdot \frac{2^6 - 1}{2 - 1} = 3 \cdot 63 = 189$.
- [ ] $93$
  Du har brukt $k^{n - 1}$ i summeformelen. I summen står det $k^n = 2^6$.
- [ ] $96$
  Det er ledd nummer 6, $3 \cdot 2^5$, ikke summen av de seks første leddene.
- [ ] $192$
  Du har glemt $-1$ i telleren. $S_6 = 3 \cdot \frac{2^6 - 1}{2 - 1}$.

### flervalg-3
- regel: kvotienten

Hva er kvotienten i den geometriske rekken $800 + 600 + 450 + \dots$?

- [x] $k = 0{,}75$
  Riktig. $\frac{600}{800} = \frac{450}{600} = 0{,}75$. Hvert ledd er $75\,\%$ av det forrige.
- [ ] $k \approx 1{,}33$
  Du har delt det første leddet på det andre. Del et ledd på leddet foran: $\frac{600}{800}$.
- [ ] $k = -200$
  $-200$ er differansen mellom de to første leddene. I en geometrisk rekke er det forholdet som er fast.
- [ ] $k = 0{,}25$
  $0{,}25$ er nedgangen, $25\,\%$. Kvotienten er det du ganger med: $1 - 0{,}25 = 0{,}75$.

### flervalg-4
- regel: kvotienten

Et beløp står i banken med $2{,}5\,\%$ rente per år. Hva er kvotienten i rekken av årlige saldoer?

- [x] $k = 1{,}025$
  Riktig. $k = 1 + \frac{2{,}5}{100} = 1{,}025$.
- [ ] $k = 1{,}25$
  $1{,}25$ betyr $25\,\%$ vekst. $2{,}5\,\%$ gir $1 + 0{,}025 = 1{,}025$.
- [ ] $k = 0{,}025$
  $0{,}025$ er bare renten. Kvotienten er det du ganger med: $1 + 0{,}025$.
- [ ] $k = 2{,}5$
  Du har brukt prosenttallet direkte. Da ville beløpet blitt to og en halv gang så stort hvert år.

### flervalg-5
- regel: ledd-nummer-n

Hva er det minste hele tallet $n$ slik at $0{,}8^n < 0{,}1$?

- [x] $n = 11$
  Riktig. $n \ln 0{,}8 < \ln 0{,}1$. $\ln 0{,}8$ er negativ, så ulikheten snur: $n > \frac{\ln 0{,}1}{\ln 0{,}8} \approx 10{,}3$. Det minste hele tallet er $11$.
- [ ] $n = 10$
  Du har rundet $10{,}3$ ned. $0{,}8^{10} \approx 0{,}107$, som ennå er over $0{,}1$. Rund alltid oppover.
- [ ] $n = 1$
  Du har glemt å snu ulikheten da du delte på den negative $\ln 0{,}8$. Da får du $n < 10{,}3$, men $0{,}8^1 = 0{,}8$ er ikke under $0{,}1$.
- [ ] Det finnes ingen slik $n$, fordi $\ln 0{,}8$ er negativ.
  Et negativt tall kan du godt dele på. Du må bare snu ulikhetstegnet. Da får du $n > 10{,}3$.

### flervalg-6
- regel: kvotienten

Hvilken av rekkene er geometrisk?

- [x] $5 + 15 + 45 + 135$
  Riktig. Forholdene er $\frac{15}{5} = \frac{45}{15} = \frac{135}{45} = 3$.
- [ ] $5 + 15 + 25 + 35$
  Differansene er like, $10$ hver gang. Da er rekken aritmetisk, ikke geometrisk.
- [ ] $5 + 15 + 35 + 75$
  Det første forholdet er $3$, men $\frac{35}{15} = \frac{7}{3}$. Du må sjekke mer enn ett forhold.
- [ ] $1 + 4 + 9 + 16$
  Forholdene er $4$, $\frac{9}{4}$ og $\frac{16}{9}$. De er ikke like, så rekken er ikke geometrisk.

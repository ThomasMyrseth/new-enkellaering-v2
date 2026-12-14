---
tittel: Inntekt, kostnad, overskudd og enhetskostnad
rekkefølge: 1
---
En bedrift som produserer og selger $x$ enheter, har inntekt $I(x)$ og kostnad $K(x)$. Overskuddet er differansen, og enhetskostnaden er kostnaden per enhet.

## Regler
- **Inntekt** (pris $p$ per enhet): $$I(x) = p \cdot x$$

  Inntekten er det bedriften får inn ved salget: prisen per enhet ganger antall solgte enheter. Modellen forutsetter at alle enhetene selges til samme pris $p$. Da blir grafen en rett linje gjennom origo med stigningstall $p$.

  Eksempel: En vare selges for 250 kr. Da er $I(x) = 250x$. Selger bedriften 120 enheter, er inntekten $I(120) = 250 \cdot 120 = 30\,000$ kr.

  Avhenger prisen av hvor mye som selges, setter du inn prisfunksjonen: $I(x) = p(x) \cdot x$. Med $p(x) = 300 - 2x$ blir $I(x) = 300x - 2x^2$. Ved 50 enheter er prisen 200 kr, og inntekten er $I(50) = 10\,000$ kr.

  Vanlig feil: å bruke kostnaden per enhet i stedet for prisen. Inntekt handler bare om det kunden betaler. Kostnadene kommer inn først i overskuddet.
- **Overskudd**: $$O(x) = I(x) - K(x)$$

  Overskuddet er det som blir igjen når kostnadene er trukket fra inntekten. Er $O(x)$ positiv, tjener bedriften penger. Er den negativ, går bedriften med underskudd. Nullpunktene til $O$ er der bedriften går i balanse.

  Eksempel: En bedrift selger varen for 250 kr og har kostnaden $K(x) = 0{,}5x^2 + 50x + 5000$. Da er

  $$O(x) = 250x - \left(0{,}5x^2 + 50x + 5000\right) = -0{,}5x^2 + 200x - 5000$$

  Ved 100 enheter er overskuddet $O(100) = -5000 + 20\,000 - 5000 = 10\,000$ kr.

  Vanlig feil: å glemme parentesen rundt $K(x)$. Da trekker du bare fra det første leddet, og de andre leddene får feil fortegn. Sett alltid hele $K(x)$ i parentes før du trekker fra.
- **Enhetskostnad**: $$E(x) = \frac{K(x)}{x}$$

  Enhetskostnaden er gjennomsnittlig kostnad per produserte enhet. Du deler den totale kostnaden på antall enheter. Den sier hva hver enhet koster i snitt, når både faste og variable kostnader er fordelt.

  Eksempel: $K(x) = 0{,}5x^2 + 50x + 5000$. Del hvert ledd på $x$:

  $$E(x) = 0{,}5x + 50 + \frac{5000}{x}$$

  Ved 50 enheter er $E(50) = 25 + 50 + 100 = 175$ kr per enhet. Kontroll: $K(50) = 8750$, og $\frac{8750}{50} = 175$.

  Enhetskostnaden synker først, fordi de faste kostnadene fordeles på flere enheter. Senere stiger den, fordi leddet $0{,}5x$ vokser.

  Vanlig feil: å dele bare noen av leddene på $x$. Alle leddene i $K(x)$ skal deles. Det faste leddet blir $\frac{5000}{x}$, ikke 5000.
- **Lavest enhetskostnad** (der $E'(x) = 0$): $$E(x) = K'(x)$$

  Enhetskostnaden er lavest der den er lik grensekostnaden $K'(x)$. Det følger av brøkregelen:

  $$E'(x) = \frac{K'(x) \cdot x - K(x)}{x^2}$$

  $E'(x) = 0$ når telleren er 0, altså når $K'(x) \cdot x = K(x)$. Deler du på $x$, får du $K'(x) = \frac{K(x)}{x} = E(x)$.

  Eksempel: $K(x) = 0{,}5x^2 + 50x + 5000$ gir $K'(x) = x + 50$ og $E(x) = 0{,}5x + 50 + \frac{5000}{x}$. Sett dem like:

  $$x + 50 = 0{,}5x + 50 + \frac{5000}{x} \quad\Rightarrow\quad 0{,}5x^2 = 5000 \quad\Rightarrow\quad x = 100$$

  Kontroll: $E(100) = 50 + 50 + 50 = 150$ og $K'(100) = 150$.

  Vanlig feil: å løse $K'(x) = 0$. Det gir ikke lavest enhetskostnad. Det er $E'(x) = 0$, eller $E(x) = K'(x)$, du skal løse.

## Nøkkelpunkter
- Sjekk enhetene. Står $K(x)$ i 1000 kr, må prisen også regnes i 1000 kr.

  En modell kan bruke en annen enhet enn kroner. Står $K(x)$ i 1000 kr, betyr $K(x) = 40$ at kostnaden er 40 000 kr. Alle størrelser du legger sammen eller trekker fra hverandre, må ha samme enhet. Ellers blir svaret meningsløst.

  Fremgangsmåte: skriv opp enheten til hver funksjon før du regner. Gjør om prisen til samme enhet. Gjør om tilbake til kroner i svaret.

  Eksempel: $K(x) = 2x + 40$ i 1000 kr, og prisen er 5000 kr per enhet. I tusen kroner er prisen 5, så $I(x) = 5x$. Da er

  $$O(x) = 5x - (2x + 40) = 3x - 40$$

  $O(20) = 20$, altså et overskudd på 20 000 kr.

  Vanlig feil: å skrive $I(x) = 5000x$ når $K(x)$ er i 1000 kr. Da blir inntekten tusen ganger for stor i forhold til kostnaden.
- Antall enheter er hele tall. Når CAS gir $x \approx 31{,}2$, sammenlign $O(31)$ og $O(32)$ før du svarer.

  En bedrift kan ikke selge 31,2 båter. Svaret må være et helt tall. Når $O'(x) = 0$ gir et desimaltall, ligger det beste hele tallet rett under eller rett over. Grafen kan være skjev, så det holder ikke alltid å runde av. Regn ut begge og sammenlign.

  Fremgangsmåte:

  1. Finn $x$ der $O'(x) = 0$, for eksempel med CAS.
  2. Regn ut $O$ for heltallet under og heltallet over.
  3. Velg det som gir størst overskudd, og oppgi begge verdiene som begrunnelse.

  Eksempel: $O(x) = -2x^2 + 61x - 100$ gir $O'(x) = -4x + 61 = 0$, altså $x = 15{,}25$. Da er $O(15) = 365$ og $O(16) = 364$. Bedriften bør produsere 15 enheter.

  Vanlig feil: å oppgi $x = 15{,}25$ som svar, eller å regne ut $O(15{,}25)$ som største overskudd. Den verdien kan bedriften ikke oppnå.
- Faste kostnader er konstantleddet i $K(x)$, altså $K(0)$.

  Faste kostnader er kostnader bedriften har uansett hvor mye den produserer, for eksempel husleie og maskiner. De er der også når $x = 0$. Derfor er de faste kostnadene $K(0)$. I et polynom er $K(0)$ konstantleddet, fordi alle andre ledd inneholder $x$ og blir 0. Resten av kostnadene er variable.

  Eksempel: $K(x) = 0{,}5x^2 + 50x + 5000$ har faste kostnader på 5000 kr.

  I båtbyggeriet er $K(x) = 150x \cdot 1{,}02^x + 300$ i 1000 kr. $K(0) = 0 + 300 = 300$, så de faste kostnadene er 300 000 kr per måned.

  Vanlig feil: å lese av konstantleddet når $K$ ikke er et polynom. For $K(x) = 200e^{0{,}01x} + 1000$ er $K(0) = 200 + 1000 = 1200$, fordi $e^0 = 1$. Regn derfor alltid ut $K(0)$ når du er usikker.
- Lavest enhetskostnad ligger der den momentane vekstfarten $K'(x)$ er lik gjennomsnittskostnaden $E(x)$.

  $E(x)$ er gjennomsnittskostnaden for alle enhetene så langt. $K'(x)$ er omtrent hva én enhet til koster. Koster den neste enheten mindre enn snittet, drar den snittet ned. Koster den mer, drar den snittet opp. Snittet er lavest akkurat der de to er like.

  Det virker som et karaktersnitt. Får du en karakter over snittet ditt, stiger snittet.

  Grafisk er $E(x)$ stigningstallet til linjen fra origo til punktet $(x, K(x))$ på kostnadsgrafen. Lavest enhetskostnad er der denne linjen tangerer grafen.

  Eksempel: Med $K(x) = 0{,}5x^2 + 50x + 5000$ er $E(100) = 150$ og $K'(100) = 150$. Ved 99 enheter er $K'(99) = 149$, som er under snittet, så snittet synker fortsatt. Ved 101 enheter er $K'(101) = 151$, og snittet begynner å stige.

  Vanlig feil: å tro at lavest enhetskostnad er der $K(x)$ er lavest. $K$ vokser hele tiden. Det er forholdet $\frac{K(x)}{x}$ som har et bunnpunkt.

## Eksamensoppgaver
### eksamen-1: Båtbyggeriet
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Et båtbyggeri har kostnaden $K(x) = 150x \cdot 1{,}02^x + 300$ (i 1000 kr) ved å produsere $x$ båter per måned. Alle båtene selges for 450 000 kr per stykk. Hvilken produksjonsmengde gir størst overskudd?

##### Hint
Med beløp i 1000 kr er $O(x) = 450x - K(x)$. Finn toppunktet med CAS, og sjekk hele tall.

##### Løsning
$$O(x) = 450x - 150x \cdot 1{,}02^x - 300$$
CAS gir $O'(x) = 0$ for $x \approx 31{,}2$. $O(31) \approx 5058{,}7$ og $O(32) \approx 5054{,}2$, så 31 båter per måned gir størst overskudd, omtrent 5,06 millioner kroner.

#### b)
Hvilken produksjonsmengde gir lavest enhetskostnad?

##### Hint
$E(x) = \frac{K(x)}{x}$. Finn bunnpunktet, og sjekk hele tall.

##### Løsning
$$E(x) = 150 \cdot 1{,}02^x + \frac{300}{x}$$
CAS gir $E'(x) = 0$ for $x \approx 9{,}2$. $E(9) \approx 212{,}60$ og $E(10) \approx 212{,}85$, så 9 båter per måned gir lavest enhetskostnad, omtrent 212 600 kr per båt.

#### c)
En kunde bestiller 60 båter en måned og betaler mer enn 450 000 kr per båt. Avtalen gir båtbyggeriet et overskudd på 12 millioner kroner. Hvilken pris per båt ble avtalt?

##### Hint
Sett $60p - K(60) = 12\,000$ (i 1000 kr), og løs for $p$.

##### Løsning
$K(60) \approx 29\,829{,}3$.
$$p = \frac{12\,000 + 29\,829{,}3}{60} \approx 697{,}2$$
Prisen var omtrent 697 000 kr per båt.

## Øvingsoppgaver
### oving-1: Største overskudd
- nivå: lett

#### a)
Overskuddet ved salg av $x$ enheter er $O(x) = -0{,}5x^2 + 40x - 300$. Finn hvilket salg som gir størst overskudd, og hvor stort det blir.

##### Hint
Løs $O'(x) = 0$.

##### Løsning
$$O'(x) = -x + 40 = 0 \quad\Rightarrow\quad x = 40, \qquad O(40) = -800 + 1600 - 300 = 500$$

### oving-2: Lavest enhetskostnad
- nivå: middels

#### a)
Kostnaden er $K(x) = 0{,}5x^2 + 20x + 800$. Finn produksjonsmengden som gir lavest enhetskostnad, og vis at $E(x) = K'(x)$ der.

##### Hint
$E(x) = 0{,}5x + 20 + \frac{800}{x}$.

##### Løsning
$$E'(x) = 0{,}5 - \frac{800}{x^2} = 0 \quad\Rightarrow\quad x^2 = 1600 \quad\Rightarrow\quad x = 40$$
$$E(40) = 20 + 20 + 20 = 60, \qquad K'(x) = x + 20, \qquad K'(40) = 60$$
Lavest enhetskostnad er 60 ved 40 enheter, og der er $E(40) = K'(40)$.

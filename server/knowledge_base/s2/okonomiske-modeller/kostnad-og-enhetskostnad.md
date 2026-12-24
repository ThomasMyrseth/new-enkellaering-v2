---
tittel: Kostnad, grensekostnad og enhetskostnad
rekkefølge: 1
---
Kostnadsfunksjonen $K(x)$ gir kostnaden ved å produsere $x$ enheter. Grensekostnaden $K'(x)$ er omtrent hva én enhet til koster, og enhetskostnaden er gjennomsnittskostnaden per enhet.

## Regler
- **Grensekostnad**: $$K'(x) \approx K(x + 1) - K(x)$$

  Grensekostnaden $K'(x)$ er omtrent hva det koster å produsere én enhet til, når du allerede produserer $x$ enheter.

  Hvorfor: $K'(x)$ er stigningstallet til tangenten. Øker $x$ med $1$, øker $K$ med omtrent $K'(x) \cdot 1$. Tilnærmingen er god når grafen ikke krummer mye over en enhet.

  Bruk grensekostnaden til å avgjøre om det lønner seg å produsere mer. Er grenseinntekten større enn grensekostnaden, øker overskuddet.

  Eksempel: kostnaden per uke er $K(x) = 0{,}1x^2 + 20x + 4000$ kroner. Da er $K'(x) = 0{,}2x + 20$ og $K'(100) = 40$. Den nøyaktige kostnaden for enhet nummer 101 er

  $$K(101) - K(100) = 7040{,}1 - 7000 = 40{,}1$$

  Tilnærmingen $40$ kroner er svært god.

  Vanlig feil: å regne ut $\frac{K(100)}{100}$ når oppgaven spør etter grensekostnaden. Det er enhetskostnaden.
- **Enhetskostnad**: $$E(x) = \frac{K(x)}{x}$$

  Enhetskostnaden er gjennomsnittskostnaden per enhet: den totale kostnaden delt på antall enheter.

  Hvorfor den har et minimum: de faste kostnadene fordeles på flere enheter når $x$ øker, og da synker $E(x)$ først. Men de variable kostnadene per enhet stiger ofte med produksjonen. Etter hvert får de $E(x)$ til å øke igjen.

  Bruk enhetskostnaden når oppgaven spør hva hver enhet koster i snitt, eller hvilken pris som minst må til for ikke å tape penger.

  Eksempel: $K(x) = 0{,}1x^2 + 20x + 4000$ gir

  $$E(x) = \frac{K(x)}{x} = 0{,}1x + 20 + \frac{4000}{x}$$

  Ved 100 enheter er $E(100) = 10 + 20 + 40 = 70$ kroner per enhet.

  Vanlig feil: å glemme å dele konstantleddet på $x$. $\frac{4000}{x}$ er de faste kostnadene per enhet.
- **Laveste enhetskostnad** (i $x_0$): $$E'(x_0) = 0 \quad\Leftrightarrow\quad K'(x_0) = E(x_0)$$

  Enhetskostnaden er lavest der grensekostnaden er lik enhetskostnaden.

  Hvorfor, med en karakter-analogi: får du en karakter under snittet ditt, synker snittet. Får du en karakter over snittet, stiger det. På samme måte: koster neste enhet mindre enn snittet, $K'(x) < E(x)$, synker snittet. Koster den mer, stiger snittet. I bunnpunktet er de to like.

  Slik gjør du det: løs $E'(x) = 0$ eller $K'(x) = E(x)$. Sjekk at det er et bunnpunkt, for eksempel med fortegnslinje for $E'$.

  Eksempel: med $E(x) = 0{,}1x + 20 + \frac{4000}{x}$ er

  $$E'(x) = 0{,}1 - \frac{4000}{x^2} = 0 \;\Rightarrow\; x^2 = 40\,000 \;\Rightarrow\; x = 200$$

  Da er $E(200) = 20 + 20 + 20 = 60$ og $K'(200) = 0{,}2 \cdot 200 + 20 = 60$. De er like, som regelen sier.

  Vanlig feil: å ta med den negative løsningen $x = -200$. Antall enheter kan ikke være negativt.
- **Grafisk**: enhetskostnaden i $x$ er stigningstallet til linjen fra origo til punktet $\left(x, K(x)\right)$. Den laveste enhetskostnaden er der denne linjen tangerer grafen til $K$: $$E(x_0) = \frac{K(x_0)}{x_0} = K'(x_0)$$

  Linjen fra origo til punktet $\left(x, K(x)\right)$ har stigningstall $\frac{K(x) - 0}{x - 0} = \frac{K(x)}{x}$. Det er enhetskostnaden. Lav enhetskostnad betyr altså en slak linje fra origo.

  Den slakeste linjen fra origo som treffer grafen, er den som så vidt berører den. Der er linjen også tangent til grafen. Da er stigningstallet både $E(x_0)$ og $K'(x_0)$.

  Slik gjør du det grafisk: legg en linjal i origo og drei den ned til den bare berører grafen til $K$. Berøringspunktet gir $x_0$, og stigningstallet gir den laveste enhetskostnaden.

  Eksempel: for $K(x) = 0{,}1x^2 + 20x + 4000$ går linjen fra origo til $(100, 7000)$ med stigningstall $70$. Linjen til $(200, 12\,000)$ har stigningstall $60$. Den tangerer grafen, fordi $K'(200) = 60$. Linjen til $x = 400$ har igjen stigningstall $70$.

  Vanlig feil: å tegne tangenten i et punkt uten å sjekke at den går gjennom origo. Bare tangenten gjennom origo gir den laveste enhetskostnaden.

## Nøkkelpunkter
- Grensekostnaden er stigningstallet til tangenten. Enhetskostnaden er stigningstallet til linjen gjennom origo.

  To linjer går gjennom punktet $\left(x, K(x)\right)$ på kostnadsgrafen. Tangenten har stigningstall $K'(x)$, grensekostnaden. Linjen fra origo har stigningstall $E(x)$, enhetskostnaden. Hold dem fra hverandre.

  Sammenligner du de to stigningstallene, ser du hvordan enhetskostnaden utvikler seg. Er tangenten slakere enn linjen fra origo, synker enhetskostnaden. Er tangenten brattere, stiger den.

  Eksempel: for $K(x) = 0{,}1x^2 + 20x + 4000$ er $K'(100) = 40$ og $E(100) = 70$. Tangenten er slakest, så enhetskostnaden synker ved $x = 100$. Ved $x = 400$ er $K'(400) = 100$ og $E(400) = 70$. Nå er tangenten brattest, og enhetskostnaden stiger.

  Vanlig feil: å lese grensekostnaden av som $y$-verdien på grafen. $K(x)$ er den totale kostnaden. Grensekostnaden er et stigningstall.
- Bevis for $K'(x_0) = E(x_0)$: brøkregelen gir $E'(x) = \frac{x\,K'(x) - K(x)}{x^2}$. Den er null når $K'(x) = \frac{K(x)}{x}$.

  Beviset viser hvorfor regelen gjelder for alle kostnadsfunksjoner, ikke bare for ett eksempel.

  Slik går beviset:

  1. Skriv $E(x) = \frac{K(x)}{x}$ og bruk brøkregelen med $u = K(x)$ og $v = x$. Da er $u' = K'(x)$ og $v' = 1$.
  2. Det gir $E'(x) = \frac{x \cdot K'(x) - K(x) \cdot 1}{x^2}$.
  3. En brøk er null når telleren er null: $x\,K'(x) = K(x)$.
  4. Del på $x$: $K'(x) = \frac{K(x)}{x} = E(x)$.

  Beviset gir også fortegnet til $E'$. Nevneren $x^2$ er positiv. Derfor er $E'(x) > 0$ akkurat når $K'(x) > E(x)$.

  Eksempel: med $K(x) = 0{,}1x^2 + 20x + 4000$ er telleren $x(0{,}2x + 20) - \left(0{,}1x^2 + 20x + 4000\right) = 0{,}1x^2 - 4000$. Den er null for $x = 200$.

  Vanlig feil: å glemme at $v' = 1$, eller å sette nevneren $x^2$ lik null.
- Tolk med enheter: «Ved produksjon av 200 enheter koster én enhet til omtrent 4,45 kroner.»

  Grensekostnad og enhetskostnad har begge enheten kroner per enhet, men de betyr forskjellige ting. Tolkningen må vise hvilken av dem du snakker om.

  Slik formulerer du deg:

  - Grensekostnad: «Ved produksjon av $x$ enheter koster én enhet til omtrent [svar] kroner.»
  - Enhetskostnad: «Ved produksjon av $x$ enheter er kostnaden i gjennomsnitt [svar] kroner per enhet.»

  Ta med tidsenheten hvis produksjonen er per uke eller per dag.

  Eksempel: $K(x) = 0{,}1x^2 + 20x + 4000$, der $x$ er antall enheter per uke. $K'(100) = 40$ betyr: «Ved produksjon av 100 enheter per uke koster én enhet til omtrent 40 kroner.» $E(100) = 70$ betyr: «Ved 100 enheter per uke koster hver enhet i gjennomsnitt 70 kroner.»

  Vanlig feil: å skrive bare «kostnaden er 40». Da er det uklart om det gjelder én enhet, alle enhetene eller snittet.
- Oppgi definisjonsmengden når modellen har en, og sjekk at svaret ligger i den.

  En modell gjelder bare for de $x$-verdiene den er laget for, for eksempel opp til kapasiteten til fabrikken. Et svar utenfor definisjonsmengden er ikke et gyldig svar.

  Slik gjør du det:

  1. Les av definisjonsmengden i oppgaven og skriv den opp.
  2. Regn ut svaret.
  3. Sjekk at svaret ligger i definisjonsmengden. Ligger det utenfor, må du se på endepunktene.

  Eksempel: $K(x) = 0{,}1x^2 + 20x + 4000$ gjelder for $x \in [0, 150]$, fordi bedriften høyst kan lage 150 enheter per uke. $E'(x) = 0$ gir $x = 200$, men det ligger utenfor. $E$ synker på hele $\langle 0, 150]$, så den laveste enhetskostnaden er i endepunktet:

  $$E(150) = 15 + 20 + \frac{4000}{150} \approx 61{,}67$$

  Vanlig feil: å svare $x = 200$ uten å sjekke. Bedriften kan ikke produsere så mye.

## Eksamensoppgaver
### eksamen-1: Grensekostnad lik enhetskostnad
- eksamen: S2 høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S2_2024_h%C3%B8st_L%C3%98SNING
- regel: grensekostnad, enhetskostnad, laveste-enhetskostnad

#### a)
Kostnaden i kroner ved å produsere $x$ enheter av en vare per uke er $$K(x) = 0{,}25x^2 + 10x + 2500$$ For hvilken $x$ er grensekostnaden lik enhetskostnaden? Gi en praktisk tolkning av svaret.

##### Hint
Finn $K'(x)$ og $E(x) = \frac{K(x)}{x}$, og sett dem like.

##### Løsning
$$K'(x) = 0{,}5x + 10 \qquad E(x) = 0{,}25x + 10 + \frac{2500}{x}$$
$$0{,}5x + 10 = 0{,}25x + 10 + \frac{2500}{x} \quad\Rightarrow\quad 0{,}25x^2 = 2500 \quad\Rightarrow\quad x = 100$$
Ved 100 enheter per uke er enhetskostnaden lavest. Da er $E(100) = 25 + 10 + 25 = 60$ kroner per enhet.

#### b)
Bedriften selger varen for 150 kroner per enhet. Hvor mange enheter må den produsere og selge for at overskuddet skal bli størst mulig?

##### Hint
Overskuddet er størst når grenseinntekten er lik grensekostnaden. Her er grenseinntekten 150.

##### Løsning
$$O'(x) = 150 - (0{,}5x + 10) = 0 \quad\Rightarrow\quad x = 280$$
$O'(x) > 0$ for $x < 280$ og $O'(x) < 0$ for $x > 280$. Overskuddet er størst ved 280 enheter per uke.

##### Svar
tall: 280

### eksamen-2: Eksponentiell kostnadsfunksjon
- eksamen: S2 høst 2025
- dato: 2025-11-17
- del: 2
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2025_h%C3%B8st_L%C3%98SNING
- regel: grensekostnad, laveste-enhetskostnad, enhetskostnad

#### a)
Kostnaden i kroner ved å produsere $x$ enheter per dag er $$K(x) = 500 \cdot e^{\frac{x}{250}}, \qquad x \in [0, 500]$$ Bestem $K'(200)$, og gi en praktisk tolkning.

##### Hint
Bruk $\left(e^{kx}\right)' = k\,e^{kx}$ med $k = \frac{1}{250}$, eller CAS.

##### Løsning
$$K'(x) = 2\,e^{\frac{x}{250}} \qquad K'(200) = 2\,e^{0{,}8} \approx 4{,}45$$
Når bedriften produserer 200 enheter per dag, koster én enhet til omtrent 4,45 kroner.

#### b)
Bestem produksjonsmengden som gir lavest enhetskostnad, og finn denne enhetskostnaden.

##### Hint
Løs $E'(x) = 0$ med $E(x) = \frac{K(x)}{x}$, eller løs $K'(x) = E(x)$.

##### Løsning
$$K'(x) = E(x) \quad\Rightarrow\quad 2\,e^{\frac{x}{250}} = \frac{500\,e^{\frac{x}{250}}}{x} \quad\Rightarrow\quad x = 250$$
$$E(250) = \frac{500e}{250} = 2e \approx 5{,}44$$
Lavest enhetskostnad er omtrent 5,44 kroner, ved 250 enheter per dag.

##### Svar
[x] tall: 250
[enhetskostnad] uttrykk: 2e

#### c)
Inntekten i kroner ved salg av $x$ enheter per dag er $I(x) = 60x - 0{,}12x^2$. Hvor mange enheter må bedriften produsere og selge for å gå med overskudd?

##### Hint
Løs $I(x) > K(x)$ grafisk eller med CAS. Husk at $x$ er et helt tall.

##### Løsning
CAS gir at $I(x) = K(x)$ for $x \approx 8{,}8$ og $x \approx 444{,}5$, og $I(x) > K(x)$ mellom disse verdiene.

Bedriften går med overskudd når den produserer og selger mellom 9 og 444 enheter per dag.

## Øvingsoppgaver
### oving-4: Laveste enhetskostnad
- nivå: middels
- regel: laveste-enhetskostnad, enhetskostnad, grensekostnad

#### a)
Kostnaden ved å produsere $x$ enheter er $K(x) = 0{,}02x^2 + 8x + 1800$ kroner. Finn produksjonsmengden som gir lavest enhetskostnad, og vis at grensekostnaden er lik enhetskostnaden der.

##### Hint
$E(x) = \frac{K(x)}{x} = 0{,}02x + 8 + \frac{1800}{x}$. Deriver og sett lik null.

##### Løsning
$$E'(x) = 0{,}02 - \frac{1800}{x^2} = 0 \quad\Rightarrow\quad x^2 = 90\,000 \quad\Rightarrow\quad x = 300$$
$E'$ skifter fra negativ til positiv i $x = 300$, så det er et bunnpunkt.
$$E(300) = 6 + 8 + 6 = 20 \qquad K'(x) = 0{,}04x + 8 \qquad K'(300) = 20$$
Lavest enhetskostnad er 20 kroner, ved 300 enheter. Der er $E(300) = K'(300)$.

##### Svar
[x] tall: 300

## Flervalg
### flervalg-1
- regel: grensekostnad

Kostnaden er $K(x) = 0{,}1x^2 + 20x + 4000$ kroner. Hva er grensekostnaden ved $x = 100$?

- [x] $40$ kroner per enhet
  Riktig. $K'(x) = 0{,}2x + 20$, så $K'(100) = 40$. Én enhet til koster omtrent 40 kroner.
- [ ] $70$ kroner per enhet
  Det er enhetskostnaden, $\frac{K(100)}{100}$. Grensekostnaden er $K'(100)$.
- [ ] $7000$ kroner
  Det er den totale kostnaden $K(100)$. Grensekostnaden er stigningstallet $K'(100)$.
- [ ] $30$ kroner per enhet
  Du har derivert $0{,}1x^2$ til $0{,}1x$. Potensregelen gir $\left(0{,}1x^2\right)' = 0{,}2x$.

### flervalg-2
- regel: enhetskostnad

Kostnaden er $K(x) = 0{,}1x^2 + 20x + 4000$. Hva er enhetskostnaden $E(x)$?

- [x] $E(x) = 0{,}1x + 20 + \frac{4000}{x}$
  Riktig. Del hvert ledd på $x$: $\frac{0{,}1x^2}{x} + \frac{20x}{x} + \frac{4000}{x}$.
- [ ] $E(x) = 0{,}1x + 20 + 4000$
  Du har glemt å dele konstantleddet på $x$. $\frac{4000}{x}$ er de faste kostnadene per enhet.
- [ ] $E(x) = 0{,}2x + 20$
  Det er grensekostnaden $K'(x)$. Enhetskostnaden er $\frac{K(x)}{x}$.
- [ ] $E(x) = 0{,}1x^3 + 20x^2 + 4000x$
  Du har ganget med $x$. Enhetskostnaden er den totale kostnaden delt på antall enheter.

### flervalg-3
- regel: laveste-enhetskostnad

Kostnaden er $K(x) = 0{,}5x^2 + 20x + 800$, så $E(x) = 0{,}5x + 20 + \frac{800}{x}$. Hvilken produksjonsmengde gir lavest enhetskostnad?

- [x] $x = 40$
  Riktig. $E'(x) = 0{,}5 - \frac{800}{x^2} = 0$ gir $x^2 = 1600$, og bare $x = 40$ er positiv. $E'$ skifter fra $-$ til $+$ der.
- [ ] $x = 40$ og $x = -40$
  Antall enheter kan ikke være negativt. Bare $x = 40$ er et gyldig svar.
- [ ] $x = 1600$
  Du har glemt å ta kvadratroten. $x^2 = 1600$ gir $x = 40$.
- [ ] $x = -20$
  Du har løst $K'(x) = x + 20 = 0$. Lavest enhetskostnad finner du med $E'(x) = 0$, eller med $K'(x) = E(x)$.

### flervalg-4
- regel: laveste-enhetskostnad

Med $E(x) = 0{,}5x + 20 + \frac{800}{x}$ er enhetskostnaden lavest ved $x = 40$. Hva er den laveste enhetskostnaden?

- [x] $60$ kroner per enhet
  Riktig. $E(40) = 20 + 20 + 20 = 60$. Kontroll: $K'(x) = x + 20$ gir $K'(40) = 60$, lik enhetskostnaden.
- [ ] $40$ kroner per enhet
  40 er produksjonsmengden, ikke enhetskostnaden. Sett $x = 40$ inn i $E(x)$.
- [ ] $2400$ kroner
  Det er den totale kostnaden $K(40)$. Enhetskostnaden er $\frac{K(40)}{40} = 60$.
- [ ] $0$ kroner per enhet
  Du har satt $x = 40$ inn i $E'(x)$. Den er null i bunnpunktet. Verdien finner du i $E(x)$.

### flervalg-5
- regel: grafisk

Grafen til kostnadsfunksjonen $K$ er tegnet. Hvordan leser du av enhetskostnaden ved $x = 100$?

- [x] Som stigningstallet til linjen fra origo til punktet $\left(100, K(100)\right)$.
  Riktig. Linjen har stigningstall $\frac{K(100) - 0}{100 - 0} = \frac{K(100)}{100}$, og det er enhetskostnaden.
- [ ] Som stigningstallet til tangenten i $\left(100, K(100)\right)$.
  Stigningstallet til tangenten er $K'(100)$, grensekostnaden. Enhetskostnaden er stigningstallet til linjen fra origo.
- [ ] Som $y$-verdien $K(100)$.
  $K(100)$ er den totale kostnaden for 100 enheter. Du må dele på 100 for å få kostnaden per enhet.
- [ ] Som arealet under grafen fra $0$ til $100$.
  Arealet har ingen tolkning her. Enhetskostnaden er stigningstallet til linjen fra origo til punktet på grafen.

### flervalg-6
- regel: grafisk, laveste-enhetskostnad

Hvor på grafen til $K$ er enhetskostnaden lavest?

- [x] Der en linje fra origo så vidt berører grafen, altså tangerer den.
  Riktig. Den slakeste linjen fra origo som treffer grafen, tangerer den. Der er $E(x_0) = K'(x_0)$.
- [ ] I bunnpunktet på grafen til $K$.
  Kostnadsgrafen stiger som regel hele tiden. Lavest enhetskostnad handler om stigningstallet til linjen fra origo, ikke om laveste $K(x)$.
- [ ] Der grafen skjærer $y$-aksen.
  Skjæringen med $y$-aksen er de faste kostnadene $K(0)$. Der produseres ingen enheter, og enhetskostnaden er ikke definert.
- [ ] Der grafen er brattest.
  Der er grensekostnaden høyest. Lavest enhetskostnad er der tangenten går gjennom origo.

### flervalg-7
- regel: grafisk, laveste-enhetskostnad

For en kostnadsfunksjon er $K'(100) = 40$ og $E(100) = 70$. Hva skjer med enhetskostnaden når produksjonen øker litt fra 100?

- [x] Den synker.
  Riktig. Én enhet til koster 40 kroner, som er under snittet på 70. Da trekkes snittet ned. Formelt er $E'(x) > 0$ bare når $K'(x) > E(x)$.
- [ ] Den stiger.
  Den stiger bare når grensekostnaden er større enn enhetskostnaden. Her er $K'(100) = 40 < 70$.
- [ ] Den er lavest akkurat i $x = 100$.
  Lavest enhetskostnad krever $K'(x) = E(x)$. Her er $40 \neq 70$.
- [ ] Det kan ikke avgjøres uten å kjenne $K(x)$.
  Det holder å sammenligne $K'(100)$ og $E(100)$. Er grensekostnaden under snittet, synker snittet.

---
tittel: Normalfordelingen
rekkefølge: 1
---
En normalfordelt variabel $X$ har en klokkeformet tetthetsfunksjon med toppunkt i $\mu$ og vendepunkter i $\mu - \sigma$ og $\mu + \sigma$. Vi regner ut sannsynligheter ved å standardisere til $Z$ og bruke tabellen eller CAS.

## Regler
- **Standardisering**: $$Z = \frac{X - \mu}{\sigma}$$

  $Z$ sier hvor mange standardavvik verdien $X$ ligger over eller under forventningen $\mu$. En positiv $z$ ligger over $\mu$, og en negativ $z$ ligger under.

  Hvorfor: når du trekker fra $\mu$, flyttes sentrum til $0$. Når du deler på $\sigma$, blir standardavviket $1$. Da er $Z$ standard normalfordelt, med $\mu = 0$ og $\sigma = 1$. Alle normalfordelinger kan dermed bruke den samme tabellen.

  Bruk standardisering før du slår opp i tabellen, og når du vil sammenligne verdier fra ulike fordelinger.

  Eksempel: høyden til voksne menn er normalfordelt med $\mu = 180$ cm og $\sigma = 6$ cm. En mann på 189 cm har

  $$z = \frac{189 - 180}{6} = 1{,}5$$

  Han er altså $1{,}5$ standardavvik høyere enn gjennomsnittet.

  Vanlig feil: å dele på variansen $\sigma^2$ i stedet for standardavviket $\sigma$.
- **Sannsynlighet** ($G$ er den kumulative fordelingen til $Z$): $$P(X \leq a) = G\left(\frac{a - \mu}{\sigma}\right)$$

  Sannsynligheten for at $X$ er høyst $a$, er arealet under normalfordelingskurven til venstre for $a$. Du finner den ved å standardisere $a$ og slå opp $G(z)$ i tabellen. $G(z)$ er arealet til venstre for $z$ under standardkurven.

  For en kontinuerlig fordeling er $P(X = a) = 0$. Derfor er $P(X < a)$ og $P(X \leq a)$ det samme.

  Eksempel: med $\mu = 180$ cm og $\sigma = 6$ cm er

  $$P(X \leq 189) = G\left(\frac{189 - 180}{6}\right) = G(1{,}5) = 0{,}9332$$

  Om lag $93\,\%$ av mennene er 189 cm eller lavere.

  På del 2 kan du også bruke sannsynlighetskalkulatoren med $\mu$ og $\sigma$ direkte.

  Vanlig feil: å slå opp $G(189)$ uten å standardisere. Tabellen gjelder bare for $Z$.
- **Komplement og symmetri**: $$P(X > a) = 1 - P(X \leq a) \qquad G(-z) = 1 - G(z)$$

  Hele arealet under kurven er $1$. Derfor er arealet til høyre for $a$ lik $1$ minus arealet til venstre. Kurven til $Z$ er også symmetrisk om $0$. Arealet til venstre for $-z$ er derfor like stort som arealet til høyre for $z$.

  Bruk komplementet når oppgaven sier «mer enn» eller «minst». Bruk symmetrien når tabellen bare har positive $z$, eller for å kontrollere et svar.

  Eksempel: med $\mu = 180$ og $\sigma = 6$ er

  $$P(X > 189) = 1 - G(1{,}5) = 1 - 0{,}9332 = 0{,}0668$$

  Symmetrien gir $P(X < 171) = G(-1{,}5) = 1 - G(1{,}5) = 0{,}0668$. Da er $P(171 < X < 189) = 0{,}9332 - 0{,}0668 = 0{,}8664$.

  Vanlig feil: å skrive $G(-z) = -G(z)$. En sannsynlighet kan aldri være negativ.
- **Tommelfingerregler**: $$P(\mu - \sigma < X < \mu + \sigma) \approx 68\,\% \qquad P(\mu - 2\sigma < X < \mu + 2\sigma) \approx 95\,\%$$

  I enhver normalfordeling ligger om lag $68\,\%$ av verdiene innenfor ett standardavvik fra $\mu$. Om lag $95\,\%$ ligger innenfor to standardavvik. Nesten alle, om lag $99{,}7\,\%$, ligger innenfor tre standardavvik.

  Hvorfor: tallene kommer fra tabellen. $G(1) - G(-1) \approx 0{,}68$ og $G(2) - G(-2) \approx 0{,}95$.

  Bruk reglene til raske overslag på del 1 og til å sjekke svar.

  Eksempel: høyden er normalfordelt med $\mu = 180$ cm og $\sigma = 6$ cm. Om lag $68\,\%$ er mellom 174 og 186 cm. Om lag $95\,\%$ er mellom 168 og 192 cm. Da er om lag $2{,}5\,\%$ høyere enn 192 cm, fordi de resterende $5\,\%$ fordeler seg likt på hver side.

  Vanlig feil: å tro at $95\,\%$ ligger over $\mu - 2\sigma$. Over $\mu - 2\sigma$ ligger om lag $97{,}5\,\%$. Regelen gjelder intervallet på begge sider av $\mu$.

## Nøkkelpunkter
- Tegn alltid en skisse av kurven og marker området du skal finne. Da ser du om svaret skal være over eller under $0{,}5$.

  En skisse tar noen sekunder og avslører de fleste fortegnsfeil. Du ser med en gang om området er større eller mindre enn halve arealet.

  Slik gjør du det:

  1. Tegn en klokkeformet kurve og merk $\mu$ på midten.
  2. Merk verdien eller verdiene fra oppgaven på riktig side av $\mu$.
  3. Skraver området oppgaven spør etter.
  4. Inneholder området $\mu$, skal svaret være over $0{,}5$. Ellers skal det være under.

  Eksempel: lyspærer varer $\mu = 800$ timer med $\sigma = 40$. Hva er $P(X > 760)$? Skissen viser at området til høyre for 760 inneholder 800. Svaret må være over $0{,}5$:

  $$P(X > 760) = 1 - G(-1) = 1 - 0{,}1587 = 0{,}8413$$

  Vanlig feil: å svare $0{,}1587$. Skissen viser at det er arealet på feil side.
- Tabellen i vedlegget gir $P(Z \leq z)$. For «mer enn» må du ta $1 - G(z)$.

  Tabellen gir alltid arealet til venstre for $z$. Spør oppgaven etter noe annet, må du regne om.

  Slik regner du om:

  - «Mindre enn $a$»: $G(z)$ direkte.
  - «Mer enn $a$»: $1 - G(z)$.
  - «Mellom $a$ og $b$»: $G(z_b) - G(z_a)$.

  Eksempel: fyllmengden i flasker er normalfordelt med $\mu = 500$ ml og $\sigma = 5$ ml. Da er

  $$P(X > 510) = 1 - G(2) = 1 - 0{,}9772 = 0{,}0228$$

  $$P(495 < X < 510) = G(2) - G(-1) = 0{,}9772 - 0{,}1587 = 0{,}8185$$

  Vanlig feil: å bruke $G(z)$ når oppgaven sier «mer enn» eller «minst». Les ordene nøye, og se på skissen.
- Baklengs: kjenner du en sannsynlighet, finn $z$ i tabellen og løs $\frac{k - \mu}{\sigma} = z$ for $k$.

  Noen ganger kjenner du sannsynligheten og skal finne grensen $k$. Da bruker du tabellen motsatt vei: du leter etter sannsynligheten inne i tabellen og leser av $z$.

  Slik gjør du det:

  1. Skriv sannsynligheten som $P(X \leq k)$. Er den gitt som «mer enn», tar du $1$ minus.
  2. Finn $z$ med $G(z)$ nærmest denne verdien.
  3. Løs $\frac{k - \mu}{\sigma} = z$, som gir $k = \mu + z \cdot \sigma$.

  Eksempel: fødselsvekt er normalfordelt med $\mu = 3500$ g og $\sigma = 500$ g. Hvor går grensen for de $10\,\%$ letteste? Tabellen gir $G(-1{,}28) \approx 0{,}10$, så

  $$k = 3500 - 1{,}28 \cdot 500 = 2860$$

  De $10\,\%$ letteste veier under om lag 2860 g.

  Vanlig feil: å glemme steg 1. For de $10\,\%$ tyngste skal du finne $G(z) = 0{,}90$. Det gir $z \approx 1{,}28$ og $k = 4140$ g.
- Grafen: høyt og smalt betyr lite $\sigma$. Arealet under kurven er alltid 1.

  Arealet under kurven er den samlede sannsynligheten, og den er alltid $1$. Blir kurven smalere, må den derfor bli høyere for å beholde arealet. Toppunktet ligger ved $\mu$, og vendepunktene ligger ved $\mu - \sigma$ og $\mu + \sigma$.

  Høyden på toppen er $\frac{1}{\sigma\sqrt{2\pi}}$. Halverer du $\sigma$, blir kurven dobbelt så høy.

  Bruk dette når du skal koble grafer til fordelinger. Finn $\mu$ ved toppen og $\sigma$ som avstanden fra toppen til et vendepunkt.

  Eksempel: med $\sigma = 8$ er toppen om lag $0{,}050$ høy. Med $\sigma = 4$ er den om lag $0{,}100$. Den smale kurven er høyest, men arealet under begge er $1$.

  Vanlig feil: å tro at en høyere kurve betyr flere observasjoner eller større sannsynlighet totalt. Den betyr bare at verdiene ligger tettere rundt $\mu$.
- Eksempler fra virkeligheten: høyde, fødselsvekt, fyllmengde i flasker og målefeil.

  Normalfordelingen passer når en størrelse er summen av mange små, uavhengige påvirkninger. Høyden din påvirkes av mange gener og av miljøet. Fyllmengden i en flaske påvirkes av mange små variasjoner i maskinen. Summen av mange små bidrag blir tilnærmet normalfordelt. Det følger av sentralgrensesetningen.

  Kjennetegn på en normalfordelt størrelse:

  - Fordelingen er symmetrisk om gjennomsnittet.
  - De fleste verdiene ligger nær gjennomsnittet.
  - Svært store og svært små verdier er sjeldne.

  Eksempel: høyden til 18 år gamle gutter, fødselsvekt og målefeil ved en vekt er rimelig normalfordelt. Inntekt er det ikke. Mange tjener middels, men noen få tjener svært mye. Fordelingen har derfor en lang hale mot høyre.

  Vanlig feil: å bruke normalfordeling på skjeve data, som inntekt eller ventetid. Da blir sannsynlighetene feil, særlig i halene.
- Se figuren [Normalfordelingskurven](kb:s2/normalfordeling/figur/normalfordelingskurve) for sammenhengen mellom areal og sannsynlighet.

  Figuren viser normalfordelingskurven med fire glidere: forventningen $\mu$, standardavviket $\sigma$, nedre grense $a$ og øvre grense $b$. Det skraverte arealet mellom $a$ og $b$ er sannsynligheten $P(a < X < b)$. Den står under figuren. De stiplede linjene viser vendepunktene $\mu - \sigma$ og $\mu + \sigma$.

  Slik bruker du den:

  1. Start med $\mu = 50$, $\sigma = 8$, $a = 42$ og $b = 58$. Det er ett standardavvik på hver side, og figuren viser $0{,}683$.
  2. Sett $a = 34$ og $b = 66$. Nå er det to standardavvik på hver side, og sannsynligheten blir om lag $0{,}954$.
  3. Behold $a = 42$ og $b = 58$, og sett $\sigma = 4$. Kurven blir høyere og smalere, og sannsynligheten blir igjen om lag $0{,}954$.
  4. Endre $\mu$. Kurven flytter seg sidelengs, men formen er den samme.

  Vanlig feil: å lese høyden på kurven som en sannsynlighet. Det er arealet under kurven som er sannsynligheten.

## Eksamensoppgaver
### eksamen-1: Levetiden til lyspærer
- eksamen: S2 vår 2023
- dato: 2023-05-24
- del: 1
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V23_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S2_2023_v%C3%A5r_L%C3%98SNING
- regel: standardisering, sannsynlighet, komplement-og-symmetri

#### a)
Levetiden $X$ til en tilfeldig valgt lyspære er normalfordelt med forventning 800 timer og standardavvik 40 timer. Bestem sannsynligheten for at en lyspære varer i mer enn 880 timer.

##### Hint
Standardiser: hvor mange standardavvik er 880 over 800?

##### Løsning
$$P(X > 880) = 1 - G\left(\frac{880 - 800}{40}\right) = 1 - G(2) = 1 - 0{,}9772 = 0{,}0228$$
Sannsynligheten er omtrent 2,3 %.

##### Svar
tall: 0,0228 ± 0,0005

#### b)
Sannsynligheten er 72,6 % for at levetiden er mer enn $t$ timer. Bestem $t$.

##### Hint
$P(X > t) = 0{,}726$ betyr $P(X \leq t) = 0{,}274$. Finn $z$ i tabellen.

##### Løsning
$$G(z) = 0{,}274 \quad\Rightarrow\quad z = -0{,}6$$
$$\frac{t - 800}{40} = -0{,}6 \quad\Rightarrow\quad t = 800 - 24 = 776$$

##### Svar
tall: 776 ± 1

#### c)
Hvor har tetthetsfunksjonen til $X$ toppunkt og vendepunkter? Forklar hvordan du kan kjenne igjen grafen.

##### Hint
Toppunktet ligger ved forventningen, og vendepunktene ett standardavvik på hver side.

##### Løsning
Toppunktet er ved $x = 800$, og vendepunktene er ved $x = 760$ og $x = 840$. Riktig graf er symmetrisk om 800 og skifter krumning ved 760 og 840. Nesten hele arealet ligger mellom $800 - 3 \cdot 40 = 680$ og $800 + 3 \cdot 40 = 920$.

### eksamen-2: Finn standardavviket
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING
- regel: standardisering, sannsynlighet, komplement-og-symmetri

#### a)
Vekten til en type brød er normalfordelt med forventning 3200 gram. 6,7 % av brødene veier mer enn 3500 gram. Vis at standardavviket er 200 gram.

##### Hint
$P(X > 3500) = 0{,}067$ gir $P(X \leq 3500) = 0{,}933$. Finn $z$ i tabellen.

##### Løsning
$$G(z) = 0{,}933 \quad\Rightarrow\quad z = 1{,}5$$
$$\frac{3500 - 3200}{\sigma} = 1{,}5 \quad\Rightarrow\quad \sigma = \frac{300}{1{,}5} = 200$$

#### b)
Bestem sannsynligheten for at et tilfeldig brød veier mindre enn 3000 gram.

##### Hint
3000 gram er ett standardavvik under forventningen.

##### Løsning
$$P(X < 3000) = G\left(\frac{3000 - 3200}{200}\right) = G(-1) = 0{,}1587$$

##### Svar
tall: 0,1587 ± 0,0005

## Øvingsoppgaver
### oving-1: Sannsynlighet fra tabellen
- nivå: lett
- regel: standardisering, sannsynlighet, komplement-og-symmetri, tommelfingerregler

#### a)
$X$ er normalfordelt med $\mu = 100$ og $\sigma = 15$. Bestem $P(X < 130)$ og $P(85 < X < 115)$.

##### Hint
Standardiser grensene. 130 er to standardavvik over $\mu$, og 85 og 115 er ett standardavvik på hver side.

##### Løsning
$$P(X < 130) = G(2) = 0{,}9772$$
$$P(85 < X < 115) = G(1) - G(-1) = 0{,}8413 - 0{,}1587 = 0{,}6826$$

##### Svar
[P(X < 130)] tall: 0,9772 ± 0,0005
[P(85 < X < 115)] tall: 0,6826 ± 0,001

### oving-2: Finn grensen baklengs
- nivå: middels
- regel: standardisering, sannsynlighet

#### a)
$X$ er normalfordelt med $\mu = 50$ og $\sigma = 8$. Bestem $k$ slik at $P(X < k) = 0{,}95$.

##### Hint
Finn $z$ med $G(z) = 0{,}95$ i tabellen eller med CAS.

##### Løsning
$$G(z) = 0{,}95 \quad\Rightarrow\quad z \approx 1{,}645$$
$$k = 50 + 1{,}645 \cdot 8 \approx 63{,}2$$

##### Svar
tall: 63,2 ± 0,1

## Flervalg
### flervalg-1
- regel: standardisering

Fyllmengden i flasker er normalfordelt med $\mu = 500$ ml og $\sigma = 5$ ml. Hva er $z$-verdien til en flaske med 510 ml?

- [x] $z = 2$
  Riktig. $z = \frac{510 - 500}{5} = 2$. Flasken har to standardavvik mer enn forventningen.
- [ ] $z = 0{,}4$
  Du har delt på variansen $\sigma^2 = 25$. Del på standardavviket $\sigma = 5$.
- [ ] $z = 102$
  Du har delt $510$ på $5$ uten å trekke fra $\mu$ først. Standardiser med $\frac{X - \mu}{\sigma}$.
- [ ] $z = 10$
  $10$ ml er avviket fra forventningen. Du må dele på $\sigma = 5$ for å få antall standardavvik.

### flervalg-2
- regel: sannsynlighet

Høyden til voksne menn er normalfordelt med $\mu = 180$ cm og $\sigma = 6$ cm. Tabellen gir $G(1{,}5) = 0{,}9332$. Hva er $P(X \leq 189)$?

- [x] $0{,}9332$
  Riktig. $z = \frac{189 - 180}{6} = 1{,}5$, og $P(X \leq 189) = G(1{,}5)$.
- [ ] $0{,}0668$
  Det er $P(X > 189) = 1 - G(1{,}5)$. «Høyst 189» er arealet til venstre, og det er $G(1{,}5)$.
- [ ] $1{,}5$
  Det er $z$-verdien. Sannsynligheten finner du ved å slå opp $G(1{,}5)$ i tabellen.
- [ ] $0{,}8664$
  Det er $P(171 < X < 189)$, sannsynligheten mellom to grenser. Her er det bare en øvre grense.

### flervalg-3
- regel: komplement-og-symmetri

Levetiden til lyspærer er normalfordelt med $\mu = 800$ timer og $\sigma = 40$ timer. Tabellen gir $G(-1) = 0{,}1587$. Hva er $P(X > 760)$?

- [x] $0{,}8413$
  Riktig. $P(X > 760) = 1 - G(-1) = 1 - 0{,}1587 = 0{,}8413$. Området inneholder $\mu$, så svaret er over $0{,}5$.
- [ ] $0{,}1587$
  Det er arealet til venstre for 760. «Mer enn» er arealet til høyre, $1 - G(-1)$.
- [ ] $0{,}6826$
  Det er sannsynligheten mellom 760 og 840. Her er det ingen øvre grense.
- [ ] $0{,}3413$
  Det er bare området mellom 760 og 800. Arealet til høyre for 800 er med i tillegg.

### flervalg-4
- regel: komplement-og-symmetri

Tabellen gir $G(1{,}5) = 0{,}9332$. Hva er $G(-1{,}5)$?

- [x] $0{,}0668$
  Riktig. Kurven er symmetrisk, så $G(-1{,}5) = 1 - G(1{,}5) = 0{,}0668$.
- [ ] $-0{,}9332$
  $G(-z) = -G(z)$ er feil. En sannsynlighet kan aldri være negativ. Riktig er $1 - G(z)$.
- [ ] $0{,}9332$
  Det er arealet til venstre for $+1{,}5$. Arealet til venstre for $-1{,}5$ er mye mindre.
- [ ] $0{,}4332$
  Det er arealet mellom $0$ og $1{,}5$. $G(-1{,}5)$ er arealet til venstre for $-1{,}5$.

### flervalg-5
- regel: sannsynlighet, komplement-og-symmetri

Fyllmengden er normalfordelt med $\mu = 500$ ml og $\sigma = 5$ ml. Tabellen gir $G(2) = 0{,}9772$, $G(1) = 0{,}8413$ og $G(-1) = 0{,}1587$. Hva er $P(495 < X < 510)$?

- [x] $0{,}8185$
  Riktig. $z = -1$ og $z = 2$ gir $G(2) - G(-1) = 0{,}9772 - 0{,}1587 = 0{,}8185$.
- [ ] $0{,}1359$
  Du har brukt $G(1)$ for den nedre grensen. 495 ligger under $\mu$, så $z = -1$.
- [ ] $1{,}1359$
  Du har lagt sammen. «Mellom» er $G(z_b) - G(z_a)$. En sannsynlighet kan heller ikke være over $1$.
- [ ] $0{,}6826$
  Det gjelder bare ett standardavvik på hver side. Her går intervallet fra $-1$ til $+2$ standardavvik.

### flervalg-6
- regel: tommelfingerregler

Høyden er normalfordelt med $\mu = 180$ cm og $\sigma = 6$ cm. Om lag hvor stor andel er høyere enn 192 cm?

- [x] Om lag $2{,}5\,\%$
  Riktig. Om lag $95\,\%$ ligger mellom 168 og 192 cm. De resterende $5\,\%$ fordeler seg likt, så $2{,}5\,\%$ er over 192 cm.
- [ ] Om lag $5\,\%$
  $5\,\%$ ligger utenfor intervallet på begge sider til sammen. Bare halvparten er over 192 cm.
- [ ] Om lag $95\,\%$
  $95\,\%$ ligger mellom 168 og 192 cm. Over 192 cm er bare en liten hale.
- [ ] Om lag $97{,}5\,\%$
  Det er andelen som er lavere enn 192 cm. Andelen over er $100\,\% - 97{,}5\,\% = 2{,}5\,\%$.

### flervalg-7
- regel: tommelfingerregler

$X$ er normalfordelt med $\mu = 100$ og $\sigma = 15$. Mellom hvilke verdier ligger om lag $95\,\%$ av verdiene?

- [x] Mellom 70 og 130
  Riktig. $\mu \pm 2\sigma = 100 \pm 30$.
- [ ] Mellom 85 og 115
  Det er ett standardavvik på hver side. Der ligger om lag $68\,\%$.
- [ ] Mellom 55 og 145
  Det er tre standardavvik på hver side. Der ligger nesten alle, om lag $99{,}7\,\%$.
- [ ] Mellom 100 og 130
  Regelen gjelder intervallet på begge sider av $\mu$. Mellom 100 og 130 ligger bare om lag $47{,}5\,\%$.

### flervalg-8
- regel: standardisering, sannsynlighet

Fødselsvekt er normalfordelt med $\mu = 3500$ g og $\sigma = 500$ g. Tabellen gir $G(1{,}28) \approx 0{,}90$. Hvor går grensen for de $10\,\%$ tyngste?

- [x] Om lag 4140 g
  Riktig. De $10\,\%$ tyngste betyr $P(X \leq k) = 0{,}90$, så $z = 1{,}28$ og $k = 3500 + 1{,}28 \cdot 500 = 4140$.
- [ ] Om lag 2860 g
  Det er grensen for de $10\,\%$ letteste. For de tyngste skal $G(z) = 0{,}90$, som gir positiv $z$.
- [ ] Om lag 3501 g
  Du har lagt $z = 1{,}28$ til $\mu$. Du må gange med $\sigma$ først: $k = \mu + z \cdot \sigma$.
- [ ] 3550 g
  Du har lagt til $10\,\%$ av $\sigma$. Bruk tabellen for å finne $z$, og regn ut $k = \mu + z \cdot \sigma$.

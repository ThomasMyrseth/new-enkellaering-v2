---
tittel: Sammensatte trigonometriske problemer
rekkefølge: 3
---
Mange problemer løses ved å dele en figur i trekanter og bruke den setningen som passer i hver av dem. Regulære mangekanter, firkanter med diagonal og høydemålinger er typiske eksempler.

## Regler
- **Regulær $n$-kant innskrevet i en sirkel med radius $r$**: $$T = n \cdot \frac{1}{2} \cdot r^2 \cdot \sin\left(\frac{360^\circ}{n}\right)$$

  En regulær $n$-kant har $n$ like lange sider og like store vinkler. Er den innskrevet i en sirkel, ligger alle hjørnene på sirkelen. Trekk linjer fra sentrum til hvert hjørne. Da deles $n$-kanten i $n$ like likebeinte trekanter. Hver har to sider lik radien $r$, og vinkelen mellom dem er $\frac{360^\circ}{n}$, fordi en hel runde deles likt. Arealsetningen gir arealet av én trekant, og så ganger du med $n$.

  Eksempel: En regulær sekskant er innskrevet i en sirkel med radius 4. Hver trekant har toppvinkelen $\frac{360^\circ}{6} = 60^\circ$:

  $$T = 6 \cdot \frac{1}{2} \cdot 4^2 \cdot \sin 60^\circ = 48 \cdot \frac{\sqrt{3}}{2} = 24\sqrt{3}$$

  Vanlig feil: å bruke sidekanten $s$ i stedet for radien $r$ i formelen. De to sidene som møtes i sentrum, er radier.
- **Sidekanten i en regulær $n$-kant** (cosinussetningen i en av trekantene): $$s^2 = 2r^2 - 2r^2 \cdot \cos\left(\frac{360^\circ}{n}\right)$$

  Sidekanten $s$ i $n$-kanten er grunnlinjen i en av de likebeinte trekantene. Trekanten har to sider $r$ og vinkelen $\frac{360^\circ}{n}$ mellom dem. Cosinussetningen med $b = c = r$ gir

  $$s^2 = r^2 + r^2 - 2 \cdot r \cdot r \cdot \cos\left(\frac{360^\circ}{n}\right)$$

  Det er formelen. Omkretsen av $n$-kanten er $n \cdot s$.

  Eksempel: Sekskanten med $r = 4$ har vinkelen $60^\circ$ i sentrum, så

  $$s^2 = 2 \cdot 16 - 2 \cdot 16 \cdot \frac{1}{2} = 16 \;\Rightarrow\; s = 4$$

  Sidekanten er lik radien, og omkretsen er $6 \cdot 4 = 24$. Det stemmer med at trekantene i en regulær sekskant er likesidede.

  Vanlig feil: å glemme å ta kvadratroten til slutt, eller å svare med $s$ når oppgaven spør om omkretsen.
- **To mulige vinkler med sinussetningen** ($0 < \sin B < 1$): $$B = v \quad\text{eller}\quad B = 180^\circ - v$$

  Sinus er positiv både i første og andre kvadrant. Vinklene $v$ og $180^\circ - v$ har derfor samme sinus. Når sinussetningen gir $\sin B$, kan $B$ være begge, så lenge vinkelsummen i trekanten blir $180^\circ$. Kravet $0 < \sin B < 1$ sikrer at det finnes to ulike vinkler. Er $\sin B = 1$, er $B = 90^\circ$ eneste mulighet.

  Fremgangsmåte:

  1. Regn ut $\sin B$ med sinussetningen.
  2. Finn den spisse vinkelen $v$ med kalkulatoren.
  3. Den andre kandidaten er $180^\circ - v$.
  4. Sjekk at $A + B < 180^\circ$ for hver kandidat.

  Eksempel: $A = 50^\circ$, $a = 9$ og $b = 6$. Da er $\sin B = \frac{6 \cdot \sin 50^\circ}{9} \approx 0{,}511$, så $v \approx 30{,}7^\circ$. Den andre kandidaten er $149{,}3^\circ$, men $50^\circ + 149{,}3^\circ > 180^\circ$. Her er bare $B \approx 30{,}7^\circ$ mulig.

  Vanlig feil: å alltid ta med begge vinklene uten å sjekke vinkelsummen.

## Nøkkelpunkter
- Tegn figuren og marker det du vet. Del opp i trekanter der du kjenner nok til å bruke en setning.

  Et sammensatt problem er flere enkle problemer satt sammen. En figur viser hvilke trekanter du kan løse, og i hvilken rekkefølge. Hver gang du finner en ny side eller vinkel, kan den gjøre neste trekant løsbar.

  Fremgangsmåte:

  1. Tegn figuren, og skriv alle kjente mål inn i den.
  2. Se etter en trekant der du kjenner tre mål, og der minst ett av dem er en side.
  3. Løs den med riktig setning, og skriv svaret inn i figuren.
  4. Gjenta til du har det oppgaven spør om.

  Eksempel: Fra $P$ ser du toppen av et tårn i $45^\circ$ vinkel, og fra $Q$, 50 m lenger unna, i $30^\circ$. Tegn tårnet og de to siktelinjene, og kall avstanden fra $P$ til tårnet $x$. Den rettvinklede trekanten ved $P$ gir $h = x \cdot \tan 45^\circ = x$. Trekanten ved $Q$ gir $h = (x + 50) \cdot \tan 30^\circ$. Nå har du to likninger med to ukjente.

  Vanlig feil: å begynne å regne uten figur. Da er det lett å bruke en vinkel sammen med feil side.
- En diagonal deler en firkant i to trekanter. Arealet er summen av arealene.

  En firkant har ingen enkel arealformel med sider og vinkler. Men en diagonal deler den i to trekanter, og arealet av firkanten er summen av arealene. Diagonalen er en felles side, så det du finner i den ene trekanten, kan du bruke i den andre.

  Fremgangsmåte:

  1. Tegn diagonalen, og navngi de to trekantene.
  2. Finn en vinkel i hver trekant, gjerne med cosinussetningen når du kjenner tre sider.
  3. Regn ut arealet av hver trekant med arealsetningen.
  4. Legg sammen.

  Eksempel: I firkanten $ABCD$ er $AB = 3$, $BC = 4$ og $\angle B = 90^\circ$, så diagonalen $AC$ er 5. Videre er $AD = CD = 5$, så trekant $ACD$ er likesidet med vinkler på $60^\circ$:

  $$T = \frac{1}{2} \cdot 3 \cdot 4 + \frac{1}{2} \cdot 5 \cdot 5 \cdot \sin 60^\circ = 6 + \frac{25\sqrt{3}}{4} \approx 16{,}8$$

  Vanlig feil: å bruke en vinkel i firkanten som om den lå i én trekant. Diagonalen deler vinklene i $A$ og $C$ i to deler.
- Sinussetningen gir to mulige vinkler når du finner en vinkel motsatt den lengste av de to kjente sidene. Sjekk om vinkelsummen tillater begge.

  Når du kjenner $A$, $a$ og $b$ og skal finne $B$, betyr det noe hvilken side som er lengst. Store vinkler står motsatt lange sider.

  Er $b > a$, står $B$ motsatt den lengste siden, så $B > A$. Da kan både den spisse og den stumpe vinkelen passe, og du må sjekke vinkelsummen.

  Er $b < a$, må $B < A$. Den stumpe kandidaten ville da gitt $A + B > 180^\circ$, så det finnes bare én løsning.

  Eksempel: $A = 40^\circ$, $a = 6$ og $b = 8$. Her er $b > a$. Sinussetningen gir $\sin B = \frac{8 \cdot \sin 40^\circ}{6} \approx 0{,}857$, så $B \approx 59{,}0^\circ$ eller $B \approx 121{,}0^\circ$. Siden $40^\circ + 121{,}0^\circ < 180^\circ$, finnes begge trekantene. Den tredje vinkelen er da $81{,}0^\circ$ eller $19{,}0^\circ$.

  Vanlig feil: å bare ta med vinkelen fra kalkulatoren når $b > a$.
- Bruk eksakte verdier når oppgaven sier «eksakt», ellers kalkulator med minst to desimaler underveis.

  «Eksakt» betyr at svaret skal stå uten avrunding, for eksempel $5\sqrt{3}$ eller $\frac{1}{2}$. Da må du bruke de eksakte verdiene for sinus og cosinus og la rottegn og brøker stå. Uten det kravet kan du bruke kalkulator. Rund av først til slutt, og regn med minst to desimaler underveis. Ellers vokser avrundingsfeilene gjennom flere steg.

  Eksempel: En trekant har sidene 4 og 6 og vinkelen $60^\circ$ mellom dem. Eksakt er

  $$a^2 = 16 + 36 - 2 \cdot 4 \cdot 6 \cdot \frac{1}{2} = 28 \;\Rightarrow\; a = \sqrt{28} = 2\sqrt{7}$$

  Med kalkulator er $a \approx 5{,}29$. Skal du bruke $a$ videre, regner du med $5{,}29$ eller den lagrede verdien, ikke med $5$.

  Vanlig feil: å svare $a \approx 5{,}3$ når oppgaven ber om et eksakt svar.

## Eksamensoppgaver
### eksamen-7: Regulær åttekant i en sirkel
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: regulaer-n-kant-innskrevet-i-en-sirkel-med-radius-r, sidekanten-i-en-regulaer-n-kant

#### a)
En regulær åttekant er innskrevet i en sirkel. Den er satt sammen av åtte like likebeinte trekanter med toppvinkel $45^\circ$ i sentrum. Arealet av åttekanten er $50\sqrt{2}$. Bestem diameteren i sirkelen eksakt.

##### Hint
Hver trekant har to sider lik radien $r$ og vinkelen $45^\circ$ mellom dem.

##### Løsning
$$8 \cdot \frac{1}{2} \cdot r^2 \cdot \sin 45^\circ = 4r^2 \cdot \frac{\sqrt{2}}{2} = 2\sqrt{2}\,r^2 = 50\sqrt{2}$$
$$r^2 = 25 \quad\Rightarrow\quad r = 5$$
Diameteren er $10$.

##### Svar
tall: 10

#### b)
Bestem omkretsen av åttekanten eksakt.

##### Hint
Bruk cosinussetningen i én av trekantene for å finne sidekanten.

##### Løsning
$$s^2 = 5^2 + 5^2 - 2 \cdot 5 \cdot 5 \cdot \cos 45^\circ = 50 - 25\sqrt{2}$$
$$s = \sqrt{50 - 25\sqrt{2}} = 5\sqrt{2 - \sqrt{2}}$$
Omkretsen er $8s = 40\sqrt{2 - \sqrt{2}} \approx 30{,}6$.

##### Svar
uttrykk: 40sqrt(2 - sqrt(2))

### eksamen-8: Areal av en firkant med diagonal
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 6a
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
I firkanten $ABCD$ er $AB = 7$, $BC = 9$, $CD = 6$ og $DA = 5$. Diagonalen $AC$ er 10. Bestem arealet av firkanten, og gjør rede for hvilke trigonometriske setninger du bruker.

##### Hint
Diagonalen deler firkanten i trekantene $ABC$ og $ACD$. Finn en vinkel i hver med cosinussetningen, og bruk så arealsetningen.

##### Løsning
Trekant $ABC$, cosinussetningen for vinkel $B$:
$$\cos B = \frac{7^2 + 9^2 - 10^2}{2 \cdot 7 \cdot 9} = \frac{30}{126} \quad\Rightarrow\quad B \approx 76{,}2^\circ$$
$$T_{ABC} = \frac{1}{2} \cdot 7 \cdot 9 \cdot \sin B \approx 30{,}59$$
Trekant $ACD$, cosinussetningen for vinkel $D$:
$$\cos D = \frac{5^2 + 6^2 - 10^2}{2 \cdot 5 \cdot 6} = -0{,}65 \quad\Rightarrow\quad D \approx 130{,}5^\circ$$
$$T_{ACD} = \frac{1}{2} \cdot 5 \cdot 6 \cdot \sin D \approx 11{,}40$$
Arealet av firkanten er omtrent $30{,}59 + 11{,}40 \approx 42{,}0$.

##### Svar
tall: 42,0 ± 0,1

## Øvingsoppgaver
### oving-4: To mulige trekanter
- nivå: vanskelig
- regel: to-mulige-vinkler-med-sinussetningen

#### a)
I trekant $ABC$ er $a = 7$, $b = 10$ og $\angle A = 35^\circ$. Finn de mulige verdiene for $\angle B$.

##### Hint
Bruk sinussetningen for $\sin B$. Både $v$ og $180^\circ - v$ har samme sinusverdi.

##### Løsning
$$\sin B = \frac{10 \cdot \sin 35^\circ}{7} \approx 0{,}819$$
$$B \approx 55{,}0^\circ \quad\text{eller}\quad B \approx 180^\circ - 55{,}0^\circ = 125{,}0^\circ$$
Begge gir en vinkelsum under $180^\circ$ ($35^\circ + 125^\circ = 160^\circ$), så det finnes to trekanter.

##### Svar
[B (spiss)] tall: 55,0 ± 0,1
[B (stump)] tall: 125,0 ± 0,1

### oving-5: Høyden av et tårn
- nivå: vanskelig

#### a)
Fra punktet $P$ på bakken ser du toppen av et tårn i $45^\circ$ vinkel over bakken. Du går 50 m rett bort fra tårnet til punktet $Q$, og da er vinkelen $30^\circ$. Finn høyden $h$ av tårnet.

##### Hint
La $x$ være avstanden fra $P$ til foten av tårnet. Da er $h = x \cdot \tan 45^\circ$ og $h = (x + 50) \cdot \tan 30^\circ$.

##### Løsning
$\tan 45^\circ = 1$ gir $h = x$. Med $\tan 30^\circ = \frac{1}{\sqrt{3}}$:
$$x = \frac{x + 50}{\sqrt{3}} \quad\Rightarrow\quad x(\sqrt{3} - 1) = 50 \quad\Rightarrow\quad x = \frac{50}{\sqrt{3} - 1} = 25(\sqrt{3} + 1)$$
Tårnet er $h = 25(\sqrt{3} + 1) \approx 68{,}3$ m høyt.

##### Svar
tall: 68,3 ± 0,1

## Flervalg
### flervalg-1
- regel: regulaer-n-kant-innskrevet-i-en-sirkel-med-radius-r

En regulær tolvkant er innskrevet i en sirkel med radius 2. Hva er arealet av tolvkanten?

- [x] $12$
  Riktig. Vinkelen i sentrum er $\frac{360^\circ}{12} = 30^\circ$, så $T = 12 \cdot \frac{1}{2} \cdot 2^2 \cdot \sin 30^\circ = 24 \cdot \frac{1}{2} = 12$.
- [ ] $1$
  Det er arealet av én av de tolv trekantene. Gang med $n = 12$ til slutt.
- [ ] $12\sqrt{3}$
  Du har brukt $\cos 30^\circ = \frac{\sqrt{3}}{2}$. Arealsetningen bruker sinus, og $\sin 30^\circ = \frac{1}{2}$.
- [ ] $24$
  Du har glemt faktoren $\frac{1}{2}$ i arealsetningen. Hver trekant har arealet $\frac{1}{2} \cdot 2 \cdot 2 \cdot \sin 30^\circ = 1$.

### flervalg-2
- regel: regulaer-n-kant-innskrevet-i-en-sirkel-med-radius-r

En regulær åttekant er innskrevet i en sirkel med diameter 6. Hva er arealet av åttekanten?

- [x] $18\sqrt{2}$
  Riktig. Radien er 3, og vinkelen i sentrum er $45^\circ$: $T = 8 \cdot \frac{1}{2} \cdot 3^2 \cdot \sin 45^\circ = 36 \cdot \frac{\sqrt{2}}{2} = 18\sqrt{2}$.
- [ ] $72\sqrt{2}$
  Du har brukt diameteren 6 som radius. Sidene som møtes i sentrum, er radier, og $r = 3$.
- [ ] $36\sqrt{2}$
  Du har glemt faktoren $\frac{1}{2}$ i arealsetningen. $8 \cdot \frac{1}{2} \cdot 9 \cdot \frac{\sqrt{2}}{2} = 18\sqrt{2}$.
- [ ] $\frac{9\sqrt{2}}{4}$
  Det er arealet av én trekant. Åttekanten består av 8 slike, så gang med 8.

### flervalg-3
- regel: sidekanten-i-en-regulaer-n-kant

Et kvadrat er innskrevet i en sirkel med radius 5. Hva er omkretsen av kvadratet?

- [x] $20\sqrt{2}$
  Riktig. Vinkelen i sentrum er $90^\circ$, så $s^2 = 2 \cdot 25 - 2 \cdot 25 \cdot \cos 90^\circ = 50$ og $s = 5\sqrt{2}$. Omkretsen er $4s = 20\sqrt{2}$.
- [ ] $5\sqrt{2}$
  Det er sidekanten $s$. Omkretsen er $4 \cdot s = 20\sqrt{2}$.
- [ ] $200$
  Du har glemt å ta kvadratroten. $s^2 = 50$ gir $s = \sqrt{50} = 5\sqrt{2}$, og omkretsen er $4 \cdot 5\sqrt{2}$.
- [ ] $20$
  Du har brukt radien som sidekant. Sidekanten er grunnlinjen i trekanten med to sider $r$: $s = 5\sqrt{2}$.

### flervalg-4
- regel: sidekanten-i-en-regulaer-n-kant

En likesidet trekant er innskrevet i en sirkel med radius 2. Hvor lang er sidekanten?

- [x] $s = 2\sqrt{3}$
  Riktig. Vinkelen i sentrum er $\frac{360^\circ}{3} = 120^\circ$, så $s^2 = 8 - 8 \cdot \cos 120^\circ = 8 + 4 = 12$ og $s = \sqrt{12} = 2\sqrt{3}$.
- [ ] $s = 2$
  Du har brukt $\cos 120^\circ = \frac{1}{2}$. Cosinus er negativ for stumpe vinkler: $\cos 120^\circ = -\frac{1}{2}$, så leddet blir $+4$.
- [ ] $s = 12$
  $12$ er $s^2$. Ta kvadratroten til slutt: $s = \sqrt{12} = 2\sqrt{3}$.
- [ ] $s = 2\sqrt{2}$
  Du har droppet leddet $-2r^2 \cos 120^\circ$, som om vinkelen var $90^\circ$. Med $120^\circ$ blir $s^2 = 8 + 4 = 12$.

### flervalg-5
- regel: to-mulige-vinkler-med-sinussetningen

I trekant $ABC$ er $\angle A = 30^\circ$, $a = 6$ og $b = 8$. Hva er de mulige verdiene for $\angle B$?

- [x] $B \approx 41{,}8^\circ$ eller $B \approx 138{,}2^\circ$
  Riktig. $\sin B = \frac{8 \cdot \sin 30^\circ}{6} = \frac{2}{3}$ gir $v \approx 41{,}8^\circ$. Den andre kandidaten er $180^\circ - 41{,}8^\circ = 138{,}2^\circ$, og $30^\circ + 138{,}2^\circ < 180^\circ$, så begge er mulige.
- [ ] Bare $B \approx 41{,}8^\circ$
  Kalkulatoren gir bare den spisse vinkelen. $180^\circ - 41{,}8^\circ = 138{,}2^\circ$ har samme sinus, og vinkelsummen $30^\circ + 138{,}2^\circ$ er under $180^\circ$.
- [ ] $B \approx 41{,}8^\circ$ eller $B \approx 48{,}2^\circ$
  Du har regnet $90^\circ - v$. Vinkelen med samme sinus er $180^\circ - v = 138{,}2^\circ$.
- [ ] Bare $B \approx 22{,}0^\circ$
  Du har snudd brøken: $\sin B = \frac{6 \cdot \sin 30^\circ}{8}$. Sinussetningen gir $\sin B = \frac{b \cdot \sin A}{a} = \frac{8 \cdot \sin 30^\circ}{6}$.

### flervalg-6
- regel: to-mulige-vinkler-med-sinussetningen

I trekant $ABC$ er $\angle A = 70^\circ$, $a = 10$ og $b = 7$. Hva er de mulige verdiene for $\angle B$?

- [x] Bare $B \approx 41{,}1^\circ$
  Riktig. $\sin B = \frac{7 \cdot \sin 70^\circ}{10} \approx 0{,}658$ gir $v \approx 41{,}1^\circ$. Den andre kandidaten, $138{,}9^\circ$, gir $70^\circ + 138{,}9^\circ > 180^\circ$, så den er umulig.
- [ ] $B \approx 41{,}1^\circ$ eller $B \approx 138{,}9^\circ$
  Du har ikke sjekket vinkelsummen. $70^\circ + 138{,}9^\circ > 180^\circ$, så bare den spisse vinkelen passer. Det stemmer med at $b < a$ gir $B < A$.
- [ ] Det finnes ingen slik trekant.
  Du har snudd brøken: $\frac{10 \cdot \sin 70^\circ}{7} \approx 1{,}34 > 1$. Sinussetningen gir $\sin B = \frac{b \cdot \sin A}{a} \approx 0{,}658$.
- [ ] Bare $B \approx 48{,}9^\circ$
  Du har brukt $\cos^{-1}$ i stedet for $\sin^{-1}$. Det er $\sin B$ som er $0{,}658$, så $B = \sin^{-1}(0{,}658) \approx 41{,}1^\circ$.

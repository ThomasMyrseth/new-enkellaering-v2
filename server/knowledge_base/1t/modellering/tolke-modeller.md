---
tittel: Tolke og vurdere modeller
rekkefølge: 3
---
En modell er bare nyttig når svarene tolkes i situasjonen. Her øver vi på å gi praktiske tolkninger av funksjonsverdier, stigningstall og momentan vekstfart, og på å vurdere gyldighetsområdet.

## Regler
- **Gjennomsnittlig vekstfart** (enhet for $y$ per enhet for $x$): $$\frac{f(b) - f(a)}{b - a}$$

  Gjennomsnittlig vekstfart er hvor mye $f$ i gjennomsnitt endrer seg per enhet $x$, fra $x = a$ til $x = b$. Telleren er endringen i $f$, og nevneren er endringen i $x$. Grafisk er det stigningstallet til linjen gjennom punktene $(a, f(a))$ og $(b, f(b))$. Enheten er enheten til $y$ per enhet for $x$, for eksempel kr per bolle eller brukere per måned.

  Bruk den når oppgaven spør om gjennomsnittlig endring over et intervall, eller om stigningstallet til linjen gjennom to punkter på grafen.

  Eksempel: Temperaturen $T(t)$ måles i grader, $t$ timer etter kl. 06. Med $T(2) = 14$ og $T(6) = 22$ er

  $$\frac{T(6) - T(2)}{6 - 2} = \frac{22 - 14}{4} = 2$$

  Fra kl. 08 til kl. 12 steg temperaturen i gjennomsnitt med 2 grader per time.

  Vanlig feil: å oppgi bare endringen $22 - 14 = 8$. Det er den samlede endringen, ikke endringen per time.
- **Momentan vekstfart**: $$f'(a) \approx \text{endring i } f \text{ når } x \text{ øker med 1 fra } a$$

  Den momentane vekstfarten $f'(a)$ er stigningstallet til tangenten i punktet $(a, f(a))$. Den sier hvor fort $f$ endrer seg akkurat i $x = a$. I praksis tolker vi den som omtrent hvor mye $f$ endrer seg når $x$ øker med 1 fra $a$. Det er bare en tilnærming, fordi vekstfarten selv endrer seg underveis.

  Bruk den når oppgaven spør om vekstfarten i ett bestemt punkt, eller ber om en tolkning av $f'(a)$.

  Eksempel: $O(x) = -0{,}08x^2 + 40x - 1800$ gir $O'(x) = -0{,}16x + 40$, så

  $$O'(200) = -32 + 40 = 8$$

  Når kantinen selger 200 boller, øker overskuddet med omtrent 8 kr for hver ekstra bolle. Kontroll: $O(201) - O(200) = 3007{,}92 - 3000 = 7{,}92$, som er nær 8.

  Vanlig feil: å tolke $f'(a)$ som verdien av $f$. $O'(200) = 8$ betyr ikke at overskuddet er 8 kr.
- **Gyldighetsområde**: $$D_f = \text{de } x\text{-verdiene der modellen gir mening}$$

  Gyldighetsområdet er de $x$-verdiene der modellen beskriver virkeligheten på en rimelig måte. Matematisk kan du sette inn nesten hvilket tall som helst, men svaret gir ikke alltid mening. To ting avgjør gyldighetsområdet: fysiske grenser og dataene modellen bygger på.

  Bruk det når du skal tegne grafen til en modell, lete etter optimum eller vurdere om en spådom er til å stole på.

  Eksempel: Kari har 60 m gjerde og lager to innhegninger med $L = \frac{60 - 3b}{2}$. Kravene $b > 0$ og $L > 0$ gir

  $$D_A = \langle 0, 20 \rangle$$

  Utenfor dette intervallet er en av lengdene null eller negativ.

  Vanlig feil: å skrive $D_f = \mathbb{R}$ for en modell bare fordi uttrykket er definert for alle $x$.

## Nøkkelpunkter
- En tolkning svarer på «hva betyr tallet i virkeligheten?». Bruk ord fra oppgaven og riktige enheter.

  En tolkning oversetter et tall fra matematikken til situasjonen. Den sier hva tallet betyr for den som er i situasjonen. Bruk ordene oppgaven bruker, og ta med enheter. Si også hvilken verdi av $x$ tallet gjelder for.

  Fremgangsmåte: Si hva $x$ er, hva $f(x)$ er, og hva tallet du fant betyr. Svar med en hel setning.

  Eksempel: $N(t) = 500 \cdot 1{,}04^t$ er antall elever ved en skole $t$ år etter 2020. En svak tolkning er «$a = 500$ og $b = 1{,}04$». En god tolkning er «I 2020 var det 500 elever ved skolen, og elevtallet øker med 4 % per år».

  Vanlig feil: å gjenta regningen med ord. «Stigningstallet er 16» er ikke en tolkning. «Overskuddet øker i gjennomsnitt med 16 kr per ekstra bolle» er det.
- Negativ momentan vekstfart betyr at størrelsen avtar akkurat der, selv om den kan være stor.

  Fortegnet til $f'(a)$ sier om størrelsen øker eller avtar akkurat i $x = a$. Verdien $f(a)$ sier hvor stor størrelsen er. De to er uavhengige. En størrelse kan være stor og samtidig synke, eller liten og samtidig vokse.

  Bruk dette når du tolker $f'(a)$. Skill mellom «hvor mye» og «hvor fort det endrer seg».

  Eksempel: For bollemodellen er

  $$O(280) = -0{,}08 \cdot 78\,400 + 11\,200 - 1800 = 3128$$

  Samtidig er $O'(280) = -4{,}8$. Overskuddet er altså stort, over 3000 kr, men det minker med omtrent 4,80 kr for hver ekstra bolle. Kantinen har passert toppunktet.

  Vanlig feil: å si at negativ vekstfart betyr negativt overskudd eller tap.
- Gyldighetsområdet styres av fysiske grenser (lengder over 0, begrenset materiale) og av dataene modellen bygger på.

  Fysiske grenser er krav som følger av situasjonen: lengder og antall må være positive, og du kan ikke bruke mer materiale enn du har. Dataene setter en annen grense. Modellen er tilpasset et bestemt område av $x$-verdier, og utenfor det vet du ikke om den stemmer.

  Fremgangsmåte:

  1. Finn de fysiske kravene, og løs dem for $x$.
  2. Se hvilke $x$-verdier dataene dekker.
  3. Vurder hvor langt utenfor dataene modellen er rimelig.

  Eksempel: Bollemodellen $O(x)$ bygger på salg fra 100 til 300 boller. Det er rimelig å bruke den mellom omtrent 100 og 300 boller. For $x = 0$ gir den $O(0) = -1800$, altså et tap på 1800 kr uten salg. Det kan stemme hvis kantinen har faste kostnader, men det er ikke testet mot data.

  Vanlig feil: å bare se på de fysiske grensene og glemme dataene.
- Les teksten nøye: hvilke tall er data, og hvilke er antakelser? Vurder om antakelsene er rimelige.

  I en modelloppgave er noen tall målt, for eksempel tallene i en tabell. Andre tall er antakelser, for eksempel at veksten «fortsetter med 8 % per år». En modell er aldri bedre enn antakelsene den bygger på. Eksamen ber ofte om en vurdering av om de er rimelige.

  Fremgangsmåte:

  1. Skill mellom opplysninger som er data, og opplysninger som er antakelser.
  2. Spør om antakelsen kan holde over lang tid, for store verdier og i virkeligheten.
  3. Skriv en kort vurdering med begrunnelse.

  Eksempel: «Antall digitale abonnenter økte med 8 % per år fra 2018 til 2025.» Bruker du modellen for 2040, antar du at veksten fortsetter i 15 år til. Det er lite trolig, fordi antall mulige kunder er begrenset.

  Vanlig feil: å bare skrive «modellen er usikker». Si hva som er usikkert, og hvorfor.

## Eksamensoppgaver
### eksamen-5: Overskudd fra bollesalg
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 2
- oppgave: 1
- poeng: 8
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING
- regel: gjennomsnittlig-vekstfart, momentan-vekstfart

#### a)
Tabellen viser hvor mange boller en skolekantine solgte noen uker, og overskuddet salget ga.

| Solgte boller | 100 | 150 | 200 | 250 | 300 |
|---|---|---|---|---|---|
| Overskudd (kr) | 1420 | 2380 | 3010 | 3190 | 2990 |

Vis at $O(x) = -0{,}08x^2 + 40x - 1800$ er en god modell for overskuddet når kantinen selger $x$ boller i uken.

##### Hint
Regn ut $O(x)$ for tallene i tabellen, eller bruk andregradsregresjon.

##### Løsning
$$O(100) = 1400, \quad O(150) = 2400, \quad O(200) = 3000, \quad O(250) = 3200, \quad O(300) = 3000$$
Avvikene fra tabellen er under 30 kr, så modellen passer godt.

##### Svar
tekst

#### b)
Hvor mange boller må kantinen selge for at overskuddet skal bli størst mulig, og hvor stort blir det?

##### Hint
Finn toppunktet, for eksempel med $O'(x) = 0$.

##### Løsning
$$O'(x) = -0{,}16x + 40 = 0 \quad\Rightarrow\quad x = 250$$
$O(250) = 3200$. Kantinen bør selge 250 boller, og overskuddet blir 3200 kr.

##### Svar
[antall boller] tall: 250
[overskudd] tall: 3200

#### c)
Bestem stigningstallet til linjen gjennom $(100, O(100))$ og $(200, O(200))$. Gi en praktisk tolkning.

##### Hint
Bruk verdiene fra a).

##### Løsning
$$\frac{3000 - 1400}{200 - 100} = 16$$
Når salget øker fra 100 til 200 boller, øker overskuddet i gjennomsnitt med 16 kr per ekstra bolle.

##### Svar
tall: 16

#### d)
Bestem den momentane vekstfarten når $x = 280$. Gi en praktisk tolkning.

##### Hint
Regn ut $O'(280)$.

##### Løsning
$$O'(280) = -0{,}16 \cdot 280 + 40 = -4{,}8$$
Når kantinen selger 280 boller, minker overskuddet med omtrent 4,80 kr for hver ekstra bolle de selger.

##### Svar
tall: -4,8

## Øvingsoppgaver
### oving-4: Gyldighetsområde og største areal
- nivå: vanskelig
- regel: gyldighetsomrade

#### a)
Kari har 60 m gjerde og vil lage to like store rektangulære innhegninger ved siden av hverandre, med felles skillevegg. Gjerdet består av to lengder $L$ og tre bredder $b$. Sett opp en modell $A(b)$ for det samlede arealet, og bestem gyldighetsområdet.

##### Hint
$2L + 3b = 60$. Løs for $L$ og sett inn i $A = L \cdot b$. Både $L$ og $b$ må være positive.

##### Løsning
$$L = \frac{60 - 3b}{2}, \qquad A(b) = b \cdot \frac{60 - 3b}{2} = 30b - 1{,}5b^2$$
$b > 0$ og $L > 0$ gir $0 < b < 20$.

##### Svar
uttrykk: 30b - 1,5b^2

#### b)
Hvilken bredde gir størst samlet areal, og hvor stort er det?

##### Hint
Finn toppunktet til $A(b)$.

##### Løsning
$$A'(b) = 30 - 3b = 0 \quad\Rightarrow\quad b = 10$$
$A(10) = 300 - 150 = 150$. Bredden 10 m og lengden $L = 15$ m gir størst areal, 150 m².

##### Svar
[bredde] tall: 10
[areal] tall: 150

## Flervalg
### flervalg-1
- regel: gjennomsnittlig-vekstfart

Mengden vann i en tank er $V(t)$ liter etter $t$ minutter. $V(2) = 50$ og $V(6) = 130$. Hva er den gjennomsnittlige vekstfarten fra $t = 2$ til $t = 6$?

- [x] 20 liter per minutt
  Riktig. $\frac{V(6) - V(2)}{6 - 2} = \frac{130 - 50}{4} = 20$.
- [ ] 80 liter per minutt
  80 liter er den samlede endringen. Del på antall minutter, $6 - 2 = 4$.
- [ ] Omtrent 21,7 liter per minutt
  Du har regnet $\frac{130}{6}$. Gjennomsnittlig vekstfart bruker endringen i $V$ delt på endringen i $t$.
- [ ] $-20$ liter per minutt
  Du har byttet rekkefølgen i telleren, men ikke i nevneren: $\frac{50 - 130}{6 - 2}$. Start med samme punkt oppe og nede.

### flervalg-2
- regel: gjennomsnittlig-vekstfart

$K(x)$ er kostnaden i kroner ved å produsere $x$ enheter. Stigningstallet til linjen gjennom $(10, K(10))$ og $(20, K(20))$ er 35. Hva er en riktig tolkning?

- [x] Når produksjonen øker fra 10 til 20 enheter, øker kostnaden i gjennomsnitt med 35 kr per ekstra enhet.
  Riktig. Stigningstallet er $\frac{K(20) - K(10)}{20 - 10}$, med enheten kr per enhet.
- [ ] Kostnaden er 35 kr når produksjonen er mellom 10 og 20 enheter.
  35 er en endring per enhet, ikke en verdi av $K$.
- [ ] Kostnaden øker med 35 kr i alt fra 10 til 20 enheter.
  Den samlede økningen er $35 \cdot 10 = 350$ kr. 35 er økningen per enhet.
- [ ] Kostnaden øker med 35 % per ekstra enhet.
  Stigningstallet har enheten kr per enhet, ikke prosent.

### flervalg-3
- regel: momentan-vekstfart

Overskuddet ved salg av $x$ enheter er $O(x) = -0{,}1x^2 + 50x - 3000$ kroner. Hva er $O'(200)$, og hva betyr tallet?

- [x] $O'(200) = 10$. Ved 200 enheter øker overskuddet med omtrent 10 kr per ekstra enhet.
  Riktig. $O'(x) = -0{,}2x + 50$, så $O'(200) = -40 + 50 = 10$.
- [ ] $O'(200) = 10$. Overskuddet er 10 kr ved 200 enheter.
  $O'(200)$ er vekstfarten, ikke verdien. Overskuddet er $O(200) = 3000$ kr.
- [ ] $O'(200) = 30$. Ved 200 enheter øker overskuddet med omtrent 30 kr per ekstra enhet.
  Du har derivert $-0{,}1x^2$ til $-0{,}1x$. Riktig er $-0{,}2x$, så $O'(200) = 10$.
- [ ] $O'(200) = 3000$. Overskuddet øker med 3000 kr per ekstra enhet.
  3000 er $O(200)$, altså selve overskuddet. Den momentane vekstfarten er $O'(200) = 10$.

### flervalg-4
- regel: momentan-vekstfart

For samme modell, $O(x) = -0{,}1x^2 + 50x - 3000$, er $O(300) = 3000$ og $O'(300) = -10$. Hva forteller $O'(300) = -10$?

- [x] Ved 300 enheter minker overskuddet med omtrent 10 kr per ekstra enhet.
  Riktig. $O'(300) = -60 + 50 = -10$. Overskuddet er stort, men det avtar akkurat der.
- [ ] Ved 300 enheter går salget med tap.
  Negativ vekstfart betyr ikke negativt overskudd. $O(300) = 3000$ kr, altså et overskudd.
- [ ] Ved 300 enheter øker overskuddet med omtrent 10 kr per ekstra enhet.
  Fortegnet er negativt, så overskuddet minker.
- [ ] Overskuddet ved 300 enheter er 10 kr lavere enn det største overskuddet.
  Det største overskuddet er $O(250) = 3250$ kr, så forskjellen er 250 kr. $O'(300)$ er en endring per enhet akkurat i $x = 300$.

### flervalg-5
- regel: gyldighetsomrade

Ole har 90 m gjerde og lager to like innhegninger ved siden av hverandre. Gjerdet består av to lengder $L$ og tre bredder $b$, så $L = \frac{90 - 3b}{2}$. Hva er gyldighetsområdet for $b$?

- [x] $\langle 0, 30 \rangle$
  Riktig. $b > 0$, og $L > 0$ gir $90 - 3b > 0$, altså $b < 30$.
- [ ] $\mathbb{R}$
  Uttrykket er definert for alle $b$, men lengdene må være positive. For $b = 40$ blir $L = -15$ m.
- [ ] $\langle 0, 90 \rangle$
  Du har bare brukt at gjerdet er 90 m. Tre bredder bruker $3b$ meter, så $3b < 90$.
- [ ] $\langle 0, 45 \rangle$
  Du har delt 90 på 2 i stedet for 3. Kravet $L > 0$ gir $3b < 90$, altså $b < 30$.

### flervalg-6
- regel: gyldighetsomrade

En modell for overskuddet til en kantine bygger på salg fra 100 til 300 boller per uke. Hvilken bruk av modellen er mest til å stole på?

- [x] Å regne ut overskuddet ved 220 boller.
  Riktig. 220 ligger innenfor dataene modellen er tilpasset.
- [ ] Å regne ut overskuddet ved 1000 boller.
  1000 ligger langt utenfor dataene. Modellen er ikke testet der, og en parabel kan gi urimelige svar langt ute.
- [ ] Å regne ut overskuddet ved 0 boller, siden $O(0)$ alltid er riktig.
  $x = 0$ ligger utenfor dataene. $O(0)$ kan være rimelig, men det er ikke testet mot målinger.
- [ ] Alle tre er like sikre, fordi modellen passer godt til dataene.
  God tilpasning til dataene sier bare noe om området dataene dekker. Utenfor det vet vi ikke om modellen stemmer.

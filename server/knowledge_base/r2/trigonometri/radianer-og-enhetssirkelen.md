---
tittel: Radianer og enhetssirkelen
rekkefølge: 1
---
En vinkel i radianer er buelengden delt på radien. På enhetssirkelen er punktet for vinkelen $v$ lik $(\cos v, \sin v)$, og det gir definisjonene og de viktigste identitetene.

## Regler
- **Radianer** (bue $b$, radius $r$): $$v = \frac{b}{r} \qquad 180^{\circ} = \pi$$

  En vinkel i radianer forteller hvor mange radier lang buen er. Legg en bue med lengde $b$ langs en sirkel med radius $r$. Da er vinkelen $v = \frac{b}{r}$. Målet har ingen enhet, fordi vi deler en lengde på en lengde.

  En hel sirkel har buelengde $2\pi r$, så en hel runde er $\frac{2\pi r}{r} = 2\pi$ radianer. En hel runde er også $360^{\circ}$. Derfor er $360^{\circ} = 2\pi$, altså $180^{\circ} = \pi$.

  Bruk formelen begge veier. Kjenner du vinkelen i radianer, gir $b = v \cdot r$ buelengden.

  Eksempel: En sirkel har radius $4$, og sentralvinkelen er $\frac{\pi}{3}$. Buelengden er

  $$b = v \cdot r = \frac{\pi}{3} \cdot 4 = \frac{4\pi}{3} \approx 4{,}19$$

  Vanlig feil: å sette inn vinkelen i grader i $b = v \cdot r$. Formelen gjelder bare når $v$ er i radianer. Med $60$ i stedet for $\frac{\pi}{3}$ får du $b = 240$, som er altfor stort.
- **Enhetssirkelen**: $$P = (\cos v, \sin v) \qquad \tan v = \frac{\sin v}{\cos v}$$

  Enhetssirkelen har sentrum i origo og radius $1$. Start i punktet $(1, 0)$ og gå vinkelen $v$ mot klokka. Punktet $P$ du ender i, har førstekoordinat $\cos v$ og andrekoordinat $\sin v$. Dette er definisjonen av cosinus og sinus for alle vinkler, også stumpe og negative vinkler. En negativ vinkel går med klokka.

  $\tan v$ er andrekoordinaten delt på førstekoordinaten. Det er stigningstallet til linjen fra origo gjennom $P$. Når $\cos v = 0$, er linjen loddrett, og $\tan v$ er ikke definert.

  Vinklene $v$ og $v + 2\pi$ gir samme punkt, fordi du bare går én runde ekstra. Derfor gjentar sinus og cosinus seg med periode $2\pi$.

  Eksempel: For $v = \frac{2\pi}{3}$ ligger $P$ i 2. kvadrant, og $P = \left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$. Da er

  $$\tan\frac{2\pi}{3} = \frac{\frac{\sqrt{3}}{2}}{-\frac{1}{2}} = -\sqrt{3}$$

  Vanlig feil: å bytte om koordinatene. Husk rekkefølgen: $\cos v$ først, som $x$-koordinat, og $\sin v$ etterpå, som $y$-koordinat.
- **Den trigonometriske identiteten**: $$\sin^2 v + \cos^2 v = 1$$

  Punktet $P = (\cos v, \sin v)$ ligger på enhetssirkelen, som har likningen $x^2 + y^2 = 1$. Setter vi inn koordinatene til $P$, får vi identiteten. Du kan også se den som Pytagoras: trekanten med hjørner i origo, $(\cos v, 0)$ og $P$ har kateter $|\cos v|$ og $|\sin v|$ og hypotenus $1$.

  Identiteten gjelder for alle $v$. Skrivemåten $\sin^2 v$ betyr $(\sin v)^2$. Den gir også $\sin^2 v = 1 - \cos^2 v$ og $\cos^2 v = 1 - \sin^2 v$.

  Bruk den når du kjenner én av verdiene og skal finne den andre, og når du skal forenkle uttrykk.

  Eksempel: Forenkle $\frac{1 - \cos^2 v}{\sin v}$ når $\sin v \neq 0$:

  $$\frac{1 - \cos^2 v}{\sin v} = \frac{\sin^2 v}{\sin v} = \sin v$$

  Vanlig feil: å lese $\sin^2 v$ som $\sin(v^2)$. Det er kvadratet av sinusverdien, ikke sinus til kvadratet av vinkelen.
- **Eksakte verdier**: $$\sin\frac{\pi}{6} = \frac{1}{2} \qquad \sin\frac{\pi}{4} = \frac{\sqrt{2}}{2} \qquad \sin\frac{\pi}{3} = \frac{\sqrt{3}}{2}$$

  Disse verdiene kommer fra to trekanter. Del en likesidet trekant med side $2$ i to. Da får du en rettvinklet trekant med vinkler $\frac{\pi}{6}$ og $\frac{\pi}{3}$ og sider $1$, $\sqrt{3}$ og $2$. Det gir $\sin\frac{\pi}{6} = \frac{1}{2}$ og $\sin\frac{\pi}{3} = \frac{\sqrt{3}}{2}$. En likebeint rettvinklet trekant med kateter $1$ har hypotenus $\sqrt{2}$, så $\sin\frac{\pi}{4} = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$.

  Cosinusverdiene får du ved å bytte om, fordi $\cos v = \sin\left(\frac{\pi}{2} - v\right)$. Altså er $\cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}$, $\cos\frac{\pi}{4} = \frac{\sqrt{2}}{2}$ og $\cos\frac{\pi}{3} = \frac{1}{2}$.

  Du trenger verdiene på del 1, der du ikke har hjelpemidler. Med symmetri i enhetssirkelen finner du verdiene i de andre kvadrantene.

  Eksempel: $\frac{5\pi}{4} = \pi + \frac{\pi}{4}$ ligger i 3. kvadrant, der begge koordinatene er negative. Derfor er

  $$\sin\frac{5\pi}{4} = -\frac{\sqrt{2}}{2} \qquad \cos\frac{5\pi}{4} = -\frac{\sqrt{2}}{2}$$

  Vanlig feil: å bytte om $\frac{1}{2}$ og $\frac{\sqrt{3}}{2}$. Sjekk med størrelsen: $\frac{\pi}{6}$ er en liten vinkel, så punktet ligger lavt, og sinus er den minste verdien, $\frac{1}{2}$.

## Nøkkelpunkter
- Fra grader til radianer: gang med $\frac{\pi}{180}$. Fra radianer til grader: gang med $\frac{180}{\pi}$.

  Begge faktorene kommer fra $180^{\circ} = \pi$. Del begge sider på $180$, så får du $1^{\circ} = \frac{\pi}{180}$. Del begge sider på $\pi$, så får du $1 \text{ radian} = \frac{180^{\circ}}{\pi} \approx 57{,}3^{\circ}$.

  Slik gjør du det: Gang gradtallet med $\frac{\pi}{180}$ og forkort brøken. Gang radiantallet med $\frac{180}{\pi}$. Da forsvinner $\pi$ ofte.

  Eksempel:

  $$240^{\circ} = 240 \cdot \frac{\pi}{180} = \frac{4\pi}{3} \qquad \frac{5\pi}{12} = \frac{5\pi}{12} \cdot \frac{180^{\circ}}{\pi} = 75^{\circ}$$

  Sjekk: $\frac{4\pi}{3}$ er litt mer enn $\pi$, og $240^{\circ}$ er litt mer enn $180^{\circ}$. Det stemmer.

  Vanlig feil: å gange med feil brøk. Tenk på hva som skal bort. Skal gradene bort, må $180$ stå i nevneren. Skal $\pi$ bort, må $\pi$ stå i nevneren.
- Fortegnet til $\sin v$ og $\cos v$ avhenger av kvadranten. I 4. kvadrant er $\cos v > 0$ og $\sin v < 0$.

  Fortegnet følger av koordinatene til $P = (\cos v, \sin v)$. Til høyre for $y$-aksen er $x > 0$, så der er $\cos v > 0$. Over $x$-aksen er $y > 0$, så der er $\sin v > 0$.

  I 1. kvadrant er begge positive. I 2. kvadrant er $\sin v > 0$ og $\cos v < 0$. I 3. kvadrant er begge negative. I 4. kvadrant er $\cos v > 0$ og $\sin v < 0$. Tangens er positiv når de to har likt fortegn, altså i 1. og 3. kvadrant.

  Eksempel: $v = \frac{5\pi}{3}$ ligger mellom $\frac{3\pi}{2}$ og $2\pi$, altså i 4. kvadrant. Vinkelen mangler $\frac{\pi}{3}$ på en hel runde, så

  $$\cos\frac{5\pi}{3} = \frac{1}{2} \qquad \sin\frac{5\pi}{3} = -\frac{\sqrt{3}}{2}$$

  Vanlig feil: å glemme fortegnet når du tar rota. Når du regner ut en verdi med $\sin^2 v + \cos^2 v = 1$, gir rota alltid et positivt tall. Fortegnet må du sette selv ut fra kvadranten.
- Kjenner du én verdi, finner du de andre med $\sin^2 v + \cos^2 v = 1$. Velg fortegn ut fra kvadranten.

  Identiteten binder $\sin v$ og $\cos v$ sammen. Kjenner du den ene, gir identiteten kvadratet av den andre. Rota har to mulige fortegn, og kvadranten avgjør hvilket som gjelder. Til slutt finner du $\tan v = \frac{\sin v}{\cos v}$.

  Slik gjør du det: Sett den kjente verdien inn i $\sin^2 v + \cos^2 v = 1$. Løs for kvadratet av den ukjente. Ta rota, og velg fortegn ut fra kvadranten. Regn til slutt ut $\tan v$. Kjenner du bare $\tan v$, setter du $\sin v = \tan v \cdot \cos v$ inn i identiteten.

  Eksempel: $\sin v = \frac{5}{13}$, og $v$ ligger i 2. kvadrant.

  $$\cos^2 v = 1 - \frac{25}{169} = \frac{144}{169}$$

  I 2. kvadrant er $\cos v < 0$, så $\cos v = -\frac{12}{13}$. Da er $\tan v = \frac{5}{13} \cdot \left(-\frac{13}{12}\right) = -\frac{5}{12}$.

  Vanlig feil: å skrive $\cos v = 1 - \sin v$. Identiteten gjelder kvadratene. Du må kvadrere først og ta rota til slutt.
- Se figuren [Enhetssirkelen](kb:r2/trigonometri/figur/enhetssirkelen) for sammenhengen mellom vinkelen og koordinatene.

  Figuren har to deler. Til venstre er enhetssirkelen med et punkt for vinkelen $v$. Til høyre er grafen til $\sin v$ for $v$ fra $0$ til $2\pi$. Med glideren velger du vinkelen i radianer. Under figuren står vinkelen i grader og verdiene til $\cos v$ og $\sin v$, avrundet til to desimaler.

  Den grå streken langs $x$-aksen er $\cos v$, og den gule loddrette streken er $\sin v$. En stiplet linje viser at høyden til punktet på sirkelen er den samme som høyden på sinusgrafen.

  Slik bruker du den: Dra vinkelen én hel runde. Se at $\sin v$ er positiv i 1. og 2. kvadrant og negativ i 3. og 4. Se at grafen er høyest ved $\frac{\pi}{2}$ og lavest ved $\frac{3\pi}{2}$. Sett så glideren på $0{,}52$, $0{,}79$ og $1{,}05$. Det er omtrent $\frac{\pi}{6}$, $\frac{\pi}{4}$ og $\frac{\pi}{3}$, så du kan sammenligne med de eksakte verdiene.

  Eksempel: Med $v = 0{,}79 \approx \frac{\pi}{4}$ viser figuren $\cos v \approx 0{,}70$ og $\sin v \approx 0{,}71$. Begge ligger nær $\frac{\sqrt{2}}{2} \approx 0{,}707$. De er ikke helt like, fordi $0{,}79$ er litt større enn $\frac{\pi}{4}$.

## Eksamensoppgaver
### eksamen-1: Buelengde og eksakte verdier
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 7
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING
- regel: radianer, den-trigonometriske-identiteten, enhetssirkelen

#### a)
I en sirkel med radius 5 har en sentralvinkel $v$ buelengden 8. Hvor stor er $v$ i radianer og i grader?

##### Hint
$v = \frac{b}{r}$, og $\pi$ radianer er $180^{\circ}$.

##### Løsning
$$v = \frac{8}{5} \text{ radianer} \qquad v = \frac{8}{5} \cdot \frac{180^{\circ}}{\pi} = \frac{288^{\circ}}{\pi} \approx 91{,}7^{\circ}$$

##### Svar
[v i radianer] tall: 1,6
[v i grader] tall: 91,7 ± 0,05

#### b)
Om vinkelen $u$ vet vi at $u \in \left\langle 0, \frac{\pi}{2} \right\rangle$ og $\tan u = 3$. Bestem de eksakte verdiene til $\sin u$ og $\cos u$.

##### Hint
$\sin u = 3\cos u$. Sett inn i $\sin^2 u + \cos^2 u = 1$.

##### Løsning
$$9\cos^2 u + \cos^2 u = 1 \quad\Rightarrow\quad \cos^2 u = \frac{1}{10}$$
$u$ ligger i 1. kvadrant, så begge er positive:
$$\cos u = \frac{1}{\sqrt{10}} = \frac{\sqrt{10}}{10} \qquad \sin u = 3\cos u = \frac{3\sqrt{10}}{10}$$

##### Svar
[sin u] uttrykk: 3sqrt(10)/10
[cos u] uttrykk: sqrt(10)/10

## Øvingsoppgaver
### oving-1: Grader og radianer
- nivå: lett
- regel: radianer

#### a)
Gjør om $150^{\circ}$ til radianer og $\frac{7\pi}{4}$ til grader.

##### Hint
Gang med $\frac{\pi}{180}$ eller med $\frac{180}{\pi}$.

##### Løsning
$$150^{\circ} = 150 \cdot \frac{\pi}{180} = \frac{5\pi}{6} \qquad \frac{7\pi}{4} = \frac{7 \cdot 180^{\circ}}{4} = 315^{\circ}$$

##### Svar
[150° i radianer] uttrykk: 5pi/6
[7π/4 i grader] tall: 315

### oving-2: Vinkel i fjerde kvadrant
- nivå: middels
- regel: den-trigonometriske-identiteten, enhetssirkelen

#### a)
$\cos v = \frac{3}{4}$, og $v$ ligger i 4. kvadrant. Bestem $\sin v$ og $\tan v$ eksakt.

##### Hint
Bruk $\sin^2 v + \cos^2 v = 1$. Hvilket fortegn har $\sin v$ i 4. kvadrant?

##### Løsning
$$\sin^2 v = 1 - \frac{9}{16} = \frac{7}{16}$$
I 4. kvadrant er $\sin v < 0$:
$$\sin v = -\frac{\sqrt{7}}{4} \qquad \tan v = \frac{-\frac{\sqrt{7}}{4}}{\frac{3}{4}} = -\frac{\sqrt{7}}{3}$$

##### Svar
[sin v] uttrykk: -sqrt(7)/4
[tan v] uttrykk: -sqrt(7)/3

## Flervalg
### flervalg-1
- regel: radianer

Gjør om $135^{\circ}$ til radianer.

- [x] $\frac{3\pi}{4}$
  Riktig. $135 \cdot \frac{\pi}{180} = \frac{3\pi}{4}$.
- [ ] $\frac{4\pi}{3}$
  Du har snudd brøken $\frac{135}{180}$. Forkortet er den $\frac{3}{4}$, ikke $\frac{4}{3}$.
- [ ] $\frac{3}{4}$
  Du har glemt $\pi$. $180^{\circ}$ er $\pi$ radianer, så svaret skal ha med $\pi$.
- [ ] $\frac{24\,300}{\pi}$
  Du har ganget med $\frac{180}{\pi}$. Skal gradene bort, må $180$ stå i nevneren: gang med $\frac{\pi}{180}$.

### flervalg-2
- regel: radianer

En sirkel har radius 6. Hvor lang er buen som hører til en sentralvinkel på $30^{\circ}$?

- [x] $\pi$
  Riktig. $30^{\circ} = \frac{\pi}{6}$, så $b = v \cdot r = \frac{\pi}{6} \cdot 6 = \pi$.
- [ ] $180$
  Du har brukt vinkelen i grader, $30 \cdot 6$. Formelen $b = v \cdot r$ gjelder bare med $v$ i radianer.
- [ ] $\frac{\pi}{6}$
  Det er vinkelen i radianer. Buelengden er vinkelen ganget med radien.
- [ ] $\frac{36}{\pi}$
  Du har regnet $\frac{r}{v}$. Buelengden er $b = v \cdot r$.

### flervalg-3
- regel: enhetssirkelen, eksakte-verdier

Hvilket punkt på enhetssirkelen hører til vinkelen $\frac{2\pi}{3}$?

- [x] $\left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$
  Riktig. Vinkelen ligger i 2. kvadrant, så $\cos\frac{2\pi}{3} = -\frac{1}{2}$ og $\sin\frac{2\pi}{3} = \frac{\sqrt{3}}{2}$.
- [ ] $\left(\frac{\sqrt{3}}{2}, -\frac{1}{2}\right)$
  Du har byttet om koordinatene. Punktet er $(\cos v, \sin v)$, med cosinus først.
- [ ] $\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$
  Det er punktet for $\frac{\pi}{3}$. I 2. kvadrant er $x$-koordinaten negativ.
- [ ] $\left(-\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$
  Det er punktet for $\frac{5\pi}{6}$. For $\frac{2\pi}{3}$ ligger punktet høyere, så sinus er den største verdien, $\frac{\sqrt{3}}{2}$.

### flervalg-4
- regel: enhetssirkelen

Hva er $\tan\frac{3\pi}{4}$?

- [x] $-1$
  Riktig. $\tan\frac{3\pi}{4} = \frac{\sin\frac{3\pi}{4}}{\cos\frac{3\pi}{4}} = \frac{\frac{\sqrt{2}}{2}}{-\frac{\sqrt{2}}{2}} = -1$.
- [ ] $1$
  Du har mistet fortegnet. I 2. kvadrant er $\cos v < 0$ og $\sin v > 0$, så $\tan v < 0$.
- [ ] $-\frac{\sqrt{2}}{2}$
  Det er $\cos\frac{3\pi}{4}$. Tangens er $\frac{\sin v}{\cos v}$.
- [ ] Ikke definert
  $\tan v$ er bare udefinert når $\cos v = 0$. Her er $\cos\frac{3\pi}{4} = -\frac{\sqrt{2}}{2}$.

### flervalg-5
- regel: den-trigonometriske-identiteten

$\sin v = \frac{3}{5}$, og $v$ ligger i 2. kvadrant. Hva er $\cos v$?

- [x] $-\frac{4}{5}$
  Riktig. $\cos^2 v = 1 - \frac{9}{25} = \frac{16}{25}$, og i 2. kvadrant er $\cos v < 0$.
- [ ] $\frac{4}{5}$
  Du har glemt fortegnet. Rota gir et positivt tall, men i 2. kvadrant er cosinus negativ.
- [ ] $\frac{2}{5}$
  Du har regnet $1 - \sin v$. Identiteten gjelder kvadratene: $\cos^2 v = 1 - \sin^2 v$.
- [ ] $-\frac{16}{25}$
  Det er $\cos^2 v$ med fortegn. Du har glemt å ta rota.

### flervalg-6
- regel: eksakte-verdier

Hva er $\cos\frac{\pi}{6}$?

- [x] $\frac{\sqrt{3}}{2}$
  Riktig. $\frac{\pi}{6}$ er en liten vinkel, så punktet ligger langt til høyre, og cosinus er den største verdien.
- [ ] $\frac{1}{2}$
  Det er $\sin\frac{\pi}{6}$. Du har byttet om sinus og cosinus.
- [ ] $\frac{\sqrt{2}}{2}$
  Det er verdien for $\frac{\pi}{4}$.
- [ ] $\frac{\sqrt{3}}{3}$
  Det er $\tan\frac{\pi}{6}$.

### flervalg-7
- regel: eksakte-verdier, enhetssirkelen

Hva er $\sin\frac{7\pi}{6}$?

- [x] $-\frac{1}{2}$
  Riktig. $\frac{7\pi}{6} = \pi + \frac{\pi}{6}$ ligger i 3. kvadrant, der sinus er negativ. Referansevinkelen $\frac{\pi}{6}$ gir $\frac{1}{2}$.
- [ ] $\frac{1}{2}$
  Du har glemt fortegnet. I 3. kvadrant ligger punktet under $x$-aksen.
- [ ] $-\frac{\sqrt{3}}{2}$
  Det er $\cos\frac{7\pi}{6}$. Referansevinkelen $\frac{\pi}{6}$ er liten, så sinusverdien har tallverdi $\frac{1}{2}$.
- [ ] $\frac{\sqrt{3}}{2}$
  Både fortegnet og verdien er feil. I 3. kvadrant er sinus negativ, og $\sin\frac{\pi}{6} = \frac{1}{2}$.

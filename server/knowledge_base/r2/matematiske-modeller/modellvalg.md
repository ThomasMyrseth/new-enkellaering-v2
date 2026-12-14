---
tittel: Valg av modell
rekkefølge: 1
---
Formen på dataene og kunnskap om situasjonen bestemmer hvilken funksjonstype som passer. Periodiske data gir sinusmodell, vekst som flater ut gir logistisk modell, og fast prosentvis endring gir eksponentiell modell.

## Regler
- **Sinusmodell** (periodisk variasjon): $$f(t) = A\sin(ct + \varphi) + d$$

  Sinusfunksjonen svinger mellom $-1$ og $1$ med periode $2\pi$. Konstantene skalerer og flytter svingningen. $A$ er amplituden, halve avstanden mellom største og minste verdi. $d$ er likevektslinjen, midt mellom største og minste verdi. $c = \frac{2\pi}{p}$, der $p$ er perioden. $\varphi$ forskyver grafen sidelengs.

  Bruk modellen når dataene gjentar seg med fast periode, for eksempel gjennom et døgn eller et år.

  Eksempel: temperaturen et døgn varierer mellom $4$ °C og $18$ °C, og er høyest kl. 15. Da er $A = \frac{18 - 4}{2} = 7$, $d = \frac{18 + 4}{2} = 11$ og $c = \frac{2\pi}{24} = \frac{\pi}{12} \approx 0{,}26$. Toppen kommer når $\frac{\pi}{12} \cdot 15 + \varphi = \frac{\pi}{2}$, altså $\varphi = -\frac{3\pi}{4}$:

  $$f(t) = 7\sin\left(\frac{\pi}{12}t - \frac{3\pi}{4}\right) + 11$$

  Vanlig feil: å sette $c$ lik perioden. Perioden er $p = \frac{2\pi}{c}$, så en periode på 24 timer gir $c \approx 0{,}26$.
- **Logistisk modell** (vekst mot en øvre grense $C$): $$f(t) = \frac{C}{1 + a\,e^{-kt}}$$

  $C$ er den øvre grensen, ofte kalt bæreevnen. Når $t$ blir stor, går $e^{-kt}$ mot $0$, og $f(t)$ går mot $C$. I starten vokser funksjonen nesten eksponentielt. Veksten er størst når $f(t) = \frac{C}{2}$, i vendepunktet. Deretter flater den ut. Konstanten $a$ bestemmes av startverdien, siden $f(0) = \frac{C}{1 + a}$.

  Bruk modellen når noe vokser mot en naturlig grense: brukere av en app, smittede i en befolkning, eller dyr i et område med begrenset mat.

  Eksempel: $f(t) = \frac{1000}{1 + 9e^{-0{,}5t}}$. Startverdien er $f(0) = \frac{1000}{10} = 100$, og grensen er $1000$. Veksten er størst når $f(t) = 500$:

  $$1 + 9e^{-0{,}5t} = 2 \quad\Rightarrow\quad e^{-0{,}5t} = \frac{1}{9} \quad\Rightarrow\quad t = 2\ln 9 \approx 4{,}4$$

  Vanlig feil: å tro at $C$ er startverdien. $C$ er verdien funksjonen nærmer seg.
- **Eksponentiell modell** (fast prosentvis endring): $$f(t) = a \cdot e^{kt}$$

  $a$ er startverdien $f(0)$, og $k$ er vekstraten. Øker $t$ med $1$, ganges funksjonsverdien med $e^k$, fordi $e^{k(t + 1)} = e^{kt} \cdot e^k$. Det er nettopp fast prosentvis endring: $e^k$ er vekstfaktoren. Er $k > 0$, vokser modellen. Er $k < 0$, avtar den.

  En vekst på $p$ % per tidsenhet gir vekstfaktoren $1 + \frac{p}{100}$, så $k = \ln\left(1 + \frac{p}{100}\right)$.

  Eksempel: et fond på $10\,000$ kr vokser med 6 % per år. Da er $k = \ln 1{,}06 \approx 0{,}0583$, og

  $$f(10) = 10\,000 \cdot e^{10\ln 1{,}06} = 10\,000 \cdot 1{,}06^{10} \approx 17\,908$$

  Etter 10 år er fondet verdt omtrent $17\,908$ kr.

  Vanlig feil: å sette $k = 0{,}06$. Det gir vekstfaktoren $e^{0{,}06} \approx 1{,}0618$, altså 6,18 % per år. Da blir svaret omtrent $18\,221$ kr, som er for mye.
- **Polynommodell** (ett eller flere vendepunkter uten periode): $$f(t) = a_n t^n + \dots + a_1 t + a_0$$

  Et polynom av grad $n$ har høyst $n - 1$ topp- og bunnpunkter og høyst $n - 2$ vendepunkter. En andregradsmodell har ett toppunkt eller bunnpunkt. En tredjegradsmodell kan ha to, og ett vendepunkt.

  Bruk en polynommodell når dataene stiger og synker uten å gjenta seg, og situasjonen ikke peker mot en annen type. Velg lavest mulig grad som gir riktig form.

  Eksempel: salget av en vare stiger, når en topp og avtar. Modellen $f(t) = -2t^2 + 16t + 10$ har $f'(t) = -4t + 16 = 0$ for $t = 4$. Toppen er $f(4) = 42$.

  Vanlig feil: å velge høy grad for å få $R^2$ nær $1$. Modellen følger da tilfeldige variasjoner i dataene, og den svinger voldsomt utenfor dem. Polynomer går også mot $\pm\infty$ når $t$ blir stor, så de egner seg dårlig til å spå langt fram.

## Nøkkelpunkter
- Begrunn valget med situasjonen, ikke bare med at regresjonen passer godt.

  Flere modeller kan passe godt innenfor dataene, men de spår helt forskjellig utenfor. Det er situasjonen som avgjør hvilken som er rimelig. Sensor vil se at du forstår hvorfor modellen passer.

  Slik gjør du det:

  1. Se på formen: gjentar dataene seg, flater de ut, eller endrer de seg med fast prosent?
  2. Knytt formen til situasjonen med ord.
  3. Gjør regresjonen, og kommenter til slutt hvor godt den passer.

  Eksempel: antall brukere av en ny app de første månedene passer godt med både eksponentiell og logistisk modell. Men antallet kan ikke bli større enn målgruppen. Et godt svar er: «Jeg velger logistisk modell fordi veksten må flate ut mot antallet personer i målgruppen.»

  Vanlig feil: å skrive bare «modellen passer fordi $R^2 = 0{,}99$».
- Sinusregresjon trenger data fra minst én hel periode.

  For å finne perioden, amplituden og likevektslinjen må regresjonen «se» hele svingningen, både toppen og bunnen. Med data fra bare en del av perioden kan mange ulike sinuskurver passe like godt. Da kan regresjonen gi en helt feil periode.

  Slik gjør du det: sjekk at dataene dekker minst fra én topp til neste topp, eller fra én bunn til neste bunn. Sammenlign så perioden $p = \frac{2\pi}{c}$ med det du venter, for eksempel 24 timer eller 12 måneder.

  Eksempel: du har temperaturmålinger bare fra kl. 6 til kl. 14. Da ser du bare at temperaturen stiger. Regresjonen kan gi en periode langt fra 24 timer. Med målinger gjennom hele døgnet blir perioden riktig.

  Vanlig feil: å stole på perioden fra regresjonen uten å sjekke at den gir mening.
- Kommenter gyldighetsområdet: hvor langt fram eller tilbake i tid kan modellen brukes?

  En modell er laget ut fra data i et bestemt tidsrom. Utenfor dette tidsrommet vet vi ikke om den stemmer. Ofte gir den urimelige svar, for eksempel negative antall eller vekst uten grense.

  Slik gjør du det:

  1. Si hvilket tidsrom dataene dekker.
  2. Sjekk hva modellen gir utenfor det tidsrommet.
  3. Skriv hvor modellen kan brukes, og begrunn med situasjonen.

  Eksempel: salget $f(t) = -2t^2 + 16t + 10$ er laget fra data for $t \in [0, 8]$. Modellen gir $f(9) = -8$, et negativt salg. Den blir null når $t = 4 + \sqrt{21} \approx 8{,}6$, så den kan ikke brukes særlig lenger enn til $t = 8$.

  Husk også typene: en eksponentiell modell vokser uten grense, og en sinusmodell forutsetter at mønsteret fortsetter likt.
- Svar på praktiske spørsmål med enheter og tidspunkter i klokkeslett eller datoer.

  Et praktisk spørsmål skal ha et praktisk svar. «$t = 12{,}8$» svarer ikke på når noe skjer. Gjør om til klokkeslett eller dato, og skriv enheten.

  Slik gjør du det: desimaldelen av en time ganger du med $60$ for å få minutter. Er $t$ antall døgn etter 1. januar, teller du dager i kalenderen.

  Eksempel: $t \approx 7{,}25$ timer etter midnatt. Det gir $0{,}25 \cdot 60 = 15$ minutter, altså kl. 07.15. Er $t = 45$ døgn etter 1. januar, er datoen 15. februar.

  Den deriverte har enheten til $f$ per enhet av $t$. Er $f$ målt i gigabit per time og $t$ i timer, er $f'$ målt i gigabit per time per time.

  Vanlig feil: å lese $t = 12{,}8$ som kl. 12.80 eller kl. 12.08. Riktig er $0{,}8 \cdot 60 = 48$ minutter, altså kl. 12.48.

## Eksamensoppgaver
### eksamen-1: Datatrafikk gjennom et døgn
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Datatrafikken hos en internettleverandør et døgn er modellert ved
$$D(t) = 50\,000 + 30\,000\sin(0{,}26t - 2{,}6)$$
gigabit per time, $t$ timer etter midnatt. Når var datatrafikken over 70 000 gigabit per time?

##### Hint
Løs $D(t) = 70\,000$ med CAS for $t \in [0, 24]$, og se på grafen.

##### Løsning
$$D(t) = 70\,000 \quad\Rightarrow\quad t \approx 12{,}8 \;\text{eller}\; t \approx 19{,}3$$
Grafen ligger over $70\,000$ mellom disse verdiene, altså omtrent fra kl. 12.48 til kl. 19.17.

#### b)
Når økte datatrafikken raskest, og hvor rask var økningen da?

##### Hint
$D'(t) = 30\,000 \cdot 0{,}26\cos(0{,}26t - 2{,}6)$ er størst når cosinus er 1.

##### Løsning
$$0{,}26t - 2{,}6 = 0 \quad\Rightarrow\quad t = 10 \qquad D'(10) = 30\,000 \cdot 0{,}26 = 7800$$
Klokka 10 økte trafikken raskest, med 7800 gigabit per time per time.

#### c)
Hvor stor del av den totale datamengden dette døgnet ble overført mellom kl. 8 og kl. 16?

##### Hint
Datamengden er integralet av trafikken. Del integralet fra 8 til 16 på integralet fra 0 til 24.

##### Løsning
$$\frac{\int_8^{16} D(t)\,dt}{\int_0^{24} D(t)\,dt} \approx 0{,}415$$
Omtrent 41,5 % av datamengden ble overført i arbeidstiden.

## Øvingsoppgaver
### oving-1: Hvilken modell passer?
- nivå: lett

#### a)
Foreslå en funksjonstype for hver situasjon, og begrunn kort:

1. Vannstanden i en havn gjennom to døgn.
2. Antall brukere av en ny app som etter hvert nesten alle i målgruppen har.
3. Verdien av et fond som vokser med 6 % per år.

##### Hint
Se etter periode, en øvre grense eller fast prosentvis vekst.

##### Løsning
1. Sinusmodell, fordi tidevannet gjentar seg periodisk.
2. Logistisk modell, fordi veksten flater ut mot antallet i målgruppen.
3. Eksponentiell modell, fordi endringen er en fast prosent per år.

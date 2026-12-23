---
tittel: Regresjon og valg av modell
rekkefølge: 1
---
Med regresjon finner et digitalt verktøy den funksjonen av en valgt type som passer best til et datasett. Typen velger du selv ut fra hvordan dataene vokser.

## Regler
- **Lineær modell** (fast økning per enhet): $$f(x) = ax + b$$

  I en lineær modell endrer $y$ seg med det samme tallet $a$ hver gang $x$ øker med 1. $a$ er stigningstallet, med enheten «enhet for $y$ per enhet for $x$». $b$ er verdien når $x = 0$. Grafen er en rett linje.

  Bruk modellen når differansene mellom $y$-verdiene er omtrent like ved like steg i $x$. Med regresjon finner verktøyet den linjen som ligger nærmest punktene.

  Eksempel: En taxitur koster 60 kr i startpris og 15 kr per kilometer, altså $f(x) = 15x + 60$. En tur på 12 km koster

  $$f(12) = 15 \cdot 12 + 60 = 240 \text{ kr}$$

  Vanlig feil: å tolke $a$ som en prosent. $a = 15$ betyr 15 kr mer per kilometer, ikke 15 % mer.
- **Eksponentiell modell** (fast prosentvis endring per enhet): $$f(x) = a \cdot b^x$$

  I en eksponentiell modell ganges $y$ med det samme tallet $b$ hver gang $x$ øker med 1. Endringen er en fast prosent, ikke et fast tall. $a$ er verdien når $x = 0$, og $b$ er vekstfaktoren.

  Bruk modellen når forholdet mellom påfølgende $y$-verdier er omtrent det samme, for eksempel for rente, befolkning og spredning av noe nytt. Regresjonen gir $a$ og $b$, og fra $b$ leser du av prosenten.

  Eksempel: Regresjon gir $f(x) = 250 \cdot 0{,}85^x$ for verdien av noe etter $x$ år. Vekstfaktoren $0{,}85 = 1 - 0{,}15$ betyr at verdien synker med 15 % per år. Etter 4 år er den

  $$f(4) = 250 \cdot 0{,}85^4 \approx 130{,}5$$

  Vanlig feil: å velge eksponentiell modell bare fordi grafen krummer. Andregrads- og potensmodeller krummer også. Sjekk forholdene.
- **Potensmodell**: $$f(x) = a \cdot x^b$$

  I en potensmodell er $y$ en potens av $x$ ganget med et tall. Dobler du $x$, ganges $y$ alltid med $2^b$. I en eksponentiell modell er det i stedet like steg i $x$ som gir samme faktor. Når $b > 0$, går grafen gjennom origo. Modellen passer derfor ofte når $y$ er 0 når $x$ er 0.

  Bruk den når sammenhengen er geometrisk eller fysisk, for eksempel vekt og lengde av fisk, eller areal og diameter.

  Eksempel: Vekten av en fiskeart er omtrent $V(x) = 0{,}01 \cdot x^3$ gram, der $x$ er lengden i cm. En fisk på 30 cm veier

  $$V(30) = 0{,}01 \cdot 27\,000 = 270 \text{ gram}$$

  En fisk som er dobbelt så lang, veier $2^3 = 8$ ganger så mye.

  Vanlig feil: å ta med punktet $x = 0$ i potensregresjon. Verktøyet trenger positive $x$-verdier, så velg $x$ slik at alle er større enn 0.
- **Andregradsmodell** (stiger og synker, eller omvendt): $$f(x) = ax^2 + bx + c$$

  En andregradsmodell passer når dataene først stiger og så synker, eller først synker og så stiger. Grafen er en parabel med ett toppunkt eller ett bunnpunkt. Fortegnet til $a$ forteller hvilket: $a < 0$ gir toppunkt, og $a > 0$ gir bunnpunkt.

  Bruk modellen for et overskudd som har et maksimum, høyden til en ball som kastes, eller temperaturen gjennom et døgn. Regresjonen trenger minst tre punkter.

  Eksempel: Overskuddet $O(x) = -0{,}08x^2 + 40x - 1800$ har $a < 0$ og dermed et toppunkt. Det ligger i

  $$x = -\frac{40}{2 \cdot (-0{,}08)} = 250$$

  Vanlig feil: å bruke modellen langt utenfor dataene. Parabelen passer for 100 til 300 boller, men gir $O(500) = -1800$, altså tap, for 500 boller.

## Nøkkelpunkter
- Like differanser mellom $y$-verdiene (ved like steg i $x$) tyder på lineær vekst. Like forhold tyder på eksponentiell vekst.

  Lineær vekst betyr at det samme tallet legges til i hvert steg. Da er differansene mellom påfølgende $y$-verdier like. Eksponentiell vekst betyr at det ganges med det samme tallet i hvert steg. Da er forholdene, altså kvotientene, like. Testen krever like steg i $x$.

  Fremgangsmåte:

  1. Regn ut differansene $y_2 - y_1$, $y_3 - y_2$ og så videre.
  2. Regn ut forholdene $\frac{y_2}{y_1}$, $\frac{y_3}{y_2}$ og så videre.
  3. Velg modellen der tallene er omtrent like.

  Eksempel: Verdiene $200, 220, 242, 266{,}2$ for $x = 0, 1, 2, 3$ har differansene $20, 22, 24{,}2$. De er ikke like. Forholdene er alle $1{,}1$, så veksten er eksponentiell:

  $$f(x) = 200 \cdot 1{,}1^x$$

  Vanlig feil: å bruke testen når stegene i $x$ er ulike, som $x = 1, 3, 6$. Bruk heller regresjon, og sammenlign modellene med dataene.
- «Vis at modellen er god»: regn ut modellverdiene for $x$-verdiene i tabellen, eller tegn punktene og grafen sammen, og sammenlign.

  En modell er god når den gir verdier nær dataene. «Vis at» krever at du faktisk sammenligner, ikke bare påstår det.

  Fremgangsmåte:

  1. Regn ut modellverdien for hver $x$ i tabellen.
  2. Sett modellverdiene og tabellverdiene ved siden av hverandre.
  3. Kommenter avvikene, for eksempel «alle avvik er under 2 %».

  Du kan også tegne punktene og grafen i samme koordinatsystem. Da skal grafen gå nær alle punktene.

  Eksempel: Tabellen har punktene $(1, 120)$, $(3, 175)$ og $(6, 300)$, og modellen er $B(x) = 100 \cdot 1{,}2^x$:

  $$B(1) = 120, \qquad B(3) \approx 173, \qquad B(6) \approx 299$$

  Modellverdiene ligger svært nær dataene.

  Vanlig feil: å regne ut bare én modellverdi. Du må sammenligne med alle punktene i tabellen.
- Definer $x$ tydelig, for eksempel «antall måneder etter lansering», og pass på at tabellen bruker samme $x$.

  Modellen kobler $x$ til en bestemt situasjon. Er $x$ «år etter 2010», svarer $x = 5$ til 2015. Er $x$ «år etter 2000», svarer det til 2005. Bruker du feil $x$ i regresjonen, blir startverdien feil, og det blir spådommene også.

  Fremgangsmåte: Skriv hva $x$ betyr, med startpunkt og enhet. Gjør om årstallene i tabellen til $x$-verdier før du gjør regresjon.

  Eksempel: Data for 2018, 2020 og 2023 med «$x$ er antall år etter 2018» gir $x = 0$, $x = 2$ og $x = 5$. Spør oppgaven om 2030, setter du inn $x = 12$.

  Vanlig feil: å skrive inn årstallene direkte i en eksponentiell regresjon. Da blir $a$ verdien i år 0, langt utenfor dataene, og tallet gir ingen mening.
- En god tilpasning til dataene betyr ikke at modellen gjelder langt fram i tid. Kommenter det alltid når du spår.

  Regresjon tilpasser modellen til dataene du har. Den vet ingenting om hva som skjer utenfor dem. Eksponentiell vekst kan for eksempel ikke fortsette for alltid, fordi marked, ressurser eller plass tar slutt. Jo lenger fra dataene du spår, jo mer usikkert er svaret.

  Fremgangsmåte: Når du bruker modellen utenfor dataene, skriver du en setning om forutsetningen. Si hva som må fortsette for at svaret skal stemme, og om det er rimelig.

  Eksempel: En app hadde 890 brukere etter 12 måneder, og $B(x) = 100 \cdot 1{,}2^x$ passer godt. Etter 48 måneder gir modellen

  $$B(48) = 100 \cdot 1{,}2^{48} \approx 632\,000$$

  Det forutsetter 20 % vekst hver måned i fire år, og det er lite trolig.

  Vanlig feil: å gi en spådom uten noen kommentar.

## Eksamensoppgaver
### eksamen-1: Eksponentiell modell for brukere av en app
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: eksponentiell-modell

#### a)
Tabellen viser antall brukere av en ny app $x$ måneder etter lansering.

| $x$ (måneder) | 1 | 3 | 6 | 9 | 12 |
|---|---|---|---|---|---|
| Brukere | 120 | 175 | 300 | 520 | 890 |

Vis at $B(x) = 100 \cdot 1{,}2^x$ er en god modell for antall brukere.

##### Hint
Regn ut $B(x)$ for hver $x$ i tabellen, eller tegn punktene og grafen til $B$ i samme koordinatsystem.

##### Løsning
$$B(1) = 120, \quad B(3) \approx 173, \quad B(6) \approx 299, \quad B(9) \approx 516, \quad B(12) \approx 892$$
Modellverdiene ligger svært nær tallene i tabellen, så $B$ er en god modell for perioden.

##### Svar
tekst

#### b)
Bestem stigningstallet til linjen gjennom $(3, B(3))$ og $(12, B(12))$. Gi en praktisk tolkning.

##### Hint
Dette er den gjennomsnittlige vekstfarten fra måned 3 til måned 12.

##### Løsning
$$\frac{B(12) - B(3)}{12 - 3} \approx \frac{891{,}6 - 172{,}8}{9} \approx 79{,}9$$
Fra måned 3 til måned 12 økte antallet brukere i gjennomsnitt med omtrent 80 per måned.

##### Svar
tall: 79,9 ± 0,5

#### c)
Hvor mange brukere har appen 18 måneder etter lansering ifølge modellen?

##### Hint
Regn ut $B(18)$.

##### Løsning
$$B(18) = 100 \cdot 1{,}2^{18} \approx 2662$$
Ifølge modellen har appen omtrent 2700 brukere. Det forutsetter at veksten på 20 % per måned fortsetter, noe som er usikkert.

##### Svar
tall: 2662 ± 40

## Øvingsoppgaver
### oving-1: Tolk en eksponentiell modell
- nivå: lett
- regel: eksponentiell-modell

#### a)
Antall elever ved en skole $t$ år etter 2020 er gitt ved $N(t) = 500 \cdot 1{,}04^t$. Hva betyr tallene 500 og 1,04? Hvor mange elever er det i 2030 ifølge modellen?

##### Hint
Hva er $N(0)$? Hvilken prosent svarer vekstfaktoren 1,04 til?

##### Løsning
500 er antall elever i 2020, og vekstfaktoren 1,04 betyr at elevtallet øker med 4 % per år.
$$N(10) = 500 \cdot 1{,}04^{10} \approx 740$$

##### Svar
tall: 740 ± 1

### oving-2: Lineær eller eksponentiell?
- nivå: middels
- regel: lineaer-modell, eksponentiell-modell

#### a)
En størrelse har verdiene 50, 60, 72, 86,4 og 103,68 for $x = 0, 1, 2, 3, 4$. Avgjør om en lineær eller en eksponentiell modell passer best, og finn modellen.

##### Hint
Se på differansene og på forholdene mellom verdiene som følger etter hverandre.

##### Løsning
Differansene er 10, 12, 14,4 og 17,28, så veksten er ikke lineær. Forholdene er
$$\frac{60}{50} = \frac{72}{60} = \frac{86{,}4}{72} = \frac{103{,}68}{86{,}4} = 1{,}2$$
Veksten er eksponentiell, og modellen er $f(x) = 50 \cdot 1{,}2^x$.

##### Svar
uttrykk: 50 * 1,2^x

## Flervalg
### flervalg-1
- regel: lineaer-modell

En taxitur på $x$ km koster $f(x) = 12x + 50$ kr. Hva betyr tallet 12?

- [x] Prisen øker med 12 kr for hver kilometer.
  Riktig. 12 er stigningstallet: $f(x + 1) - f(x) = 12$. Enheten er kr per km.
- [ ] Prisen øker med 12 % for hver kilometer.
  I en lineær modell legges det samme tallet til i hvert steg. $a = 12$ er 12 kr, ikke 12 %.
- [ ] Startprisen er 12 kr.
  Startprisen er $f(0) = 50$ kr. Det er konstantleddet $b$, ikke $a$.
- [ ] Turen koster 12 kr i alt.
  12 er prisen per kilometer. En tur på for eksempel 5 km koster $f(5) = 110$ kr.

### flervalg-2
- regel: eksponentiell-modell

Regresjon gir modellen $f(x) = 400 \cdot 0{,}92^x$ for verdien av en maskin etter $x$ år. Hva betyr tallet $0{,}92$?

- [x] Verdien synker med 8 % per år.
  Riktig. $0{,}92 = 1 - 0{,}08$, så 92 % av verdien er igjen hvert år.
- [ ] Verdien synker med 92 % per år.
  92 % er det som er igjen, ikke det som forsvinner. Nedgangen er $100 - 92 = 8$ %.
- [ ] Verdien øker med 8 % per år.
  Vekstfaktoren er mindre enn 1, så verdien synker.
- [ ] Verdien synker med $0{,}92$ per år.
  Det er en lineær tolkning. I $a \cdot b^x$ ganges verdien med $b$ hvert år, så endringen er en fast prosent.

### flervalg-3
- regel: lineaer-modell, eksponentiell-modell

En størrelse har verdiene $80$, $96$, $115{,}2$ og $138{,}24$ for $x = 0, 1, 2, 3$. Hvilken modell passer?

- [x] $f(x) = 80 \cdot 1{,}2^x$
  Riktig. Forholdene er like: $\frac{96}{80} = \frac{115{,}2}{96} = \frac{138{,}24}{115{,}2} = 1{,}2$. Startverdien er $f(0) = 80$.
- [ ] $f(x) = 16x + 80$
  Du har brukt bare den første differansen. Differansene er $16$, $19{,}2$ og $23{,}04$, så veksten er ikke lineær.
- [ ] $f(x) = 80 \cdot 0{,}2^x$
  En økning på 20 % gir vekstfaktoren $1 + 0{,}2 = 1{,}2$. Med $0{,}2$ synker verdien.
- [ ] $f(x) = 96 \cdot 1{,}2^x$
  Startverdien er verdien for $x = 0$, altså $80$. $96$ er verdien for $x = 1$.

### flervalg-4
- regel: potensmodell

Et datasett har punktene $(1, 2)$, $(2, 16)$ og $(4, 128)$. Hvilken modell passer nøyaktig?

- [x] $f(x) = 2x^3$
  Riktig. Hver gang $x$ dobles, ganges $y$ med $8 = 2^3$. Det kjennetegner en potensmodell med $b = 3$. Sjekk: $2 \cdot 4^3 = 128$.
- [ ] $f(x) = 2 \cdot 3^x$
  Her står $x$ i eksponenten. Den gir $f(1) = 6$, ikke 2.
- [ ] $f(x) = 14x - 12$
  Linjen går gjennom de to første punktene, men gir $f(4) = 44$, ikke 128.
- [ ] $f(x) = 2 \cdot 8^{x - 1}$
  Den eksponentielle modellen gjennom de to første punktene gir $f(4) = 2 \cdot 8^3 = 1024$. I en eksponentiell modell gir like steg i $x$ samme faktor. Her er det dobling av $x$ som gir samme faktor.

### flervalg-5
- regel: andregradsmodell

Overskuddet ved å selge $x$ enheter er $O(x) = -0{,}05x^2 + 30x - 2000$. Hva slags ekstremalpunkt har grafen, og hvor ligger det?

- [x] Et toppunkt i $x = 300$
  Riktig. $a = -0{,}05 < 0$ gir toppunkt, og $x = -\frac{30}{2 \cdot (-0{,}05)} = \frac{30}{0{,}1} = 300$.
- [ ] Et toppunkt i $x = -300$
  Du har mistet et minustegn. $-\frac{30}{-0{,}1} = 300$.
- [ ] Et toppunkt i $x = 600$
  Du har delt på $a$ i stedet for $2a$: $\frac{30}{0{,}05} = 600$. Nevneren skal være $2 \cdot 0{,}05 = 0{,}1$.
- [ ] Et bunnpunkt i $x = 300$
  $a < 0$ betyr at parabelen vender den hule siden ned. Da har den et toppunkt.

### flervalg-6
- regel: eksponentiell-modell

Antall elbiler i en kommune er målt i 2015, 2018 og 2022. Du lager en eksponentiell modell der $x$ er antall år etter 2015. Hvilken $x$ setter du inn for å spå antallet i 2030?

- [x] $x = 15$
  Riktig. $2030 - 2015 = 15$.
- [ ] $x = 2030$
  Modellen bruker år etter 2015, ikke årstall. Med årstall direkte blir $a$ verdien i år 0, og det gir ingen mening.
- [ ] $x = 12$
  Det er år etter 2018. Startåret er 2015, så $x = 2030 - 2015 = 15$.
- [ ] $x = 8$
  Det er år etter den siste målingen i 2022. $x$ måles fra startåret 2015.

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

#### b)
Bestem stigningstallet til linjen gjennom $(3, B(3))$ og $(12, B(12))$. Gi en praktisk tolkning.

##### Hint
Dette er den gjennomsnittlige vekstfarten fra måned 3 til måned 12.

##### Løsning
$$\frac{B(12) - B(3)}{12 - 3} \approx \frac{891{,}6 - 172{,}8}{9} \approx 79{,}9$$
Fra måned 3 til måned 12 økte antallet brukere i gjennomsnitt med omtrent 80 per måned.

#### c)
Hvor mange brukere har appen 18 måneder etter lansering ifølge modellen?

##### Hint
Regn ut $B(18)$.

##### Løsning
$$B(18) = 100 \cdot 1{,}2^{18} \approx 2662$$
Ifølge modellen har appen omtrent 2700 brukere. Det forutsetter at veksten på 20 % per måned fortsetter, noe som er usikkert.

## Øvingsoppgaver
### oving-1: Tolk en eksponentiell modell
- nivå: lett

#### a)
Antall elever ved en skole $t$ år etter 2020 er gitt ved $N(t) = 500 \cdot 1{,}04^t$. Hva betyr tallene 500 og 1,04? Hvor mange elever er det i 2030 ifølge modellen?

##### Hint
Hva er $N(0)$? Hvilken prosent svarer vekstfaktoren 1,04 til?

##### Løsning
500 er antall elever i 2020, og vekstfaktoren 1,04 betyr at elevtallet øker med 4 % per år.
$$N(10) = 500 \cdot 1{,}04^{10} \approx 740$$

### oving-2: Lineær eller eksponentiell?
- nivå: middels

#### a)
En størrelse har verdiene 50, 60, 72, 86,4 og 103,68 for $x = 0, 1, 2, 3, 4$. Avgjør om en lineær eller en eksponentiell modell passer best, og finn modellen.

##### Hint
Se på differansene og på forholdene mellom verdiene som følger etter hverandre.

##### Løsning
Differansene er 10, 12, 14,4 og 17,28, så veksten er ikke lineær. Forholdene er
$$\frac{60}{50} = \frac{72}{60} = \frac{86{,}4}{72} = \frac{103{,}68}{86{,}4} = 1{,}2$$
Veksten er eksponentiell, og modellen er $f(x) = 50 \cdot 1{,}2^x$.

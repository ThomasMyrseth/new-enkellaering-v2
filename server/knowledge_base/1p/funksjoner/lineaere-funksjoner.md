---
tittel: Lineære funksjoner
rekkefølge: 1
video-lineaer-funksjon: https://www.youtube.com/watch?v=KBEURyPlYCQ
---
En lineær funksjon har en graf som er en rett linje. Stigningstallet forteller hvor mye funksjonsverdien endrer seg når $x$ øker med 1, og konstantleddet er verdien når $x = 0$.

## Regler
- **Lineær funksjon**: $$f(x) = ax + b$$

  $a$ er stigningstallet. Det sier hvor mye $f(x)$ endrer seg når $x$ øker med 1. $b$ er konstantleddet, altså verdien når $x = 0$. Grafen er en rett linje som krysser $y$-aksen i $b$. Er $a$ positiv, stiger linjen. Er $a$ negativ, synker den.

  Eksempel: En vanntank inneholder 300 liter og tappes med 15 liter per minutt.

  $$f(x) = -15x + 300$$

  Etter 8 minutter er det $f(8) = -15 \cdot 8 + 300 = 180$ liter igjen.

  Bruk en lineær funksjon når endringen per enhet er fast.

  Vanlig feil: å glemme minustegnet når noe minker. Tappes tanken, er $a$ negativ.
- **Stigningstall gjennom to punkter** $(x_1, y_1)$ og $(x_2, y_2)$: $$a = \frac{y_2 - y_1}{x_2 - x_1}$$

  Stigningstallet er endringen i $y$ delt på endringen i $x$. Mellom to punkter går du $x_2 - x_1$ bortover og $y_2 - y_1$ oppover. Deler du, får du hvor mye $y$ endrer seg per enhet i $x$. Linjen er rett, så du får samme svar uansett hvilke to punkter du velger.

  Eksempel: Et treningssenter tar 1600 kroner for 4 måneder og 2800 kroner for 10 måneder. Prisen er lineær.

  $$a = \frac{2800 - 1600}{10 - 4} = \frac{1200}{6} = 200$$

  Prisen øker med 200 kroner per måned.

  Vanlig feil: å trekke fra i ulik rekkefølge i teller og nevner. Starter du med punkt 2 i telleren, må du også starte med punkt 2 i nevneren. Ellers får du feil fortegn.
- **Konstantledd**: $$b = f(0)$$

  Setter du $x = 0$ inn i $f(x) = ax + b$, forsvinner leddet $ax$, og du står igjen med $b$. Konstantleddet er derfor funksjonsverdien når $x = 0$. På grafen er det der linjen krysser $y$-aksen.

  I en praktisk situasjon er $b$ ofte en startverdi eller en fast avgift, altså det du betaler før du har brukt noe.

  Eksempel: For treningssenteret er $a = 200$. Punktet $(4, 1600)$ gir $1600 = 200 \cdot 4 + b$, så $b = 800$ og

  $$f(x) = 200x + 800$$

  Da er $f(0) = 800$. Det er en fast avgift på 800 kroner.

  Vanlig feil: å lese av der linjen krysser $x$-aksen. Det er nullpunktet, ikke konstantleddet.
- **Nullpunkt** ($a \neq 0$): $$f(x) = 0 \quad\Leftrightarrow\quad x = -\frac{b}{a}$$

  Nullpunktet er den $x$-verdien som gir $f(x) = 0$. På grafen er det der linjen krysser $x$-aksen. Du finner det ved å løse likningen $ax + b = 0$. Trekk fra $b$ på begge sider, og del på $a$. Da får du $x = -\frac{b}{a}$. Kravet $a \neq 0$ er med fordi du ikke kan dele på null.

  Eksempel: Tanken fra før har $f(x) = -15x + 300$.

  $$-15x + 300 = 0 \quad\Rightarrow\quad x = -\frac{300}{-15} = 20$$

  Tanken er tom etter 20 minutter.

  Vanlig feil: å miste et minustegn. Sett inn svaret for å sjekke: $f(20) = -300 + 300 = 0$.

## Nøkkelpunkter
- I en praktisk modell er $a$ endringen per enhet (kroner per time, millimeter per år), og $b$ er startverdien eller den faste delen.

  I en praktisk modell har både $a$ og $b$ en betydning. $a$ er endringen per enhet, så enheten til $a$ er enheten til $y$ per enhet av $x$. $b$ har samme enhet som $y$. Det er startverdien eller den faste delen.

  Slik gjør du det: Finn hva $x$ og $y$ måler, og hvilke enheter de har. Tolk $a$ som «så mye per», og $b$ som «så mye når $x = 0$».

  Eksempel: Et tre er 120 cm høyt og vokser 35 cm per år. Høyden etter $x$ år er

  $$h(x) = 35x + 120$$

  Her er $a = 35$ centimeter per år, og $b = 120$ centimeter, som er høyden da du begynte å måle.

  Vanlig feil: å tolke $b$ som en endring. $b$ er et fast tall som ikke endrer seg med $x$.
- Finn $b$ ved å sette ett av punktene inn i $f(x) = ax + b$ etter at du har funnet $a$.

  Når du har funnet stigningstallet, mangler bare $b$. Alle punkter på linjen oppfyller likningen $y = ax + b$. Setter du inn $x$ og $y$ fra ett av punktene, får du en likning der bare $b$ er ukjent.

  Slik gjør du det: Finn $a$. Sett inn $a$ og ett punkt i $y = ax + b$. Løs for $b$. Skriv hele funksjonen.

  Eksempel: Linjen går gjennom $(2, 11)$ og $(5, 20)$.

  $$a = \frac{20 - 11}{5 - 2} = 3 \qquad 11 = 3 \cdot 2 + b \quad\Rightarrow\quad b = 5$$

  Funksjonen er $f(x) = 3x + 5$. Sjekk med det andre punktet: $3 \cdot 5 + 5 = 20$.

  Vanlig feil: å bruke $y$-verdien til ett av punktene som $b$. $b$ er bare lik $y$ når $x = 0$.
- På del 1: les av punktene nøyaktig og vis utregningen av stigningstallet.

  På del 1 har du bare grafen på papir. Da må du velge punkter der linjen går nøyaktig gjennom et kryss i rutenettet, så avlesningen blir riktig. Velg gjerne punkter som ligger langt fra hverandre. Da betyr en liten avlesningsfeil mindre.

  Slik gjør du det: Finn to punkter der linjen treffer et kryss i rutenettet. Skriv koordinatene. Sett dem inn i formelen for stigningstall, og vis utregningen.

  Eksempel: Du leser av $(0, 40)$ og $(6, 10)$.

  $$a = \frac{10 - 40}{6 - 0} = \frac{-30}{6} = -5$$

  Linjen synker 5 for hver enhet bortover, og $f(x) = -5x + 40$.

  Vanlig feil: å telle ruter uten å se på skalaen på aksene. Én rute kan bety 2, 5 eller 10 enheter.
- Skriv tolkningen med enheter: «Prisen øker med 100 kroner per time.»

  Et stigningstall uten enhet sier lite. Skriv hva tallet betyr i situasjonen, med enhet og retning. Bruk ord som «øker med» eller «minker med», og «per time» eller «per år». Da viser du at du forstår modellen.

  Slik gjør du det: Finn enheten til $y$ og enheten til $x$. Enheten til $a$ er enheten til $y$ per enhet av $x$. Skriv en hel setning.

  Eksempel: $f(x) = -15x + 300$ er antall liter i tanken etter $x$ minutter. Tolkningen av $a$ er: «Vannmengden minker med 15 liter per minutt.» Tolkningen av $b$ er: «Tanken inneholder 300 liter når tappingen starter.»

  Vanlig feil: å bare skrive «$a = -15$». Det svarer ikke på hva tallet betyr.

## Eksamensoppgaver
### eksamen-1: Leie av kano
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 9
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING
- regel: stigningstall-gjennom-to-punkter, konstantledd, lineaer-funksjon

#### a)
Et kanoutleie tar en fast avgift og i tillegg en pris per time. Kari leide en kano i 3 timer og betalte 450 kroner. Per leide en kano i 7 timer og betalte 850 kroner.

Hvor stor er den faste avgiften, og hva er prisen per time?

##### Hint
De 4 ekstra timene til Per koster forskjellen i pris.

##### Løsning
$$\text{pris per time} = \frac{850 - 450}{7 - 3} = \frac{400}{4} = 100$$
$$\text{fast avgift} = 450 - 3 \cdot 100 = 150$$
Den faste avgiften er 150 kroner, og prisen per time er 100 kroner.

##### Svar
[fast avgift] tall: 150
[pris per time] tall: 100

#### b)
Sett opp en lineær modell for den totale prisen $K(x)$ når kanoen leies i $x$ timer.

##### Hint
Stigningstallet er prisen per time, og konstantleddet er den faste avgiften.

##### Løsning
$$K(x) = 100x + 150$$

##### Svar
uttrykk: 100x + 150

#### c)
Lise betalte 1150 kroner. Hvor mange timer leide hun kanoen?

##### Hint
Løs likningen $K(x) = 1150$.

##### Løsning
$$100x + 150 = 1150 \quad\Rightarrow\quad 100x = 1000 \quad\Rightarrow\quad x = 10$$
Lise leide kanoen i 10 timer.

##### Svar
tall: 10

### eksamen-2: Fotlengde og skostørrelse
- eksamen: 1P høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 5
- poeng: 3
- pdf: https://www.matematikk.net/res/eksamen/1P/eks/LK20/1P_H24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1P_2024_h%C3%B8st_LK20_L%C3%98SNING
- regel: stigningstall-gjennom-to-punkter, lineaer-funksjon

#### a)
Det er en lineær sammenheng mellom fotlengden $x$ cm og europeisk skostørrelse $y$. En fot på 22 cm har størrelse 35, og en fot på 28 cm har størrelse 44.

Bestem en formel for skostørrelsen $y$ uttrykt ved fotlengden $x$.

##### Hint
Finn stigningstallet fra de to punktene $(22, 35)$ og $(28, 44)$, og sett så inn ett av punktene.

##### Løsning
$$a = \frac{44 - 35}{28 - 22} = \frac{9}{6} = 1{,}5$$
$$35 = 1{,}5 \cdot 22 + b = 33 + b \quad\Rightarrow\quad b = 2$$
$$y = 1{,}5x + 2$$

##### Svar
uttrykk: 1,5x + 2

#### b)
Hvor lang fot har en person som bruker størrelse 41?

##### Hint
Sett $y = 41$ og løs for $x$.

##### Løsning
$$1{,}5x + 2 = 41 \quad\Rightarrow\quad 1{,}5x = 39 \quad\Rightarrow\quad x = 26$$
Foten er 26 cm lang.

##### Svar
tall: 26

## Øvingsoppgaver
### oving-1: Funksjonsverdi og nullpunkt
- nivå: lett
- regel: lineaer-funksjon, nullpunkt

#### a)
Funksjonen $f$ er gitt ved $f(x) = -2x + 5$. Finn $f(3)$ og nullpunktet til $f$.

##### Hint
Sett inn $x = 3$. For nullpunktet løser du $f(x) = 0$.

##### Løsning
$$f(3) = -2 \cdot 3 + 5 = -1$$
$$-2x + 5 = 0 \quad\Rightarrow\quad x = \frac{5}{2} = 2{,}5$$

##### Svar
[f(3)] tall: -1
[nullpunkt] tall: 2,5

## Flervalg
### flervalg-1
- regel: lineaer-funksjon

En tank inneholder 300 liter vann. Den tappes med 15 liter per minutt. Hvilken funksjon gir antall liter $f(x)$ etter $x$ minutter?

- [x] $f(x) = -15x + 300$
  Riktig. Startverdien er 300, og vannmengden minker med 15 liter per minutt, så $a = -15$.
- [ ] $f(x) = 15x + 300$
  Du har glemt minustegnet. Når tanken tappes, minker vannmengden, så stigningstallet er negativt.
- [ ] $f(x) = 300x - 15$
  Du har byttet om tallene. Endringen per minutt ganges med $x$, og startverdien står alene.
- [ ] $f(x) = -15x$
  Du har glemt startverdien. Ved $x = 0$ er det 300 liter i tanken.

### flervalg-2
- regel: stigningstall-gjennom-to-punkter

Finn stigningstallet til linja gjennom $(2, 11)$ og $(5, 20)$.

- [x] $3$
  Riktig. $a = \frac{20 - 11}{5 - 2} = \frac{9}{3} = 3$.
- [ ] $-3$
  Du har trukket fra i ulik rekkefølge i teller og nevner. Starter du med punkt 2 i telleren, må du også gjøre det i nevneren.
- [ ] $\frac{1}{3}$
  Du har delt endringen i $x$ på endringen i $y$. Stigningstallet er $\frac{y_2 - y_1}{x_2 - x_1}$.
- [ ] $9$
  Du har glemt å dele på endringen i $x$. $y$ øker med 9 når $x$ øker med 3.

### flervalg-3
- regel: stigningstall-gjennom-to-punkter

En linje går gjennom $(0, 40)$ og $(6, 10)$. Hva er stigningstallet?

- [x] $-5$
  Riktig. $a = \frac{10 - 40}{6 - 0} = \frac{-30}{6} = -5$.
- [ ] $5$
  Du har mistet minustegnet. $y$ minker fra 40 til 10, så stigningstallet er negativt.
- [ ] $-0{,}2$
  Du har delt endringen i $x$ på endringen i $y$. Riktig er $\frac{-30}{6}$.
- [ ] $-30$
  Du har glemt å dele på endringen i $x$, som er 6.

### flervalg-4
- regel: konstantledd

Prisen for å leie en kanohenger i $x$ timer er $K(x) = 200x + 800$ kroner. Hva betyr tallet 800?

- [x] En fast pris du betaler uansett hvor mange timer du leier
  Riktig. $b = K(0) = 800$. Det er den faste delen av prisen.
- [ ] Prisen øker med 800 kroner per time
  Du har tolket $b$ som en endring. Det er $a = 200$ som er prisen per time.
- [ ] Hvor mange timer du kan leie for 0 kroner
  Det ville vært nullpunktet. 800 er verdien av $K$ når $x = 0$.
- [ ] Prisen for å leie i 4 timer
  4 timer koster $200 \cdot 4 + 800 = 1600$ kroner. 800 er prisen ved $x = 0$.

### flervalg-5
- regel: konstantledd

En linje har stigningstallet $3$ og går gjennom punktet $(2, 11)$. Hva er konstantleddet $b$?

- [x] $5$
  Riktig. $11 = 3 \cdot 2 + b$, så $b = 11 - 6 = 5$.
- [ ] $11$
  Du har brukt $y$-verdien til punktet som $b$. $b$ er bare lik $y$ når $x = 0$.
- [ ] $17$
  Du har lagt til $3 \cdot 2$ i stedet for å trekke fra. $b = 11 - 3 \cdot 2$.
- [ ] $8$
  Du har trukket fra bare stigningstallet. Du må trekke fra $a \cdot x = 3 \cdot 2 = 6$.

### flervalg-6
- regel: nullpunkt

Finn nullpunktet til $f(x) = -4x + 20$.

- [x] $x = 5$
  Riktig. $-4x + 20 = 0$ gir $x = -\frac{20}{-4} = 5$. Sjekk: $f(5) = -20 + 20 = 0$.
- [ ] $x = -5$
  Du har mistet et minustegn. Sett inn for å sjekke: $f(-5) = 20 + 20 = 40$, ikke 0.
- [ ] $x = 20$
  20 er konstantleddet, der linja krysser $y$-aksen. Nullpunktet er der linja krysser $x$-aksen.
- [ ] $x = 0{,}2$
  Du har delt $a$ på $b$. Nullpunktet er $x = -\frac{b}{a} = -\frac{20}{-4}$.

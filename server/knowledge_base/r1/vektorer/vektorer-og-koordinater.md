---
tittel: Vektorer på koordinatform
rekkefølge: 1
---
På koordinatform skriver vi en vektor som $[x, y]$. Da blir sum, differanse, lengde og parallellitet ren regning med tall.

## Regler
- **Vektor mellom to punkter**: $$\overrightarrow{AB} = \left[x_B - x_A,\; y_B - y_A\right]$$

  Vektoren $\overrightarrow{AB}$ forteller hvor langt du må gå i $x$-retning og i $y$-retning for å komme fra $A$ til $B$. Derfor regner du «slutt minus start» for hver koordinat. Vektoren $\overrightarrow{BA}$ har motsatt retning, og koordinatene får motsatt fortegn.

  Eksempel: $A(-1, -2)$ og $B(3, 2)$ gir

  $$\overrightarrow{AB} = [3 - (-1),\; 2 - (-2)] = [4, 4] \qquad \overrightarrow{BA} = [-4, -4]$$

  Vanlig feil: å regne «start minus slutt». Da peker vektoren feil vei. Pass også på minustegnene når koordinatene er negative.
- **Lengde**: $$\left|[x, y]\right| = \sqrt{x^2 + y^2}$$

  Koordinatene $x$ og $y$ er katetene i en rettvinklet trekant, og vektoren er hypotenusen. Lengden følger derfor av Pytagoras. Avstanden mellom to punkter $A$ og $B$ er lengden av $\overrightarrow{AB}$.

  Eksempel:

  $$\left|[3, 4]\right| = \sqrt{9 + 16} = 5 \qquad \left|[-2, 6]\right| = \sqrt{4 + 36} = \sqrt{40} = 2\sqrt{10}$$

  Vanlig feil: å skrive $(-2)^2 = -4$. Kvadratet er alltid positivt. En annen feil er å regne $\sqrt{x + y}$ eller $x + y$.
- **Sum og multiplikasjon med tall**: $$[x_1, y_1] + [x_2, y_2] = [x_1 + x_2,\; y_1 + y_2] \qquad t \cdot [x, y] = [tx,\; ty]$$

  Du regner koordinat for koordinat. Geometrisk betyr $\vec{u} + \vec{v}$ at du først går $\vec{u}$ og så $\vec{v}$, med starten på $\vec{v}$ i enden av $\vec{u}$. $t \cdot \vec{v}$ har samme retning som $\vec{v}$ når $t > 0$, og motsatt retning når $t < 0$. Lengden blir ganget med $|t|$.

  Eksempel: $\vec{u} = [1, 3]$ og $\vec{v} = [-2, 5]$ gir

  $$\vec{u} + \vec{v} = [-1, 8] \qquad 3\vec{u} - \vec{v} = [3 + 2,\; 9 - 5] = [5, 4]$$

  Vanlig feil: å gange bare den ene koordinaten med tallet, eller å glemme å bytte fortegn på begge koordinatene når du trekker fra.
- **Parallelle vektorer** ($\vec{v} \neq \vec{0}$): $$\vec{u} \parallel \vec{v} \;\Leftrightarrow\; \vec{u} = t\,\vec{v} \text{ for et tall } t$$

  To vektorer er parallelle når de har samme eller motsatt retning. Da er den ene et tall ganger den andre. Finn $t$ fra den ene koordinaten, og sjekk at den samme $t$ passer for den andre. En annen test er $x_1 y_2 - x_2 y_1 = 0$.

  Eksempel: $[6, -4] = -2 \cdot [-3, 2]$, så $[6, -4]$ og $[-3, 2]$ er parallelle, med motsatt retning. For $[6, -4]$ og $[3, 1]$ gir $x$-koordinatene $t = 2$, men $2 \cdot 1 = 2 \neq -4$. De er ikke parallelle.

  Vanlig feil: å konkludere ut fra bare den ene koordinaten.
- **Vektorkjede**: $$\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{BC} \qquad \overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA}$$

  Går du fra $A$ til $B$ og så fra $B$ til $C$, har du gått fra $A$ til $C$. I en kjede må hver vektor starte der den forrige slutter. Den andre formelen får du fra kjeden $\overrightarrow{OA} + \overrightarrow{AB} = \overrightarrow{OB}$.

  Eksempel: $\overrightarrow{OA} = [1, 2]$ og $\overrightarrow{OB} = [5, -1]$ gir

  $$\overrightarrow{AB} = [5 - 1,\; -1 - 2] = [4, -3]$$

  Kjeden kan være lang: $\overrightarrow{AD} = \overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD}$.

  Vanlig feil: å skrive $\overrightarrow{AB} = \overrightarrow{OA} - \overrightarrow{OB}$, eller å lage en kjede som hopper, som $\overrightarrow{AB} + \overrightarrow{CD}$.

## Nøkkelpunkter
- En vektor kan flyttes. Det er bare lengden og retningen som teller.

  En vektor har ingen fast plass i planet. Pilen fra $(0, 0)$ til $(3, 4)$ og pilen fra $(2, 1)$ til $(5, 5)$ er den samme vektoren $[3, 4]$. Dette er nyttig i figurer der to sider er like lange og parallelle.

  Eksempel: I parallellogrammet $ABCD$ er $A(1, 1)$, $B(4, 2)$ og $D(2, 4)$. Siden $\overrightarrow{DC} = \overrightarrow{AB} = [3, 1]$, er

  $$C = (2 + 3,\; 4 + 1) = (5, 5)$$

  Vanlig feil: å bruke $\overrightarrow{CD}$ i stedet for $\overrightarrow{DC}$. Retningen må stemme.
- Tre punkter ligger på en rett linje når $\overrightarrow{AB} \parallel \overrightarrow{AC}$.

  Begge vektorene starter i $A$. Er de parallelle, peker de langs den samme linjen gjennom $A$. Da ligger $B$ og $C$ på den linjen.

  Slik gjør du det: regn ut $\overrightarrow{AB}$ og $\overrightarrow{AC}$, og undersøk om den ene er et tall ganger den andre.

  Eksempel: $A(1, 2)$, $B(3, 5)$ og $C(7, 11)$. $\overrightarrow{AB} = [2, 3]$ og $\overrightarrow{AC} = [6, 9] = 3 \cdot [2, 3]$. Punktene ligger på en rett linje. Med $C(7, 10)$ blir $\overrightarrow{AC} = [6, 8]$, og da passer ikke $t = 3$ for $y$-koordinaten.

  Vanlig feil: å sammenligne to vektorer uten felles punkt, som $\overrightarrow{AB}$ og $\overrightarrow{CD}$. De kan være parallelle uten at punktene ligger på samme linje.
- Uttrykk vektorer ved to gitte vektorer $\vec{a}$ og $\vec{b}$ med en vektorkjede via punkter du kjenner.

  Når $\vec{a}$ og $\vec{b}$ er gitt, kan du uttrykke andre vektorer i figuren som summer av multipler av dem. Lag en kjede fra start til slutt via punkter der du kjenner vektorene.

  Slik gjør du det: skriv vektoren som en kjede, gjerne via $O$. Bytt ut hver del med $\vec{a}$, $\vec{b}$ eller et multiplum. Gå du en vektor baklengs, får den minustegn.

  Eksempel: I trekanten $OAB$ er $\vec{a} = \overrightarrow{OA}$ og $\vec{b} = \overrightarrow{OB}$, og $M$ er midtpunktet på $AB$:

  $$\overrightarrow{OM} = \overrightarrow{OA} + \frac{1}{2}\overrightarrow{AB} = \vec{a} + \frac{1}{2}\left(\vec{b} - \vec{a}\right) = \frac{1}{2}\vec{a} + \frac{1}{2}\vec{b}$$

  Vanlig feil: å glemme minustegnet når du går baklengs, for eksempel $\overrightarrow{AO} = -\vec{a}$.
- Skriv eksakte lengder: $\sqrt{20} = 2\sqrt{5}$.

  På del 1 skal svaret være eksakt, ikke et avrundet desimaltall. Forenkle roten ved å finne den største kvadratfaktoren under rottegnet, og trekk den ut: $\sqrt{4 \cdot 5} = \sqrt{4} \cdot \sqrt{5} = 2\sqrt{5}$.

  Eksempel:

  $$\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2} \qquad \sqrt{72} = \sqrt{36 \cdot 2} = 6\sqrt{2}$$

  Vanlig feil: å dele opp en sum under rottegnet. $\sqrt{16 + 4}$ er $\sqrt{20} = 2\sqrt{5}$, ikke $4 + 2 = 6$.

## Eksamensoppgaver
### eksamen-1: Vektorer i en trekant
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 8
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING
- regel: vektorkjede, parallelle-vektorer, lengde

#### a)
I trekanten $OAB$ ligger $P$ på $OA$ slik at $OP$ er $\frac{3}{4}$ av $OA$, og $R$ ligger på $OB$ slik at $OR$ er $\frac{3}{4}$ av $OB$. La $\vec{a} = \overrightarrow{OA}$ og $\vec{b} = \overrightarrow{OB}$. Uttrykk $\overrightarrow{AB}$ og $\overrightarrow{PR}$ ved $\vec{a}$ og $\vec{b}$.

##### Hint
Gå via $O$: $\overrightarrow{PR} = \overrightarrow{PO} + \overrightarrow{OR}$.

##### Løsning
$$\overrightarrow{AB} = \overrightarrow{AO} + \overrightarrow{OB} = \vec{b} - \vec{a}$$
$$\overrightarrow{PR} = \overrightarrow{PO} + \overrightarrow{OR} = -\frac{3}{4}\vec{a} + \frac{3}{4}\vec{b} = \frac{3}{4}\left(\vec{b} - \vec{a}\right)$$

##### Svar
[AB] uttrykk: b - a
[PR] uttrykk: (3/4)(b - a)

#### b)
Vis at $\overrightarrow{AB} \parallel \overrightarrow{PR}$.

##### Hint
Sammenlign uttrykkene fra a.

##### Løsning
$$\overrightarrow{PR} = \frac{3}{4}\overrightarrow{AB}$$
Den ene vektoren er et tall ganger den andre, så de er parallelle.

#### c)
Hvor lang er $AB$ dersom $\left|\overrightarrow{PR}\right| = \frac{3\sqrt{2}}{4}$?

##### Hint
$\left|\overrightarrow{AB}\right| = \frac{4}{3}\left|\overrightarrow{PR}\right|$.

##### Løsning
$$\left|\overrightarrow{AB}\right| = \frac{4}{3} \cdot \frac{3\sqrt{2}}{4} = \sqrt{2}$$

##### Svar
uttrykk: sqrt(2)

### eksamen-2: Posisjoner på en basketballbane
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: vektor-mellom-to-punkter, lengde, parallelle-vektorer

#### a)
I et koordinatsystem over en basketballbane står Jonas i $J(0, 0)$, Nora i $N(-2, 1)$ og Ali i $A(2, 3)$. Enheten er meter. Hvor langt er det mellom Nora og Ali? Gi svaret eksakt.

##### Hint
Regn ut $\left|\overrightarrow{NA}\right|$.

##### Løsning
$$\overrightarrow{NA} = [2 - (-2),\; 3 - 1] = [4, 2]$$
$$\left|\overrightarrow{NA}\right| = \sqrt{16 + 4} = \sqrt{20} = 2\sqrt{5}$$
Det er $2\sqrt{5}$ meter mellom dem.

##### Svar
uttrykk: 2sqrt(5)

#### b)
En ball ligger i punktet $(-3, a)$. Vektoren fra Jonas til ballen er parallell med vektoren fra Nora til Ali. Bestem $a$.

##### Hint
Sett $[-3, a] = t \cdot [4, 2]$ og finn $t$ fra førstekoordinaten.

##### Løsning
$$-3 = 4t \quad\Rightarrow\quad t = -\frac{3}{4}$$
$$a = 2t = -\frac{3}{2}$$

##### Svar
tall: -1,5

## Øvingsoppgaver
### oving-1: Regn med koordinater
- nivå: lett
- regel: sum-og-multiplikasjon-med-tall, lengde

#### a)
$\vec{a} = [2, -1]$ og $\vec{b} = [3, 4]$. Regn ut $\vec{a} + 2\vec{b}$ og $\left|\vec{b}\right|$.

##### Hint
Gang hver koordinat i $\vec{b}$ med 2 før du legger sammen.

##### Løsning
$$\vec{a} + 2\vec{b} = [2 + 6,\; -1 + 8] = [8, 7] \qquad \left|\vec{b}\right| = \sqrt{9 + 16} = 5$$

##### Svar
[a + 2b, x-koordinat] tall: 8
[a + 2b, y-koordinat] tall: 7
[lengden av b] tall: 5

### oving-2: Parallelle vektorer med parameter
- nivå: middels
- regel: parallelle-vektorer

#### a)
Bestem $t$ slik at $[t, 2]$ og $[3, t - 1]$ er parallelle.

##### Hint
To vektorer $[x_1, y_1]$ og $[x_2, y_2]$ er parallelle når $x_1 y_2 - x_2 y_1 = 0$.

##### Løsning
$$t(t - 1) - 3 \cdot 2 = 0 \quad\Rightarrow\quad t^2 - t - 6 = 0 \quad\Rightarrow\quad t = 3 \;\text{eller}\; t = -2$$

##### Svar
løsninger: 3; -2

## Flervalg
### flervalg-1
- regel: vektor-mellom-to-punkter

Gitt $A(1, -2)$ og $B(4, 3)$. Hva er $\overrightarrow{AB}$?

- [x] $[3, 5]$
  Riktig. Slutt minus start: $[4 - 1,\; 3 - (-2)] = [3, 5]$.
- [ ] $[-3, -5]$
  Du har regnet start minus slutt. Det er $\overrightarrow{BA}$, som peker motsatt vei.
- [ ] $[3, 1]$
  Fortegnsfeil i andrekoordinaten. $3 - (-2) = 3 + 2 = 5$.
- [ ] $[5, 1]$
  Du har lagt sammen koordinatene. En vektor fra $A$ til $B$ er differansen $B - A$.

### flervalg-2
- regel: lengde

Hva er lengden av $[-3, 4]$?

- [x] $5$
  Riktig. $\sqrt{(-3)^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5$.
- [ ] $\sqrt{7}$
  Du har regnet $(-3)^2 = -9$. Kvadratet er alltid positivt: $(-3)^2 = 9$.
- [ ] $1$
  Du har lagt sammen koordinatene, $-3 + 4$. Lengden er $\sqrt{x^2 + y^2}$.
- [ ] $7$
  Du har lagt sammen tallverdiene, $3 + 4$. Lengden er $\sqrt{3^2 + 4^2} = 5$.

### flervalg-3
- regel: sum-og-multiplikasjon-med-tall

Regn ut $2[1, -3] - [4, -2]$.

- [x] $[-2, -4]$
  Riktig. $2[1, -3] = [2, -6]$, og $[2 - 4,\; -6 - (-2)] = [-2, -4]$.
- [ ] $[-2, -8]$
  Du har glemt å bytte fortegn på andrekoordinaten når du trakk fra. $-6 - (-2) = -6 + 2 = -4$.
- [ ] $[-2, -1]$
  Du har ganget bare førstekoordinaten med 2. $2[1, -3] = [2, -6]$.
- [ ] $[6, -8]$
  Du har lagt sammen i stedet for å trekke fra.

### flervalg-4
- regel: parallelle-vektorer

For hvilken $k$ er $[6, k]$ parallell med $[2, -3]$?

- [x] $k = -9$
  Riktig. $[6, k] = t[2, -3]$ gir $t = 3$ fra førstekoordinaten, og da er $k = 3 \cdot (-3) = -9$.
- [ ] $k = 9$
  Fortegnsfeil. $t = 3$ og $k = t \cdot (-3) = -9$.
- [ ] $k = -1$
  Du har delt i stedet for å gange. $t = 3$, så $k = 3 \cdot (-3)$, ikke $\frac{-3}{3}$.
- [ ] Ingen $k$, fordi $6 \neq 2$.
  Du har konkludert ut fra bare den ene koordinaten. Parallelle vektorer trenger ikke være like, bare $[6, k] = t[2, -3]$ for et tall $t$.

### flervalg-5
- regel: vektorkjede

La $\vec{a} = \overrightarrow{OA}$ og $\vec{b} = \overrightarrow{OB}$. Hva er $\overrightarrow{AB}$?

- [x] $\vec{b} - \vec{a}$
  Riktig. $\overrightarrow{AB} = \overrightarrow{AO} + \overrightarrow{OB} = -\vec{a} + \vec{b}$.
- [ ] $\vec{a} - \vec{b}$
  Det er $\overrightarrow{BA}$. Regelen er $\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA}$, slutt minus start.
- [ ] $\vec{a} + \vec{b}$
  Du har glemt minustegnet når du går baklengs fra $A$ til $O$. $\overrightarrow{AO} = -\vec{a}$.
- [ ] $-\vec{a} - \vec{b}$
  Fra $O$ til $B$ går du forlengs, så $\overrightarrow{OB} = +\vec{b}$. Bare $\overrightarrow{AO} = -\vec{a}$ får minus.

### flervalg-6
- regel: parallelle-vektorer

Ligger $A(1, 1)$, $B(3, 2)$ og $C(7, 4)$ på en rett linje?

- [x] Ja, fordi $\overrightarrow{AC} = 3\,\overrightarrow{AB}$.
  Riktig. $\overrightarrow{AB} = [2, 1]$ og $\overrightarrow{AC} = [6, 3] = 3[2, 1]$. Vektorene er parallelle og har felles punkt $A$.
- [ ] Nei, fordi $\overrightarrow{AB} \neq \overrightarrow{AC}$.
  Vektorene trenger ikke være like, bare parallelle. $[6, 3] = 3[2, 1]$.
- [ ] Nei, fordi $\left|\overrightarrow{AB}\right| \neq \left|\overrightarrow{AC}\right|$.
  Parallelle vektorer kan ha ulik lengde. Det som teller, er at den ene er et tall ganger den andre.
- [ ] Det kan bare avgjøres ved å tegne punktene.
  Du kan regne det ut. Sjekk om $\overrightarrow{AC} = t\,\overrightarrow{AB}$ for et tall $t$.

### flervalg-7
- regel: lengde

Hva er den eksakte lengden av $[4, -2]$?

- [x] $2\sqrt{5}$
  Riktig. $\sqrt{4^2 + (-2)^2} = \sqrt{16 + 4} = \sqrt{20} = \sqrt{4 \cdot 5} = 2\sqrt{5}$.
- [ ] $6$
  Du har delt opp summen under rottegnet, $\sqrt{16} + \sqrt{4}$. Det er ikke lov: $\sqrt{16 + 4} = \sqrt{20}$.
- [ ] $2\sqrt{3}$
  Du har regnet $(-2)^2 = -4$ og fått $\sqrt{12}$. Kvadratet er positivt: $(-2)^2 = 4$.
- [ ] $\sqrt{2}$
  Du har lagt sammen koordinatene under rota, $\sqrt{4 - 2}$. Koordinatene skal kvadreres først.

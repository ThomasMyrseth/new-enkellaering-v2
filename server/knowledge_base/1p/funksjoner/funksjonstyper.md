---
tittel: Ulike typer funksjoner
rekkefølge: 2
---
I 1P møter du lineære funksjoner, eksponentialfunksjoner, omvendt proporsjonale funksjoner, andregradsfunksjoner og potensfunksjoner. Hver type passer til en bestemt type situasjon.

## Regler
- **Lineær** (fast endring per enhet): $$f(x) = ax + b$$

  En lineær funksjon øker eller minker med like mye hver gang $x$ øker med 1. Tallet $a$ er denne faste endringen, og $b$ er verdien når $x = 0$. Grafen er en rett linje.

  Bruk en lineær funksjon når noe har en fast del og et fast tillegg per enhet, for eksempel en taxitur, et abonnement eller en tank som tømmes med jevn fart.

  Eksempel: Et strømabonnement koster 49 kroner i måneden pluss $1{,}20$ kroner per kWh.

  $$f(x) = 1{,}2x + 49$$

  Bruker du 500 kWh, blir regningen $1{,}2 \cdot 500 + 49 = 649$ kroner.

  Vanlig feil: å bruke en lineær funksjon når endringen er en fast prosent. Da er det en eksponentialfunksjon.
- **Eksponentialfunksjon** (fast prosentvis endring): $$f(x) = a \cdot b^x$$

  I en eksponentialfunksjon endres verdien med samme prosent hver gang $x$ øker med 1. $a$ er startverdien, altså $f(0)$. $b$ er vekstfaktoren. Funksjonen er den samme som regelen $K_n = K_0 \cdot V^n$ fra prosentregningen, bare skrevet som en funksjon.

  Eksempel: En bil koster 350 000 kroner og taper 12 % av verdien hvert år.

  $$f(x) = 350\,000 \cdot 0{,}88^x$$

  Etter 3 år er verdien $f(3) \approx 238\,515$ kroner.

  Vanlig feil: å bruke prosenten som $b$. For 12 % nedgang er $b = 0{,}88$, ikke $0{,}12$ eller 12.
- **Omvendt proporsjonal**: $$f(x) = \frac{k}{x}$$

  Funksjonen passer når et fast tall $k$ deles på $x$. Da er $x \cdot f(x) = k$ for alle $x$. Når $x$ dobles, halveres funksjonsverdien. Grafen er en hyperbel som synker raskt først og så flater ut.

  Bruk den for en fast sum som deles på flere, en fast strekning med ulik fart, eller en fast jobb med ulikt antall arbeidere.

  Eksempel: En klasse leier en buss for 6000 kroner. Prisen per elev er

  $$f(x) = \frac{6000}{x}$$

  Med 24 elever betaler hver $\frac{6000}{24} = 250$ kroner. Med 30 elever betaler hver 200 kroner.

  Vanlig feil: å tegne grafen som en rett linje som synker. Den er krum, og den treffer aldri aksene.
- **Andregradsfunksjon**: $$f(x) = ax^2 + bx + c$$

  En andregradsfunksjon har et ledd med $x^2$. Grafen er en parabel. Er $a$ negativ, har parabelen et toppunkt og ser ut som en bue. Er $a$ positiv, har den et bunnpunkt. $c$ er verdien når $x = 0$.

  Andregradsfunksjoner passer når noe først øker og så avtar, eller omvendt. Eksempler er høyden til en ball som kastes, eller arealet av et område med fast gjerdelengde.

  Eksempel: En ball kastes, og høyden i meter etter $x$ sekunder er

  $$h(x) = -5x^2 + 10x + 1$$

  Etter 1 sekund er høyden $h(1) = -5 + 10 + 1 = 6$ meter. Det er toppunktet, altså den største høyden.

  Vanlig feil: å lese fortegnet til $a$ feil. $-5x^2$ har $a = -5$, så grafen har et toppunkt.
- **Potensfunksjon**: $$f(x) = a \cdot x^b$$

  I en potensfunksjon står $x$ i grunntallet, og eksponenten $b$ er et fast tall. Det er motsatt av en eksponentialfunksjon, der $x$ står i eksponenten. Med $b = 2$ vokser funksjonen som et areal, og med $b = 3$ som et volum.

  Eksempel: Volumet av en kube med kant $x$ dm er

  $$V(x) = x^3$$

  Her er $a = 1$ og $b = 3$. Dobles kanten fra 2 til 4 dm, går volumet fra 8 til 64 liter. Det er 8 ganger så mye.

  Vanlig feil: å blande $x^2$ og $2^x$. $x^2$ er en potensfunksjon, mens $2^x$ er en eksponentialfunksjon. For $x = 10$ er $x^2 = 100$, men $2^x = 1024$.

## Nøkkelpunkter
- Lineær: grafen er en rett linje. Eksponentiell: grafen krummer, og verdien endres med samme prosent per steg.

  En lineær funksjon endres med like mye for hvert steg. Derfor er grafen rett. En eksponentialfunksjon endres med samme prosent. Prosenten regnes av en verdi som stadig blir større, så økningen blir større og større. Derfor krummer grafen.

  Slik ser du forskjellen i en tabell: Regn ut differansen mellom hver verdi og den neste. Er differansene like, er det lineært. Del så hver verdi på den forrige. Er forholdene like, er det eksponentielt.

  Eksempel: Tabell A har verdiene 100, 120, 140, 160. Differansene er 20 hver gang, så den er lineær. Tabell B har verdiene 100, 120, 144 og $172{,}8$.

  $$\frac{120}{100} = 1{,}2 \qquad \frac{144}{120} = 1{,}2 \qquad \frac{172{,}8}{144} = 1{,}2$$

  Tabell B er eksponentiell med vekstfaktor $1{,}2$.

  Vanlig feil: å kalle en krum graf eksponentiell uten å sjekke. Andregradsfunksjoner krummer også.
- I $a \cdot b^x$ er $a$ startverdien og $b$ vekstfaktoren. $b > 1$ gir vekst, og $0 < b < 1$ gir nedgang.

  Setter du inn $x = 0$, blir $b^0 = 1$, og $f(0) = a$. Derfor er $a$ startverdien. For hver økning på 1 i $x$ blir verdien ganget med $b$ én gang til. Derfor er $b$ vekstfaktoren.

  Er $b > 1$, blir verdien større for hvert steg. Er $0 < b < 1$, blir den mindre. Er $b = 1$, skjer ingen endring.

  Eksempel: $f(x) = 2500 \cdot 0{,}94^x$ viser en nedgang, fordi $0{,}94 < 1$. Startverdien er 2500. Vekstfaktoren gir $1 - 0{,}94 = 0{,}06$, altså 6 % nedgang per steg.

  Vanlig feil: å tro at $b = 0{,}94$ betyr 94 % nedgang. Det betyr at 94 % blir igjen for hvert steg.
- Andregradsfunksjoner har et toppunkt eller et bunnpunkt. De dukker ofte opp i oppgaver om største areal eller volum.

  Grafen til en andregradsfunksjon er en parabel, og den snur i ett punkt. Er $a < 0$, er dette et toppunkt, og det gir den største verdien. Er $a > 0$, er det et bunnpunkt, og det gir den minste verdien.

  Areal og volum gir ofte andregradsfunksjoner, fordi du ganger to lengder som begge avhenger av $x$.

  Slik gjør du det: Sett opp funksjonen for arealet. Tegn grafen i GeoGebra i definisjonsområdet. Finn toppunktet med Ekstremalpunkt.

  Eksempel: Du har 40 m gjerde og vil gjerde inn et rektangel. Er den ene siden $x$ meter, er den andre $20 - x$ meter. Arealet er

  $$A(x) = x \cdot (20 - x) = -x^2 + 20x$$

  Toppunktet er $(10, 100)$. Et kvadrat med side 10 m gir størst areal, $100 \text{ m}^2$.

  Vanlig feil: å glemme definisjonsområdet. Her må $x$ ligge mellom 0 og 20, ellers blir en av sidene negativ.
- En utvikling kan være eksponentiell i én periode og lineær i en annen. Da bruker du ulike funksjoner på hvert intervall og tegner dem i samme koordinatsystem.

  Virkeligheten følger ikke alltid én formel. Et folketall kan vokse med fast prosent i noen år og så med et fast antall. Da lager du én funksjon for hver periode, og hver funksjon gjelder bare på sitt intervall.

  Slik gjør du det: Del tiden i intervaller. Finn riktig funksjonstype for hvert intervall. Bruk sluttverdien fra det første intervallet som startverdi i det neste. Tegn begge funksjonene i samme koordinatsystem, hver på sitt intervall.

  Eksempel: En by har 20 000 innbyggere. Folketallet øker med 3 % per år i 5 år, og deretter med 400 per år.

  $$f(x) = 20\,000 \cdot 1{,}03^x, \quad 0 \leq x \leq 5$$

  Etter 5 år er folketallet $f(5) \approx 23\,185$. Den neste funksjonen starter der:

  $$g(x) = 23\,185 + 400 \cdot (x - 5), \quad x > 5$$

  Vanlig feil: å starte den andre funksjonen på den opprinnelige startverdien. Da får grafen et hopp.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-2: Velg riktig funksjonstype
- nivå: middels
- regel: omvendt-proporsjonal, eksponentialfunksjon, lineaer

#### a)
Hvilken type funksjon passer til hver situasjon? Sett opp et funksjonsuttrykk.

- A: 2000 kroner skal deles likt på $x$ personer. $f(x)$ er beløpet per person.
- B: En bestand på 300 dyr øker med 5 % hvert år. $g(x)$ er antall dyr etter $x$ år.
- C: En taxi koster 60 kroner i startpris og 15 kroner per kilometer. $h(x)$ er prisen for $x$ km.

##### Hint
Fast sum som deles: omvendt proporsjonal. Fast prosent: eksponentiell. Fast tillegg per enhet: lineær.

##### Løsning
- A: Omvendt proporsjonal: $f(x) = \frac{2000}{x}$
- B: Eksponentialfunksjon: $g(x) = 300 \cdot 1{,}05^x$
- C: Lineær: $h(x) = 15x + 60$

##### Svar
[A] uttrykk: 2000/x
[B] uttrykk: 300 * 1,05^x
[C] uttrykk: 15x + 60

## Flervalg
### flervalg-1
- regel: eksponentialfunksjon

En bestand på 500 fisk minker med 12 % hvert år. Hvilken funksjon gir antall fisk etter $x$ år?

- [x] $f(x) = 500 \cdot 0{,}88^x$
  Riktig. Startverdien er 500, og vekstfaktoren for 12 % nedgang er $1 - 0{,}12 = 0{,}88$.
- [ ] $f(x) = 500 \cdot 0{,}12^x$
  Du har brukt prosenten som $b$. $0{,}12$ er delen som forsvinner. Delen som blir igjen, er $0{,}88$.
- [ ] $f(x) = 500 - 60x$
  Det er en lineær modell der bestanden minker med 60 fisk hvert år. Fast prosent per år gir en eksponentialfunksjon.
- [ ] $f(x) = 500 \cdot 12^x$
  $b = 12$ betyr at bestanden blir tolv ganger så stor hvert år. For 12 % nedgang er $b = 0{,}88$.

### flervalg-2
- regel: eksponentialfunksjon, lineaer

Tabellen viser $x = 0, 1, 2, 3$ og $y = 100, 120, 144, 172{,}8$. Hvilken funksjonstype passer?

- [x] Eksponentialfunksjon
  Riktig. $\frac{120}{100} = \frac{144}{120} = \frac{172{,}8}{144} = 1{,}2$. Fast vekstfaktor gir $y = 100 \cdot 1{,}2^x$.
- [ ] Lineær funksjon
  Differansene er 20, 24 og $28{,}8$, så de er ikke like. En lineær funksjon øker med like mye hver gang.
- [ ] Omvendt proporsjonal funksjon
  $y$ øker når $x$ øker. Ved omvendt proporsjonalitet synker $y$, og $x \cdot y$ er fast.
- [ ] Andregradsfunksjon
  Grafen krummer, men det gjør også andregradsfunksjoner. Her er forholdet mellom to naboverdier fast, og det kjennetegner en eksponentialfunksjon.

### flervalg-3
- regel: omvendt-proporsjonal

6000 kroner skal deles likt på $x$ personer. Hvilken funksjon gir beløpet per person?

- [x] $f(x) = \frac{6000}{x}$
  Riktig. Produktet av antall personer og beløpet per person er alltid 6000.
- [ ] $f(x) = 6000x$
  Da øker beløpet per person når flere deler. Flere personer gir mindre til hver.
- [ ] $f(x) = 6000 - x$
  Da minker beløpet med 1 krone per person. Beløpet skal deles, så du må dele på $x$.
- [ ] $f(x) = \frac{x}{6000}$
  Du har delt feil vei. Med 2 personer skal hver få 3000 kroner, ikke $\frac{2}{6000}$.

### flervalg-4
- regel: andregradsfunksjon

Hva slags ekstremalpunkt har grafen til $h(x) = -5x^2 + 10x + 1$?

- [x] Et toppunkt, fordi $a = -5$ er negativ
  Riktig. Når tallet foran $x^2$ er negativt, vender parabelen ned og har et toppunkt.
- [ ] Et bunnpunkt, fordi $c = 1$ er positiv
  $c$ sier bare hvor grafen krysser $y$-aksen. Det er fortegnet til $a$ som avgjør.
- [ ] Et bunnpunkt, fordi $b = 10$ er positiv
  Det er fortegnet til $a$, tallet foran $x^2$, som avgjør om grafen har toppunkt eller bunnpunkt.
- [ ] Ingen, fordi grafen er en rett linje
  Leddet $-5x^2$ gjør grafen til en parabel, ikke en rett linje.

### flervalg-5
- regel: potensfunksjon

Hvilken av funksjonene er en potensfunksjon?

- [x] $V(x) = x^3$
  Riktig. Den har formen $a \cdot x^b$ med $a = 1$ og $b = 3$.
- [ ] $f(x) = 3^x$
  Her står $x$ i eksponenten. Det er en eksponentialfunksjon.
- [ ] $g(x) = 3x + 1$
  Det er en lineær funksjon, og den har et konstantledd.
- [ ] $h(x) = 3x^2 + x$
  Det er en andregradsfunksjon med to ledd. En potensfunksjon har bare ett ledd, $a \cdot x^b$.

### flervalg-6
- regel: potensfunksjon, eksponentialfunksjon

$f(x) = x^2$ og $g(x) = 2^x$. Hva er $f(10)$ og $g(10)$?

- [x] $f(10) = 100$ og $g(10) = 1024$
  Riktig. $10^2 = 100$, og $2^{10} = 1024$.
- [ ] $f(10) = 1024$ og $g(10) = 100$
  Du har blandet $x^2$ og $2^x$. I $x^2$ er $x$ grunntallet, i $2^x$ er $x$ eksponenten.
- [ ] $f(10) = 20$ og $g(10) = 20$
  Du har ganget med 2 i begge. $10^2 = 10 \cdot 10$, og $2^{10}$ er ti totall ganget sammen.
- [ ] $f(10) = 100$ og $g(10) = 20$
  $f(10)$ er riktig, men $2^{10}$ er ikke $2 \cdot 10$. Det er $2 \cdot 2 \cdot \ldots \cdot 2$ med ti faktorer.

### flervalg-7
- regel: lineaer

Strømprisen er 49 kroner i fastbeløp per måned og $1{,}2$ kroner per kWh. Hvilken funksjon gir prisen for $x$ kWh?

- [x] $f(x) = 1{,}2x + 49$
  Riktig. Fast endring per kWh gir en lineær funksjon. $1{,}2$ ganges med $x$, og fastbeløpet står alene.
- [ ] $f(x) = 49x + 1{,}2$
  Du har byttet om tallene. Det er prisen per kWh som ganges med $x$.
- [ ] $f(x) = 49 \cdot 1{,}2^x$
  Det er en eksponentialfunksjon, der prisen øker med 20 % per kWh. Her øker prisen med fast beløp, $1{,}2$ kroner.
- [ ] $f(x) = 50{,}2x$
  Fastbeløpet betales én gang, ikke for hver kWh.

---
tittel: Optimering med modeller
rekkefølge: 2
---
Mange praktiske spørsmål handler om størst eller minst mulig: areal, overflate, utslipp. Da setter vi opp en funksjon av én variabel og finner topp- eller bunnpunktet, grafisk eller med derivasjon.

## Regler
- **Fra to variabler til én**: $$\text{bruk betingelsen (for eksempel fast gjerdelengde eller volum) til å uttrykke den ene variabelen ved den andre}$$

  En størrelse som areal eller volum avhenger ofte av to mål. Men målene er bundet sammen av en betingelse, for eksempel at du bare har 120 m gjerde. Løser du betingelsen for den ene variabelen og setter inn, får du en funksjon av én variabel. Den kan du tegne, derivere og finne topp- eller bunnpunktet til.

  Fremgangsmåte:

  1. Skriv formelen for størrelsen som skal optimeres, for eksempel $A = L \cdot b$.
  2. Skriv betingelsen som en likning, for eksempel $L + 2b = 120$.
  3. Løs betingelsen for den ene variabelen: $L = 120 - 2b$.
  4. Sett inn i formelen: $A(b) = b(120 - 2b)$.

  Eksempel: Et rektangel skal ha omkrets 40 m. Da er $2L + 2b = 40$, altså $L = 20 - b$. Arealet blir

  $$A(b) = b(20 - b) = 20b - b^2$$

  Toppunktet er i $b = 10$. Da er også $L = 10$, så et kvadrat gir størst areal, 100 m².

  Vanlig feil: å prøve å derivere $A = L \cdot b$ med to variabler. Funksjonen må ha bare én variabel før du deriverer.
- **Ekstremalpunkt med derivasjon**: $$f'(x) = 0 \text{ og fortegnsskifte}$$

  $f'(x)$ er stigningstallet til tangenten. I et topp- eller bunnpunkt er tangenten vannrett, så $f'(x) = 0$. Men $f'(x) = 0$ alene er ikke nok. Grafen kan flate ut uten å snu, slik $x^3$ gjør i $x = 0$. Derfor må du sjekke at $f'$ skifter fortegn. Fra positiv til negativ gir toppunkt, og fra negativ til positiv gir bunnpunkt.

  Fremgangsmåte:

  1. Deriver funksjonen.
  2. Løs $f'(x) = 0$.
  3. Lag fortegnslinje for $f'$, eller regn ut $f'$ på hver side av punktet.
  4. Regn ut funksjonsverdien i punktet.

  Eksempel: $A(b) = 120b - 2b^2$ gir $A'(b) = 120 - 4b$, og $A'(b) = 0$ gir $b = 30$. Siden $A'(20) = 40 > 0$ og $A'(40) = -40 < 0$, er $b = 30$ et toppunkt. Det største arealet er

  $$A(30) = 3600 - 1800 = 1800$$

  Vanlig feil: å svare med $x$-verdien når oppgaven spør etter den største verdien. Regn ut $f(x)$ også.
- **Volum og overflate av en sylinder uten lokk**: $$V = \pi r^2 h, \qquad O = \pi r^2 + 2\pi r h$$

  Volumet av en sylinder er grunnflate ganger høyde. Grunnflaten er en sirkel med areal $\pi r^2$, så $V = \pi r^2 h$.

  Overflaten uten lokk består av bunnen og sideflaten. Bunnen er $\pi r^2$. Klipper du opp sideflaten og bretter den ut, blir den et rektangel. Høyden er $h$, og lengden er omkretsen av sirkelen, $2\pi r$. Sideflaten er derfor $2\pi r h$. Med lokk legger du til én sirkel til.

  Bruk formlene når en boks skal ha fast volum og bruke minst mulig materiale. Løs volumformelen for $h$, og sett inn i formelen for overflaten.

  Eksempel: $V = 500$ cm³ gir $h = \frac{500}{\pi r^2}$. Da er

  $$O(r) = \pi r^2 + 2\pi r \cdot \frac{500}{\pi r^2} = \pi r^2 + \frac{1000}{r}$$

  Med $r = 5$ cm er $O(5) = 25\pi + 200 \approx 278{,}5$ cm².

  Vanlig feil: å bruke diameteren i stedet for radien, eller å ta med lokket når boksen ikke har lokk.

## Nøkkelpunkter
- Lag gjerne en tabell først. Den gir en følelse for hvor optimum ligger, og eksamen ber ofte om den.

  En tabell med noen verdier gir rask oversikt. Du ser omtrent hvor optimum ligger, og om størrelsen først øker og så avtar. Tabellen er også en kontroll av funksjonsuttrykket du lager senere. Eksamen ber ofte om den i en egen deloppgave.

  Fremgangsmåte:

  1. Velg verdier for variabelen spredt over gyldighetsområdet.
  2. Regn ut den andre variabelen fra betingelsen.
  3. Regn ut størrelsen som skal optimeres.
  4. Se hvor verdiene er størst eller minst, og prøv flere verdier rundt der.

  Eksempel: Rektangel med omkrets 40 m, altså $L = 20 - b$:

  | $b$ (m) | 4 | 8 | 10 | 12 | 16 |
  |---|---|---|---|---|---|
  | $L$ (m) | 16 | 12 | 10 | 8 | 4 |
  | $A$ (m²) | 64 | 96 | 100 | 96 | 64 |

  Arealet ser ut til å være størst for $b = 10$.

  Vanlig feil: å konkludere ut fra tabellen alene. Optimum kan ligge mellom to verdier i tabellen. Bekreft med graf eller derivasjon.
- Skriv opp gyldighetsområdet: lengder må være positive, og gjerdet kan ikke bli lengre enn det du har.

  Funksjonen du lager, gjelder bare for verdier som gir mening i situasjonen. Lengder, radier og volum må være positive, og betingelsen setter ofte en øvre grense. Skriv gyldighetsområdet sammen med funksjonen. Da vet du hvor du skal lete etter optimum, og hvor grafen skal tegnes.

  Fremgangsmåte: Skriv et krav for hver lengde, og løs kravene for variabelen.

  Eksempel: 120 m gjerde langs en mur gir $L = 120 - 2b$. Kravene er $b > 0$ og $L > 0$:

  $$120 - 2b > 0 \;\Leftrightarrow\; b < 60$$

  Gyldighetsområdet er $0 < b < 60$, altså $b \in \langle 0, 60 \rangle$.

  Vanlig feil: å godta en løsning utenfor gyldighetsområdet. For esken med side 30 cm gir $V'(x) = 0$ både $x = 5$ og $x = 15$. Men $x = 15$ gir bunnen $30 - 2 \cdot 15 = 0$ cm, og da er det ingen eske.
- På del 2 kan du finne ekstremalpunktet med graftegner eller CAS. Vis kommandoen og skriv svaret med enhet.

  På del 2 kan du bruke digitale verktøy, men du må vise hva du har gjort. Sensor skal kunne følge løsningen uten å gjøre den selv.

  Fremgangsmåte:

  1. Skriv funksjonen og gyldighetsområdet, for eksempel $A(b) = 120b - 2b^2$ med $0 < b < 60$.
  2. Finn ekstremalpunktet med en kommando, for eksempel `Ekstremalpunkt(A)` i graftegneren, eller løs $A'(b) = 0$ i CAS.
  3. Ta med et skjermbilde av grafen eller CAS-linjene.
  4. Svar med en setning og enhet.

  Eksempel: For $U(x) = \frac{4800}{x} + 0{,}006x^2 + 60$ gir CAS løsningen $x \approx 73{,}7$ av $U'(x) = 0$, og $U(73{,}7) \approx 157{,}7$. Svar: «Farten omtrent 74 km/h gir minst utslipp, omtrent 158 gram CO₂ per kilometer.»

  Vanlig feil: å bare skrive punktet $(30, 1800)$. Oppgaven spør om mål og areal med enheter, ikke om et punkt.
- Sjekk at svaret er rimelig: et rektangel med størst areal langs en vegg har lengden dobbelt så stor som bredden.

  Et urimelig svar avslører ofte en feil i modellen. Sammenlign svaret med det du vet om situasjonen.

  For et rektangel langs en vegg finnes en kjent sammenheng. Med gjerdelengde $G$ er $L = G - 2b$ og $A(b) = Gb - 2b^2$. Da gir $A'(b) = G - 4b = 0$ at $b = \frac{G}{4}$. Lengden blir $L = G - \frac{G}{2} = \frac{G}{2}$, altså $L = 2b$.

  Eksempel: Med 80 m gjerde blir $b = 20$ m og $L = 40$ m, og arealet er 800 m². Får du for eksempel $b = 40$ m, blir $L = 0$, og da er det ingen innhegning.

  Andre kontroller: Er alle lengder positive? Ligger svaret i gyldighetsområdet? Har svaret riktig enhet, for eksempel m² for areal?

  Vanlig feil: å godta et negativt eller altfor stort mål uten å reagere.

## Eksamensoppgaver
### eksamen-2: Inngjerding langs en mur
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 2
- oppgave: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING
- regel: fra-to-variabler-til-en, ekstremalpunkt-med-derivasjon

#### a)
En bonde har 120 m gjerde og vil gjerde inn et rektangulært område langs en lang mur. Det skal ikke være gjerde langs muren. Lengden $L$ går langs muren, og bredden $b$ står vinkelrett på den. Hvor stort blir arealet dersom lengden er 80 m?

##### Hint
Gjerdet går langs én lengde og to bredder: $L + 2b = 120$.

##### Løsning
$80 + 2b = 120$ gir $b = 20$. Arealet er $80 \cdot 20 = 1600$ m².

##### Svar
tall: 1600

#### b)
Ida påstår at arealet blir størst når lengden er dobbelt så stor som bredden. Lag en oversikt over arealet for ulike bredder, og bruk den til å argumentere for at påstanden kan stemme.

##### Hint
Velg for eksempel $b = 10, 20, 25, 30, 35, 40, 50$ og regn ut $L = 120 - 2b$ og arealet.

##### Løsning
| $b$ (m) | 10 | 20 | 25 | 30 | 35 | 40 | 50 |
|---|---|---|---|---|---|---|---|
| $L$ (m) | 100 | 80 | 70 | 60 | 50 | 40 | 20 |
| Areal (m²) | 1000 | 1600 | 1750 | 1800 | 1750 | 1600 | 1000 |

Det største arealet i tabellen er 1800 m², for $b = 30$ og $L = 60$. Da er lengden dobbelt så stor som bredden.

##### Svar
tekst

#### c)
Sett opp et funksjonsuttrykk for arealet $A(b)$, og vis at Ida har rett.

##### Hint
Sett $L = 120 - 2b$ inn i $A = L \cdot b$. Finn toppunktet.

##### Løsning
$$A(b) = b(120 - 2b) = 120b - 2b^2, \qquad 0 < b < 60$$
$$A'(b) = 120 - 4b = 0 \quad\Rightarrow\quad b = 30$$
$A'$ skifter fra positiv til negativ, så $b = 30$ gir toppunkt. Da er $L = 60 = 2b$, og arealet er 1800 m². Ida har rett.

##### Svar
tekst

### eksamen-3: Boks med minst mulig overflate
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 5
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: volum-og-overflate-av-en-sylinder-uten-lokk, fra-to-variabler-til-en, ekstremalpunkt-med-derivasjon

#### a)
En designer lager sylinderformede bokser uten lokk. Hver boks skal romme 750 cm³. Overflaten er $O = \pi r^2 + 2\pi r h$. Lag en tabell som viser høyde og overflate for radiene 2, 4, 6 og 8 cm.

##### Hint
Finn høyden fra $V = \pi r^2 h = 750$, altså $h = \frac{750}{\pi r^2}$.

##### Løsning
| $r$ (cm) | 2 | 4 | 6 | 8 |
|---|---|---|---|---|
| $h$ (cm) | 59,7 | 14,9 | 6,6 | 3,7 |
| $O$ (cm²) | 762,6 | 425,3 | 363,1 | 388,6 |

##### Svar
tekst

#### b)
Sett opp et funksjonsuttrykk $O(r)$ for overflaten, og tegn grafen.

##### Hint
Sett inn $h = \frac{750}{\pi r^2}$ i formelen for $O$, og forkort.

##### Løsning
$$O(r) = \pi r^2 + 2\pi r \cdot \frac{750}{\pi r^2} = \pi r^2 + \frac{1500}{r}, \qquad r > 0$$
Grafen synker bratt for små $r$, har et bunnpunkt og stiger så igjen.

##### Svar
tekst

#### c)
Hvor stor må radien være for at overflaten skal bli minst mulig, og hvor stor er overflaten da?

##### Hint
Finn bunnpunktet med graftegner, eller løs $O'(r) = 0$ med CAS.

##### Løsning
$$O'(r) = 2\pi r - \frac{1500}{r^2} = 0 \quad\Rightarrow\quad r^3 = \frac{750}{\pi} \quad\Rightarrow\quad r \approx 6{,}20$$
$$O(6{,}20) \approx 362{,}7$$
Radien bør være omtrent 6,2 cm. Da er overflaten omtrent 363 cm², og høyden er også omtrent 6,2 cm.

##### Svar
[radius] tall: 6,2 ± 0,05
[overflate] tall: 363 ± 1

### eksamen-4: Utslipp og fart
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING
- regel: ekstremalpunkt-med-derivasjon

#### a)
En varebil som kjører med farten $x$ km/h, slipper ut $U(x)$ gram CO₂ per kilometer, der
$$U(x) = \frac{4800}{x} + 0{,}006x^2 + 60, \qquad 30 < x < 120$$
Hvor mye CO₂ slipper bilen ut per kilometer ved 60 km/h?

##### Hint
Regn ut $U(60)$.

##### Løsning
$$U(60) = 80 + 21{,}6 + 60 = 161{,}6$$
Bilen slipper ut omtrent 162 gram CO₂ per kilometer.

##### Svar
tall: 161,6 ± 0,5

#### b)
Hvilken fart gir minst utslipp per kilometer, og hvor stort er utslippet da?

##### Hint
Finn bunnpunktet på grafen til $U$, eller løs $U'(x) = 0$.

##### Løsning
$$U'(x) = -\frac{4800}{x^2} + 0{,}012x = 0 \quad\Rightarrow\quad x^3 = 400\,000 \quad\Rightarrow\quad x \approx 73{,}7$$
$$U(73{,}7) \approx 157{,}7$$
Farten omtrent 74 km/h gir minst utslipp, omtrent 158 gram per kilometer.

##### Svar
[fart] tall: 73,7 ± 0,5
[utslipp] tall: 157,7 ± 0,5

#### c)
Bilen kjører i 80 km/h i 30 minutter. Hvor mye CO₂ slipper den ut?

##### Hint
Finn først hvor langt bilen kjører. Utslippet er avstand ganger $U(80)$.

##### Løsning
Bilen kjører 40 km. $U(80) = 60 + 38{,}4 + 60 = 158{,}4$ gram per km.
$$40 \cdot 158{,}4 = 6336$$
Bilen slipper ut omtrent 6,3 kg CO₂.

##### Svar
tall: 6,3 ± 0,05

## Øvingsoppgaver
### oving-3: Eske uten lokk
- nivå: middels
- regel: ekstremalpunkt-med-derivasjon

#### a)
Fra en kvadratisk papp med side 30 cm klipper vi bort et kvadrat med side $x$ i hvert hjørne og bretter opp kantene til en eske uten lokk. Finn $x$ slik at volumet blir størst mulig.

##### Hint
Bunnen blir et kvadrat med side $30 - 2x$, og høyden er $x$.

##### Løsning
$$V(x) = x(30 - 2x)^2, \qquad 0 < x < 15$$
$$V'(x) = (30 - 2x)^2 - 4x(30 - 2x) = (30 - 2x)(30 - 6x) = 0 \quad\Rightarrow\quad x = 5$$
$V(5) = 5 \cdot 20^2 = 2000$. Det største volumet er 2000 cm³, når $x = 5$ cm.

##### Svar
tall: 5

## Flervalg
### flervalg-1
- regel: fra-to-variabler-til-en

En bonde har 80 m gjerde og gjerder inn et rektangel langs en mur. Det er ikke gjerde langs muren, så gjerdet består av én lengde $L$ og to bredder $b$. Hvilket uttrykk gir arealet som funksjon av $b$?

- [x] $A(b) = b(80 - 2b)$
  Riktig. $L + 2b = 80$ gir $L = 80 - 2b$, og $A = L \cdot b = b(80 - 2b)$.
- [ ] $A(b) = b(80 - b)$
  Du har tatt med bare én bredde. Gjerdet går langs to bredder, så $L = 80 - 2b$.
- [ ] $A(b) = b(40 - b)$
  Det er arealet når gjerdet går rundt hele rektangelet, $2L + 2b = 80$. Langs muren trengs ikke gjerde.
- [ ] $A = L \cdot b$
  Dette uttrykket har to variabler. Bruk betingelsen $L = 80 - 2b$ for å få en funksjon av $b$ alene.

### flervalg-2
- regel: ekstremalpunkt-med-derivasjon

Arealet av en innhegning er $A(b) = 80b - 2b^2$ m². Hva er det største mulige arealet?

- [x] 800 m²
  Riktig. $A'(b) = 80 - 4b = 0$ gir $b = 20$, og $A'$ skifter fra positiv til negativ der. $A(20) = 1600 - 800 = 800$.
- [ ] 20 m²
  $b = 20$ er bredden som gir størst areal. Det største arealet er $A(20) = 800$.
- [ ] 0 m²
  Du har derivert $-2b^2$ til $-2b$. Da får du $b = 40$, og $A(40) = 0$. Riktig er $A'(b) = 80 - 4b$.
- [ ] 1600 m²
  Du har glemt leddet $-2b^2$ i $A(20)$. $A(20) = 80 \cdot 20 - 2 \cdot 20^2 = 1600 - 800 = 800$.

### flervalg-3
- regel: ekstremalpunkt-med-derivasjon

For en funksjon $f$ er $f'(2) = 0$, $f'(1) = -3$ og $f'(3) = 5$. Hva slags punkt har grafen til $f$ i $x = 2$?

- [x] Et bunnpunkt
  Riktig. $f'$ skifter fra negativ til positiv i $x = 2$. Grafen synker og så stiger, og da er det et bunnpunkt.
- [ ] Et toppunkt
  Du har snudd regelen. Et toppunkt krever at $f'$ skifter fra positiv til negativ.
- [ ] Et terrassepunkt
  I et terrassepunkt har $f'$ samme fortegn på begge sider. Her skifter fortegnet.
- [ ] Et nullpunkt for $f$
  $f'(2) = 0$ betyr at tangenten er vannrett, ikke at $f(2) = 0$.

### flervalg-4
- regel: volum-og-overflate-av-en-sylinder-uten-lokk

En sylinder uten lokk har radius 3 cm og høyde 10 cm. Hvor stor er overflaten?

- [x] $69\pi \approx 216{,}8$ cm²
  Riktig. $O = \pi r^2 + 2\pi r h = 9\pi + 60\pi = 69\pi$.
- [ ] $78\pi \approx 245{,}0$ cm²
  Du har tatt med lokket. Uten lokk er det bare én sirkel: $\pi r^2 = 9\pi$.
- [ ] $156\pi \approx 490{,}1$ cm²
  Du har brukt diameteren $6$ i stedet for radien $3$: $36\pi + 120\pi$.
- [ ] $90\pi \approx 282{,}7$ cm²
  Det er volumet $\pi r^2 h = 90\pi$ cm³, ikke overflaten.

### flervalg-5
- regel: volum-og-overflate-av-en-sylinder-uten-lokk, fra-to-variabler-til-en

En boks formet som en sylinder uten lokk skal romme 400 cm³. Hvilket uttrykk gir overflaten som funksjon av radien $r$?

- [x] $O(r) = \pi r^2 + \frac{800}{r}$
  Riktig. $\pi r^2 h = 400$ gir $h = \frac{400}{\pi r^2}$, og $2\pi r \cdot \frac{400}{\pi r^2} = \frac{800}{r}$.
- [ ] $O(r) = \pi r^2 + \frac{400}{r}$
  Du har mistet faktoren 2 i sideflaten $2\pi r h$.
- [ ] $O(r) = 2\pi r^2 + \frac{800}{r}$
  Du har tatt med lokket. Boksen har bare bunn, så det er én sirkel: $\pi r^2$.
- [ ] $O(r) = \pi r^2 + \frac{800}{r^2}$
  Du har forkortet feil. $\frac{2\pi r \cdot 400}{\pi r^2} = \frac{800}{r}$, fordi én $r$ forkortes bort.

### flervalg-6
- regel: ekstremalpunkt-med-derivasjon

Fra en kvadratisk papp med side 24 cm klipper vi bort et kvadrat med side $x$ i hvert hjørne og bretter opp en eske uten lokk. Volumet er $V(x) = x(24 - 2x)^2$, og $V'(x) = 0$ gir $x = 4$ og $x = 12$. Hvilken $x$ gir størst volum?

- [x] $x = 4$
  Riktig. $V(4) = 4 \cdot 16^2 = 1024$ cm³. Gyldighetsområdet er $0 < x < 12$, og $V'$ skifter fra positiv til negativ i $x = 4$.
- [ ] $x = 12$
  Da blir bunnen $24 - 2 \cdot 12 = 0$ cm, og det er ingen eske. $x = 12$ ligger utenfor gyldighetsområdet.
- [ ] Både $x = 4$ og $x = 12$
  $V'(x) = 0$ gir bare kandidater. $V(12) = 0$, så bare $x = 4$ gir størst volum.
- [ ] $x = 8$
  Det gir en kube, der høyden er lik siden i bunnen. Men $V(8) = 8 \cdot 8^2 = 512$, som er mindre enn $V(4) = 1024$.

---
tittel: Aritmetiske rekker
rekkefølge: 1
---
I en aritmetisk rekke er differansen $d$ mellom to ledd som følger etter hverandre, alltid den samme. Summen finner vi ved å ta gjennomsnittet av første og siste ledd og gange med antall ledd.

## Regler
- **Ledd nummer $n$** (fast differanse $d$): $$a_n = a_1 + (n - 1)d$$

  I en aritmetisk rekke legger du til den samme differansen $d$ for hvert nytt ledd. Her er $a_1$ det første leddet og $a_n$ ledd nummer $n$.

  Hvorfor $n - 1$: fra $a_1$ til $a_n$ tar du $n - 1$ steg, og hvert steg er $d$. Til $a_2$ er det ett steg, til $a_3$ to steg, og så videre.

  Bruk formelen til å finne et ledd langt ut i rekken uten å skrive opp alle leddene før.

  Eksempel: Kari sparer 500 kroner den første måneden og 50 kroner mer hver måned etter det. Den tolvte måneden sparer hun

  $$a_{12} = 500 + 11 \cdot 50 = 1050$$

  kroner.

  Vanlig feil: å regne $a_1 + n \cdot d$. Da får du ledd nummer $n + 1$, i eksempelet $1100$ kroner.
- **Sum av de $n$ første leddene**: $$S_n = \frac{n\,(a_1 + a_n)}{2}$$

  Summen er antall ledd ganget med gjennomsnittet av første og siste ledd. I en aritmetisk rekke er gjennomsnittet av alle leddene lik gjennomsnittet av det første og det siste.

  Hvorfor: skriv summen forlengs og baklengs under hverandre. Hvert par som står over hverandre, har summen $a_1 + a_n$, fordi det ene leddet øker med $d$ når det andre minker med $d$. Det er $n$ slike par, så $2S_n = n\,(a_1 + a_n)$.

  Bruk formelen når du skal summere mange ledd. Finn $a_n$ først hvis du ikke har det.

  Eksempel: Kari sparer $500, 550, 600, \dots, 1050$ kroner de 12 første månedene. Til sammen blir det

  $$S_{12} = \frac{12\,(500 + 1050)}{2} = 6 \cdot 1550 = 9300$$

  kroner.

  Vanlig feil: å glemme å dele på $2$. Da får du dobbelt så stor sum.
- **Antall ledd** fra $a_1$ til $a_n$: $$n = \frac{a_n - a_1}{d} + 1$$

  Formelen gir hvor mange ledd det er fra $a_1$ til $a_n$. Avstanden $a_n - a_1$ delt på $d$ er antall steg. Antall ledd er én mer enn antall steg.

  Hvorfor: løs formelen $a_n = a_1 + (n - 1)d$ for $n$. Du får $n - 1 = \frac{a_n - a_1}{d}$, og dermed formelen.

  Bruk den når oppgaven gir første og siste ledd, men ikke antall ledd. Du trenger $n$ for å bruke summeformelen.

  Eksempel: rekken $7 + 11 + 15 + \dots + 99$ har $d = 4$. Antall ledd er

  $$n = \frac{99 - 7}{4} + 1 = 23 + 1 = 24$$

  Summen er $S_{24} = \frac{24\,(7 + 99)}{2} = 12 \cdot 106 = 1272$.

  Vanlig feil: å glemme $+1$. Da mangler du et ledd, og summen blir feil.

## Nøkkelpunkter
- Sjekk at rekken er aritmetisk: regn ut $a_2 - a_1$ og $a_3 - a_2$. De skal være like.

  Formlene for aritmetiske rekker gjelder bare når differansen mellom ledd som følger etter hverandre, er den samme hele veien. Du må derfor kontrollere det før du bruker dem.

  Slik gjør du det:

  1. Regn ut $a_2 - a_1$.
  2. Regn ut $a_3 - a_2$, og gjerne $a_4 - a_3$.
  3. Er alle like, er rekken aritmetisk med denne $d$.

  Eksempel: i $3 + 7 + 11 + 15$ er differansene $4$, $4$ og $4$. Rekken er aritmetisk med $d = 4$. I $2 + 4 + 8 + 16$ er differansene $2$, $4$ og $8$. Den er ikke aritmetisk. Her er forholdet mellom leddene fast, $\frac{4}{2} = \frac{8}{4} = 2$, så den er geometrisk.

  Vanlig feil: å sjekke bare én differanse. Rekken $1 + 2 + 4$ har $a_2 - a_1 = 1$, men $a_3 - a_2 = 2$.
- Vanlig feil er å telle antall ledd feil. Bruk formelen for $n$, og husk $+1$.

  Det er lett å tro at antall ledd er avstanden delt på $d$. Men det er antall mellomrom, ikke antall ledd. Det er som et gjerde: 40 meter gjerde med en stolpe hver femte meter trenger $\frac{40}{5} + 1 = 9$ stolper, ikke 8.

  Slik gjør du det:

  1. Finn $a_1$, $a_n$ og $d$.
  2. Bruk $n = \frac{a_n - a_1}{d} + 1$.
  3. Kontroller med et lite eksempel hvis du er usikker.

  Eksempel: hvor mange ledd har $10 + 15 + 20 + \dots + 50$? Formelen gir $n = \frac{50 - 10}{5} + 1 = 9$. Skriver du dem opp, får du $10, 15, 20, 25, 30, 35, 40, 45, 50$. Det er ni ledd.

  Vanlig feil: å bruke $a_n$ som antall ledd. Det siste leddet er $50$, men det er bare $9$ ledd.
- Når du kjenner to ledd, for eksempel $a_4$ og $a_{10}$, gir formelen for $a_n$ to likninger med $a_1$ og $d$ som ukjente.

  Hvert ledd du kjenner, gir én likning med de to ukjente $a_1$ og $d$. To ledd gir to likninger, og det er nok til å finne begge.

  Slik gjør du det:

  1. Skriv opp $a_k = a_1 + (k - 1)d$ for begge leddene.
  2. Trekk den ene likningen fra den andre. Da forsvinner $a_1$, og du finner $d$.
  3. Sett $d$ inn i én av likningene og finn $a_1$.

  Eksempel: $a_3 = 14$ og $a_8 = 34$. Det gir

  $$a_1 + 2d = 14 \qquad a_1 + 7d = 34$$

  Differansen gir $5d = 20$, så $d = 4$ og $a_1 = 14 - 8 = 6$. Kontroll: $a_8 = 6 + 7 \cdot 4 = 34$. Nå kan du for eksempel finne $S_{10} = \frac{10\,(6 + 42)}{2} = 240$.

  Vanlig feil: å dele $34 - 14$ på $8 - 3 + 1$. Antall steg fra $a_3$ til $a_8$ er $5$, ikke $6$.
- På del 1 er summeformelen nok. På del 2 kan eleven bruke CAS, for eksempel `Sum(3n + 1, n, 1, 20)`.

  På del 1 har du ikke hjelpemidler, så du bruker formlene for $a_n$ og $S_n$. På del 2 kan CAS summere direkte. Da må du kjenne et uttrykk for ledd nummer $n$.

  Slik gjør du det i CAS: skriv `Sum(uttrykk, n, start, slutt)`. Uttrykket er formelen for $a_n$, $n$ er tellevariabelen, og start og slutt er det første og det siste leddnummeret.

  Eksempel: `Sum(3n + 1, n, 1, 20)` summerer $4 + 7 + 10 + \dots + 61$. CAS gir $650$. Med formelen får du det samme: $S_{20} = \frac{20\,(4 + 61)}{2} = 650$.

  For å finne uttrykket bruker du $a_n = a_1 + (n - 1)d$. Rekken $2 + 5 + 8 + \dots$ gir $a_n = 2 + (n - 1) \cdot 3 = 3n - 1$.

  Vanlig feil: å skrive inn det siste leddet som sluttverdi. Sluttverdien er leddnummeret, ikke verdien av leddet.

## Eksamensoppgaver
### eksamen-1: Sum når to ledd er kjent
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 1
- oppgave: 3a
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING
- regel: ledd-nummer-n, sum-av-de-n-forste-leddene

#### a)
I en aritmetisk rekke er $a_5 = 23$ og $a_{12} = 51$. Bestem summen av de 25 første leddene i rekken.

##### Hint
Sett opp $a_5 = a_1 + 4d$ og $a_{12} = a_1 + 11d$. Trekk likningene fra hverandre for å finne $d$.

##### Løsning
$$a_{12} - a_5 = 7d = 51 - 23 = 28 \quad\Rightarrow\quad d = 4$$
$$a_1 = a_5 - 4d = 23 - 16 = 7$$
$$a_{25} = 7 + 24 \cdot 4 = 103$$
$$S_{25} = \frac{25\,(7 + 103)}{2} = 25 \cdot 55 = 1375$$

##### Svar
tall: 1375

## Øvingsoppgaver
### oving-1: Ledd og sum i en aritmetisk rekke
- nivå: lett
- regel: ledd-nummer-n, sum-av-de-n-forste-leddene

#### a)
Rekken $2 + 5 + 8 + 11 + \dots$ er aritmetisk. Finn $a_{20}$ og summen av de 20 første leddene.

##### Hint
Her er $a_1 = 2$ og $d = 3$. Finn $a_{20}$ først, og bruk den i summeformelen.

##### Løsning
$$a_{20} = 2 + 19 \cdot 3 = 59$$
$$S_{20} = \frac{20\,(2 + 59)}{2} = 10 \cdot 61 = 610$$

##### Svar
[a_20] tall: 59
[S_20] tall: 610

## Flervalg
### flervalg-1
- regel: ledd-nummer-n

En aritmetisk rekke har $a_1 = 4$ og $d = 3$. Hva er $a_{15}$?

- [x] $46$
  Riktig. $a_{15} = 4 + (15 - 1) \cdot 3 = 4 + 42 = 46$.
- [ ] $49$
  Du har regnet $a_1 + n \cdot d$. Fra ledd 1 til ledd 15 er det bare $14$ steg, så du skal gange med $n - 1$.
- [ ] $42$
  Du har glemt å legge til det første leddet $a_1 = 4$.
- [ ] $18$
  Du har lagt til $n - 1 = 14$, men glemt å gange med $d = 3$.

### flervalg-2
- regel: sum-av-de-n-forste-leddene

Hva er summen av de 20 første leddene i rekken $3 + 7 + 11 + \dots$?

- [x] $820$
  Riktig. $a_{20} = 3 + 19 \cdot 4 = 79$, så $S_{20} = \frac{20\,(3 + 79)}{2} = 820$.
- [ ] $1640$
  Du har glemt å dele på $2$. Summen er antall ledd ganget med gjennomsnittet av første og siste ledd.
- [ ] $79$
  Det er ledd nummer 20, ikke summen av de 20 første leddene.
- [ ] $860$
  Du har brukt $a_{20} = 3 + 20 \cdot 4 = 83$. Det skal være $3 + 19 \cdot 4 = 79$.

### flervalg-3
- regel: antall-ledd

Hvor mange ledd har den aritmetiske rekken $5 + 8 + 11 + \dots + 62$?

- [x] $20$
  Riktig. $n = \frac{62 - 5}{3} + 1 = 19 + 1 = 20$.
- [ ] $19$
  Det er antall steg mellom leddene. Antall ledd er én mer, så du må legge til $1$.
- [ ] $62$
  $62$ er verdien av det siste leddet, ikke antall ledd.
- [ ] $57$
  $57$ er avstanden fra første til siste ledd. Del på $d = 3$ for å få antall steg, og legg til $1$.

### flervalg-4
- regel: ledd-nummer-n

I en aritmetisk rekke er $a_4 = 17$ og $a_9 = 37$. Hva er $a_1$ og $d$?

- [x] $a_1 = 5$ og $d = 4$
  Riktig. Fra $a_4$ til $a_9$ er det $5$ steg, så $5d = 20$ og $d = 4$. Da er $a_1 = 17 - 3 \cdot 4 = 5$.
- [ ] $a_1 = 1$ og $d = 4$
  $d$ er riktig, men du har regnet $a_1 = 17 - 4 \cdot 4$. Fra $a_1$ til $a_4$ er det bare $3$ steg.
- [ ] $a_1 = 7$ og $d = \frac{10}{3}$
  Du har delt $20$ på $9 - 4 + 1 = 6$. Antall steg fra $a_4$ til $a_9$ er $9 - 4 = 5$.
- [ ] $a_1 = -43$ og $d = 20$
  $20$ er endringen over $5$ steg. Del på $5$ for å få $d = 4$.

### flervalg-5
- regel: ledd-nummer-n

Hvilken av rekkene er aritmetisk?

- [x] $3 + 7 + 11 + 15$
  Riktig. Differansene er $4$, $4$ og $4$, altså like hele veien.
- [ ] $2 + 4 + 8 + 16$
  Differansene er $2$, $4$ og $8$. Her er det forholdet som er fast, så rekken er geometrisk.
- [ ] $1 + 2 + 4 + 7$
  Differansene er $1$, $2$ og $3$. De er ikke like, så rekken er ikke aritmetisk.
- [ ] $1 + 4 + 9 + 16$
  Differansene er $3$, $5$ og $7$. De er ikke like, så rekken er ikke aritmetisk.

### flervalg-6
- regel: antall-ledd, sum-av-de-n-forste-leddene

Hva er summen $10 + 15 + 20 + \dots + 50$?

- [x] $270$
  Riktig. $n = \frac{50 - 10}{5} + 1 = 9$, og $S_9 = \frac{9\,(10 + 50)}{2} = 270$.
- [ ] $240$
  Du har brukt $n = 8$ og glemt $+1$ i formelen for antall ledd. Rekken har $9$ ledd.
- [ ] $300$
  Du har brukt $n = 10$. Formelen gir $n = \frac{50 - 10}{5} + 1 = 9$.
- [ ] $540$
  Du har glemt å dele på $2$ i summeformelen.

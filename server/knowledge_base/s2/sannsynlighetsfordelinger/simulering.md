---
tittel: Simulering
rekkefølge: 3
---
Når en sannsynlighet eller forventningsverdi er tung å regne ut, kan vi simulere forsøket mange ganger med et program. Den relative frekvensen nærmer seg sannsynligheten når antall forsøk blir stort.

## Regler
- **Sannsynlighet fra simulering** ($N$ forsøk): $$P(A) \approx \frac{\text{antall ganger } A \text{ skjer}}{N}$$

  Du lar et program gjenta forsøket $N$ ganger og teller hvor ofte hendelsen $A$ skjer. Andelen av gangene, den relative frekvensen, er et anslag for sannsynligheten.

  Hvorfor: når $N$ blir stor, nærmer den relative frekvensen seg sannsynligheten. Det kalles store talls lov. Simulering gir derfor et godt anslag også når det er vanskelig å regne eksakt.

  Eksempel: sannsynligheten for minst én sekser på fire terningkast:

  ```python
  import random
  N = 100000
  treff = 0
  for i in range(N):
      kast = [random.randint(1, 6) for _ in range(4)]
      if 6 in kast:
          treff = treff + 1
  print(treff/N)
  ```

  Programmet gir et svar nær $0{,}52$. Eksakt er $1 - \left(\frac{5}{6}\right)^4 \approx 0{,}518$.

  Vanlig feil: å skrive ut `treff` uten å dele på `N`. Da får du et antall, ikke en sannsynlighet.
- **Forventningsverdi fra simulering**: $$E(X) \approx \frac{x_1 + x_2 + \dots + x_N}{N}$$

  Forventningsverdien er gjennomsnittet over mange forsøk. Derfor kan du anslå den ved å simulere forsøket mange ganger, legge sammen resultatene og dele på antallet.

  Slik gjør du det: lag en variabel som summerer verdien av $X$ fra hvert forsøk. Del summen på $N$ etter løkka.

  Eksempel: $X$ er det største tallet når du kaster to terninger.

  ```python
  import random
  N = 100000
  total = 0
  for i in range(N):
      total = total + max(random.randint(1, 6), random.randint(1, 6))
  print(total/N)
  ```

  Programmet gir et svar nær $4{,}47$. Eksakt er $E(X) = \frac{161}{36} \approx 4{,}47$.

  Vanlig feil: å telle hvor ofte noe skjer, når oppgaven spør etter en forventningsverdi. Da må du summere verdiene, ikke telle treff.
- **Usikkerhet i en simulert sannsynlighet**: $$\mathrm{SD} \approx \sqrt{\frac{p(1 - p)}{N}}$$

  Et simulert svar er tilfeldig, og to kjøringer gir litt ulike svar. Formelen sier hvor mye svaret typisk varierer. Her er $p$ sannsynligheten, eller anslaget ditt for den, og $N$ er antall forsøk.

  Hvorfor: antall treff er binomisk fordelt med $n = N$. Den relative frekvensen er antallet delt på $N$. Standardavviket blir da $\frac{\sqrt{Np(1 - p)}}{N} = \sqrt{\frac{p(1 - p)}{N}}$.

  Bruk formelen til å vurdere hvor mange desimaler svaret ditt er sikkert på, eller hvor stor $N$ må være.

  Eksempel: med $p \approx 0{,}5$ og $N = 10\,000$ er

  $$\mathrm{SD} \approx \sqrt{\frac{0{,}5 \cdot 0{,}5}{10\,000}} = 0{,}005$$

  Om lag $95\,\%$ av kjøringene havner innenfor $\pm 0{,}01$ av den riktige verdien.

  Vanlig feil: å tro at dobbelt så mange forsøk gir halvparten så stor usikkerhet. Du må firedoble $N$ for å halvere den, fordi $N$ står under rottegnet.

## Nøkkelpunkter
- I Python gir `random.randint(1, 6)` et terningkast, og `random.gauss(mu, sigma)` et normalfordelt tall.

  Modulen `random` lager tilfeldige tall. Du må skrive `import random` øverst i programmet før du bruker den.

  - `random.randint(a, b)` gir et tilfeldig heltall fra og med $a$ til og med $b$. Alle er like sannsynlige. `random.randint(1, 6)` er derfor et terningkast.
  - `random.gauss(mu, sigma)` gir et tall fra en normalfordeling med forventning `mu` og standardavvik `sigma`.

  Eksempel: høyden til voksne menn er normalfordelt med $\mu = 180$ cm og $\sigma = 6$ cm. Andelen over 189 cm kan simuleres slik:

  ```python
  import random
  N = 100000
  treff = 0
  for i in range(N):
      if random.gauss(180, 6) > 189:
          treff = treff + 1
  print(treff/N)
  ```

  Svaret blir nær $0{,}067$. Tabellen gir $1 - G(1{,}5) \approx 0{,}0668$.

  Vanlig feil: å skrive `random.randint(0, 6)`. Det gir sju mulige verdier, også $0$.
- Flere simuleringer gir sikrere svar. Med $N = 100\,000$ er usikkerheten i en sannsynlighet rundt 0,002.

  Usikkerheten i en simulert sannsynlighet er om lag $\sqrt{\frac{p(1 - p)}{N}}$. Den er størst når $p = 0{,}5$. Med $N = 100\,000$ blir den høyst $\sqrt{\frac{0{,}25}{100\,000}} \approx 0{,}0016$, altså rundt $0{,}002$.

  Slik velger du $N$:

  1. Bestem hvor nøyaktig svaret skal være, for eksempel $\pm 0{,}01$.
  2. Krev at to standardavvik er mindre enn dette.
  3. Løs for $N$.

  Eksempel: $2\sqrt{\frac{0{,}25}{N}} \leq 0{,}01$ gir $\frac{0{,}25}{N} \leq 0{,}000025$, altså $N \geq 10\,000$. Vil du ha $\pm 0{,}001$, trenger du $N \geq 1\,000\,000$.

  Store $N$ tar lengre tid å kjøre, men $100\,000$ forsøk går raskt på en vanlig datamaskin.

  Vanlig feil: å simulere bare 100 ganger. Da er usikkerheten rundt $0{,}05$, og svaret kan bomme med flere prosentpoeng.
- To kjøringer gir litt ulike svar. Oppgi svaret med passe få desimaler.

  Et simulert svar er et anslag, ikke en eksakt verdi. Desimalene etter usikkerheten er bare tilfeldig støy. Oppgir du dem, ser svaret mer presist ut enn det er.

  Slik gjør du det:

  1. Finn usikkerheten, for eksempel om lag $0{,}002$ med $N = 100\,000$.
  2. Rund av slik at plassverdien til det siste sifferet du oppgir, er større enn usikkerheten, for eksempel $0{,}01 > 0{,}002$.
  3. Skriv «omtrent» eller «om lag» foran svaret.

  Eksempel: to kjøringer av programmet for minst én sekser på fire kast kan for eksempel gi $0{,}5183$ og $0{,}5162$. Skriv «sannsynligheten er omtrent $0{,}52$». Det andre desimalet er nokså sikkert, men allerede det tredje varierer ($0{,}518$ og $0{,}516$).

  Vanlig feil: å skrive $0{,}51834$ som om det var eksakt. Neste kjøring vil gi et annet tall.
- Sjekk programmet mot et tilfelle du kan regne ut eksakt.

  Et program kan inneholde feil som ikke gir feilmelding, for eksempel feil grense i en `if` eller en teller på feil sted. Den beste kontrollen er å kjøre programmet på en enkel variant der du kjenner svaret.

  Slik gjør du det:

  1. Velg en enkel versjon av forsøket med kjent svar.
  2. Kjør programmet og sammenlign med det eksakte svaret.
  3. Stemmer det innenfor usikkerheten, kan du stole mer på programmet i den vanskelige versjonen.

  Eksempel: du skal simulere summen av tre terninger. Test først programmet på én terning. Gjennomsnittet skal bli nær $3{,}5$. Test så sannsynligheten for summen $7$ med to terninger. Den skal bli nær $\frac{6}{36} \approx 0{,}167$.

  Vanlig feil: å bruke `>` når oppgaven sier «minst», som krever `>=`. En slik feil oppdages raskt når du sammenligner med et eksakt svar.
- Når eleven skal forklare et gitt simuleringsprogram, beskriv forsøket, hva som telles, og hva som skrives ut.

  En forklaring av et simuleringsprogram skal svare på tre spørsmål: hvilket forsøk simuleres, hva telles eller summeres, og hva skrives ut. Gå gjennom koden linje for linje og oversett den til vanlige ord.

  Slik gjør du det:

  1. Finn løkka. Antall runder er $N$, antall simulerte forsøk.
  2. Les koden inne i løkka. Den beskriver ett forsøk.
  3. Finn `if`-testen eller summeringen. Den sier hva som telles.
  4. Se på `print`. Den sier hva som skrives ut.

  Eksempel:

  ```python
  import random
  N = 10000
  treff = 0
  for i in range(N):
      a = random.randint(1, 6)
      b = random.randint(1, 6)
      if a == b:
          treff = treff + 1
  print(treff/N)
  ```

  Forklaring: «Programmet kaster to terninger 10 000 ganger. Det teller hvor mange ganger terningene viser det samme tallet. Til slutt skrives den relative frekvensen ut. Den er et anslag for sannsynligheten for to like, som eksakt er $\frac{6}{36} = \frac{1}{6}$.»

  Vanlig feil: å bare gjenta koden med ord, uten å si hvilken sannsynlighet programmet anslår.

## Eksamensoppgaver
### eksamen-4: Like kast på rad
- eksamen: S2 høst 2025
- dato: 2025-11-17
- del: 2
- oppgave: 6
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/S2_2025_h%C3%B8st_L%C3%98SNING
- regel: forventningsverdi-fra-simulering

#### a)
Jonas kaster en terning med fire sider (1, 2, 3 og 4) til han får det samme tallet to kast på rad. Kast nummer 1 og 2 er alltid nødvendige. Kast nummer 3 er nødvendig med sannsynlighet $\frac{3}{4}$, kast nummer 4 med sannsynlighet $\left(\frac{3}{4}\right)^2$, og så videre. Forklar at $$1 + 1 + \frac{3}{4} + \left(\frac{3}{4}\right)^2 + \dots$$ gir det forventede antallet kast, og bestem verdien.

##### Hint
Hvert kast bidrar med 1 til antallet når det er nødvendig, og med 0 ellers. Forventningen til hvert bidrag er sannsynligheten for at kastet er nødvendig.

##### Løsning
Antall kast er summen av bidragene fra kast 1, 2, 3, … Bidraget fra kast nummer $n$ er 1 hvis kastet er nødvendig og 0 ellers, så forventningen er sannsynligheten for at kastet er nødvendig. Forventet antall kast er derfor summen av disse sannsynlighetene. Fra og med det andre leddet er rekken geometrisk med $k = \frac{3}{4}$:
$$1 + \frac{1}{1 - \frac{3}{4}} = 1 + 4 = 5$$
Jonas må i gjennomsnitt kaste 5 ganger.

#### b)
Bruk simulering til å bestemme forventningsverdien til summen av tallene Jonas får i alle kastene han gjør.

##### Hint
Lag en løkke som kaster til to like på rad og summerer tallene. Gjenta mange ganger og ta gjennomsnittet.

##### Løsning
```python
import random

N = 100000
total = 0
for i in range(N):
    forrige = random.randint(1, 4)
    s = forrige
    while True:
        kast = random.randint(1, 4)
        s = s + kast
        if kast == forrige:
            break
        forrige = kast
    total = total + s
print(total/N)
```
Programmet gir svar nær 12,5. Det stemmer med at forventet antall kast er 5 og hvert kast i snitt gir $2{,}5$: $5 \cdot 2{,}5 = 12{,}5$.

##### Svar
tall: 12,5 ± 0,1

## Øvingsoppgaver
### oving-2: Simuler summen av to terninger
- nivå: middels
- regel: sannsynlighet-fra-simulering

#### a)
Lag et program som simulerer 100 000 kast med to terninger og anslår sannsynligheten for at summen blir 10 eller mer. Sammenlign med den eksakte sannsynligheten.

##### Hint
Tell hvor mange ganger summen er minst 10, og del på antall kast. Eksakt: tell gunstige utfall av 36.

##### Løsning
```python
import random

N = 100000
treff = 0
for i in range(N):
    summen = random.randint(1, 6) + random.randint(1, 6)
    if summen >= 10:
        treff = treff + 1
print(treff/N)
```
Programmet gir et svar nær 0,167. Eksakt: summene 10, 11 og 12 kommer på $3 + 2 + 1 = 6$ måter, så
$$P = \frac{6}{36} = \frac{1}{6} \approx 0{,}167$$

## Flervalg
### flervalg-1
- regel: sannsynlighet-fra-simulering

Et simuleringsprogram gjentar et forsøk $N = 80\,000$ ganger, og hendelsen $A$ skjer $41\,600$ ganger. Hva er anslaget for $P(A)$?

- [x] $0{,}52$
  Riktig. Den relative frekvensen er $\frac{41\,600}{80\,000} = 0{,}52$.
- [ ] $41\,600$
  Det er antall treff, ikke en sannsynlighet. Del på antall forsøk $N$.
- [ ] Omtrent $1{,}92$
  Du har delt $N$ på antall treff. En sannsynlighet er antall treff delt på $N$, og den kan aldri være over $1$.
- [ ] $0{,}48$
  Det er andelen forsøk der $A$ ikke skjer. $P(A)$ er andelen der $A$ skjer.

### flervalg-2
- regel: forventningsverdi-fra-simulering

Du vil anslå $E(X)$, der $X$ er det største tallet når du kaster to terninger. Hva skal programmet gjøre?

- [x] Legge verdien av $X$ fra hvert forsøk til en sum, og til slutt dele summen på $N$.
  Riktig. Forventningsverdien er gjennomsnittet av verdiene over mange forsøk.
- [ ] Telle hvor mange ganger $X = 6$, og dele på $N$.
  Det anslår sannsynligheten $P(X = 6)$, ikke forventningsverdien. Du må summere verdiene, ikke telle treff.
- [ ] Skrive ut verdien av $X$ i det siste forsøket.
  Ett forsøk gir bare én tilfeldig verdi. Forventningsverdien er gjennomsnittet over mange forsøk.
- [ ] Regne ut $\frac{1 + 6}{2} = 3{,}5$.
  Det er gjennomsnittet for én terning. Det største av to kast er oftere høyt, så $E(X)$ er større enn $3{,}5$.

### flervalg-3
- regel: sannsynlighet-fra-simulering

Hvilken Python-kode gir et tilfeldig terningkast? Programmet har `import random` øverst.

- [x] `random.randint(1, 6)`
  Riktig. `randint(a, b)` gir et heltall fra og med $a$ til og med $b$, så alle seks tallene er like sannsynlige.
- [ ] `random.randint(0, 6)`
  Det gir sju mulige verdier, også $0$. En terning har bare tallene $1$ til $6$.
- [ ] `random.randint(1, 7)`
  `randint` tar med begge endepunktene. Da kan du også få $7$.
- [ ] `random.random()*6`
  Det gir et desimaltall mellom $0$ og $6$, ikke et helt tall fra $1$ til $6$.

### flervalg-4
- regel: usikkerhet-i-en-simulert-sannsynlighet

En simulering med $N = 10\,000$ forsøk gir $p \approx 0{,}5$. Hva er omtrent standardavviket til det simulerte svaret?

- [x] $0{,}005$
  Riktig. $\sqrt{\frac{0{,}5 \cdot 0{,}5}{10\,000}} = \sqrt{0{,}000025} = 0{,}005$.
- [ ] $0{,}000025$
  Du har glemt å ta kvadratroten. $\frac{p(1 - p)}{N} = 0{,}000025$ er variansen.
- [ ] $0{,}0025$
  Du har bare tatt kvadratroten av $N$: $\frac{0{,}25}{100}$. Hele brøken $\frac{p(1 - p)}{N}$ står under rottegnet.
- [ ] $0{,}01$
  Det er to standardavvik. Om lag $95\,\%$ av kjøringene havner innenfor $\pm 0{,}01$, men ett standardavvik er $0{,}005$.

### flervalg-5
- regel: usikkerhet-i-en-simulert-sannsynlighet

Du vil halvere usikkerheten i en simulert sannsynlighet. Hva må du gjøre med antall forsøk $N$?

- [x] Firedoble $N$.
  Riktig. Usikkerheten er $\sqrt{\frac{p(1 - p)}{N}}$. Med $4N$ blir den $\frac{1}{\sqrt{4}} = \frac{1}{2}$ så stor.
- [ ] Doble $N$.
  $N$ står under rottegnet. Dobler du $N$, blir usikkerheten bare $\frac{1}{\sqrt{2}} \approx 0{,}71$ så stor.
- [ ] Halvere $N$.
  Færre forsøk gir større usikkerhet, ikke mindre.
- [ ] Det hjelper ikke å endre $N$.
  Usikkerheten avhenger av $N$. Flere forsøk gir et sikrere svar.

### flervalg-6
- regel: usikkerhet-i-en-simulert-sannsynlighet, sannsynlighet-fra-simulering

To kjøringer av et program med $N = 100\,000$ gir $0{,}5183$ og $0{,}5162$. Hvordan bør du oppgi svaret?

- [x] Omtrent $0{,}52$
  Riktig. Usikkerheten er rundt $0{,}002$, så allerede det tredje desimalet varierer. Det andre desimalet er nokså sikkert.
- [ ] $0{,}5183$
  Neste kjøring gir et annet tall. De to siste desimalene er tilfeldig støy, så svaret ser mer presist ut enn det er.
- [ ] $0{,}51725$
  Gjennomsnittet av to kjøringer er fortsatt et anslag. Fem desimaler gir inntrykk av en nøyaktighet du ikke har.
- [ ] Omtrent $0{,}5$
  Det er for grovt. Usikkerheten er rundt $0{,}002$, så du kan stole på det andre desimalet og oppgi $0{,}52$.

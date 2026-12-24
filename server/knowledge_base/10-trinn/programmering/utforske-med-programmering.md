---
tittel: Utforske matematikk med programmering
rekkefølge: 2
---
Et program kan sjekke tusenvis av tilfeller på et øyeblikk: mange terningkast, mange tall eller mange år med rente. Slik kan vi finne mønstre og gjøre gode anslag, som vi så kan forklare med algebra eller sannsynlighetsregning.

## Regler
- **Ett terningkast** (`random.randint(1, 6)`), hvert utfall har sannsynlighet: $$P = \frac{1}{6}$$

  `random.randint(1, 6)` gir et tilfeldig heltall fra og med $1$ til og med $6$. Det fungerer som et kast med en vanlig terning. For å bruke det må programmet starte med `import random`.

  En vanlig terning har seks sider som er like store. Ingen side er mer sannsynlig enn en annen. Derfor har hvert utfall sannsynligheten $\frac{1}{6}$.

  Eksempel:

  ```python
  import random
  kast = random.randint(1, 6)
  print(kast)
  ```

  Programmet skriver ut ett tilfeldig tall fra $1$ til $6$. Sannsynligheten for en sekser er $\frac{1}{6} \approx 0{,}167$. Sannsynligheten for et partall er $\frac{3}{6} = \frac{1}{2}$, fordi $2$, $4$ og $6$ er partall.

  Vanlig feil: å tro at $6$ ikke er med, slik som i `range(1, 6)`. I `randint` er begge endepunktene med.
- **Relativ frekvens** (utfallet kom $k$ ganger i $n$ forsøk): $$\frac{k}{n} \approx P$$

  Den relative frekvensen er hvor stor andel av forsøkene som ga et bestemt utfall. $k$ er antall ganger utfallet kom, og $n$ er antall forsøk. Gjør du mange forsøk, kommer den relative frekvensen nær sannsynligheten $P$.

  Derfor kan du bruke et program til å anslå en sannsynlighet. Programmet gjør mange forsøk, teller hvor mange som ga utfallet, og deler på antall forsøk.

  Eksempel: et program kaster en terning $600$ ganger og får $94$ seksere.

  $$\frac{94}{600} \approx 0{,}157$$

  Det er nær sannsynligheten $\frac{1}{6} \approx 0{,}167$, men ikke helt lik.

  Vanlig feil: å vente nøyaktig $100$ seksere på $600$ kast. Tilfeldige forsøk gir nesten aldri nøyaktig det forventede tallet. En annen feil er å dele $n$ på $k$.
- **Sum av tallene fra 1 til $n$** (kan sjekkes med en `for`-løkke): $$1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2}$$

  Formelen gir summen av alle heltallene fra $1$ til $n$ uten at du legger dem sammen ett og ett.

  Hvorfor stemmer den? Skriv summen to ganger, én gang forlengs og én gang baklengs, og legg sammen tallene som står over hverandre. $1 + n$, $2 + (n - 1)$, og så videre. Hvert par blir $n + 1$, og det er $n$ par. Det dobbelte av summen er derfor $n(n + 1)$, og summen er halvparten.

  Eksempel: summen av tallene fra $1$ til $100$ er

  $$\frac{100 \cdot 101}{2} = 5050$$

  Du kan sjekke med et program:

  ```python
  s = 0
  for i in range(1, 101):
      s = s + i
  print(s)
  ```

  Programmet skriver ut $5050$.

  Vanlig feil: å skrive `range(1, 100)`. Da kommer ikke $100$ med, og summen blir $4950$.
- **Vekst år for år** (`kapital = kapital * 1.045` i en løkke): $$K_n = K_0 \cdot 1{,}045^n$$

  Med rentes rente ganges beløpet med vekstfaktoren én gang hvert år. I et program gjør du det med en løkke. Linjen `kapital = kapital * 1.045` ganger med $1{,}045$ i hver runde. Etter $n$ runder har du ganget med $1{,}045$ $n$ ganger. Det er det samme som formelen $K_n = K_0 \cdot 1{,}045^n$.

  Programmet regner altså ut det samme som formelen, bare år for år.

  Eksempel:

  ```python
  kapital = 10000
  for år in range(3):
      kapital = kapital * 1.045
  print(round(kapital, 2))
  ```

  Programmet skriver ut $11411{,}66$. Formelen gir det samme: $10\,000 \cdot 1{,}045^3 \approx 11\,411{,}66$.

  Vanlig feil: å gange med `4.5` eller `0.045` i stedet for `1.045`. En økning på $4{,}5$ prosent gir vekstfaktoren $1{,}045$. Husk også punktum som desimaltegn i Python.

## Nøkkelpunkter
- Et program kan finne et mønster, men det beviser ikke at mønsteret gjelder for alle tall. Beviset gjør du med algebra.

  Et program kan sjekke mange tall raskt, og da kan du se et mønster. Men et program kan bare sjekke et begrenset antall tall. Mønsteret kan stemme for alle tallene du har sjekket, og likevel ikke gjelde for alle tall.

  Eksempel: uttrykket $n^2 + n + 41$ gir et primtall for alle $n$ fra $0$ til $39$. Et program som sjekker disse tallene, finner ingen unntak. Men med $n = 40$ blir det

  $$40^2 + 40 + 41 = 1681 = 41 \cdot 41$$

  Det er ikke et primtall.

  Slik bruker du programmering og algebra sammen:

  1. La programmet regne ut mange tilfeller.
  2. Se etter et mønster og skriv det som en påstand.
  3. Bevis påstanden med bokstaver.

  For eksempel kan et program vise at $n + (n + 1)$ alltid gir et oddetall. Beviset er at $n + (n + 1) = 2n + 1$.
- Simuleringer gir litt ulikt svar hver gang. Mange gjentakelser gir mer stabile svar (store talls lov).

  En simulering bruker tilfeldige tall. Derfor gir den litt ulikt svar hver gang du kjører den. Med få forsøk kan svarene variere mye. Med mange forsøk kommer svarene nær sannsynligheten, og de varierer lite. Det kalles store talls lov.

  Eksempel: et program anslår sannsynligheten for en sekser. Med $60$ kast kan én kjøring gi $0{,}13$ og en annen $0{,}20$. Med $60\,000$ kast ligger svaret nesten alltid mellom $0{,}163$ og $0{,}170$, nær $\frac{1}{6} \approx 0{,}167$.

  Slik får du et godt anslag:

  1. Velg mange forsøk, for eksempel $10\,000$ eller flere. Programmet er raskt.
  2. Kjør programmet noen ganger og se om svarene ligger nær hverandre.

  Vanlig feil: å tro at programmet er feil fordi det gir et nytt svar hver gang. En annen feil er å bruke for få forsøk og stole på svaret.
- Skriv ut verdier underveis med `print` for å se hva programmet gjør.

  Når du skriver ut verdier underveis, ser du hva programmet gjør i hver runde. Da er det lettere å forstå programmet og å finne feil. Det fungerer som en sporingstabell som programmet lager selv.

  Slik gjør du det:

  1. Sett en `print` inne i løkka, med variablene du vil følge.
  2. Kjør programmet og se på de første linjene.
  3. Sjekk dem med regning for hånd.

  Eksempel:

  ```python
  kapital = 10000
  år = 0
  while kapital < 12000:
      kapital = kapital * 1.045
      år = år + 1
      print(år, round(kapital))
  ```

  Programmet skriver ut fem linjer: `1 10450`, `2 10920`, `3 11412`, `4 11925` og `5 12462`. Du ser at beløpet passerer $12\,000$ kr i år $5$.

  Vanlig feil: å bare skrive ut svaret til slutt. Blir svaret feil, ser du ikke hvor det gikk galt.
- `while` passer når du ikke vet hvor mange runder som trengs, for eksempel «til beløpet er over 30 000».

  En `for`-løkke passer når du vet hvor mange runder som trengs. En `while`-løkke passer når du ikke vet det på forhånd, men vet når programmet skal stoppe. Løkka går så lenge betingelsen er sann.

  Betingelsen er det motsatte av målet. Vil du vite når beløpet blir over $20\,000$, skal løkka fortsette så lenge beløpet er $20\,000$ eller mindre.

  Eksempel: hvor mange år tar det før $10\,000$ kr med $4{,}5$ prosent rente blir mer enn $20\,000$ kr?

  ```python
  kapital = 10000
  år = 0
  while kapital <= 20000:
      kapital = kapital * 1.045
      år = år + 1
  print(år)
  ```

  Programmet skriver ut $16$. Sjekk: $1{,}045^{15} \approx 1{,}94$ og $1{,}045^{16} \approx 2{,}02$.

  Vanlig feil: å skrive målet som betingelse, `while kapital > 20000`. Da er betingelsen usann fra start, og løkka kjøres aldri.

## Eksamensoppgaver
### eksamen-3: Simuler kast med to terninger
- eksamen: 10. trinn vår 2023
- dato: 2023-05-22
- del: 2
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v23_del2.pdf
- side: 7
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_utrinn_V%C3%A5r_23
- regel: ett-terningkast, relativ-frekvens

#### a)
Petter undersøker hvor ofte summen av to terninger blir 7. Han skriver dette programmet:

```python
import random

antall_kast = int(input("Antall kast: "))
sjuere = 0

for i in range(antall_kast):
    summen = random.randint(1, 6) + random.randint(1, 6)
    if summen == 7:
        sjuere = sjuere + 1

print(sjuere / antall_kast)
```

Forklar hva som skjer når programmet kjøres.

##### Hint
Gå gjennom linjene én for én. Hva teller variabelen `sjuere`?

##### Løsning
Brukeren skriver inn hvor mange kast programmet skal gjøre. For hvert kast trekker programmet to tilfeldige tall fra 1 til 6 og legger dem sammen. Hvis summen er 7, øker telleren `sjuere` med 1. Til slutt skriver programmet ut den relative frekvensen av summen 7, altså andelen av kastene som ga 7.

#### b)
Hva er den teoretiske sannsynligheten for å få summen 7?

##### Hint
Det er 36 mulige utfall med to terninger. Tell parene med sum 7.

##### Løsning
Parene (1, 6), (2, 5), (3, 4), (4, 3), (5, 2) og (6, 1) gir sum 7.
$$P(\text{sum } 7) = \frac{6}{36} = \frac{1}{6} \approx 0{,}167$$

##### Svar
uttrykk: 1/6

#### c)
Hvilken verdi for `antall_kast` vil du anbefale Petter å velge hvis han vil sjekke at programmet gir et svar nær den teoretiske sannsynligheten? Begrunn svaret.

##### Hint
Tenk på store talls lov.

##### Løsning
Petter bør velge et stort tall, for eksempel 10 000 eller 100 000. Med få kast, for eksempel 12, kan andelen sjuere variere mye fra gang til gang. Med mange kast kommer den relative frekvensen nær $\frac{1}{6} \approx 0{,}167$ ifølge store talls lov. Programmet er raskt, så mange kast koster nesten ingenting.

## Øvingsoppgaver
### oving-3: Finn mønsteret med et program
- nivå: middels
- regel: sum-av-tallene-fra-1-til-n

#### a)
Hva skriver programmet ut?

```python
for n in range(1, 8):
    print(n, n**2 - (n - 1)**2)
```

##### Hint
Regn ut $n^2 - (n - 1)^2$ for $n = 1, 2, 3$ og se etter et mønster.

##### Løsning
Programmet skriver ut parene 1 1, 2 3, 3 5, 4 7, 5 9, 6 11 og 7 13. Det andre tallet er oddetallene i rekkefølge.

#### b)
Forklar mønsteret algebraisk.

##### Hint
Bruk andre kvadratsetning på $(n - 1)^2$.

##### Løsning
$$n^2 - (n - 1)^2 = n^2 - (n^2 - 2n + 1) = 2n - 1$$
$2n - 1$ er oddetall nummer $n$. Programmet viste mønsteret, og algebraen beviser at det gjelder for alle $n$.

### oving-4: Når passerer sparingen 30 000 kroner?
- nivå: vanskelig
- regel: vekst-ar-for-ar

#### a)
Du setter inn 20 000 kroner med 4,5 % rente per år. Skriv et program som finner hvor mange hele år det tar før beløpet er mer enn 30 000 kroner, og finn svaret.

##### Hint
Bruk en `while`-løkke som går så lenge beløpet er 30 000 eller mindre. Gang med 1.045 og tell årene.

##### Løsning
```python
kapital = 20000
år = 0

while kapital <= 30000:
    kapital = kapital * 1.045
    år = år + 1

print(år, round(kapital))
```
Programmet skriver ut at det tar 10 år. Kontroll:
$$20\,000 \cdot 1{,}045^9 \approx 29\,722, \qquad 20\,000 \cdot 1{,}045^{10} \approx 31\,059$$

##### Svar
[år] tall: 10

## Flervalg
### flervalg-1
- regel: ett-terningkast

Hvilke tall kan `random.randint(1, 6)` gi?

- [x] $1, 2, 3, 4, 5$ og $6$
  Riktig. I `randint` er begge endepunktene med, så det fungerer som en vanlig terning.
- [ ] $1, 2, 3, 4$ og $5$
  Du har tenkt som i `range(1, 6)`, der sluttallet ikke er med. I `randint` er $6$ med.
- [ ] $0, 1, 2, 3, 4, 5$ og $6$
  `randint(1, 6)` starter på $1$, ikke på $0$.
- [ ] $0, 1, 2, 3, 4$ og $5$
  Det er tallene i `range(6)`. `randint(1, 6)` gir tallene fra og med $1$ til og med $6$.

### flervalg-2
- regel: ett-terningkast

Du kaster én vanlig terning. Hva er sannsynligheten for å få et tall som er større enn $4$?

- [x] $\frac{1}{3}$
  Riktig. $5$ og $6$ er større enn $4$. Det er $2$ av $6$ utfall: $\frac{2}{6} = \frac{1}{3}$.
- [ ] $\frac{1}{6}$
  Du har bare telt ett utfall. Både $5$ og $6$ er større enn $4$.
- [ ] $\frac{2}{3}$
  $\frac{4}{6} = \frac{2}{3}$ er sannsynligheten for $4$ eller mindre. Spørsmålet gjelder større enn $4$.
- [ ] $\frac{1}{2}$
  Du har tatt med $4$. «Større enn $4$» betyr $5$ og $6$, altså $\frac{2}{6}$.

### flervalg-3
- regel: relativ-frekvens

Et program kaster en terning $500$ ganger og får $90$ seksere. Hva er den relative frekvensen av seksere?

- [x] $0{,}18$
  Riktig. $\frac{k}{n} = \frac{90}{500} = 0{,}18$. Det er nær sannsynligheten $\frac{1}{6} \approx 0{,}167$, men ikke lik.
- [ ] $5{,}56$
  Du har delt antall forsøk på antall seksere: $\frac{500}{90}$. Relativ frekvens er $\frac{k}{n}$.
- [ ] $0{,}167$
  $0{,}167$ er den teoretiske sannsynligheten. Den relative frekvensen regner du ut fra forsøkene: $\frac{90}{500}$.
- [ ] $90$
  $90$ er antall seksere. Relativ frekvens er andelen, så du må dele på antall kast.

### flervalg-4
- regel: relativ-frekvens

Et program anslår sannsynligheten for en sekser. Hvilket valg gir trolig svaret nærmest $\frac{1}{6}$?

- [x] $60\,000$ kast
  Riktig. Store talls lov: med mange forsøk kommer den relative frekvensen nær sannsynligheten.
- [ ] $60$ kast
  Med $60$ kast kan svaret variere mye fra gang til gang, for eksempel mellom $0{,}13$ og $0{,}20$.
- [ ] $6$ kast
  Med bare $6$ kast er det vanlig å få ingen eller flere seksere. Svaret blir svært usikkert.
- [ ] Alle gir nøyaktig $\frac{1}{6}$
  Tilfeldige forsøk gir nesten aldri nøyaktig det forventede tallet. Svaret varierer fra kjøring til kjøring.

### flervalg-5
- regel: sum-av-tallene-fra-1-til-n

Hva er $1 + 2 + 3 + \dots + 50$?

- [x] $1275$
  Riktig. $\frac{n(n + 1)}{2} = \frac{50 \cdot 51}{2} = 1275$.
- [ ] $2550$
  Du har glemt å dele på $2$. $50 \cdot 51 = 2550$ er det dobbelte av summen.
- [ ] $1225$
  Det er summen fra $1$ til $49$, som en løkke med `range(1, 50)` gir. Da kommer ikke $50$ med.
- [ ] $1250$
  Du har regnet $\frac{50 \cdot 50}{2}$. Formelen er $\frac{n(n + 1)}{2}$.

### flervalg-6
- regel: sum-av-tallene-fra-1-til-n

Et program skal regne ut $1 + 2 + \dots + 100$ med en løkke. Hva skal stå i `for i in ...:`?

- [x] `range(1, 101)`
  Riktig. Sluttallet er ikke med, så du må skrive $101$ for å få med $100$. Summen blir $5050$.
- [ ] `range(1, 100)`
  Da kommer ikke $100$ med, og summen blir $4950$.
- [ ] `range(100)`
  Den gir $0, 1, \dots, 99$. Tallet $100$ kommer ikke med, og summen blir $4950$.
- [ ] `range(0, 100)`
  Det er det samme som `range(100)`: $0$ til $99$. Summen blir $4950$.

### flervalg-7
- regel: vekst-ar-for-ar

Kapitalen skal øke med $3$ % hvert år. Hvilken linje skal stå i løkka?

- [x] `kapital = kapital * 1.03`
  Riktig. En økning på $3$ % gir vekstfaktoren $1{,}03$. Python bruker punktum som desimaltegn.
- [ ] `kapital = kapital * 0.03`
  Da blir kapitalen bare $3$ % av det den var. Vekstfaktoren ved økning er $1 + 0{,}03$.
- [ ] `kapital = kapital * 3`
  Da blir kapitalen tre ganger så stor hvert år, som er $200$ % økning.
- [ ] `kapital = kapital * 1.3`
  $1{,}3$ betyr $30$ % økning. $3$ % gir $1{,}03$.

### flervalg-8
- regel: vekst-ar-for-ar

Hva skriver programmet ut?

```python
kapital = 5000
for år in range(2):
    kapital = kapital * 1.04
print(round(kapital))
```

- [x] $5408$
  Riktig. Løkka går to ganger: $5000 \cdot 1{,}04^2 = 5408$.
- [ ] $5400$
  Du har lagt til $200$ kr to ganger, som ved lineær vekst. Andre runde er det $4$ % av $5200$, altså $208$ kr.
- [ ] $5200$
  Du har bare regnet én runde. `range(2)` gir to runder, med $0$ og $1$.
- [ ] $5624$
  Du har regnet tre runder. `range(2)` gir $0$ og $1$, altså to runder.

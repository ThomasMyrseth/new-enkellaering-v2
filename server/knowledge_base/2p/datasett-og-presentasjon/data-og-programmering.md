---
tittel: Data og programmering
rekkefølge: 3
---
Med et kort Python-program kan du regne ut statistikk for store datasett. På eksamen skal du ofte lese et program og forklare hva det regner ut.

## Regler
- **Antall og sum i en liste**: `len(L)` gir antall tall, og `sum(L)` gir summen. Gjennomsnittet er $$\bar{x} = \frac{\text{sum}(L)}{\text{len}(L)}$$

  En liste i Python er en rekke med tall i hakeparenteser, for eksempel `L = [3, 8, 5, 6, 8]`. Funksjonen `len(L)` teller hvor mange tall lista har. Funksjonen `sum(L)` legger sammen alle tallene. Gjennomsnittet $\bar{x}$ er summen delt på antallet, akkurat som når du regner for hånd.

  Med disse to funksjonene kan du finne gjennomsnittet av tusenvis av tall med én linje kode. Det er derfor programmering er nyttig for store datasett.

  Eksempel: for `L = [3, 8, 5, 6, 8]` er `len(L)` lik 5 og `sum(L)` lik 30.

  $$\bar{x} = \frac{30}{5} = 6$$

  Python skriver ut `6.0`, med punktum som desimaltegn.

  Vanlig feil: å tro at `len(L)` teller bare ulike tall. Tallet 8 står to ganger og telles to ganger.
- **Telle verdier som oppfyller et krav**: gå gjennom lista med en `for`-løkke og øk en teller med 1 når kravet er oppfylt.

  En `for`-løkke går gjennom lista ett tall om gangen. En teller er en variabel som starter på 0. For hvert tall sjekker en `if`-setning kravet. Er kravet oppfylt, øker telleren med 1. Når løkka er ferdig, er telleren lik antall tall som oppfyller kravet.

  Bruk dette når du skal finne hvor mange observasjoner som er over, under eller lik en grense.

  Eksempel: hvor mange tall er minst 10?

  ```python
  L = [7, 12, 3, 15, 9, 11]
  antall = 0
  for x in L:
      if x >= 10:
          antall = antall + 1
  print(antall)
  ```

  Tallene 12, 15 og 11 oppfyller kravet, så programmet skriver ut `3`.

  Vanlig feil: å skrive `antall = 0` inne i løkka. Da starter telleren på nytt for hvert tall. Pass også på ulikheten: «mer enn 10» er `x > 10`, mens «minst 10» er `x >= 10`.
- **Relativ frekvens** fra en telling: $$\frac{\text{teller}}{\text{len}(L)}$$

  Når programmet har telt hvor mange verdier som oppfyller et krav, finner du den relative frekvensen ved å dele telleren på antall tall i lista. Det er den samme regelen som $\frac{f}{n}$. Telleren er frekvensen $f$, og `len(L)` er $n$.

  I Python skriver du `antall / len(L)`. Svaret er et desimaltall mellom 0 og 1. Gang med 100 hvis du vil ha prosent.

  Eksempel: i lista `[7, 12, 3, 15, 9, 11]` er det 3 tall som er minst 10, og lista har 6 tall.

  $$\frac{3}{6} = 0{,}5 = 50\,\%$$

  Python skriver ut `0.5`. I svaret ditt skriver du 0,5 eller 50 %.

  Vanlig feil: å dele på antall tall som ikke oppfyller kravet. Du skal dele på alle, altså `len(L)`.

## Nøkkelpunkter
- Les programmet linje for linje og skriv hva hver variabel inneholder.

  Et program kjøres ovenfra og ned, én linje om gangen. En variabel kan få en ny verdi underveis. Skal du forstå hva programmet gjør, må du følge med på hva hver variabel inneholder etter hver linje. En enkel tabell gjør dette oversiktlig.

  Slik gjør du det:
  1. Skriv opp alle variablene.
  2. Gå gjennom programmet linje for linje, og noter den nye verdien hver gang en variabel endres.
  3. I en løkke noterer du verdiene for hver runde.
  4. Til slutt ser du hva som skrives ut, og hva det betyr.

  Eksempel:

  ```python
  L = [2, 5, 8]
  s = 0
  for x in L:
      s = s + x
  print(s / len(L))
  ```

  `s` starter på 0. Etter første runde er `s` lik 2, så 7, og til slutt 15. Programmet skriver ut $\frac{15}{3} = 5$, altså `5.0`. Programmet regner ut gjennomsnittet.

  Vanlig feil: å gjette ut fra variabelnavnene. Følg verdiene.
- Kommentarer etter `#` forklarer koden og blir ikke kjørt.

  Alt som står etter tegnet `#` på en linje, er en kommentar. Python hopper over kommentarer når programmet kjøres. De er skrevet for mennesker, for å forklare hva koden gjør.

  Bruk kommentarene når du skal lese et program på eksamen. De gir ofte et hint om hva en variabel er. Skriv også gjerne egne kommentarer når du lager et program. Det viser at du forstår koden.

  Eksempel:

  ```python
  m = s / n  # gjennomsnittet
  ```

  Linjen regner ut `s / n` og lagrer svaret i `m`. Teksten «gjennomsnittet» påvirker ikke svaret.

  Vanlig feil: å tro at en kommentar endrer det programmet gjør. Det er bare koden foran `#` som kjøres. Står det noe annet i kommentaren enn det koden gjør, er det koden som gjelder.
- I Python er `/` deling og `**` potens. `round(x, 1)` runder av til én desimal.

  Python bruker andre tegn enn kalkulatoren for noen regnearter. `/` betyr deling, og `**` betyr potens. Funksjonen `round(x, 1)` runder av tallet `x` til én desimal. Med `round(x, 2)` får du to desimaler.

  Dette trenger du når du skal lese eller skrive programmer for vekst, gjennomsnitt og andeler.

  Eksempel:
  - `7 / 2` gir `3.5`.
  - `2 ** 3` gir `8`, altså $2^3$.
  - `round(3.456, 1)` gir `3.5`.
  - `1000 * 1.05 ** 10` gir verdien etter 10 år med 5 % vekst, omtrent `1628.89`.

  Vanlig feil: å skrive `2^3` for potens. I Python betyr `^` noe helt annet, og `2^3` gir `1`. En annen feil er å bruke komma som desimaltegn. Python bruker punktum, så du skriver `1.05`, ikke `1,05`.
- Sjekk et program ved å regne ut svaret for hånd for en liten liste.

  Et program kan inneholde små feil som gir feil svar uten at du merker det. Den sikreste kontrollen er å prøve programmet på en liste som er så kort at du kan regne svaret i hodet. Gir programmet det samme svaret, er det trolig riktig.

  Slik gjør du det:
  1. Lag en kort liste med tre eller fire tall.
  2. Ta med et tall som ligger akkurat på grensen i kravet.
  3. Regn ut for hånd hva programmet skal skrive ut.
  4. Kjør programmet og sammenlign.

  Eksempel: et program skal telle hvor mange tall som er mer enn 10. Prøv med `L = [4, 11, 10]`. Bare 11 er mer enn 10, så svaret skal være 1. Skriver programmet ut 2, har det brukt `>=` i stedet for `>`.

  Vanlig feil: å teste bare med lange lister. Da er det vanskelig å vite hva svaret skal være.

## Eksamensoppgaver
### eksamen-4: Hva regner programmet ut?
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 12
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: antall-og-sum-i-en-liste

#### a)
Marius har laget programmet nedenfor. Når det kjøres, skrives `Resultat: 12.0` ut. Hva forteller verdien?

```python
L = [4, 7, 10, 15, 24]
n = len(L)
s = sum(L)
m = s / n
print("Resultat:", m)
```

##### Hint
Hva er `n` og `s` for denne lista? Hva får du når du deler summen på antallet?

##### Løsning
`n` er antall tall i lista, 5, og `s` er summen, 60. Programmet regner ut
$$\frac{60}{5} = 12$$
Verdien 12 er gjennomsnittet av tallene i lista.

## Øvingsoppgaver
### oving-4: Tell verdier over en grense
- nivå: vanskelig
- regel: telle-verdier-som-oppfyller-et-krav, relativ-frekvens

#### a)
Lista `T = [12, 5, 8, 17, 3, 9, 14, 6, 11, 15]` viser hvor mange minutter ti elever brukte på skoleveien. Skriv et program som teller hvor mange elever som brukte mer enn 10 minutter, og regner ut den relative frekvensen. Hva skrives ut?

##### Hint
Start med `antall = 0`. Gå gjennom lista med `for t in T:` og bruk `if t > 10:`.

##### Løsning
```python
T = [12, 5, 8, 17, 3, 9, 14, 6, 11, 15]
antall = 0
for t in T:
    if t > 10:
        antall = antall + 1
print(antall, antall / len(T))
```
Programmet skriver ut `5 0.5`. Fem elever brukte mer enn 10 minutter, som er en relativ frekvens på 0,5, altså 50 %.

##### Svar
[antall elever] tall: 5
[relativ frekvens (desimaltall)] tall: 0,5

## Flervalg
### flervalg-1
- regel: antall-og-sum-i-en-liste

Hva skriver programmet ut?

```python
L = [3, 8, 5, 6, 8]
print(sum(L) / len(L))
```

- [x] `6.0`
  Riktig. `sum(L)` er 30 og `len(L)` er 5, så programmet skriver ut $\frac{30}{5} = 6$, altså `6.0`.
- [ ] `7.5`
  Du har talt 8 bare én gang og fått `len(L)` lik 4. `len(L)` teller alle tallene, også de som står flere ganger.
- [ ] `30`
  30 er summen. Programmet deler summen på antallet.
- [ ] `5`
  5 er antallet, `len(L)`. Programmet deler summen på antallet.

### flervalg-2
- regel: antall-og-sum-i-en-liste

`L = [4, 4, 9, 2, 4]`. Hva er `len(L)`?

- [x] 5
  Riktig. Lista har fem tall, og `len(L)` teller alle.
- [ ] 3
  Du har bare talt de ulike tallene, 4, 9 og 2. `len(L)` teller hvert tall, også når det står flere ganger.
- [ ] 23
  23 er summen, `sum(L)`. `len(L)` gir antall tall.
- [ ] 4
  4 er tallet som står flest ganger. `len(L)` gir antall tall i lista.

### flervalg-3
- regel: telle-verdier-som-oppfyller-et-krav

Hva skriver programmet ut?

```python
L = [10, 12, 3, 15, 9, 11]
antall = 0
for x in L:
    if x > 10:
        antall = antall + 1
print(antall)
```

- [x] `3`
  Riktig. Bare 12, 15 og 11 er større enn 10. Tallet 10 er ikke større enn 10.
- [ ] `4`
  Du har tatt med 10. `x > 10` betyr strengt større enn 10. «Minst 10» ville vært `x >= 10`.
- [ ] `38`
  Du har lagt sammen tallene som er større enn 10. Telleren øker med 1 for hvert tall, ikke med tallet selv.
- [ ] `1`
  Det er svaret hvis `antall = 0` står inne i løkka. Her står den før løkka, så telleren starter bare én gang.

### flervalg-4
- regel: telle-verdier-som-oppfyller-et-krav

Et program skal telle hvor mange tall i lista som er **minst** 10. Hvilken betingelse skal stå i `if`-setningen?

- [x] `x >= 10`
  Riktig. «Minst 10» betyr 10 eller mer, så 10 skal også telles.
- [ ] `x > 10`
  Da teller du bare tall som er større enn 10. Tallet 10 blir ikke med.
- [ ] `x <= 10`
  Da teller du tallene som er høyst 10. Det er motsatt vei.
- [ ] `x == 10`
  Da teller du bare tall som er akkurat 10. «Minst 10» tar med alle tall fra 10 og oppover.

### flervalg-5
- regel: relativ-frekvens

Hva skriver programmet ut?

```python
L = [7, 12, 3, 15, 9, 11]
antall = 0
for x in L:
    if x >= 10:
        antall = antall + 1
print(antall / len(L))
```

- [x] `0.5`
  Riktig. Telleren blir 3, og lista har 6 tall: $\frac{3}{6} = 0{,}5$.
- [ ] `1.0`
  Du har delt på antall tall som ikke oppfyller kravet, 3. Programmet deler på alle tallene, `len(L)`.
- [ ] `3`
  3 er telleren. Programmet deler telleren på antall tall i lista.
- [ ] `50`
  50 % er det samme som $0{,}5$, men Python ganger ikke med 100. Programmet skriver ut desimaltallet.

### flervalg-6
- regel: relativ-frekvens

Et program finner at 4 av de 20 tallene i en liste oppfyller et krav. Hva er den relative frekvensen?

- [x] $0{,}2$
  Riktig. $\frac{4}{20} = 0{,}2$, altså 20 %.
- [ ] $0{,}25$
  Du har delt på de 16 tallene som ikke oppfyller kravet. Del på alle, `len(L)` = 20.
- [ ] 5
  Du har delt 20 på 4. Telleren står over brøkstreken: $\frac{4}{20}$.
- [ ] 4
  4 er frekvensen. Den relative frekvensen er frekvensen delt på antall tall.

---
tittel: Sentralmål med programmering
rekkefølge: 2
---
Med noen få linjer kode kan et program finne gjennomsnitt, median og største verdi i et datasett av hvilken som helst størrelse. Eleven skal både lese, skrive og rette slike program.

## Regler
- **Gjennomsnitt i Python**: $$\text{gjennomsnitt} = \frac{\texttt{sum(data)}}{\texttt{len(data)}}$$

  Gjennomsnittet finner du ved å legge sammen alle verdiene og dele på hvor mange verdier det er. I Python gjør `sum(data)` det første, og `len(data)` gir antallet. Brøkstreken betyr at du deler. I koden skriver du `sum(data) / len(data)`.

  Gjennomsnittet er det hver verdi ville vært hvis alt ble fordelt likt. Tenk på godteri: legg alt i én haug og del likt på alle.

  Eksempel: Fem elever leste 3, 8, 5, 6 og 3 bøker.

  ```python
  data = [3, 8, 5, 6, 3]
  print(sum(data) / len(data))
  ```

  Summen er 25 og antallet er 5:

  $$\frac{25}{5} = 5$$

  Python skriver `5.0`. Punktum er desimaltegnet i Python, så `5.0` betyr $5{,}0$.

  Vanlig feil: å skrive `sum(data) / 5`, med antallet tastet inn for hånd. Endrer du listen, blir svaret feil. Bruk alltid `len(data)`.
- **Plassen til medianen** (sorter først med `sorted(data)`; $n$ er et oddetall): $$\text{plass} = \frac{n + 1}{2}$$

  Medianen er den midterste verdien når verdiene står sortert fra minst til størst. $n$ er antall verdier. Når $n$ er et oddetall, står medianen på plass $\frac{n + 1}{2}$ når du teller fra 1.

  Hvorfor? Med 7 verdier er det 3 verdier på hver side av den midterste. Den midterste er da nummer 4, og $\frac{7 + 1}{2} = 4$.

  Du må sortere først. Står verdiene hulter til bulter, er den midterste i listen ikke medianen. I Python gir `sorted(data)` en sortert kopi av listen.

  Eksempel: Listen `[8, 3, 9, 1, 6]` blir `[1, 3, 6, 8, 9]` sortert. Her er $n = 5$:

  $$\text{plass} = \frac{5 + 1}{2} = 3$$

  Den tredje verdien er 6, så medianen er 6. I Python skriver du `sorted(data)[2]`, fordi Python teller fra 0. Er $n$ et partall, er det to verdier i midten. Da er medianen gjennomsnittet av de to.

  Vanlig feil: å ta den midterste verdien uten å sortere. I den usorterte listen står 9 i midten, men medianen er 6.

## Nøkkelpunkter
- Python har innebygde funksjoner: `sum`, `len`, `max`, `min` og `sorted`.

  En funksjon er en ferdig kommando som gjør en jobb for deg. Du skriver navnet og setter listen i parentes. Python har mange slike innebygd, så du slipper å skrive løkkene selv.

  `sum(data)` legger sammen alle verdiene. `len(data)` gir antall verdier. `max(data)` gir den største verdien, og `min(data)` gir den minste. `sorted(data)` gir en ny liste sortert fra minst til størst.

  Eksempel:

  ```python
  data = [4, 9, 2, 7]
  print(sum(data), len(data), max(data), min(data))
  print(sorted(data))
  ```

  Første `print` skriver ut `22 4 9 2`. Den andre skriver ut `[2, 4, 7, 9]`. Variasjonsbredden er `max(data) - min(data)`, altså $9 - 2 = 7$.

  Vanlig feil: å tro at `sorted(data)` endrer selve listen. Den lager en ny liste, og `data` er som før.
- Python teller plasser fra 0. Den midterste av 7 sorterte verdier er derfor `sorted(data)[3]`, ikke `[4]`.

  Hver verdi i en liste har et plassnummer. Python gir den første verdien plass 0, den andre plass 1, og så videre. Derfor er plassnummeret i Python alltid én mindre enn når du teller på vanlig måte.

  Med 7 sorterte verdier er medianen nummer $\frac{7 + 1}{2} = 4$ når du teller fra 1. I Python er det plass $4 - 1 = 3$. Derfor skriver du `sorted(data)[3]`.

  Eksempel: Listen `[5, 1, 8, 3, 9, 2, 7]` blir `[1, 2, 3, 5, 7, 8, 9]` sortert. Plassene i Python er 0, 1, 2, 3, 4, 5 og 6. `sorted(data)[3]` gir `5`, som er medianen. `sorted(data)[4]` ville gitt `7`, og det er feil.

  Vanlig feil: å bruke `[7]` for den siste av 7 verdier. Den plassen finnes ikke, og Python gir feilmelding. Den siste verdien står på plass 6.
- Bruk programmering når datasettet er stort, for eksempel svarene fra hele skolen i en spørreundersøkelse.

  Med fem eller ti verdier går det raskt å regne for hånd. Med hundrevis av verdier tar det lang tid, og det er lett å gjøre feil. Et program trenger like få linjer for 500 verdier som for 5, og det gjør ikke slurvefeil.

  Tenk deg at alle elevene på skolen svarer på hvor mange minutter skoleveien tar. For hånd må du legge sammen hundrevis av tall. Med Python er gjennomsnittet én linje: `sum(data) / len(data)`.

  Eksempel: 351 elever svarte. Antallet er et oddetall, så du finner plassen til medianen slik:

  $$\frac{351 + 1}{2} = 176$$

  Medianen er verdi nummer 176 når du teller fra 1. I Python blir det `sorted(data)[175]`.

  Tips: for et lite datasett er det ofte raskere å regne i hodet. Velg verktøy etter hvor stort datasettet er.
- Sjekk svaret fra programmet med et overslag eller en liten testliste.

  Programmet gjør nøyaktig det du har skrevet, også når du har skrevet feil. Derfor må du sjekke at svaret er rimelig.

  Overslag: Gjennomsnittet må ligge mellom den minste og den største verdien. Er alle temperaturene mellom $-8$ og $-1$ grader, kan gjennomsnittet ikke være 0 eller 20. Testliste: Kjør programmet på en kort liste der du vet svaret. Ta med negative tall og like verdier.

  Eksempel: Programmet skal finne gjennomsnittet av `[4, 6, 8, 10]`. Summen er 28, så svaret skal være $28 : 4 = 7$. Programmet skriver ut `5.6`. Det er $28 : 5$, så programmet deler på feil tall. Noen har skrevet `sum(data) / 5` i stedet for `sum(data) / len(data)`.

  Vanlig feil: å stole på svaret fordi programmet ikke ga feilmelding. Et program kan kjøre helt fint og likevel gi feil svar.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Les programmet
- nivå: middels
- regel: gjennomsnitt-i-python, plassen-til-medianen

#### a)
Hva skriver programmet ut?

```python
data = [4, 9, 2, 7, 9, 5, 6]
print(sum(data) / len(data))
print(sorted(data)[3])
```

##### Hint
Regn ut summen og antallet. Sorter listen og finn plass nummer 3 når du teller fra 0.

##### Løsning
Summen er 42, og antallet er 7, så første linje gir gjennomsnittet:
$$\frac{42}{7} = 6$$
Python skriver `6.0`. Sortert liste: `[2, 4, 5, 6, 7, 9, 9]`. Plass 3 (fra 0) er `6`, som er medianen.

##### Svar
[første linje] tall: 6
[andre linje] tall: 6

### oving-4: Finn feilen i programmet
- nivå: vanskelig
- regel: gjennomsnitt-i-python

#### a)
En elev vil finne den største verdien i en liste med temperaturer:

```python
data = [-5, -3, -8, -1]
storst = 0
for x in data:
    if x > storst:
        storst = x
print(storst)
```

Hva skriver programmet ut, og hva er galt? Rett programmet.

##### Hint
Følg variabelen `storst`. Blir noen av verdiene i listen noen gang større enn startverdien?

##### Løsning
Programmet skriver ut `0`, men den største verdien i listen er $-1$. Feilen er at `storst` starter på 0, som er større enn alle tallene i listen. Start med den første verdien i listen i stedet:

```python
storst = data[0]
```

Da skriver programmet ut `-1`. Testen viser at et program bør prøves med negative tall også.

##### Svar
[programmet skriver ut] tall: 0
[riktig største verdi] tall: -1

## Flervalg
### flervalg-1
- regel: gjennomsnitt-i-python

Hva skriver programmet ut?

```python
data = [3, 8, 5, 6, 3]
print(sum(data) / len(data))
```

- [x] $5{,}0$
  Riktig. Summen er $25$ og antallet er $5$, så $\frac{25}{5} = 5$. Python skriver `5.0`.
- [ ] $25$
  Det er bare summen. Programmet deler summen på `len(data)`, som er $5$.
- [ ] $6{,}25$
  Du har delt på $4$. Listen har fem verdier, så `len(data)` er $5$.
- [ ] $0{,}2$
  Du har delt antallet på summen: $\frac{5}{25}$. Det er summen som deles på antallet.

### flervalg-2
- regel: gjennomsnitt-i-python

Hva skriver programmet ut?

```python
data = [4, 6, 8, 10]
print(sum(data) / 5)
```

- [x] $5{,}6$
  Riktig. Summen er $28$, og programmet deler på $5$: $\frac{28}{5} = 5{,}6$. Programmet har en feil: det skulle delt på `len(data)`.
- [ ] $7{,}0$
  Det er det riktige gjennomsnittet, $\frac{28}{4}$. Men programmet deler på $5$, ikke på `len(data)`.
- [ ] $28$
  Det er bare summen. Programmet deler summen på $5$.
- [ ] $140$
  Du har ganget med $5$. I Python betyr `/` delt på: $\frac{28}{5} = 5{,}6$.

### flervalg-3
- regel: plassen-til-medianen

En sortert liste har $9$ verdier. På hvilken plass står medianen når du teller fra $1$?

- [x] $5$
  Riktig. $\frac{9 + 1}{2} = 5$. Da er det fire verdier på hver side.
- [ ] $4{,}5$
  Du har regnet $\frac{9}{2}$. Med et oddetall antall verdier bruker du $\frac{n + 1}{2} = 5$.
- [ ] $4$
  Det er plassen i Python, som teller fra $0$. Teller du fra $1$, er det plass $5$.
- [ ] $10$
  Du har glemt å dele på $2$. $\frac{9 + 1}{2} = 5$.

### flervalg-4
- regel: plassen-til-medianen

Hva er medianen av `data = [8, 3, 9, 1, 6]`?

- [x] $6$
  Riktig. Sortert blir listen `[1, 3, 6, 8, 9]`. Plassen er $\frac{5 + 1}{2} = 3$, og den tredje verdien er $6$.
- [ ] $9$
  $9$ står i midten av den usorterte listen. Du må sortere først: `[1, 3, 6, 8, 9]`.
- [ ] $8$
  Du har brukt plass $3$ og telt fra $0$, slik Python gjør. Plass $3$ fra $1$ er `sorted(data)[2]`, som er $6$.
- [ ] $5{,}4$
  Det er gjennomsnittet, $\frac{27}{5}$. Medianen er den midterste verdien i den sorterte listen.

### flervalg-5
- regel: plassen-til-medianen

Listen `data` har $7$ verdier. Hvilken kode gir medianen?

- [x] `sorted(data)[3]`
  Riktig. Medianen er verdi nummer $\frac{7 + 1}{2} = 4$ fra $1$. Python teller fra $0$, så det er plass $3$.
- [ ] `sorted(data)[4]`
  Du har telt fra $1$. Python teller fra $0$, så verdi nummer $4$ står på plass $3$.
- [ ] `data[3]`
  Listen er ikke sortert. Den midterste verdien i en usortert liste er ikke medianen.
- [ ] `sum(data) / len(data)`
  Det er gjennomsnittet, ikke medianen.

### flervalg-6
- regel: plassen-til-medianen

$351$ elever svarte på en undersøkelse. Hvilken plass har medianen når du teller fra $1$?

- [x] $176$
  Riktig. $\frac{351 + 1}{2} = 176$. I Python blir det `sorted(data)[175]`.
- [ ] $175{,}5$
  Du har regnet $\frac{351}{2}$. Med et oddetall antall verdier bruker du $\frac{n + 1}{2} = 176$.
- [ ] $175$
  Det er plassen i Python, som teller fra $0$. Teller du fra $1$, er det plass $176$.
- [ ] $352$
  Du har glemt å dele på $2$. $\frac{351 + 1}{2} = 176$.

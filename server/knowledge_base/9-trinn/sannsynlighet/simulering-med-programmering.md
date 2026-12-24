---
tittel: Simulering med programmering
rekkefølge: 3
---
Med et program kan vi gjennomføre tusenvis av tilfeldige forsøk på et øyeblikk. Den relative frekvensen fra simuleringen gir et anslag for sannsynligheten, som vi kan sammenligne med den teoretiske.

## Regler
- **Tilfeldig heltall i Python** (`random.randint(a, b)`): $$\text{et tilfeldig tall i } \{a, a + 1, \dots, b\}$$

  `random.randint(a, b)` gir et tilfeldig helt tall fra og med $a$ til og med $b$. Alle tallene er like sannsynlige. Det gjør funksjonen til en datamaskin-terning eller en datamaskin-mynt.

  Eksempel: `random.randint(1, 6)` gir ett av tallene 1, 2, 3, 4, 5 og 6, hvert med sannsynlighet $\frac{1}{6}$. Det er et terningkast. `random.randint(0, 1)` gir 0 eller 1, og kan brukes som et myntkast.

  ```python
  import random

  kast = random.randint(1, 6)
  print(kast)
  ```

  Programmet skriver ut et tilfeldig tall fra 1 til 6. Kjører du det igjen, kan du få et annet tall.

  Vanlig feil: å tro at det siste tallet ikke er med, slik som i `range(1, 6)`. `range(1, 6)` gir 1 til 5, men `random.randint(1, 6)` kan også gi 6.
- **Anslag fra simulering** ($n$ gjentakelser): $$P(A) \approx \frac{\text{antall ganger } A \text{ skjedde}}{n}$$

  En simulering er et forsøk som datamaskinen gjør for deg. Du lar programmet gjenta forsøket $n$ ganger og teller hvor mange ganger $A$ skjedde. Den relative frekvensen er et anslag for sannsynligheten. Det står $\approx$ fordi svaret bygger på tilfeldige forsøk og ikke blir helt nøyaktig.

  Eksempel: Et program kaster en terning 5000 ganger og får sekser 838 ganger.

  $$P(6) \approx \frac{838}{5000} \approx 0{,}17$$

  Den teoretiske sannsynligheten er $\frac{1}{6} \approx 0{,}17$, så anslaget passer godt.

  Bruk simulering når sannsynligheten er vanskelig å regne ut, eller når du vil sjekke en utregning.

  Vanlig feil: å dele på antall ganger $A$ ikke skjedde. Nevneren er alltid alle gjentakelsene, $n$.
- **Forventet antall** ($n$ forsøk): $$\text{forventet antall} = n \cdot P(A)$$

  Forventet antall er hvor mange ganger du regner med at $A$ skjer i $n$ forsøk. Du ganger antall forsøk med sannsynligheten. Har $A$ sannsynlighet $\frac{1}{6}$, skjer $A$ omtrent hver sjette gang.

  Eksempel: Du kaster en terning 600 ganger.

  $$\text{forventet antall seksere} = 600 \cdot \frac{1}{6} = 100$$

  I virkeligheten får du sjelden nøyaktig 100. Du kan for eksempel få 93 eller 108. Forventet antall er det du får i gjennomsnitt hvis du gjentar hele forsøket mange ganger.

  Bruk forventet antall til å sjekke en simulering. Ligger telleren i programmet langt unna, kan det være en feil i koden.

  Vanlig feil: å tro at du skal få nøyaktig det forventede antallet. Det er et omtrentlig tall.

## Nøkkelpunkter
- En simulering erstatter mange virkelige forsøk. Jo flere gjentakelser, desto sikrere anslag.

  I stedet for å kaste en mynt tusen ganger for hånd, lar du datamaskinen gjøre det på et øyeblikk. Programmet gjør det samme forsøket om og om igjen og teller resultatene.

  Store talls lov gjelder også her. Med få gjentakelser kan anslaget bli langt unna. Med mange gjentakelser kommer det nær den virkelige sannsynligheten.

  Eksempel: Et program kaster en mynt. Med 10 gjentakelser kan det gi en andel kron på 0,3. Med 10 000 gjentakelser blir andelen som regel svært nær 0,5, for eksempel 0,497.

  Slik får du flere gjentakelser: Endre tallet i `range`, for eksempel fra `range(10)` til `range(10000)`. Husk å dele på det samme tallet til slutt.
- `random.random()` gir et desimaltall mellom 0 og 1, så `random.random() < 0.3` blir sant i omtrent 30 % av tilfellene.

  `random.random()` gir et tilfeldig desimaltall fra og med 0 og opp til 1, altså i intervallet $[0, 1\rangle$. Alle deler av intervallet er like sannsynlige. Delen fra 0 til 0,3 er 30 % av hele intervallet. Derfor havner tallet under 0,3 i omtrent 30 % av tilfellene.

  Bruk dette når utfallene ikke er like sannsynlige, for eksempel en spiller som scorer på 70 % av straffene.

  ```python
  import random

  treff = 0
  for i in range(1000):
      if random.random() < 0.7:
          treff = treff + 1

  print(treff)
  ```

  Programmet skriver ut et tall nær 700.

  Vanlig feil: å skrive komma som desimaltegn i Python, som `0,7`. Python bruker punktum. Med komma får du en feilmelding.
- Kjør programmet flere ganger. Svaret varierer litt hver gang, fordi forsøkene er tilfeldige.

  En simulering bygger på tilfeldige tall. Hver gang du kjører programmet, får du nye tilfeldige tall og derfor et litt annet svar. Det er ikke en feil. Det viser at svaret er et anslag.

  Eksempel: Et program kaster to terninger 10 000 ganger og finner andelen like terninger. Tre kjøringer kan for eksempel gi 0,1652, 0,1689 og 0,1671. Alle er nær den teoretiske sannsynligheten $\frac{1}{6} \approx 0{,}1667$.

  Slik bruker du det:

  1. Kjør programmet tre eller fire ganger.
  2. Se hvor mye svarene varierer.
  3. Varierer de mye, øker du antall gjentakelser.

  Tips: Oppgi svaret med få desimaler, for eksempel 0,17. De siste desimalene endrer seg uansett fra kjøring til kjøring.
- Sammenlign alltid simuleringen med den teoretiske sannsynligheten når den kan regnes ut.

  Når sannsynligheten kan regnes ut, har du en fasit for simuleringen. Ligger simuleringen nær den teoretiske verdien, har du sannsynligvis skrevet programmet riktig. Ligger den langt unna, bør du lete etter en feil i koden.

  Slik gjør du det:

  1. Regn ut den teoretiske sannsynligheten.
  2. Kjør simuleringen med mange gjentakelser.
  3. Sammenlign de to tallene.
  4. Er de langt fra hverandre, sjekk koden.

  Eksempel: Sannsynligheten for sum 7 med to terninger er $\frac{6}{36} \approx 0{,}17$. Gir programmet 0,42, er noe galt. Kanskje du har skrevet `a + b > 7` i stedet for `a + b == 7`. Sannsynligheten for sum over 7 er nemlig $\frac{15}{36} \approx 0{,}42$.
- Husk `import random` øverst i programmet.

  Funksjonene `random.randint` og `random.random` ligger i en modul som heter `random`. Python laster ikke inn modulen av seg selv. Linjen `import random` henter den inn, slik at programmet kan bruke funksjonene. Skriv linjen én gang, helt øverst.

  Eksempel:

  ```python
  import random

  print(random.randint(1, 6))
  ```

  Glemmer du `import random`, stopper programmet med feilmeldingen `NameError: name 'random' is not defined`.

  Vanlig feil: å skrive `randint(1, 6)` uten `random.` foran. Da finner ikke Python funksjonen. Gi heller ikke din egen fil navnet `random.py`. Da prøver Python å importere din fil i stedet for modulen.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Les simuleringen
- nivå: middels
- regel: tilfeldig-heltall-i-python, anslag-fra-simulering

#### a)
Forklar hva programmet nedenfor regner ut, og omtrent hvilket tall det skriver ut.

```python
import random

treff = 0
for i in range(10000):
    a = random.randint(1, 6)
    b = random.randint(1, 6)
    if a == b:
        treff = treff + 1

print(treff / 10000)
```

##### Hint
Hva betyr det at `a == b`? Tenk på to terninger.

##### Løsning
Programmet kaster to terninger 10 000 ganger og teller hvor mange ganger de viser det samme. Til slutt skriver det ut den relative frekvensen av «like terninger».

Teoretisk er det 6 like par av 36 mulige:
$$P(\text{like}) = \frac{6}{36} = \frac{1}{6} \approx 0{,}17$$
Programmet skriver ut et tall nær 0,17, men litt forskjellig fra gang til gang.

##### Svar
tall: 0,17 ± 0,01

### oving-6: Lag en simulering
- nivå: vanskelig
- regel: tilfeldig-heltall-i-python, anslag-fra-simulering

#### a)
Skriv et program som simulerer 10 000 kast med tre mynter og finner andelen kast med minst to kron. Hvilket svar bør programmet gi?

##### Hint
Bruk `random.randint(0, 1)` for én mynt, der 1 betyr kron. Legg sammen de tre myntene og sjekk om summen er minst 2.

##### Løsning
```python
import random

treff = 0
for i in range(10000):
    kron = random.randint(0, 1) + random.randint(0, 1) + random.randint(0, 1)
    if kron >= 2:
        treff = treff + 1

print(treff / 10000)
```
Teoretisk: Det er $2^3 = 8$ like sannsynlige utfall. Fire av dem har minst to kron (KKM, KMK, MKK, KKK).
$$P(\text{minst to kron}) = \frac{4}{8} = \frac{1}{2}$$
Programmet bør gi et tall nær 0,5.

##### Svar
tall: 0,5 ± 0,01

## Flervalg
### flervalg-1
- regel: tilfeldig-heltall-i-python

Hvilke tall kan `random.randint(1, 6)` gi?

- [x] 1, 2, 3, 4, 5 og 6
  Riktig. `randint(a, b)` tar med både $a$ og $b$.
- [ ] 1, 2, 3, 4 og 5
  Du tenker på `range(1, 6)`, som stopper før 6. `randint(1, 6)` kan også gi 6.
- [ ] 0, 1, 2, 3, 4 og 5
  `randint(1, 6)` begynner på 1, ikke på 0.
- [ ] Alle desimaltall mellom 1 og 6
  `randint` gir bare hele tall.

### flervalg-2
- regel: tilfeldig-heltall-i-python

Hvor mange ulike tall kan `random.randint(0, 9)` gi?

- [x] 10
  Riktig. Tallene er 0, 1, 2, … , 9. Både 0 og 9 er med, så det er 10 tall.
- [ ] 9
  Du har glemt at begge endene er med. Fra 0 til 9 er det 10 tall.
- [ ] 8
  Du har tatt bort både 0 og 9. `randint` tar med begge endene.
- [ ] 11
  Tallene går fra 0 til 9, ikke til 10. Det er 10 tall.

### flervalg-3
- regel: anslag-fra-simulering

Et program kaster to terninger 4000 ganger. Summen blir 7 i 690 av kastene. Hva er anslaget for sannsynligheten for sum 7?

- [x] 0,17
  Riktig. $\frac{690}{4000} \approx 0{,}17$. Det er nær den teoretiske verdien $\frac{1}{6}$.
- [ ] 0,21
  Du har delt på antall ganger summen ikke ble 7, $\frac{690}{3310}$. Nevneren er alle gjentakelsene, 4000.
- [ ] 5,80
  Du har delt antall gjentakelser på antall treff. En sannsynlighet er aldri over 1.
- [ ] 0,69
  Du har delt på 1000. Programmet kastet 4000 ganger, så du deler på 4000.

### flervalg-4
- regel: anslag-fra-simulering

Den teoretiske sannsynligheten for en hendelse er $\frac{1}{6} \approx 0{,}167$. Ola kjører en simulering med 100 gjentakelser og får 0,21. Kari kjører med 100 000 gjentakelser og får 0,1668. Hvilken påstand stemmer?

- [x] Flere gjentakelser gir som regel et anslag nærmere den teoretiske verdien.
  Riktig. Karis anslag ligger mye nærmere $\frac{1}{6}$, fordi hun har mange flere gjentakelser.
- [ ] Ola har gjort en feil i programmet.
  Ikke nødvendigvis. Med bare 100 gjentakelser kan anslaget bomme mye av ren tilfeldighet.
- [ ] Karis anslag er feil, fordi det ikke er nøyaktig $\frac{1}{6}$.
  En simulering gir et anslag, ikke et nøyaktig svar. 0,1668 er svært nær 0,167.
- [ ] Antall gjentakelser spiller ingen rolle.
  Det spiller stor rolle. Jo flere gjentakelser, desto nærmere kommer anslaget som regel den teoretiske verdien.

### flervalg-5
- regel: forventet-antall

Du kaster en terning 300 ganger. Hvor mange seksere forventer du?

- [x] 50
  Riktig. $300 \cdot \frac{1}{6} = 50$.
- [ ] 1800
  Du har ganget med 6. Sannsynligheten for sekser er $\frac{1}{6}$, så du deler på 6.
- [ ] 250
  Det er forventet antall kast som ikke er sekser, $300 \cdot \frac{5}{6}$.
- [ ] 30
  Du har regnet $\frac{1}{6}$ som 0,1. Riktig er $\frac{1}{6} \approx 0{,}167$, og $300 \cdot \frac{1}{6} = 50$.

### flervalg-6
- regel: forventet-antall

Sannsynligheten for at et frø spirer, er 0,8. Du sår 250 frø. Hvor mange forventer du spirer?

- [x] 200
  Riktig. $250 \cdot 0{,}8 = 200$.
- [ ] 50
  Det er forventet antall frø som ikke spirer, $250 \cdot 0{,}2$.
- [ ] 312,5
  Du har delt på 0,8. Forventet antall er antall forsøk ganger sannsynligheten.
- [ ] 0,0032
  Du har delt sannsynligheten på antall frø. Gang i stedet: $250 \cdot 0{,}8$.

### flervalg-7
- regel: forventet-antall

Du kaster en mynt 100 ganger og får 46 kron. Hva kan du si om det?

- [x] Det er helt vanlig. Forventet antall er 50, men det er et omtrentlig tall.
  Riktig. $100 \cdot \frac{1}{2} = 50$ er det du får i snitt, ikke det du får hver gang.
- [ ] Mynten må være skjev, fordi du ikke fikk 50 kron.
  Du kan ikke vente nøyaktig 50. Forventet antall er omtrentlig, og 46 er nær 50.
- [ ] De neste kastene må gi flere kron, så det jevner seg ut.
  Mynten husker ingenting. Hvert nytt kast har sannsynlighet $\frac{1}{2}$ for kron.
- [ ] Du har telt feil, fordi forventet antall alltid er det du får.
  Forventet antall er et snitt over mange runder. I én runde med 100 kast får du sjelden nøyaktig 50.

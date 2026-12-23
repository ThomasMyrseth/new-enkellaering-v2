---
tittel: Lese og forklare Python-kode
rekkefølge: 1
---
Et Python-program kjøres linje for linje ovenfra og ned. Variabler lagrer verdier, løkker gjentar kode, og if-setninger velger hva som skal skje. Når du leser et program, følger du med på hvordan verdiene endrer seg.

## Regler
- **Tilordning** (`x = x + 1` gir variabelen en ny verdi): $$x_{\text{ny}} = x_{\text{gammel}} + 1$$

  I Python betyr `=` at variabelen til venstre får verdien til høyre. Det er ikke en likning. Python regner først ut høyre side med den gamle verdien. Så lagres svaret i variabelen. Den gamle verdien forsvinner.

  Derfor kan `x = x + 1` gi mening, selv om det ikke gjør det i matematikk. Linjen betyr «ta verdien til `x`, legg til $1$, og lagre svaret i `x`».

  Eksempel:

  ```python
  x = 5
  x = x + 1
  print(x)
  ```

  Programmet skriver ut $6$. I en løkke brukes det samme til å summere, for eksempel `s = s + i`.

  Vanlig feil: å lese `x = x + 1` som en likning og tro at den ikke har noen løsning. En annen feil er å bytte om sidene. `x + 1 = x` gir en feil i Python.
- **Potens** (`a**2` i Python): $$a^2$$

  I Python skriver du potenser med to stjerner, `**`. `a**2` betyr $a^2$, altså $a \cdot a$. `2**10` betyr $2^{10}$.

  Python bruker stjernen `*` for ganging. To stjerner etter hverandre betyr derfor å gange med seg selv flere ganger.

  Eksempel:

  ```python
  a = 3
  print(a**2)
  print(2**10)
  ```

  Programmet skriver ut $9$ og $1024$. Du kan også ta kvadratroten med `a**0.5`. Da blir `9**0.5` lik $3$.

  Vanlig feil: å skrive `a^2` slik som på kalkulatoren. I Python betyr `^` noe helt annet, og `3^2` gir $1$ uten noen feilmelding. Svaret blir feil, og du merker det kanskje ikke.
- **For-løkke** (`for i in range(1, 6)` går gjennom): $$i = 1,\ 2,\ 3,\ 4,\ 5$$

  En for-løkke gjentar koden under seg én gang for hver verdi. `range(1, 6)` gir tallene fra og med $1$ til, men ikke med, $6$. Variabelen `i` får verdiene $1, 2, 3, 4, 5$ etter tur.

  Antall runder er sluttallet minus starttallet. Her er det $6 - 1 = 5$ runder.

  Bruk en for-løkke når du vet hvor mange ganger noe skal gjentas.

  Eksempel:

  ```python
  for i in range(1, 6):
      print(i * 2)
  ```

  Programmet skriver ut $2, 4, 6, 8, 10$ på hver sin linje.

  Vanlig feil: å tro at sluttallet er med. `range(1, 6)` gir ikke $6$. Vil du ha med $6$, skriver du `range(1, 7)`.
- **While-løkke** (`while x < 5` gjentas så lenge betingelsen er sann): $$x < 5$$

  En while-løkke gjentar koden så lenge betingelsen er sann. Før hver runde sjekker Python betingelsen, her `x < 5`. Er den sann, kjøres koden i løkka. Er den usann, hopper Python videre til koden etter løkka.

  Noe i løkka må endre seg, ellers blir betingelsen aldri usann, og løkka går for alltid.

  Bruk while når du ikke vet hvor mange runder som trengs, for eksempel hvor mange år det tar før en sparekonto når et mål.

  Eksempel:

  ```python
  x = 1
  while x < 5:
      x = x * 2
  print(x)
  ```

  `x` blir $2$, så $4$, så $8$. Da er `x < 5` usann, og programmet skriver ut $8$.

  Vanlig feil: å tro at løkka stopper akkurat på $5$. Den stopper første gang betingelsen er usann, og det kan være forbi $5$.
- **Rest ved deling** (`n % 2 == 0` er sant når $n$ er et partall): $$n = 2k \text{ for et heltall } k$$

  `%` gir resten når du deler ett heltall på et annet. `n % 2` er resten når $n$ deles på $2$. Er resten $0$, går divisjonen opp, og $n$ er et partall. Det er det samme som at $n = 2k$ for et heltall $k$.

  Det samme gjelder for andre tall: `n % 3 == 0` betyr at $n$ er delelig med $3$.

  Eksempel: $17$ delt på $5$ er $3$ med rest $2$, fordi $17 = 3 \cdot 5 + 2$. Derfor er `17 % 5` lik $2$. `14 % 2` er $0$, så $14$ er et partall. `15 % 2` er $1$, så $15$ er et oddetall.

  Bruk `%` når et program skal sjekke om et tall er partall, oddetall eller delelig med noe.

  Vanlig feil: å tro at `%` betyr prosent, eller at det gir svaret på delingen. `17 % 5` er ikke $3{,}4$, men resten $2$.

## Nøkkelpunkter
- Lag en sporingstabell: én kolonne per variabel og én rad per gang løkka går rundt.

  En sporingstabell hjelper deg å følge et program steg for steg. Hver variabel får en kolonne. Hver gang løkka går rundt, skriver du en ny rad med de nye verdiene. Da slipper du å holde alt i hodet.

  Slik gjør du det:

  1. Lag én kolonne for hver variabel.
  2. Skriv startverdiene øverst.
  3. Gå gjennom løkka én runde om gangen og skriv de nye verdiene.
  4. Til slutt ser du hva programmet skriver ut.

  Eksempel:

  ```python
  a = 1
  for i in range(3):
      a = a * 3
  print(a)
  ```

  | `i` | `a` etter runden |
  |---|---|
  | $0$ | $3$ |
  | $1$ | $9$ |
  | $2$ | $27$ |

  Programmet skriver ut $27$.

  Vanlig feil: å bruke startverdien i hver runde i stedet for verdien fra forrige rad.
- `range(5)` gir 0, 1, 2, 3, 4. Det er fem tall, men ikke tallet 5.

  Gir du `range` bare ett tall, starter tellingen på $0$. Den stopper rett før tallet du har skrevet. `range(5)` gir derfor $0, 1, 2, 3, 4$. Det er fem tall, men $5$ er ikke med.

  Gir du to tall, er det første starttallet. `range(2, 5)` gir $2, 3, 4$. Vil du ha tallene $1$ til $10$, skriver du `range(1, 11)`.

  Eksempel:

  ```python
  for i in range(5):
      print(i)
  ```

  Programmet skriver ut $0, 1, 2, 3, 4$ på hver sin linje.

  Antall runder er alltid tallet i `range(5)`, altså $5$. Det er nyttig når du skal finne hvor mange ganger en løkke går.

  Vanlig feil: å tro at `range(5)` gir $1, 2, 3, 4, 5$. Den starter på $0$ og slutter på $4$.
- Innrykket viser hva som hører til løkka eller if-setningen.

  I Python viser innrykket hvilke linjer som hører til en løkke eller en if-setning. Linjene som er rykket inn under `for`, `while` eller `if`, hører til. Den første linjen som ikke er rykket inn, kommer etter løkka. Linjen med `for` eller `if` slutter med kolon.

  Eksempel:

  ```python
  for i in range(3):
      print("Hei")
  print("Ferdig")
  ```

  `print("Hei")` er rykket inn, så den kjøres tre ganger. `print("Ferdig")` er ikke rykket inn, så den kjøres én gang etter løkka. Programmet skriver ut «Hei» tre ganger og så «Ferdig».

  Hadde `print("Ferdig")` vært rykket inn, ville også «Ferdig» blitt skrevet tre ganger.

  Vanlig feil: å lese alle linjene under løkka som en del av den. Se nøye på hvor langt inn hver linje starter.
- Står `print` inne i løkka, skrives det ut én linje for hver runde. Står den etter løkka, skrives det ut bare én gang.

  Plasseringen av `print` avgjør hvor mange linjer programmet skriver ut. Står `print` rykket inn i løkka, kjøres den i hver runde. Står den etter løkka, uten innrykk, kjøres den én gang når løkka er ferdig.

  Eksempel med `print` inne i løkka:

  ```python
  s = 0
  for i in range(1, 4):
      s = s + i
      print(s)
  ```

  Programmet skriver ut $1$, $3$ og $6$ på hver sin linje. Flytter du `print(s)` ut av løkka, skriver programmet bare ut $6$.

  Når en oppgave spør hva programmet skriver ut, må du derfor sjekke innrykket til `print` først.

  Vanlig feil: å bare oppgi den siste verdien når `print` står inne i løkka. Da mangler linjene fra de første rundene.
- `=` betyr «får verdien», mens `==` betyr «er lik?». Desimaltall skrives med punktum i Python: `1.10`, ikke `1,10`.

  I Python betyr ett likhetstegn, `=`, at en variabel får en verdi. To likhetstegn, `==`, er et spørsmål: er de to sidene like? Svaret er `True` eller `False`. Derfor brukes `==` i `if` og `while`.

  Eksempel:

  ```python
  n = 12
  if n % 2 == 0:
      print("Partall")
  ```

  Første linje gir `n` verdien $12$. I `if`-linjen spør programmet om resten er $0$. Det er sant, så programmet skriver ut «Partall».

  Python bruker punktum som desimaltegn. Skriver du komma, tror Python at du lister opp to tall. `pris = 200 * 1,5` gir ikke $300$, men paret `(200, 5)`. Riktig er `pris = 200 * 1.5`.

  Vanlig feil: å skrive `if n = 12:`. Det gir en feilmelding. En annen feil er å bruke komma i desimaltall.

## Eksamensoppgaver
### eksamen-1: Et program som undersøker trekanter
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 1
- oppgave: 7
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 9
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_25
- regel: potens

#### a)
Nora har skrevet dette programmet. Variabelen `c` er alltid den lengste siden i trekanten.

```python
a = 6     # korteste side
b = 8     # mellomste side
c = 11    # lengste side

if a**2 + b**2 == c**2:
    print("Rettvinklet")
elif a**2 + b**2 > c**2:
    print("Spissvinklet")
else:
    print("Stumpvinklet")
```

Forklar hva programmet gjør.

##### Hint
Hvilken setning om trekanter bruker programmet? Hva skjer i hver av de tre grenene?

##### Løsning
Programmet sammenligner $a^2 + b^2$ med $c^2$, slik som i Pytagoras’ læresetning. Er de like, skriver programmet «Rettvinklet». Er $a^2 + b^2$ størst, skriver det «Spissvinklet». Ellers, altså når $c^2$ er størst, skriver det «Stumpvinklet».

#### b)
Hva skriver programmet ut med sidene 6, 8 og 11?

##### Hint
Regn ut $6^2 + 8^2$ og $11^2$.

##### Løsning
$$6^2 + 8^2 = 36 + 64 = 100, \qquad 11^2 = 121$$
$100 < 121$, så verken den første eller den andre betingelsen er sann. Programmet skriver ut «Stumpvinklet».

#### c)
Hvilken verdi må `c` ha for at programmet skal skrive ut «Rettvinklet»?

##### Hint
Løs $6^2 + 8^2 = c^2$.

##### Løsning
$$c = \sqrt{100} = 10$$
Med `c = 10` skriver programmet ut «Rettvinklet».

##### Svar
[c] tall: 10

### eksamen-2: En while-løkke som regner ut verditap
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 1
- oppgave: 8
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del1.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_26
- regel: while-lokke, tilordning

#### a)
Henrik har laget dette programmet:

```python
verdi = 250000
faktor = 0.85
antall_år = 0

while antall_år < 4:
    verdi = verdi * faktor
    antall_år = antall_år + 1
    print(antall_år, round(verdi))
```

Forklar hva programmet regner ut.

##### Hint
Hvilken prosentvis endring svarer faktoren 0,85 til? Hvor mange ganger går løkka rundt?

##### Løsning
Programmet starter med en verdi på 250 000 kroner, for eksempel prisen på en bil. Hver runde i løkka ganges verdien med 0,85, altså synker den med 15 %. Løkka går fire ganger, så programmet skriver ut år og verdi etter 1, 2, 3 og 4 år.

#### b)
Hva skriver programmet ut for år 2?

##### Hint
Gang 250 000 med 0,85 to ganger.

##### Løsning
$$250\,000 \cdot 0{,}85^2 = 250\,000 \cdot 0{,}7225 = 180\,625$$
Programmet skriver ut `2 180625`.

##### Svar
[verdi år 2] tall: 180625

## Øvingsoppgaver
### oving-1: Sporingstabell
- nivå: lett
- regel: for-lokke, tilordning

#### a)
Hva skriver programmet ut?

```python
s = 0
for i in range(1, 5):
    s = s + i
print(s)
```

##### Hint
`range(1, 5)` gir 1, 2, 3 og 4. Lag en tabell med verdiene til `i` og `s`.

##### Løsning
| `i` | `s` etter runden |
|---|---|
| 1 | 1 |
| 2 | 3 |
| 3 | 6 |
| 4 | 10 |

Programmet skriver ut 10, som er $1 + 2 + 3 + 4$.

##### Svar
tall: 10

### oving-2: Hvilke tall skrives ut?
- nivå: middels
- regel: for-lokke, rest-ved-deling

#### a)
Hva skriver programmet ut? Beskriv tallene med ord.

```python
for n in range(1, 21):
    if n % 3 == 0 and n % 2 == 1:
        print(n)
```

##### Hint
`n % 3 == 0` betyr at $n$ er delelig med 3. `n % 2 == 1` betyr at $n$ er et oddetall.

##### Løsning
Programmet skriver ut 3, 9 og 15. Det er oddetallene fra 1 til 20 som er delelige med 3.

##### Svar
tall: 3
tall: 9
tall: 15

## Flervalg
### flervalg-1
- regel: tilordning

Hva skriver programmet ut?

```python
x = 4
x = x + 3
x = x * 2
print(x)
```

- [x] $14$
  Riktig. `x` blir først $4$, så $4 + 3 = 7$, og til slutt $7 \cdot 2 = 14$.
- [ ] $8$
  Du har hoppet over linjen `x = x + 3`. Hver linje bruker verdien fra linjen over: $7 \cdot 2 = 14$.
- [ ] $7$
  Du har stoppet etter andre linje. Linjen `x = x * 2` gir `x` en ny verdi, $14$.
- [ ] $11$
  Du har regnet i feil rekkefølge: $4 \cdot 2 + 3$. Programmet kjøres ovenfra og ned.

### flervalg-2
- regel: tilordning

Hva skriver programmet ut?

```python
a = 10
b = a
a = 3
print(b)
```

- [x] $10$
  Riktig. `b = a` gir `b` verdien $10$. Når `a` får en ny verdi etterpå, endres ikke `b`.
- [ ] $3$
  `b` fikk verdien til `a` da linjen `b = a` ble kjørt. Den gangen var `a` lik $10$.
- [ ] $13$
  Ingenting legges sammen her. `=` betyr at variabelen får en ny verdi.
- [ ] Programmet gir en feilmelding
  Alle linjene er lovlige. Programmet skriver ut $10$.

### flervalg-3
- regel: potens

Hva skriver `print(3**4)` ut?

- [x] $81$
  Riktig. `**` betyr potens, så `3**4` er $3^4 = 3 \cdot 3 \cdot 3 \cdot 3 = 81$.
- [ ] $12$
  Du har ganget $3 \cdot 4$. Ganging skrives med én stjerne. To stjerner betyr potens.
- [ ] $64$
  Du har regnet $4^3$. Tallet foran `**` er grunntallet, og tallet etter er eksponenten.
- [ ] $7$
  Du har lagt sammen $3 + 4$. `**` betyr potens: $3^4 = 81$.

### flervalg-4
- regel: for-lokke

Hvilke tall skriver programmet ut?

```python
for i in range(2, 6):
    print(i)
```

- [x] $2, 3, 4, 5$
  Riktig. `range(2, 6)` starter på $2$ og stopper rett før $6$.
- [ ] $2, 3, 4, 5, 6$
  Sluttallet er ikke med. `range(2, 6)` stopper på $5$.
- [ ] $3, 4, 5$
  Starttallet er med. Det første tallet er $2$.
- [ ] $0, 1, 2, 3, 4, 5$
  Det er `range(6)`. Med to tall i `range` er det første tallet starttallet.

### flervalg-5
- regel: for-lokke, tilordning

Hva skriver programmet ut?

```python
s = 0
for i in range(1, 6):
    s = s + i
print(s)
```

- [x] $15$
  Riktig. `i` får verdiene $1, 2, 3, 4, 5$, og $1 + 2 + 3 + 4 + 5 = 15$.
- [ ] $10$
  Du har stoppet på $4$. `range(1, 6)` gir også $5$, så summen blir $10 + 5 = 15$.
- [ ] $21$
  Du har tatt med $6$. Sluttallet i `range` er ikke med.
- [ ] $5$
  $5$ er den siste verdien til `i`. `s = s + i` legger til hver verdi, så `s` blir summen.

### flervalg-6
- regel: while-lokke

Hva skriver programmet ut?

```python
x = 1
while x < 20:
    x = x * 3
print(x)
```

- [x] $27$
  Riktig. `x` blir $3$, så $9$, så $27$. Da er `x < 20` usann, og løkka stopper.
- [ ] $9$
  Med `x = 9` er `x < 20` fortsatt sann, så løkka går én runde til og gir $27$.
- [ ] $20$
  Løkka stopper første gang betingelsen er usann. Det skjer ved $27$, som er forbi $20$.
- [ ] $81$
  Etter $27$ er `x < 20` usann, så løkka går ikke flere runder.

### flervalg-7
- regel: while-lokke

Hva skriver programmet ut?

```python
kapital = 1000
år = 0
while kapital < 2000:
    kapital = kapital * 1.1
    år = år + 1
print(år)
```

- [x] $8$
  Riktig. $1000 \cdot 1{,}1^7 \approx 1949$ er fortsatt under $2000$, men $1000 \cdot 1{,}1^8 \approx 2144$ er over. Løkka går $8$ runder.
- [ ] $7$
  Etter $7$ runder er kapitalen omtrent $1949$, som er under $2000$. Løkka går én runde til.
- [ ] $10$
  Du har regnet med $100$ kr hvert år, som ved lineær vekst. Kapitalen ganges med $1{,}1$, så økningen blir større for hvert år.
- [ ] Løkka stopper aldri
  `kapital` blir større for hver runde, så før eller siden er `kapital < 2000` usann.

### flervalg-8
- regel: rest-ved-deling

Hva er `23 % 4` i Python?

- [x] $3$
  Riktig. $23 = 5 \cdot 4 + 3$, så resten er $3$.
- [ ] $5$
  $5$ er hvor mange ganger $4$ går opp i $23$. `%` gir resten, som er $3$.
- [ ] $5{,}75$
  $5{,}75$ er svaret på delingen $\frac{23}{4}$. `%` gir bare resten.
- [ ] $0{,}23$
  `%` betyr ikke prosent i Python. Det gir resten ved deling.

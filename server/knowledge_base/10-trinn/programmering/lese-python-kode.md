---
tittel: Lese og forklare Python-kode
rekkefølge: 1
---
Et Python-program kjøres linje for linje ovenfra og ned. Variabler lagrer verdier, løkker gjentar kode, og if-setninger velger hva som skal skje. Når du leser et program, følger du med på hvordan verdiene endrer seg.

## Regler
- **Tilordning** (`x = x + 1` gir variabelen en ny verdi): $$x_{\text{ny}} = x_{\text{gammel}} + 1$$
- **Potens** (`a**2` i Python): $$a^2$$
- **For-løkke** (`for i in range(1, 6)` går gjennom): $$i = 1,\ 2,\ 3,\ 4,\ 5$$
- **While-løkke** (`while x < 5` gjentas så lenge betingelsen er sann): $$x < 5$$
- **Rest ved deling** (`n % 2 == 0` er sant når $n$ er et partall): $$n = 2k \text{ for et heltall } k$$

## Nøkkelpunkter
- Lag en sporingstabell: én kolonne per variabel og én rad per gang løkka går rundt.
- `range(5)` gir 0, 1, 2, 3, 4. Det er fem tall, men ikke tallet 5.
- Innrykket viser hva som hører til løkka eller if-setningen.
- Står `print` inne i løkka, skrives det ut én linje for hver runde. Står den etter løkka, skrives det ut bare én gang.
- `=` betyr «får verdien», mens `==` betyr «er lik?». Desimaltall skrives med punktum i Python: `1.10`, ikke `1,10`.

## Eksamensoppgaver
### eksamen-1: Et program som undersøker trekanter
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 1
- oppgave: 7
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 9
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_25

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

### eksamen-2: En while-løkke som regner ut verditap
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 1
- oppgave: 8
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del1.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_26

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

## Øvingsoppgaver
### oving-1: Sporingstabell
- nivå: lett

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

### oving-2: Hvilke tall skrives ut?
- nivå: middels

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

---
tittel: Lineære funksjoner
rekkefølge: 2
---
En lineær funksjon har en graf som er en rett linje. Stigningstallet forteller hvor bratt linjen er, og konstantleddet forteller hvor den skjærer $y$-aksen.

## Regler
- **Lineær funksjon**: $$f(x) = ax + b$$
- **Stigningstall** (endring i $y$ når $x$ øker med 1): $$a = \frac{\Delta y}{\Delta x} = \frac{y_2 - y_1}{x_2 - x_1}$$
- **Konstantledd** (skjæringen med $y$-aksen): $$f(0) = b$$

## Nøkkelpunkter
- To punkter holder for å tegne en rett linje. Bruk gjerne et tredje punkt som kontroll.
- $a$ forteller hvor mye $y$ endrer seg når $x$ øker med 1. Negativ $a$ gir en synkende graf.
- I praktiske situasjoner er $b$ ofte en startverdi (fastpris, starthøyde) og $a$ en pris eller fart per enhet.
- Se figuren [Lineær funksjon](kb:8-trinn/funksjoner/figur/lineaer-funksjon) for hvordan $a$ og $b$ endrer grafen og tabellen.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Linjen gjennom to punkter
- nivå: middels

#### a)
En rett linje går gjennom punktene $(1, 4)$ og $(3, 10)$. Finn stigningstallet og et uttrykk for funksjonen.

##### Hint
Regn ut $a$ med formelen for stigningstall. Finn så $b$ ved å sette inn ett av punktene.

##### Løsning
$$a = \frac{10 - 4}{3 - 1} = \frac{6}{2} = 3$$
Punktet $(1, 4)$ gir $4 = 3 \cdot 1 + b$, altså $b = 1$.
$$f(x) = 3x + 1$$
Kontroll: $f(3) = 10$.

### oving-4: Stearinlyset
- nivå: vanskelig

#### a)
Et stearinlys er 24 cm høyt og brenner ned 1,5 cm per time. Skriv et uttrykk for høyden $h(t)$ etter $t$ timer.

##### Hint
Starthøyden er konstantleddet. Høyden minker, så stigningstallet er negativt.

##### Løsning
$$h(t) = 24 - 1{,}5t$$

#### b)
Hvor høyt er lyset etter 6 timer, og når har det brent helt ned?

##### Hint
Regn ut $h(6)$. Løs så $h(t) = 0$.

##### Løsning
$$h(6) = 24 - 1{,}5 \cdot 6 = 24 - 9 = 15$$
Etter 6 timer er lyset 15 cm høyt.
$$24 - 1{,}5t = 0 \;\Rightarrow\; t = \frac{24}{1{,}5} = 16$$
Lyset har brent ned etter 16 timer.

#### c)
For hvilke verdier av $t$ gir funksjonen mening? Forklar.

##### Hint
Kan tiden være negativ? Kan høyden være negativ?

##### Løsning
Modellen gjelder fra lyset tennes til det har brent ned, altså for $0 \leq t \leq 16$. Utenfor dette området gir $h(t)$ en negativ høyde eller en tid før lyset ble tent.

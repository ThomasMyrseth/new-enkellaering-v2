---
tittel: Rekursive modeller
rekkefølge: 3
---
Mange praktiske situasjoner følger mønsteret «en fast andel blir igjen, og et fast beløp kommer til»: legemidler i kroppen, fisk i et vann eller penger på en konto. Slike modeller nærmer seg en likevektsverdi.

## Regler
- **Lineær rekursiv modell** (andel $r$ blir igjen, $c$ kommer til): $$a_n = r \cdot a_{n-1} + c$$
- **Likevektsverdi** ($0 < r < 1$): $$L = \frac{c}{1 - r}$$
- **Eksplisitt formel**: $$a_n = L + \left(a_0 - L\right) \cdot r^n$$
- **Som geometrisk rekke** (start på $0$): $$a_n = c + c\,r + \dots + c\,r^{n-1} = c \cdot \frac{1 - r^n}{1 - r}$$

## Nøkkelpunkter
- 20 % brytes ned betyr at $r = 0{,}8$ blir igjen.
- Likevektsverdien finner vi ved å sette $a_n = a_{n-1} = L$ i den rekursive formelen.
- Den geometriske rekken viser at $a_n$ alltid er mindre enn $L$ når vi starter på 0. Det er argumentet på del 1.
- Programmer gjerne modellen og se at verdiene flater ut.

## Eksamensoppgaver
### eksamen-4: Virkestoff i kroppen
- eksamen: S2 vår 2023
- dato: 2023-05-24
- del: 1
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V23_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S2_2023_v%C3%A5r_L%C3%98SNING

#### a)
Ida tar hver dag en tablett med 8 mg av et virkestoff. Kroppen bryter ned 20 % av virkestoffet hvert døgn. Mer enn 45 mg i kroppen kan være skadelig. Legen sier at Ida aldri vil få så mye med denne dosen. Avgjør om legen har rett.

##### Hint
Like etter tablett nummer $n$ er mengden $8 + 8 \cdot 0{,}8 + 8 \cdot 0{,}8^2 + \dots + 8 \cdot 0{,}8^{n-1}$. Hva er summen av den uendelige rekken?

##### Løsning
Mengden like etter tablett nummer $n$ er en geometrisk sum med $a_1 = 8$ og $k = 0{,}8$:
$$a_n = 8 \cdot \frac{1 - 0{,}8^n}{1 - 0{,}8} = 40\left(1 - 0{,}8^n\right) < 40$$
Mengden nærmer seg 40 mg, men kommer aldri over. Siden $40 < 45$, har legen rett.

## Øvingsoppgaver
### oving-3: Fisk i et vann
- nivå: vanskelig

#### a)
Det er 2000 fisk i et vann. Hvert år forsvinner 15 % av fisken, og 600 nye fisk settes ut. La $a_n$ være antall fisk etter $n$ år. Sett opp en rekursiv formel og finn likevektsverdien.

##### Hint
85 % blir igjen hvert år. Sett $a_n = a_{n-1} = L$ og løs.

##### Løsning
$$a_n = 0{,}85\,a_{n-1} + 600, \qquad a_0 = 2000$$
$$L = 0{,}85L + 600 \quad\Rightarrow\quad L = \frac{600}{0{,}15} = 4000$$

#### b)
Vis at $a_n = 4000 - 2000 \cdot 0{,}85^n$, og finn hvor mange år det tar før det er mer enn 3900 fisk i vannet.

##### Hint
Bruk den eksplisitte formelen med $L = 4000$ og $a_0 = 2000$. Løs ulikheten med logaritmer.

##### Løsning
$$a_n = L + (a_0 - L) \cdot 0{,}85^n = 4000 + (2000 - 4000) \cdot 0{,}85^n = 4000 - 2000 \cdot 0{,}85^n$$
Kontroll: $a_1 = 4000 - 1700 = 2300 = 0{,}85 \cdot 2000 + 600$.
$$4000 - 2000 \cdot 0{,}85^n > 3900 \quad\Rightarrow\quad 0{,}85^n < 0{,}05 \quad\Rightarrow\quad n > \frac{\ln 0{,}05}{\ln 0{,}85} \approx 18{,}4$$
Etter 19 år er det mer enn 3900 fisk i vannet.

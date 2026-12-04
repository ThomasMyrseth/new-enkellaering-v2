---
tittel: Eksponentielle modeller
rekkefølge: 3
---
En eksponentiell modell $f(x) = a \cdot b^x$ beskriver noe som endrer seg med samme prosent hver periode. Med digitale verktøy kan du lage modellen, regne ut verdier, løse likninger og summere beløp over flere perioder.

## Regler
- **Eksponentiell modell** ($a$ = startverdi, $b$ = vekstfaktor): $$f(x) = a \cdot b^x$$
- **Vekstfaktor fra halveringstid $T$**: $$b = 0{,}5^{\frac{1}{T}}$$
- **Når er verdien $c$?** Løs grafisk eller med CAS: $$a \cdot b^x = c$$

## Nøkkelpunkter
- Kontroller modellen: etter $T$ år skal $b^T$ være omtrent $0{,}5$ ved halvering.
- «Redusert med 40 %» betyr at 60 % er igjen. Løs $b^x = 0{,}6$.
- Summen av beløp over flere måneder finner du med regneark eller med en løkke i et program.
- En modell er en forenkling. Kommenter om den er rimelig langt fram i tid.

## Eksamensoppgaver
### eksamen-5: Fiskebestand som halveres
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 6
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 26
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
En fiskebestand i et vann er halvert de seks siste årene. I dag er det 20 000 fisk. Forskerne tror bestanden fortsetter å halveres hvert sjette år. Vis at $F(x) = 20\,000 \cdot 0{,}891^x$ er en god modell for antall fisk etter $x$ år.

##### Hint
Hvilken vekstfaktor $b$ gir $b^6 = 0{,}5$?

##### Løsning
$$b = 0{,}5^{\frac{1}{6}} \approx 0{,}891$$
Kontroll: $0{,}891^6 \approx 0{,}50$. Modellen halverer bestanden hvert sjette år.

#### b)
Hvor stor er bestanden etter 9 år ifølge modellen?

##### Hint
Sett inn $x = 9$.

##### Løsning
$$F(9) = 20\,000 \cdot 0{,}891^9 \approx 7\,078$$
Bestanden er omtrent 7 100 fisk.

#### c)
Hvor mange år tar det før bestanden er redusert med 40 %?

##### Hint
Da er 60 % igjen, altså 12 000 fisk.

##### Løsning
$$20\,000 \cdot 0{,}891^x = 12\,000 \quad\Rightarrow\quad 0{,}891^x = 0{,}6 \quad\Rightarrow\quad x \approx 4{,}4$$
Det tar omtrent 4,4 år.

## Øvingsoppgaver
### oving-3: Når er lånet doblet?
- nivå: vanskelig

#### a)
En ubetalt gjeld på 10 000 kroner vokser med 2 % per måned. Lag en modell, og finn ut hvor mange måneder det tar før gjelden er doblet.

##### Hint
Modellen er $G(x) = 10\,000 \cdot 1{,}02^x$. Løs $G(x) = 20\,000$ med CAS eller grafisk.

##### Løsning
$$10\,000 \cdot 1{,}02^x = 20\,000 \quad\Rightarrow\quad 1{,}02^x = 2 \quad\Rightarrow\quad x \approx 35{,}0$$
Gjelden er doblet etter omtrent 35 måneder, altså nesten tre år.

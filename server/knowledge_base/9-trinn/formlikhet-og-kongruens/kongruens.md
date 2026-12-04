---
tittel: Kongruens og endrede forutsetninger
rekkefølge: 3
---
To figurer er kongruente når de har samme form og samme størrelse, slik at den ene kan legges nøyaktig oppå den andre. Her ser vi også på hva som skjer med løsningen når vi endrer forutsetningene i en oppgave.

## Regler
- **Kongruente figurer** (formlike med forhold 1): $$k = 1 \;\Rightarrow\; a' = a,\ b' = b,\ c' = c$$
- **Side-side-side** (alle tre sider like lange): $$a = a',\ b = b',\ c = c' \;\Rightarrow\; \triangle ABC \cong \triangle A'B'C'$$
- **Side-vinkel-side** (to sider og vinkelen mellom dem like): $$b = b',\ \angle A = \angle A',\ c = c' \;\Rightarrow\; \triangle ABC \cong \triangle A'B'C'$$
- **Vinkel-side-vinkel** (en side og vinklene ved den like): $$\angle B = \angle B',\ a = a',\ \angle C = \angle C' \;\Rightarrow\; \triangle ABC \cong \triangle A'B'C'$$

## Nøkkelpunkter
- Alle kongruente figurer er formlike, men formlike figurer er bare kongruente når forholdet er 1.
- Speiling, rotasjon og parallellforskyvning gir kongruente figurer. Forstørring og forminskning gir formlike figurer.
- Tre like vinkler er ikke nok for kongruens. Trekantene kan ha samme form, men ulik størrelse.
- Endre forutsetninger: kjenner du bare to sider av en trekant, finnes det mange ulike trekanter. Legg til én opplysning om gangen og se hva som skjer.
- Undersøk først med tall og tabell, og vis det deretter algebraisk med bokstaver.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Formlik eller kongruent?
- nivå: middels

#### a)
Trekant 1 har sidene 3 cm, 4 cm og 5 cm. Trekant 2 har sidene 6 cm, 8 cm og 10 cm. Er trekantene formlike, kongruente eller ingen av delene?

##### Hint
Del sidene i trekant 2 på de samsvarende sidene i trekant 1.

##### Løsning
$$\frac{6}{3} = \frac{8}{4} = \frac{10}{5} = 2$$
Forholdet er det samme for alle sidene, så trekantene er formlike med $k = 2$. De er ikke kongruente, fordi $k \neq 1$.

#### b)
Trekant 3 har sidene 4 cm, 5 cm og 3 cm. Hvordan er trekant 3 i forhold til trekant 1?

##### Hint
Sorter sidene etter lengde før du sammenligner.

##### Løsning
Sortert er sidene 3 cm, 4 cm og 5 cm, akkurat som i trekant 1. Etter regelen side-side-side er trekant 3 og trekant 1 kongruente.

### oving-6: Største areal med fast omkrets
- nivå: vanskelig

#### a)
Et rektangel skal ha omkrets 24 cm. Finn arealet når lengden er 2 cm, 4 cm, 6 cm og 8 cm. Hvilken lengde ser ut til å gi størst areal?

##### Hint
Lengde pluss bredde er halve omkretsen, altså 12 cm.

##### Løsning
Bredden er $12 - l$.

| Lengde (cm) | Bredde (cm) | Areal (cm²) |
|---|---|---|
| 2 | 10 | 20 |
| 4 | 8 | 32 |
| 6 | 6 | 36 |
| 8 | 4 | 32 |

Lengde 6 cm gir størst areal, 36 cm². Da er rektangelet et kvadrat.

#### b)
Kall lengden $x$. Vis at arealet kan skrives som $A = 36 - (x - 6)^2$, og forklar hvorfor kvadratet gir størst areal.

##### Hint
Skriv arealet som $x(12 - x)$. Regn ut $(x - 6)^2 = (x - 6)(x - 6)$ ved å gange ut parentesene, og sammenlign.

##### Løsning
$$A = x(12 - x) = 12x - x^2$$
$$36 - (x - 6)^2 = 36 - (x^2 - 12x + 36) = 12x - x^2$$
Uttrykkene er like. Leddet $(x - 6)^2$ er aldri negativt, så arealet er størst når $(x - 6)^2 = 0$, altså når $x = 6$. Da er $A = 36$ cm², og rektangelet er et kvadrat.

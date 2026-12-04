---
tittel: Sammensatte forsøk
rekkefølge: 2
---
Et sammensatt forsøk består av flere trinn, for eksempel to terningkast eller to trekninger fra en pose. Med valgtre eller tabell får vi oversikt over alle utfallene.

## Regler
- **Antall utfall i to trinn** ($m$ og $n$ utfall): $$\text{antall utfall} = m \cdot n$$
- **Produktsetningen** (uavhengige hendelser): $$P(A \text{ og } B) = P(A) \cdot P(B)$$
- **Addisjon** (hendelser som ikke kan skje samtidig): $$P(A \text{ eller } B) = P(A) + P(B)$$
- **Trekning uten tilbakelegging** ($r$ røde av $n$ kuler): $$P(\text{to røde}) = \frac{r}{n} \cdot \frac{r - 1}{n - 1}$$

## Nøkkelpunkter
- Lag et valgtre eller en tabell, for eksempel en 6 ganger 6-tabell for to terninger, så ingen utfall blir glemt.
- Med tilbakelegging er trekningene uavhengige. Uten tilbakelegging endrer sannsynlighetene seg etter første trekning.
- «Minst én» løses ofte enklest med komplement: $P(\text{minst én}) = 1 - P(\text{ingen})$.
- Kontroll: sannsynlighetene på grenene ut fra samme punkt i et valgtre skal summere til 1.
- Rettferdig spill: regn ut sannsynligheten for hver spiller og sammenlign.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Summen av to terninger
- nivå: middels

#### a)
Du kaster to terninger og legger sammen øynene. Hva er sannsynligheten for at summen blir 7?

##### Hint
Det er $6 \cdot 6 = 36$ mulige utfall. Tell parene som gir summen 7.

##### Løsning
Parene er (1, 6), (2, 5), (3, 4), (4, 3), (5, 2) og (6, 1).
$$P(\text{sum } 7) = \frac{6}{36} = \frac{1}{6}$$

#### b)
Hva er sannsynligheten for at summen blir 10 eller mer?

##### Hint
Tell parene som gir summen 10, 11 og 12.

##### Løsning
Sum 10: tre par. Sum 11: to par. Sum 12: ett par. Til sammen seks par.
$$P(\text{sum minst } 10) = \frac{6}{36} = \frac{1}{6}$$

### oving-4: Er trekningen rettferdig?
- nivå: vanskelig

#### a)
I en eske ligger 3 røde og 2 blå kuler. Ada og Ben trekker én kule hver, uten tilbakelegging. Ada vinner hvis kulene har samme farge, og Ben vinner hvis de har ulik farge. Er spillet rettferdig?

##### Hint
Regn ut $P(\text{to røde}) + P(\text{to blå})$ med et valgtre.

##### Løsning
$$P(\text{samme farge}) = \frac{3}{5} \cdot \frac{2}{4} + \frac{2}{5} \cdot \frac{1}{4} = \frac{6}{20} + \frac{2}{20} = \frac{8}{20} = \frac{2}{5}$$
Ada vinner med sannsynlighet $\frac{2}{5}$ og Ben med $\frac{3}{5}$. Spillet er ikke rettferdig.

#### b)
Det er fortsatt 3 røde kuler i esken. Hvor mange blå kuler må det være for at spillet skal bli rettferdig? Prøv systematisk.

##### Hint
Prøv med 1, 2, 3 … blå kuler og regn ut $P(\text{samme farge})$ hver gang. Spillet er rettferdig når sannsynligheten er $\frac{1}{2}$.

##### Løsning
Med 1 blå kule: $P = \frac{3}{4} \cdot \frac{2}{3} + 0 = \frac{1}{2}$.

Med 6 blå kuler: $P = \frac{3}{9} \cdot \frac{2}{8} + \frac{6}{9} \cdot \frac{5}{8} = \frac{6}{72} + \frac{30}{72} = \frac{36}{72} = \frac{1}{2}$.

Spillet er rettferdig med 1 eller 6 blå kuler. Med 2, 3, 4 eller 5 blå kuler er sannsynligheten for samme farge mindre enn $\frac{1}{2}$.

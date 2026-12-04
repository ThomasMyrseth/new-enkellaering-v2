---
tittel: Grafisk løsning av likningssett
rekkefølge: 3
---
Hver likning i et lineært likningssett er en rett linje. Løsningen er punktet der linjene skjærer hverandre, fordi det punktet ligger på begge linjene.

## Regler
- **Løsningen er skjæringspunktet**: $$\begin{cases} y = a_1 x + b_1 \\ y = a_2 x + b_2 \end{cases} \;\Rightarrow\; a_1 x + b_1 = a_2 x + b_2$$
- **Ingen løsning** (parallelle linjer): $$a_1 = a_2 \text{ og } b_1 \neq b_2$$
- **Uendelig mange løsninger** (samme linje): $$a_1 = a_2 \text{ og } b_1 = b_2$$

## Nøkkelpunkter
- Skriv begge likningene på formen $y = ax + b$ før du tegner.
- I GeoGebra skriver du inn begge likningene og bruker kommandoen Skjæring(⟨objekt⟩, ⟨objekt⟩).
- Les av skjæringspunktet og sett prøve. Avlesning fra en håndtegnet graf kan være unøyaktig.
- I praktiske oppgaver er skjæringspunktet der to tilbud koster like mye. Det brukes mye i modellering.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Finn skjæringspunktet
- nivå: lett

#### a)
Løs likningssettet grafisk, og kontroller ved regning: $$\begin{cases} y = x + 1 \\ y = -x + 5 \end{cases}$$

##### Hint
Tegn begge linjene i samme koordinatsystem. Den første går gjennom $(0, 1)$, den andre gjennom $(0, 5)$.

##### Løsning
Linjene skjærer hverandre i $(2, 3)$.
Kontroll: $x + 1 = -x + 5$ gir $2x = 4$, så $x = 2$ og $y = 3$.

### oving-6: Når har likningssettet ingen løsning?
- nivå: vanskelig

#### a)
For hvilken verdi av $k$ har likningssettet ingen løsning? $$\begin{cases} 2x + y = 4 \\ kx + 3y = 7 \end{cases}$$

##### Hint
Skriv begge likningene på formen $y = ax + b$. Når er linjene parallelle?

##### Løsning
$$y = -2x + 4 \qquad\text{og}\qquad y = -\frac{k}{3}x + \frac{7}{3}$$
Linjene er parallelle når stigningstallene er like:
$$-\frac{k}{3} = -2 \quad\Rightarrow\quad k = 6$$
Da er konstantleddene ulike ($4 \neq \frac{7}{3}$), så linjene skjærer aldri hverandre. Likningssettet har ingen løsning når $k = 6$.

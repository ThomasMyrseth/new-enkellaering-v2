---
tittel: Sinus, cosinus og tangens
rekkefølge: 1
---
I en rettvinklet trekant er forholdet mellom to sider bestemt av vinkelen. Disse forholdene heter sinus, cosinus og tangens.

## Regler
- **Sinus** (vinkel $v$ i en rettvinklet trekant): $$\sin v = \frac{\text{motstående katet}}{\text{hypotenus}}$$
- **Cosinus**: $$\cos v = \frac{\text{hosliggende katet}}{\text{hypotenus}}$$
- **Tangens**: $$\tan v = \frac{\text{motstående katet}}{\text{hosliggende katet}}$$
- **Grafisk tolkning** (hypotenus lik 1): $$\text{punktet på enhetssirkelen er } (\cos v, \sin v)$$

## Nøkkelpunkter
- Motstående katet ligger rett overfor vinkelen, og hosliggende katet er den kateten som danner vinkelen sammen med hypotenusen.
- Når hypotenusen er 1, er $\cos v$ lengden langs bakken og $\sin v$ høyden. Det er den grafiske tolkningen.
- Sinus og cosinus ligger alltid mellom 0 og 1 for vinkler i en rettvinklet trekant. Tangens kan bli større enn 1.
- I elektro beskriver sinuskurven vekselspenning, og cosinus til fasevinkelen er effektfaktoren.
- Se figuren [Rettvinklet trekant](kb:1p-y/trigonometri/figur/rettvinklet-trekant) og se hvordan sidene endres med vinkelen.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Finn en katet
- nivå: lett

#### a)
I en rettvinklet trekant er hypotenusen 10 cm og en av vinklene $30^\circ$. Hvor lang er kateten som ligger rett overfor vinkelen?

##### Hint
Motstående katet og hypotenus gir sinus.

##### Løsning
$$\text{motstående} = 10 \cdot \sin 30^\circ = 10 \cdot 0{,}5 = 5$$
Kateten er 5 cm.

### oving-2: Effekttrekanten
- nivå: vanskelig

#### a)
I en vekselstrømskrets er den tilsynelatende effekten $S = 5$ kVA og fasevinkelen $36{,}9^\circ$. Den aktive effekten $P$ og den reaktive effekten $Q$ er katetene i en rettvinklet trekant der $S$ er hypotenusen og fasevinkelen ligger mellom $S$ og $P$. Finn $P$ og $Q$.

##### Hint
$P$ er hosliggende katet til fasevinkelen, og $Q$ er motstående katet.

##### Løsning
$$P = 5 \cdot \cos 36{,}9^\circ \approx 4{,}0 \text{ kW}$$
$$Q = 5 \cdot \sin 36{,}9^\circ \approx 3{,}0 \text{ kVAr}$$
Effektfaktoren er $\cos 36{,}9^\circ \approx 0{,}80$.

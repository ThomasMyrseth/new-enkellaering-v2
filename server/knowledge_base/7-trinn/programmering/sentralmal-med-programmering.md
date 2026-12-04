---
tittel: Sentralmål med programmering
rekkefølge: 2
---
Med noen få linjer kode kan et program finne gjennomsnitt, median og største verdi i et datasett av hvilken som helst størrelse. Eleven skal både lese, skrive og rette slike program.

## Regler
- **Gjennomsnitt i Python**: $$\text{gjennomsnitt} = \frac{\texttt{sum(data)}}{\texttt{len(data)}}$$
- **Plassen til medianen** (sorter først med `sorted(data)`; $n$ er et oddetall): $$\text{plass} = \frac{n + 1}{2}$$

## Nøkkelpunkter
- Python har innebygde funksjoner: `sum`, `len`, `max`, `min` og `sorted`.
- Python teller plasser fra 0. Den midterste av 7 sorterte verdier er derfor `sorted(data)[3]`, ikke `[4]`.
- Bruk programmering når datasettet er stort, for eksempel svarene fra hele skolen i en spørreundersøkelse.
- Sjekk svaret fra programmet med et overslag eller en liten testliste.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Les programmet
- nivå: middels

#### a)
Hva skriver programmet ut?

```python
data = [4, 9, 2, 7, 9, 5, 6]
print(sum(data) / len(data))
print(sorted(data)[3])
```

##### Hint
Regn ut summen og antallet. Sorter listen og finn plass nummer 3 når du teller fra 0.

##### Løsning
Summen er 42, og antallet er 7, så første linje gir gjennomsnittet:
$$\frac{42}{7} = 6$$
Python skriver `6.0`. Sortert liste: `[2, 4, 5, 6, 7, 9, 9]`. Plass 3 (fra 0) er `6`, som er medianen.

### oving-4: Finn feilen i programmet
- nivå: vanskelig

#### a)
En elev vil finne den største verdien i en liste med temperaturer:

```python
data = [-5, -3, -8, -1]
storst = 0
for x in data:
    if x > storst:
        storst = x
print(storst)
```

Hva skriver programmet ut, og hva er galt? Rett programmet.

##### Hint
Følg variabelen `storst`. Blir noen av verdiene i listen noen gang større enn startverdien?

##### Løsning
Programmet skriver ut `0`, men den største verdien i listen er $-1$. Feilen er at `storst` starter på 0, som er større enn alle tallene i listen. Start med den første verdien i listen i stedet:

```python
storst = data[0]
```

Da skriver programmet ut `-1`. Testen viser at et program bør prøves med negative tall også.

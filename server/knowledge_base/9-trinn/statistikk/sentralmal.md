---
tittel: Sentralmål
rekkefølge: 1
---
Sentralmålene gjennomsnitt, median og typetall sier noe om hva som er typisk i et datasett. Hvilket sentralmål som passer best, avhenger av dataene.

## Regler
- **Gjennomsnitt**: $$\bar{x} = \frac{\text{summen av alle observasjonene}}{\text{antall observasjoner}}$$
- **Median** (sorterte data, $n$ observasjoner): den midterste verdien, eller gjennomsnittet av de to midterste når $n$ er et partall. Den står på plass nummer $$\frac{n + 1}{2}$$
- **Typetall**: $$\text{typetall} = \text{verdien som forekommer flest ganger}$$
- **Gjennomsnitt fra en frekvenstabell** (verdi $x_i$ med frekvens $f_i$): $$\bar{x} = \frac{x_1 f_1 + x_2 f_2 + \dots + x_k f_k}{f_1 + f_2 + \dots + f_k}$$

## Nøkkelpunkter
- Sorter dataene før du finner medianen.
- Ekstreme verdier drar gjennomsnittet, men påvirker nesten ikke medianen. Velg medianen når noen få verdier er mye større eller mindre enn resten, for eksempel lønn eller boligpriser.
- Typetall er det eneste sentralmålet som kan brukes på kategorier, som favorittfarge eller transportmiddel.
- Begrunn alltid valget av sentralmål ut fra dataene. Det spørres det ofte etter.
- Summen av alle observasjonene er gjennomsnittet ganget med antallet. Det er nyttig når en verdi mangler.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Gjennomsnitt, median og typetall
- nivå: lett

#### a)
Åtte elever ble spurt hvor mange timer de sov natt til mandag: 4, 7, 7, 3, 9, 7, 5 og 6. Finn gjennomsnitt, median og typetall.

##### Hint
Sorter tallene først. Med åtte tall er medianen gjennomsnittet av tall nummer 4 og 5.

##### Løsning
$$\bar{x} = \frac{4 + 7 + 7 + 3 + 9 + 7 + 5 + 6}{8} = \frac{48}{8} = 6$$
Sortert: 3, 4, 5, 6, 7, 7, 7, 9. Medianen er $\frac{6 + 7}{2} = 6{,}5$. Typetallet er 7.

### oving-2: Den manglende karakteren
- nivå: middels

#### a)
Jonas hadde gjennomsnitt 4,2 etter fem prøver. Etter den sjette prøven er gjennomsnittet 4,5. Hvilken karakter fikk han på den sjette prøven?

##### Hint
Regn ut summen av karakterene før og etter den sjette prøven.

##### Løsning
$$\text{sum etter 5 prøver} = 5 \cdot 4{,}2 = 21, \qquad \text{sum etter 6 prøver} = 6 \cdot 4{,}5 = 27$$
Den sjette karakteren er $27 - 21 = 6$.

---
tittel: Gjennomsnitt, median og typetall
rekkefølge: 1
---
De tre sentralmålene svarer på spørsmålet «hva er typisk?» på hver sin måte. Hvilket som passer best, avhenger av om datamaterialet har ekstreme verdier.

## Regler
- **Gjennomsnitt** ($n$ observasjoner): $$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n}$$
- **Median** (verdiene sortert): den midterste verdien når $n$ er oddetall, og gjennomsnittet av de to midterste når $n$ er partall. Plassen til medianen er $$\frac{n + 1}{2}$$
- **Typetall**: verdien som forekommer flest ganger.
- **Variasjonsbredde**: $$\text{største verdi} - \text{minste verdi}$$

## Nøkkelpunkter
- Sorter alltid tallene før du finner medianen.
- Gjennomsnittet påvirkes mye av ekstreme verdier. Medianen gjør det ikke. Ved lønn og boligpriser er medianen ofte best.
- Ved kategorier (farge, parti) kan bare typetallet brukes.
- Når én ny verdi legges til, kan du finne den nye verdien ut fra ønsket gjennomsnitt: ny sum minus gammel sum.
- Dokumenter bruk av regneark eller programmering på del 2, for eksempel `sum(L)/len(L)` i Python.

## Eksamensoppgaver
### eksamen-1: Personer i bilene
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Henrik teller hvor mange personer som sitter i hver bil som passerer en bom. Resultatene ser du nedenfor.
$$2 \quad 7 \quad 4 \quad 25 \quad 4 \quad 8 \quad 2 \quad 4 \quad 18 \quad 6$$
Bestem medianen, gjennomsnittet, variasjonsbredden og typetallet.

##### Hint
Sorter tallene først. Det er 10 tall, så medianen ligger mellom tall nummer 5 og 6.

##### Løsning
Sortert: $2, 2, 4, 4, 4, 6, 7, 8, 18, 25$.
$$\text{median} = \frac{4 + 6}{2} = 5 \qquad \bar{x} = \frac{80}{10} = 8$$
Variasjonsbredden er $25 - 2 = 23$, og typetallet er 4.

#### b)
Bestem den relative frekvensen for verdien 4. Gi en praktisk tolkning.

##### Hint
Relativ frekvens er antall ganger verdien forekommer delt på antall observasjoner.

##### Løsning
$$\frac{3}{10} = 0{,}3$$
30 % av bilene hadde 4 personer.

### eksamen-2: Når en ny person kommer inn
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 2
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING

#### a)
I et venterom er det 10 personer med disse aldrene:
$$6 \quad 9 \quad 33 \quad 37 \quad 66 \quad 60 \quad 4 \quad 4 \quad 22 \quad 26$$
Påstand: «Hvis en ny person kommer inn, vil medianalderen endres.» Er påstanden riktig?

##### Hint
Finn medianen nå. Hva blir medianen med 11 personer hvis den nye personen er akkurat så gammel?

##### Løsning
Sortert: $4, 4, 6, 9, 22, 26, 33, 37, 60, 66$. Medianen er $\frac{22 + 26}{2} = 24$ år.

Med 11 personer er medianen alder nummer 6. Er den nye personen 24 år, blir den sorterte rekken $\ldots, 22, 24, 26, \ldots$ og medianen er fortsatt 24. Påstanden er ikke alltid riktig.

#### b)
Påstand: «Hvis en ny person kommer inn, kan gjennomsnittsalderen bli 25 år.» Er påstanden riktig?

##### Hint
Hvor stor må summen av aldrene være for at gjennomsnittet av 11 personer skal bli 25?

##### Løsning
Summen nå er 267. Med 11 personer og gjennomsnitt 25 må summen være $11 \cdot 25 = 275$. Den nye personen må da være $275 - 267 = 8$ år. Det er mulig, så påstanden er riktig.

## Øvingsoppgaver
### oving-1: Hvilket sentralmål passer?
- nivå: lett

#### a)
Fem ansatte tjener 32 000, 34 000, 35 000, 36 000 og 150 000 kroner per måned. Regn ut gjennomsnittet og medianen. Hvilket sentralmål beskriver en typisk lønn best?

##### Hint
Se hva den høyeste lønnen gjør med gjennomsnittet.

##### Løsning
$$\bar{x} = \frac{32\,000 + 34\,000 + 35\,000 + 36\,000 + 150\,000}{5} = 57\,400$$
Medianen er 35 000 kroner. Fire av fem tjener langt under gjennomsnittet, så medianen beskriver en typisk lønn best.

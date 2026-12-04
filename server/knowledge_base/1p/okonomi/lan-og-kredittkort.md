---
tittel: Lån og kredittkort
rekkefølge: 3
---
Når du låner penger, betaler du renter i tillegg til selve lånet. Med serielån betaler du like store avdrag, mens ubetalt kredittkortgjeld vokser eksponentielt.

## Regler
- **Avdrag på serielån**: $$\text{avdrag} = \frac{\text{lånebeløp}}{\text{antall terminer}}$$
- **Renter for en termin**: $$\text{renter} = \text{restgjeld} \cdot \frac{p}{100}$$
- **Terminbeløp**: $$\text{terminbeløp} = \text{avdrag} + \text{renter}$$
- **Gjeld med fast månedsrente** $r$ % i $n$ måneder: $$G_n = G_0 \cdot \left(1 + \frac{r}{100}\right)^n$$
- **Effektiv årsrente fra månedsrente**: $$\left(1 + \frac{r}{100}\right)^{12} - 1$$

## Nøkkelpunkter
- Serielån: terminbeløpet synker fordi rentene regnes av en restgjeld som blir mindre. Annuitetslån: like store terminbeløp hele tiden.
- Kredittkort har høy rente. En liten månedsrente blir en stor årsrente fordi det blir renters rente.
- Effektiv rente tar med gebyrer og renters rente. Bruk den når du sammenligner lån.
- Drøft konsekvensene, ikke bare tallet: hva skjer hvis du ikke klarer å betale ned gjelden?

## Eksamensoppgaver

## Øvingsoppgaver
### oving-4: Serielån
- nivå: middels

#### a)
Et serielån på 120 000 kroner skal betales ned med like store årlige avdrag over 5 år. Renten er 6 % per år. Hva blir terminbeløpet det første og det andre året?

##### Hint
Finn avdraget. Rentene regnes av restgjelden ved starten av hvert år.

##### Løsning
$$\text{avdrag} = \frac{120\,000}{5} = 24\,000$$
År 1: renter $120\,000 \cdot 0{,}06 = 7200$, terminbeløp $24\,000 + 7200 = 31\,200$ kroner.

År 2: restgjeld $96\,000$, renter $96\,000 \cdot 0{,}06 = 5760$, terminbeløp $24\,000 + 5760 = 29\,760$ kroner.

### oving-5: Ubetalt kredittkortgjeld
- nivå: vanskelig

#### a)
Siri har 15 000 kroner i kredittkortgjeld. Månedsrenten er 1,9 %. Hvor stor er gjelden etter ett år hvis hun ikke betaler noe?

##### Hint
Vekstfaktoren per måned er $1{,}019$. Den brukes 12 ganger.

##### Løsning
$$G_{12} = 15\,000 \cdot 1{,}019^{12} \approx 18\,801$$
Gjelden er omtrent 18 800 kroner.

#### b)
Hva er den effektive årsrenten? Sammenlign med et forbrukslån med 14 % effektiv rente.

##### Hint
Bruk regelen for effektiv årsrente fra månedsrente.

##### Løsning
$$1{,}019^{12} - 1 \approx 0{,}253$$
Den effektive årsrenten er omtrent 25,3 %, nesten dobbelt så høy som forbrukslånet. Gjelden bør betales ned så raskt som mulig, eller flyttes til et billigere lån.

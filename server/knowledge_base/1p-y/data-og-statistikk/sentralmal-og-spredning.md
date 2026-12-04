---
tittel: Sentralmål og spredning
rekkefølge: 3
---
Sentralmål beskriver hva som er typisk i et datasett. Spredningsmål beskriver hvor mye dataene varierer. I regneark finner du dem med egne funksjoner.

## Regler
- **Gjennomsnitt**: $$\bar{x} = \frac{x_1 + x_2 + \ldots + x_n}{n}$$
- **Gjennomsnitt fra en frekvenstabell**: $$\bar{x} = \frac{\text{summen av verdi ganget med frekvens}}{\text{totalt antall}}$$
- **Median**: den midterste verdien når dataene er sortert. Med et partall antall verdier tar du gjennomsnittet av de to midterste: $$\text{median} = \frac{x_{\frac{n}{2}} + x_{\frac{n}{2} + 1}}{2}$$
- **Variasjonsbredde**: $$\text{største verdi} - \text{minste verdi}$$

## Nøkkelpunkter
- Typetall er verdien som forekommer flest ganger.
- Én ekstrem verdi trekker gjennomsnittet, men påvirker medianen lite. Velg medianen når det finnes uteliggere, for eksempel ved lønn eller boligpriser.
- Regneark: GJENNOMSNITT, MEDIAN, MODUS, STØRST og MINST.
- Tolk svaret i situasjonen: «En typisk dag selger butikken for omtrent 4200 kroner.»

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Dagsomsetning i en kiosk
- nivå: middels

#### a)
En kiosk hadde denne omsetningen i kroner de sju dagene i en uke:

4200, 3800, 5100, 3800, 6900, 4500, 3200

Finn gjennomsnitt, median, typetall og variasjonsbredde.

##### Hint
Sorter tallene først for å finne medianen.

##### Løsning
$$\bar{x} = \frac{31\,500}{7} = 4500$$
Sortert: 3200, 3800, 3800, 4200, 4500, 5100, 6900. Medianen er 4200, typetallet er 3800, og variasjonsbredden er $6900 - 3200 = 3700$ kroner.

### oving-4: Overnattinger på et hotell
- nivå: vanskelig

#### a)
Et hotell registrerte hvor mange netter hver gjest overnattet en måned.

| Antall netter | 1 | 2 | 3 | 5 |
|---|---|---|---|---|
| Antall gjester | 120 | 85 | 40 | 15 |

Finn gjennomsnittlig antall netter per gjest og medianen.

##### Hint
Gang antall netter med antall gjester i hver kolonne og legg sammen. Medianen er verdien til gjest nummer 130 og 131 i sortert rekkefølge.

##### Løsning
Antall gjester: $120 + 85 + 40 + 15 = 260$.
$$\bar{x} = \frac{1 \cdot 120 + 2 \cdot 85 + 3 \cdot 40 + 5 \cdot 15}{260} = \frac{485}{260} \approx 1{,}87$$
De 120 første gjestene har 1 natt, og gjest 121 til 205 har 2 netter. Gjest 130 og 131 har begge 2 netter, så medianen er 2.

#### b)
Hvor stor andel av gjestene overnattet bare én natt?

##### Hint
Del antall gjester med én natt på totalt antall gjester.

##### Løsning
$$\frac{120}{260} \approx 0{,}462$$
Omtrent 46 % av gjestene overnattet én natt.

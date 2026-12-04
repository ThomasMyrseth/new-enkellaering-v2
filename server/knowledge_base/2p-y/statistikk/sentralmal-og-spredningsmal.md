---
tittel: Sentralmål og spredningsmål
rekkefølge: 1
---
Sentralmålene gjennomsnitt, median og typetall beskriver hva som er typisk. Spredningsmålene variasjonsbredde og standardavvik beskriver hvor mye verdiene varierer. Sammen gir de et godt bilde av et datasett.

## Regler
- **Gjennomsnitt**: $$\bar{x} = \frac{\text{summen av verdiene}}{\text{antall verdier}}$$
- **Median**: den midterste verdien når verdiene er sortert. Ved partall antall er den gjennomsnittet av de to midterste.
- **Variasjonsbredde**: $$\text{største verdi} - \text{minste verdi}$$
- **Standardavvik** ($n$ verdier): $$s = \sqrt{\frac{(x_1 - \bar{x})^2 + \cdots + (x_n - \bar{x})^2}{n}}$$

## Nøkkelpunkter
- Medianen er lite påvirket av ekstreme verdier. Gjennomsnittet kan trekkes langt opp eller ned av noen få.
- Når gjennomsnittet er mye større enn medianen, er det noen få store verdier i datasettet.
- Stort standardavvik betyr stor variasjon. Sammenlign alltid to grupper med både sentralmål og spredningsmål.
- På del 2 regner du ut standardavviket med regneark, GeoGebra eller Python. Skriv hvilket verktøy du har brukt.

## Eksamensoppgaver
### eksamen-1: Personer i skiheisen
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
Ina og Emil teller hvor mange personer som sitter i hver gondol som passerer.
$$5 \quad 2 \quad 3 \quad 6 \quad 3 \quad 5 \quad 1 \quad 6 \quad 7 \quad 2$$
Bestem medianen og gjennomsnittet.

##### Hint
Sorter tallene. Med 10 tall er medianen gjennomsnittet av tall nummer 5 og 6.

##### Løsning
Sortert: $1, 2, 2, 3, 3, 5, 5, 6, 6, 7$.
$$\text{median} = \frac{3 + 5}{2} = 4 \qquad \bar{x} = \frac{40}{10} = 4$$

#### b)
Bestem den kumulative frekvensen for 5 personer. Gi en praktisk tolkning.

##### Hint
Tell gondolene med 5 personer eller færre.

##### Løsning
Den kumulative frekvensen er 7. Sju av de ti gondolene hadde 5 eller færre personer.

### eksamen-2: Sykkelturer
- eksamen: 2P-Y vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v24-LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Jonas syklet 15 turer i sommer. Lengdene i kilometer var:
$$12 \quad 18 \quad 15 \quad 20 \quad 9 \quad 14 \quad 16 \quad 22 \quad 13 \quad 15 \quad 17 \quad 11 \quad 19 \quad 15 \quad 14$$
Vennen Lars syklet også 15 turer. Gjennomsnittet hans var 13,0 km, medianen 10 km og standardavviket 8,5 km. Hva kan du si om turene til Lars sammenlignet med turene til Jonas?

##### Hint
Regn ut gjennomsnitt, median og standardavvik for Jonas med et digitalt verktøy, og sammenlign målene ett for ett.

##### Løsning
For Jonas er $\bar{x} \approx 15{,}3$ km, medianen 15 km og $s \approx 3{,}4$ km.

Lars har kortere turer både i gjennomsnitt og i median. Standardavviket hans er mye større, så lengden på turene varierer mye mer. At gjennomsnittet hans er høyere enn medianen, tyder på at han hadde noen få svært lange turer og mange korte.

#### b)
Noen av turene syklet de sammen. Tabellen viser den kumulative frekvensen for lengden på fellesturene.

| Lengde (km) | 9 | 12 | 14 | 15 | 22 |
|---|---|---|---|---|---|
| Kumulativ frekvens | 1 | 2 | 4 | 6 | 7 |

Argumenter for at begge påstandene er riktige:
1. De syklet to turer på 14 km sammen.
2. Lars var ikke med på alle turene Jonas syklet på 15 km.

##### Hint
Frekvensen for én lengde er differansen mellom to kumulative frekvenser. Hvor mange turer på 15 km syklet Jonas?

##### Løsning
1. Frekvensen for 14 km er $4 - 2 = 2$, så de syklet to turer på 14 km sammen.
2. Frekvensen for 15 km er $6 - 4 = 2$. Jonas syklet tre turer på 15 km, så Lars var med på bare to av dem.

## Øvingsoppgaver
### oving-1: Typetall og variasjonsbredde
- nivå: lett

#### a)
Skostørrelsene i en gruppe er $38, 42, 40, 38, 44, 39, 38, 41$. Finn typetallet og variasjonsbredden. Hvorfor er typetallet nyttig for en skobutikk?

##### Hint
Typetallet er verdien som forekommer flest ganger.

##### Løsning
Typetallet er 38, og variasjonsbredden er $44 - 38 = 6$. En skobutikk bør ha flest sko i den størrelsen som selges oftest, og den forteller typetallet.

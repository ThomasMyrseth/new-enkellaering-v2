---
tittel: Binomisk og hypergeometrisk fordeling
rekkefølge: 2
---
Binomisk fordeling brukes når vi gjentar det samme uavhengige forsøket $n$ ganger. Hypergeometrisk fordeling brukes når vi trekker uten tilbakelegging fra en liten gruppe, slik at sannsynlighetene endrer seg underveis.

## Regler
- **Binomisk fordeling** ($n$ uavhengige forsøk, sannsynlighet $p$ hver gang): $$P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}$$
- **Forventning og varians, binomisk**: $$E(X) = np \qquad \mathrm{Var}(X) = np(1 - p)$$
- **Hypergeometrisk fordeling** ($m$ «gode» av $N$, trekker $n$ uten tilbakelegging): $$P(X = k) = \frac{\binom{m}{k}\binom{N - m}{n - k}}{\binom{N}{n}}$$

## Nøkkelpunkter
- Binomisk krever fire ting: fast antall forsøk, to utfall, samme $p$ og uavhengighet. Nevn dem når oppgaven spør «hvilke antakelser gjør du?».
- Hypergeometrisk passer når vi trekker fra en liten mengde uten å legge tilbake, for eksempel kandidater til intervju eller kuler fra en kurv.
- Er gruppen stor i forhold til utvalget, er hypergeometrisk og binomisk nesten like.
- Eksempler fra virkeligheten: kvalitetskontroll av produkter (binomisk), Lotto og utvalg av personer (hypergeometrisk).
- På del 2 bruker eleven sannsynlighetskalkulatoren i GeoGebra.

## Eksamensoppgaver
### eksamen-2: Billettkontroll på bussen
- eksamen: S2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 4
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Amir tar bussen 25 ganger. Sannsynligheten for billettkontroll på en tur er 4 %. La $X$ være antall kontroller på de 25 turene. Bestem $E(X)$ og $\mathrm{Var}(X)$.

##### Hint
$X$ er binomisk fordelt med $n = 25$ og $p = 0{,}04$.

##### Løsning
$$E(X) = 25 \cdot 0{,}04 = 1 \qquad \mathrm{Var}(X) = 25 \cdot 0{,}04 \cdot 0{,}96 = 0{,}96$$

#### b)
En billett koster 50 kroner, og boten er 1500 kroner hvis han blir tatt uten billett. Vis at det trolig lønner seg for Amir å kjøpe billett.

##### Hint
Sammenlign hva 25 billetter koster med forventet sum av bøter.

##### Løsning
25 billetter koster $25 \cdot 50 = 1250$ kroner. Uten billett er forventet antall bøter $E(X) = 1$, som gir forventet bot $1 \cdot 1500 = 1500$ kroner. Siden $1500 > 1250$, lønner det seg i gjennomsnitt å kjøpe billett.

### eksamen-3: Hvor mange perler lå i posen?
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING

#### a)
En pose inneholder like mange hvite og svarte perler. Kari trekker 17 perler tilfeldig og får 10 hvite og 7 svarte. Bestem sannsynligheten for dette resultatet dersom posen inneholdt 24 perler.

##### Hint
Det er 12 hvite og 12 svarte perler. Trekningen er uten tilbakelegging, så bruk hypergeometrisk fordeling.

##### Løsning
$$P = \frac{\binom{12}{10}\binom{12}{7}}{\binom{24}{17}} = \frac{66 \cdot 792}{346\,104} = \frac{66}{437} \approx 0{,}151$$

#### b)
Hva er det mest sannsynlige antallet perler i posen?

##### Hint
La posen ha $m$ hvite og $m$ svarte perler. Regn ut sannsynligheten for ulike $m$ i en tabell i regneark eller CAS, og finn den største.

##### Løsning
$$P(m) = \frac{\binom{m}{10}\binom{m}{7}}{\binom{2m}{17}}$$

| Perler i posen | 30 | 32 | 34 | 36 | 38 |
|---|---|---|---|---|---|
| Sannsynlighet | 0,16136 | 0,16194 | 0,16208 | 0,16197 | 0,16173 |

Sannsynligheten er størst når posen har 34 perler, 17 av hver farge.

## Øvingsoppgaver
### oving-1: Antall seksere
- nivå: lett

#### a)
Du kaster en vanlig terning 10 ganger. La $X$ være antall seksere. Bestem $P(X = 2)$ og $E(X)$.

##### Hint
$X$ er binomisk med $n = 10$ og $p = \frac{1}{6}$.

##### Løsning
$$P(X = 2) = \binom{10}{2}\left(\frac{1}{6}\right)^2\left(\frac{5}{6}\right)^8 \approx 0{,}291$$
$$E(X) = 10 \cdot \frac{1}{6} = \frac{5}{3} \approx 1{,}67$$

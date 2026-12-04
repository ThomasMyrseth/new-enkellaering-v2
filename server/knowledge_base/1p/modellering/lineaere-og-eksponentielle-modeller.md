---
tittel: Lineære og eksponentielle modeller
rekkefølge: 1
---
Øker en størrelse med like mye hver gang, passer en lineær modell. Øker den med like mange prosent hver gang, passer en eksponentiell modell. Med regresjon finner du modellen som passer best til en tabell med data.

## Regler
- **Lineær modell** (fast økning $a$ per tidsenhet): $$f(x) = ax + b$$
- **Eksponentiell modell** (fast prosentvis endring): $$g(x) = a \cdot b^x, \quad b = 1 + \frac{p}{100}$$
- **Vekstfaktor fra to målinger** som ligger $n$ tidsenheter fra hverandre: $$b = \left(\frac{\text{sluttverdi}}{\text{startverdi}}\right)^{\frac{1}{n}}$$
- **Regresjon** (GeoGebra, liste med punkter): $$\text{RegLin}(\text{liste}) \qquad \text{RegEksp}(\text{liste}) \qquad \text{RegPot}(\text{liste})$$

## Nøkkelpunkter
- Lineær vekst: like stor økning hver gang. Eksponentiell vekst: like stor prosentvis økning hver gang.
- «Vis at modellen er god»: tegn punktene og grafen i samme koordinatsystem, eller gjør regresjon og sammenlign tallene med modellen.
- Tolk $b$ i $a \cdot b^x$ som prosent: $b = 1{,}2$ betyr 20 % økning per tidsenhet.
- Stigningstallet mellom to punkter på en eksponentiell graf er den gjennomsnittlige økningen per tidsenhet i den perioden.
- Se figuren [Lineær og eksponentiell vekst](kb:1p/modellering/figur/lineaer-og-eksponentiell-vekst). Eksponentiell vekst starter sakte, men går alltid forbi lineær vekst til slutt.

## Eksamensoppgaver
### eksamen-1: Brukere av en app
- eksamen: 1P vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V25_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/1P_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Tabellen viser antall nye brukere av en app i noen måneder. $x$ er antall måneder etter desember 2023, så $x = 1$ er januar 2024.

| $x$ | 1 | 4 | 7 | 10 | 13 |
|---|---|---|---|---|---|
| Nye brukere | 470 | 840 | 1420 | 2490 | 4300 |

Vis at funksjonen $A(x) = 400 \cdot 1{,}2^x$ er en god modell for antall nye brukere.

##### Hint
Legg punktene inn i en liste og gjør eksponentiell regresjon, eller tegn punktene og grafen til $A$ i samme koordinatsystem.

##### Løsning
Eksponentiell regresjon på punktene gir omtrent
$$y = 395 \cdot 1{,}20^x$$
som er svært nær $A(x) = 400 \cdot 1{,}2^x$. Modellverdiene $A(1) = 480$, $A(4) \approx 829$, $A(7) \approx 1433$, $A(10) \approx 2477$ og $A(13) \approx 4280$ ligger nær tallene i tabellen. Modellen er god.

#### b)
Gi en praktisk tolkning av tallet $1{,}2$ i modellen.

##### Hint
$1{,}2$ er en vekstfaktor.

##### Løsning
Antall nye brukere øker med 20 % hver måned.

#### c)
Bestem stigningstallet til linja gjennom $(3, A(3))$ og $(12, A(12))$. Gi en praktisk tolkning av svaret.

##### Hint
Regn ut $A(3)$ og $A(12)$ med CAS.

##### Løsning
$$\frac{A(12) - A(3)}{12 - 3} = \frac{400 \cdot 1{,}2^{12} - 400 \cdot 1{,}2^3}{9} \approx \frac{3566{,}4 - 691{,}2}{9} \approx 319$$
Fra mars 2024 til desember 2024 økte antall nye brukere i gjennomsnitt med omtrent 319 per måned.

#### d)
Hvor mange nye brukere får appen i juni 2025, ifølge modellen?

##### Hint
Juni 2025 er 18 måneder etter desember 2023.

##### Løsning
$$A(18) = 400 \cdot 1{,}2^{18} \approx 10\,649$$
Modellen gir omtrent 10 600 nye brukere i juni 2025.

### eksamen-2: Lineær eller eksponentiell vekst?
- eksamen: 1P høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://www.matematikk.net/res/eksamen/1P/eks/LK20/1P_H24_LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/1P_2024_h%C3%B8st_LK20_L%C3%98SNING

#### a)
For 6 måneder siden hadde en nettavis 12 000 abonnenter. I dag har den 15 000.

Sett opp et uttrykk for en funksjon $f$ som beskriver utviklingen dersom antallet abonnenter har økt med like mange hver måned. La $x$ være antall måneder etter det første tidspunktet.

##### Hint
Like mange hver måned gir en lineær funksjon. Del økningen på 6.

##### Løsning
Økningen er $15\,000 - 12\,000 = 3000$ på 6 måneder, altså $\frac{3000}{6} = 500$ per måned.
$$f(x) = 500x + 12\,000$$

#### b)
Sett opp et uttrykk for en funksjon $g$ som beskriver utviklingen dersom antallet har økt med like mange prosent hver måned.

##### Hint
Samme prosent hver måned gir en eksponentiell funksjon. Finn vekstfaktoren $b$ fra $12\,000 \cdot b^6 = 15\,000$.

##### Løsning
$$b = \left(\frac{15\,000}{12\,000}\right)^{\frac{1}{6}} = 1{,}25^{\frac{1}{6}} \approx 1{,}038$$
$$g(x) = 12\,000 \cdot 1{,}038^x$$
Antallet har da økt med omtrent 3,8 % per måned.

## Øvingsoppgaver
### oving-1: Verdien av en bil
- nivå: lett

#### a)
Verdien av en bil er gitt ved $V(t) = 300\,000 \cdot 0{,}85^t$ kroner, der $t$ er antall år etter kjøpet. Tolk tallene $300\,000$ og $0{,}85$, og finn verdien etter 4 år.

##### Hint
$300\,000$ er verdien når $t = 0$. Vekstfaktoren $0{,}85$ svarer til en nedgang i prosent.

##### Løsning
Bilen kostet 300 000 kroner, og verdien synker med 15 % per år.
$$V(4) = 300\,000 \cdot 0{,}85^4 \approx 156\,602$$
Etter 4 år er bilen verdt omtrent 156 600 kroner.

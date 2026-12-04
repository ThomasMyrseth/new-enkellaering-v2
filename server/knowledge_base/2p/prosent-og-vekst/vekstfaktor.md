---
tittel: Vekstfaktor
rekkefølge: 2
---
Vekstfaktoren er tallet du ganger med for å få den nye verdien etter en prosentvis endring. Med vekstfaktor kan du regne flere endringer etter hverandre i ett regnestykke, og du kan regne baklengs til verdien før endringen.

## Regler
- **Vekstfaktor ved økning** ($p\,\%$ økning): $$V = 1 + \frac{p}{100}$$
- **Vekstfaktor ved nedgang** ($p\,\%$ nedgang): $$V = 1 - \frac{p}{100}$$
- **Ny verdi**: $$\text{ny verdi} = \text{gammel verdi} \cdot V$$
- **Verdien før endringen**: $$\text{gammel verdi} = \frac{\text{ny verdi}}{V}$$
- **Flere endringer etter hverandre**: $$\text{ny verdi} = \text{gammel verdi} \cdot V_1 \cdot V_2 \cdots V_n$$

## Nøkkelpunkter
- $V > 1$ betyr økning og $V < 1$ betyr nedgang. $V = 0{,}72$ betyr 28 % nedgang, ikke 72 %.
- 10 % ned og så 10 % opp gir ikke tilbake startverdien: $0{,}9 \cdot 1{,}1 = 0{,}99$.
- Lik økning i kroner hvert år gir minkende prosentvis økning. Lik prosentvis økning gir voksende økning i kroner.
- Eksamen spør ofte hva et uttrykk som $\frac{30\,000}{1{,}08 \cdot 0{,}95^2}$ forteller. Les hver faktor som én prosentvis endring.
- Se figuren [Vekstfaktor og vekst over tid](kb:2p/prosent-og-vekst/figur/vekstfaktor-graf) for hvordan $V$ styrer veksten.

## Eksamensoppgaver
### eksamen-3: Fyll ut tabellen med vekstfaktorer
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Fyll inn verdiene som mangler.

| Vekstfaktor | Prosentvis endring |
|---|---|
| 1,08 | +8 % |
| 1,3 | |
| | +12,5 % |
| | −35 % |
| 0,72 | |
| 3 | |

##### Hint
Bruk $V = 1 + \frac{p}{100}$ ved økning og $V = 1 - \frac{p}{100}$ ved nedgang. Når $V$ er gitt, er endringen $(V - 1) \cdot 100\,\%$.

##### Løsning
| Vekstfaktor | Prosentvis endring |
|---|---|
| 1,08 | +8 % |
| 1,3 | +30 % |
| 1,125 | +12,5 % |
| 0,65 | −35 % |
| 0,72 | −28 % |
| 3 | +200 % |

For eksempel er $V = 3$ en endring på $(3 - 1) \cdot 100\,\% = 200\,\%$.

### eksamen-4: Opp og ned med samme prosent
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 4
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Prisen for en vare settes opp med 25 %. Senere settes den ned med 25 %. Koster varen nå mer enn, mindre enn eller det samme som før de to endringene? Begrunn svaret.

##### Hint
Gang sammen de to vekstfaktorene.

##### Løsning
$$1{,}25 \cdot 0{,}75 = 0{,}9375$$
Varen koster nå 93,75 % av den opprinnelige prisen, altså mindre enn før. Nedgangen på 25 % regnes av en høyere pris enn økningen.

### eksamen-5: Hva forteller uttrykket?
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Prisen for en vare har endret seg tre ganger det siste året. Uttrykket nedenfor viser prisen før de tre endringene.
$$\frac{24\,000}{1{,}10 \cdot 0{,}90^2}$$
Hva forteller uttrykket om prisendringene?

##### Hint
Hvilken verdi deler du med vekstfaktoren for å finne verdien før endringene? Les hver vekstfaktor for seg.

##### Løsning
Prisen i dag er 24 000 kroner. Vi deler på vekstfaktorene for å regne baklengs. Faktoren $1{,}10$ er én økning på 10 %, og $0{,}90^2$ er to nedganger på 10 %. Prisen er altså satt opp med 10 % én gang og ned med 10 % to ganger. Prisen før endringene var
$$\frac{24\,000}{1{,}10 \cdot 0{,}81} \approx 26\,936 \text{ kroner}$$

## Øvingsoppgaver
### oving-3: Tre økninger på rad
- nivå: middels

#### a)
Prisen for et månedskort økte med 4 % tre år på rad. Hvor mange prosent økte prisen med til sammen?

##### Hint
Bruk vekstfaktoren tre ganger. Tre økninger på 4 % er ikke det samme som 12 %.

##### Løsning
$$1{,}04^3 = 1{,}124864$$
Prisen økte med omtrent 12,5 % til sammen.

### oving-4: Finn prisen før salget
- nivå: lett

#### a)
En jakke koster 1 360 kroner etter at prisen er satt ned med 15 %. Hva kostet jakka før salget?

##### Hint
Vekstfaktoren er $0{,}85$. Del den nye prisen på vekstfaktoren.

##### Løsning
$$\frac{1\,360}{0{,}85} = 1\,600$$
Jakka kostet 1 600 kroner før salget.

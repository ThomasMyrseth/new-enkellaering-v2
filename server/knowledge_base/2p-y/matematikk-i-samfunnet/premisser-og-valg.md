---
tittel: Premisser og valg
rekkefølge: 1
---
Hvilket tilbud som lønner seg, avhenger ofte av hvordan du bruker det: hvor mange timer, kilometer eller måneder. Ved å sette opp et uttrykk for hvert alternativ kan du finne grensene der svaret skifter, og forklare hvordan premissene påvirker valget.

## Regler
- **Fast del og variabel del** (fast beløp $b$, pris $a$ per enhet): $$K(x) = ax + b$$
- **Lønner seg fra** (likt der to uttrykk er like): $$K_1(x) = K_2(x)$$
- **Billigst i et område**: løs ulikhetene $$K_1(x) < K_2(x) \quad\text{og}\quad K_1(x) < K_3(x)$$

## Nøkkelpunkter
- Skriv premissene tydelig: «vi antar at du kjører 15 000 km per år», «vi regner med hele timer».
- Tegn alle alternativene i samme koordinatsystem. Skjæringspunktene viser hvor valget skifter.
- Sjekk grensene med hele tall: rund av i den retningen som gir et riktig svar i praksis.
- Diskuter hva som skjer hvis premissene endrer seg, for eksempel høyere strømpris eller lengre kjørelengde.

## Eksamensoppgaver
### eksamen-1: Tre medlemskap på et treningssenter
- eksamen: 2P-Y vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 2
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v26-LK20.pdf
- side: 9
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Et treningssenter tilbyr tre medlemskap:

| Medlemskap | Månedsavgift (kroner) | Pris per time (kroner) |
|---|---|---|
| Basis, $B$ | 200 | 60 |
| Standard, $S$ | 400 | 30 |
| Premium, $P$ | 900 | 0 |

La $x$ være antall timer et medlem trener i løpet av en måned. Bestem uttrykk for de totale månedskostnadene $B(x)$, $S(x)$ og $P(x)$.

##### Hint
Månedsavgiften er den faste delen, og prisen per time ganges med $x$.

##### Løsning
$$B(x) = 60x + 200 \qquad S(x) = 30x + 400 \qquad P(x) = 900$$

#### b)
Hvor mange timer må et medlem trene per måned for at standard medlemskap skal lønne seg?

##### Hint
Standard må være billigere enn både basis og premium. Løs $S(x) < B(x)$ og $S(x) < P(x)$.

##### Løsning
$$30x + 400 < 60x + 200 \quad\Rightarrow\quad 200 < 30x \quad\Rightarrow\quad x > 6{,}67$$
$$30x + 400 < 900 \quad\Rightarrow\quad 30x < 500 \quad\Rightarrow\quad x < 16{,}67$$
Standard lønner seg når medlemmet trener fra 7 til 16 timer per måned. Kontroll: ved 7 timer er $S = 610$ og $B = 620$, og ved 16 timer er $S = 880$ og $P = 900$.

## Øvingsoppgaver
### oving-1: Medlemskort på kino
- nivå: lett

#### a)
Et medlemskort på kino koster 249 kroner per år og gir 30 kroner rabatt på hver billett. Hvor mange ganger må du gå på kino i løpet av et år for at kortet skal lønne seg?

##### Hint
Hvor mange rabatter på 30 kroner trengs for å dekke 249 kroner?

##### Løsning
$$\frac{249}{30} = 8{,}3$$
Etter 8 kinobesøk har du spart 240 kroner, som er mindre enn 249. Kortet lønner seg hvis du går 9 ganger eller mer.

### oving-2: Elbil eller bensinbil?
- nivå: vanskelig

#### a)
En elbil koster 250 000 kroner, og energien koster 0,25 kroner per km. En bensinbil koster 200 000 kroner, og drivstoffet koster 1,20 kroner per km. Etter hvor mange kilometer har elbilen blitt billigst totalt? Hvor mange år tar det med 10 000 km og med 20 000 km per år? Hvilke premisser bygger svaret på?

##### Hint
Sett opp $E(x) = 0{,}25x + 250\,000$ og $F(x) = 1{,}20x + 200\,000$, der $x$ er antall kilometer. Løs $E(x) = F(x)$.

##### Løsning
$$0{,}25x + 250\,000 = 1{,}20x + 200\,000 \quad\Rightarrow\quad 0{,}95x = 50\,000 \quad\Rightarrow\quad x \approx 52\,632$$
Elbilen er billigst totalt etter omtrent 52 600 km. Det tar omtrent 5,3 år med 10 000 km per år og 2,6 år med 20 000 km per år.

Svaret bygger på at prisene per kilometer er faste, og at det ikke er andre forskjeller i kostnadene. Service, forsikring, bompenger og bruktverdi er ikke med. Endrer strømprisen eller bensinprisen seg, flytter grensen seg.

---
tittel: Premisser og valg
rekkefølge: 1
---
Hvilket tilbud som lønner seg, avhenger ofte av hvordan du bruker det: hvor mange timer, kilometer eller måneder. Ved å sette opp et uttrykk for hvert alternativ kan du finne grensene der svaret skifter, og forklare hvordan premissene påvirker valget.

## Regler
- **Fast del og variabel del** (fast beløp $b$, pris $a$ per enhet): $$K(x) = ax + b$$

  Mange tilbud har en fast del og en variabel del. Den faste delen $b$ betaler du uansett, for eksempel en månedsavgift. Den variable delen er prisen per enhet $a$ ganget med antall enheter $x$. $K(x)$ er den totale kostnaden.

  Tenk på et strømabonnement. Du betaler et fastbeløp hver måned, og så for strømmen du bruker. Jo mer du bruker, jo mer betyr prisen per enhet.

  Eksempel: en bildelingstjeneste koster 99 kroner i måneden pluss 4 kroner per kilometer.

  $$K(x) = 4x + 99$$

  Kjører du 150 km i en måned, betaler du $4 \cdot 150 + 99 = 699$ kroner. Grafen er en rett linje som skjærer $y$-aksen i den faste delen og har prisen per enhet som stigningstall.

  Vanlig feil: å bytte om den faste delen og prisen per enhet. Spør deg: hva betaler jeg selv om jeg ikke bruker tjenesten? Det er $b$.
- **Lønner seg fra** (likt der to uttrykk er like): $$K_1(x) = K_2(x)$$

  To tilbud koster like mye der uttrykkene er like. Det punktet er grensen der det ene tilbudet slutter å være billigst og det andre tar over. Du finner grensen ved å sette uttrykkene lik hverandre og løse for $x$.

  Tenk på to linjer i samme koordinatsystem. Den ene starter lavere, men stiger brattere. Den andre starter høyere, men stiger slakere. Der de krysser, koster tilbudene det samme. Etter krysset er tilbudet med den slakeste linjen billigst.

  Eksempel: abonnement A koster 150 kroner i måneden pluss 2 kroner per minutt. Abonnement B koster 300 kroner i måneden pluss 0,50 kroner per minutt.

  $$2x + 150 = 0{,}5x + 300 \quad\Rightarrow\quad 1{,}5x = 150 \quad\Rightarrow\quad x = 100$$

  Ved 100 minutter koster begge 350 kroner. Ringer du mer enn 100 minutter, lønner B seg.

  Vanlig feil: å stoppe ved $x = 100$ uten å si hvilket tilbud som er billigst på hver side av grensen. Sett inn én verdi på hver side for å sjekke.
- **Billigst i et område**: løs ulikhetene $$K_1(x) < K_2(x) \quad\text{og}\quad K_1(x) < K_3(x)$$

  Med tre eller flere tilbud er det ikke nok å finne ett skjæringspunkt. Et tilbud er billigst bare der det er billigere enn alle de andre samtidig. Da løser du én ulikhet for hvert av de andre tilbudene. Svaret er de $x$-verdiene som oppfyller alle ulikhetene.

  Hver ulikhet gir en grense. Den ene sier hvor tilbudet blir billigere enn ett alternativ. Den andre sier hvor det slutter å være billigere enn et annet. Området mellom grensene er der tilbudet lønner seg.

  Eksempel: en sykkelutleie har tre tilbud, der $x$ er antall timer. Tilbud 1 koster 40 kroner per time: $K_1(x) = 40x$. Tilbud 2 koster 100 kroner pluss 20 kroner per time: $K_2(x) = 20x + 100$. Tilbud 3 koster 300 kroner uansett: $K_3(x) = 300$. Når er tilbud 2 billigst?

  $$20x + 100 < 40x \quad\Rightarrow\quad x > 5 \qquad 20x + 100 < 300 \quad\Rightarrow\quad x < 10$$

  Tilbud 2 er billigst når du sykler mer enn 5 og mindre enn 10 timer.

  Vanlig feil: å løse bare én av ulikhetene. Da kan svaret inneholde et område der et tredje tilbud er enda billigere.

## Nøkkelpunkter
- Skriv premissene tydelig: «vi antar at du kjører 15 000 km per år», «vi regner med hele timer».

  Et premiss er en forutsetning svaret bygger på. Hvilket tilbud som lønner seg, avhenger ofte av hvordan tjenesten brukes. Derfor må du skrive hva du antar, for eksempel hvor langt du kjører eller om du regner med hele timer.

  Premissene gjør svaret etterprøvbart. Leseren ser hva svaret gjelder for, og kan vurdere om det passer for dem.

  Slik gjør du det. Skriv hvilke tall du har valgt, og hvorfor. Skriv hva du har sett bort fra, for eksempel prisendringer eller ekstra gebyrer. Skriv hvilken enhet du regner med.

  Eksempel: «Vi antar at familien kjører 12 000 km per år, og at strømprisen er den samme hele perioden. Vi ser bort fra service og forsikring.» Med disse premissene kan du regne ut når en elbil lønner seg, og leseren vet hva svaret bygger på.

  Vanlig feil: å skrive en konklusjon som «elbil lønner seg» uten premisser. Den gjelder kanskje bare for dem som kjører mye.
- Tegn alle alternativene i samme koordinatsystem. Skjæringspunktene viser hvor valget skifter.

  Når alle alternativene står i samme koordinatsystem, ser du raskt hvilket som er billigst for hver $x$. Det billigste alternativet er grafen som ligger lavest. Skjæringspunktene mellom grafene viser hvor valget skifter.

  Slik gjør du det i GeoGebra. Skriv inn hvert uttrykk, for eksempel `K_1(x) = 40x`. Bruk «Skjæring» for å finne skjæringspunktene. Les av $x$-koordinatene, og skriv hvilket alternativ som ligger lavest i hvert område.

  Eksempel: med de tre sykkeltilbudene $K_1(x) = 40x$, $K_2(x) = 20x + 100$ og $K_3(x) = 300$ ligger $K_1$ lavest fra 0 til 5 timer. $K_2$ ligger lavest fra 5 til 10 timer, og $K_3$ ligger lavest etter 10 timer. Skjæringspunktene som betyr noe, er $(5, 200)$ og $(10, 300)$.

  Vanlig feil: å bruke et skjæringspunkt der en tredje graf ligger under. $K_1$ og $K_3$ krysser hverandre ved $x = 7{,}5$, men der er $K_2$ billigere enn begge. Der skifter ikke valget.
- Sjekk grensene med hele tall: rund av i den retningen som gir et riktig svar i praksis.

  Grensen du regner ut, er ofte et desimaltall. Men i praksis kjøper du hele billetter, trener hele timer og har hele personer. Da må du runde av, og retningen avhenger av spørsmålet.

  Slik gjør du det. Regn ut grensen. Se om $x$ må være større eller mindre enn grensen for at tilbudet skal lønne seg. Rund av til det nærmeste hele tallet på riktig side. Sjekk ved å sette tallet inn i begge uttrykkene.

  Eksempel: et busskort koster 520 kroner i måneden, og en enkeltbillett koster 45 kroner. Kortet lønner seg når $45x > 520$, altså når $x > 11{,}6$. Det minste hele tallet som stemmer, er 12. Sjekk: 11 turer koster $11 \cdot 45 = 495$ kroner, som er mindre enn 520. 12 turer koster $12 \cdot 45 = 540$ kroner, som er mer. Kortet lønner seg fra 12 turer.

  Vanlig feil: å runde til nærmeste hele tall uten å tenke. Er grensen $x < 8{,}7$, er 8 det største hele tallet som stemmer, selv om 8,7 vanligvis rundes til 9.
- Diskuter hva som skjer hvis premissene endrer seg, for eksempel høyere strømpris eller lengre kjørelengde.

  Svaret ditt gjelder bare for premissene du har valgt. Endrer en pris eller et forbruk seg, kan grensen flytte seg, og et annet tilbud kan bli best. En god vurdering sier noe om dette.

  Slik gjør du det. Velg ett premiss som kan endre seg, for eksempel strømprisen. Endre tallet, og regn ut svaret på nytt. Beskriv hvilken vei svaret flyttet seg, og hva det betyr for valget.

  Eksempel: en varmepumpe koster 30 000 kroner og sparer 10 000 kWh strøm per år. Med en strømpris på 1,20 kroner per kWh sparer du 12 000 kroner i året. Da er varmepumpen nedbetalt etter

  $$\frac{30\,000}{12\,000} = 2{,}5 \text{ år}$$

  Faller strømprisen til 0,80 kroner per kWh, sparer du bare 8000 kroner i året. Da tar det $\frac{30\,000}{8000} = 3{,}75$ år.

  Vanlig feil: å gi bare én konklusjon, som om premissene aldri kan endre seg.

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

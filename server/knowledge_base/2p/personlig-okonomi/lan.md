---
tittel: Serielån og annuitetslån
rekkefølge: 2
---
Et terminbeløp består av avdrag og renter. I et serielån er avdraget likt hver termin, så terminbeløpet synker. I et annuitetslån er terminbeløpet likt hver termin, så avdraget vokser mens rentene synker.

## Regler
- **Terminbeløp**: $$\text{terminbeløp} = \text{avdrag} + \text{renter}$$
- **Renter i en termin** ($r$ = rentesats per termin): $$\text{renter} = \text{restgjeld} \cdot r$$
- **Avdrag i et serielån** ($L$ = lånebeløp, $n$ = antall terminer): $$\text{avdrag} = \frac{L}{n}$$
- **Terminbeløp i et annuitetslån** (beregnes vanligvis med regneark eller lånekalkulator): $$T = L \cdot \frac{r}{1 - (1 + r)^{-n}}$$
- **Månedlig rente som svarer til en årlig rente** ($r_{\text{år}}$ per år, $r_m$ per måned): $$(1 + r_m)^{12} = 1 + r_{\text{år}}$$

## Nøkkelpunkter
- Kjenn igjen lånetypen: like søyler med avdrag betyr serielån, like høye søyler totalt betyr annuitetslån.
- Serielånet er billigst totalt, fordi gjelden betales ned raskere. Annuitetslånet gir lavere terminbeløp i starten.
- Boliglån krever minst 15 % egenkapital, og at du tåler en renteøkning på 3 prosentpoeng.
- I starten av et langt annuitetslån er det meste av terminbeløpet renter.
- En nedbetalingsplan lages lettest i regneark eller med et program: renter, avdrag og ny restgjeld for hver termin.
- Se figuren [Serielån og annuitetslån](kb:2p/personlig-okonomi/figur/annuitet-og-serielan) for hvordan renter og avdrag fordeler seg.

## Eksamensoppgaver
### eksamen-1: Les av nedbetalingsplanen
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING

#### a)
Martine har et lån med fast årlig rente og én termin per år. Lånet skal betales ned på 8 år. Tabellen viser de tre første terminene.

| Termin | Avdrag | Renter |
|---|---|---|
| 1 | 15 000 | 6 000 |
| 2 | 15 000 | 5 250 |
| 3 | 15 000 | 4 500 |

Hvor stort lån har Martine tatt opp?

##### Hint
Avdragene skal til sammen betale hele lånet.

##### Løsning
$$8 \cdot 15\,000 = 120\,000$$
Martine har lånt 120 000 kroner.

#### b)
Er dette et serielån eller et annuitetslån? Begrunn svaret, og finn renten.

##### Hint
Se på avdraget og terminbeløpet fra termin til termin. Rentene i første termin regnes av hele lånet.

##### Løsning
Avdraget er likt hver termin, og terminbeløpet synker ($21\,000$, $20\,250$, $19\,500$). Det er et serielån.
$$r = \frac{6\,000}{120\,000} = 0{,}05$$
Renten er 5 % per år.

### eksamen-2: Nedbetalingsplan for et forbrukslån
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Amir tar opp et forbrukslån på 60 000 kroner med en rentesats på 1,2 % per måned. Terminbeløpet er 2 900 kroner per måned. Lag en nedbetalingsplan som viser renter, avdrag og restgjeld. Hvor mange måneder tar det å betale ned lånet?

##### Hint
Hver måned: renter = restgjeld · 0,012, avdrag = 2 900 − renter, ny restgjeld = restgjeld − avdrag. Lag planen i regneark eller med et program.

##### Løsning
De første månedene:

| Måned | Renter | Avdrag | Restgjeld |
|---|---|---|---|
| 1 | 720,00 | 2 180,00 | 57 820,00 |
| 2 | 693,84 | 2 206,16 | 55 613,84 |
| 3 | 667,37 | 2 232,63 | 53 381,21 |

Regnearket fortsetter på samme måte. Restgjelden er betalt etter 24 måneder. Det siste terminbeløpet blir litt mindre, omtrent 2 682 kroner.

### eksamen-3: Boliglån og månedlig rente
- eksamen: 2P vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 6
- poeng: 8
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V24_LK20.pdf
- side: 24
- løsningsforslag: https://matematikk.net/side/2P_2024_V%C3%A5r_L%C3%98SNING

#### a)
Lina vil kjøpe en leilighet til 3 200 000 kroner. Banken krever minst 15 % egenkapital. Hvor mye kan hun høyst låne?

##### Hint
Lånet kan høyst være 85 % av prisen.

##### Løsning
$$3\,200\,000 \cdot 0{,}85 = 2\,720\,000$$
Hun kan høyst låne 2 720 000 kroner.

#### b)
Renten er 6,2 % per år. Banken regner med månedlige terminer. Hvor stor månedlig rente svarer til 6,2 % per år?

##### Hint
Tolv måneder med vekstfaktoren $1 + r_m$ skal gi vekstfaktoren $1{,}062$ for ett år. Løs likningen med CAS.

##### Løsning
$$(1 + r_m)^{12} = 1{,}062 \quad\Rightarrow\quad r_m = 1{,}062^{\frac{1}{12}} - 1 \approx 0{,}005025$$
Den månedlige renten er omtrent 0,503 %.

#### c)
Lina låner 2 720 000 kroner som annuitetslån over 25 år. Terminbeløpet blir omtrent 17 576 kroner per måned. Omtrent hvor stor del av det første terminbeløpet er renter, og hvor stor del er avdrag?

##### Hint
Rentene i første termin regnes av hele lånebeløpet.

##### Løsning
$$\text{renter} = 2\,720\,000 \cdot 0{,}005025 \approx 13\,669$$
$$\text{avdrag} = 17\,576 - 13\,669 = 3\,907$$
Omtrent 78 % av det første terminbeløpet er renter og 22 % er avdrag.

## Øvingsoppgaver
### oving-3: Hva koster lånet totalt?
- nivå: vanskelig

#### a)
Et lån på 200 000 kroner skal betales ned som serielån over 4 år med én termin per år og 6 % rente. Lag en nedbetalingsplan, og finn hvor mye som betales i renter til sammen.

##### Hint
Avdraget er $\frac{200\,000}{4}$. Rentene regnes av restgjelden før hver termin.

##### Løsning
Avdraget er 50 000 kroner hver termin.

| Termin | Restgjeld før | Renter | Terminbeløp |
|---|---|---|---|
| 1 | 200 000 | 12 000 | 62 000 |
| 2 | 150 000 | 9 000 | 59 000 |
| 3 | 100 000 | 6 000 | 56 000 |
| 4 | 50 000 | 3 000 | 53 000 |

Rentene til sammen blir $12\,000 + 9\,000 + 6\,000 + 3\,000 = 30\,000$ kroner.

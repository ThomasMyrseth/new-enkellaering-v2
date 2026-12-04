---
tittel: Klassedelt datamateriale
rekkefølge: 3
---
Når data er gruppert i klasser, kjenner vi ikke de enkelte verdiene. Vi kan likevel anslå gjennomsnitt og median ved å anta at verdiene er jevnt fordelt i hver klasse.

## Regler
- **Klassemidtpunkt** (klassen $[a, b)$): $$m = \frac{a + b}{2}$$
- **Gjennomsnitt** (frekvens $f_i$ og midtpunkt $m_i$ i hver klasse, $n$ observasjoner): $$\bar{x} \approx \frac{m_1 f_1 + m_2 f_2 + \cdots + m_k f_k}{n}$$
- **Median**: finn klassen der den kumulative frekvensen passerer $\frac{n}{2}$, og les av på et kumulativt diagram eller regn lineært inne i klassen.

## Nøkkelpunkter
- Skriv antakelsen: verdiene er jevnt fordelt i hver klasse. Uten den kan du ikke regne.
- Svarene er anslag. Skriv «omtrent» eller «ca.».
- En åpen eller svært bred øverste klasse (for eksempel lønn over 1 million) gjør gjennomsnittsanslaget usikkert.
- Klassene kan ha ulik bredde. Bruk riktig midtpunkt for hver klasse.

## Eksamensoppgaver
### eksamen-4: Alder i et kor
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 6
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING

#### a)
Tabellen viser alderen til de 100 medlemmene i et kor.

| Alder | Antall |
|---|---|
| $[10, 20)$ | 30 |
| $[20, 30)$ | 40 |
| $[30, 50)$ | 20 |
| $[50, 70)$ | 10 |

Vis at gjennomsnittsalderen er omtrent 28,5 år og medianalderen omtrent 25 år. Hvilken antakelse har du gjort?

##### Hint
Bruk klassemidtpunktene 15, 25, 40 og 60. Medianen ligger ved person nummer 50.

##### Løsning
$$\bar{x} \approx \frac{15 \cdot 30 + 25 \cdot 40 + 40 \cdot 20 + 60 \cdot 10}{100} = \frac{2850}{100} = 28{,}5$$
De 30 første er under 20 år. Person nummer 50 er den 20. av de 40 i klassen $[20, 30)$, altså midt i klassen:
$$20 + \frac{20}{40} \cdot 10 = 25$$
Antakelsen er at alderen er jevnt fordelt innenfor hver klasse.

### eksamen-5: Hvilket sentralmål beskriver lønnsnivået?
- eksamen: 2P vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V23_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/2P_2023_V%C3%A5r_L%C3%98SNING

#### a)
Tabellen viser årslønnen til de 100 ansatte i en bedrift, i tusen kroner.

| Årslønn | Antall |
|---|---|
| $[300, 400)$ | 10 |
| $[400, 500)$ | 45 |
| $[500, 600)$ | 30 |
| $[600, 800)$ | 10 |
| $[800, 2000)$ | 5 |

Gjør nødvendige antakelser, og finn gjennomsnittet og medianen.

##### Hint
Bruk klassemidtpunktene. Medianen ligger ved ansatt nummer 50.

##### Løsning
Vi antar at lønnene er jevnt fordelt i hver klasse. Midtpunktene er 350, 450, 550, 700 og 1400.
$$\bar{x} \approx \frac{350 \cdot 10 + 450 \cdot 45 + 550 \cdot 30 + 700 \cdot 10 + 1400 \cdot 5}{100} = \frac{54\,250}{100} = 542{,}5$$
Ansatt nummer 50 er den 40. av de 45 i klassen $[400, 500)$:
$$400 + \frac{40}{45} \cdot 100 \approx 489$$
Gjennomsnittet er omtrent 542 500 kroner, og medianen er omtrent 489 000 kroner.

#### b)
Hvilket sentralmål beskriver lønnsnivået best? Argumenter.

##### Hint
Hva gjør de fem høyeste lønnene med gjennomsnittet?

##### Løsning
Medianen beskriver lønnsnivået best. De fem lønnene i den øverste klassen trekker gjennomsnittet opp, og over halvparten av de ansatte tjener mindre enn gjennomsnittet. I tillegg er midtpunktet 1400 i den brede øverste klassen svært usikkert.

## Øvingsoppgaver
### oving-4: Skjermtid i en klasse
- nivå: vanskelig

#### a)
Tabellen viser hvor mange timer 25 elever brukte på skjerm en lørdag.

| Timer | Antall |
|---|---|
| $[0, 2)$ | 4 |
| $[2, 4)$ | 9 |
| $[4, 6)$ | 8 |
| $[6, 10)$ | 4 |

Finn omtrent gjennomsnittet og medianen.

##### Hint
Midtpunktene er 1, 3, 5 og 8. Medianen er elev nummer 13.

##### Løsning
$$\bar{x} \approx \frac{1 \cdot 4 + 3 \cdot 9 + 5 \cdot 8 + 8 \cdot 4}{25} = \frac{103}{25} = 4{,}12$$
De 4 første er under 2 timer, og de 13 første er under 4 timer. Elev nummer 13 er altså den siste i klassen $[2, 4)$, så medianen er omtrent 4 timer.

Gjennomsnittet er omtrent 4,1 timer, og medianen er omtrent 4 timer.

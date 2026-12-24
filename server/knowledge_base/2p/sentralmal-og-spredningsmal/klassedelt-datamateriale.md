---
tittel: Klassedelt datamateriale
rekkefølge: 3
---
Når data er gruppert i klasser, kjenner vi ikke de enkelte verdiene. Vi kan likevel anslå gjennomsnitt og median ved å anta at verdiene er jevnt fordelt i hver klasse.

## Regler
- **Klassemidtpunkt** (klassen $[a, b)$): $$m = \frac{a + b}{2}$$

  I et klassedelt datamateriale vet du bare hvor mange observasjoner som er i hver klasse, ikke de nøyaktige verdiene. Klassemidtpunktet $m$ er tallet midt mellom den nedre grensen $a$ og den øvre grensen $b$. Vi bruker det som en representant for alle verdiene i klassen.

  Det gir mening når vi antar at verdiene er jevnt fordelt i klassen. Da ligger noen under midtpunktet og noen over, og avvikene jevner seg ut.

  Eksempel: klassen $[20, 30\rangle$ har midtpunktet

  $$m = \frac{20 + 30}{2} = 25$$

  Klassen $[30, 50\rangle$ har midtpunktet $\frac{30 + 50}{2} = 40$.

  Vanlig feil: å bruke den nedre grensen, 20, eller å regne ut midtpunktet som om alle klassene var like brede.
- **Gjennomsnitt** (frekvens $f_i$ og midtpunkt $m_i$ i hver klasse, $n$ observasjoner): $$\bar{x} \approx \frac{m_1 f_1 + m_2 f_2 + \cdots + m_k f_k}{n}$$

  For å anslå gjennomsnittet later vi som om alle i en klasse har verdien til klassemidtpunktet. $m_i$ er midtpunktet og $f_i$ er frekvensen i klasse nummer $i$. Produktet $m_i f_i$ er da et anslag for summen av verdiene i den klassen. Legger du sammen for alle $k$ klassene og deler på antall observasjoner $n$, får du et anslag for gjennomsnittet.

  Svaret er et anslag, derfor står det $\approx$ i formelen. I et regneark lager du en kolonne med $m \cdot f$ og summerer den.

  Eksempel: reisetiden til skolen for 20 elever. 6 elever brukte $[0, 10\rangle$ minutter, 10 brukte $[10, 20\rangle$ og 4 brukte $[20, 40\rangle$. Midtpunktene er 5, 15 og 30:

  $$\bar{x} \approx \frac{5 \cdot 6 + 15 \cdot 10 + 30 \cdot 4}{20} = \frac{300}{20} = 15$$

  Gjennomsnittlig reisetid er omtrent 15 minutter.

  Vanlig feil: å dele på antall klasser, her 3, i stedet for antall elever, 20.
- **Median**: finn klassen der den kumulative frekvensen passerer $\frac{n}{2}$, og les av på et kumulativt diagram eller regn lineært inne i klassen.

  Medianen er verdien til personen i midten, altså observasjon nummer $\frac{n}{2}$. Først finner du hvilken klasse denne personen er i. Det gjør du med den kumulative frekvensen. Så regner du lineært inne i klassen, under antakelsen om at verdiene er jevnt fordelt.

  Slik gjør du det:
  1. Regn ut $\frac{n}{2}$.
  2. Finn klassen der den kumulative frekvensen passerer $\frac{n}{2}$.
  3. Regn ut hvor mange av klassens observasjoner du må gå inn i klassen.
  4. Gå like stor andel av klassebredden fra den nedre grensen.

  Eksempel: reisetiden for 20 elever. $\frac{n}{2} = 10$. De kumulative frekvensene er 6, 16 og 20, så medianen ligger i klassen $[10, 20\rangle$. Du må 4 av de 10 elevene inn i klassen:

  $$10 + \frac{4}{10} \cdot 10 = 14$$

  Medianen er omtrent 14 minutter.

  Vanlig feil: å svare med midtpunktet i medianklassen, 15, uten å regne lineært.

## Nøkkelpunkter
- Skriv antakelsen: verdiene er jevnt fordelt i hver klasse. Uten den kan du ikke regne.

  Når du bare kjenner antallet i hver klasse, vet du ikke hvor i klassen verdiene ligger. For å regne må du gjøre en antakelse. Den vanlige er at verdiene er jevnt fordelt i hver klasse. Den gir rett til å bruke midtpunktet og til å regne lineært inne i klassen. Eksamen spør ofte etter den.

  Slik gjør du det:
  1. Skriv antakelsen før du regner: «Jeg antar at verdiene er jevnt fordelt innenfor hver klasse.»
  2. Bruk den når du velger midtpunkt og når du finner medianen.
  3. Kommenter gjerne hvor rimelig antakelsen er.

  Eksempel: i reisetidseksempelet ga antakelsen et gjennomsnitt på omtrent 15 minutter. Hadde alle de 6 elevene i $[0, 10\rangle$ egentlig brukt 9 minutter, ville summen økt fra 300 til 324. Da ville gjennomsnittet blitt

  $$\frac{324}{20} = 16{,}2$$

  Svaret avhenger altså av antakelsen.

  Vanlig feil: å regne riktig, men glemme å skrive antakelsen. Da mangler en del av svaret.
- Svarene er anslag. Skriv «omtrent» eller «ca.».

  Når dataene er klassedelt, kjenner du ikke de virkelige verdiene. Derfor kan du ikke finne det eksakte gjennomsnittet eller den eksakte medianen. Du finner et anslag ut fra antakelsen om jevn fordeling. Det må svaret vise.

  Slik gjør du det:
  1. Bruk $\approx$ i utregningen.
  2. Skriv «omtrent» eller «ca.» i svarsetningen.
  3. Ikke ta med flere desimaler enn det er grunnlag for.

  Eksempel: i reisetidseksempelet kan det virkelige gjennomsnittet ligge et sted mellom to ytterpunkter. Har alle den laveste verdien i klassen sin, blir gjennomsnittet

  $$\frac{0 \cdot 6 + 10 \cdot 10 + 20 \cdot 4}{20} = 9$$

  Har alle nesten den høyeste verdien, blir det nesten 21. Anslaget 15 ligger midt mellom. Svaret skrives derfor som «omtrent 15 minutter».

  Vanlig feil: å skrive svaret som et eksakt tall med mange desimaler, for eksempel 15,000 minutter.
- En åpen eller svært bred øverste klasse (for eksempel lønn over 1 million) gjør gjennomsnittsanslaget usikkert.

  Klassemidtpunktet er et godt anslag når klassen er smal. I en bred klasse kan verdiene ligge langt fra midtpunktet. En åpen klasse, som «over 1 million», har ingen øvre grense. Da må du selv velge en grense for å finne et midtpunkt. Det gjør gjennomsnittsanslaget usikkert, særlig fordi verdiene i den øverste klassen er store.

  Slik håndterer du det:
  1. Se etter åpne eller svært brede klasser.
  2. Velg en rimelig øvre grense for en åpen klasse, og skriv hva du har valgt.
  3. Kommenter usikkerheten, og vurder om medianen er et bedre mål.

  Eksempel: i en bedrift tjener 5 av 100 ansatte mellom 800 000 og 2 000 000 kroner. Midtpunktet 1 400 000 kroner gir et gjennomsnitt på omtrent 542 500 kroner. Tjente de fem egentlig 900 000 kroner hver, ville gjennomsnittet blitt omtrent 517 500 kroner. Medianen ligger i en lavere klasse og blir ikke påvirket.

  Vanlig feil: å presentere gjennomsnittet som sikkert, uten å kommentere den brede øverste klassen.
- Klassene kan ha ulik bredde. Bruk riktig midtpunkt for hver klasse.

  Klassene i en tabell er ikke alltid like brede. Da må du regne ut midtpunktet for hver klasse for seg. Det samme gjelder når du finner medianen. Du må bruke bredden til den klassen medianen ligger i.

  Slik gjør du det:
  1. Regn ut bredden $b - a$ for hver klasse.
  2. Regn ut midtpunktet $\frac{a + b}{2}$ for hver klasse.
  3. Når du finner medianen, bruker du bredden til medianklassen.

  Eksempel: klassene $[10, 20\rangle$, $[20, 30\rangle$, $[30, 50\rangle$ og $[50, 70\rangle$ har midtpunktene 15, 25, 40 og 60. Ligger medianen i $[30, 50\rangle$, og du må 10 av 20 personer inn i klassen, blir medianen

  $$30 + \frac{10}{20} \cdot 20 = 40$$

  Her er klassebredden 20, ikke 10.

  Vanlig feil: å anta at alle klassene er 10 brede, slik at midtpunktet i $[30, 50\rangle$ blir 35.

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
- regel: klassemidtpunkt, gjennomsnitt, median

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
- regel: klassemidtpunkt, gjennomsnitt, median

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

##### Svar
[gjennomsnitt (tusen kr)] tall: 542,5
[median (tusen kr)] tall: 489 ± 1

#### b)
Hvilket sentralmål beskriver lønnsnivået best? Argumenter.

##### Hint
Hva gjør de fem høyeste lønnene med gjennomsnittet?

##### Løsning
Medianen beskriver lønnsnivået best. De fem lønnene i den øverste klassen trekker gjennomsnittet opp, og over halvparten av de ansatte tjener mindre enn gjennomsnittet. I tillegg er midtpunktet 1400 i den brede øverste klassen svært usikkert.

## Øvingsoppgaver
### oving-4: Skjermtid i en klasse
- nivå: vanskelig
- regel: klassemidtpunkt, gjennomsnitt, median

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

##### Svar
[gjennomsnitt (timer)] tall: 4,12 ± 0,05
[median (timer)] tall: 4 ± 0,15

## Flervalg
### flervalg-1
- regel: klassemidtpunkt

Hva er klassemidtpunktet i klassen $[30, 50\rangle$?

- [x] 40
  Riktig. $m = \frac{30 + 50}{2} = 40$.
- [ ] 35
  Du har antatt at klassen er 10 bred. Klassen $[30, 50\rangle$ er 20 bred, så midtpunktet er $\frac{30 + 50}{2}$.
- [ ] 30
  30 er den nedre grensen. Midtpunktet ligger midt mellom grensene.
- [ ] 20
  20 er klassebredden, $50 - 30$. Midtpunktet er $\frac{a + b}{2}$.

### flervalg-2
- regel: gjennomsnitt, klassemidtpunkt

Tabellen viser reisetiden til skolen for 20 elever.

| Minutter | Antall |
|---|---|
| $[0, 10\rangle$ | 6 |
| $[10, 20\rangle$ | 10 |
| $[20, 40\rangle$ | 4 |

Omtrent hvor lang er den gjennomsnittlige reisetiden?

- [x] 15 minutter
  Riktig. $\bar{x} \approx \frac{5 \cdot 6 + 15 \cdot 10 + 30 \cdot 4}{20} = \frac{300}{20} = 15$.
- [ ] 100 minutter
  Du har delt på antall klasser, 3. Del på antall elever, 20.
- [ ] 9 minutter
  Du har brukt de nedre grensene i stedet for midtpunktene. Hver klasse representeres av midtpunktet.
- [ ] 300 minutter
  300 er summen av $m \cdot f$. Du må dele på antall elever, 20.

### flervalg-3
- regel: gjennomsnitt, klassemidtpunkt

Tabellen viser alderen til de 100 medlemmene i et kor.

| Alder | Antall |
|---|---|
| $[10, 20\rangle$ | 30 |
| $[20, 30\rangle$ | 40 |
| $[30, 50\rangle$ | 20 |
| $[50, 70\rangle$ | 10 |

Omtrent hva er gjennomsnittsalderen?

- [x] $28{,}5$ år
  Riktig. Midtpunktene er 15, 25, 40 og 60: $\frac{15 \cdot 30 + 25 \cdot 40 + 40 \cdot 20 + 60 \cdot 10}{100} = \frac{2850}{100} = 28{,}5$.
- [ ] 27 år
  Du har brukt midtpunktene 35 og 55 for de to siste klassene, som om alle klassene var 10 brede. Riktige midtpunkter er 40 og 60.
- [ ] 22 år
  Du har brukt de nedre grensene. Hver klasse representeres av midtpunktet.
- [ ] $712{,}5$ år
  Du har delt på antall klasser, 4. Del på antall medlemmer, 100.

### flervalg-4
- regel: median

Reisetiden for 20 elever: 6 elever i $[0, 10\rangle$, 10 elever i $[10, 20\rangle$ og 4 elever i $[20, 40\rangle$ minutter. Omtrent hva er medianen?

- [x] 14 minutter
  Riktig. $\frac{n}{2} = 10$. De kumulative frekvensene er 6, 16 og 20, så medianen ligger i $[10, 20\rangle$. Du må 4 av 10 elever inn i klassen: $10 + \frac{4}{10} \cdot 10 = 14$.
- [ ] 15 minutter
  15 er midtpunktet i medianklassen. Regn lineært inne i klassen for å finne medianen.
- [ ] 10 minutter
  10 er den nedre grensen i medianklassen. Du må også gå 4 av de 10 elevene inn i klassen.
- [ ] 16 minutter
  16 er den kumulative frekvensen etter klassen $[10, 20\rangle$. Det er et antall elever, ikke en tid.

### flervalg-5
- regel: median

Tabellen viser hvor lang tid 20 personer brukte på en løype.

| Minutter | Antall |
|---|---|
| $[0, 10\rangle$ | 3 |
| $[10, 20\rangle$ | 5 |
| $[20, 40\rangle$ | 8 |
| $[40, 60\rangle$ | 4 |

Omtrent hva er medianen?

- [x] 25 minutter
  Riktig. De kumulative frekvensene er 3, 8, 16 og 20. Person nummer 10 er i $[20, 40\rangle$, 2 av 8 inn i klassen: $20 + \frac{2}{8} \cdot 20 = 25$.
- [ ] 30 minutter
  30 er midtpunktet i medianklassen. Regn lineært inne i klassen.
- [ ] $22{,}5$ minutter
  Du har brukt klassebredden 10. Klassen $[20, 40\rangle$ er 20 bred: $20 + \frac{2}{8} \cdot 20$.
- [ ] 16 minutter
  16 er den kumulative frekvensen etter medianklassen. Det er et antall personer, ikke en tid.

### flervalg-6
- regel: klassemidtpunkt, gjennomsnitt

Hvilken antakelse gjør du når du anslår gjennomsnittet ut fra en klassedelt tabell?

- [x] At verdiene er jevnt fordelt innenfor hver klasse
  Riktig. Da kan midtpunktet representere alle verdiene i klassen.
- [ ] At alle i en klasse har verdien til den nedre grensen
  Da blir anslaget for lavt. Med jevn fordeling bruker du midtpunktet.
- [ ] At alle klassene er like brede
  Klassene kan ha ulik bredde. Du regner ut midtpunktet for hver klasse for seg.
- [ ] At det er like mange observasjoner i hver klasse
  Antallet i hver klasse står i tabellen og brukes som frekvensen $f_i$. Det trenger du ikke anta.

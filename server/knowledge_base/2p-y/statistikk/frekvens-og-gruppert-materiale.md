---
tittel: Frekvens og gruppert materiale
rekkefølge: 2
---
Frekvenstabeller viser hvor ofte hver verdi forekommer. Relativ frekvens gjør antall om til andeler, og kumulativ frekvens summerer opp. Når data er gruppert i klasser, bruker du klassemidtpunkter for å anslå gjennomsnittet.

## Regler
- **Relativ frekvens**: $$\frac{\text{frekvens}}{\text{antall observasjoner}}$$

  Frekvensen er hvor mange ganger en verdi forekommer. Den relative frekvensen er frekvensen delt på det totale antallet observasjoner. Den forteller hvor stor andel av alle observasjonene som har denne verdien.

  Relativ frekvens er et tall mellom 0 og 1. Ganger du med 100, får du prosent. Alle de relative frekvensene i en tabell summerer seg til 1. Det er en god kontroll.

  Relativ frekvens er nyttig når du sammenligner grupper av ulik størrelse.

  Eksempel: i en undersøkelse av 250 elever sykler 60 til skolen.

  $$\frac{60}{250} = 0{,}24$$

  Den relative frekvensen er 0,24, altså 24 % av elevene.

  Vanlig feil: å dele på frekvensen til en annen verdi i stedet for totalen. Nevneren er alltid antall observasjoner til sammen.
- **Kumulativ frekvens** for verdien $a$: antall observasjoner som er mindre enn eller lik $a$.

  Kumulativ betyr «samlet opp». Den kumulative frekvensen for verdien $a$ er hvor mange observasjoner som er $a$ eller mindre. Du finner den ved å legge sammen frekvensene fra den minste verdien og opp til og med $a$.

  Den svarer på spørsmål som «hvor mange har høyst 2 søsken?» eller «hvor mange løp på under 30 minutter?».

  Eksempel: i 20 fotballkamper ble det scoret 0, 1, 2 og 3 mål med frekvensene 4, 7, 6 og 3. De kumulative frekvensene blir 4, 11, 17 og 20. Den kumulative frekvensen for 2 mål er

  $$4 + 7 + 6 = 17$$

  I 17 av de 20 kampene ble det scoret 2 mål eller færre. Den siste kumulative frekvensen er alltid lik det totale antallet, og det er en god kontroll.

  Vanlig feil: å ta med bare frekvensen for $a$, og ikke verdiene under. En annen feil er å tolke den som «mer enn $a$».
- **Gjennomsnitt i klassedelt materiale** ($m_i$ = klassemidtpunkt): $$\bar{x} \approx \frac{m_1 f_1 + m_2 f_2 + \cdots + m_k f_k}{n}$$

  Når data er delt i klasser, vet du ikke de enkelte verdiene. Du vet bare hvor mange som ligger i hver klasse. Da bruker du klassemidtpunktet $m_i$ som et anslag for alle verdiene i klassen. $f_i$ er frekvensen i klassen, og $n$ er det totale antallet.

  Klassemidtpunktet er gjennomsnittet av klassegrensene. Klassen $[20, 30\rangle$ har midtpunktet $\frac{20 + 30}{2} = 25$. Ganger du hvert midtpunkt med frekvensen og summerer, får du et anslag for summen av alle verdiene. Delt på $n$ gir det gjennomsnittet. Svaret er et anslag, derfor står det $\approx$.

  Eksempel: reisetiden til 40 elever er delt i klassene $[0, 10\rangle$, $[10, 20\rangle$ og $[20, 40\rangle$ minutter, med frekvensene 10, 18 og 12. Midtpunktene er 5, 15 og 30.

  $$\bar{x} \approx \frac{5 \cdot 10 + 15 \cdot 18 + 30 \cdot 12}{40} = \frac{680}{40} = 17$$

  Gjennomsnittlig reisetid er omtrent 17 minutter.

  Vanlig feil: å bruke en klassegrense i stedet for midtpunktet, eller å dele på antall klasser i stedet for antall observasjoner.

## Nøkkelpunkter
- Kjenner du antallet og den relative frekvensen, finner du totalen: $n = \frac{\text{frekvens}}{\text{relativ frekvens}}$.

  Relativ frekvens er frekvens delt på totalen. Kjenner du to av de tre tallene, finner du det tredje. Løser du for totalen $n$, får du formelen i nøkkelpunktet.

  Tenk slik: hvis 12 elever er 30 % av klassen, er 10 % av klassen 4 elever. Hele klassen, 100 %, er da 40 elever. Det er det samme som $\frac{12}{0{,}30} = 40$.

  Slik gjør du det. Finn frekvensen for én verdi, altså antallet. Finn den relative frekvensen for den samme verdien. Del antallet på den relative frekvensen. Sjekk at svaret er et helt tall.

  Eksempel: 9 personer i en undersøkelse svarte «ja», og den relative frekvensen for «ja» er 0,15.

  $$n = \frac{9}{0{,}15} = 60$$

  Det var 60 personer med i undersøkelsen.

  Vanlig feil: å gange i stedet for å dele. $9 \cdot 0{,}15 = 1{,}35$ er ikke et rimelig antall personer.
- Frekvensen for én verdi er differansen mellom to kumulative frekvenser som følger etter hverandre.

  Den kumulative frekvensen øker med frekvensen for hver ny verdi. Derfor kan du gå baklengs. Trekk den kumulative frekvensen for verdien før fra den kumulative frekvensen for verdien du ser på. Differansen er frekvensen.

  Slik gjør du det. Sorter verdiene. Finn den kumulative frekvensen for verdien du ser på, og for verdien rett under. Trekk den minste fra den største.

  Eksempel: de kumulative frekvensene for 0, 1, 2 og 3 mål er 4, 11, 17 og 20. Frekvensen for 2 mål er

  $$17 - 11 = 6$$

  Frekvensen for 0 mål er den første kumulative frekvensen, 4, fordi det ikke finnes noen verdi under.

  Vanlig feil: å lese den kumulative frekvensen som frekvensen. At den kumulative frekvensen for 2 mål er 17, betyr ikke at 17 kamper endte med 2 mål.
- I klassedelt materiale må du anta at verdiene er jevnt fordelt i hver klasse. Skriv antakelsen.

  Når du bare kjenner klassene, vet du ikke hvor i klassen verdiene ligger. For å regne videre må du gjøre en antakelse. Den vanlige antakelsen er at verdiene er jevnt fordelt i hver klasse.

  Det er denne antakelsen som gjør klassemidtpunktet til et godt anslag for gjennomsnittet i klassen. Den brukes også når du anslår medianen inne i en klasse.

  Antakelsen kan være feil. Ligger de fleste verdiene i nedre del av en klasse, blir anslaget for høyt. Derfor skriver du antakelsen, så leseren vet hva svaret bygger på.

  Eksempel: «Jeg antar at reisetidene er jevnt fordelt innenfor hver klasse. Da kan jeg bruke klassemidtpunktene 5, 15 og 30 minutter, og gjennomsnittet blir omtrent 17 minutter.»

  Vanlig feil: å skrive svaret som om det var nøyaktig. Bruk $\approx$ eller «omtrent», og skriv antakelsen.
- Medianen i klassedelt materiale finner du i klassen der den kumulative frekvensen passerer halvparten.

  Medianen er verdien til den midterste observasjonen. Med $n$ observasjoner ligger den ved nummer $\frac{n}{2}$. I klassedelt materiale finner du først hvilken klasse den ligger i. Det er klassen der den kumulative frekvensen passerer $\frac{n}{2}$.

  Slik gjør du det. Lag en kolonne med kumulativ frekvens. Finn den første klassen der den kumulative frekvensen er $\frac{n}{2}$ eller mer. Medianen ligger i den klassen. Vil du anslå verdien nærmere, antar du jevn fordeling i klassen.

  Eksempel: reisetiden til 40 elever. Den kumulative frekvensen er 10 etter $[0, 10\rangle$ og 28 etter $[10, 20\rangle$. Medianen er elev nummer 20, og den ligger i klassen $[10, 20\rangle$. Elev nummer 20 er den 10. av de 18 i klassen. Med jevn fordeling er medianen omtrent

  $$10 + \frac{10}{18} \cdot 10 \approx 15{,}6$$

  minutter.

  Vanlig feil: å velge klassen med høyest frekvens. Den kalles typeklassen og er ikke det samme som medianklassen.

## Eksamensoppgaver
### eksamen-3: Hvor mange elever er det i klassen?
- eksamen: 2P-Y vår 2023
- dato: 2023-05-23
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v23-LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2PY_2023_v%C3%A5r_L%C3%98SNING_LK20
- regel: relativ-frekvens, kumulativ-frekvens

#### a)
Noen elever har undersøkt hvor mange søsken elevene i klassen har. Den relative frekvensen for to søsken er 0,35, og den kumulative frekvensen for to søsken er 19. Forklar hva de to tallene betyr.

##### Hint
Relativ frekvens er en andel. Kumulativ frekvens teller alle med en verdi opp til og med 2.

##### Løsning
Den relative frekvensen 0,35 betyr at 35 % av elevene har nøyaktig to søsken. Den kumulative frekvensen 19 betyr at 19 elever har to søsken eller færre.

#### b)
Alle elevene har minst ett søsken. Tre elever har bare én bror, og to har bare én søster. Hvor mange elever er det i klassen?

##### Hint
Hvor mange har nøyaktig to søsken? Bruk den relative frekvensen til å finne totalen.

##### Løsning
Ingen har null søsken, og $3 + 2 = 5$ elever har ett søsken. Da har $19 - 5 = 14$ elever nøyaktig to søsken.
$$n = \frac{14}{0{,}35} = 40$$
Det er 40 elever i klassen.

##### Svar
tall: 40

### eksamen-4: Treningstimer i et idrettslag
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 7
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING
- regel: gjennomsnitt-i-klassedelt-materiale

#### a)
Tabellen viser hvor mange timer de 50 medlemmene i et idrettslag trener per uke.

| Timer | Antall |
|---|---|
| $[0, 2)$ | 8 |
| $[2, 4)$ | 12 |
| $[4, 8)$ | 24 |
| $[8, 12)$ | 6 |

Lederen påstår at gjennomsnittet er omtrent 5 timer og medianen omtrent 4,8 timer. Vis at påstandene kan være riktige, og skriv hvilken antakelse du gjør.

##### Hint
Bruk klassemidtpunktene 1, 3, 6 og 10. Medianen er medlem nummer 25.

##### Løsning
$$\bar{x} \approx \frac{1 \cdot 8 + 3 \cdot 12 + 6 \cdot 24 + 10 \cdot 6}{50} = \frac{248}{50} \approx 4{,}96$$
De 20 første trener under 4 timer. Medlem nummer 25 er det 5. av de 24 i klassen $[4, 8)$:
$$4 + \frac{5}{24} \cdot 4 \approx 4{,}8$$
Antakelsen er at treningstimene er jevnt fordelt innenfor hver klasse.

## Øvingsoppgaver
### oving-2: Fra frekvens til relativ frekvens
- nivå: middels
- regel: relativ-frekvens, kumulativ-frekvens

#### a)
I en undersøkelse av 80 husstander hadde 12 ingen bil, 44 én bil, 20 to biler og 4 tre biler. Lag en tabell med relativ frekvens og kumulativ frekvens.

##### Hint
Del hver frekvens på 80. Summer frekvensene fortløpende.

##### Løsning
| Biler | Frekvens | Relativ frekvens | Kumulativ frekvens |
|---|---|---|---|
| 0 | 12 | 0,15 | 12 |
| 1 | 44 | 0,55 | 56 |
| 2 | 20 | 0,25 | 76 |
| 3 | 4 | 0,05 | 80 |

De relative frekvensene summerer seg til 1.

##### Svar
[relativ frekvens, 0 biler] tall: 0,15
[relativ frekvens, 1 bil] tall: 0,55
[relativ frekvens, 2 biler] tall: 0,25
[relativ frekvens, 3 biler] tall: 0,05
[kumulativ frekvens, 0 biler] tall: 12
[kumulativ frekvens, 1 bil] tall: 56
[kumulativ frekvens, 2 biler] tall: 76
[kumulativ frekvens, 3 biler] tall: 80

## Flervalg
### flervalg-1
- regel: relativ-frekvens

I en undersøkelse av 200 elever går 50 til skolen. Hva er den relative frekvensen for å gå?

- [x] $0{,}25$
  Riktig. $\frac{50}{200} = 0{,}25$, altså 25 % av elevene.
- [ ] $4$
  Du har byttet om teller og nevner. Frekvensen står i telleren: $\frac{50}{200}$. Relativ frekvens er aldri større enn 1.
- [ ] $50$
  50 er frekvensen. Den relative frekvensen er frekvensen delt på antall observasjoner: $\frac{50}{200}$.
- [ ] Omtrent $0{,}33$
  Du har delt på de 150 som ikke går. Nevneren er alltid antall observasjoner til sammen, 200.

### flervalg-2
- regel: relativ-frekvens

En tabell har fire verdier. Tre av de relative frekvensene er $0{,}2$, $0{,}35$ og $0{,}3$. Hva er den fjerde?

- [x] $0{,}15$
  Riktig. De relative frekvensene summerer seg til 1: $1 - (0{,}2 + 0{,}35 + 0{,}3) = 0{,}15$.
- [ ] $0{,}85$
  $0{,}85$ er summen av de tre du kjenner. Den fjerde er det som mangler opp til 1.
- [ ] $0{,}25$
  Du har antatt at alle fire er like store. Summen skal være 1, så den fjerde er $1 - 0{,}85$.
- [ ] $15$
  15 er prosenten. Den relative frekvensen er et tall mellom 0 og 1, altså $0{,}15$.

### flervalg-3
- regel: relativ-frekvens

En klasse har 40 elever. Den relative frekvensen for elever med tre søsken er $0{,}15$. Hvor mange elever har tre søsken?

- [x] 6
  Riktig. $0{,}15 \cdot 40 = 6$.
- [ ] $0{,}003\,75$
  Du har delt $0{,}15$ på 40. Antallet er relativ frekvens ganget med totalen: $0{,}15 \cdot 40$.
- [ ] Omtrent 266,7
  Du har delt 40 på $0{,}15$. Det gir mer enn hele klassen. Gang i stedet: $0{,}15 \cdot 40$.
- [ ] 15
  15 er prosenten, ikke antallet. 15 % av 40 elever er $0{,}15 \cdot 40 = 6$.

### flervalg-4
- regel: kumulativ-frekvens

I 20 kamper ble det scoret 0, 1, 2 og 3 mål med frekvensene 5, 8, 4 og 3. Hva er den kumulative frekvensen for 1 mål?

- [x] 13
  Riktig. Kampene med 1 mål eller færre: $5 + 8 = 13$.
- [ ] 8
  8 er bare frekvensen for 1 mål. Den kumulative frekvensen tar med verdiene under også: $5 + 8$.
- [ ] 7
  Du har telt kampene med mer enn 1 mål, $4 + 3$. Kumulativ frekvens teller «1 eller færre».
- [ ] 20
  20 er den kumulative frekvensen for 3 mål, altså alle kampene. For 1 mål tar du med 0 og 1 mål.

### flervalg-5
- regel: kumulativ-frekvens

Den kumulative frekvensen for to søsken er 19 i en klasse. Hva betyr det?

- [x] 19 elever har to søsken eller færre.
  Riktig. Kumulativ frekvens teller alle observasjoner opp til og med verdien.
- [ ] 19 elever har nøyaktig to søsken.
  Det er frekvensen. Den kumulative frekvensen tar med dem som har færre søsken også.
- [ ] 19 elever har mer enn to søsken.
  Kumulativ frekvens teller verdiene opp til og med 2, ikke over.
- [ ] 19 % av elevene har to søsken.
  Kumulativ frekvens er et antall, ikke en prosent. Den teller elevene med to søsken eller færre.

### flervalg-6
- regel: kumulativ-frekvens

De kumulative frekvensene for 0, 1, 2 og 3 mål er 4, 11, 17 og 20. Hvor mange kamper endte med nøyaktig 2 mål?

- [x] 6
  Riktig. Frekvensen er differansen mellom to kumulative frekvenser: $17 - 11 = 6$.
- [ ] 17
  17 er den kumulative frekvensen. Den teller også kampene med 0 og 1 mål. Trekk fra 11.
- [ ] 28
  Du har lagt sammen $11 + 17$. Frekvensen for 2 mål er differansen: $17 - 11$.
- [ ] 3
  Du har regnet $20 - 17$. Det er frekvensen for 3 mål. For 2 mål er det $17 - 11$.

### flervalg-7
- regel: gjennomsnitt-i-klassedelt-materiale

Hva er klassemidtpunktet til klassen $[10, 20\rangle$?

- [x] 15
  Riktig. Klassemidtpunktet er gjennomsnittet av klassegrensene: $\frac{10 + 20}{2} = 15$.
- [ ] 10
  10 er den nedre klassegrensen. Midtpunktet ligger midt mellom grensene: $\frac{10 + 20}{2}$.
- [ ] 20
  20 er den øvre klassegrensen. Midtpunktet ligger midt mellom grensene: $\frac{10 + 20}{2}$.
- [ ] 30
  Du har lagt sammen grensene, men glemt å dele på 2.

### flervalg-8
- regel: gjennomsnitt-i-klassedelt-materiale

Reisetiden til 20 elever er delt i klassene $[0, 10\rangle$, $[10, 20\rangle$ og $[20, 30\rangle$ minutter med frekvensene 4, 10 og 6. Omtrent hva er gjennomsnittet?

- [x] 16 minutter
  Riktig. $\bar{x} \approx \frac{5 \cdot 4 + 15 \cdot 10 + 25 \cdot 6}{20} = \frac{320}{20} = 16$.
- [ ] Omtrent 106,7 minutter
  Du har delt på antall klasser, 3. Del på antall elever, 20.
- [ ] 11 minutter
  Du har brukt den nedre klassegrensen. Bruk klassemidtpunktene 5, 15 og 25.
- [ ] Omtrent 6,7 minutter
  Du har tatt gjennomsnittet av frekvensene, $\frac{20}{3}$. Gang hvert klassemidtpunkt med frekvensen først.

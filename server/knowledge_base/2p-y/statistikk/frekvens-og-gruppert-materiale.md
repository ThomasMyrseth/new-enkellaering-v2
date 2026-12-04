---
tittel: Frekvens og gruppert materiale
rekkefølge: 2
---
Frekvenstabeller viser hvor ofte hver verdi forekommer. Relativ frekvens gjør antall om til andeler, og kumulativ frekvens summerer opp. Når data er gruppert i klasser, bruker du klassemidtpunkter for å anslå gjennomsnittet.

## Regler
- **Relativ frekvens**: $$\frac{\text{frekvens}}{\text{antall observasjoner}}$$
- **Kumulativ frekvens** for verdien $a$: antall observasjoner som er mindre enn eller lik $a$.
- **Gjennomsnitt i klassedelt materiale** ($m_i$ = klassemidtpunkt): $$\bar{x} \approx \frac{m_1 f_1 + m_2 f_2 + \cdots + m_k f_k}{n}$$

## Nøkkelpunkter
- Kjenner du antallet og den relative frekvensen, finner du totalen: $n = \frac{\text{frekvens}}{\text{relativ frekvens}}$.
- Frekvensen for én verdi er differansen mellom to kumulative frekvenser som følger etter hverandre.
- I klassedelt materiale må du anta at verdiene er jevnt fordelt i hver klasse. Skriv antakelsen.
- Medianen i klassedelt materiale finner du i klassen der den kumulative frekvensen passerer halvparten.

## Eksamensoppgaver
### eksamen-3: Hvor mange elever er det i klassen?
- eksamen: 2P-Y vår 2023
- dato: 2023-05-23
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v23-LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2PY_2023_v%C3%A5r_L%C3%98SNING_LK20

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

### eksamen-4: Treningstimer i et idrettslag
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 7
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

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

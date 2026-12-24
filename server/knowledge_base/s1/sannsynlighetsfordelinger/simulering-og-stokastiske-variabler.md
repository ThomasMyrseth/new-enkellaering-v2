---
tittel: Stokastiske variabler og simulering
rekkefølge: 1
---
En stokastisk variabel $X$ er et tall som bestemmes av utfallet i et tilfeldig forsøk, for eksempel antall seksere eller antall riktige svar. Med simulering lar vi datamaskinen gjenta forsøket mange ganger og bruker den relative frekvensen som et estimat for sannsynligheten.

## Regler
- **Sannsynlighetsfordeling**: $$\sum_{k} P(X = k) = 1$$

  En sannsynlighetsfordeling lister opp alle verdiene $X$ kan ha, med sannsynligheten for hver av dem. Tegnet $\sum_{k}$ betyr at du legger sammen over alle verdiene $k$. Summen må bli 1, fordi $X$ alltid får nøyaktig én av verdiene. Hendelsene $X = 0$, $X = 1$ og så videre kan ikke skje samtidig, og til sammen dekker de alle utfall.

  Eksempel: Et lodd gir 0 kr med sannsynlighet $0{,}9$, 50 kr med sannsynlighet $0{,}08$ og 500 kr med sannsynlighet $0{,}02$. La $X$ være gevinsten. Da er

  $$P(X = 0) + P(X = 50) + P(X = 500) = 0{,}9 + 0{,}08 + 0{,}02 = 1$$

  Fordelingen er gyldig.

  Bruk regelen til å kontrollere en fordeling du har regnet ut, eller til å finne én manglende sannsynlighet.

  Vanlig feil: å glemme en verdi, ofte $X = 0$. Da blir summen mindre enn 1.
- **Relativ frekvens som estimat** ($N$ gjentak): $$P(A) \approx \frac{\text{antall ganger } A \text{ inntraff}}{N}$$

  Den relative frekvensen er andelen av gjentakene der $A$ inntraff. $N$ er antall gjentak. Når du ikke kan regne ut sannsynligheten eksakt, kan du gjenta forsøket mange ganger og bruke andelen som et anslag. Det kan være ekte data eller en simulering på datamaskinen.

  Eksempel: En nettbutikk har 1000 bestillinger, og 230 av dem blir returnert. Et anslag for sannsynligheten for retur er

  $$P(\text{retur}) \approx \frac{230}{1000} = 0{,}23$$

  I en simulering gjør du det samme. Kjører du 10 000 gjentak og $A$ inntreffer 1683 ganger, er anslaget $\frac{1683}{10\,000} \approx 0{,}168$.

  Vanlig feil: å tro at anslaget er eksakt. Med få gjentak kan den relative frekvensen ligge langt fra den sanne sannsynligheten. Skriv derfor «omtrent» eller $\approx$ i svaret.
- **Store talls lov**: $$\frac{\text{antall ganger } A \text{ inntraff}}{N} \to P(A) \quad\text{når } N \to \infty$$

  Store talls lov sier at den relative frekvensen kommer nærmere og nærmere $P(A)$ når antall gjentak $N$ vokser. Hvert enkelt forsøk er tilfeldig, men den tilfeldige variasjonen jevner seg ut over mange gjentak. Det er derfor simulering virker.

  Eksempel: Kaster du en mynt 10 ganger, er det ikke uvanlig å få 7 kron. Den relative frekvensen blir da $0{,}7$. Kaster du 10 000 ganger, havner andelen kron nesten alltid mellom $0{,}49$ og $0{,}51$.

  Variasjonen blir mindre jo større $N$ er. Den blir omtrent halvert når du firedobler antall gjentak.

  Vanlig feil: å tro at loven gjelder på kort sikt. Har mynten gitt kron fem ganger på rad, er sannsynligheten for kron fortsatt $0{,}5$ i neste kast. Loven sier ikke at mynten «tar igjen» det den skylder. Den sier at enkeltutslag betyr mindre og mindre når $N$ blir stor.

## Nøkkelpunkter
- Skriv opp hvilke verdier $X$ kan ha, og kontroller at sannsynlighetene summerer til 1.

  En liste over verdiene gjør det tydelig hva $X$ teller, og hjelper deg å oppdage verdier du har glemt. Summen er en enkel kontroll av hele utregningen. Blir den ikke 1, er noe galt.

  Fremgangsmåte:

  1. Finn den minste og den største verdien $X$ kan ha.
  2. Skriv opp alle verdiene mellom.
  3. Regn ut sannsynligheten for hver.
  4. Legg sammen og kontroller at summen er 1.

  Eksempel: $X$ er antall seksere på to terningkast. $X$ kan være 0, 1 eller 2. Én sekser kan komme i første eller andre kast, så

  $$P(X = 0) = \frac{25}{36}, \qquad P(X = 1) = \frac{10}{36}, \qquad P(X = 2) = \frac{1}{36}$$

  Summen er $\frac{36}{36} = 1$.

  Vanlig feil: å regne $P(X = 1) = \frac{5}{36}$ og glemme at sekseren kan komme i begge kastene. Da blir summen $\frac{31}{36}$, og kontrollen avslører feilen.
- En simulering gir bare et estimat. Bruk mange gjentak (10 000 eller flere), og kjør gjerne programmet flere ganger for å se hvor mye svaret varierer.

  En simulering bygger på tilfeldige tall. Kjører du programmet på nytt, får du et litt annet svar. Svaret er derfor et anslag, ikke en eksakt verdi. Jo flere gjentak, desto mindre varierer svaret.

  Fremgangsmåte: bruk minst 10 000 gjentak. Kjør programmet tre eller fire ganger, og se hvor mange desimaler som er stabile. Oppgi bare de desimalene.

  Eksempel: Den eksakte sannsynligheten for sum 8 med to terninger er $\frac{5}{36} \approx 0{,}139$. Med $N = 100$ kan simuleringen like gjerne gi $0{,}10$ som $0{,}18$. Med $N = 100\,000$ ligger svaret nesten alltid mellom $0{,}136$ og $0{,}142$.

  Er sannsynligheten svært liten, trenger du enda flere gjentak. Ellers inntreffer hendelsen nesten aldri i simuleringen.

  Vanlig feil: å oppgi mange desimaler fra én kjøring, som om svaret var eksakt.
- Bruk `random.randint(1, 6)` for en terning og `random.random() < p` for en hendelse med sannsynlighet $p$.

  `random.randint(1, 6)` gir et tilfeldig heltall fra og med 1 til og med 6. Hvert tall har sannsynlighet $\frac{1}{6}$, akkurat som en terning. `random.random()` gir et tilfeldig desimaltall mellom 0 og 1. Det er mindre enn $p$ med sannsynlighet $p$. Derfor simulerer `random.random() < p` en hendelse med sannsynlighet $p$.

  Eksempel: 20 kunder kommer inn, og hver kjøper med sannsynlighet $0{,}3$. Programmet anslår sannsynligheten for at minst 8 kjøper:

  ```python
  import random

  N = 10000
  treff = 0
  for i in range(N):
      kjop = 0
      for j in range(20):
          if random.random() < 0.3:
              kjop = kjop + 1
      if kjop >= 8:
          treff = treff + 1
  print(treff / N)
  ```

  Programmet gir omtrent $0{,}23$. Binomisk fordeling gir det eksakte svaret $P(X \geq 8) \approx 0{,}228$.

  Vanlig feil: å skrive `random.randint(0, 6)`. Det gir sju mulige verdier, også 0, og da er det ikke en terning.
- Simulering er nyttig når forsøket har mange steg eller regler som er vanskelige å regne på. Sammenlign med eksakt utregning når det går.

  Noen forsøk har mange steg, eller regler som gjør det vanskelig å telle utfall. Et eksempel er et spill som varer til én spiller har 50 poeng. Da er simulering ofte den enkleste veien. Programmet trenger bare reglene, ikke en formel.

  Fremgangsmåte:

  1. Skriv en funksjon som simulerer ett forsøk etter reglene.
  2. Gjenta forsøket mange ganger, og tell hvor ofte hendelsen inntreffer.
  3. Test programmet på en enklere versjon der du kan regne ut svaret eksakt.

  Eksempel på steg 3: Sannsynligheten for minst to seksere på fem kast er eksakt

  $$1 - \left(\frac{5}{6}\right)^5 - 5 \cdot \frac{1}{6} \cdot \left(\frac{5}{6}\right)^4 \approx 0{,}196$$

  Gir simuleringen omtrent $0{,}196$, kan du stole mer på programmet når du bruker det på det vanskelige spillet.

  Vanlig feil: å stole blindt på et program med en feil. En sammenligning med eksakt utregning avslører feil som `random.randint(0, 6)` eller en løkke som går én gang for lite.

## Eksamensoppgaver
### eksamen-1: Glemt kode på en lås
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 1
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING
- regel: relativ-frekvens-som-estimat

#### a)
Mari har glemt koden til sykkellåsen. Koden har fire sifre, og hun husker at sifrene 0 og 9 ikke er med. Sifre kan gjentas. Hun prøver en tilfeldig kode. Bestem sannsynligheten for at låsen går opp på første forsøk.

##### Hint
Hvor mange mulige sifre er det på hver plass? Dette er et ordnet utvalg med tilbakelegging.

##### Løsning
Det er 8 mulige sifre på hver av de fire plassene:
$$P = \frac{1}{8^4} = \frac{1}{4096} \approx 0{,}00024$$

##### Svar
uttrykk: 1/4096

#### b)
Bruk simulering til å bestemme sannsynligheten.

##### Hint
Trekk en tilfeldig riktig kode og en tilfeldig gjettet kode mange ganger, og tell hvor ofte de er like.

##### Løsning
```python
import random

sifre = [1, 2, 3, 4, 5, 6, 7, 8]
N = 1000000
treff = 0
for i in range(N):
    kode = [random.choice(sifre) for j in range(4)]
    gjett = [random.choice(sifre) for j in range(4)]
    if kode == gjett:
        treff = treff + 1
print(treff / N)
```
Programmet gir et svar nær 0,0002, i samsvar med $\frac{1}{4096} \approx 0{,}00024$. Fordi sannsynligheten er så liten, trengs svært mange gjentak.

### eksamen-2: Terningspill mellom to spillere
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: relativ-frekvens-som-estimat

#### a)
Jonas og Ali spiller et spill med flere runder. I hver runde kaster Jonas én terning med åtte sider (1–8), og Ali kaster to vanlige terninger og bruker den som viser høyest. Jonas får poeng hvis han får høyere enn Ali, ellers får Ali poeng. Bestem sannsynligheten for at Jonas får poeng i en runde.

##### Hint
For hvert mulig kast $j$ hos Jonas: Ali sitt høyeste kast er mindre enn $j$ når begge terningene hans viser mindre enn $j$.

##### Løsning
Når Jonas får $j$, er sannsynligheten for at begge terningene til Ali viser mindre enn $j$ lik $\left(\frac{j - 1}{6}\right)^2$ for $j \leq 7$, og 1 for $j = 8$.
$$P = \frac{1}{8}\left(\frac{0 + 1 + 4 + 9 + 16 + 25}{36} + 1 + 1\right) = \frac{1}{8} \cdot \frac{127}{36} = \frac{127}{288} \approx 0{,}441$$

##### Svar
uttrykk: 127/288

#### b)
Bruk simulering til å bestemme sannsynligheten for at Jonas når 50 poeng før Ali.

##### Hint
Simuler ett spill med en `while`-løkke som går til én av dem har 50 poeng. Gjenta mange ganger.

##### Løsning
```python
import random

def runde():
    jonas = random.randint(1, 8)
    ali = max(random.randint(1, 6), random.randint(1, 6))
    return jonas > ali

N = 10000
jonas_vant = 0
for i in range(N):
    j = 0
    a = 0
    while j < 50 and a < 50:
        if runde():
            j = j + 1
        else:
            a = a + 1
    if j == 50:
        jonas_vant = jonas_vant + 1
print(jonas_vant / N)
```
Programmet gir omtrent 0,12. Selv om Jonas vinner 44 % av rundene, vinner han et langt spill bare omtrent hver åttende gang.

##### Svar
tall: 0,12 ± 0,02

## Øvingsoppgaver
### oving-1: Antall kron på to myntkast
- nivå: lett
- regel: sannsynlighetsfordeling

#### a)
$X$ er antall kron når du kaster en mynt to ganger. Finn sannsynlighetsfordelingen til $X$.

##### Hint
De fire like sannsynlige utfallene er KK, KM, MK og MM.

##### Løsning
$$P(X = 0) = \frac{1}{4}, \qquad P(X = 1) = \frac{2}{4} = \frac{1}{2}, \qquad P(X = 2) = \frac{1}{4}$$
Summen er 1, som den skal være.

##### Svar
[P(X = 0)] uttrykk: 1/4
[P(X = 1)] uttrykk: 1/2
[P(X = 2)] uttrykk: 1/4

## Flervalg
### flervalg-1
- regel: sannsynlighetsfordeling

En stokastisk variabel $X$ kan bare ha verdiene 0, 1 og 2. $P(X = 0) = 0{,}2$ og $P(X = 1) = 0{,}5$. Hva er $P(X = 2)$?

- [x] $0{,}3$
  Riktig. Sannsynlighetene summerer til 1: $1 - 0{,}2 - 0{,}5 = 0{,}3$.
- [ ] $0{,}5$
  Du har glemt $X = 0$. Alle verdiene skal med i summen: $0{,}2 + 0{,}5 + P(X = 2) = 1$.
- [ ] $0{,}8$
  Du har bare trukket fra $P(X = 0)$. Også $P(X = 1) = 0{,}5$ må trekkes fra.
- [ ] $0{,}7$
  Du har lagt sammen de to sannsynlighetene. $P(X = 2)$ er det som mangler for at summen skal bli 1.

### flervalg-2
- regel: sannsynlighetsfordeling

$X$ er antall seksere når du kaster en terning to ganger. Hva er $P(X = 1)$?

- [x] $\frac{10}{36}$
  Riktig. Sekser i første og ikke i andre gir $\frac{5}{36}$, og det motsatte gir også $\frac{5}{36}$.
- [ ] $\frac{5}{36}$
  Du har glemt at sekseren kan komme i begge kastene. Da blir summen av fordelingen $\frac{31}{36}$, ikke 1.
- [ ] $\frac{1}{6}$
  Det er sannsynligheten for sekser i ett kast. Her er det to kast, og nøyaktig ett av dem skal være sekser.
- [ ] $\frac{11}{36}$
  Det er sannsynligheten for minst én sekser. Da er også to seksere med, men $X = 1$ betyr nøyaktig én.

### flervalg-3
- regel: relativ-frekvens-som-estimat

En simulering med 10 000 gjentak gir hendelsen $A$ 2713 ganger. Hva kan du si om $P(A)$?

- [x] $P(A) \approx 0{,}27$
  Riktig. Den relative frekvensen $\frac{2713}{10\,000}$ er et anslag, ikke en eksakt verdi.
- [ ] $P(A) = 0{,}2713$ nøyaktig
  En simulering gir bare et estimat. Kjører du programmet på nytt, får du et litt annet tall.
- [ ] $P(A) = 2713$
  Det er antall ganger $A$ inntraff. Del på antall gjentak for å få den relative frekvensen.
- [ ] $P(A) \approx 3{,}7$
  Du har delt feil vei. Det er antall treff delt på antall gjentak, og en sannsynlighet er aldri over 1.

### flervalg-4
- regel: store-talls-lov

En rettferdig mynt har gitt kron fem ganger på rad. Hva er sannsynligheten for kron i neste kast?

- [x] $0{,}5$
  Riktig. Kastene er uavhengige. Mynten husker ikke hva den har gitt før.
- [ ] Mindre enn $0{,}5$, fordi mynten må ta igjen
  Store talls lov sier ikke at mynten «tar igjen». Den sier at enkeltutslag betyr mindre når antall kast blir stort.
- [ ] Mer enn $0{,}5$, fordi kron er i en god periode
  Kastene er uavhengige, så tidligere kast påvirker ikke neste kast.
- [ ] $\frac{1}{64}$
  Det er sannsynligheten for seks kron på rad før du har kastet. De fem første har allerede skjedd, så det gjelder bare ett kast.

### flervalg-5
- regel: store-talls-lov

Hva sier store talls lov?

- [x] Den relative frekvensen nærmer seg $P(A)$ når antall gjentak blir stort.
  Riktig. Med mange gjentak betyr enkeltutslag mindre og mindre.
- [ ] Etter mange kast blir antall kron og antall mynt nøyaktig like.
  Det er den relative frekvensen som nærmer seg 0,5. Forskjellen i antall kan godt bli større.
- [ ] Med 10 kast blir den relative frekvensen av kron 0,5.
  Loven gjelder når antall gjentak går mot uendelig. Med 10 kast kan den relative frekvensen ligge langt fra 0,5.
- [ ] Etter mange kron på rad øker sannsynligheten for mynt.
  Hvert kast er uavhengig, så sannsynligheten er den samme hver gang.

### flervalg-6
- regel: relativ-frekvens-som-estimat

Hvilken Python-linje simulerer ett kast med en vanlig terning?

- [x] `random.randint(1, 6)`
  Riktig. `randint(a, b)` gir et tilfeldig heltall fra og med `a` til og med `b`.
- [ ] `random.randint(0, 6)`
  Det gir sju mulige verdier, også 0. Da er det ikke en terning, og estimatet blir feil.
- [ ] `random.randint(1, 7)`
  `randint` tar med begge endepunktene, så du får også 7.
- [ ] `random.random() < 1/6`
  Det simulerer om en hendelse med sannsynlighet $\frac{1}{6}$ inntreffer, for eksempel sekser. Det gir ikke antall øyne.

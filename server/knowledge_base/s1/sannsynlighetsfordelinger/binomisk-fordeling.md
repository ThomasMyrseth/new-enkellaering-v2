---
tittel: Binomisk fordeling
rekkefølge: 2
---
Den binomiske fordelingen gir sannsynligheten for $k$ suksesser i $n$ like og uavhengige forsøk, når sannsynligheten for suksess er $p$ hver gang.

## Regler
- **Vilkår**: $$n \text{ uavhengige forsøk, to utfall, fast } p$$
- **Binomisk sannsynlighet**: $$P(X = k) = \binom{n}{k} \cdot p^k \cdot (1 - p)^{n - k}$$
- **Minst $k$**: $$P(X \geq k) = 1 - P(X \leq k - 1)$$
- **Minst én**: $$P(X \geq 1) = 1 - (1 - p)^n$$

## Nøkkelpunkter
- Begrunn modellen: uavhengige forsøk, bare suksess eller ikke, og samme $p$ hver gang.
- Trekking uten tilbakelegging fra en stor populasjon er nesten binomisk. Fra en liten populasjon må du bruke [hypergeometrisk fordeling](kb:s1/sannsynlighetsfordelinger/hypergeometrisk-fordeling).
- På del 2: bruk sannsynlighetskalkulatoren i GeoGebra og skriv hvilke verdier du la inn for $n$, $p$ og intervallet.
- «Hvor mange forsøk trengs» løses ved å prøve ulike $n$ eller ved å løse $1 - (1 - p)^n \geq q$ med logaritmer.
- Se figuren [Binomisk fordeling](kb:s1/sannsynlighetsfordelinger/figur/binomisk-fordeling) for hvordan fordelingen endrer form med $n$ og $p$.

## Eksamensoppgaver
### eksamen-3: Straffekast i basketball
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 5
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 11
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
En basketballspiller treffer på 70 % av straffekastene sine. Hun tar tre kast, og vi antar at kastene er uavhengige. Bestem sannsynligheten for at hun treffer på begge de to første kastene.

##### Hint
Bruk produktsetningen.

##### Løsning
$$P = 0{,}7 \cdot 0{,}7 = 0{,}49$$

#### b)
Bestem sannsynligheten for at hun treffer på nøyaktig to av de tre kastene.

##### Hint
Det er tre mulige plasser for bommen.

##### Løsning
$$P(X = 2) = 3 \cdot 0{,}7^2 \cdot 0{,}3 = 0{,}441$$

#### c)
Bestem sannsynligheten for at hun treffer på høyst ett av de tre kastene.

##### Hint
Høyst ett betyr null eller ett treff.

##### Løsning
$$P(X \leq 1) = 0{,}3^3 + 3 \cdot 0{,}7 \cdot 0{,}3^2 = 0{,}027 + 0{,}189 = 0{,}216$$

### eksamen-4: Hvor mange møter opp?
- eksamen: S1 vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V23_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S1_2023_V%C3%A5r_LK20_L%C3%98SNING

#### a)
En arrangør vet at omtrent 60 % av dem som får en invitasjon, møter opp. Det sendes ut 500 invitasjoner. Bestem sannsynligheten for at minst 290 møter opp.

##### Hint
$X$ er binomisk fordelt med $n = 500$ og $p = 0{,}6$. Bruk sannsynlighetskalkulatoren.

##### Løsning
$$P(X \geq 290) \approx 0{,}831$$

#### b)
Hvor mange invitasjoner må minst sendes ut for at sannsynligheten for at minst 290 møter opp, skal være over 95 %?

##### Hint
Øk $n$ til $P(X \geq 290)$ passerer 0,95.

##### Løsning
Med $n = 513$ er $P(X \geq 290) \approx 0{,}9500$, som ikke er over 95 %. Med $n = 514$ er $P(X \geq 290) \approx 0{,}955$. Arrangøren må sende ut minst 514 invitasjoner.

### eksamen-5: Gevinst i en pakke
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 4a
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
I én av 500 pakker med frokostblanding ligger et gavekort. Emma kjøper én pakke hver dag. Hvor mange dager tar det før sannsynligheten for at hun har vunnet minst ett gavekort, er minst 25 %? Begrunn valget av sannsynlighetsmodell.

##### Hint
Antall gevinster etter $n$ dager er binomisk fordelt. Løs $1 - 0{,}998^n \geq 0{,}25$.

##### Løsning
Hver pakke er et uavhengig forsøk med samme sannsynlighet $p = \frac{1}{500} = 0{,}002$, og det er bare to utfall. Da er antall gevinster binomisk fordelt.
$$1 - 0{,}998^n \geq 0{,}25 \quad\Rightarrow\quad n \geq \frac{\ln 0{,}75}{\ln 0{,}998} \approx 143{,}7$$
Etter 144 dager er sannsynligheten over 25 %.

## Øvingsoppgaver
### oving-2: Feil i en produksjon
- nivå: middels

#### a)
10 % av produktene fra en maskin har feil. Vi tester 10 tilfeldige produkter. Bestem sannsynligheten for nøyaktig 2 med feil, og for høyst 1 med feil.

##### Hint
Binomisk med $n = 10$ og $p = 0{,}1$.

##### Løsning
$$P(X = 2) = \binom{10}{2} \cdot 0{,}1^2 \cdot 0{,}9^8 \approx 0{,}194$$
$$P(X \leq 1) = 0{,}9^{10} + 10 \cdot 0{,}1 \cdot 0{,}9^9 \approx 0{,}736$$

### oving-3: Hvor mange må testes?
- nivå: vanskelig

#### a)
5 % av en vare har feil. Hvor mange varer må vi minst teste for at sannsynligheten for å finne minst én med feil skal være minst 90 %?

##### Hint
Løs $1 - 0{,}95^n \geq 0{,}9$ med logaritmer. Husk at $\ln 0{,}95 < 0$ snur ulikheten.

##### Løsning
$$0{,}95^n \leq 0{,}1 \quad\Rightarrow\quad n \geq \frac{\ln 0{,}1}{\ln 0{,}95} \approx 44{,}9$$
Vi må teste minst 45 varer.

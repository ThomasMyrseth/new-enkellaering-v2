---
tittel: Strekning, samlet endring og gjennomsnitt
rekkefølge: 2
---
Når vi kjenner farten eller vekstfarten, gir integralet den samlede endringen. Delt på lengden av intervallet gir det gjennomsnittsverdien.

## Regler
- **Strekning fra fart**: $$s = \int_a^b v(t)\,dt$$
- **Akselerasjon**: $$a(t) = v'(t)$$
- **Gjennomsnittsverdi** av $f$ på $[a, b]$: $$\bar{f} = \frac{1}{b - a}\int_a^b f(x)\,dx$$

## Nøkkelpunkter
- Akselerasjon null betyr at farten har et toppunkt eller bunnpunkt. Tolk hva det betyr i situasjonen.
- Gjennomsnittsfart er tilbakelagt strekning delt på tiden, ikke gjennomsnittet av start- og sluttfarten.
- «De første 200 meterne»: finn først tiden $T$ der $\int_0^T v(t)\,dt = 200$.
- Bruk CAS på del 2, men skriv opp integralet du regner ut.

## Eksamensoppgaver
### eksamen-3: En hare på flukt
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING

#### a)
Farten til en hare som løper fra en rev, er
$$v(t) = 7{,}5 - 15e^{-4t} + 7{,}5e^{-0{,}1t}$$
der $v$ er målt i meter per sekund og $t$ i sekunder etter at haren starter. Når er akselerasjonen null, og hva forteller det?

##### Hint
Løs $v'(t) = 0$ med CAS, og se på $v$ der.

##### Løsning
$$v'(t) = 60e^{-4t} - 0{,}75e^{-0{,}1t} = 0 \quad\Rightarrow\quad t \approx 1{,}12$$
$$v(1{,}12) \approx 14{,}0$$
Etter omtrent 1,1 sekunder slutter haren å øke farten. Da har den sin største fart, omtrent 14 m/s. Deretter avtar farten.

#### b)
Hvor langt løper haren de første 7 sekundene?

##### Hint
Strekningen er integralet av farten.

##### Løsning
$$s = \int_0^7 v(t)\,dt \approx 86{,}5$$
Haren løper omtrent 87 meter.

#### c)
Bestem gjennomsnittsfarten til haren de første 200 meterne.

##### Hint
Finn $T$ slik at $\int_0^T v(t)\,dt = 200$.

##### Løsning
$$\int_0^T v(t)\,dt = 200 \quad\Rightarrow\quad T \approx 18{,}7$$
$$\bar{v} = \frac{200}{18{,}7} \approx 10{,}7$$
Gjennomsnittsfarten er omtrent 10,7 m/s.

## Øvingsoppgaver
### oving-3: Gjennomsnittsverdi av sinus
- nivå: middels

#### a)
Finn gjennomsnittsverdien av $f(x) = \sin x$ på $[0, \pi]$.

##### Hint
$\bar{f} = \frac{1}{\pi}\int_0^{\pi} \sin x\,dx$.

##### Løsning
$$\bar{f} = \frac{1}{\pi}\Big[-\cos x\Big]_0^{\pi} = \frac{1}{\pi}(1 + 1) = \frac{2}{\pi} \approx 0{,}64$$

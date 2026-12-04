---
tittel: Modeller fra data
rekkefølge: 3
---
På del 2 lager eleven modeller fra tabeller med regresjon i CAS eller regneark. Det viktige er å velge riktig modelltype, begrunne valget og vurdere hvor lenge modellen gjelder.

## Regler
- **Eksponentiell regresjon** (fast prosentvis vekst): $$f(t) = a \cdot b^t$$
- **Logistisk regresjon** (vekst som flater ut): $$f(t) = \frac{B}{1 + a\,e^{-kt}}$$
- **Modell gjennom to punkter** $(0, y_0)$ og $(t_1, y_1)$: $$b = \left(\frac{y_1}{y_0}\right)^{\frac{1}{t_1}}$$
- **Gjennomsnittsverdi** av $f$ på $[a, b]$: $$\bar f = \frac{1}{b - a}\int_a^b f(t)\,dt$$

## Nøkkelpunkter
- Velg $t$ slik oppgaven sier, for eksempel $t = 0$ i 2016. Feil nullpunkt gir feil $a$.
- Begrunn modellvalget: fast prosentvis vekst gir eksponentiell modell. Vekst som flater ut mot et tak gir logistisk modell.
- Gyldighetsområde: modellen gjelder i og like utenfor perioden vi har data for. Lange framskrivinger må diskuteres.
- En sum $\sum f(i)$ og et integral $\int f(t)\,dt$ over samme periode gir ikke samme svar. Summen bruker bare heltallsverdiene, integralet tar med alt imellom.

## Eksamensoppgaver
### eksamen-1: Eksponentiell modell, sum og integral
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING

#### a)
Tabellen viser hvor mange tonn plast en kommune samlet inn per år.

| År | 2016 | 2019 | 2022 | 2025 |
|---|---|---|---|---|
| Tonn per år | 120,0 | 142,9 | 170,2 | 202,7 |

Bruk en modell $N(t) = A_0 \cdot k^t$, der $t$ er antall år etter 2016. Bestem $A_0$ og $k$, og gi en praktisk tolkning av begge.

##### Hint
Legg inn $t = 0, 3, 6, 9$ og bruk eksponentiell regresjon.

##### Løsning
Regresjon gir $A_0 \approx 120$ og $k \approx 1{,}06$, så $N(t) = 120 \cdot 1{,}06^t$.

$A_0 = 120$: kommunen samlet inn omtrent 120 tonn plast i 2016. $k = 1{,}06$: mengden økte med omtrent 6 % per år.

#### b)
Regn ut $$S = \sum_{x=0}^{4} N(x) \qquad\text{og}\qquad I = \int_0^5 N(t)\,dt$$ Forklar hvorfor de to uttrykkene gir ulike svar.

##### Hint
Bruk CAS. Tenk på hvilke verdier av $N$ som er med i summen, og hvilke som er med i integralet.

##### Løsning
$$S = N(0) + N(1) + \dots + N(4) \approx 676{,}5 \qquad I \approx 696{,}5$$
Summen legger sammen fem verdier, én for hvert helt år fra 2016 til 2020. Integralet tar med alle verdiene mellom $t = 0$ og $t = 5$. Siden $N$ vokser, er verdiene inne i hvert år større enn verdien i starten av året, så $I > S$.

#### c)
Bruk integrasjon til å bestemme gjennomsnittlig innsamlet mengde per år i perioden fra og med 2016 til og med 2025.

##### Hint
Perioden er 10 år, altså fra $t = 0$ til $t = 10$. Del integralet på lengden av intervallet.

##### Løsning
$$\frac{1}{10}\int_0^{10} 120 \cdot 1{,}06^t\,dt \approx 162{,}9$$
I gjennomsnitt samlet kommunen inn omtrent 163 tonn plast per år.

## Øvingsoppgaver
### oving-4: Eksponentiell modell gjennom to punkter
- nivå: middels

#### a)
En by hadde 2400 elbiler i 2020 og 3100 elbiler i 2025. Lag en eksponentiell modell $N(t) = a \cdot b^t$, der $t$ er antall år etter 2020. Hva sier modellen om antallet i 2032, og hvor mye stoler du på svaret?

##### Hint
$a = 2400$. Bruk $N(5) = 3100$ til å finne $b$.

##### Løsning
$$2400 \cdot b^5 = 3100 \quad\Rightarrow\quad b = \left(\frac{3100}{2400}\right)^{\frac{1}{5}} \approx 1{,}0525$$
$$N(t) = 2400 \cdot 1{,}0525^t \qquad N(12) \approx 4436$$
Modellen gir omtrent 4400 elbiler i 2032, en vekst på omtrent 5,3 % per år. Svaret bygger på bare to datapunkter og en framskriving på 7 år. Politikk og priser kan endre veksten, så svaret er usikkert.

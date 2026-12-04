---
tittel: Valg av modell
rekkefølge: 1
---
Formen på dataene og kunnskap om situasjonen bestemmer hvilken funksjonstype som passer. Periodiske data gir sinusmodell, vekst som flater ut gir logistisk modell, og fast prosentvis endring gir eksponentiell modell.

## Regler
- **Sinusmodell** (periodisk variasjon): $$f(t) = A\sin(ct + \varphi) + d$$
- **Logistisk modell** (vekst mot en øvre grense $C$): $$f(t) = \frac{C}{1 + a\,e^{-kt}}$$
- **Eksponentiell modell** (fast prosentvis endring): $$f(t) = a \cdot e^{kt}$$
- **Polynommodell** (ett eller flere vendepunkter uten periode): $$f(t) = a_n t^n + \dots + a_1 t + a_0$$

## Nøkkelpunkter
- Begrunn valget med situasjonen, ikke bare med at regresjonen passer godt.
- Sinusregresjon trenger data fra minst én hel periode.
- Kommenter gyldighetsområdet: hvor langt fram eller tilbake i tid kan modellen brukes?
- Svar på praktiske spørsmål med enheter og tidspunkter i klokkeslett eller datoer.

## Eksamensoppgaver
### eksamen-1: Datatrafikk gjennom et døgn
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Datatrafikken hos en internettleverandør et døgn er modellert ved
$$D(t) = 50\,000 + 30\,000\sin(0{,}26t - 2{,}6)$$
gigabit per time, $t$ timer etter midnatt. Når var datatrafikken over 70 000 gigabit per time?

##### Hint
Løs $D(t) = 70\,000$ med CAS for $t \in [0, 24]$, og se på grafen.

##### Løsning
$$D(t) = 70\,000 \quad\Rightarrow\quad t \approx 12{,}8 \;\text{eller}\; t \approx 19{,}3$$
Grafen ligger over $70\,000$ mellom disse verdiene, altså omtrent fra kl. 12.48 til kl. 19.17.

#### b)
Når økte datatrafikken raskest, og hvor rask var økningen da?

##### Hint
$D'(t) = 30\,000 \cdot 0{,}26\cos(0{,}26t - 2{,}6)$ er størst når cosinus er 1.

##### Løsning
$$0{,}26t - 2{,}6 = 0 \quad\Rightarrow\quad t = 10 \qquad D'(10) = 30\,000 \cdot 0{,}26 = 7800$$
Klokka 10 økte trafikken raskest, med 7800 gigabit per time per time.

#### c)
Hvor stor del av den totale datamengden dette døgnet ble overført mellom kl. 8 og kl. 16?

##### Hint
Datamengden er integralet av trafikken. Del integralet fra 8 til 16 på integralet fra 0 til 24.

##### Løsning
$$\frac{\int_8^{16} D(t)\,dt}{\int_0^{24} D(t)\,dt} \approx 0{,}415$$
Omtrent 41,5 % av datamengden ble overført i arbeidstiden.

## Øvingsoppgaver
### oving-1: Hvilken modell passer?
- nivå: lett

#### a)
Foreslå en funksjonstype for hver situasjon, og begrunn kort:

1. Vannstanden i en havn gjennom to døgn.
2. Antall brukere av en ny app som etter hvert nesten alle i målgruppen har.
3. Verdien av et fond som vokser med 6 % per år.

##### Hint
Se etter periode, en øvre grense eller fast prosentvis vekst.

##### Løsning
1. Sinusmodell, fordi tidevannet gjentar seg periodisk.
2. Logistisk modell, fordi veksten flater ut mot antallet i målgruppen.
3. Eksponentiell modell, fordi endringen er en fast prosent per år.

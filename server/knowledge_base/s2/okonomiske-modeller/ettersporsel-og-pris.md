---
tittel: Etterspørsel og pris
rekkefølge: 3
---
Etterspørselen sier hvor mange enheter kundene vil kjøpe til en gitt pris. Høyere pris gir som regel lavere etterspørsel, så inntekten har et toppunkt.

## Regler
- **Inntekt som funksjon av prisen** (etterspørsel $E(p)$): $$I(p) = p \cdot E(p)$$
- **Pris som gir størst inntekt**: $$I'(p) = 0$$
- **Fra etterspørsel til pris** (løs $x = E(p)$ for $p$): $$I(x) = p(x) \cdot x$$

## Nøkkelpunkter
- Pass på hvilken variabel oppgaven bruker: $I(p)$ er inntekt som funksjon av pris, $I(x)$ som funksjon av antall.
- Når både kostnad og etterspørsel er gitt, skriv prisen som funksjon av $x$ først. Da kan $O(x) = I(x) - K(x)$ maksimeres.
- Sjekk at prisen ligger innenfor definisjonsmengden til modellen.
- Regresjon på en tabell med pris og etterspørsel gir ofte en eksponentiell modell.

## Eksamensoppgaver
### eksamen-4: Pris som gir høyest inntekt
- eksamen: S2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 3a
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V26_LK20.pdf
- side: 24
- løsningsforslag: https://matematikk.net/side/S2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Den ukentlige etterspørselen etter en vare er $$E(p) = 1200 - p^2, \qquad p \in [5, 30]$$ der $p$ er prisen i kroner per enhet. Bestem et uttrykk for inntekten $I(p)$. Hvilken pris gir høyest inntekt?

##### Hint
$I(p) = p \cdot E(p)$. Deriver og sett lik null.

##### Løsning
$$I(p) = p\left(1200 - p^2\right) = 1200p - p^3$$
$$I'(p) = 1200 - 3p^2 = 0 \quad\Rightarrow\quad p = 20$$
$I'(p) > 0$ for $p < 20$ og $I'(p) < 0$ for $p > 20$. Prisen 20 kroner gir høyest inntekt: $I(20) = 16\,000$ kroner per uke, med 800 solgte enheter.

## Øvingsoppgaver
### oving-2: Eksponentiell etterspørsel
- nivå: middels

#### a)
Etterspørselen etter en vare er $E(p) = 500e^{-0{,}02p}$ enheter når prisen er $p$ kroner. Hvilken pris gir størst inntekt, og hvor stor blir inntekten?

##### Hint
$I(p) = 500p\,e^{-0{,}02p}$. Bruk produktregelen og faktoriser.

##### Løsning
$$I'(p) = 500e^{-0{,}02p} + 500p \cdot \left(-0{,}02\right)e^{-0{,}02p} = 500e^{-0{,}02p}\left(1 - 0{,}02p\right)$$
$I'(p) = 0$ når $p = 50$, og $I'$ skifter fra positiv til negativ der.
$$I(50) = 25\,000\,e^{-1} \approx 9197$$
Prisen 50 kroner gir størst inntekt, omtrent 9197 kroner.

### oving-3: Fra etterspørsel til største overskudd
- nivå: vanskelig

#### a)
Etterspørselen er $x = 1000 - 20p$, der $p$ er prisen i kroner. Kostnaden er $K(x) = 0{,}05x^2 + 10x + 2000$. Hvilken pris gir størst overskudd, og hvor stort blir overskuddet?

##### Hint
Løs etterspørselen for $p$, så du får $p(x)$. Sett opp $O(x) = p(x) \cdot x - K(x)$.

##### Løsning
$$x = 1000 - 20p \quad\Rightarrow\quad p(x) = 50 - 0{,}05x$$
$$O(x) = \left(50 - 0{,}05x\right)x - \left(0{,}05x^2 + 10x + 2000\right) = -0{,}1x^2 + 40x - 2000$$
$$O'(x) = -0{,}2x + 40 = 0 \quad\Rightarrow\quad x = 200$$
$$p(200) = 40 \qquad O(200) = -4000 + 8000 - 2000 = 2000$$
Prisen 40 kroner gir størst overskudd, 2000 kroner.

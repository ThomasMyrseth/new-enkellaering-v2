---
tittel: Eksponentiell vekst
rekkefølge: 1
---
Ved eksponentiell vekst øker størrelsen med den samme prosenten hver tidsenhet. Modellen kan skrives med vekstfaktor $b$ eller med tallet $e$, og vekstfarten er proporsjonal med størrelsen selv.

## Regler
- **Eksponentiell modell** (startverdi $a$, vekstfaktor $b$): $$f(t) = a \cdot b^t$$
- **Med tallet $e$** ($k = \ln b$): $$f(t) = a \cdot e^{kt}$$
- **Vekstfart**: $$f'(t) = k \cdot f(t)$$
- **Doblingstid**: $$T_2 = \frac{\ln 2}{\ln b}$$

## Nøkkelpunkter
- Vekstfaktoren $b = 1{,}06$ betyr 6 % vekst per tidsenhet. $b < 1$ gir eksponentiell nedgang.
- Doblingstiden er den samme uansett hvor vi starter.
- Eksponentiell vekst kan ikke fortsette for alltid i virkeligheten. Diskuter alltid gyldighetsområdet.
- Integralet $\int_a^b f(t)\,dt$ av en rate (for eksempel tonn per år) gir samlet mengde i perioden.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Doblingstid for bakterier
- nivå: lett

#### a)
Antallet bakterier i en kultur er $N(t) = 500 \cdot 1{,}2^t$, der $t$ er antall timer. Hvor mange prosent vokser kulturen med per time, og hva er doblingstiden?

##### Hint
Vekstfaktoren er $1{,}2$. Løs $1{,}2^t = 2$ med logaritmer.

##### Løsning
Vekstfaktoren $1{,}2$ betyr at kulturen vokser med 20 % per time.
$$1{,}2^t = 2 \quad\Rightarrow\quad t = \frac{\ln 2}{\ln 1{,}2} \approx 3{,}8$$
Doblingstiden er omtrent 3,8 timer.

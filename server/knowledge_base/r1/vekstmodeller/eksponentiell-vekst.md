---
tittel: Eksponentiell vekst
rekkefølge: 1
---
Ved eksponentiell vekst endrer en størrelse seg med en fast prosent per tidsenhet. Med grunntall $e$ blir vekstfarten proporsjonal med størrelsen selv.

## Regler
- **Eksponentiell modell** (vekstfaktor $b = 1 + \frac{p}{100}$): $$f(x) = a \cdot b^{x}$$
- **Med grunntall e** ($k = \ln b$): $$f(x) = a \cdot e^{kx}$$
- **Vekstfart**: $$f'(x) = k \cdot f(x)$$
- **Doblingstid** ($k > 0$) **og halveringstid** ($k < 0$): $$T_{\text{dobling}} = \frac{\ln 2}{k} \qquad T_{\text{halv}} = \frac{\ln 2}{-k}$$

## Nøkkelpunkter
- $a$ er startverdien, og $b$ er vekstfaktoren. $b > 1$ gir vekst, og $0 < b < 1$ gir nedgang.
- Gjør om mellom formene med $k = \ln b$ og $b = e^k$.
- $f'(x) = k f(x)$ betyr at jo større størrelsen er, desto raskere vokser den. Det er kjennetegnet på eksponentiell vekst.
- Eksponentiell vekst kan ikke vare evig. Når ressursene blir begrensende, passer ofte en logistisk modell bedre.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Befolkningsvekst
- nivå: lett

#### a)
En by har 2000 innbyggere, og folketallet øker med 3 % per år. Lag en modell $f(x)$ for folketallet etter $x$ år, og finn når folketallet passerer 3000.

##### Hint
Vekstfaktoren er $1{,}03$. Løs $f(x) = 3000$ med logaritmer.

##### Løsning
$$f(x) = 2000 \cdot 1{,}03^{x}$$
$$1{,}03^{x} = 1{,}5 \quad\Rightarrow\quad x = \frac{\ln 1{,}5}{\ln 1{,}03} \approx 13{,}7$$
Folketallet passerer 3000 etter omtrent 13,7 år, altså i løpet av det 14. året.

### oving-2: Radioaktivt henfall
- nivå: middels

#### a)
Et radioaktivt stoff har halveringstid 5 døgn. Ved $t = 0$ er det 80 mg av stoffet. Lag en modell $m(t) = 80e^{kt}$, og finn hvor mye som er igjen etter 12 døgn.

##### Hint
Bruk at $m(5) = 40$ for å finne $k$.

##### Løsning
$$80e^{5k} = 40 \quad\Rightarrow\quad k = \frac{\ln \frac{1}{2}}{5} = -\frac{\ln 2}{5} \approx -0{,}139$$
$$m(12) = 80e^{-\frac{12\ln 2}{5}} \approx 15{,}2$$
Etter 12 døgn er det omtrent 15,2 mg igjen.

#### b)
Hvor raskt minker mengden etter 12 døgn?

##### Hint
Bruk $m'(t) = k \cdot m(t)$.

##### Løsning
$$m'(12) = k \cdot m(12) \approx -0{,}139 \cdot 15{,}2 \approx -2{,}1$$
Mengden minker med omtrent 2,1 mg per døgn etter 12 døgn.

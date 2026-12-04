---
tittel: Inntekt, kostnad, overskudd og enhetskostnad
rekkefølge: 1
---
En bedrift som produserer og selger $x$ enheter, har inntekt $I(x)$ og kostnad $K(x)$. Overskuddet er differansen, og enhetskostnaden er kostnaden per enhet.

## Regler
- **Inntekt** (pris $p$ per enhet): $$I(x) = p \cdot x$$
- **Overskudd**: $$O(x) = I(x) - K(x)$$
- **Enhetskostnad**: $$E(x) = \frac{K(x)}{x}$$
- **Lavest enhetskostnad** (der $E'(x) = 0$): $$E(x) = K'(x)$$

## Nøkkelpunkter
- Sjekk enhetene. Står $K(x)$ i 1000 kr, må prisen også regnes i 1000 kr.
- Antall enheter er hele tall. Når CAS gir $x \approx 31{,}2$, sammenlign $O(31)$ og $O(32)$ før du svarer.
- Faste kostnader er konstantleddet i $K(x)$, altså $K(0)$.
- Lavest enhetskostnad ligger der den momentane vekstfarten $K'(x)$ er lik gjennomsnittskostnaden $E(x)$.

## Eksamensoppgaver
### eksamen-1: Båtbyggeriet
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Et båtbyggeri har kostnaden $K(x) = 150x \cdot 1{,}02^x + 300$ (i 1000 kr) ved å produsere $x$ båter per måned. Alle båtene selges for 450 000 kr per stykk. Hvilken produksjonsmengde gir størst overskudd?

##### Hint
Med beløp i 1000 kr er $O(x) = 450x - K(x)$. Finn toppunktet med CAS, og sjekk hele tall.

##### Løsning
$$O(x) = 450x - 150x \cdot 1{,}02^x - 300$$
CAS gir $O'(x) = 0$ for $x \approx 31{,}2$. $O(31) \approx 5058{,}7$ og $O(32) \approx 5054{,}2$, så 31 båter per måned gir størst overskudd, omtrent 5,06 millioner kroner.

#### b)
Hvilken produksjonsmengde gir lavest enhetskostnad?

##### Hint
$E(x) = \frac{K(x)}{x}$. Finn bunnpunktet, og sjekk hele tall.

##### Løsning
$$E(x) = 150 \cdot 1{,}02^x + \frac{300}{x}$$
CAS gir $E'(x) = 0$ for $x \approx 9{,}2$. $E(9) \approx 212{,}60$ og $E(10) \approx 212{,}85$, så 9 båter per måned gir lavest enhetskostnad, omtrent 212 600 kr per båt.

#### c)
En kunde bestiller 60 båter en måned og betaler mer enn 450 000 kr per båt. Avtalen gir båtbyggeriet et overskudd på 12 millioner kroner. Hvilken pris per båt ble avtalt?

##### Hint
Sett $60p - K(60) = 12\,000$ (i 1000 kr), og løs for $p$.

##### Løsning
$K(60) \approx 29\,829{,}3$.
$$p = \frac{12\,000 + 29\,829{,}3}{60} \approx 697{,}2$$
Prisen var omtrent 697 000 kr per båt.

## Øvingsoppgaver
### oving-1: Største overskudd
- nivå: lett

#### a)
Overskuddet ved salg av $x$ enheter er $O(x) = -0{,}5x^2 + 40x - 300$. Finn hvilket salg som gir størst overskudd, og hvor stort det blir.

##### Hint
Løs $O'(x) = 0$.

##### Løsning
$$O'(x) = -x + 40 = 0 \quad\Rightarrow\quad x = 40, \qquad O(40) = -800 + 1600 - 300 = 500$$

### oving-2: Lavest enhetskostnad
- nivå: middels

#### a)
Kostnaden er $K(x) = 0{,}5x^2 + 20x + 800$. Finn produksjonsmengden som gir lavest enhetskostnad, og vis at $E(x) = K'(x)$ der.

##### Hint
$E(x) = 0{,}5x + 20 + \frac{800}{x}$.

##### Løsning
$$E'(x) = 0{,}5 - \frac{800}{x^2} = 0 \quad\Rightarrow\quad x^2 = 1600 \quad\Rightarrow\quad x = 40$$
$$E(40) = 20 + 20 + 20 = 60, \qquad K'(x) = x + 20, \qquad K'(40) = 60$$
Lavest enhetskostnad er 60 ved 40 enheter, og der er $E(40) = K'(40)$.

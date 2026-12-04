---
tittel: Kostnad, grensekostnad og enhetskostnad
rekkefølge: 1
---
Kostnadsfunksjonen $K(x)$ gir kostnaden ved å produsere $x$ enheter. Grensekostnaden $K'(x)$ er omtrent hva én enhet til koster, og enhetskostnaden er gjennomsnittskostnaden per enhet.

## Regler
- **Grensekostnad**: $$K'(x) \approx K(x + 1) - K(x)$$
- **Enhetskostnad**: $$E(x) = \frac{K(x)}{x}$$
- **Laveste enhetskostnad** (i $x_0$): $$E'(x_0) = 0 \quad\Leftrightarrow\quad K'(x_0) = E(x_0)$$
- **Grafisk**: enhetskostnaden i $x$ er stigningstallet til linjen fra origo til punktet $\left(x, K(x)\right)$. Den laveste enhetskostnaden er der denne linjen tangerer grafen til $K$: $$E(x_0) = \frac{K(x_0)}{x_0} = K'(x_0)$$

## Nøkkelpunkter
- Grensekostnaden er stigningstallet til tangenten. Enhetskostnaden er stigningstallet til linjen gjennom origo.
- Bevis for $K'(x_0) = E(x_0)$: brøkregelen gir $E'(x) = \frac{x\,K'(x) - K(x)}{x^2}$. Den er null når $K'(x) = \frac{K(x)}{x}$.
- Tolk med enheter: «Ved produksjon av 200 enheter koster én enhet til omtrent 4,45 kroner.»
- Oppgi definisjonsmengden når modellen har en, og sjekk at svaret ligger i den.

## Eksamensoppgaver
### eksamen-1: Grensekostnad lik enhetskostnad
- eksamen: S2 høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 5
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S2_2024_h%C3%B8st_L%C3%98SNING

#### a)
Kostnaden i kroner ved å produsere $x$ enheter av en vare per uke er $$K(x) = 0{,}25x^2 + 10x + 2500$$ For hvilken $x$ er grensekostnaden lik enhetskostnaden? Gi en praktisk tolkning av svaret.

##### Hint
Finn $K'(x)$ og $E(x) = \frac{K(x)}{x}$, og sett dem like.

##### Løsning
$$K'(x) = 0{,}5x + 10 \qquad E(x) = 0{,}25x + 10 + \frac{2500}{x}$$
$$0{,}5x + 10 = 0{,}25x + 10 + \frac{2500}{x} \quad\Rightarrow\quad 0{,}25x^2 = 2500 \quad\Rightarrow\quad x = 100$$
Ved 100 enheter per uke er enhetskostnaden lavest. Da er $E(100) = 25 + 10 + 25 = 60$ kroner per enhet.

#### b)
Bedriften selger varen for 150 kroner per enhet. Hvor mange enheter må den produsere og selge for at overskuddet skal bli størst mulig?

##### Hint
Overskuddet er størst når grenseinntekten er lik grensekostnaden. Her er grenseinntekten 150.

##### Løsning
$$O'(x) = 150 - (0{,}5x + 10) = 0 \quad\Rightarrow\quad x = 280$$
$O'(x) > 0$ for $x < 280$ og $O'(x) < 0$ for $x > 280$. Overskuddet er størst ved 280 enheter per uke.

### eksamen-2: Eksponentiell kostnadsfunksjon
- eksamen: S2 høst 2025
- dato: 2025-11-17
- del: 2
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2025_h%C3%B8st_L%C3%98SNING

#### a)
Kostnaden i kroner ved å produsere $x$ enheter per dag er $$K(x) = 500 \cdot e^{\frac{x}{250}}, \qquad x \in [0, 500]$$ Bestem $K'(200)$, og gi en praktisk tolkning.

##### Hint
Bruk $\left(e^{kx}\right)' = k\,e^{kx}$ med $k = \frac{1}{250}$, eller CAS.

##### Løsning
$$K'(x) = 2\,e^{\frac{x}{250}} \qquad K'(200) = 2\,e^{0{,}8} \approx 4{,}45$$
Når bedriften produserer 200 enheter per dag, koster én enhet til omtrent 4,45 kroner.

#### b)
Bestem produksjonsmengden som gir lavest enhetskostnad, og finn denne enhetskostnaden.

##### Hint
Løs $E'(x) = 0$ med $E(x) = \frac{K(x)}{x}$, eller løs $K'(x) = E(x)$.

##### Løsning
$$K'(x) = E(x) \quad\Rightarrow\quad 2\,e^{\frac{x}{250}} = \frac{500\,e^{\frac{x}{250}}}{x} \quad\Rightarrow\quad x = 250$$
$$E(250) = \frac{500e}{250} = 2e \approx 5{,}44$$
Lavest enhetskostnad er omtrent 5,44 kroner, ved 250 enheter per dag.

#### c)
Inntekten i kroner ved salg av $x$ enheter per dag er $I(x) = 60x - 0{,}12x^2$. Hvor mange enheter må bedriften produsere og selge for å gå med overskudd?

##### Hint
Løs $I(x) > K(x)$ grafisk eller med CAS. Husk at $x$ er et helt tall.

##### Løsning
CAS gir at $I(x) = K(x)$ for $x \approx 8{,}8$ og $x \approx 444{,}5$, og $I(x) > K(x)$ mellom disse verdiene.

Bedriften går med overskudd når den produserer og selger mellom 9 og 444 enheter per dag.

## Øvingsoppgaver
### oving-4: Laveste enhetskostnad
- nivå: middels

#### a)
Kostnaden ved å produsere $x$ enheter er $K(x) = 0{,}02x^2 + 8x + 1800$ kroner. Finn produksjonsmengden som gir lavest enhetskostnad, og vis at grensekostnaden er lik enhetskostnaden der.

##### Hint
$E(x) = \frac{K(x)}{x} = 0{,}02x + 8 + \frac{1800}{x}$. Deriver og sett lik null.

##### Løsning
$$E'(x) = 0{,}02 - \frac{1800}{x^2} = 0 \quad\Rightarrow\quad x^2 = 90\,000 \quad\Rightarrow\quad x = 300$$
$E'$ skifter fra negativ til positiv i $x = 300$, så det er et bunnpunkt.
$$E(300) = 6 + 8 + 6 = 20 \qquad K'(x) = 0{,}04x + 8 \qquad K'(300) = 20$$
Lavest enhetskostnad er 20 kroner, ved 300 enheter. Der er $E(300) = K'(300)$.

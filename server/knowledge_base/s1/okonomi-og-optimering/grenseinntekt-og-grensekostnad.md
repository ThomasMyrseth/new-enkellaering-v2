---
tittel: Grenseinntekt og grensekostnad
rekkefølge: 2
---
Grensekostnaden $K'(x)$ er omtrent hvor mye det koster å produsere én enhet til. Grenseinntekten $I'(x)$ er omtrent hvor mye inntekten øker. Overskuddet er størst der de er like.

## Regler
- **Grensekostnad og grenseinntekt**: $$K'(x) \approx K(x + 1) - K(x), \qquad I'(x) \approx I(x + 1) - I(x)$$
- **Størst overskudd**: $$O'(x) = 0 \quad\Leftrightarrow\quad I'(x) = K'(x)$$
- **Inntekt når prisen avhenger av antallet**: $$I(x) = x \cdot p(x)$$

## Nøkkelpunkter
- Tolk $I'(15) = 235$ (i 1000 kr) slik: «Når bedriften selger 15 enheter, øker inntekten med omtrent 235 000 kr hvis salget øker med én enhet.»
- Når prisen synker med økende salg, er grenseinntekten mindre enn prisen.
- En kampanje eller avgift som gir et fast beløp per enhet, trekker $c \cdot x$ fra overskuddet.
- «Uten underskudd» betyr $O(x) \geq 0$. Finn den største $x$ som oppfyller det, og svar med et helt tall.

## Eksamensoppgaver
### eksamen-2: Båtmotorer
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 6
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
En bedrift produserer og selger $x$ båtmotorer per år. Inntekten og kostnaden (i 1000 kr) er
$$I(x) = 300x - 0{,}6x^2, \qquad K(x) = 60x + 800$$
Bestem $I'(20)$, og gi en praktisk tolkning.

##### Hint
Deriver $I$ og sett inn 20.

##### Løsning
$$I'(x) = 300 - 1{,}2x, \qquad I'(20) = 276$$
Når bedriften selger 20 motorer, øker inntekten med omtrent 276 000 kr hvis den selger én motor til.

#### b)
Hvor mange motorer må bedriften selge for å få størst overskudd, og hvor stort er det?

##### Hint
$O(x) = I(x) - K(x)$. Løs $O'(x) = 0$.

##### Løsning
$$O(x) = 240x - 0{,}6x^2 - 800, \qquad O'(x) = 240 - 1{,}2x = 0 \quad\Rightarrow\quad x = 200$$
$O(200) = 23\,200$. Største overskudd er 23,2 millioner kroner ved 200 motorer.

#### c)
Bedriften regner med at de 50 første motorene blir feilfrie, men at 10 % av motorene etter dette ikke kan selges. Bestem det største overskuddet bedriften kan få med denne antakelsen.

##### Hint
Når bedriften produserer $x \geq 50$ motorer, selger den $s(x) = 50 + 0{,}9(x - 50)$. Inntekten er $I(s(x))$, mens kostnaden er $K(x)$.

##### Løsning
$$O(x) = 300\,s(x) - 0{,}6\,s(x)^2 - (60x + 800)$$
CAS gir toppunkt for $x \approx 210{,}5$. $O(210) \approx 22\,218{,}4$ og $O(211) \approx 22\,218{,}4$. Største overskudd er omtrent 22,2 millioner kroner, når bedriften produserer 210 motorer og selger 194 av dem.

### eksamen-3: T-skjorter og en kampanje
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 5
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
En bedrift selger $x$ hettegensere per uke til prisen $p(x) = -0{,}002x^2 + 0{,}4x + 120$ kroner. Kostnaden er $K(x) = 0{,}2x^2 + 6000$ kroner per uke. Bestem den største mulige inntekten per uke.

##### Hint
$I(x) = x \cdot p(x)$. Finn toppunktet med CAS.

##### Løsning
$$I(x) = -0{,}002x^3 + 0{,}4x^2 + 120x$$
$I'(x) = 0$ for $x \approx 223$. Største inntekt er $I(223) \approx 24\,472$ kr per uke.

#### b)
Bestem det største mulige overskuddet per uke.

##### Hint
$O(x) = I(x) - K(x)$.

##### Løsning
$O'(x) = 0$ for $x \approx 178{,}6$. $O(179) \approx 10\,417{,}5$ er større enn $O(178)$. Største overskudd er omtrent 10 418 kr per uke, ved 179 gensere.

#### c)
En uke gir bedriften 40 kr per solgte genser til veldedighet. Hva er det største antallet gensere bedriften kan produsere og selge den uken uten å gå med underskudd?

##### Hint
Løs $O(x) - 40x \geq 0$ og finn den største hele løsningen.

##### Løsning
$O(x) - 40x = 0$ for $x \approx 219{,}9$, og uttrykket er positivt rett under. $O(219) - 40 \cdot 219 \approx 105$ kr, mens $x = 220$ gir underskudd. Bedriften kan selge høyst 219 gensere.

## Øvingsoppgaver
### oving-3: Grensekostnad lik pris
- nivå: middels

#### a)
En bedrift selger en vare for 70 kr. Kostnaden er $K(x) = 0{,}02x^2 + 30x + 5000$ kroner. Bruk at overskuddet er størst når $K'(x) = 70$, og finn det største overskuddet.

##### Hint
$I(x) = 70x$, så $I'(x) = 70$.

##### Løsning
$$K'(x) = 0{,}04x + 30 = 70 \quad\Rightarrow\quad x = 1000$$
$$O(1000) = 70\,000 - (20\,000 + 30\,000 + 5000) = 15\,000$$
Største overskudd er 15 000 kr, ved 1000 enheter.

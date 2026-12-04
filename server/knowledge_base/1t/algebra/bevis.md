---
tittel: Matematiske bevis
rekkefølge: 3
---
Et bevis viser at en påstand alltid er sann, ikke bare i eksemplene vi har prøvd. Ett moteksempel er nok til å vise at en påstand er usann.

## Regler
- **Partall og oddetall** ($n$ er et helt tall): $$\text{partall} = 2n, \qquad \text{oddetall} = 2n + 1$$
- **Påfølgende hele tall**: $$n, \quad n + 1, \quad n + 2$$
- **Delelighet** ($k$ er et helt tall): $$a \text{ er delelig med } m \quad\Leftrightarrow\quad a = m \cdot k$$
- **Direkte bevis**: $$\text{antakelse} \;\Rightarrow\; \text{algebra} \;\Rightarrow\; \text{konklusjon}$$

## Nøkkelpunkter
- Eksempler er ikke bevis. Bruk en variabel som $n$ for å vise at noe gjelder for alle tall.
- For å motbevise en påstand holder det med ett moteksempel.
- Avslutt beviset med en setning som sier hva du har vist, for eksempel «Altså er tallet alltid delelig med 4.»
- Geometriske bevis er også bevis: arealfigurer for kvadratsetningene og høyden i en trekant for [arealsetningen](kb:1t/trigonometri/sinus-cosinus-og-arealsetningen).
- Eksamen ber ofte om å «argumentere for» eller «vise at». Da må hvert steg begrunnes.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Finn et moteksempel
- nivå: lett

#### a)
Siri påstår at $x^2 > x$ for alle reelle tall $x$. Vis at påstanden er usann.

##### Hint
Prøv et tall mellom 0 og 1.

##### Løsning
Velg $x = \frac{1}{2}$. Da er $x^2 = \frac{1}{4}$, som er mindre enn $\frac{1}{2}$. Ett moteksempel er nok, så påstanden er usann.

### oving-6: Differansen mellom to kvadrater
- nivå: middels

#### a)
Vis at $(n + 1)^2 - (n - 1)^2$ er delelig med 4 for alle hele tall $n$.

##### Hint
Multipliser ut begge kvadratene og trekk fra.

##### Løsning
$$(n + 1)^2 - (n - 1)^2 = (n^2 + 2n + 1) - (n^2 - 2n + 1) = 4n$$
$4n$ er 4 ganger et helt tall. Altså er uttrykket alltid delelig med 4.

### oving-7: Kvadratet av et oddetall
- nivå: vanskelig

#### a)
Vis at kvadratet av et oddetall alltid er 1 mer enn et tall som er delelig med 8.

##### Hint
Skriv oddetallet som $2n + 1$. Bruk at enten $n$ eller $n + 1$ er et partall.

##### Løsning
$$(2n + 1)^2 = 4n^2 + 4n + 1 = 4n(n + 1) + 1$$
Av to påfølgende hele tall $n$ og $n + 1$ er ett et partall, så $n(n + 1) = 2k$ for et helt tall $k$. Da er
$$(2n + 1)^2 = 4 \cdot 2k + 1 = 8k + 1$$
Altså er kvadratet av et oddetall alltid 1 mer enn et tall som er delelig med 8.

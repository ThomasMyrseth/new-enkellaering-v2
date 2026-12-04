---
tittel: Omdreiningslegemer
rekkefølge: 1
---
Når grafen til $f$ dreies $360^{\circ}$ om $x$-aksen, blir hvert tverrsnitt en sirkel med radius $f(x)$. Volumet er summen av tynne sylinderskiver, altså et integral.

## Regler
- **Volum av omdreiningslegeme** (dreiing om $x$-aksen): $$V = \pi\int_a^b \big(f(x)\big)^2\,dx$$
- **Kontroll med kjente legemer**: $$V_{\text{kjegle}} = \frac{1}{3}\pi r^2 h \qquad V_{\text{kule}} = \frac{4}{3}\pi r^3$$
- **Hjelpeintegral over en hel periode** ($p = \frac{2\pi}{c}$): $$\int_0^{p} \sin^2(cx + \varphi)\,dx = \frac{p}{2}$$

## Nøkkelpunkter
- Kvadrer $f(x)$ før du integrerer. En kvadratrot i $f$ forsvinner da, som i $\left(\sqrt{3x + 1}\right)^2 = 3x + 1$.
- Glem ikke faktoren $\pi$.
- Kontroller svaret med en enkel figur du kjenner volumet av, for eksempel en kjegle.
- Liter og kubikkcentimeter: $1 \text{ L} = 1000 \text{ cm}^3$.

## Eksamensoppgaver
### eksamen-1: Volum når en rotgraf dreies
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Grafen til $f(x) = \sqrt{3x + 1}$ fra $x = 0$ til $x = 5$ dreies $360^{\circ}$ om $x$-aksen. Regn ut volumet av omdreiningslegemet.

##### Hint
$\big(f(x)\big)^2 = 3x + 1$.

##### Løsning
$$V = \pi\int_0^5 (3x + 1)\,dx = \pi\Big[\frac{3}{2}x^2 + x\Big]_0^5 = \pi\left(\frac{75}{2} + 5\right) = \frac{85\pi}{2}$$

### eksamen-2: Lag en vase med en sinusfunksjon
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 4
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Du skal lage en vase som er 25 cm høy og rommer omtrent 2 L. Vasen skal være smal nederst og øverst og bredest på midten. Lag en funksjon $f(x) = A\sin(cx + \varphi) + d$, $x \in [0, 25]$, som gir denne formen når grafen dreies om $x$-aksen. Begrunn valget av $A$, $c$, $\varphi$ og $d$.

##### Hint
Én hel periode over høyden gir smal-bred-smal. Velg $A$, og bestem så $d$ fra volumet med CAS.

##### Løsning
Ett mulig svar:
- Én periode på 25 cm: $c = \frac{2\pi}{25}$.
- Smalest i bunnen: $\varphi = -\frac{\pi}{2}$, så $\sin\left(-\frac{\pi}{2}\right) = -1$ for $x = 0$.
- Velg $A = 2$, så radien varierer med 4 cm mellom smalest og bredest.

Volumet skal være $2000 \text{ cm}^3$. Over en hel periode faller kryssleddet bort, og
$$V = \pi\int_0^{25} \left(2\sin\left(\frac{2\pi}{25}x - \frac{\pi}{2}\right) + d\right)^2 dx = \pi\left(25d^2 + 50\right)$$
$$\pi\left(25d^2 + 50\right) = 2000 \quad\Rightarrow\quad d \approx 4{,}84$$
$$f(x) = 2\sin\left(\frac{2\pi}{25}x - \frac{\pi}{2}\right) + 4{,}84$$
Radien går fra $2{,}84$ cm nederst og øverst til $6{,}84$ cm på midten, og CAS gir $V \approx 1997 \text{ cm}^3 \approx 2 \text{ L}$.

## Øvingsoppgaver
### oving-1: Kjegle som omdreiningslegeme
- nivå: lett

#### a)
Grafen til $f(x) = \frac{1}{2}x$ fra $x = 0$ til $x = 4$ dreies om $x$-aksen. Finn volumet, og kontroller med formelen for volumet av en kjegle.

##### Hint
$\big(f(x)\big)^2 = \frac{1}{4}x^2$. Kjeglen har høyde 4 og radius $f(4) = 2$.

##### Løsning
$$V = \pi\int_0^4 \frac{1}{4}x^2\,dx = \pi\Big[\frac{x^3}{12}\Big]_0^4 = \frac{64\pi}{12} = \frac{16\pi}{3}$$
Kjegleformelen gir $\frac{1}{3}\pi \cdot 2^2 \cdot 4 = \frac{16\pi}{3}$. Svarene stemmer.

### oving-2: Volumet av en kule
- nivå: vanskelig

#### a)
Vis at volumet av en kule med radius $r$ er $\frac{4}{3}\pi r^3$ ved å dreie grafen til $f(x) = \sqrt{r^2 - x^2}$, $x \in [-r, r]$, om $x$-aksen.

##### Hint
Grafen er en halvsirkel. $\big(f(x)\big)^2 = r^2 - x^2$.

##### Løsning
$$V = \pi\int_{-r}^{r} \left(r^2 - x^2\right)dx = \pi\Big[r^2 x - \frac{x^3}{3}\Big]_{-r}^{r} = \pi\left(\frac{2r^3}{3} + \frac{2r^3}{3}\right) = \frac{4}{3}\pi r^3$$

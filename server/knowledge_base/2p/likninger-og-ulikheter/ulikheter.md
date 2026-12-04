---
tittel: Ulikheter
rekkefølge: 3
---
En ulikhet har mange løsninger, ofte et helt intervall. Den løses nesten som en likning, men ulikhetstegnet snur når du ganger eller deler med et negativt tall. Grafisk leser du av hvor en graf ligger over eller under en annen.

## Regler
- **Legg til og trekk fra** (tegnet står): $$a < b \quad\Rightarrow\quad a + c < b + c$$
- **Gange eller dele med et positivt tall** ($c > 0$, tegnet står): $$a < b \quad\Rightarrow\quad a \cdot c < b \cdot c$$
- **Gange eller dele med et negativt tall** ($c < 0$, tegnet snur): $$a < b \quad\Rightarrow\quad a \cdot c > b \cdot c$$
- **Grafisk løsning**: $f(x) < g(x)$ der grafen til $f$ ligger under grafen til $g$. Grensene er $x$-verdiene der $$f(x) = g(x)$$

## Nøkkelpunkter
- Skriv svaret som en ulikhet eller et intervall, for eksempel $0 < x < 3$.
- Test ett tall inne i løsningsområdet og ett utenfor for å sjekke svaret.
- I praktiske oppgaver gir svaret ofte hele tall, for eksempel «færre enn 7 timer», altså 6 timer eller mindre.
- Når du lager en ulikhet ut fra grafer, finn først skjæringspunktene. De er grensene.

## Eksamensoppgaver
### eksamen-5: Lag og løs likninger og ulikheter
- eksamen: 2P vår 2023
- dato: 2023-05-23
- del: 1
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V23_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/2P_2023_V%C3%A5r_L%C3%98SNING

#### a)
Gitt funksjonene $$f(x) = x + 2 \qquad g(x) = x^2 - 2x + 2 \qquad h(x) = -x + 6$$
Bruk to av funksjonene til å lage en likning som har to løsninger. Løs likningen.

##### Hint
En rett linje og en parabel kan skjære hverandre i to punkter. Prøv $g(x) = f(x)$.

##### Løsning
$$x^2 - 2x + 2 = x + 2 \quad\Rightarrow\quad x^2 - 3x = 0 \quad\Rightarrow\quad x(x - 3) = 0$$
Likningen $g(x) = f(x)$ har løsningene $x = 0$ og $x = 3$. Grafene skjærer hverandre i $(0, 2)$ og $(3, 5)$.

#### b)
Bruk to av funksjonene til å lage en ulikhet som bare har positive løsninger. Løs ulikheten, og argumenter for at løsningen er riktig.

##### Hint
Mellom skjæringspunktene fra a) ligger den ene grafen under den andre.

##### Løsning
Vi velger $g(x) < f(x)$, altså $x^2 - 3x < 0$. Mellom $x = 0$ og $x = 3$ ligger parabelen under linjen. Test $x = 1$: $g(1) = 1$ og $f(1) = 3$, så $g(1) < f(1)$. Test $x = 4$: $g(4) = 10$ og $f(4) = 6$, så ulikheten stemmer ikke der.

Løsningen er $0 < x < 3$. Alle løsningene er positive.

## Øvingsoppgaver
### oving-4: Når lønner det seg?
- nivå: middels

#### a)
Treningssenter A koster 300 kroner per måned pluss 50 kroner per time. Treningssenter B koster 650 kroner per måned uansett hvor mye du trener. Hvor mange timer kan du trene per måned for at A skal være billigst?

##### Hint
La $x$ være antall timer. Sett opp $300 + 50x < 650$.

##### Løsning
$$300 + 50x < 650 \quad\Rightarrow\quad 50x < 350 \quad\Rightarrow\quad x < 7$$
A er billigst når du trener færre enn 7 timer per måned, altså 6 timer eller mindre i hele timer. Ved 7 timer koster de det samme.

### oving-5: Ulikhet der tegnet snur
- nivå: vanskelig

#### a)
Løs ulikheten $$12 - 3x \geq 2x - 8$$

##### Hint
Samle $x$-leddene på venstre side. Hva skjer når du deler med et negativt tall?

##### Løsning
$$-3x - 2x \geq -8 - 12 \quad\Rightarrow\quad -5x \geq -20$$
Vi deler med $-5$, og tegnet snur:
$$x \leq 4$$
Test $x = 0$: $12 \geq -8$ stemmer. Test $x = 5$: $-3 \geq 2$ stemmer ikke.

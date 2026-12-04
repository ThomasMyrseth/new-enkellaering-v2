---
tittel: Lineære funksjoner og stigningstall
rekkefølge: 1
---
En lineær funksjon har en rett linje som graf. Stigningstallet forteller hvor mye funksjonsverdien endrer seg når $x$ øker med 1, og konstantleddet er verdien når $x = 0$.

## Regler
- **Lineær funksjon**: $$f(x) = ax + b$$
- **Stigningstall** (to punkter på linjen): $$a = \frac{y_2 - y_1}{x_2 - x_1} = \frac{\Delta y}{\Delta x}$$
- **Konstantledd**: $$b = f(0)$$
- **Gjennomsnittsfart** (strekning $s$ som funksjon av tid $t$): $$\text{gjennomsnittsfart} = \frac{\Delta s}{\Delta t}$$

## Nøkkelpunkter
- Stigningstallet er endring per enhet. Ta med enheten når du tolker det, for eksempel liter per minutt eller kilometer per time.
- En synkende linje har negativt stigningstall.
- Velg to punkter som ligger langt fra hverandre og nøyaktig på rutenettet.
- Konstantleddet er startverdien, altså verdien når $x = 0$.
- Når grafen viser strekning som funksjon av tid, er stigningstallet farten.
- Utforsk hvordan $a$ og $b$ endrer grafen i figuren [Lineær funksjon](kb:10-trinn/funksjoner/figur/lineaer-funksjon).

## Eksamensoppgaver
### eksamen-1: Stigningstallet til en synkende graf
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 1
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 6
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_25

#### a)
En vanntank tømmes. Grafen som viser antall liter vann i tanken etter $x$ minutter, er en rett linje som går gjennom punktene $(0, 240)$ og $(16, 0)$.

Regn ut stigningstallet, og forklar hva det betyr.

##### Hint
Bruk $a = \frac{y_2 - y_1}{x_2 - x_1}$. Tenk på enhetene: liter på $y$-aksen og minutter på $x$-aksen.

##### Løsning
$$a = \frac{0 - 240}{16 - 0} = \frac{-240}{16} = -15$$
Stigningstallet er $-15$. Tanken tømmes med 15 liter per minutt.

### eksamen-2: Stigningstall og gjennomsnittsfart
- eksamen: 10. trinn vår 2023
- dato: 2023-05-22
- del: 1
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v23_del1.pdf
- side: 8
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_utrinn_V%C3%A5r_23

#### a)
Ole sykler til trening. Grafen som viser hvor mange kilometer $y$ han har syklet etter $x$ timer, er en rett linje gjennom $(0, 0)$ og $(0{,}75;\ 18)$.

Bestem stigningstallet, og forklar sammenhengen mellom stigningstallet og gjennomsnittsfarten til Ole.

##### Hint
Stigningstallet er endringen i kilometer delt på endringen i timer.

##### Løsning
$$a = \frac{18 - 0}{0{,}75 - 0} = 24$$
Stigningstallet er 24 km per time. Det betyr at Ole sykler 24 km hver time, altså er gjennomsnittsfarten 24 km/h. Når grafen viser strekning som funksjon av tid, er stigningstallet lik gjennomsnittsfarten.

## Øvingsoppgaver
### oving-1: Les av en lineær funksjon
- nivå: lett

#### a)
Funksjonen $f$ er gitt ved $f(x) = 3x - 2$. Hva er stigningstallet og konstantleddet? Regn ut $f(4)$.

##### Hint
Sammenlign med $f(x) = ax + b$.

##### Løsning
Stigningstallet er $a = 3$ og konstantleddet er $b = -2$.
$$f(4) = 3 \cdot 4 - 2 = 10$$

### oving-2: Linjen gjennom to punkter
- nivå: middels

#### a)
Finn funksjonsuttrykket til den rette linjen som går gjennom $(1, 5)$ og $(4, 14)$.

##### Hint
Finn stigningstallet først. Sett så inn ett av punktene i $y = ax + b$ for å finne $b$.

##### Løsning
$$a = \frac{14 - 5}{4 - 1} = \frac{9}{3} = 3$$
$$5 = 3 \cdot 1 + b \quad\Rightarrow\quad b = 2$$
$$f(x) = 3x + 2$$

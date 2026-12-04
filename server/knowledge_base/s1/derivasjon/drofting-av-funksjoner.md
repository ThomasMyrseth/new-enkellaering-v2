---
tittel: Drøfting av funksjoner
rekkefølge: 3
---
Å drøfte en funksjon betyr å finne nullpunkter, hvor den vokser og avtar, og topp- og bunnpunkter. Nøkkelen er en faktorisert $f'(x)$ og en fortegnslinje.

## Regler
- **Nullpunkter**: $$f(x) = 0$$
- **Monotoni**: $$f'(x) > 0 \Rightarrow f \text{ vokser}, \qquad f'(x) < 0 \Rightarrow f \text{ avtar}$$
- **Ekstremalpunkt** ($f'(a) = 0$ og fortegnsskifte): $$(a, f(a))$$
- **Produkt med eksponentialfaktor** ($e^x > 0$ for alle $x$): $$e^x \cdot p(x) = 0 \quad\Leftrightarrow\quad p(x) = 0$$

## Nøkkelpunkter
- $e^x$ er aldri 0 og alltid positiv. Den påvirker verken nullpunktene eller fortegnet.
- «Vis at $f'(x) = \ldots$»: deriver og faktoriser til du får nøyaktig uttrykket som står i oppgaven.
- Lag fortegnslinje for hver faktor. Avgjør topp eller bunn ut fra fortegnsskiftet, ikke ut fra en skisse alene.
- I uttrykk med $e^x$ inni andre uttrykk, som $e^x(4 - e^x)$, er det lurt å se på $e^x$ som én størrelse.

## Eksamensoppgaver
### eksamen-6: Drøft en funksjon med e og et kvadrat
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 10
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
En funksjon $g$ er gitt ved $g(x) = e^x(x - 2)^2$. Bestem eventuelle nullpunkter til $g$.

##### Hint
$e^x$ er aldri 0.

##### Løsning
$g(x) = 0$ bare når $(x - 2)^2 = 0$, altså $x = 2$.

#### b)
Vis at $g'(x) = e^x \cdot x \cdot (x - 2)$.

##### Hint
Bruk produktregelen og sett $e^x(x - 2)$ utenfor parentes.

##### Løsning
$$g'(x) = e^x(x - 2)^2 + e^x \cdot 2(x - 2) = e^x(x - 2)\big((x - 2) + 2\big) = e^x \cdot x \cdot (x - 2)$$

#### c)
Finn koordinatene til eventuelle topp- og bunnpunkter på grafen til $g$.

##### Hint
Lag fortegnslinje for $x$ og $x - 2$.

##### Løsning
$g'$ er positiv for $x < 0$, negativ for $0 < x < 2$ og positiv for $x > 2$.
$$g(0) = 1 \cdot 4 = 4, \qquad g(2) = 0$$
Toppunkt $(0, 4)$ og bunnpunkt $(2, 0)$.

### eksamen-7: Funksjon med e^x som byggekloss
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
En funksjon $f$ er gitt ved $f(x) = e^x\left(4 - e^x\right)$. Bestem eventuelle nullpunkter.

##### Hint
$e^x \neq 0$, så se på den andre faktoren.

##### Løsning
$$4 - e^x = 0 \quad\Rightarrow\quad e^x = 4 \quad\Rightarrow\quad x = \ln 4$$

#### b)
Vis at $f'(x) = 2e^x\left(2 - e^x\right)$.

##### Hint
Multipliser ut først: $f(x) = 4e^x - e^{2x}$.

##### Løsning
$$f'(x) = 4e^x - 2e^{2x} = 2e^x\left(2 - e^x\right)$$

#### c)
Bestem koordinatene til eventuelle topp- eller bunnpunkter, og avgjør hvilken type punkt det er.

##### Hint
Løs $2 - e^x = 0$ og se på fortegnet til $2 - e^x$ på hver side.

##### Løsning
$2 - e^x = 0$ gir $x = \ln 2$. For $x < \ln 2$ er $e^x < 2$, så $f' > 0$. For $x > \ln 2$ er $f' < 0$.
$$f(\ln 2) = 2 \cdot (4 - 2) = 4$$
Grafen har et toppunkt i $(\ln 2, 4)$.

## Øvingsoppgaver
### oving-5: Toppunktet til ln x delt på x
- nivå: vanskelig

#### a)
Funksjonen $f$ er gitt ved $f(x) = \frac{\ln x}{x}$, $x > 0$. Finn toppunktet på grafen.

##### Hint
Bruk brøkregelen. Nevneren $x^2$ er alltid positiv, så fortegnet bestemmes av telleren.

##### Løsning
$$f'(x) = \frac{\frac{1}{x} \cdot x - \ln x \cdot 1}{x^2} = \frac{1 - \ln x}{x^2}$$
$f'(x) = 0$ når $\ln x = 1$, altså $x = e$. $f'$ er positiv for $x < e$ og negativ for $x > e$.
$$f(e) = \frac{1}{e}$$
Toppunktet er $\left(e, \frac{1}{e}\right)$.

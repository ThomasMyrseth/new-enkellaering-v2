---
tittel: Lineære funksjoner
rekkefølge: 1
---
En lineær funksjon har en graf som er en rett linje. Stigningstallet forteller hvor mye funksjonsverdien endrer seg når $x$ øker med 1, og konstantleddet er verdien når $x = 0$.

## Regler
- **Lineær funksjon**: $$f(x) = ax + b$$
- **Stigningstall gjennom to punkter** $(x_1, y_1)$ og $(x_2, y_2)$: $$a = \frac{y_2 - y_1}{x_2 - x_1}$$
- **Konstantledd**: $$b = f(0)$$
- **Nullpunkt** ($a \neq 0$): $$f(x) = 0 \quad\Leftrightarrow\quad x = -\frac{b}{a}$$

## Nøkkelpunkter
- I en praktisk modell er $a$ endringen per enhet (kroner per time, millimeter per år), og $b$ er startverdien eller den faste delen.
- Finn $b$ ved å sette ett av punktene inn i $f(x) = ax + b$ etter at du har funnet $a$.
- På del 1: les av punktene nøyaktig og vis utregningen av stigningstallet.
- Skriv tolkningen med enheter: «Prisen øker med 100 kroner per time.»

## Eksamensoppgaver
### eksamen-1: Leie av kano
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 9
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING

#### a)
Et kanoutleie tar en fast avgift og i tillegg en pris per time. Kari leide en kano i 3 timer og betalte 450 kroner. Per leide en kano i 7 timer og betalte 850 kroner.

Hvor stor er den faste avgiften, og hva er prisen per time?

##### Hint
De 4 ekstra timene til Per koster forskjellen i pris.

##### Løsning
$$\text{pris per time} = \frac{850 - 450}{7 - 3} = \frac{400}{4} = 100$$
$$\text{fast avgift} = 450 - 3 \cdot 100 = 150$$
Den faste avgiften er 150 kroner, og prisen per time er 100 kroner.

#### b)
Sett opp en lineær modell for den totale prisen $K(x)$ når kanoen leies i $x$ timer.

##### Hint
Stigningstallet er prisen per time, og konstantleddet er den faste avgiften.

##### Løsning
$$K(x) = 100x + 150$$

#### c)
Lise betalte 1150 kroner. Hvor mange timer leide hun kanoen?

##### Hint
Løs likningen $K(x) = 1150$.

##### Løsning
$$100x + 150 = 1150 \quad\Rightarrow\quad 100x = 1000 \quad\Rightarrow\quad x = 10$$
Lise leide kanoen i 10 timer.

### eksamen-2: Fotlengde og skostørrelse
- eksamen: 1P høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 5
- poeng: 3
- pdf: https://www.matematikk.net/res/eksamen/1P/eks/LK20/1P_H24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1P_2024_h%C3%B8st_LK20_L%C3%98SNING

#### a)
Det er en lineær sammenheng mellom fotlengden $x$ cm og europeisk skostørrelse $y$. En fot på 22 cm har størrelse 35, og en fot på 28 cm har størrelse 44.

Bestem en formel for skostørrelsen $y$ uttrykt ved fotlengden $x$.

##### Hint
Finn stigningstallet fra de to punktene $(22, 35)$ og $(28, 44)$, og sett så inn ett av punktene.

##### Løsning
$$a = \frac{44 - 35}{28 - 22} = \frac{9}{6} = 1{,}5$$
$$35 = 1{,}5 \cdot 22 + b = 33 + b \quad\Rightarrow\quad b = 2$$
$$y = 1{,}5x + 2$$

#### b)
Hvor lang fot har en person som bruker størrelse 41?

##### Hint
Sett $y = 41$ og løs for $x$.

##### Løsning
$$1{,}5x + 2 = 41 \quad\Rightarrow\quad 1{,}5x = 39 \quad\Rightarrow\quad x = 26$$
Foten er 26 cm lang.

## Øvingsoppgaver
### oving-1: Funksjonsverdi og nullpunkt
- nivå: lett

#### a)
Funksjonen $f$ er gitt ved $f(x) = -2x + 5$. Finn $f(3)$ og nullpunktet til $f$.

##### Hint
Sett inn $x = 3$. For nullpunktet løser du $f(x) = 0$.

##### Løsning
$$f(3) = -2 \cdot 3 + 5 = -1$$
$$-2x + 5 = 0 \quad\Rightarrow\quad x = \frac{5}{2} = 2{,}5$$

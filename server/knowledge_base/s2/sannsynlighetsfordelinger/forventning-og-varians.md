---
tittel: Forventningsverdi, varians og standardavvik
rekkefølge: 1
---
En sannsynlighetsfordeling gir sannsynligheten for hver verdi $X$ kan ha. Fra tabellen regner vi ut forventningsverdien $\mu = E(X)$ og variansen $\mathrm{Var}(X)$. Standardavviket er kvadratroten av variansen.

## Regler
- **Summen av sannsynlighetene**: $$\sum P(X = x_i) = 1$$
- **Forventningsverdi**: $$E(X) = \sum x_i \cdot P(X = x_i)$$
- **Varians**: $$\mathrm{Var}(X) = \sum \left(x_i - \mu\right)^2 \cdot P(X = x_i) = E\left(X^2\right) - \mu^2$$
- **Standardavvik**: $$\mathrm{SD}(X) = \sqrt{\mathrm{Var}(X)}$$
- **Sum av $n$ uavhengige variabler** med samme fordeling: $$E(S) = n\,\mu \qquad \mathrm{SD}(S) = \sqrt{n}\,\sigma$$

## Nøkkelpunkter
- En ukjent i tabellen finner du nesten alltid fra at sannsynlighetene summerer til 1.
- Tolk $E(X)$ som gjennomsnittet over mange forsøk. I et spill betyr $E(X) < 0$ at du taper i det lange løp.
- Formelen $E\left(X^2\right) - \mu^2$ er raskest på del 1.
- For en sum av $n$ variabler vokser standardavviket med $\sqrt{n}$, ikke med $n$. Det er en vanlig feil.

## Eksamensoppgaver
### eksamen-1: Tabell med ukjent sannsynlighet og en sum
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 1
- oppgave: 4
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING

#### a)
En stokastisk variabel $X$ har sannsynlighetsfordelingen

| $x$ | $-2$ | $0$ | $2$ | $8$ |
|---|---|---|---|---|
| $P(X = x)$ | $\frac{1}{4}$ | $3p$ | $\frac{1}{4}$ | $p$ |

Vis at $p = \frac{1}{8}$.

##### Hint
Alle sannsynlighetene til sammen er 1.

##### Løsning
$$\frac{1}{4} + 3p + \frac{1}{4} + p = 1 \quad\Rightarrow\quad 4p = \frac{1}{2} \quad\Rightarrow\quad p = \frac{1}{8}$$

#### b)
Vis at $E(X) = 1$.

##### Hint
Gang hver verdi med sannsynligheten sin, og legg sammen.

##### Løsning
$$E(X) = -2 \cdot \frac{1}{4} + 0 \cdot \frac{3}{8} + 2 \cdot \frac{1}{4} + 8 \cdot \frac{1}{8} = -\frac{1}{2} + 0 + \frac{1}{2} + 1 = 1$$

#### c)
Vis at $\mathrm{Var}(X) = 9$.

##### Hint
Bruk $\mathrm{Var}(X) = E\left(X^2\right) - \mu^2$.

##### Løsning
$$E\left(X^2\right) = 4 \cdot \frac{1}{4} + 0 + 4 \cdot \frac{1}{4} + 64 \cdot \frac{1}{8} = 1 + 1 + 8 = 10$$
$$\mathrm{Var}(X) = 10 - 1^2 = 9$$

#### d)
$X_1, X_2, \dots, X_{100}$ er uavhengige og har samme fordeling som $X$. Bestem $E(S)$ og $\mathrm{SD}(S)$ for $S = X_1 + X_2 + \dots + X_{100}$.

##### Hint
Forventningene legges sammen. Variansene legges sammen, så standardavviket ganges med $\sqrt{100}$.

##### Løsning
$$E(S) = 100 \cdot 1 = 100 \qquad \mathrm{SD}(S) = \sqrt{100} \cdot \sqrt{9} = 10 \cdot 3 = 30$$

## Øvingsoppgaver
### oving-3: Er spillet rettferdig?
- nivå: vanskelig

#### a)
Et spill koster 4 kroner. Du kaster to terninger og får utbetalt 18 kroner hvis summen er 10 eller mer, ellers ingenting. La $X$ være nettogevinsten. Bestem $E(X)$ og $\mathrm{SD}(X)$.

##### Hint
Summen 10, 11 eller 12 kan komme på 6 av 36 måter. Nettogevinsten er enten $18 - 4 = 14$ eller $-4$.

##### Løsning
$P(X = 14) = \frac{6}{36} = \frac{1}{6}$ og $P(X = -4) = \frac{5}{6}$.
$$E(X) = 14 \cdot \frac{1}{6} - 4 \cdot \frac{5}{6} = \frac{14 - 20}{6} = -1$$
$$\mathrm{Var}(X) = (14 + 1)^2 \cdot \frac{1}{6} + (-4 + 1)^2 \cdot \frac{5}{6} = \frac{225 + 45}{6} = 45$$
$$\mathrm{SD}(X) = \sqrt{45} \approx 6{,}71$$
I det lange løp taper du 1 krone per spill.

#### b)
Hvor stor må utbetalingen være for at spillet skal bli rettferdig?

##### Hint
Rettferdig betyr $E(X) = 0$. Kall utbetalingen $y$.

##### Løsning
$$(y - 4) \cdot \frac{1}{6} - 4 \cdot \frac{5}{6} = 0 \quad\Rightarrow\quad y - 4 = 20 \quad\Rightarrow\quad y = 24$$
Utbetalingen må være 24 kroner.

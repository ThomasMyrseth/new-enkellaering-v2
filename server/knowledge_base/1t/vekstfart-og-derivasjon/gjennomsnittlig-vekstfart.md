---
tittel: Gjennomsnittlig vekstfart
rekkefølge: 1
---
Den gjennomsnittlige vekstfarten til $f$ fra $x = a$ til $x = b$ er endringen i funksjonsverdi delt på endringen i $x$. Grafisk er den stigningstallet til linjen gjennom $(a, f(a))$ og $(b, f(b))$.

## Regler
- **Gjennomsnittlig vekstfart** ($a \neq b$): $$\frac{\Delta y}{\Delta x} = \frac{f(b) - f(a)}{b - a}$$
- **Stigningstall gjennom to punkter**: $$a = \frac{y_2 - y_1}{x_2 - x_1}$$

## Nøkkelpunkter
- Svar alltid med enhet og en praktisk tolkning: «i gjennomsnitt økte antallet med 80 brukere per måned».
- Et negativt svar betyr gjennomsnittlig nedgang.
- Gjennomsnittlig vekstfart sier ingenting om hvordan funksjonen oppfører seg mellom endepunktene.
- Eksamen viser ofte et kort program som regner ut $\frac{f(b) - f(a)}{b - a}$. Kjenn igjen formelen i koden.

## Eksamensoppgaver
### eksamen-1: Hva regner programmet ut?
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Emil har skrevet programmet nedenfor. Hvilken verdi skrives ut, og hva forteller verdien?

```python
def f(x):
    return x**2 - 4*x + 1

a = 1
b = 4
v = (f(b) - f(a)) / (b - a)
print(v)
```

##### Hint
Regn ut $f(1)$ og $f(4)$. Hva kalles brøken programmet regner ut?

##### Løsning
$$f(4) = 16 - 16 + 1 = 1, \qquad f(1) = 1 - 4 + 1 = -2$$
$$v = \frac{1 - (-2)}{4 - 1} = 1$$
Programmet skriver ut 1.0. Det er den gjennomsnittlige vekstfarten til $f(x) = x^2 - 4x + 1$ fra $x = 1$ til $x = 4$, altså stigningstallet til linjen gjennom $(1, -2)$ og $(4, 1)$.

## Øvingsoppgaver
### oving-1: Gjennomsnittlig vekstfart
- nivå: lett

#### a)
Finn den gjennomsnittlige vekstfarten til $f(x) = x^2 + 2x$ i intervallet $[1, 3]$.

##### Hint
Regn ut $f(1)$ og $f(3)$ først.

##### Løsning
$$f(3) = 9 + 6 = 15, \qquad f(1) = 1 + 2 = 3$$
$$\frac{f(3) - f(1)}{3 - 1} = \frac{12}{2} = 6$$

---
tittel: Stigningstall og vekstfart
rekkefølge: 1
---
Stigningstallet til en rett linje forteller hvor mye $y$ endrer seg når $x$ øker med 1. For en kurve gir linjen mellom to punkter den gjennomsnittlige vekstfarten, og tangenten i et punkt gir vekstfarten akkurat der.

## Regler
- **Stigningstall** mellom $(x_1, y_1)$ og $(x_2, y_2)$: $$a = \frac{y_2 - y_1}{x_2 - x_1}$$
- **Gjennomsnittlig vekstfart** for $f$ fra $x_1$ til $x_2$: $$\frac{f(x_2) - f(x_1)}{x_2 - x_1}$$
- **Momentan vekstfart**: stigningstallet til tangenten i punktet, som du finner med verktøyet «Tangent» i GeoGebra eller med $$f'(x)$$

## Nøkkelpunkter
- Tolk alltid med enheter: «utslippet går i gjennomsnitt ned med 264 tonn per år».
- Negativt stigningstall betyr nedgang.
- Den gjennomsnittlige vekstfarten avhenger av intervallet. Skriv alltid hvilket intervall du har brukt.
- Med en modell som $a \cdot b^x + c$ kommer verdien aldri under $c$ når $b < 1$.
- På del 2: tegn grafen, marker punktene og vis linjen eller tangenten i GeoGebra. Ta med skjermbilde eller beskrivelse.

## Eksamensoppgaver
### eksamen-1: Utslipp fra to prosesser
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 1
- poeng: 7
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 22
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
En bedrift har to prosesser som slipper ut 6000 og 1500 tonn per år. Ledelsen mener at
$$U(x) = 6000 \cdot 0{,}9^x + 1500$$
er en god modell for utslippet $U(x)$ tonn per år etter $x$ år. Forklar hva modellen forteller om planen.

##### Hint
Se på hvert ledd for seg.

##### Løsning
Utslippet fra den første prosessen skal reduseres med 10 % per år. Utslippet fra den andre prosessen skal holdes konstant på 1500 tonn per år.

#### b)
Hvor lang tid tar det før det årlige utslippet er halvert?

##### Hint
$U(0) = 7500$. Løs $U(x) = 3750$ med CAS eller grafisk.

##### Løsning
$$6000 \cdot 0{,}9^x + 1500 = 3750 \quad\Rightarrow\quad 0{,}9^x = 0{,}375 \quad\Rightarrow\quad x \approx 9{,}3$$
Det tar omtrent 9,3 år.

#### c)
Hvor mange prosent er utslippet redusert med etter 10 år?

##### Hint
Sammenlign $U(10)$ med $U(0)$.

##### Løsning
$$U(10) = 6000 \cdot 0{,}9^{10} + 1500 \approx 3592$$
$$\frac{3592 - 7500}{7500} \cdot 100\,\% \approx -52{,}1\,\%$$
Utslippet er redusert med omtrent 52 %.

#### d)
Bestem stigningstallet til linjen gjennom $(0, U(0))$ og $(20, U(20))$. Gi en praktisk tolkning.

##### Hint
Regn ut $U(20)$ først.

##### Løsning
$$U(20) = 6000 \cdot 0{,}9^{20} + 1500 \approx 2229$$
$$a = \frac{2229 - 7500}{20 - 0} \approx -264$$
De første 20 årene går utslippet i gjennomsnitt ned med omtrent 264 tonn per år.

#### e)
Myndighetene krever at utslippet skal ned til 1200 tonn per år. Vurder om modellen kan oppfylle kravet.

##### Hint
Hva er den minste verdien $U(x)$ kan nærme seg?

##### Løsning
Leddet $6000 \cdot 0{,}9^x$ blir aldri negativt, så $U(x) > 1500$ for alle $x$. Kravet på 1200 tonn kan ikke oppfylles uten å redusere utslippet fra den andre prosessen.

## Øvingsoppgaver
### oving-1: Stigningstall fra to punkter
- nivå: lett

#### a)
En linje går gjennom $(2, 150)$ og $(6, 270)$. Finn stigningstallet. Hvis $x$ er antall måneder og $y$ er antall medlemmer i en klubb, hva betyr svaret?

##### Hint
Del endringen i $y$ på endringen i $x$.

##### Løsning
$$a = \frac{270 - 150}{6 - 2} = \frac{120}{4} = 30$$
Klubben får i gjennomsnitt 30 nye medlemmer per måned.

---
tittel: Trigonometriske funksjoner og modeller
rekkefølge: 3
---
Periodiske fenomener som dagslengde, tidevann og temperatur over døgnet kan modelleres med en sinusfunksjon. Den deriverte forteller hvor raskt størrelsen endrer seg.

## Regler
- **Sinusmodell**: $$f(x) = A\sin(cx + \varphi) + d \qquad \text{periode } p = \frac{2\pi}{c}$$
- **Derivasjon**: $$(\sin x)' = \cos x \qquad (\cos x)' = -\sin x \qquad (\tan x)' = 1 + \tan^2 x$$
- **Med kjerne**: $$\big(A\sin(cx + \varphi)\big)' = Ac\cos(cx + \varphi)$$

## Nøkkelpunkter
- $A$ er amplituden (halve forskjellen mellom største og minste verdi), og $d$ er likevektslinja (gjennomsnittet av største og minste verdi).
- Perioden bestemmer $c$: én periode per år gir $c = \frac{2\pi}{365}$.
- Endringen er raskest når grafen krysser likevektslinja, og da er $|f'(x)| = Ac$.
- På del 2 kan du lage modellen med sinusregresjon i GeoGebra. Begrunn at modelltypen passer.
- Pass på enhetene: timer per døgn eller minutter per døgn.

## Eksamensoppgaver
### eksamen-4: Dagslengde gjennom året
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING

#### a)
Antall timer med dagslys på et sted er gitt ved
$$D(x) = 6\sin(0{,}0172x - 1{,}39) + 12{,}5$$
der $x$ er antall døgn etter 31. desember 2024. Forklar hva tallene 6, 12,5 og 0,0172 betyr i praksis.

##### Hint
Finn største og minste verdi og perioden.

##### Løsning
- $12{,}5$ er likevektslinja: gjennomsnittlig dagslengde er 12,5 timer.
- $6$ er amplituden: dagslengden varierer mellom $12{,}5 - 6 = 6{,}5$ og $12{,}5 + 6 = 18{,}5$ timer.
- $0{,}0172$ gir perioden $\frac{2\pi}{0{,}0172} \approx 365$ døgn, altså ett år.

#### b)
Når endrer dagslengden seg med 3 minutter per døgn?

##### Hint
3 minutter er $0{,}05$ timer. Løs $D'(x) = 0{,}05$ og $D'(x) = -0{,}05$ med CAS.

##### Løsning
$$D'(x) = 6 \cdot 0{,}0172\cos(0{,}0172x - 1{,}39) = 0{,}1032\cos(0{,}0172x - 1{,}39)$$
CAS gir
$$D'(x) = 0{,}05 \quad\Rightarrow\quad x \approx 18{,}9 \;\text{eller}\; x \approx 142{,}7$$
$$D'(x) = -0{,}05 \quad\Rightarrow\quad x \approx 201{,}5 \;\text{eller}\; x \approx 325{,}4$$
Dagslengden øker med 3 minutter per døgn rundt 19. januar og 23. mai, og den minker med 3 minutter per døgn rundt 21. juli og 21. november.

#### c)
Når endrer dagslengden seg raskest, og hvor stor er endringen da?

##### Hint
$|D'(x)|$ er størst når cosinusleddet er $1$ eller $-1$.

##### Løsning
$$0{,}0172x - 1{,}39 = 0 \quad\Rightarrow\quad x \approx 80{,}8 \qquad 0{,}0172x - 1{,}39 = \pi \quad\Rightarrow\quad x \approx 263{,}5$$
$$|D'(x)| = 0{,}1032 \text{ timer per døgn} \approx 6{,}2 \text{ minutter per døgn}$$
Dagslengden endrer seg raskest rundt 22. mars (øker) og rundt 21. september (minker), med omtrent 6,2 minutter per døgn.

## Øvingsoppgaver
### oving-5: Derivasjon av en sinusmodell
- nivå: lett

#### a)
Deriver $f(x) = 3\sin(2x) - \cos x$.

##### Hint
Bruk kjerneregelen på $\sin(2x)$.

##### Løsning
$$f'(x) = 3 \cdot 2\cos(2x) + \sin x = 6\cos(2x) + \sin x$$

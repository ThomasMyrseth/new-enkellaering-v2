---
tittel: Vekstfart i praksis
rekkefølge: 3
---
Når $f(t)$ er en størrelse som endrer seg med tiden, er $f'(t)$ vekstfarten: hvor mye størrelsen endrer seg per tidsenhet akkurat da. Eksamen spør ofte etter verdien av $f'$, når $f'$ har en gitt verdi, og tolkningen.

## Regler
- **Momentan vekstfart** i $t_0$: $$f'(t_0)$$
- **Eksponentiell modell**: $$f(t) = a\,e^{kt + c} \quad\Rightarrow\quad f'(t) = k \cdot a\,e^{kt + c} = k \cdot f(t)$$
- **Gjennomsnittlig vekstfart** fra $t_1$ til $t_2$: $$\frac{f(t_2) - f(t_1)}{t_2 - t_1}$$

## Nøkkelpunkter
- Enheten til $f'(t)$ er enheten til $f$ per enhet av $t$, for eksempel «millioner bakterier per døgn».
- En tolkning skal ha tall, enhet og tidspunkt: «Etter 10 døgn vokser kulturen med omtrent 0,91 millioner bakterier per døgn.»
- Likninger som $f'(t) = 8$ eller $f'(t) = g'(t)$ løses med CAS på del 2.
- Negativ $f'(t)$ betyr at størrelsen avtar.

## Eksamensoppgaver
### eksamen-1: Vekstfart i to bakteriekulturer
- eksamen: S2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V26_LK20.pdf
- side: 22
- løsningsforslag: https://matematikk.net/side/S2_2026_v%C3%A5r_L%C3%98SNING

#### a)
Antall millioner bakterier i en kultur $t$ døgn etter at forsøket startet, er $$f(t) = 3{,}1 \cdot e^{0{,}08t + 0{,}5}$$ Bestem $f'(10)$, og løs likningen $f'(t) = 1$. Gi en praktisk tolkning av svarene.

##### Hint
Kjernen er $0{,}08t + 0{,}5$, med derivert $0{,}08$. Løs likningen med CAS.

##### Løsning
$$f'(t) = 3{,}1 \cdot 0{,}08 \cdot e^{0{,}08t + 0{,}5} = 0{,}248\,e^{0{,}08t + 0{,}5}$$
$$f'(10) = 0{,}248\,e^{1{,}3} \approx 0{,}91$$
CAS gir at $f'(t) = 1$ når $t \approx 11{,}2$.

Etter 10 døgn vokser kulturen med omtrent 0,91 millioner bakterier per døgn. Etter omtrent 11,2 døgn vokser den med 1 million bakterier per døgn.

#### b)
I en annen kultur er antall millioner bakterier $$g(t) = 1{,}4 \cdot e^{0{,}15t - 0{,}3}$$ Når vokser de to kulturene like raskt, og hvor rask er veksten da?

##### Hint
Løs $f'(t) = g'(t)$ med CAS, og sett løsningen inn i $f'$.

##### Løsning
$$g'(t) = 1{,}4 \cdot 0{,}15 \cdot e^{0{,}15t - 0{,}3} = 0{,}21\,e^{0{,}15t - 0{,}3}$$
CAS gir at $f'(t) = g'(t)$ når $t \approx 13{,}8$, og da er $f'(13{,}8) \approx 1{,}23$.

Etter omtrent 13,8 døgn vokser begge kulturene med omtrent 1,23 millioner bakterier per døgn.

## Øvingsoppgaver
### oving-4: Kaffe som avkjøles
- nivå: middels

#### a)
Temperaturen i en kopp kaffe er $T(t) = 20 + 70e^{-0{,}05t}$ grader celsius $t$ minutter etter at den ble skjenket. Bestem $T'(10)$, og gi en praktisk tolkning.

##### Hint
Konstanten 20 forsvinner når du deriverer. Bruk $\left(e^{kt}\right)' = k\,e^{kt}$.

##### Løsning
$$T'(t) = 70 \cdot (-0{,}05)\,e^{-0{,}05t} = -3{,}5\,e^{-0{,}05t}$$
$$T'(10) = -3{,}5\,e^{-0{,}5} \approx -2{,}12$$
Etter 10 minutter synker temperaturen med omtrent 2,1 grader per minutt.

#### b)
Når synker temperaturen med 1 grad per minutt?

##### Hint
«Synker med 1 grad per minutt» betyr $T'(t) = -1$.

##### Løsning
$$-3{,}5\,e^{-0{,}05t} = -1 \quad\Rightarrow\quad e^{-0{,}05t} = \frac{1}{3{,}5} \quad\Rightarrow\quad t = \frac{\ln 3{,}5}{0{,}05} \approx 25{,}1$$
Etter omtrent 25 minutter synker temperaturen med 1 grad per minutt.

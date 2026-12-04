---
tittel: Regneark og budsjett
rekkefølge: 1
---
I et regneark skriver du tall i celler og lar formler regne ut resten. Når du endrer ett tall, oppdateres hele budsjettet, og du ser straks hvordan endringen påvirker resultatet.

## Regler
- **Formel med cellereferanser** (antall i B2, pris i C2): $$\text{=B2*C2}$$
- **Sum av et område**: $$\text{=SUMMER(D2:D8)}$$
- **Absolutt referanse** (låser cellen når formelen kopieres): $$\text{=D2*\$F\$1}$$
- **Budsjett**: $$\text{overskudd} = \text{inntekter} - \text{utgifter}$$

## Nøkkelpunkter
- Skriv aldri tall rett inn i en formel hvis tallet står i en celle. Bruk cellereferansen, så kan tallet endres senere.
- Bruk absolutt referanse (dollartegn) for en celle alle radene skal bruke, for eksempel mva-satsen.
- Et budsjett er en plan. Et regnskap viser hva som faktisk skjedde. Sammenlign dem.
- Vis formlene i besvarelsen, for eksempel med et skjermbilde der formlene er synlige.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Formel for kostnad
- nivå: lett

#### a)
I et regneark står antall timer i celle B2 og timeprisen i celle C2. B2 inneholder 120 og C2 inneholder 250. Hvilken formel skriver du i D2 for å finne kostnaden, og hva blir svaret?

##### Hint
Kostnaden er antall timer ganget med timeprisen.

##### Løsning
Formelen er `=B2*C2`.
$$120 \cdot 250 = 30\,000$$
D2 viser 30 000.

### oving-2: Lærlingbudsjett
- nivå: middels

#### a)
En lærling har 14 500 kroner i månedlig inntekt. Utgiftene er husleie 5500 kr, mat 3000 kr, mobil 350 kr, transport 800 kr, klær 1000 kr og fritid 1500 kr. Hvor stort er overskuddet?

##### Hint
Bruk SUMMER på utgiftene, og trekk summen fra inntekten.

##### Løsning
$$5500 + 3000 + 350 + 800 + 1000 + 1500 = 12\,150$$
$$14\,500 - 12\,150 = 2350$$
Overskuddet er 2350 kroner.

#### b)
Husleien øker med 10 %. Hva blir overskuddet nå?

##### Hint
Ny husleie er $5500 \cdot 1{,}10$. Bare én celle endres.

##### Løsning
$$5500 \cdot 1{,}10 = 6050$$
Utgiftene øker med 550 kroner, så overskuddet blir $2350 - 550 = 1800$ kroner.

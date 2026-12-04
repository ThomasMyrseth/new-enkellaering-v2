---
tittel: Integralet i praksis
rekkefølge: 3
---
Når en funksjon beskriver en endringsrate (grensekostnad, vekstfart, fart), forteller integralet hvor mye størrelsen endrer seg samlet over et intervall.

## Regler
- **Samlet endring**: $$\int_a^b K'(x)\,dx = K(b) - K(a)$$
- **Fra vekstfart til endring**: når $v(t)$ er vekstfarten, er den samlede økningen fra $t = a$ til $t = b$ $$\int_a^b v(t)\,dt$$

## Nøkkelpunkter
- Integralet av en grensekostnad $K'(x)$ fra $a$ til $b$ er hvor mye kostnaden øker når produksjonen øker fra $a$ til $b$ enheter.
- Ta med enheter i tolkningen: kroner, antall, meter.
- På del 2 kan du regne ut integralet med CAS, men tolkningen må du skrive selv.

## Eksamensoppgaver
### eksamen-3: Tolk integralet av grensekostnaden
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 1c
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
En bedrift har grensekostnaden $K'(x) = 0{,}8x + 40$ kroner per enhet når den produserer $x$ enheter per uke. Bestem $$\int_{10}^{20} K'(x)\,dx$$

##### Hint
Finn en antiderivert til $K'(x)$, eller bruk CAS.

##### Løsning
$$\int_{10}^{20} \left(0{,}8x + 40\right)dx = \Big[0{,}4x^2 + 40x\Big]_{10}^{20} = (160 + 800) - (40 + 400) = 520$$

#### b)
Gi en praktisk tolkning av svaret.

##### Hint
Integralet av $K'$ er $K(20) - K(10)$.

##### Løsning
Kostnaden øker med 520 kroner per uke når produksjonen øker fra 10 til 20 enheter per uke.

## Øvingsoppgaver
### oving-5: Samlet vekst i en bestand
- nivå: middels

#### a)
En bestand vokser med farten $v(t) = 30e^{0{,}1t}$ individer per år, der $t$ er antall år. Hvor mye vokser bestanden de første 10 årene?

##### Hint
Den samlede økningen er $\int_0^{10} v(t)\,dt$. Bruk regelen for $\int e^{kx}\,dx$.

##### Løsning
$$\int_0^{10} 30e^{0{,}1t}\,dt = \Big[300e^{0{,}1t}\Big]_0^{10} = 300e - 300 = 300(e - 1) \approx 515$$
Bestanden vokser med omtrent 515 individer de første 10 årene.

---
tittel: Vekstfaktor og gjentatte endringer
rekkefølge: 3
---
Vekstfaktoren er tallet du ganger med når en størrelse endres med en fast prosent. Med vekstfaktor kan du regne ut flere endringer etter hverandre i én operasjon.

## Regler
- **Vekstfaktor ved økning** med $p$ %: $$V = 1 + \frac{p}{100}$$
- **Vekstfaktor ved nedgang** med $p$ %: $$V = 1 - \frac{p}{100}$$
- **Ny verdi**: $$\text{ny verdi} = \text{gammel verdi} \cdot V$$
- **Flere ulike endringer**: $$\text{ny verdi} = \text{startverdi} \cdot V_1 \cdot V_2 \cdot \ldots \cdot V_k$$
- **Samme endring $n$ ganger**: $$K_n = K_0 \cdot V^n$$
- **Tilbake til verdien før endringen**: $$\text{gammel verdi} = \frac{\text{ny verdi}}{V}$$

## Nøkkelpunkter
- 10 % opp og så 10 % ned gir ikke samme pris: $1{,}10 \cdot 0{,}90 = 0{,}99$, altså 1 % lavere enn før.
- Du kan ikke legge sammen prosentene ved flere endringer. Gang vekstfaktorene.
- Finn verdien før en endring ved å dele på vekstfaktoren, ikke ved å trekke prosenten av den nye verdien.
- Når oppgaven ber om «et uttrykk», skal du skrive regnestykket med vekstfaktorene. Du trenger ikke regne det ut på del 1.
- Se figuren [Lineær og eksponentiell vekst](kb:1p/modellering/figur/lineaer-og-eksponentiell-vekst) for hvordan en fast vekstfaktor gir eksponentiell vekst.

## Eksamensoppgaver
### eksamen-3: Verdifall på en bil
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 7
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING

#### a)
Ingrid har kjøpt en ny bil til 400 000 kroner. Anta at verdien faller med 15 % det første året og deretter med 8 % per år de neste fire årene.

Sett opp et uttrykk som kan brukes til å regne ut verdien av bilen etter fem år.

##### Hint
Finn vekstfaktoren for det første året og for hvert av de fire neste årene. Den siste brukes fire ganger.

##### Løsning
Vekstfaktorene er $1 - 0{,}15 = 0{,}85$ og $1 - 0{,}08 = 0{,}92$.
$$\text{verdi etter fem år} = 400\,000 \cdot 0{,}85 \cdot 0{,}92^4$$
Med hjelpemidler blir dette omtrent 243 574 kroner.

## Øvingsoppgaver
### oving-5: Penger i banken
- nivå: middels

#### a)
Emil setter 50 000 kroner i banken til 4 % rente per år. Hvor mye har han etter 6 år hvis han ikke tar ut noe?

##### Hint
Vekstfaktoren er $1{,}04$. Den brukes én gang for hvert år.

##### Løsning
$$K_6 = 50\,000 \cdot 1{,}04^6 \approx 63\,266$$
Emil har omtrent 63 266 kroner etter 6 år.

### oving-6: Tilbake til opprinnelig pris
- nivå: vanskelig

#### a)
En vare blir først 20 % dyrere. Senere settes prisen ned med 20 %. Hvor mange prosent må prisen nå økes med for at den skal bli lik den opprinnelige prisen?

##### Hint
Gang vekstfaktorene for å se hvor mange prosent av den opprinnelige prisen varen koster nå. Hvilken vekstfaktor tar deg tilbake til 1?

##### Løsning
$$1{,}20 \cdot 0{,}80 = 0{,}96$$
Varen koster nå 96 % av den opprinnelige prisen. Vekstfaktoren tilbake er
$$V = \frac{1}{0{,}96} \approx 1{,}0417$$
Prisen må økes med omtrent 4,2 %.

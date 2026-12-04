---
tittel: Matematikk i tekster og media
rekkefølge: 2
---
Nyheter, rapporter og nettsider om samfunnet er fulle av tall: prosent, prosentpoeng, rater per 1000 innbyggere og renter. Du skal kunne hente ut tallene, regne videre med dem, vurdere om påstandene stemmer og presentere det du finner.

## Regler
- **Rate per 1000 innbyggere**: $$\text{rate} = \frac{\text{antall}}{\text{innbyggertall}} \cdot 1000$$
- **Innbyggertall fra en rate**: $$\text{innbyggertall} = \frac{\text{antall}}{\text{rate}} \cdot 1000$$
- **Renter for ett år**: $$\text{renter} = \text{saldo} \cdot \frac{p}{100}$$

## Nøkkelpunkter
- Les nøye hva tallet måler: antall, andel, rate per 1000 eller endring i prosentpoeng.
- En rate gjør det mulig å sammenligne steder og år med ulikt folketall.
- Sjekk påstander ved å regne selv. «Antall fødte gikk ned» kan stemme samtidig som folketallet øker.
- Et program som gjentar en utregning år for år, kan vise hvordan sparing eller gjeld utvikler seg. Forklar hva hver linje gjør.

## Eksamensoppgaver
### eksamen-2: Fødte i en kommune
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 7
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 27
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
En kommune publiserer disse tallene. Fødselsraten er antall fødte per 1000 innbyggere.

| År | Fødte | Fødselsrate |
|---|---|---|
| 2015 | 540 | 12,0 |
| 2025 | 450 | 9,0 |

Gjør relevante beregninger og sammenligninger som du kan bruke i en presentasjon. Regn blant annet ut innbyggertallet og de prosentvise endringene fra 2015 til 2025.

##### Hint
Bruk $\text{innbyggertall} = \frac{\text{antall}}{\text{rate}} \cdot 1000$ for hvert år.

##### Løsning
Innbyggertall:
$$\frac{540}{12{,}0} \cdot 1000 = 45\,000 \qquad \frac{450}{9{,}0} \cdot 1000 = 50\,000$$
Prosentvise endringer fra 2015 til 2025:
$$\text{fødte: } \frac{450 - 540}{540} \cdot 100\,\% \approx -16{,}7\,\% \qquad \text{innbyggere: } \frac{50\,000 - 45\,000}{45\,000} \cdot 100\,\% \approx 11{,}1\,\%$$
$$\text{fødselsrate: } \frac{9{,}0 - 12{,}0}{12{,}0} \cdot 100\,\% = -25\,\%$$
Folketallet har økt, mens antall fødte har gått ned. Fødselsraten har derfor gått mer ned enn antall fødte. Et søylediagram med fødte og et linjediagram med fødselsraten kan vise dette i en presentasjon.

### eksamen-3: Program for sparing
- eksamen: 2P-Y vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 6
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v24-LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Amalie leser at hun kan spare inntil 20 000 kroner per år på en sparekonto med 5 % rente per år. Hun skriver programmet nedenfor. Hva vil hun finne ut? Forklar hver linje.

```python
innskudd = 20000
rente = 5
saldo = 0

for aar in range(2025, 2030):
    saldo = saldo + innskudd
    renter = rente * saldo / 100
    saldo = saldo + renter
    print(aar, round(renter), round(saldo))
```

##### Hint
Hva skjer i løkka for hvert år? Hvilke år går løkka gjennom?

##### Løsning
Linje 1–3 setter innskuddet per år, renten i prosent og startsaldoen 0.

Løkka går gjennom årene 2025 til og med 2029. Hvert år settes 20 000 kroner inn, rentene regnes ut som 5 % av saldoen, og rentene legges til saldoen. Til slutt skrives året, rentene og saldoen ut.

Amalie vil finne ut hvor mye hun har på kontoen etter hvert av de fem årene. Den siste linjen som skrives ut, er `2029 5526 116038`. Etter fem år har hun omtrent 116 000 kroner.

## Øvingsoppgaver
### oving-3: Stemmer overskriften?
- nivå: middels

#### a)
En lokalavis skriver: «Arbeidsledigheten i kommunen har økt med 1 %». Tallene viser at ledigheten gikk fra 2,0 % til 3,0 % av arbeidsstyrken. Vurder overskriften, og skriv en riktig overskrift.

##### Hint
Skill mellom endring i prosentpoeng og endring i prosent.

##### Løsning
Ledigheten økte med $3{,}0 - 2{,}0 = 1{,}0$ prosentpoeng. Den prosentvise økningen er
$$\frac{1{,}0}{2{,}0} \cdot 100\,\% = 50\,\%$$
Overskriften er misvisende. En riktig overskrift er «Arbeidsledigheten har økt med 1 prosentpoeng» eller «Arbeidsledigheten har økt med 50 %».

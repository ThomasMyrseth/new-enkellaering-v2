---
tittel: Modellering med reelle datasett
rekkefølge: 3
---
Å modellere betyr å velge en funksjonstype som passer dataene og situasjonen, tilpasse den med regresjon og så bruke modellen til å svare på spørsmål. Derivasjon gir vekstfarten i modellen.

## Regler
- **Lineær modell** (fast endring per tidsenhet): $$f(x) = ax + b$$
- **Eksponentiell modell** (fast prosentvis endring): $$f(x) = a \cdot b^{x}$$
- **Logistisk modell** (vekst som flater ut mot en øvre grense): $$f(x) = \frac{C}{1 + a\,e^{-kx}}$$
- **Vekstfarten i modellen**: $$f'(x) \text{ er endringen per enhet på } x\text{-aksen}$$

## Nøkkelpunkter
- Velg modell ut fra formen på dataene og situasjonen, ikke bare ut fra $R^2$.
- Test eksponentiell vekst: er forholdet mellom to påfølgende verdier omtrent det samme?
- Kommenter gyldigheten: en modell laget av data fra et tidsrom blir usikker langt utenfor det.
- Bruk derivasjon til tolkning: $f'$ er vekstfarten, og toppunktet til $f'$ viser når veksten er størst.
- Et selvstendig arbeid følger de samme stegene: still et spørsmål, hent reelle data (for eksempel fra SSB), lag og vurder en modell, og presenter funnene.

## Eksamensoppgaver
### eksamen-3: Brukere av en ny app
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
Tabellen viser antall brukere (i tusen) av en ny app $t$ dager etter lanseringen.

| $t$ (dager) | 0 | 10 | 20 | 40 | 60 | 80 | 120 | 160 |
|---|---|---|---|---|---|---|---|---|
| Brukere (tusen) | 8,1 | 13,0 | 20,8 | 49,4 | 100,3 | 161,3 | 232,7 | 247,5 |

Lag en modell på formen $B(t) = \frac{C}{1 + a\,e^{-kt}}$ for antall tusen brukere etter $t$ dager.

##### Hint
Legg dataene inn i regnearket i GeoGebra og bruk logistisk regresjon.

##### Løsning
Logistisk regresjon gir omtrent
$$B(t) = \frac{250}{1 + 30e^{-0{,}05t}}$$

#### b)
Hvor lang tid tar det før appen har 100 000 brukere?

##### Hint
100 000 brukere er $B(t) = 100$.

##### Løsning
$$B(t) = 100 \quad\Rightarrow\quad t \approx 59{,}9$$
Det tar omtrent 60 dager.

#### c)
Når øker antallet brukere raskest, og hvor stor er økningen da?

##### Hint
Finn toppunktet til $B'(t)$.

##### Løsning
$$t = \frac{\ln 30}{0{,}05} \approx 68{,}0 \qquad B'(68{,}0) = \frac{0{,}05 \cdot 250}{4} = 3{,}125$$
Etter omtrent 68 dager øker antallet raskest, med omtrent 3100 nye brukere per dag.

#### d)
Hvor lenge øker antallet brukere med mer enn 2000 per dag?

##### Hint
Løs $B'(t) = 2$ med CAS. Du får to løsninger.

##### Løsning
$$B'(t) = 2 \quad\Rightarrow\quad t \approx 40{,}3 \;\text{eller}\; t \approx 95{,}7$$
$$95{,}7 - 40{,}3 = 55{,}4$$
Antallet øker med mer enn 2000 per dag i omtrent 55 dager.

## Øvingsoppgaver
### oving-4: Velg modell for verdien av en bil
- nivå: middels

#### a)
Tabellen viser verdien av en bil $x$ år etter at den ble kjøpt.

| $x$ (år) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Verdi (kr) | 300 000 | 255 000 | 216 750 | 184 238 |

Avgjør om en lineær eller en eksponentiell modell passer best, og lag modellen.

##### Hint
Regn ut differansene og forholdene mellom påfølgende verdier.

##### Løsning
Differansene er $45\,000$, $38\,250$ og $32\,512$, så de er ikke like. Forholdene er
$$\frac{255\,000}{300\,000} = \frac{216\,750}{255\,000} = 0{,}85 \qquad \frac{184\,238}{216\,750} \approx 0{,}85$$
Verdien synker med 15 % per år, så en eksponentiell modell passer:
$$f(x) = 300\,000 \cdot 0{,}85^{x}$$

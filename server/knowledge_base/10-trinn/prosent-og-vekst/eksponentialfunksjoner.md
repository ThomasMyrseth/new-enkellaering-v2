---
tittel: Eksponentiell vekst og eksponentialfunksjoner
rekkefølge: 2
---
Når en størrelse endres med samme prosent hver periode, ganges den med den samme vekstfaktoren hver gang. Etter $x$ perioder er startverdien ganget med vekstfaktoren $x$ ganger, og det gir en eksponentialfunksjon.

## Regler
- **Eksponentialfunksjon** (startverdi $c$, vekstfaktor $a$): $$f(x) = c \cdot a^x$$
- **Vekst eller nedgang**: $$a > 1 \Rightarrow \text{vekst}, \qquad 0 < a < 1 \Rightarrow \text{nedgang}$$
- **Verdi etter $n$ perioder**: $$K_n = K_0 \cdot V^n$$
- **Dobling hver periode**: $$f(x) = c \cdot 2^x$$

## Nøkkelpunkter
- Lineær vekst: samme tillegg i kroner hver periode. Eksponentiell vekst: samme prosent, altså samme faktor, hver periode.
- Les startverdi og vekstfaktor rett fra uttrykket: $15\,000 \cdot 1{,}035^x$ betyr 15 000 i starten og 3,5 % vekst per periode.
- Når vil verdien passere et visst beløp? Bruk skjæring med en vannrett linje i GeoGebra, eller prøv deg fram i et regneark.
- Eksponentiell vekst starter ofte sakte, men går til slutt forbi all lineær vekst. Se figuren [Lineær og eksponentiell vekst](kb:10-trinn/prosent-og-vekst/figur/lineaer-og-eksponentiell-vekst).

## Eksamensoppgaver
### eksamen-2: Tolk en sparemodell
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 2
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_25

#### a)
Sara setter 15 000 kroner på en sparekonto. Hun regner ut hvor mange kroner hun har på kontoen etter $x$ år med funksjonen
$$f(x) = 15\,000 \cdot 1{,}035^x$$
Hva forteller tallet 15 000, vekstfaktoren 1,035 og $x$ om sparingen?

##### Hint
Hva er $f(0)$? Hvilken prosent svarer vekstfaktoren 1,035 til?

##### Løsning
- 15 000 er beløpet Sara setter inn, altså startverdien: $f(0) = 15\,000$.
- 1,035 er vekstfaktoren. Beløpet øker med 3,5 % hvert år, så renten er 3,5 %.
- $x$ er antall år pengene har stått på kontoen.

#### b)
Hvor mange kroner har Sara på kontoen etter 12 år?

##### Hint
Regn ut $f(12)$ med kalkulator eller CAS.

##### Løsning
$$f(12) = 15\,000 \cdot 1{,}035^{12} \approx 22\,666$$
Etter 12 år har Sara omtrent 22 666 kroner på kontoen.

### eksamen-3: Dobling eller fast beløp?
- eksamen: 10. trinn vår 2023
- dato: 2023-05-22
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v23_del2.pdf
- side: 8
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_utrinn_V%C3%A5r_23

#### a)
Bestemor gir Emil to valg. Valg A: 50 000 kroner i dag. Valg B: en sparegris med 1 krone i dag, der beløpet blir doblet ved slutten av hver dag i 16 dager.

Hvilket valg gir mest penger? Begrunn svaret med utregninger.

##### Hint
Beløpet etter $x$ dager er $2^x$. Regn ut $2^{16}$, eller lag en tabell i regneark.

##### Løsning
Etter $x$ dager har Emil $f(x) = 1 \cdot 2^x$ kroner.
$$f(15) = 2^{15} = 32\,768, \qquad f(16) = 2^{16} = 65\,536$$
Etter 16 dager har Emil 65 536 kroner, som er mer enn 50 000 kroner. Dobling lønner seg best. Legg merke til at beløpet bare er 32 768 kroner dagen før: hele 32 768 kroner kommer den siste dagen.

## Øvingsoppgaver
### oving-3: Verditap på bil
- nivå: middels

#### a)
En bil koster 280 000 kroner og taper 15 % av verdien hvert år. Hva er bilen verdt etter 4 år?

##### Hint
Vekstfaktoren ved 15 % nedgang er 0,85.

##### Løsning
$$280\,000 \cdot 0{,}85^4 \approx 146\,162$$
Bilen er verdt omtrent 146 000 kroner etter 4 år.

### oving-4: Når er beløpet doblet?
- nivå: vanskelig

#### a)
Du setter 10 000 kroner i banken med 6 % rente per år. Etter hvor mange hele år er beløpet mer enn doblet?

##### Hint
Finn den minste $n$ der $1{,}06^n > 2$. Prøv deg fram med kalkulator, eller bruk regneark eller GeoGebra.

##### Løsning
$$1{,}06^{11} \approx 1{,}898, \qquad 1{,}06^{12} \approx 2{,}012$$
Etter 12 år er beløpet mer enn doblet: $10\,000 \cdot 1{,}06^{12} \approx 20\,122$ kroner.

### oving-5: Les av uttrykket
- nivå: lett

#### a)
Antall elever i en skolekrets er gitt ved $f(x) = 800 \cdot 0{,}9^x$, der $x$ er antall år fra nå. Hvor mange elever er det nå, og hvor mange prosent synker elevtallet med per år? Regn ut $f(2)$.

##### Hint
Startverdien er tallet foran potensen. Vekstfaktoren $0{,}9 = 1 - 0{,}1$.

##### Løsning
Det er 800 elever nå, og elevtallet synker med 10 % per år.
$$f(2) = 800 \cdot 0{,}9^2 = 800 \cdot 0{,}81 = 648$$

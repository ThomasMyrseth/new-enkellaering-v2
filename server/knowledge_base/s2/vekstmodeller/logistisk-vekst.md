---
tittel: Logistisk vekst
rekkefølge: 2
---
Logistisk vekst starter nesten eksponentielt, men flater ut mot en øvre grense $B$, bæreevnen. Veksten er størst når størrelsen er halvveis til bæreevnen. Det er vendepunktet på grafen.

## Regler
- **Logistisk modell** (bæreevne $B$, $a > 0$, $k > 0$): $$f(t) = \frac{B}{1 + a\,e^{-kt}}$$
- **Startverdi**: $$f(0) = \frac{B}{1 + a}$$
- **Størst vekstfart** (vendepunktet, der $f(t) = \frac{B}{2}$): $$t = \frac{\ln a}{k}$$
- **Den største vekstfarten**: $$f'\left(\frac{\ln a}{k}\right) = \frac{kB}{4}$$
- **Vekstfarten uttrykt ved $f$**: $$f'(t) = k \cdot f(t)\left(1 - \frac{f(t)}{B}\right)$$

## Nøkkelpunkter
- Les av modellen: $B$ er grenseverdien når $t \to \infty$, og $\frac{B}{1 + a}$ er startverdien.
- «Når økte salget raskest?» betyr vendepunktet. Finn det med $f''(t) = 0$ i CAS, eller med $t = \frac{\ln a}{k}$.
- Når $f(t)$ er en rate (enheter per uke), er det samlede salget $\int_0^x f(t)\,dt$.
- Lager du en ny modell fra opplysninger, bruk $B$, startverdien og tidspunktet for størst vekst til å finne $a$ og $k$.
- Se figuren [Logistisk vekst](kb:s2/vekstmodeller/figur/logistisk-vekst) for hvordan $B$, $a$ og $k$ endrer grafen.

## Eksamensoppgaver
### eksamen-2: Salg av et nytt produkt
- eksamen: S2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S2_2024_v%C3%A5r_L%C3%98SNING

#### a)
En nettbutikk startet å selge en ny vare. Antall solgte enheter per uke $t$ uker etter salgsstart er modellert ved $$f(t) = \frac{900}{1 + 30e^{-0{,}15t}}$$ Når økte salget raskest ifølge modellen, og hvor raskt økte det da?

##### Hint
Salget øker raskest i vendepunktet. Bruk $t = \frac{\ln a}{k}$, eller løs $f''(t) = 0$ i CAS.

##### Løsning
$$t = \frac{\ln 30}{0{,}15} \approx 22{,}7 \qquad f'(22{,}7) = \frac{0{,}15 \cdot 900}{4} = 33{,}75$$
Etter omtrent 22,7 uker økte salget raskest, med omtrent 34 enheter per uke per uke.

#### b)
Hvor lang tid gikk det før det samlede salget passerte 3000 enheter?

##### Hint
Samlet salg de første $x$ ukene er $\int_0^x f(t)\,dt$. Løs likningen med CAS.

##### Løsning
$$\int_0^x \frac{900}{1 + 30e^{-0{,}15t}}\,dt = 3000 \quad\Rightarrow\quad x \approx 20{,}3$$
Det samlede salget passerte 3000 enheter etter omtrent 20 uker.

#### c)
Det første året (52 uker) var inntekten fra varen 1 500 000 kroner. Hvilken pris solgte butikken varen for?

##### Hint
Finn hvor mange enheter som ble solgt de første 52 ukene, og del inntekten på antallet.

##### Løsning
$$\int_0^{52} f(t)\,dt \approx 26\,269$$
$$\text{pris} = \frac{1\,500\,000}{26\,269} \approx 57$$
Butikken solgte varen for omtrent 57 kroner per enhet.

### eksamen-3: Lansering av et alarmsystem
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/S2_2025_v%C3%A5r_L%C3%98SNING

#### a)
Et firma lanserer et nytt alarmsystem i en region med 1 500 000 husstander. Antall husstander med systemet $t$ uker etter lanseringen er modellert ved $$B(t) = \frac{1\,200\,000}{1 + 400e^{-0{,}06t}}$$ Hvor lang tid tar det før halvparten av husstandene har systemet?

##### Hint
Halvparten av husstandene er 750 000. Løs $B(t) = 750\,000$.

##### Løsning
$$\frac{1\,200\,000}{1 + 400e^{-0{,}06t}} = 750\,000 \quad\Rightarrow\quad 400e^{-0{,}06t} = 0{,}6 \quad\Rightarrow\quad t = \frac{\ln \frac{400}{0{,}6}}{0{,}06} \approx 108{,}4$$
Det tar omtrent 108 uker.

#### b)
Bestem $B'(40)$, og gi en praktisk tolkning av svaret.

##### Hint
Deriver med CAS. Enheten er husstander per uke.

##### Løsning
CAS gir $B'(40) \approx 1879$. Etter 40 uker får omtrent 1900 nye husstander systemet per uke.

#### c)
En konkurrent lanserer samtidig. Firmaet antar nå at

- de totalt får solgt systemet til 800 000 husstander
- 5 000 husstander har systemet ved lanseringen
- flest nye husstander kjøper systemet i uke 70.

Lag en ny logistisk modell $F$ for antall husstander med systemet etter $t$ uker.

##### Hint
$B = 800\,000$. Bruk $F(0) = \frac{B}{1 + a}$ til å finne $a$, og $\frac{\ln a}{k} = 70$ til å finne $k$.

##### Løsning
$$\frac{800\,000}{1 + a} = 5000 \quad\Rightarrow\quad a = 159$$
$$\frac{\ln 159}{k} = 70 \quad\Rightarrow\quad k = \frac{\ln 159}{70} \approx 0{,}0724$$
$$F(t) = \frac{800\,000}{1 + 159e^{-0{,}0724t}}$$

## Øvingsoppgaver
### oving-2: Når passerer bestanden 1500?
- nivå: middels

#### a)
En bestand er modellert ved $f(t) = \frac{2000}{1 + 19e^{-0{,}4t}}$, der $t$ er antall år. Bestem startverdien og bæreevnen, og finn når bestanden passerer 1500.

##### Hint
Sett inn $t = 0$. Bæreevnen er telleren. Løs $f(t) = 1500$ ved å isolere $e^{-0{,}4t}$.

##### Løsning
$f(0) = \frac{2000}{20} = 100$, og bæreevnen er 2000.
$$\frac{2000}{1 + 19e^{-0{,}4t}} = 1500 \quad\Rightarrow\quad 1 + 19e^{-0{,}4t} = \frac{4}{3} \quad\Rightarrow\quad e^{-0{,}4t} = \frac{1}{57}$$
$$t = \frac{\ln 57}{0{,}4} \approx 10{,}1$$
Bestanden passerer 1500 etter omtrent 10 år.

### oving-3: Vis formelen for vekstfarten
- nivå: vanskelig

#### a)
Vis at $f(t) = \frac{B}{1 + a\,e^{-kt}}$ oppfyller $$f'(t) = k \cdot f(t)\left(1 - \frac{f(t)}{B}\right)$$

##### Hint
Deriver $f(t) = B\left(1 + a\,e^{-kt}\right)^{-1}$ med kjerneregelen. Skriv så $1 - \frac{f}{B}$ som én brøk.

##### Løsning
$$f'(t) = -B\left(1 + a\,e^{-kt}\right)^{-2} \cdot \left(-ak\,e^{-kt}\right) = \frac{Bak\,e^{-kt}}{\left(1 + a\,e^{-kt}\right)^2}$$
$$1 - \frac{f(t)}{B} = 1 - \frac{1}{1 + a\,e^{-kt}} = \frac{a\,e^{-kt}}{1 + a\,e^{-kt}}$$
$$k \cdot f(t)\left(1 - \frac{f(t)}{B}\right) = k \cdot \frac{B}{1 + a\,e^{-kt}} \cdot \frac{a\,e^{-kt}}{1 + a\,e^{-kt}} = f'(t)$$

#### b)
Bruk resultatet til å forklare at vekstfarten er størst når $f(t) = \frac{B}{2}$, og at den største vekstfarten er $\frac{kB}{4}$.

##### Hint
Se på $g(y) = k\,y\left(1 - \frac{y}{B}\right)$ som en funksjon av $y = f(t)$. Hvor har en slik andregradsfunksjon toppunkt?

##### Løsning
$g(y) = ky - \frac{k}{B}y^2$ er en andregradsfunksjon med toppunkt der
$$g'(y) = k - \frac{2k}{B}y = 0 \quad\Rightarrow\quad y = \frac{B}{2}$$
$$g\left(\frac{B}{2}\right) = k \cdot \frac{B}{2} \cdot \frac{1}{2} = \frac{kB}{4}$$

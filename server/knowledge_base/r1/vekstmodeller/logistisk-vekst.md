---
tittel: Logistisk vekst
rekkefølge: 2
---
Logistisk vekst starter nesten eksponentielt og flater ut mot en øvre grense $C$, bæreevnen. Veksten er raskest når halvparten av bæreevnen er nådd.

## Regler
- **Logistisk modell** ($C, a, k > 0$): $$N(t) = \frac{C}{1 + a\,e^{-kt}}$$
- **Startverdi og bæreevne**: $$N(0) = \frac{C}{1 + a} \qquad \lim_{t \to \infty} N(t) = C$$
- **Størst vekstfart** (vendepunktet på grafen): $$t = \frac{\ln a}{k} \qquad N = \frac{C}{2} \qquad N'(t) = \frac{kC}{4}$$
- **Vekstfarten uttrykt ved N**: $$N'(t) = k\,N\left(1 - \frac{N}{C}\right)$$

## Nøkkelpunkter
- $y = C$ og $y = 0$ er horisontale asymptoter. $C$ er det største antallet modellen tillater.
- Tidspunktet med størst vekst finner du som vendepunktet ($N'' = 0$) med CAS, eller med formelen $t = \frac{\ln a}{k}$.
- Lag en modell fra opplysninger: $C$ fra bæreevnen, $a$ fra startverdien og $k$ fra tidspunktet med størst vekst.
- Spørsmål som «når smittes flest per dag» handler om $N'(t)$, ikke om $N(t)$.
- Se figuren [Logistisk vekst](kb:r1/vekstmodeller/figur/logistisk-vekst) for hvordan $C$, $a$ og $k$ påvirker grafen.

## Eksamensoppgaver
### eksamen-1: Smittespredning på en skole
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING

#### a)
Et virus sprer seg på en skole med 1200 elever. Antallet smittede elever etter $t$ dager er tilnærmet
$$S(t) = \frac{600}{1 + 39e^{-0{,}25t}}$$
Hvor lang tid tar det før 200 elever er smittet?

##### Hint
Løs $S(t) = 200$ med CAS, eller isoler $e^{-0{,}25t}$.

##### Løsning
$$1 + 39e^{-0{,}25t} = 3 \quad\Rightarrow\quad e^{-0{,}25t} = \frac{2}{39} \quad\Rightarrow\quad t = 4\ln\frac{39}{2} \approx 11{,}9$$
Det tar omtrent 12 dager.

#### b)
Når sprer smitten seg raskest, og hvor mange blir smittet per dag da?

##### Hint
Finn toppunktet til $S'(t)$, eller bruk formelen for vendepunktet i en logistisk modell.

##### Løsning
$$t = \frac{\ln 39}{0{,}25} \approx 14{,}7 \qquad S'(t) = \frac{kC}{4} = \frac{0{,}25 \cdot 600}{4} = 37{,}5$$
Smitten sprer seg raskest etter omtrent 14,7 dager. Da blir omtrent 37 til 38 nye elever smittet per dag.

#### c)
Undersøk om $S$ har asymptoter, og forklar hva de betyr i praksis.

##### Hint
Se på $S(t)$ når $t \to \infty$ og når $t \to -\infty$.

##### Løsning
$$\lim_{t \to \infty} S(t) = \frac{600}{1 + 0} = 600 \qquad \lim_{t \to -\infty} S(t) = 0$$
$y = 600$ og $y = 0$ er horisontale asymptoter. I praksis betyr $y = 600$ at modellen sier at høyst 600 elever blir smittet. Asymptoten $y = 0$ har ingen praktisk betydning, fordi modellen bare gjelder for $t \geq 0$.

### eksamen-2: Lag en logistisk modell ut fra antakelser
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 1c
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Et selskap lanserer en ny strømmetjeneste og antar at

- de totalt vil få 800 000 kunder
- 400 har tjenesten når den lanseres
- flest nye kunder kommer til i uke 50.

Finn en logistisk modell $F(t)$ for antallet kunder etter $t$ uker.

##### Hint
Bruk $F(t) = \frac{C}{1 + a\,e^{-kt}}$. Finn $C$, så $a$ fra $F(0)$, så $k$ fra tidspunktet med størst vekst.

##### Løsning
$C = 800\,000$. Startverdien gir
$$\frac{800\,000}{1 + a} = 400 \quad\Rightarrow\quad a = 1999$$
Størst vekst ved $t = \frac{\ln a}{k} = 50$:
$$k = \frac{\ln 1999}{50} \approx 0{,}152$$
$$F(t) = \frac{800\,000}{1 + 1999e^{-0{,}152t}}$$

## Øvingsoppgaver
### oving-3: Vekstfarten i en logistisk modell
- nivå: vanskelig

#### a)
Vis at $N(t) = \frac{C}{1 + a\,e^{-kt}}$ oppfyller $$N'(t) = k\,N\left(1 - \frac{N}{C}\right)$$ og bruk dette til å forklare hvorfor veksten er størst når $N = \frac{C}{2}$.

##### Hint
Deriver med kjerneregelen. Skriv så $1 - \frac{N}{C}$ som én brøk.

##### Løsning
$$N'(t) = \frac{C \cdot a k e^{-kt}}{\left(1 + a e^{-kt}\right)^2}$$
Videre er
$$1 - \frac{N}{C} = 1 - \frac{1}{1 + a e^{-kt}} = \frac{a e^{-kt}}{1 + a e^{-kt}}$$
så
$$k N\left(1 - \frac{N}{C}\right) = k \cdot \frac{C}{1 + a e^{-kt}} \cdot \frac{a e^{-kt}}{1 + a e^{-kt}} = N'(t)$$
Som funksjon av $N$ er $kN\left(1 - \frac{N}{C}\right)$ en andregradsfunksjon med nullpunkter i $N = 0$ og $N = C$. Toppunktet ligger midt mellom, i $N = \frac{C}{2}$.

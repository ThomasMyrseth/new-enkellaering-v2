---
tittel: Tolkning med derivasjon og integrasjon
rekkefølge: 2
---
Når en modell $F(x)$ gir en størrelse per tidsenhet, svarer derivasjon og integrasjon på ulike praktiske spørsmål: hvor raskt endrer størrelsen seg, hvor mye er det til sammen, og hva er gjennomsnittet?

## Regler
- **Vekstfart** (endring per tidsenhet): $$F'(x) \approx \frac{F(x + h) - F(x)}{h}$$
- **Samlet mengde** over $[a, b]$: $$\int_a^b F(x)\,dx \approx \sum_{i} F(i) \text{ når } F \text{ er en årlig mengde}$$
- **Gjennomsnitt per tidsenhet**: $$\frac{1}{b - a}\int_a^b F(x)\,dx$$

## Nøkkelpunkter
- Et integral fra $-0{,}5$ til $8{,}5$ dekker årene 0 til 8 når hvert år er ett intervall med midtpunkt i et helt tall.
- Summen $\sum F(i)$ og integralet gir omtrent det samme når $F$ endrer seg lite i løpet av ett år.
- En differansekvotient med liten $h$ er en tilnærming til den deriverte, altså vekstfarten.
- Ta med enheter i tolkningen, for eksempel «millioner kroner per år».

## Eksamensoppgaver
### eksamen-2: Tolk fire formler
- eksamen: R2 vår 2023
- dato: 2023-05-24
- del: 2
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V23_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Hvor mange millioner kroner som ble brukt på lydbøker i et land per år, er modellert ved
$$F(x) = \frac{800}{1 + 150e^{-0{,}7x}}$$
der $x$ er antall år etter 2010. Bestem
$$I = \int_{-0{,}5}^{8{,}5} F(x)\,dx \qquad G = \frac{1}{4}\int_{1{,}5}^{5{,}5} F(x)\,dx \qquad S = \sum_{i=0}^{8} F(i) \qquad D = \frac{F(4{,}001) - F(4)}{0{,}001}$$

##### Hint
Bruk CAS for alle fire.

##### Løsning
$$I \approx 1445 \qquad G \approx 72{,}5 \qquad S \approx 1441 \qquad D \approx 49{,}9$$

#### b)
Gi en praktisk tolkning av svarene i a.

##### Hint
Hvilke år dekker grensene i hvert integral og i summen?

##### Løsning
- $I$ og $S$: omtrent 1440 millioner kroner ble brukt på lydbøker til sammen i årene 2010–2018.
- $G$: i årene 2012–2015 ble det i gjennomsnitt brukt omtrent 72 millioner kroner per år.
- $D$: i 2014 økte det årlige forbruket med omtrent 50 millioner kroner per år.

## Øvingsoppgaver
### oving-2: Vann i en tank
- nivå: middels

#### a)
Vann renner inn i en tank med farten $r(t) = 20 - 2t$ liter per minutt for $0 \leq t \leq 10$. Hvor mye vann renner inn til sammen, og hva er den gjennomsnittlige farten?

##### Hint
Samlet mengde er $\int_0^{10} r(t)\,dt$.

##### Løsning
$$\int_0^{10} (20 - 2t)\,dt = \Big[20t - t^2\Big]_0^{10} = 100$$
Det renner inn 100 liter. Den gjennomsnittlige farten er $\frac{100}{10} = 10$ liter per minutt.

### oving-3: Temperatur gjennom et døgn
- nivå: vanskelig

#### a)
Temperaturen et døgn er modellert ved $T(t) = 15 + 8\sin\left(\frac{\pi}{12}(t - 9)\right)$, der $t$ er timer etter midnatt. Finn gjennomsnittstemperaturen over døgnet, når det er varmest, og når temperaturen stiger raskest.

##### Hint
Perioden er 24 timer. Gjennomsnittet over en hel periode er likevektslinja.

##### Løsning
$$\frac{1}{24}\int_0^{24} T(t)\,dt = 15$$
fordi sinusleddet integreres til 0 over en hel periode. Det er varmest når $\frac{\pi}{12}(t - 9) = \frac{\pi}{2}$, altså kl. 15, med $23$ grader.
$$T'(t) = \frac{8\pi}{12}\cos\left(\frac{\pi}{12}(t - 9)\right)$$
$T'$ er størst når cosinus er 1, altså kl. 9. Da stiger temperaturen med $\frac{2\pi}{3} \approx 2{,}1$ grader per time.

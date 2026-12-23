---
tittel: Tolkning med derivasjon og integrasjon
rekkefølge: 2
---
Når en modell $F(x)$ gir en størrelse per tidsenhet, svarer derivasjon og integrasjon på ulike praktiske spørsmål: hvor raskt endrer størrelsen seg, hvor mye er det til sammen, og hva er gjennomsnittet?

## Regler
- **Vekstfart** (endring per tidsenhet): $$F'(x) \approx \frac{F(x + h) - F(x)}{h}$$

  Brøken til høyre er en differansekvotient. Den gir den gjennomsnittlige endringen i $F$ per tidsenhet fra $x$ til $x + h$. Den deriverte er grenseverdien av brøken når $h \to 0$. Med en liten $h$ er differansekvotienten derfor nesten lik $F'(x)$.

  $F'(x)$ forteller hvor raskt $F$ endrer seg i punktet $x$. Enheten er enheten til $F$ per enhet av $x$.

  Eksempel: $F(x) = x^2 + 3x$ millioner kroner per år, der $x$ er år. Med $h = 0{,}001$ er

  $$\frac{F(2{,}001) - F(2)}{0{,}001} = \frac{10{,}007001 - 10}{0{,}001} = 7{,}001$$

  Den deriverte er $F'(2) = 2 \cdot 2 + 3 = 7$. Når $x = 2$, øker det årlige beløpet med omtrent 7 millioner kroner per år.

  Vanlig feil: å tolke svaret som selve beløpet. Det er endringen i beløpet.
- **Samlet mengde** over $[a, b]$: $$\int_a^b F(x)\,dx \approx \sum_{i} F(i) \text{ når } F \text{ er en årlig mengde}$$

  Når $F(x)$ er en mengde per år, er $F(x) \cdot \Delta x$ omtrent mengden i et kort tidsrom $\Delta x$. Integralet summerer alle disse bitene og gir den samlede mengden. Deler du tiden i hele år med midtpunkt i $i$, bidrar hvert år med omtrent $F(i) \cdot 1$. Derfor er summen omtrent lik integralet.

  Bruk regelen når du skal finne hvor mye noe blir til sammen over flere år.

  Eksempel: $F(x) = 2x + 10$ millioner kroner per år, for årene $0$ til $3$. Summen er $10 + 12 + 14 + 16 = 52$. Integralet over de fire årene er

  $$\int_{-0{,}5}^{3{,}5} (2x + 10)\,dx = \Big[x^2 + 10x\Big]_{-0{,}5}^{3{,}5} = 47{,}25 - (-4{,}75) = 52$$

  Vanlig feil: å integrere fra $0$ til $3$. Det gir $39$, fordi intervallet bare er tre år langt.
- **Gjennomsnitt per tidsenhet**: $$\frac{1}{b - a}\int_a^b F(x)\,dx$$

  Integralet gir den samlede mengden over $[a, b]$. Deler du på lengden $b - a$, får du mengden per tidsenhet i gjennomsnitt. Det er den samme ideen som vanlig gjennomsnitt: totalen delt på antallet.

  Bruk regelen når oppgaven spør etter gjennomsnittlig forbruk, produksjon eller fart over et tidsrom.

  Eksempel: $F(x) = 2x + 10$ millioner kroner per år. Gjennomsnittet for årene $1$ til $3$ er

  $$\frac{1}{3}\int_{0{,}5}^{3{,}5} (2x + 10)\,dx = \frac{1}{3} \cdot 42 = 14$$

  I gjennomsnitt ble det brukt 14 millioner kroner per år. Det stemmer med gjennomsnittet av $F(1) = 12$, $F(2) = 14$ og $F(3) = 16$.

  Vanlig feil: å dele på feil tall. $b - a$ skal være lengden av intervallet, her antall år.

## Nøkkelpunkter
- Et integral fra $-0{,}5$ til $8{,}5$ dekker årene 0 til 8 når hvert år er ett intervall med midtpunkt i et helt tall.

  Året $i$ blir representert av intervallet $[i - 0{,}5,\, i + 0{,}5]$, som har lengde $1$ og midtpunkt $i$. Årene $0$ til $8$ er ni år, og intervallet $[-0{,}5,\, 8{,}5]$ har lengde $9$.

  Slik gjør du det:

  1. Finn $i$ for første og siste år.
  2. Trekk $0{,}5$ fra første $i$ for å få nedre grense.
  3. Legg $0{,}5$ til siste $i$ for å få øvre grense.
  4. Sjekk at $b - a$ er lik antall år.

  Eksempel: $x$ er antall år etter 2010, og du vil ha årene 2013–2017. Det gir $i = 3$ til $i = 7$, altså fem år. Grensene blir $2{,}5$ og $7{,}5$, og $7{,}5 - 2{,}5 = 5$.

  Vanlig feil: å integrere fra $0$ til $8$. Da får du bare halve første og halve siste år med.
- Summen $\sum F(i)$ og integralet gir omtrent det samme når $F$ endrer seg lite i løpet av ett år.

  Summen bruker verdien $F(i)$ for hele året $i$. Integralet tar med at $F$ endrer seg gjennom året. Er $F$ lineær i løpet av året, er verdien i midtpunktet nøyaktig lik gjennomsnittet, og svarene blir like. Krummer grafen, blir det en liten forskjell.

  Bruk dette som kontroll: regn ut begge. Er de nesten like, har du trolig riktige grenser.

  Eksempel: $F(x) = x^2$ for årene $0$ til $2$. Summen er $0 + 1 + 4 = 5$. Integralet er

  $$\int_{-0{,}5}^{2{,}5} x^2\,dx = \frac{2{,}5^3 - (-0{,}5)^3}{3} = 5{,}25$$

  Forskjellen er liten fordi $F$ krummer lite i løpet av ett år. For en lineær $F$, som $F(x) = 2x + 10$, er summen og integralet nøyaktig like.
- En differansekvotient med liten $h$ er en tilnærming til den deriverte, altså vekstfarten.

  Den deriverte er definert som grenseverdien

  $$F'(x) = \lim_{h \to 0} \frac{F(x + h) - F(x)}{h}$$

  Med $h = 0{,}001$ er sekanten nesten lik tangenten, så brøken er nesten lik $F'(x)$. Ser du et uttrykk som $\frac{F(4{,}001) - F(4)}{0{,}001}$ i en oppgave, skal du tolke det som vekstfarten når $x = 4$.

  Eksempel: $F(x) = 100e^{0{,}1x}$ har $F'(x) = 10e^{0{,}1x}$, så $F'(0) = 10$. Med $h = 1$ gir differansekvotienten omtrent $10{,}52$. Med $h = 0{,}001$ gir den omtrent $10{,}0005$. Jo mindre $h$, jo nærmere den deriverte.

  Vanlig feil: å tolke brøken som den gjennomsnittlige endringen over et helt år. Med $h = 0{,}001$ er det vekstfarten i ett tidspunkt.
- Ta med enheter i tolkningen, for eksempel «millioner kroner per år».

  Enheten viser hva tallet betyr. Integralet, den deriverte og gjennomsnittet av samme funksjon har ulike enheter. Uten enhet er tolkningen ufullstendig.

  Slik finner du enheten:

  1. Integralet har enheten til $F$ ganger enheten til $x$.
  2. Den deriverte har enheten til $F$ per enhet av $x$.
  3. Gjennomsnittet har samme enhet som $F$.

  Eksempel: vann renner inn i en tank med $r(t) = 30 - 3t$ liter per minutt for $t \in [0, 10]$. Integralet $\int_0^{10} r(t)\,dt = 150$ har enheten liter, fordi liter per minutt ganger minutter gir liter. Gjennomsnittet $\frac{150}{10} = 15$ er liter per minutt. Den deriverte $r'(t) = -3$ er liter per minutt per minutt: innstrømningen avtar med 3 liter per minutt hvert minutt.

  Vanlig feil: å skrive «millioner kroner per år» om et integral. Integralet gir millioner kroner til sammen.

## Eksamensoppgaver
### eksamen-2: Tolk fire formler
- eksamen: R2 vår 2023
- dato: 2023-05-24
- del: 2
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V23_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: samlet-mengde, gjennomsnitt-per-tidsenhet, vekstfart

#### a)
Hvor mange millioner kroner som ble brukt på lydbøker i et land per år, er modellert ved
$$F(x) = \frac{800}{1 + 150e^{-0{,}7x}}$$
der $x$ er antall år etter 2010. Bestem
$$I = \int_{-0{,}5}^{8{,}5} F(x)\,dx \qquad G = \frac{1}{4}\int_{1{,}5}^{5{,}5} F(x)\,dx \qquad S = \sum_{i=0}^{8} F(i) \qquad D = \frac{F(4{,}001) - F(4)}{0{,}001}$$

##### Hint
Bruk CAS for alle fire.

##### Løsning
$$I \approx 1445 \qquad G \approx 72{,}5 \qquad S \approx 1441 \qquad D \approx 49{,}9$$

##### Svar
[I] tall: 1445 ± 1
[G] tall: 72,5 ± 0,1
[S] tall: 1441 ± 1
[D] tall: 49,9 ± 0,1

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
- regel: samlet-mengde, gjennomsnitt-per-tidsenhet

#### a)
Vann renner inn i en tank med farten $r(t) = 20 - 2t$ liter per minutt for $0 \leq t \leq 10$. Hvor mye vann renner inn til sammen, og hva er den gjennomsnittlige farten?

##### Hint
Samlet mengde er $\int_0^{10} r(t)\,dt$.

##### Løsning
$$\int_0^{10} (20 - 2t)\,dt = \Big[20t - t^2\Big]_0^{10} = 100$$
Det renner inn 100 liter. Den gjennomsnittlige farten er $\frac{100}{10} = 10$ liter per minutt.

##### Svar
[samlet mengde (liter)] tall: 100
[gjennomsnittlig fart (liter per minutt)] tall: 10

### oving-3: Temperatur gjennom et døgn
- nivå: vanskelig
- regel: gjennomsnitt-per-tidsenhet, vekstfart

#### a)
Temperaturen et døgn er modellert ved $T(t) = 15 + 8\sin\left(\frac{\pi}{12}(t - 9)\right)$, der $t$ er timer etter midnatt. Finn gjennomsnittstemperaturen over døgnet, når det er varmest, og når temperaturen stiger raskest.

##### Hint
Perioden er 24 timer. Gjennomsnittet over en hel periode er likevektslinja.

##### Løsning
$$\frac{1}{24}\int_0^{24} T(t)\,dt = 15$$
fordi sinusleddet integreres til 0 over en hel periode. Det er varmest når $\frac{\pi}{12}(t - 9) = \frac{\pi}{2}$, altså kl. 15, med $23$ grader.
$$T'(t) = \frac{8\pi}{12}\cos\left(\frac{\pi}{12}(t - 9)\right)$$
$T'$ er størst når cosinus er 1, altså kl. 9. Da stiger temperaturen med $\frac{2\pi}{3} \approx 2{,}1$ grader per time.

##### Svar
[gjennomsnittstemperatur] tall: 15
[varmest (timer etter midnatt)] tall: 15
[stiger raskest (timer etter midnatt)] tall: 9

## Flervalg
### flervalg-1
- regel: vekstfart

$F(x)$ er millioner kroner brukt per år, $x$ år etter 2020. Hva betyr $\frac{F(3{,}001) - F(3)}{0{,}001} \approx 8$?

- [x] I 2023 økte det årlige beløpet med omtrent 8 millioner kroner per år.
  Riktig. Differansekvotienten med liten $h$ er vekstfarten $F'(3)$, altså endringen i det årlige beløpet.
- [ ] I 2023 ble det brukt 8 millioner kroner.
  Det er tolkningen av $F(3)$. Differansekvotienten gir endringen i beløpet, ikke selve beløpet.
- [ ] Fra 2020 til 2023 ble det brukt 8 millioner kroner til sammen.
  En samlet mengde er et integral. Brøken her er en vekstfart i ett tidspunkt.
- [ ] Fra 2023 til 2024 økte beløpet med nøyaktig 8 millioner kroner.
  Med $h = 0{,}001$ er det vekstfarten i ett tidspunkt, ikke endringen over et helt år.

### flervalg-2
- regel: vekstfart

$F(x) = 3x^2 + 1$. Hva er $\frac{F(2{,}001) - F(2)}{0{,}001}$ omtrent?

- [x] $12$
  Riktig. Brøken er nesten lik $F'(2) = 6 \cdot 2 = 12$.
- [ ] $13$
  Det er $F(2)$, funksjonsverdien. Brøken gir endringen per tidsenhet.
- [ ] $0{,}012$
  Du har glemt å dele på $h = 0{,}001$. $F(2{,}001) - F(2) \approx 0{,}012$ er bare endringen.
- [ ] $6$
  Det er den gjennomsnittlige endringen fra $x = 0$ til $x = 2$, $\frac{13 - 1}{2}$. Med liten $h$ får du vekstfarten i $x = 2$.

### flervalg-3
- regel: samlet-mengde

$F(x)$ er en mengde per år, og $x = 0$ er det første året. Hvilket integral gir omtrent den samlede mengden for årene $0$ til $4$?

- [x] $\int_{-0{,}5}^{4{,}5} F(x)\,dx$
  Riktig. Hvert år er ett intervall med midtpunkt i et helt tall. Fem år gir et intervall med lengde 5.
- [ ] $\int_0^4 F(x)\,dx$
  Da får du bare halve første og halve siste år med. Intervallet er bare 4 år langt.
- [ ] $\int_0^5 F(x)\,dx$
  Lengden er riktig, men intervallet er forskjøvet et halvt år. Midtpunktene skal være $0, 1, \dots, 4$.
- [ ] $\int_{-1}^{4} F(x)\,dx$
  Intervallet er forskjøvet et halvt år mot venstre. Grensene skal være $-0{,}5$ og $4{,}5$.

### flervalg-4
- regel: samlet-mengde

$F(x) = 2x + 4$ millioner kroner per år for årene $x = 0$ til $x = 4$. Hva er den samlede mengden?

- [x] $40$ millioner kroner
  Riktig. $\int_{-0{,}5}^{4{,}5} (2x + 4)\,dx = 40$. Summen $4 + 6 + 8 + 10 + 12 = 40$ gir det samme.
- [ ] $32$ millioner kroner
  Du har integrert fra $0$ til $4$. Da mangler halve første og halve siste år.
- [ ] $12$ millioner kroner
  Det er $F(4)$, beløpet bare i det siste året.
- [ ] $8$ millioner kroner
  Det er gjennomsnittet per år. Den samlede mengden er gjennomsnittet ganget med 5 år.

### flervalg-5
- regel: gjennomsnitt-per-tidsenhet

$F(x) = 2x + 4$ millioner kroner per år. Hva er gjennomsnittet per år for årene $1$ til $3$?

- [x] $8$ millioner kroner per år
  Riktig. $\frac{1}{3}\int_{0{,}5}^{3{,}5} (2x + 4)\,dx = \frac{1}{3} \cdot 24 = 8$. Det stemmer med $\frac{6 + 8 + 10}{3}$.
- [ ] $24$ millioner kroner per år
  Det er den samlede mengden. Del på antall år, $3$.
- [ ] $12$ millioner kroner per år
  Du har delt på $3 - 1 = 2$. Intervallet $[0{,}5;\, 3{,}5]$ har lengde 3, altså tre år.
- [ ] $6$ millioner kroner per år
  Det er $F(1)$, beløpet i det første av årene. Gjennomsnittet tar med alle tre årene.

### flervalg-6
- regel: samlet-mengde

$F(x)$ er målt i millioner kroner per år, og $x$ i år. Hvilken enhet har $\int_a^b F(x)\,dx$?

- [x] Millioner kroner
  Riktig. Integralet summerer $F(x) \cdot \Delta x$, og (millioner kroner per år) ganger år gir millioner kroner.
- [ ] Millioner kroner per år
  Det er enheten til $F(x)$ og til et gjennomsnitt. Integralet gir mengden til sammen.
- [ ] Millioner kroner per år per år
  Det er enheten til den deriverte $F'(x)$.
- [ ] År
  Integralet måler ikke tid. Det gir den samlede mengden kroner.

---
tittel: Logaritmiske skalaer
rekkefølge: 3
---
pH, desibel og momentmagnitude er logaritmiske skalaer. Et steg på skalaen svarer til at den målte størrelsen blir ganget med et fast tall.

## Regler
- **Løse ut fra en logaritmisk formel** ($a \neq 0$): $$y = a\lg x + b \;\Leftrightarrow\; x = 10^{\frac{y - b}{a}}$$

  $y$ er verdien på skalaen, for eksempel desibel eller magnitude, og $x$ er den målte størrelsen. For å gå fra skalaverdi til størrelse isolerer du $\lg x$: trekk fra $b$, del på $a$, og opphøy 10 i begge sider. Da forsvinner logaritmen, fordi $10^{\lg x} = x$.

  Eksempel: Lydnivået i desibel er $L = 10\lg I + 120$, der $I$ er lydintensiteten i W per m². Ved $L = 80$:

  $$\lg I = \frac{80 - 120}{10} = -4 \quad\Rightarrow\quad I = 10^{-4}$$

  Vanlig feil: å dele på $a$ før du har trukket fra $b$, slik at du får $\lg x = \frac{y}{a} - b$.
- **Ett steg opp på skalaen** ($y$ øker med 1): $$x \text{ blir ganget med } 10^{\frac{1}{a}}$$

  Øker $y$ med 1, øker eksponenten $\frac{y - b}{a}$ med $\frac{1}{a}$. Etter potensregelen blir $x$ da ganget med $10^{\frac{1}{a}}$. Hvert steg på skalaen svarer altså til den samme faktoren, uansett hvor du starter. Det er dette som gjør skalaen logaritmisk.

  Eksempel: For desibel er $a = 10$. Ett desibel mer betyr at intensiteten blir ganget med $10^{0{,}1} \approx 1{,}26$. Ti desibel mer betyr ganget med $10^1 = 10$. Med $a = \frac{1}{2}$, som i magnitudeformelen, blir faktoren $10^2 = 100$.

  Vanlig feil: å tro at ett steg betyr at størrelsen øker med et fast tall. Den blir ganget med et fast tall. Er $a$ negativ, som for pH, blir størrelsen mindre for hvert steg.
- **pH**: $$\text{pH} = -\lg c \qquad c = 10^{-\text{pH}}$$

  $c$ er konsentrasjonen av hydrogenioner, målt i mol per liter. Konsentrasjonene er svært små tall, som $10^{-7}$. Logaritmen gjør dem til tall mellom omtrent 0 og 14, og minustegnet gjør pH positiv. Stor konsentrasjon gir lav pH, altså en sur løsning.

  Eksempel: $c = 0{,}001 = 10^{-3}$ gir $\text{pH} = -\lg 10^{-3} = 3$. Omvendt gir $\text{pH} = 2{,}5$

  $$c = 10^{-2{,}5} \approx 3{,}2 \cdot 10^{-3}$$

  Vanlig feil: å glemme minustegnet. Da får du negativ pH, eller en konsentrasjon som er større enn 1.

## Nøkkelpunkter
- Isoler logaritmen først, og opphøy deretter 10 i begge sider.

  $10^{\lg x} = x$ gjelder bare når $\lg x$ står alene i eksponenten. Står det andre ledd eller faktorer sammen med logaritmen, må de flyttes først.

  Slik gjør du det: trekk fra konstantleddet, del på faktoren foran $\lg x$, og opphøy 10 i begge sider.

  Eksempel: Hvilken intensitet gir 70 dB når $L = 10\lg I + 120$?

  $$10\lg I = -50 \quad\Rightarrow\quad \lg I = -5 \quad\Rightarrow\quad I = 10^{-5}$$

  Vanlig feil: å opphøye 10 i begge sider med en gang. $10^{10\lg I + 120}$ er ikke $10I + 120$.
- Sammenlign to verdier ved å se på forholdet $\frac{x_2}{x_1}$. Startverdien forsvinner da.

  Med $x = 10^{\frac{y - b}{a}}$ gir potensreglene

  $$\frac{x_2}{x_1} = \frac{10^{\frac{y_2 - b}{a}}}{10^{\frac{y_1 - b}{a}}} = 10^{\frac{y_2 - y_1}{a}}$$

  Forholdet avhenger bare av forskjellen $y_2 - y_1$ på skalaen. Du trenger verken $b$ eller selve verdiene.

  Eksempel: Hvor mange ganger så sterk er en lyd på 85 dB som en på 65 dB? Med $a = 10$:

  $$\frac{I_2}{I_1} = 10^{\frac{85 - 65}{10}} = 10^2 = 100$$

  Vanlig feil: å regne ut differansen $x_2 - x_1$, eller å dele skalaverdiene, $\frac{85}{65}$.
- Når pH synker med 1, blir konsentrasjonen 10 ganger så stor.

  Fra $c = 10^{-\text{pH}}$ er forholdet mellom to konsentrasjoner $10^{\text{pH}_1 - \text{pH}_2}$. Synker pH med 1, er forholdet $10^1 = 10$. Synker den med 2, er forholdet $10^2 = 100$. pH er altså en logaritmisk skala med $a = -1$.

  Eksempel: pH går fra 7 til $7{,}3$. Da er forholdet

  $$\frac{c_2}{c_1} = 10^{7 - 7{,}3} = 10^{-0{,}3} \approx 0{,}50$$

  Konsentrasjonen blir omtrent halvert.

  Vanlig feil: å snu retningen. Lavere pH betyr surere løsning og høyere konsentrasjon.
- Skriv svært store og små tall på standardform.

  Standardform er $a \cdot 10^n$ med $1 \leq a < 10$ og $n$ et helt tall. Da ser du størrelsesordenen med en gang, og tall er lette å sammenligne. Logaritmiske skalaer gir ofte svar som $10^{14}$ eller $10^{-2{,}5}$.

  Slik gjør du det: del eksponenten i en heltallsdel og en rest. Regn ut $10$ opphøyd i resten med kalkulator.

  Eksempel:

  $$10^{12{,}6} = 10^{0{,}6} \cdot 10^{12} \approx 3{,}98 \cdot 10^{12}$$

  Vanlig feil: å skrive $31{,}6 \cdot 10^{-4}$, der tallet foran ikke er mellom 1 og 10. Skriv heller ikke av kalkulatorens «E» som svar.

## Eksamensoppgaver
### eksamen-4: Energi og magnitude
- eksamen: R1 vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/R1_2024_V%C3%A5r_L%C3%98SNING
- regel: lose-ut-fra-en-logaritmisk-formel, ett-steg-opp-pa-skalaen

#### a)
På en tenkt skala for jordskjelv er sammenhengen mellom magnituden $M$ og energien $E$ (i joule)
$$M = \frac{1}{2}\lg E - 2{,}5$$
Bestem et uttrykk for $E$ uttrykt ved $M$. Bruk uttrykket til å finne energien i et jordskjelv med magnitude $4{,}5$.

##### Hint
Isoler $\lg E$ og opphøy 10 i begge sider.

##### Løsning
$$\frac{1}{2}\lg E = M + 2{,}5 \quad\Rightarrow\quad \lg E = 2M + 5 \quad\Rightarrow\quad E = 10^{2M + 5}$$
$$M = 4{,}5: \quad E = 10^{2 \cdot 4{,}5 + 5} = 10^{14}$$
Jordskjelvet frigjør $10^{14}$ J.

#### b)
Hvor mange ganger så stor blir energien når $M$ øker med 1?

##### Hint
Sammenlign $10^{2(M + 1) + 5}$ med $10^{2M + 5}$.

##### Løsning
$$\frac{10^{2(M + 1) + 5}}{10^{2M + 5}} = 10^{2} = 100$$
Energien blir 100 ganger så stor.

##### Svar
tall: 100

## Øvingsoppgaver
### oving-5: pH og konsentrasjon
- nivå: lett
- regel: ph

#### a)
pH-verdien i en løsning synker fra 6 til 4. Hvor mange ganger så stor blir konsentrasjonen $c$ av hydrogenioner?

##### Hint
Bruk $c = 10^{-\text{pH}}$ for begge verdiene og del.

##### Løsning
$$\frac{10^{-4}}{10^{-6}} = 10^{2} = 100$$
Konsentrasjonen blir 100 ganger så stor.

##### Svar
tall: 100

## Flervalg
### flervalg-1
- regel: lose-ut-fra-en-logaritmisk-formel

Lydnivået i desibel er $L = 10\lg I + 120$. Hvilken intensitet $I$ gir $L = 60$?

- [x] $I = 10^{-6}$
  Riktig. Trekk fra 120 og del på 10: $\lg I = \frac{60 - 120}{10} = -6$. Da er $I = 10^{-6}$.
- [ ] $I = 10^{-114}$
  Du har delt på 10 før du trakk fra 120, og fått $\lg I = 6 - 120$. Trekk fra konstantleddet først: $\lg I = \frac{60 - 120}{10}$.
- [ ] $I = 10^{18}$
  Fortegnsfeil. Konstantleddet $120$ skal trekkes fra: $10\lg I = 60 - 120 = -60$.
- [ ] $I = -6$
  $-6$ er verdien av $\lg I$, ikke av $I$. Opphøy 10 i begge sider: $I = 10^{-6}$.

### flervalg-2
- regel: lose-ut-fra-en-logaritmisk-formel

Løs $y = 4\lg x - 2$ med hensyn på $x$.

- [x] $x = 10^{\frac{y + 2}{4}}$
  Riktig. Legg til 2 og del på 4: $\lg x = \frac{y + 2}{4}$. Opphøy 10 i begge sider.
- [ ] $x = 10^{\frac{y}{4} + 2}$
  Du har delt bare $y$ på 4, ikke konstanten. Flytt konstantleddet først: $4\lg x = y + 2$, og del så hele høyresiden på 4.
- [ ] $x = 10^{\frac{y - 2}{4}}$
  Fortegnsfeil. Når du flytter $-2$ over, blir det $+2$: $4\lg x = y + 2$.
- [ ] $x = \frac{y + 2}{4}$
  Det er $\lg x$, ikke $x$. Du må opphøye 10 i begge sider for å bli kvitt logaritmen.

### flervalg-3
- regel: ett-steg-opp-pa-skalaen

På en skala er $y = \frac{1}{2}\lg x + 3$. Hva skjer med $x$ når $y$ øker med 1?

- [x] $x$ blir ganget med 100.
  Riktig. Her er $a = \frac{1}{2}$, så faktoren er $10^{\frac{1}{a}} = 10^2 = 100$.
- [ ] $x$ blir ganget med $10^{\frac{1}{2}} \approx 3{,}16$.
  Du har brukt $10^a$. Faktoren er $10^{\frac{1}{a}}$, og $\frac{1}{a} = 2$.
- [ ] $x$ øker med 100.
  Ett steg på en logaritmisk skala gir en fast faktor, ikke et fast tillegg. $x$ blir ganget med 100.
- [ ] $x$ blir ganget med 10.
  Faktoren 10 gjelder bare når $a = 1$. Her er $a = \frac{1}{2}$, og faktoren er $10^{\frac{1}{a}} = 100$.

### flervalg-4
- regel: ett-steg-opp-pa-skalaen

Lydnivået er $L = 10\lg I + 120$. Hvor mange ganger så stor er intensiteten ved 90 dB som ved 60 dB?

- [x] $1000$
  Riktig. $\frac{I_2}{I_1} = 10^{\frac{90 - 60}{10}} = 10^3 = 1000$.
- [ ] $30$
  $30$ er forskjellen på skalaen, ikke forholdet mellom intensitetene. Forholdet er $10^{\frac{30}{10}}$.
- [ ] $1{,}5$
  Du har delt skalaverdiene, $\frac{90}{60}$. Forholdet mellom intensitetene avhenger av differansen: $10^{\frac{90 - 60}{10}}$.
- [ ] $3$
  $3$ er eksponenten. Forholdet er $10^3 = 1000$.

### flervalg-5
- regel: ph

Konsentrasjonen av hydrogenioner er $c = 2 \cdot 10^{-4}$ mol per liter. Hva er pH, avrundet til to desimaler?

- [x] $3{,}70$
  Riktig. $\text{pH} = -\lg\left(2 \cdot 10^{-4}\right) = -\left(\lg 2 - 4\right) = 4 - \lg 2 \approx 3{,}70$.
- [ ] $-3{,}70$
  Du har glemt minustegnet i $\text{pH} = -\lg c$. pH er positiv for slike små konsentrasjoner.
- [ ] $4{,}30$
  Fortegnsfeil. $\lg\left(2 \cdot 10^{-4}\right) = \lg 2 - 4$, så $\text{pH} = 4 - \lg 2$, ikke $4 + \lg 2$.
- [ ] $8$
  Du har ganget $2$ med $4$. Produktregelen gir en sum: $\lg\left(2 \cdot 10^{-4}\right) = \lg 2 + \lg 10^{-4}$.

### flervalg-6
- regel: ph

pH i en løsning synker fra 5 til 3. Hva skjer med konsentrasjonen $c$?

- [x] Den blir 100 ganger så stor.
  Riktig. $\frac{10^{-3}}{10^{-5}} = 10^2 = 100$. Lavere pH betyr høyere konsentrasjon.
- [ ] Den blir 100 ganger så liten.
  Du har snudd retningen. Lavere pH betyr en surere løsning og høyere konsentrasjon.
- [ ] Den blir 2 ganger så stor.
  $2$ er forskjellen i pH. Hvert steg ned gir faktor 10, så to steg gir $10^2 = 100$.
- [ ] Den blir $\frac{5}{3}$ ganger så stor.
  Du har delt pH-verdiene. Forholdet mellom konsentrasjonene er $10^{5 - 3}$.

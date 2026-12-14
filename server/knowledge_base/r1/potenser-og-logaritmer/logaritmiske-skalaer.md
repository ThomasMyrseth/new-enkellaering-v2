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

## Øvingsoppgaver
### oving-5: pH og konsentrasjon
- nivå: lett

#### a)
pH-verdien i en løsning synker fra 6 til 4. Hvor mange ganger så stor blir konsentrasjonen $c$ av hydrogenioner?

##### Hint
Bruk $c = 10^{-\text{pH}}$ for begge verdiene og del.

##### Løsning
$$\frac{10^{-4}}{10^{-6}} = 10^{2} = 100$$
Konsentrasjonen blir 100 ganger så stor.

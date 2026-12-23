---
tittel: Sinus-, cosinus- og arealsetningen
rekkefølge: 2
video-sinussetningen: https://www.youtube.com/watch?v=2eHAqCeJX1g
video-cosinussetningen: https://www.youtube.com/watch?v=9iXow24ax2U
---
I en vilkårlig trekant $ABC$ står siden $a$ motsatt vinkel $A$, $b$ motsatt $B$ og $c$ motsatt $C$. Tre setninger lar oss regne ut sider, vinkler og areal uten rett vinkel.

## Regler
- **Arealsetningen** (to sider og vinkelen mellom): $$T = \frac{1}{2} \cdot b \cdot c \cdot \sin A$$

  Arealet av en trekant er grunnlinje ganger høyde delt på 2. Arealsetningen gir arealet når du kjenner to sider og vinkelen mellom dem. Velg siden $c$ som grunnlinje. Høyden fra $C$ ned på $c$ er $h = b \cdot \sin A$, så $T = \frac{1}{2} \cdot c \cdot b \cdot \sin A$.

  Setningen gjelder også for stumpe vinkler, fordi $\sin(180^\circ - A) = \sin A$.

  Eksempel: $b = 6$, $c = 10$ og $A = 150^\circ$:

  $$T = \frac{1}{2} \cdot 6 \cdot 10 \cdot \sin 150^\circ = 30 \cdot \frac{1}{2} = 15$$

  Du kan også bruke setningen baklengs. Kjenner du arealet, den ene siden og vinkelen, kan du finne den andre siden.

  Vanlig feil: å bruke en vinkel som ikke ligger mellom de to sidene. Med sidene $b$ og $c$ må du bruke vinkelen $A$.
- **Sinussetningen**: $$\frac{\sin A}{a} = \frac{\sin B}{b} = \frac{\sin C}{c}$$

  I en trekant er forholdet mellom sinus til en vinkel og siden motsatt vinkelen det samme for alle tre vinklene. Store vinkler står derfor motsatt lange sider.

  Hvorfor: Arealet kan skrives med hver av de tre vinklene:

  $$T = \frac{1}{2} bc \sin A = \frac{1}{2} ac \sin B = \frac{1}{2} ab \sin C$$

  Del alle tre uttrykkene på $\frac{1}{2} abc$. Da står sinussetningen der.

  Bruk den når du kjenner en side og vinkelen motsatt den, og i tillegg en annen side eller vinkel.

  Eksempel: $A = 30^\circ$, $B = 45^\circ$ og $a = 4$. Da er

  $$\frac{b}{\sin 45^\circ} = \frac{4}{\sin 30^\circ} \;\Rightarrow\; b = \frac{4 \cdot \frac{\sqrt{2}}{2}}{\frac{1}{2}} = 4\sqrt{2}$$

  Vanlig feil: å sette sammen en side og en vinkel som ikke står motsatt hverandre. $a$ hører til $A$, $b$ til $B$ og $c$ til $C$.
- **Cosinussetningen**: $$a^2 = b^2 + c^2 - 2bc \cdot \cos A$$

  Cosinussetningen er Pytagoras' setning med et ekstra ledd for vinkler som ikke er rette. Den kobler de tre sidene og én vinkel. Vinkelen $A$ står motsatt siden $a$ på venstre side. Er $A$ spiss, er $\cos A > 0$, og $a$ blir kortere enn i en rettvinklet trekant. Er $A$ stump, er $\cos A < 0$, og $a$ blir lengre.

  Bruk den når du kjenner to sider og vinkelen mellom dem og skal finne den tredje siden. Bruk den også når du kjenner alle tre sidene og skal finne en vinkel.

  Eksempel: Finn vinkelen $A$ når $a = 7$, $b = 5$ og $c = 8$:

  $$49 = 25 + 64 - 2 \cdot 5 \cdot 8 \cdot \cos A \;\Leftrightarrow\; 80 \cos A = 40 \;\Leftrightarrow\; \cos A = \frac{1}{2}$$

  Altså er $A = 60^\circ$.

  Vanlig feil: å regne ut $b^2 + c^2 - 2bc$ først og så gange med $\cos A$. Regn ut $2bc \cdot \cos A$ for seg, og trekk det fra $b^2 + c^2$.

## Nøkkelpunkter
- Velg setning ut fra hva du kjenner: to sider og vinkelen mellom gir cosinus- eller arealsetningen. En side og to vinkler gir sinussetningen. Tre sider gir cosinussetningen for en vinkel.

  Hver setning trenger bestemte opplysninger. Sjekk hva du kjenner før du velger.

  To sider og vinkelen mellom: Cosinussetningen gir den tredje siden, og arealsetningen gir arealet. En side og to vinkler: Finn den tredje vinkelen med vinkelsummen $180^\circ$, og bruk sinussetningen. To sider og en vinkel som ikke ligger mellom dem: Bruk sinussetningen, men den kan gi to løsninger. Tre sider: Bruk cosinussetningen, og løs for $\cos A$.

  Eksempel: Du kjenner $a = 10$, $A = 40^\circ$ og $B = 60^\circ$, og skal finne $c$. Først er $C = 180^\circ - 40^\circ - 60^\circ = 80^\circ$. Sinussetningen gir

  $$c = \frac{10 \cdot \sin 80^\circ}{\sin 40^\circ} \approx 15{,}3$$

  Vanlig feil: å bruke cosinussetningen når du mangler vinkelen mellom de to sidene. Da får du to ukjente i samme likning.
- Når $A = 90^\circ$, er $\cos A = 0$, og cosinussetningen blir Pytagoras' setning.

  $\cos 90^\circ = 0$, så leddet $2bc \cdot \cos A$ forsvinner når $A = 90^\circ$. Da står det $a^2 = b^2 + c^2$. Det er Pytagoras, med $a$ som hypotenus, fordi $a$ står motsatt den rette vinkelen. Cosinussetningen er altså Pytagoras utvidet til alle trekanter.

  Bruk dette som en kontroll når du skal huske formelen.

  Eksempel: $b = 6$, $c = 8$ og $A = 90^\circ$:

  $$a^2 = 36 + 64 - 2 \cdot 6 \cdot 8 \cdot 0 = 100 \;\Rightarrow\; a = 10$$

  Med $A = 60^\circ$ blir $a^2 = 100 - 48 = 52$, så $a \approx 7{,}2$. Med $A = 120^\circ$ blir $a^2 = 100 + 48 = 148$, så $a \approx 12{,}2$.

  Vanlig feil: å tro at leddet $-2bc \cdot \cos A$ alltid gjør siden kortere. For stumpe vinkler er $\cos A < 0$, og siden blir lengre enn i den rettvinklede trekanten.
- Begrunnelsen for arealsetningen: høyden fra $C$ ned på $c$ er $h = b \cdot \sin A$, og arealet er $\frac{1}{2} \cdot c \cdot h$. Sinussetningen følger av å skrive arealet på tre måter.

  Arealsetningen er ikke en ny formel. Den er grunnlinje ganger høyde delt på 2, der høyden er regnet ut med sinus.

  Slik viser du det: Tegn trekanten $ABC$ og høyden $h$ fra $C$ ned på $c = AB$. Da får du en rettvinklet trekant med hypotenus $b = AC$. I den er $h$ motstående katet til $A$:

  $$\sin A = \frac{h}{b} \;\Rightarrow\; h = b \cdot \sin A$$

  Arealet blir $T = \frac{1}{2} \cdot c \cdot h = \frac{1}{2} \cdot b \cdot c \cdot \sin A$.

  For sinussetningen skriver du arealet med hver av de tre vinklene og setter uttrykkene like. Når du deler alle på $\frac{1}{2}abc$, får du $\frac{\sin A}{a} = \frac{\sin B}{b} = \frac{\sin C}{c}$.

  Eksempel: Med $b = 4$ og $A = 30^\circ$ er høyden $h = 4 \cdot \frac{1}{2} = 2$. Med $c = 7$ er arealet $\frac{1}{2} \cdot 7 \cdot 2 = 7$.

  Vanlig feil: å bruke $c$ som hypotenus i den lille trekanten. Hypotenusen er siden fra $A$ til $C$, altså $b$.
- Sinussetningen kan gi to mulige vinkler, se [sammensatte problemer](kb:1t/trigonometri/sammensatte-problemer).

  Når du bruker sinussetningen til å finne en vinkel, får du $\sin B$. Men to vinkler mellom $0^\circ$ og $180^\circ$ har samme sinus: $v$ og $180^\circ - v$. Kalkulatoren gir bare den spisse, $v$. Om den stumpe også passer, avhenger av trekanten. Passer begge, finnes det to ulike trekanter.

  Fremgangsmåte: Regn ut $v$. Sjekk om $A + (180^\circ - v) < 180^\circ$. Er det sant, er det to løsninger.

  Eksempel: $A = 30^\circ$, $a = 5$ og $b = 8$. Da er

  $$\sin B = \frac{8 \cdot \sin 30^\circ}{5} = 0{,}8$$

  Det gir $B \approx 53{,}1^\circ$ eller $B \approx 126{,}9^\circ$. Siden $30^\circ + 126{,}9^\circ < 180^\circ$, er begge mulige.

  Vanlig feil: å bare ta med vinkelen fra kalkulatoren.
- Se figuren [Cosinussetningen og arealsetningen](kb:1t/trigonometri/figur/trekant-trigonometri) for hvordan $a$ og arealet endrer seg med vinkelen $A$.

  Figuren viser trekanten $ABC$ med sidene $b = AC$ og $c = AB$ og vinkelen $A$ mellom dem. Du endrer $b$, $c$ og $A$ med glidebrytere. Under figuren står $a^2$ fra cosinussetningen, siden $a = BC$ og arealet fra arealsetningen.

  Slik bruker du den:

  1. Start med $b = 6$, $c = 8$ og $A = 60^\circ$. Da er $a^2 = 52$, $a \approx 7{,}2$ og arealet omtrent $20{,}8$.
  2. Sett $A = 90^\circ$. Nå er $a = 10$, og cosinussetningen er blitt Pytagoras. Arealet er $24$, det største mulige med disse sidene, fordi $\sin 90^\circ = 1$.
  3. Sett $A = 120^\circ$. Siden blir lengre, $a \approx 12{,}2$, fordi $\cos 120^\circ < 0$. Arealet er igjen omtrent $20{,}8$, fordi $\sin 120^\circ = \sin 60^\circ$.

  Poenget: $a$ vokser hele tiden når $A$ øker. Arealet er størst ved $90^\circ$ og like stort for $A$ og $180^\circ - A$.

  Vanlig feil: å tro at arealet fortsetter å øke når vinkelen blir større enn $90^\circ$.

## Eksamensoppgaver
### eksamen-5: Eksakt sinusverdi, areal og cosinussetningen
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 5
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: arealsetningen, cosinussetningen

#### a)
En likesidet trekant har sider med lengde 4. Høyden deler den i to like rettvinklede trekanter. Bruk dette til å vise at $\sin 30^\circ = \cos 60^\circ = \frac{1}{2}$.

##### Hint
I hver halvdel er hypotenusen 4, og den korteste kateten er halve grunnlinjen. Hvilken vinkel står motsatt den korteste kateten?

##### Løsning
Hver halvdel har vinklene $30^\circ$, $60^\circ$ og $90^\circ$, hypotenus 4 og korteste katet 2. Den korteste kateten står motsatt $30^\circ$ og ligger inntil $60^\circ$:
$$\sin 30^\circ = \frac{2}{4} = \frac{1}{2}, \qquad \cos 60^\circ = \frac{2}{4} = \frac{1}{2}$$

##### Svar
tekst

#### b)
I trekant $ABC$ er $AB = 8$, $AC = 5$ og $\angle A = 30^\circ$. Bestem arealet av trekanten.

##### Hint
Bruk arealsetningen med vinkelen mellom de to kjente sidene.

##### Løsning
$$T = \frac{1}{2} \cdot 8 \cdot 5 \cdot \sin 30^\circ = 20 \cdot \frac{1}{2} = 10$$

##### Svar
tall: 10

#### c)
I trekant $PQR$ er $PQ = 5$, $PR = 8$ og $\angle P = 60^\circ$. Bestem lengden av siden $QR$.

##### Hint
Bruk cosinussetningen. $\cos 60^\circ = \frac{1}{2}$.

##### Løsning
$$QR^2 = 5^2 + 8^2 - 2 \cdot 5 \cdot 8 \cdot \cos 60^\circ = 25 + 64 - 40 = 49$$
$$QR = 7$$

##### Svar
tall: 7

### eksamen-6: Sider ut fra areal og en stump vinkel
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 2
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING
- regel: arealsetningen, cosinussetningen

#### a)
I trekant $ABC$ er $AB = 6$, $\angle A = 120^\circ$ og arealet $9\sqrt{3}$. Bestem lengdene av $AC$ og $BC$ eksakt.

##### Hint
Bruk arealsetningen for å finne $AC$, og cosinussetningen for $BC$. $\sin 120^\circ = \frac{\sqrt{3}}{2}$ og $\cos 120^\circ = -\frac{1}{2}$.

##### Løsning
$$\frac{1}{2} \cdot 6 \cdot AC \cdot \frac{\sqrt{3}}{2} = 9\sqrt{3} \quad\Rightarrow\quad \frac{3\sqrt{3}}{2} \cdot AC = 9\sqrt{3} \quad\Rightarrow\quad AC = 6$$
$$BC^2 = 6^2 + 6^2 - 2 \cdot 6 \cdot 6 \cdot \left(-\frac{1}{2}\right) = 36 + 36 + 36 = 108$$
$$BC = \sqrt{108} = 6\sqrt{3}$$

##### Svar
[AC] tall: 6
[BC] uttrykk: 6sqrt(3)

## Øvingsoppgaver
### oving-2: Bruk sinussetningen
- nivå: middels
- regel: sinussetningen

#### a)
I trekant $ABC$ er $\angle A = 40^\circ$, $\angle B = 75^\circ$ og $a = 8$. Finn $b$ og $\angle C$.

##### Hint
Vinkelsummen er $180^\circ$. Bruk $\frac{b}{\sin B} = \frac{a}{\sin A}$.

##### Løsning
$$\angle C = 180^\circ - 40^\circ - 75^\circ = 65^\circ$$
$$b = \frac{8 \cdot \sin 75^\circ}{\sin 40^\circ} \approx 12{,}0$$

##### Svar
[b] tall: 12,0 ± 0,1
[vinkel C] tall: 65

### oving-3: Begrunn arealsetningen
- nivå: middels
- regel: arealsetningen

#### a)
Tegn en trekant $ABC$ med spiss vinkel $A$, og la $h$ være høyden fra $C$ ned på siden $c = AB$. Vis at arealet er $T = \frac{1}{2} \cdot b \cdot c \cdot \sin A$.

##### Hint
Høyden deler trekanten slik at det blir en rettvinklet trekant med hypotenus $b = AC$.

##### Løsning
I den rettvinklede trekanten med hypotenus $AC = b$ er $h$ motstående katet til $A$:
$$\sin A = \frac{h}{b} \quad\Rightarrow\quad h = b \cdot \sin A$$
Arealet av en trekant er grunnlinje ganger høyde delt på 2:
$$T = \frac{1}{2} \cdot c \cdot h = \frac{1}{2} \cdot b \cdot c \cdot \sin A$$

##### Svar
tekst

## Flervalg
### flervalg-1
- regel: arealsetningen

En trekant har sidene 5 og 8, og vinkelen mellom dem er $150^\circ$. Hva er arealet?

- [x] $10$
  Riktig. $T = \frac{1}{2} \cdot 5 \cdot 8 \cdot \sin 150^\circ = 20 \cdot \frac{1}{2} = 10$, fordi $\sin 150^\circ = \sin 30^\circ = \frac{1}{2}$.
- [ ] $20$
  Du har glemt faktoren $\frac{1}{2}$. Arealet er grunnlinje ganger høyde delt på 2: $\frac{1}{2} \cdot 5 \cdot 8 \cdot \frac{1}{2} = 10$.
- [ ] $-10$
  Du har regnet $\sin 150^\circ = -\frac{1}{2}$. Sinus er positiv for stumpe vinkler, og et areal kan aldri være negativt.
- [ ] $-10\sqrt{3}$
  Du har brukt $\cos 150^\circ = -\frac{\sqrt{3}}{2}$. Arealsetningen bruker sinus: $\frac{1}{2} \cdot 5 \cdot 8 \cdot \sin 150^\circ = 10$.

### flervalg-2
- regel: arealsetningen

I trekant $ABC$ er arealet 12, $AC = 4$ og $\angle A = 30^\circ$. Hvor lang er $AB$?

- [x] $AB = 12$
  Riktig. $\frac{1}{2} \cdot 4 \cdot AB \cdot \sin 30^\circ = 12$ gir $AB = 12$, fordi $\frac{1}{2} \cdot 4 \cdot \frac{1}{2} = 1$.
- [ ] $AB = 6$
  Du har glemt faktoren $\frac{1}{2}$ i arealsetningen. Da får du $4 \cdot AB \cdot \frac{1}{2} = 12$, men det riktige er $\frac{1}{2} \cdot 4 \cdot AB \cdot \frac{1}{2} = 12$.
- [ ] $AB = 4\sqrt{3}$
  Du har brukt $\cos 30^\circ = \frac{\sqrt{3}}{2}$ i stedet for $\sin 30^\circ = \frac{1}{2}$.
- [ ] $AB = 3$
  Du har delt arealet på $AC$ uten å ta med $\frac{1}{2}$ og $\sin 30^\circ$. Sett opp hele arealsetningen og løs for $AB$.

### flervalg-3
- regel: sinussetningen

I trekant $ABC$ er $\angle A = 30^\circ$, $\angle B = 45^\circ$ og $a = 6$. Hvor lang er $b$?

- [x] $b = 6\sqrt{2}$
  Riktig. $\frac{b}{\sin 45^\circ} = \frac{6}{\sin 30^\circ}$ gir $b = \frac{6 \cdot \frac{\sqrt{2}}{2}}{\frac{1}{2}} = 6\sqrt{2}$.
- [ ] $b = 3\sqrt{2}$
  Du har satt $b$ sammen med $\sin A$ og $a$ sammen med $\sin B$. $b$ hører til $B$: $\frac{b}{\sin B} = \frac{a}{\sin A}$.
- [ ] $b = 2\sqrt{6}$
  Du har brukt $\cos 30^\circ = \frac{\sqrt{3}}{2}$ i stedet for $\sin 30^\circ = \frac{1}{2}$ i nevneren.
- [ ] $b = 3\sqrt{6} + 3\sqrt{2}$
  Det er siden $c$, motsatt $\angle C = 105^\circ$. Spørsmålet gjelder $b$, som står motsatt $\angle B = 45^\circ$.

### flervalg-4
- regel: sinussetningen

I trekant $ABC$ er $\angle A = 40^\circ$, $\angle C = 75^\circ$ og $a = 8$. Hvilken likning gir siden $c$?

- [x] $\frac{c}{\sin 75^\circ} = \frac{8}{\sin 40^\circ}$
  Riktig. $c$ står motsatt $C = 75^\circ$, og $a = 8$ står motsatt $A = 40^\circ$. Det gir $c = \frac{8 \cdot \sin 75^\circ}{\sin 40^\circ} \approx 12{,}0$.
- [ ] $\frac{c}{\sin 40^\circ} = \frac{8}{\sin 75^\circ}$
  Du har byttet om vinklene. Hver side skal stå sammen med vinkelen motsatt seg: $c$ med $C$ og $a$ med $A$.
- [ ] $\frac{c}{\sin 65^\circ} = \frac{8}{\sin 40^\circ}$
  $65^\circ$ er vinkel $B$, som står motsatt $b$. Siden $c$ hører til $C = 75^\circ$.
- [ ] $\frac{c}{\sin 75^\circ} = \frac{8}{\sin 65^\circ}$
  $a = 8$ står motsatt $A = 40^\circ$, ikke motsatt $B = 65^\circ$.

### flervalg-5
- regel: cosinussetningen

I trekant $ABC$ er $b = 3$, $c = 5$ og $\angle A = 60^\circ$. Hvor lang er $a$?

- [x] $a = \sqrt{19}$
  Riktig. $a^2 = 9 + 25 - 2 \cdot 3 \cdot 5 \cdot \frac{1}{2} = 34 - 15 = 19$, så $a = \sqrt{19} \approx 4{,}36$.
- [ ] $a = \sqrt{2}$
  Du har regnet $(b^2 + c^2 - 2bc) \cdot \cos A = (34 - 30) \cdot \frac{1}{2} = 2$. Regn ut $2bc \cdot \cos A = 15$ for seg, og trekk det fra $b^2 + c^2 = 34$.
- [ ] $a = 7$
  Du har lagt til $2bc \cdot \cos A$ i stedet for å trekke det fra. $34 + 15 = 49$ ville passet for $A = 120^\circ$, der $\cos A = -\frac{1}{2}$.
- [ ] $a = 19$
  $19$ er $a^2$. Ta kvadratroten til slutt: $a = \sqrt{19}$.

### flervalg-6
- regel: cosinussetningen

En trekant har sidene $a = 7$, $b = 3$ og $c = 5$. Hvor stor er vinkel $A$?

- [x] $A = 120^\circ$
  Riktig. $49 = 9 + 25 - 30 \cos A$ gir $30 \cos A = -15$, så $\cos A = -\frac{1}{2}$ og $A = 120^\circ$.
- [ ] $A = 60^\circ$
  Du har mistet fortegnet. $49 - 34 = 15 = -30 \cos A$, så $\cos A = -\frac{1}{2}$. Vinkelen er stump, fordi $a$ er lengre enn i en rettvinklet trekant.
- [ ] $A = 180^\circ$
  Du har glemt 2-tallet i $2bc$. Da får du $49 = 34 - 15 \cos A$ og $\cos A = -1$. Med $2bc = 30$ blir $\cos A = -\frac{1}{2}$.
- [ ] Det finnes ingen slik trekant.
  Du har regnet $(b^2 + c^2 - 2bc) \cdot \cos A = 4 \cos A = 49$, som gir $\cos A > 1$. Regn ut $2bc \cdot \cos A$ for seg: $49 = 34 - 30 \cos A$.

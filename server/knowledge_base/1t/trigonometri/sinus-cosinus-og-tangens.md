---
tittel: Sinus, cosinus og tangens
rekkefølge: 1
---
I en rettvinklet trekant er sinus, cosinus og tangens forhold mellom sidene. I enhetssirkelen er cosinus og sinus koordinatene til punktet på sirkelen, og da gir definisjonene mening også for vinkler over $90^\circ$.

## Regler
- **Rettvinklet trekant** (vinkel $v$, hypotenus $c$): $$\sin v = \frac{\text{motstående katet}}{c}, \qquad \cos v = \frac{\text{hosliggende katet}}{c}, \qquad \tan v = \frac{\text{motstående katet}}{\text{hosliggende katet}}$$

  I en rettvinklet trekant er hypotenusen $c$ siden motsatt den rette vinkelen, og den er alltid lengst. For en spiss vinkel $v$ er motstående katet siden rett overfor $v$, og hosliggende katet er kateten som ligger inntil $v$. Sinus, cosinus og tangens er forholdene mellom disse sidene. Forholdene avhenger bare av vinkelen, ikke av hvor stor trekanten er, fordi formlike trekanter har samme forhold mellom sidene.

  Bruk dem til å finne en side når du kjenner en vinkel og en side, eller en vinkel når du kjenner to sider.

  Eksempel: En stige på 6 m står mot en vegg og danner $60^\circ$ med bakken. Høyden der stigen treffer veggen, er motstående katet til vinkelen:

  $$h = 6 \cdot \sin 60^\circ = 6 \cdot \frac{\sqrt{3}}{2} = 3\sqrt{3} \approx 5{,}2 \text{ m}$$

  Vanlig feil: å bytte om motstående og hosliggende katet. Hvilken katet som er motstående, avhenger av hvilken vinkel du ser fra.
- **Enhetssirkelen** (punktet $P$ på sirkelen med radius 1): $$P = (\cos v, \sin v), \qquad \tan v = \frac{\sin v}{\cos v}$$

  Enhetssirkelen har sentrum i origo og radius 1. Vinkelen $v$ måles fra den positive $x$-aksen mot klokka. Punktet $P$ der vinkelbeinet treffer sirkelen, har koordinatene $(\cos v, \sin v)$. For spisse vinkler stemmer det med trekantdefinisjonen. Trekanten fra origo til $P$ og ned til $x$-aksen har hypotenus 1, så katetene er $\cos v$ og $\sin v$. Men enhetssirkelen gir mening også for vinkler over $90^\circ$.

  $\tan v = \frac{\sin v}{\cos v}$ er stigningstallet til linjen fra origo gjennom $P$.

  Eksempel: For $v = 120^\circ$ ligger $P$ i andre kvadrant. Punktet er speilbildet av punktet for $60^\circ$ om $y$-aksen:

  $$P = \left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$$

  Altså er $\cos 120^\circ = -\frac{1}{2}$, $\sin 120^\circ = \frac{\sqrt{3}}{2}$ og $\tan 120^\circ = -\sqrt{3}$.

  Vanlig feil: å bytte om koordinatene. Cosinus er $x$-koordinaten, og sinus er $y$-koordinaten.
- **Den trigonometriske identiteten**: $$(\sin v)^2 + (\cos v)^2 = 1$$

  Punktet $(\cos v, \sin v)$ ligger på enhetssirkelen, så avstanden til origo er 1. Pytagoras gir $x^2 + y^2 = 1$ for alle punkter på sirkelen. Setter du inn koordinatene, får du identiteten. Den gjelder for alle vinkler.

  Bruk den til å finne $\cos v$ når du kjenner $\sin v$, eller omvendt.

  Eksempel: $v$ er en spiss vinkel med $\sin v = \frac{3}{5}$. Da er

  $$(\cos v)^2 = 1 - \frac{9}{25} = \frac{16}{25}$$

  Siden $v$ er spiss, er $\cos v$ positiv, så $\cos v = \frac{4}{5}$.

  Vanlig feil: å glemme fortegnet. Er $v$ stump, er $\cos v = -\frac{4}{5}$. En annen feil er å tro at $\sin v + \cos v = 1$.
- **Supplementvinkler**: $$\sin(180^\circ - v) = \sin v, \qquad \cos(180^\circ - v) = -\cos v$$

  $v$ og $180^\circ - v$ kalles supplementvinkler, fordi summen er $180^\circ$. I enhetssirkelen ligger punktene for de to vinklene speilvendt om $y$-aksen. Speilingen beholder $y$-koordinaten og bytter fortegn på $x$-koordinaten. Derfor har vinklene samme sinus, men motsatt cosinus.

  Bruk regelen til å finne eksakte verdier for stumpe vinkler. Den forklarer også hvorfor sinussetningen kan gi to vinkler.

  Eksempel:

  $$\sin 150^\circ = \sin 30^\circ = \frac{1}{2}, \qquad \cos 150^\circ = -\cos 30^\circ = -\frac{\sqrt{3}}{2}$$

  En trekant med sidene 4 og 6 og vinkelen $150^\circ$ mellom dem har derfor arealet $\frac{1}{2} \cdot 4 \cdot 6 \cdot \frac{1}{2} = 6$, akkurat som med $30^\circ$.

  Vanlig feil: å bruke $\cos(180^\circ - v) = \cos v$. Cosinus bytter fortegn.
- **Eksakte verdier**: $$\sin 30^\circ = \frac{1}{2}, \qquad \cos 30^\circ = \frac{\sqrt{3}}{2}, \qquad \sin 45^\circ = \cos 45^\circ = \frac{\sqrt{2}}{2}$$

  Disse verdiene skal du kunne uten kalkulator. De kommer fra to trekanter du kan tegne selv. En halv likesidet trekant med side 2 har sidene 1, $\sqrt{3}$ og 2. Et halvt kvadrat med side 1 har sidene 1, 1 og $\sqrt{2}$.

  Med de samme trekantene finner du de andre verdiene: $\sin 60^\circ = \frac{\sqrt{3}}{2}$, $\cos 60^\circ = \frac{1}{2}$, $\tan 30^\circ = \frac{\sqrt{3}}{3}$, $\tan 45^\circ = 1$ og $\tan 60^\circ = \sqrt{3}$.

  Eksempel: En trekant har sidene 6 og 8 og vinkelen $45^\circ$ mellom dem. Arealet er

  $$T = \frac{1}{2} \cdot 6 \cdot 8 \cdot \sin 45^\circ = 24 \cdot \frac{\sqrt{2}}{2} = 12\sqrt{2}$$

  Vanlig feil: å bytte om $\sin 30^\circ$ og $\cos 30^\circ$. $30^\circ$ er den minste vinkelen, så den står motsatt den korteste siden. Derfor er $\sin 30^\circ = \frac{1}{2}$, den minste verdien.

## Nøkkelpunkter
- De eksakte verdiene kommer fra en halv likesidet trekant (30°, 60°, 90°) og et halvt kvadrat (45°, 45°, 90°). Elevene bør kunne tegne dem.

  Du trenger ikke pugge tabellen hvis du kan tegne to trekanter.

  Halv likesidet trekant: Tegn en likesidet trekant med side 2. Alle vinklene er $60^\circ$. Høyden deler den i to rettvinklede trekanter med vinklene $30^\circ$, $60^\circ$ og $90^\circ$. Hypotenusen er 2, og den korteste kateten er 1. Pytagoras gir den andre kateten, $\sqrt{4 - 1} = \sqrt{3}$.

  Halvt kvadrat: Tegn et kvadrat med side 1, og del det langs diagonalen. Du får en trekant med vinklene $45^\circ$, $45^\circ$ og $90^\circ$. Diagonalen er $\sqrt{1 + 1} = \sqrt{2}$.

  Les av forholdene:

  $$\sin 30^\circ = \frac{1}{2}, \qquad \cos 30^\circ = \frac{\sqrt{3}}{2}, \qquad \sin 45^\circ = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$$

  Eksempel: $\tan 60^\circ$ er motstående katet $\sqrt{3}$ delt på hosliggende katet $1$, altså $\sqrt{3}$.

  Vanlig feil: å sette den lengste kateten motsatt $30^\circ$. Den korteste siden står alltid motsatt den minste vinkelen.
- $\tan v > 1$ betyr at motstående katet er lengre enn hosliggende, altså $v > 45^\circ$ for spisse vinkler.

  $\tan v$ er motstående katet delt på hosliggende katet. Brøken er større enn 1 når telleren er større enn nevneren, altså når motstående katet er lengst. Ved $45^\circ$ er katetene like lange, og $\tan 45^\circ = 1$. Blir $v$ større, blir motstående katet lengre og hosliggende kortere. For spisse vinkler er derfor $\tan v > 1$ nøyaktig når $v > 45^\circ$.

  Bruk dette til å svare på spørsmål om tangens uten kalkulator.

  Eksempel: Er $\tan 50^\circ > 1$? Ja, fordi $50^\circ > 45^\circ$. Det ser du også i enhetssirkelen. For $50^\circ$ ligger punktet høyere enn det ligger langt ut, så $\sin 50^\circ > \cos 50^\circ$ og

  $$\tan 50^\circ = \frac{\sin 50^\circ}{\cos 50^\circ} > 1$$

  Vanlig feil: å tro at $\tan v$, som sinus og cosinus, aldri er større enn 1. $\tan v$ blir så stor du vil når $v$ nærmer seg $90^\circ$.
- I enhetssirkelen er cosinus negativ i andre kvadrant ($90^\circ < v < 180^\circ$), mens sinus er positiv.

  I andre kvadrant, mellom $90^\circ$ og $180^\circ$, ligger punktet på enhetssirkelen til venstre for $y$-aksen og over $x$-aksen. $x$-koordinaten er negativ, og $y$-koordinaten er positiv. Siden $P = (\cos v, \sin v)$, er $\cos v < 0$ og $\sin v > 0$. Da er også $\tan v < 0$.

  Dette betyr mye i trekanter, fordi en stump vinkel gir negativ cosinus. I cosinussetningen blir leddet $-2bc \cdot \cos A$ da positivt, og siden $a$ blir lengre.

  Eksempel: $\cos 120^\circ = -\frac{1}{2}$. Med $b = 3$, $c = 5$ og $A = 120^\circ$ er

  $$a^2 = 9 + 25 - 2 \cdot 3 \cdot 5 \cdot \left(-\frac{1}{2}\right) = 34 + 15 = 49$$

  så $a = 7$.

  Vanlig feil: å glemme minustegnet i $\cos 120^\circ$. Da får du $a^2 = 19$, og siden blir for kort.
- Sjekk at kalkulatoren står i grader.

  Kalkulatorer og digitale verktøy kan regne vinkler i grader eller i radianer. I 1T bruker du grader. Står verktøyet i radianer, tolker det $30$ som 30 radianer, som er en helt annen vinkel. Svaret blir feil uten at du får noen feilmelding.

  Slik sjekker du innstillingen: Regn ut $\sin 30$. Får du $0{,}5$, står verktøyet i grader. Får du omtrent $-0{,}988$, står det i radianer.

  I GeoGebra skriver du gradtegnet, for eksempel `sin(30°)`. Uten gradtegn regner GeoGebra i radianer.

  Vanlig feil: å stole på et svar som ikke passer med figuren. En vinkel i en trekant ligger alltid mellom $0^\circ$ og $180^\circ$, og sinus til den er positiv. Får du noe annet, sjekk innstillingen.

## Eksamensoppgaver
### eksamen-1: Vis den trigonometriske identiteten
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 1
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING
- regel: rettvinklet-trekant, den-trigonometriske-identiteten

#### a)
En rettvinklet trekant har sidene 5, 12 og 13. Vinkelen $u$ ligger mellom siden 12 og hypotenusen. Vis at $(\sin u)^2 + (\cos u)^2 = 1$.

##### Hint
Bestem $\sin u$ og $\cos u$ som brøker først.

##### Løsning
Motstående katet er 5 og hosliggende er 12:
$$\sin u = \frac{5}{13}, \qquad \cos u = \frac{12}{13}$$
$$(\sin u)^2 + (\cos u)^2 = \frac{25}{169} + \frac{144}{169} = \frac{169}{169} = 1$$

##### Svar
tekst

### eksamen-2: Produktet av to tangenser
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING
- regel: rettvinklet-trekant

#### a)
En rettvinklet trekant har katetene 9 og 12 og hypotenusen 15. De spisse vinklene er $u$ (motstående katet 9) og $v$ (motstående katet 12). Vis at $\tan u \cdot \tan v = 1$.

##### Hint
Den motstående kateten til $u$ er den hosliggende til $v$.

##### Løsning
$$\tan u \cdot \tan v = \frac{9}{12} \cdot \frac{12}{9} = 1$$

##### Svar
tekst

#### b)
Avgjør om påstanden gjelder for alle rettvinklede trekanter med spisse vinkler $u$ og $v$.

##### Hint
Kall katetene $a$ og $b$.

##### Løsning
Med katetene $a$ (motstående til $u$) og $b$ (motstående til $v$) er
$$\tan u \cdot \tan v = \frac{a}{b} \cdot \frac{b}{a} = 1$$
Påstanden gjelder for alle rettvinklede trekanter.

##### Svar
tekst

### eksamen-3: Tangens i enhetssirkelen
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING
- regel: enhetssirkelen, supplementvinkler

#### a)
Punktet $P(0{,}82;\ 0{,}57)$ ligger på enhetssirkelen, og linjen fra origo til $P$ danner vinkelen $35^\circ$ med $x$-aksen. Er $\tan 35^\circ > 1$? Begrunn svaret.

##### Hint
$\tan v = \frac{\sin v}{\cos v}$, og koordinatene til $P$ er $(\cos 35^\circ, \sin 35^\circ)$.

##### Løsning
$$\tan 35^\circ = \frac{0{,}57}{0{,}82}$$
Telleren er mindre enn nevneren, så $\tan 35^\circ < 1$. Svaret er nei.

##### Svar
tekst

#### b)
Er $\tan 145^\circ > 0$? Begrunn svaret.

##### Hint
Hvor på enhetssirkelen ligger punktet for $145^\circ = 180^\circ - 35^\circ$?

##### Løsning
Punktet for $145^\circ$ er speilbildet av $P$ om $y$-aksen: $(-0{,}82;\ 0{,}57)$.
$$\tan 145^\circ = \frac{0{,}57}{-0{,}82} < 0$$
Svaret er nei.

##### Svar
tekst

### eksamen-4: Sjekk en formel med en 30-60-90-trekant
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING
- regel: eksakte-verdier

#### a)
Kari har funnet formelen $\cos(2u) = (\cos u)^2 - (\sin u)^2$. Bruk en trekant med vinklene $30^\circ$, $60^\circ$ og $90^\circ$ og sidene $1$, $\sqrt{3}$ og $2$ til å vise at formelen stemmer for $u = 30^\circ$.

##### Hint
Les av $\cos 30^\circ$, $\sin 30^\circ$ og $\cos 60^\circ$ i trekanten.

##### Løsning
$$\cos 30^\circ = \frac{\sqrt{3}}{2}, \qquad \sin 30^\circ = \frac{1}{2}, \qquad \cos 60^\circ = \frac{1}{2}$$
$$(\cos 30^\circ)^2 - (\sin 30^\circ)^2 = \frac{3}{4} - \frac{1}{4} = \frac{1}{2} = \cos 60^\circ$$
Formelen stemmer for $u = 30^\circ$.

##### Svar
tekst

## Øvingsoppgaver
### oving-1: Katetene i en 30-60-90-trekant
- nivå: lett
- regel: rettvinklet-trekant, eksakte-verdier

#### a)
En rettvinklet trekant har hypotenus 10 og en vinkel på $30^\circ$. Finn lengden av katetene eksakt.

##### Hint
Kateten motstående til $30^\circ$ er $10 \cdot \sin 30^\circ$.

##### Løsning
$$10 \cdot \sin 30^\circ = 10 \cdot \frac{1}{2} = 5, \qquad 10 \cdot \cos 30^\circ = 10 \cdot \frac{\sqrt{3}}{2} = 5\sqrt{3}$$

##### Svar
[korteste katet] tall: 5
[lengste katet] uttrykk: 5sqrt(3)

## Flervalg
### flervalg-1
- regel: rettvinklet-trekant

En rettvinklet trekant har katetene 5 og 12 og hypotenusen 13. Vinkelen $v$ står motsatt kateten 5. Hva er $\cos v$?

- [x] $\cos v = \frac{12}{13}$
  Riktig. Kateten 12 ligger inntil $v$, så $\cos v = \frac{\text{hosliggende katet}}{\text{hypotenus}} = \frac{12}{13}$.
- [ ] $\cos v = \frac{5}{13}$
  Du har byttet om motstående og hosliggende katet. $\frac{5}{13}$ er $\sin v$, fordi 5 står motsatt $v$.
- [ ] $\cos v = \frac{12}{5}$
  Du har delt hosliggende katet på motstående katet. Cosinus deler på hypotenusen: $\frac{12}{13}$.
- [ ] $\cos v = \frac{5}{12}$
  Det er $\tan v$, motstående delt på hosliggende. Cosinus er hosliggende delt på hypotenusen: $\frac{12}{13}$.

### flervalg-2
- regel: rettvinklet-trekant, eksakte-verdier

En stige på 8 m står mot en vegg og danner $60^\circ$ med bakken. Hvor høyt opp på veggen når stigen?

- [x] $4\sqrt{3}$ m
  Riktig. Høyden er motstående katet til $60^\circ$, og stigen er hypotenusen: $h = 8 \cdot \sin 60^\circ = 8 \cdot \frac{\sqrt{3}}{2} = 4\sqrt{3} \approx 6{,}9$ m.
- [ ] $4$ m
  Du har brukt $\cos 60^\circ$. Det gir avstanden fra veggen langs bakken, som er hosliggende katet. Høyden står motsatt vinkelen: $8 \cdot \sin 60^\circ = 4\sqrt{3}$.
- [ ] $8\sqrt{3}$ m
  Du har brukt $\tan 60^\circ$. Tangens deler to kateter på hverandre, men her kjenner du hypotenusen. Bruk sinus: $8 \cdot \sin 60^\circ = 4\sqrt{3}$.
- [ ] $\frac{16\sqrt{3}}{3}$ m
  Du har delt på $\sin 60^\circ$ i stedet for å gange. $\sin 60^\circ = \frac{h}{8}$ gir $h = 8 \cdot \sin 60^\circ = 4\sqrt{3}$. Høyden kan ikke være lengre enn stigen.

### flervalg-3
- regel: enhetssirkelen, eksakte-verdier

Hva er koordinatene til punktet $P$ på enhetssirkelen for vinkelen $150^\circ$?

- [x] $P = \left(-\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$
  Riktig. $P$ er speilbildet av punktet for $30^\circ$, $\left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$, om $y$-aksen. $x$-koordinaten $\cos 150^\circ$ blir negativ, og $y$-koordinaten $\sin 150^\circ$ er den samme.
- [ ] $P = \left(\frac{1}{2}, -\frac{\sqrt{3}}{2}\right)$
  Du har byttet om koordinatene. Cosinus er $x$-koordinaten og sinus er $y$-koordinaten: $P = (\cos 150^\circ, \sin 150^\circ) = \left(-\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$.
- [ ] $P = \left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$
  Det er punktet for $30^\circ$. $150^\circ$ ligger i andre kvadrant, der $x$-koordinaten er negativ.
- [ ] $P = \left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$
  Det er punktet for $120^\circ$. Du har byttet om verdiene for $30^\circ$: $\sin 30^\circ = \frac{1}{2}$ og $\cos 30^\circ = \frac{\sqrt{3}}{2}$.

### flervalg-4
- regel: den-trigonometriske-identiteten

$v$ er en stump vinkel med $\sin v = \frac{5}{13}$. Hva er $\cos v$?

- [x] $\cos v = -\frac{12}{13}$
  Riktig. $(\cos v)^2 = 1 - \frac{25}{169} = \frac{144}{169}$, så $\cos v = \pm \frac{12}{13}$. Vinkelen er stump, så cosinus er negativ.
- [ ] $\cos v = \frac{12}{13}$
  Du har glemt fortegnet. For en stump vinkel ligger punktet i andre kvadrant, der cosinus er negativ.
- [ ] $\cos v = \frac{8}{13}$
  Du har brukt $\sin v + \cos v = 1$. Identiteten gjelder kvadratene: $(\sin v)^2 + (\cos v)^2 = 1$.
- [ ] $\cos v = -\frac{144}{169}$
  Du har funnet $(\cos v)^2 = \frac{144}{169}$, men ikke tatt kvadratroten. $\cos v = -\sqrt{\frac{144}{169}} = -\frac{12}{13}$.

### flervalg-5
- regel: supplementvinkler

Det er oppgitt at $\sin 40^\circ \approx 0{,}643$ og $\cos 40^\circ \approx 0{,}766$. Hva er $\sin 140^\circ$ og $\cos 140^\circ$?

- [x] $\sin 140^\circ \approx 0{,}643$ og $\cos 140^\circ \approx -0{,}766$
  Riktig. $140^\circ = 180^\circ - 40^\circ$. Supplementvinkler har samme sinus og motsatt cosinus.
- [ ] $\sin 140^\circ \approx 0{,}643$ og $\cos 140^\circ \approx 0{,}766$
  Du har brukt $\cos(180^\circ - v) = \cos v$. Cosinus bytter fortegn: $\cos 140^\circ = -\cos 40^\circ \approx -0{,}766$.
- [ ] $\sin 140^\circ \approx -0{,}643$ og $\cos 140^\circ \approx -0{,}766$
  Sinus bytter ikke fortegn. Punktet for $140^\circ$ ligger over $x$-aksen, så $\sin 140^\circ = \sin 40^\circ \approx 0{,}643$.
- [ ] $\sin 140^\circ \approx 0{,}766$ og $\cos 140^\circ \approx -0{,}643$
  Du har byttet om sinus og cosinus. Speilingen om $y$-aksen beholder $y$-koordinaten, så $\sin 140^\circ = \sin 40^\circ \approx 0{,}643$.

### flervalg-6
- regel: eksakte-verdier

En trekant har sidene 6 og 8, og vinkelen mellom dem er $30^\circ$. Hva er det eksakte arealet?

- [x] $12$
  Riktig. $T = \frac{1}{2} \cdot 6 \cdot 8 \cdot \sin 30^\circ = 24 \cdot \frac{1}{2} = 12$.
- [ ] $12\sqrt{3}$
  Du har byttet om $\sin 30^\circ$ og $\cos 30^\circ$. $\sin 30^\circ = \frac{1}{2}$ er den minste verdien, fordi $30^\circ$ står motsatt den korteste siden.
- [ ] $12\sqrt{2}$
  Du har brukt verdien for $45^\circ$. $\sin 30^\circ = \frac{1}{2}$, ikke $\frac{\sqrt{2}}{2}$.
- [ ] $24$
  Du har glemt faktoren $\frac{1}{2}$ i arealsetningen. $T = \frac{1}{2} \cdot 6 \cdot 8 \cdot \frac{1}{2} = 12$.

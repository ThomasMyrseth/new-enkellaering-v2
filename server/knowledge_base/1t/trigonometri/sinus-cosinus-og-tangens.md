---
tittel: Sinus, cosinus og tangens
rekkefølge: 1
---
I en rettvinklet trekant er sinus, cosinus og tangens forhold mellom sidene. I enhetssirkelen er cosinus og sinus koordinatene til punktet på sirkelen, og da gir definisjonene mening også for vinkler over $90^\circ$.

## Regler
- **Rettvinklet trekant** (vinkel $v$, hypotenus $c$): $$\sin v = \frac{\text{motstående katet}}{c}, \qquad \cos v = \frac{\text{hosliggende katet}}{c}, \qquad \tan v = \frac{\text{motstående katet}}{\text{hosliggende katet}}$$
- **Enhetssirkelen** (punktet $P$ på sirkelen med radius 1): $$P = (\cos v, \sin v), \qquad \tan v = \frac{\sin v}{\cos v}$$
- **Den trigonometriske identiteten**: $$(\sin v)^2 + (\cos v)^2 = 1$$
- **Supplementvinkler**: $$\sin(180^\circ - v) = \sin v, \qquad \cos(180^\circ - v) = -\cos v$$
- **Eksakte verdier**: $$\sin 30^\circ = \frac{1}{2}, \qquad \cos 30^\circ = \frac{\sqrt{3}}{2}, \qquad \sin 45^\circ = \cos 45^\circ = \frac{\sqrt{2}}{2}$$

## Nøkkelpunkter
- De eksakte verdiene kommer fra en halv likesidet trekant (30°, 60°, 90°) og et halvt kvadrat (45°, 45°, 90°). Elevene bør kunne tegne dem.
- $\tan v > 1$ betyr at motstående katet er lengre enn hosliggende, altså $v > 45^\circ$ for spisse vinkler.
- I enhetssirkelen er cosinus negativ i andre kvadrant ($90^\circ < v < 180^\circ$), mens sinus er positiv.
- Sjekk at kalkulatoren står i grader.

## Eksamensoppgaver
### eksamen-1: Vis den trigonometriske identiteten
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 1
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En rettvinklet trekant har sidene 5, 12 og 13. Vinkelen $u$ ligger mellom siden 12 og hypotenusen. Vis at $(\sin u)^2 + (\cos u)^2 = 1$.

##### Hint
Bestem $\sin u$ og $\cos u$ som brøker først.

##### Løsning
Motstående katet er 5 og hosliggende er 12:
$$\sin u = \frac{5}{13}, \qquad \cos u = \frac{12}{13}$$
$$(\sin u)^2 + (\cos u)^2 = \frac{25}{169} + \frac{144}{169} = \frac{169}{169} = 1$$

### eksamen-2: Produktet av to tangenser
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En rettvinklet trekant har katetene 9 og 12 og hypotenusen 15. De spisse vinklene er $u$ (motstående katet 9) og $v$ (motstående katet 12). Vis at $\tan u \cdot \tan v = 1$.

##### Hint
Den motstående kateten til $u$ er den hosliggende til $v$.

##### Løsning
$$\tan u \cdot \tan v = \frac{9}{12} \cdot \frac{12}{9} = 1$$

#### b)
Avgjør om påstanden gjelder for alle rettvinklede trekanter med spisse vinkler $u$ og $v$.

##### Hint
Kall katetene $a$ og $b$.

##### Løsning
Med katetene $a$ (motstående til $u$) og $b$ (motstående til $v$) er
$$\tan u \cdot \tan v = \frac{a}{b} \cdot \frac{b}{a} = 1$$
Påstanden gjelder for alle rettvinklede trekanter.

### eksamen-3: Tangens i enhetssirkelen
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Punktet $P(0{,}82;\ 0{,}57)$ ligger på enhetssirkelen, og linjen fra origo til $P$ danner vinkelen $35^\circ$ med $x$-aksen. Er $\tan 35^\circ > 1$? Begrunn svaret.

##### Hint
$\tan v = \frac{\sin v}{\cos v}$, og koordinatene til $P$ er $(\cos 35^\circ, \sin 35^\circ)$.

##### Løsning
$$\tan 35^\circ = \frac{0{,}57}{0{,}82}$$
Telleren er mindre enn nevneren, så $\tan 35^\circ < 1$. Svaret er nei.

#### b)
Er $\tan 145^\circ > 0$? Begrunn svaret.

##### Hint
Hvor på enhetssirkelen ligger punktet for $145^\circ = 180^\circ - 35^\circ$?

##### Løsning
Punktet for $145^\circ$ er speilbildet av $P$ om $y$-aksen: $(-0{,}82;\ 0{,}57)$.
$$\tan 145^\circ = \frac{0{,}57}{-0{,}82} < 0$$
Svaret er nei.

### eksamen-4: Sjekk en formel med en 30-60-90-trekant
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Kari har funnet formelen $\cos(2u) = (\cos u)^2 - (\sin u)^2$. Bruk en trekant med vinklene $30^\circ$, $60^\circ$ og $90^\circ$ og sidene $1$, $\sqrt{3}$ og $2$ til å vise at formelen stemmer for $u = 30^\circ$.

##### Hint
Les av $\cos 30^\circ$, $\sin 30^\circ$ og $\cos 60^\circ$ i trekanten.

##### Løsning
$$\cos 30^\circ = \frac{\sqrt{3}}{2}, \qquad \sin 30^\circ = \frac{1}{2}, \qquad \cos 60^\circ = \frac{1}{2}$$
$$(\cos 30^\circ)^2 - (\sin 30^\circ)^2 = \frac{3}{4} - \frac{1}{4} = \frac{1}{2} = \cos 60^\circ$$
Formelen stemmer for $u = 30^\circ$.

## Øvingsoppgaver
### oving-1: Katetene i en 30-60-90-trekant
- nivå: lett

#### a)
En rettvinklet trekant har hypotenus 10 og en vinkel på $30^\circ$. Finn lengden av katetene eksakt.

##### Hint
Kateten motstående til $30^\circ$ er $10 \cdot \sin 30^\circ$.

##### Løsning
$$10 \cdot \sin 30^\circ = 10 \cdot \frac{1}{2} = 5, \qquad 10 \cdot \cos 30^\circ = 10 \cdot \frac{\sqrt{3}}{2} = 5\sqrt{3}$$

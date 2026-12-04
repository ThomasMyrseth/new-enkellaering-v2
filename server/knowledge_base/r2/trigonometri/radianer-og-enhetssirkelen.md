---
tittel: Radianer og enhetssirkelen
rekkefølge: 1
---
En vinkel i radianer er buelengden delt på radien. På enhetssirkelen er punktet for vinkelen $v$ lik $(\cos v, \sin v)$, og det gir definisjonene og de viktigste identitetene.

## Regler
- **Radianer** (bue $b$, radius $r$): $$v = \frac{b}{r} \qquad 180^{\circ} = \pi$$
- **Enhetssirkelen**: $$P = (\cos v, \sin v) \qquad \tan v = \frac{\sin v}{\cos v}$$
- **Den trigonometriske identiteten**: $$\sin^2 v + \cos^2 v = 1$$
- **Eksakte verdier**: $$\sin\frac{\pi}{6} = \frac{1}{2} \qquad \sin\frac{\pi}{4} = \frac{\sqrt{2}}{2} \qquad \sin\frac{\pi}{3} = \frac{\sqrt{3}}{2}$$

## Nøkkelpunkter
- Fra grader til radianer: gang med $\frac{\pi}{180}$. Fra radianer til grader: gang med $\frac{180}{\pi}$.
- Fortegnet til $\sin v$ og $\cos v$ avhenger av kvadranten. I 4. kvadrant er $\cos v > 0$ og $\sin v < 0$.
- Kjenner du én verdi, finner du de andre med $\sin^2 v + \cos^2 v = 1$. Velg fortegn ut fra kvadranten.
- Se figuren [Enhetssirkelen](kb:r2/trigonometri/figur/enhetssirkelen) for sammenhengen mellom vinkelen og koordinatene.

## Eksamensoppgaver
### eksamen-1: Buelengde og eksakte verdier
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 7
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING

#### a)
I en sirkel med radius 5 har en sentralvinkel $v$ buelengden 8. Hvor stor er $v$ i radianer og i grader?

##### Hint
$v = \frac{b}{r}$, og $\pi$ radianer er $180^{\circ}$.

##### Løsning
$$v = \frac{8}{5} \text{ radianer} \qquad v = \frac{8}{5} \cdot \frac{180^{\circ}}{\pi} = \frac{288^{\circ}}{\pi} \approx 91{,}7^{\circ}$$

#### b)
Om vinkelen $u$ vet vi at $u \in \left\langle 0, \frac{\pi}{2} \right\rangle$ og $\tan u = 3$. Bestem de eksakte verdiene til $\sin u$ og $\cos u$.

##### Hint
$\sin u = 3\cos u$. Sett inn i $\sin^2 u + \cos^2 u = 1$.

##### Løsning
$$9\cos^2 u + \cos^2 u = 1 \quad\Rightarrow\quad \cos^2 u = \frac{1}{10}$$
$u$ ligger i 1. kvadrant, så begge er positive:
$$\cos u = \frac{1}{\sqrt{10}} = \frac{\sqrt{10}}{10} \qquad \sin u = 3\cos u = \frac{3\sqrt{10}}{10}$$

## Øvingsoppgaver
### oving-1: Grader og radianer
- nivå: lett

#### a)
Gjør om $150^{\circ}$ til radianer og $\frac{7\pi}{4}$ til grader.

##### Hint
Gang med $\frac{\pi}{180}$ eller med $\frac{180}{\pi}$.

##### Løsning
$$150^{\circ} = 150 \cdot \frac{\pi}{180} = \frac{5\pi}{6} \qquad \frac{7\pi}{4} = \frac{7 \cdot 180^{\circ}}{4} = 315^{\circ}$$

### oving-2: Vinkel i fjerde kvadrant
- nivå: middels

#### a)
$\cos v = \frac{3}{4}$, og $v$ ligger i 4. kvadrant. Bestem $\sin v$ og $\tan v$ eksakt.

##### Hint
Bruk $\sin^2 v + \cos^2 v = 1$. Hvilket fortegn har $\sin v$ i 4. kvadrant?

##### Løsning
$$\sin^2 v = 1 - \frac{9}{16} = \frac{7}{16}$$
I 4. kvadrant er $\sin v < 0$:
$$\sin v = -\frac{\sqrt{7}}{4} \qquad \tan v = \frac{-\frac{\sqrt{7}}{4}}{\frac{3}{4}} = -\frac{\sqrt{7}}{3}$$

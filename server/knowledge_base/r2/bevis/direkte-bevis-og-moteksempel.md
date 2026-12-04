---
tittel: Direkte bevis og moteksempel
rekkefølge: 2
---
Et direkte bevis starter med det som er gitt og kommer fram til påstanden med gyldige steg. Eksempler kan aldri bevise en generell påstand, men ett moteksempel er nok til å motbevise den.

## Regler
- **Direkte bevis**: $$\text{antakelse} \Rightarrow \text{steg 1} \Rightarrow \dots \Rightarrow \text{påstand}$$
- **Moteksempel**: $$\text{ett tilfelle der påstanden ikke stemmer} \Rightarrow \text{påstanden er usann}$$
- **Nyttig regel for vektorer**: $$(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q}) = |\vec{p}|^2 - |\vec{q}|^2$$

## Nøkkelpunkter
- Bruk generelle symboler, ikke konkrete tall: et partall er $2m$, et oddetall er $2m + 1$.
- Et bevis med ett eller flere eksempler er ikke et bevis. Det viser bare at påstanden stemmer i de tilfellene.
- I vektorbevis: skriv lengder som skalarprodukter, $|\vec{p}|^2 = \vec{p} \cdot \vec{p}$, og bruk regnereglene.
- Forklar de bærende ideene med ord: hvorfor virker hvert steg?

## Eksamensoppgaver
### eksamen-2: Et ugyldig bevis med vektorer
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 8
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING

#### a)
**Påstand:** Dersom $|\vec{p}| = |\vec{q}|$, er $\vec{p} + \vec{q}$ ortogonal på $\vec{p} - \vec{q}$.

En elev skriver: «Vi tar $\vec{p} = [3, 4, 0]$ og $\vec{q} = [0, 0, 5]$. Begge har lengde 5. Da er $\vec{p} + \vec{q} = [3, 4, 5]$ og $\vec{p} - \vec{q} = [3, 4, -5]$, og skalarproduktet er $9 + 16 - 25 = 0$. Altså er påstanden riktig.»

Forklar hvorfor dette ikke er et gyldig bevis.

##### Hint
Hvor mange tilfeller har eleven sjekket?

##### Løsning
Eleven har bare vist at påstanden stemmer for ett bestemt par vektorer. Påstanden handler om alle par med samme lengde. Et eksempel kan ikke vise at noe alltid gjelder.

#### b)
Bevis påstanden ved hjelp av vektorregning.

##### Hint
Gang ut $(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q})$ og bruk at $\vec{p} \cdot \vec{q} = \vec{q} \cdot \vec{p}$.

##### Løsning
$$(\vec{p} + \vec{q}) \cdot (\vec{p} - \vec{q}) = \vec{p} \cdot \vec{p} - \vec{p} \cdot \vec{q} + \vec{q} \cdot \vec{p} - \vec{q} \cdot \vec{q} = |\vec{p}|^2 - |\vec{q}|^2$$
Når $|\vec{p}| = |\vec{q}|$, er dette $0$. Skalarproduktet er null, så vektorene er ortogonale (når ingen av dem er nullvektoren).

## Øvingsoppgaver
### oving-3: Sum av to oddetall
- nivå: lett

#### a)
Bevis at summen av to oddetall alltid er et partall.

##### Hint
Skriv oddetallene som $2m + 1$ og $2n + 1$ der $m$ og $n$ er heltall.

##### Løsning
$$(2m + 1) + (2n + 1) = 2m + 2n + 2 = 2(m + n + 1)$$
Summen er 2 ganger et heltall, altså et partall.

### oving-4: Finn et moteksempel
- nivå: middels

#### a)
**Påstand:** $n^2 + n + 41$ er et primtall for alle naturlige tall $n$. Vis at påstanden er usann.

##### Hint
Prøv en $n$ som gjør at alle leddene har en felles faktor 41.

##### Løsning
For $n = 40$ er
$$40^2 + 40 + 41 = 40(40 + 1) + 41 = 41 \cdot 40 + 41 = 41^2 = 1681$$
1681 er delelig med 41, så det er ikke et primtall. Ett moteksempel er nok: påstanden er usann.

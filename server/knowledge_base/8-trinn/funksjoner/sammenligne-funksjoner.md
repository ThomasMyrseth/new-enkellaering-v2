---
tittel: Sammenligne funksjoner
rekkefølge: 3
---
Når to funksjoner beskriver hvert sitt tilbud eller hver sin plan, kan vi sammenligne dem med tabell, graf og regning. Skjæringspunktet viser hvor de bytter om på hvem som er størst.

## Regler
- **Skjæringspunkt** (der funksjonene har samme verdi): $$f(x) = g(x)$$
- **Hvem er størst?** (der grafen til $f$ ligger over grafen til $g$): $$f(x) > g(x)$$
- **Proporsjonal funksjon** (grafen går gjennom origo): $$f(x) = ax$$

## Nøkkelpunkter
- Tegn begge grafene i samme koordinatsystem og les av skjæringspunktet.
- Kontroller skjæringspunktet ved regning: sett $f(x) = g(x)$ og løs ligningen.
- I en tabell ser du skjæringen der verdiene bytter om på hvem som er størst.
- Ikke alle funksjoner er lineære. En funksjon som dobles for hvert steg, vokser sakte først og så svært raskt.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Sykkelutleie
- nivå: middels

#### a)
Utleier A tar 100 kr i fastpris og 40 kr per time. Utleier B tar 60 kr per time uten fastpris. Skriv et uttrykk for prisen hos hver utleier når du leier i $x$ timer.

##### Hint
Fastprisen er konstantleddet, og prisen per time er stigningstallet.

##### Løsning
$$A(x) = 100 + 40x \qquad B(x) = 60x$$

#### b)
Når koster de like mye? Hvem er billigst hvis du leier i 3 timer?

##### Hint
Løs $A(x) = B(x)$. Regn så ut $A(3)$ og $B(3)$.

##### Løsning
$$100 + 40x = 60x \;\Rightarrow\; 100 = 20x \;\Rightarrow\; x = 5$$
De koster like mye ved 5 timer. For 3 timer er $A(3) = 220$ og $B(3) = 180$, så B er billigst. For mer enn 5 timer er A billigst.

### oving-6: Lineær eller dobling?
- nivå: vanskelig

#### a)
Du kan velge mellom to tilbud i en sommerjobb.

- Tilbud A: 100 kr hver dag. Etter $x$ dager har du $A(x) = 100x$ kroner.
- Tilbud B: 1 kr første dag, og deretter dobbelt så mye hver dag som dagen før. Etter $x$ dager har du til sammen $B(x) = 2^x - 1$ kroner.

Lag en tabell for $x = 2, 4, 6, 8, 10$.

##### Hint
Regn ut $2^x$ først, og trekk fra 1.

##### Løsning
| $x$ | $2$ | $4$ | $6$ | $8$ | $10$ |
|---|---|---|---|---|---|
| $A(x)$ | $200$ | $400$ | $600$ | $800$ | $1000$ |
| $B(x)$ | $3$ | $15$ | $63$ | $255$ | $1023$ |

#### b)
Fra hvilken dag har du tjent mest med tilbud B? Beskriv forskjellen på de to grafene.

##### Hint
Sammenlign $A(9)$ og $B(9)$.

##### Løsning
$A(9) = 900$ og $B(9) = 2^9 - 1 = 511$, så A er best etter 9 dager. $A(10) = 1000$ og $B(10) = 1023$, så fra dag 10 har B gitt mest.
Grafen til A er en rett linje som stiger like mye hver dag. Grafen til B ligger lavt i starten, men krummer oppover og blir stadig brattere fordi tillegget dobles hver dag.

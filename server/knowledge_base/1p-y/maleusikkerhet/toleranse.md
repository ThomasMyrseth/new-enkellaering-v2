---
tittel: Toleranse og passninger
rekkefølge: 2
---
Toleransen er hvor mye et mål kan avvike fra det nominelle målet og fortsatt godkjennes. Når en aksel skal passe i et hull, avgjør toleransene hvor stor klaring det blir.

## Regler
- **Mål med toleranse** (nominelt mål $N$, øvre avvik $o$, nedre avvik $u$): $$N^{+o}_{-u}$$
- **Største og minste tillatte mål**: $$\text{maks} = N + o \qquad \text{min} = N - u$$
- **Toleransevidde**: $$T = \text{maks} - \text{min}$$
- **Klaring i en passning**: $$\text{minste klaring} = \text{minste hull} - \text{største aksel} \qquad \text{største klaring} = \text{største hull} - \text{minste aksel}$$
- **Toleranse for flere deler etter hverandre**: $$T_{\text{sum}} = T_1 + T_2 + \ldots + T_n$$

## Nøkkelpunkter
- Avvikene kan begge være negative, for eksempel $25^{-0{,}02}_{-0{,}05}$ mm. Da er hele toleranseområdet under det nominelle målet.
- Negativ klaring betyr at delene må presses sammen (presspasning).
- Når mange deler legges etter hverandre, legges toleransene sammen. Det kan gi for stort avvik selv om hver del er godkjent.
- Kontroller med målinger: ligger målt verdi mellom min og maks, er delen godkjent.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Aksel i et hull
- nivå: middels

#### a)
En aksel har målet $25^{-0{,}02}_{-0{,}05}$ mm, og hullet den skal stå i har målet $25^{+0{,}03}_{0}$ mm. Finn minste og største klaring.

##### Hint
Finn største og minste mål for både aksel og hull først.

##### Løsning
Aksel: maks $24{,}98$ mm, min $24{,}95$ mm. Hull: maks $25{,}03$ mm, min $25{,}00$ mm.
$$\text{minste klaring} = 25{,}00 - 24{,}98 = 0{,}02 \text{ mm}$$
$$\text{største klaring} = 25{,}03 - 24{,}95 = 0{,}08 \text{ mm}$$

### oving-4: Tre deler stablet
- nivå: vanskelig

#### a)
Tre deler stables oppå hverandre. Målene er $12 \pm 0{,}1$ mm, $25 \pm 0{,}2$ mm og $8 \pm 0{,}05$ mm. Den samlede høyden skal være $45 \pm 0{,}3$ mm. Er det sikkert at stabelen alltid blir godkjent?

##### Hint
Legg sammen de nominelle målene og de absolutte usikkerhetene.

##### Løsning
$$12 + 25 + 8 = 45 \qquad 0{,}1 + 0{,}2 + 0{,}05 = 0{,}35$$
Stabelen kan bli $45 \pm 0{,}35$ mm, altså mellom $44{,}65$ og $45{,}35$ mm. Kravet er mellom $44{,}70$ og $45{,}30$ mm. I verste fall blir stabelen ikke godkjent, så toleransene på delene må strammes inn, for eksempel på den midterste delen.

---
tittel: Toleranse og passninger
rekkefølge: 2
---
Toleransen er hvor mye et mål kan avvike fra det nominelle målet og fortsatt godkjennes. Når en aksel skal passe i et hull, avgjør toleransene hvor stor klaring det blir.

## Regler
- **Mål med toleranse** (nominelt mål $N$, øvre avvik $o$, nedre avvik $u$): $$N^{+o}_{-u}$$

  Ingen del kan lages helt nøyaktig. På en teknisk tegning står derfor et mål med toleranse. Det nominelle målet $N$ er målet delen er tegnet med. Det øvre avviket $o$ står oppe til høyre og sier hvor mye større delen kan være. Det nedre avviket $u$ står nede til høyre og sier hvor mye mindre den kan være.

  Eksempel: Et hull har målet $10^{+0{,}2}_{-0{,}1}$ mm. Det nominelle målet er 10 mm. Hullet kan være opptil 0,2 mm større og opptil 0,1 mm mindre.

  Vanlig feil: å lese de to avvikene som like store. Avviket over og under kan være forskjellige.
- **Største og minste tillatte mål**: $$\text{maks} = N + o \qquad \text{min} = N - u$$

  Det største tillatte målet får du ved å legge det øvre avviket til det nominelle målet. Det minste tillatte målet får du ved å trekke fra det nedre avviket. Alle mål fra min til maks er godkjent.

  Eksempel: Hullet $10^{+0{,}2}_{-0{,}1}$ mm har

  $$\text{maks} = 10 + 0{,}2 = 10{,}2 \text{ mm} \qquad \text{min} = 10 - 0{,}1 = 9{,}9 \text{ mm}$$

  Tips: les fortegnet slik det står på tegningen, og legg det til $N$. Står det $-0{,}1$, blir det $10 + (-0{,}1) = 9{,}9$.

  Vanlig feil: å trekke fra et avvik som allerede har minus foran, to ganger, og få $10 + 0{,}1$.
- **Toleransevidde**: $$T = \text{maks} - \text{min}$$

  Toleransevidden $T$ er bredden på området av godkjente mål. Den er alltid positiv. En liten toleransevidde betyr strenge krav. Det gjør delen dyrere å lage, fordi maskinene må være mer nøyaktige.

  Eksempel: Hullet $10^{+0{,}2}_{-0{,}1}$ mm har maks 10,2 mm og min 9,9 mm.

  $$T = 10{,}2 - 9{,}9 = 0{,}3 \text{ mm}$$

  Når avvikene står som $+o$ og $-u$, er toleransevidden det samme som $o + u$, her $0{,}2 + 0{,}1 = 0{,}3$ mm.

  Vanlig feil: å svare med bare det ene avviket.
- **Klaring i en passning**: $$\text{minste klaring} = \text{minste hull} - \text{største aksel} \qquad \text{største klaring} = \text{største hull} - \text{minste aksel}$$

  Klaringen er hvor mye større hullet er enn akselen. Den bestemmer om akselen sitter løst eller stramt. Både hull og aksel varierer innenfor toleransene sine. Den trangeste passningen får du når hullet er minst og akselen størst. Den løseste får du når hullet er størst og akselen minst.

  Eksempel: Et hull har målet $20^{+0{,}05}_{0}$ mm, altså 20,00 til 20,05 mm. Akselen har målet $20^{-0{,}02}_{-0{,}06}$ mm, altså 19,94 til 19,98 mm.

  $$\text{minste klaring} = 20{,}00 - 19{,}98 = 0{,}02 \text{ mm} \qquad \text{største klaring} = 20{,}05 - 19{,}94 = 0{,}11 \text{ mm}$$

  Vanlig feil: å bruke største hull minus største aksel. Da får du verken den minste eller den største klaringen.
- **Toleranse for flere deler etter hverandre**: $$T_{\text{sum}} = T_1 + T_2 + \ldots + T_n$$

  Når flere deler legges etter hverandre eller stables, legges også toleransene sammen. I verste fall er alle delene på sitt største mål, eller alle på sitt minste. Da blir avviket for hele stabelen summen av avvikene.

  Eksempel: Fire plater er $5 \pm 0{,}1$ mm hver. Hver plate har toleransevidde 0,2 mm. Stablet blir de $20 \pm 0{,}4$ mm.

  $$T_{\text{sum}} = 0{,}2 + 0{,}2 + 0{,}2 + 0{,}2 = 0{,}8 \text{ mm}$$

  Sjekk: $20{,}4 - 19{,}6 = 0{,}8$ mm.

  Vanlig feil: å tro at feilene jevner seg ut. De kan gjøre det, men du må regne med verste fall.

## Nøkkelpunkter
- Avvikene kan begge være negative, for eksempel $25^{-0{,}02}_{-0{,}05}$ mm. Da er hele toleranseområdet under det nominelle målet.

  Det øvre avviket trenger ikke å være positivt. Er begge avvikene negative, er selv det største tillatte målet mindre enn $N$. Det brukes ofte på aksler, slik at de alltid blir litt mindre enn et hull med samme nominelle mål. Da får de plass.

  Legg hvert avvik til $N$ med fortegnet slik det står. For $25^{-0{,}02}_{-0{,}05}$ mm blir

  $$\text{maks} = 25 - 0{,}02 = 24{,}98 \text{ mm} \qquad \text{min} = 25 - 0{,}05 = 24{,}95 \text{ mm}$$

  Eksempel: En aksel har målet $40^{-0{,}03}_{-0{,}08}$ mm. Den kan være fra 39,92 mm til 39,97 mm.

  Vanlig feil: å lese det øvre avviket som $+0{,}02$ fordi det står øverst. Fortegnet gjelder alltid.
- Negativ klaring betyr at delene må presses sammen (presspasning).

  Klaringen er hullet minus akselen. Er akselen større enn hullet, blir klaringen negativ. Da går ikke akselen inn av seg selv. Den må presses inn, eller hullet må varmes opp så det utvider seg. Slik får du en del som sitter helt fast uten skruer.

  Eksempel: Et hull har målet $30^{+0{,}02}_{0}$ mm, altså 30,00 til 30,02 mm. Akselen har målet $30^{+0{,}06}_{+0{,}04}$ mm, altså 30,04 til 30,06 mm.

  $$\text{største klaring} = 30{,}02 - 30{,}04 = -0{,}02 \text{ mm} \qquad \text{minste klaring} = 30{,}00 - 30{,}06 = -0{,}06 \text{ mm}$$

  Begge er negative, så det blir alltid en presspasning.

  Er den største klaringen positiv og den minste negativ, kan det bli både klaring og press, avhengig av de faktiske målene.
- Når mange deler legges etter hverandre, legges toleransene sammen. Det kan gi for stort avvik selv om hver del er godkjent.

  Hver del kan være godkjent for seg. Men når mange deler havner i samme ende av toleransen, hoper avvikene seg opp. Sjekk derfor alltid hele sammenstillingen, ikke bare hver del.

  Eksempel: En kjøkkenmontør setter fem skap på $600 \pm 1$ mm etter hverandre. Til sammen blir det $3000 \pm 5$ mm. Åpningen i veggen er 3003 mm. I verste fall blir skapene 3005 mm, og da får de ikke plass.

  Løsningen kan være å stramme inn toleransen på hver del, eller å planlegge med en tilpasningslist.
- Kontroller med målinger: ligger målt verdi mellom min og maks, er delen godkjent.

  Når en del er laget, måler du den og sammenligner med toleransen. Regn ut min og maks først. Ligger det målte målet mellom dem, er delen godkjent. Ligger det utenfor, må delen kasseres eller bearbeides på nytt.

  Eksempel: En aksel skal ha målet $25^{-0{,}02}_{-0{,}05}$ mm, altså 24,95 til 24,98 mm.
  - Du måler 24,96 mm. Det ligger mellom min og maks, så akselen er godkjent.
  - Du måler 24,99 mm. Det er over 24,98 mm, så akselen er for tykk.

  Husk at måleverktøyet må være mer nøyaktig enn toleransevidden. Et verktøy som måler med $\pm 1$ mm, kan ikke kontrollere en toleranse på 0,03 mm.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Aksel i et hull
- nivå: middels
- regel: storste-og-minste-tillatte-mal, klaring-i-en-passning

#### a)
En aksel har målet $25^{-0{,}02}_{-0{,}05}$ mm, og hullet den skal stå i har målet $25^{+0{,}03}_{0}$ mm. Finn minste og største klaring.

##### Hint
Finn største og minste mål for både aksel og hull først.

##### Løsning
Aksel: maks $24{,}98$ mm, min $24{,}95$ mm. Hull: maks $25{,}03$ mm, min $25{,}00$ mm.
$$\text{minste klaring} = 25{,}00 - 24{,}98 = 0{,}02 \text{ mm}$$
$$\text{største klaring} = 25{,}03 - 24{,}95 = 0{,}08 \text{ mm}$$

##### Svar
[minste klaring (mm)] tall: 0,02
[største klaring (mm)] tall: 0,08

### oving-4: Tre deler stablet
- nivå: vanskelig
- regel: toleranse-for-flere-deler-etter-hverandre

#### a)
Tre deler stables oppå hverandre. Målene er $12 \pm 0{,}1$ mm, $25 \pm 0{,}2$ mm og $8 \pm 0{,}05$ mm. Den samlede høyden skal være $45 \pm 0{,}3$ mm. Er det sikkert at stabelen alltid blir godkjent?

##### Hint
Legg sammen de nominelle målene og de absolutte usikkerhetene.

##### Løsning
$$12 + 25 + 8 = 45 \qquad 0{,}1 + 0{,}2 + 0{,}05 = 0{,}35$$
Stabelen kan bli $45 \pm 0{,}35$ mm, altså mellom $44{,}65$ og $45{,}35$ mm. Kravet er mellom $44{,}70$ og $45{,}30$ mm. I verste fall blir stabelen ikke godkjent, så toleransene på delene må strammes inn, for eksempel på den midterste delen.

## Flervalg
### flervalg-1
- regel: mal-med-toleranse

Hva betyr målet $40^{+0{,}1}_{-0{,}3}$ mm på en teknisk tegning?

- [x] Delen er tegnet med 40 mm og kan være opptil 0,1 mm større og opptil 0,3 mm mindre.
  Riktig. 40 mm er det nominelle målet. Det øvre avviket står oppe, og det nedre står nede. Godkjente mål er fra 39,7 mm til 40,1 mm.
- [ ] Delen er tegnet med 40 mm og kan være opptil 0,3 mm større og opptil 0,1 mm mindre.
  Du har byttet om avvikene. Det øvre avviket, $+0{,}1$, sier hvor mye større delen kan være.
- [ ] Delen er tegnet med 40 mm og kan avvike 0,1 mm begge veier.
  Du har lest de to avvikene som like store. Her kan delen være 0,1 mm større, men hele 0,3 mm mindre.
- [ ] Delen er tegnet med 40 mm og kan avvike 0,4 mm begge veier.
  0,4 mm er toleransevidden, $0{,}1 + 0{,}3$. Avvikene er 0,1 mm opp og 0,3 mm ned.

### flervalg-2
- regel: storste-og-minste-tillatte-mal

Et hull har målet $30^{+0{,}2}_{-0{,}1}$ mm. Hva er det minste tillatte målet?

- [x] 29,9 mm
  Riktig. $\text{min} = 30 + (-0{,}1) = 29{,}9$ mm.
- [ ] 30,1 mm
  Du har trukket fra et avvik som allerede har minus foran, to ganger. Legg avviket til slik det står: $30 + (-0{,}1)$.
- [ ] 29,8 mm
  Du har brukt det øvre avviket, 0,2. Det minste målet bruker det nedre avviket, $-0{,}1$.
- [ ] 30,2 mm
  Det er det største tillatte målet, $30 + 0{,}2$.

### flervalg-3
- regel: storste-og-minste-tillatte-mal

En aksel har målet $25^{-0{,}02}_{-0{,}05}$ mm. Hva er det største tillatte målet?

- [x] 24,98 mm
  Riktig. Det øvre avviket er $-0{,}02$, så $\text{maks} = 25 + (-0{,}02) = 24{,}98$ mm. Hele toleranseområdet ligger under 25 mm.
- [ ] 25,02 mm
  Du har lest det øvre avviket som $+0{,}02$ fordi det står øverst. Fortegnet gjelder alltid: $25 - 0{,}02$.
- [ ] 24,95 mm
  Det er det minste tillatte målet, $25 - 0{,}05$.
- [ ] 25 mm
  Det er det nominelle målet. Her er begge avvikene negative, så selv det største målet er under 25 mm.

### flervalg-4
- regel: toleransevidde

Hva er toleransevidden for målet $50^{+0{,}15}_{-0{,}05}$ mm?

- [x] 0,2 mm
  Riktig. Maks er 50,15 mm og min er 49,95 mm. $T = 50{,}15 - 49{,}95 = 0{,}2$ mm.
- [ ] 0,1 mm
  Du har regnet $0{,}15 - 0{,}05$. Med $+o$ og $-u$ er toleransevidden $o + u = 0{,}15 + 0{,}05$.
- [ ] 0,15 mm
  Du har svart med bare det øvre avviket. Toleransevidden er maks minus min.
- [ ] 0,05 mm
  Du har svart med bare det nedre avviket. Toleransevidden er maks minus min.

### flervalg-5
- regel: toleransevidde

Hva er toleransevidden for målet $25^{-0{,}02}_{-0{,}05}$ mm?

- [x] 0,03 mm
  Riktig. Maks er 24,98 mm og min er 24,95 mm. $T = 24{,}98 - 24{,}95 = 0{,}03$ mm.
- [ ] 0,07 mm
  Du har lagt sammen avvikene, $0{,}02 + 0{,}05$. Det gjelder bare når avvikene står som $+o$ og $-u$. Her er begge negative, så regn maks minus min.
- [ ] 0,02 mm
  Du har svart med bare det øvre avviket. Toleransevidden er maks minus min.
- [ ] 0,05 mm
  Du har svart med bare det nedre avviket. Toleransevidden er maks minus min.

### flervalg-6
- regel: klaring-i-en-passning

Et hull har målet $30^{+0{,}04}_{0}$ mm, og akselen har målet $30^{-0{,}01}_{-0{,}04}$ mm. Hva er den minste klaringen?

- [x] 0,01 mm
  Riktig. Minste hull er 30,00 mm, og største aksel er 29,99 mm. $30{,}00 - 29{,}99 = 0{,}01$ mm.
- [ ] 0,05 mm
  Du har brukt største hull minus største aksel, $30{,}04 - 29{,}99$. Den minste klaringen er minste hull minus største aksel.
- [ ] 0,08 mm
  Det er den største klaringen, $30{,}04 - 29{,}96$. Den minste får du når hullet er minst og akselen størst.
- [ ] 0,04 mm
  Du har brukt minste hull minus minste aksel, $30{,}00 - 29{,}96$. Den trangeste passningen får du med den største akselen.

### flervalg-7
- regel: toleranse-for-flere-deler-etter-hverandre

Fem plater på $4 \pm 0{,}05$ mm stables oppå hverandre. Hva er den største mulige høyden på stabelen?

- [x] 20,25 mm
  Riktig. Nominelt er stabelen $5 \cdot 4 = 20$ mm. I verste fall er alle platene for tykke: $5 \cdot 0{,}05 = 0{,}25$ mm. Største høyde er 20,25 mm.
- [ ] 20,05 mm
  Du har tatt med usikkerheten bare én gang, som om feilene jevner seg ut. Alle fem platene kan være for tykke samtidig.
- [ ] 20,5 mm
  Du har lagt til hele toleransevidden, $5 \cdot 0{,}1 = 0{,}5$ mm. Største høyde er nominelt mål pluss bare det øvre avviket for hver plate.
- [ ] 4,05 mm
  Det er den største tykkelsen på én plate. Stabelen har fem plater.

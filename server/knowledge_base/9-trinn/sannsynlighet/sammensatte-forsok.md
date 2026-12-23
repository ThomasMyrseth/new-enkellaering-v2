---
tittel: Sammensatte forsøk
rekkefølge: 2
---
Et sammensatt forsøk består av flere trinn, for eksempel to terningkast eller to trekninger fra en pose. Med valgtre eller tabell får vi oversikt over alle utfallene.

## Regler
- **Antall utfall i to trinn** ($m$ og $n$ utfall): $$\text{antall utfall} = m \cdot n$$

  Har det første trinnet $m$ mulige utfall og det andre trinnet $n$ mulige utfall, har hele forsøket $m \cdot n$ utfall.

  Hvorfor ganger du? For hvert utfall i første trinn kan alle de $n$ utfallene i andre trinn komme. Lag en tabell med én rad for hvert utfall i første trinn og én kolonne for hvert utfall i andre trinn. Da får du $m$ rader med $n$ ruter i hver.

  Eksempel: Du kaster en mynt og en terning. Mynten har 2 utfall og terningen 6.

  $$\text{antall utfall} = 2 \cdot 6 = 12$$

  Det samme gjelder i hverdagen. En kafé har 3 forretter og 4 hovedretter. Da kan du sette sammen $3 \cdot 4 = 12$ ulike middager.

  Vanlig feil: å legge sammen, $2 + 6 = 8$. Regelen gjelder også for flere trinn: tre mynter gir $2 \cdot 2 \cdot 2 = 8$ utfall.
- **Produktsetningen** (uavhengige hendelser): $$P(A \text{ og } B) = P(A) \cdot P(B)$$

  To hendelser er uavhengige når utfallet av den ene ikke påvirker den andre. Myntkastet bryr seg ikke om hva terningen viste. Da finner du sannsynligheten for at begge skjer ved å gange sannsynlighetene.

  Hvorfor ganger du? Tenk på mynt og terning. Halvparten av gangene blir det kron. Av disse gangene blir det en sekser i én av seks. Det er $\frac{1}{6}$ av $\frac{1}{2}$, altså $\frac{1}{2} \cdot \frac{1}{6}$.

  Eksempel:

  $$P(\text{kron og } 6) = \frac{1}{2} \cdot \frac{1}{6} = \frac{1}{12}$$

  Det stemmer med tellingen: 1 gunstig av 12 mulige utfall.

  Vanlig feil: å gange uten å tenke på om hendelsene påvirker hverandre. Trekker du uten tilbakelegging, endres sannsynligheten i andre trekning.
- **Addisjon** (hendelser som ikke kan skje samtidig): $$P(A \text{ eller } B) = P(A) + P(B)$$

  Når to hendelser ikke kan skje samtidig, finner du sannsynligheten for at den ene eller den andre skjer ved å legge sammen. Ordet «eller» peker mot å legge sammen.

  Eksempel: Du kaster en terning. Du kan ikke få både 1 og 2 i samme kast.

  $$P(1 \text{ eller } 2) = \frac{1}{6} + \frac{1}{6} = \frac{2}{6} = \frac{1}{3}$$

  Med to terninger kan du ikke få både sum 2 og sum 12:

  $$P(\text{sum } 2 \text{ eller sum } 12) = \frac{1}{36} + \frac{1}{36} = \frac{2}{36} = \frac{1}{18}$$

  Vanlig feil: å legge sammen når hendelsene kan skje samtidig. «Partall eller over 3» på én terning er ikke $\frac{3}{6} + \frac{3}{6} = 1$. Utfallene 4 og 6 er da telt to ganger. Tell heller utfallene 2, 4, 5 og 6. Det gir $\frac{4}{6} = \frac{2}{3}$.
- **Trekning uten tilbakelegging** ($r$ røde av $n$ kuler): $$P(\text{to røde}) = \frac{r}{n} \cdot \frac{r - 1}{n - 1}$$

  Når du trekker uten tilbakelegging, legger du ikke kula tilbake. Da endrer innholdet seg etter første trekning. $r$ er antall røde kuler og $n$ er antall kuler i alt.

  Første gang er sannsynligheten for rød $\frac{r}{n}$. Har du trukket en rød, er det én rød kule mindre og én kule mindre i alt. Derfor blir sannsynligheten for rød i andre trekning $\frac{r - 1}{n - 1}$. Du ganger de to brøkene.

  Eksempel: En eske har 4 røde kuler av 10.

  $$P(\text{to røde}) = \frac{4}{10} \cdot \frac{3}{9} = \frac{12}{90} = \frac{2}{15} \approx 0{,}13$$

  Med tilbakelegging ville svaret vært $\frac{4}{10} \cdot \frac{4}{10} = 0{,}16$.

  Vanlig feil: å trekke fra 1 bare i telleren eller bare i nevneren. Begge blir én mindre.

## Nøkkelpunkter
- Lag et valgtre eller en tabell, for eksempel en 6 ganger 6-tabell for to terninger, så ingen utfall blir glemt.

  Når et forsøk har flere trinn, er det lett å glemme et utfall eller telle det to ganger. Et valgtre eller en tabell gir deg alle utfallene i system.

  I et valgtre tegner du én grein for hvert utfall i hvert trinn. Du ganger sannsynlighetene langs en vei og legger sammen veiene du er ute etter.

  For to terninger lager du en tabell med 6 rader og 6 kolonner. Radene er første terning og kolonnene er andre terning. Hver rute er ett utfall, så det er 36 utfall.

  Eksempel: Hva er sannsynligheten for sum 8? Finn rutene i tabellen der summen er 8: (2, 6), (3, 5), (4, 4), (5, 3) og (6, 2).

  $$P(\text{sum } 8) = \frac{5}{36}$$

  Vanlig feil: å telle (3, 5) og (5, 3) som ett utfall. Det er to ulike ruter i tabellen. Tenk deg at terningene har ulik farge.
- Med tilbakelegging er trekningene uavhengige. Uten tilbakelegging endrer sannsynlighetene seg etter første trekning.

  Med tilbakelegging legger du kula tilbake før neste trekning. Esken er da lik hver gang, og første trekning påvirker ikke den andre. Trekningene er uavhengige. Uten tilbakelegging er det én kule mindre i esken etter første trekning, så sannsynlighetene endrer seg.

  Slik gjør du det: Før hver trekning spør du deg selv hva som ligger i esken nå.

  Eksempel: En eske har 3 røde og 2 blå kuler. Du trekker to kuler.

  Med tilbakelegging:

  $$P(\text{to blå}) = \frac{2}{5} \cdot \frac{2}{5} = \frac{4}{25} = 0{,}16$$

  Uten tilbakelegging er det 1 blå kule igjen av 4 etter første trekning:

  $$P(\text{to blå}) = \frac{2}{5} \cdot \frac{1}{4} = \frac{2}{20} = 0{,}1$$
- «Minst én» løses ofte enklest med komplement: $P(\text{minst én}) = 1 - P(\text{ingen})$.

  «Minst én» betyr én, to, tre eller flere. Det er mange tilfeller å regne ut. Det motsatte av «minst én» er «ingen», og det er bare ett tilfelle. Derfor er det ofte raskere å regne ut $P(\text{ingen})$ og trekke fra 1.

  Slik gjør du det:

  1. Finn sannsynligheten for at det ikke skjer i ett trinn.
  2. Gang sammen for alle trinnene. Det er $P(\text{ingen})$.
  3. Trekk fra 1.

  Eksempel: Du kaster to terninger. Hva er sannsynligheten for minst én sekser? Sannsynligheten for ikke sekser er $\frac{5}{6}$ på hver terning.

  $$P(\text{minst én sekser}) = 1 - \frac{5}{6} \cdot \frac{5}{6} = 1 - \frac{25}{36} = \frac{11}{36}$$

  Vanlig feil: å legge sammen, $\frac{1}{6} + \frac{1}{6} = \frac{12}{36}$. Da blir utfallet med to seksere telt to ganger.
- Kontroll: sannsynlighetene på grenene ut fra samme punkt i et valgtre skal summere til 1.

  Ut fra hvert punkt i et valgtre går det greiner for alt som kan skje i neste trinn. Ett av dem må skje. Derfor skal sannsynlighetene på greinene ut fra samme punkt til sammen bli 1. Summerer de ikke til 1, har du gjort en feil.

  Eksempel: En eske har 3 røde og 2 blå kuler. Du trekker to uten tilbakelegging.

  - Første trekning: $\frac{3}{5} + \frac{2}{5} = 1$.
  - Etter rød: $\frac{2}{4} + \frac{2}{4} = 1$.
  - Etter blå: $\frac{3}{4} + \frac{1}{4} = 1$.

  Du kan også sjekke at alle veiene til sammen gir 1:

  $$\frac{6}{20} + \frac{6}{20} + \frac{6}{20} + \frac{2}{20} = \frac{20}{20} = 1$$

  Tips: Gjør denne sjekken før du regner videre. Det er lettere å finne feilen tidlig.
- Rettferdig spill: regn ut sannsynligheten for hver spiller og sammenlign.

  Et spill er rettferdig når alle spillerne har like stor sannsynlighet for å vinne. I sammensatte forsøk er det vanskelig å se det med en gang. Du må regne.

  Slik gjør du det:

  1. Lag et valgtre eller en tabell med alle utfallene.
  2. Marker hvem som vinner i hvert utfall.
  3. Regn ut sannsynligheten for hver spiller.
  4. Sammenlign.

  Eksempel: Ola og Kari kaster to mynter. Ola vinner hvis myntene viser det samme, og Kari vinner hvis de er ulike. Utfallene er KK, KM, MK og MM, der K er kron og M er mynt. Ola vinner på KK og MM, og Kari vinner på KM og MK.

  $$P(\text{Ola}) = \frac{2}{4} = \frac{1}{2}, \qquad P(\text{Kari}) = \frac{2}{4} = \frac{1}{2}$$

  Spillet er rettferdig.

  Vanlig feil: å skrive utfallene som «to kron», «to mynt» og «én av hver». Da ser det ut som Ola har $\frac{2}{3}$. Men «én av hver» kan skje på to måter, KM og MK.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Summen av to terninger
- nivå: middels
- regel: antall-utfall-i-to-trinn, addisjon

#### a)
Du kaster to terninger og legger sammen øynene. Hva er sannsynligheten for at summen blir 7?

##### Hint
Det er $6 \cdot 6 = 36$ mulige utfall. Tell parene som gir summen 7.

##### Løsning
Parene er (1, 6), (2, 5), (3, 4), (4, 3), (5, 2) og (6, 1).
$$P(\text{sum } 7) = \frac{6}{36} = \frac{1}{6}$$

##### Svar
uttrykk: 1/6

#### b)
Hva er sannsynligheten for at summen blir 10 eller mer?

##### Hint
Tell parene som gir summen 10, 11 og 12.

##### Løsning
Sum 10: tre par. Sum 11: to par. Sum 12: ett par. Til sammen seks par.
$$P(\text{sum minst } 10) = \frac{6}{36} = \frac{1}{6}$$

##### Svar
uttrykk: 1/6

### oving-4: Er trekningen rettferdig?
- nivå: vanskelig
- regel: trekning-uten-tilbakelegging, addisjon

#### a)
I en eske ligger 3 røde og 2 blå kuler. Ada og Ben trekker én kule hver, uten tilbakelegging. Ada vinner hvis kulene har samme farge, og Ben vinner hvis de har ulik farge. Er spillet rettferdig?

##### Hint
Regn ut $P(\text{to røde}) + P(\text{to blå})$ med et valgtre.

##### Løsning
$$P(\text{samme farge}) = \frac{3}{5} \cdot \frac{2}{4} + \frac{2}{5} \cdot \frac{1}{4} = \frac{6}{20} + \frac{2}{20} = \frac{8}{20} = \frac{2}{5}$$
Ada vinner med sannsynlighet $\frac{2}{5}$ og Ben med $\frac{3}{5}$. Spillet er ikke rettferdig.

##### Svar
[P(Ada vinner)] uttrykk: 2/5

#### b)
Det er fortsatt 3 røde kuler i esken. Hvor mange blå kuler må det være for at spillet skal bli rettferdig? Prøv systematisk.

##### Hint
Prøv med 1, 2, 3 … blå kuler og regn ut $P(\text{samme farge})$ hver gang. Spillet er rettferdig når sannsynligheten er $\frac{1}{2}$.

##### Løsning
Med 1 blå kule: $P = \frac{3}{4} \cdot \frac{2}{3} + 0 = \frac{1}{2}$.

Med 6 blå kuler: $P = \frac{3}{9} \cdot \frac{2}{8} + \frac{6}{9} \cdot \frac{5}{8} = \frac{6}{72} + \frac{30}{72} = \frac{36}{72} = \frac{1}{2}$.

Spillet er rettferdig med 1 eller 6 blå kuler. Med 2, 3, 4 eller 5 blå kuler er sannsynligheten for samme farge mindre enn $\frac{1}{2}$.

##### Svar
løsninger: 1; 6

## Flervalg
### flervalg-1
- regel: antall-utfall-i-to-trinn

Du kaster en terning og snurrer et lykkehjul med 4 like store felt. Hvor mange mulige utfall er det?

- [x] 24
  Riktig. Terningen har 6 utfall og hjulet 4, så det er $6 \cdot 4 = 24$ utfall.
- [ ] 10
  Du har lagt sammen, $6 + 4$. Hvert utfall på terningen kan kombineres med hvert felt på hjulet, så du ganger.
- [ ] 36
  Du har regnet $6 \cdot 6$, som om det var to terninger. Hjulet har bare 4 felt.
- [ ] 6
  Du har bare telt utfallene på terningen. Hjulet gir 4 muligheter for hvert terningkast.

### flervalg-2
- regel: antall-utfall-i-to-trinn

Du kaster tre mynter. Hvor mange mulige utfall er det?

- [x] 8
  Riktig. Hver mynt har 2 utfall, så det er $2 \cdot 2 \cdot 2 = 8$ utfall.
- [ ] 6
  Du har lagt sammen, $2 + 2 + 2$. For flere trinn ganger du.
- [ ] 4
  Du har telt antall kron: 0, 1, 2 eller 3. Men for eksempel «én kron» kan skje på tre måter: KMM, MKM og MMK.
- [ ] 9
  Du har regnet $3^2$. Det er 2 utfall per mynt og 3 mynter, så $2^3 = 8$.

### flervalg-3
- regel: produktsetningen

Du kaster to terninger. Hva er sannsynligheten for to seksere?

- [x] $\frac{1}{36}$
  Riktig. Terningene er uavhengige, så $P = \frac{1}{6} \cdot \frac{1}{6} = \frac{1}{36}$.
- [ ] $\frac{2}{6}$
  Du har lagt sammen, $\frac{1}{6} + \frac{1}{6}$. «Begge» betyr «og», så du ganger.
- [ ] $\frac{1}{6}$
  Du har bare sett på én terning. Den andre må også vise seks.
- [ ] $\frac{2}{36}$
  Du har telt (6, 6) to ganger. Det er bare én rute i tabellen der begge viser seks.

### flervalg-4
- regel: produktsetningen

Sannsynligheten for regn på lørdag er 0,4, og på søndag er den 0,5. Vi regner med at dagene er uavhengige. Hva er sannsynligheten for regn begge dagene?

- [x] 0,2
  Riktig. $P = 0{,}4 \cdot 0{,}5 = 0{,}2$.
- [ ] 0,9
  Du har lagt sammen. «Begge dagene» betyr regn på lørdag og på søndag, så du ganger.
- [ ] 0,1
  Du har trukket fra. Bruk produktsetningen: $0{,}4 \cdot 0{,}5$.
- [ ] 0,45
  Du har tatt gjennomsnittet av de to sannsynlighetene. Du skal gange dem.

### flervalg-5
- regel: addisjon

Du kaster én terning. Hva er sannsynligheten for partall eller over 3?

- [x] $\frac{2}{3}$
  Riktig. Utfallene er 2, 4, 5 og 6, altså $\frac{4}{6} = \frac{2}{3}$. Hendelsene kan skje samtidig, så du teller utfallene i stedet for å legge sammen.
- [ ] $1$
  Du har lagt sammen $\frac{3}{6} + \frac{3}{6}$. Men 4 og 6 er både partall og over 3, så de er telt to ganger.
- [ ] $\frac{1}{4}$
  Du har ganget $\frac{3}{6} \cdot \frac{3}{6}$. «Eller» betyr at minst én av dem skal skje. Tell utfallene 2, 4, 5 og 6.
- [ ] $\frac{1}{3}$
  Du har bare telt 4 og 6, som er både partall og over 3. «Eller» tar med alle utfall der minst én av dem skjer.

### flervalg-6
- regel: addisjon

Du kaster to terninger. Hva er sannsynligheten for at summen blir 3 eller 11?

- [x] $\frac{1}{9}$
  Riktig. Sum 3 kan skje på 2 måter og sum 11 på 2 måter. De kan ikke skje samtidig, så $P = \frac{2}{36} + \frac{2}{36} = \frac{4}{36} = \frac{1}{9}$.
- [ ] $\frac{1}{324}$
  Du har ganget $\frac{2}{36} \cdot \frac{2}{36}$. «Eller» for hendelser som ikke kan skje samtidig betyr at du legger sammen.
- [ ] $\frac{2}{11}$
  Det er 11 mulige summer, men de er ikke like sannsynlige. Tell rutene i tabellen med 36 utfall.
- [ ] $\frac{1}{18}$
  Du har telt hver sum bare én gang. Sum 3 er både (1, 2) og (2, 1), og sum 11 er både (5, 6) og (6, 5).

### flervalg-7
- regel: trekning-uten-tilbakelegging

I en pose ligger 5 røde og 3 blå kuler. Du trekker to kuler uten tilbakelegging. Hva er sannsynligheten for to røde?

- [x] $\frac{5}{14}$
  Riktig. $P = \frac{5}{8} \cdot \frac{4}{7} = \frac{20}{56} = \frac{5}{14}$.
- [ ] $\frac{25}{64}$
  Du har regnet med tilbakelegging, $\frac{5}{8} \cdot \frac{5}{8}$. Etter første trekning er det én rød og én kule mindre.
- [ ] $\frac{25}{56}$
  Du har trukket fra 1 bare i nevneren. Det er også én rød kule mindre, så telleren blir 4.
- [ ] $\frac{5}{16}$
  Du har trukket fra 1 bare i telleren. Det er også én kule mindre i posen, så nevneren blir 7.

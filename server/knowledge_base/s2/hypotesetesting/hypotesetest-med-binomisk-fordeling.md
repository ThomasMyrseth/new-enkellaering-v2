---
tittel: Hypotesetest med binomisk og hypergeometrisk fordeling
rekkefølge: 1
---
Når vi teller antall suksesser i $n$ forsøk, er testobservatoren binomisk fordelt under nullhypotesen. Trekker vi fra en liten gruppe uten tilbakelegging, er den hypergeometrisk. P-verdien er sannsynligheten for det vi observerte eller noe enda mer ekstremt.

## Regler
- **Hypoteser** (ensidig test oppover): $$H_0\colon p = p_0 \qquad H_1\colon p > p_0$$

  En hypotesetest starter med to påstander om den ukjente sannsynligheten $p$. Nullhypotesen $H_0$ sier at $p$ har den gamle eller påståtte verdien $p_0$. Alternativ hypotese $H_1$ sier at $p$ er større enn $p_0$. Det er det vi mistenker og vil prøve å vise.

  Hvorfor: for å regne ut sannsynligheter trenger vi én bestemt verdi av $p$. Den får vi fra $H_0$. $H_1$ er bare et område, $p > p_0$.

  Eksempel: 10 % av de besøkende i en nettbutikk pleier å handle. Etter en ny nettside mistenker eieren at andelen har økt:

  $$H_0\colon p = 0{,}1 \qquad H_1\colon p > 0{,}1$$

  Mistenker du en nedgang, snur du ulikheten: $H_1\colon p < p_0$.

  Vanlig feil: å skrive mistanken i $H_0$. Det du vil vise, hører alltid hjemme i $H_1$.
- **P-verdi** (observert $k$ suksesser): $$P(X \geq k \mid p = p_0)$$

  P-verdien er sannsynligheten for å få det vi observerte, eller noe enda mer ekstremt, hvis $H_0$ er sann. Ved en test oppover betyr «mer ekstremt» flere suksesser. Derfor regner vi ut $P(X \geq k)$, der $X$ er binomisk fordelt med $p = p_0$.

  En liten p-verdi betyr at resultatet ville vært sjeldent hvis $H_0$ stemte. Da tviler vi på $H_0$.

  Eksempel: i nettbutikken handler 10 av 50 besøkende. Under $H_0$ er $X$ binomisk med $n = 50$ og $p = 0{,}1$, og forventet antall er $5$. P-verdien er

  $$P(X \geq 10) = 1 - P(X \leq 9) \approx 0{,}025$$

  Bruk sannsynlighetskalkulatoren i GeoGebra eller CAS på del 2.

  Vanlig feil: å regne $P(X \geq 10)$ som $1 - P(X \leq 10)$. Da trekker du fra $P(X = 10)$, som skal være med.
- **Konklusjon** (signifikansnivå $\alpha$): $$P(X \geq k) < \alpha \quad\Rightarrow\quad \text{forkast } H_0$$

  Signifikansnivået $\alpha$ er grensen for hva vi regner som for usannsynlig. Det velges før testen, ofte $5\,\%$. Er p-verdien mindre enn $\alpha$, forkaster vi $H_0$ og går over til $H_1$. Ellers beholder vi $H_0$.

  Hvorfor: $\alpha$ er også risikoen vi godtar for å forkaste en $H_0$ som faktisk er sann. Er $H_0$ sann og $\alpha = 0{,}05$, forkaster vi den feilaktig i høyst 5 av 100 slike tester.

  Eksempel: i nettbutikken var p-verdien $0{,}025$. Siden $0{,}025 < 0{,}05$, forkaster vi $H_0$. Hadde bare 9 av 50 handlet, ville p-verdien vært $P(X \geq 9) \approx 0{,}058$. Den er større enn $0{,}05$, og da forkaster vi ikke $H_0$.

  Vanlig feil: å sammenligne $P(X = k)$ med $\alpha$. Det er p-verdien, halesannsynligheten, som skal sammenlignes.
- **Forkastningsgrense**: den minste $k$ som gir $$P(X \geq k) < \alpha$$

  Forkastningsgrensen er det minste antallet suksesser som er nok til å forkaste $H_0$. Alle verdier fra grensen og oppover gir en p-verdi under $\alpha$. Dette området kalles forkastningsområdet.

  Slik gjør du det: start litt over forventningen $n \cdot p_0$. Regn ut $P(X \geq k)$ for $k$, $k + 1$, $k + 2$ og så videre. Stopp ved den første $k$ som gir svar under $\alpha$.

  Eksempel: nettbutikken har $n = 50$ og $p_0 = 0{,}1$, med $\alpha = 0{,}05$:

  $$P(X \geq 9) \approx 0{,}058 \qquad P(X \geq 10) \approx 0{,}025$$

  Grensen er $10$. Minst 10 av 50 må handle før vi kan si at andelen har økt.

  Bruk grensen når oppgaven spør «hvor mange må minst ...» før forsøket er gjort.

  Vanlig feil: å velge den $k$ som gir p-verdi nærmest $0{,}05$. $P(X \geq 9) \approx 0{,}058$ er nærmere, men den er over $0{,}05$.

## Nøkkelpunkter
- $H_0$ er alltid «ingen endring» eller «påstanden stemmer». $H_1$ er det vi vil vise.

  $H_0$ er utgangspunktet: alt er som før, eller påstanden vi tester stemmer. $H_1$ er det nye vi vil vise, ofte en mistanke eller en påstand om forbedring.

  Hvorfor: testen fungerer som en rettssak. Vi antar «uskyldig», altså $H_0$, til bevisene er sterke nok. Under $H_0$ har vi én kjent verdi $p_0$, så vi kan regne ut sannsynligheter.

  Slik gjør du det: les etter ord som «påstår», «pleier» eller «har vært». De gir $p_0$. Les så etter mistanken. Den gir $H_1$.

  Eksempel: en frøprodusent påstår at 90 % av frøene spirer. Du mistenker at andelen er lavere:

  $$H_0\colon p = 0{,}9 \qquad H_1\colon p < 0{,}9$$

  Vanlig feil: å skrive $H_0\colon p < 0{,}9$. $H_0$ skal alltid ha likhetstegn.
- Sett opp hypotesene før du ser på dataene, og velg retning ut fra hva oppgaven mistenker.

  Retningen på $H_1$ skal komme fra spørsmålet, ikke fra resultatet. Velger du retning etter at du har sett dataene, kan nesten alle tilfeldige utslag se signifikante ut.

  Slik velger du retning:

  - «økt», «flere», «bedre», «oftere» gir $H_1\colon p > p_0$.
  - «redusert», «færre», «lavere», «sjeldnere» gir $H_1\colon p < p_0$.

  Eksempel: en bedrift har hatt 30 % reklamasjoner. Etter en ny rutine håper den at andelen har gått ned. Da er $H_1\colon p < 0{,}3$. Det gjelder selv om en stikkprøve tilfeldigvis viser flere reklamasjoner enn før. Testen gir i så fall bare en stor p-verdi.

  Vanlig feil: å lese andelen i utvalget og sette $H_1$ i samme retning. Utvalget skal testes mot hypotesene, ikke brukes til å lage dem.
- Bruk $P(X \geq k)$ for mistanke om økning og $P(X \leq k)$ for mistanke om nedgang. Det er ikke nok å regne ut $P(X = k)$.

  P-verdien skal ta med alle utfall som er minst like ekstreme som det vi fikk. Ved mistanke om økning er det $k$ og alt over. Ved mistanke om nedgang er det $k$ og alt under.

  Hvorfor ikke $P(X = k)$: én enkelt verdi har liten sannsynlighet når $n$ er stor, selv om den er helt vanlig. Kaster du en mynt 100 ganger, er $P(X = 50) \approx 0{,}080$. Likevel er 50 kron akkurat det vi venter.

  Eksempel: 41 av 50 frø spirer, og produsenten påstår $p = 0{,}9$. Vi mistenker nedgang, så p-verdien er

  $$P(X \leq 41) \approx 0{,}058$$

  Forventet antall er $45$. Med $\alpha = 0{,}05$ forkaster vi ikke $H_0$.

  Vanlig feil: å bruke $P(X \geq k)$ ved mistanke om nedgang. Da blir p-verdien stor og meningsløs.
- Å ikke forkaste $H_0$ betyr ikke at $H_0$ er bevist sann. Vi har bare ikke nok grunnlag mot den.

  En hypotesetest kan bare gi grunnlag mot $H_0$, aldri bevise den. Er p-verdien stor, var resultatet ikke overraskende nok. Det kan skyldes at $H_0$ stemmer, men også at utvalget var for lite til å vise en forskjell.

  Sammenlign med en rettssak: en frifinnelse betyr at bevisene ikke var sterke nok. Det betyr ikke at det er bevist at personen er uskyldig.

  Eksempel: Sara smaker 12 glass og svarer riktig på 8. Med $p = 0{,}5$ er

  $$P(X \geq 8) = \frac{495 + 220 + 66 + 12 + 1}{4096} \approx 0{,}19$$

  Det er over $0{,}05$, så vi forkaster ikke $H_0$. Riktig konklusjon er: «Testen gir ikke grunnlag for å si at Sara kan kjenne igjen merkene.» Kanskje kan hun det, men 12 glass er for få til å vise det.

  Vanlig feil: å skrive «$H_0$ er sann» eller «Sara gjetter». Det har testen ikke vist.
- Tolk i sammenhengen: «Det er grunnlag for å si at Sara kan kjenne igjen merkene.»

  «Vi forkaster $H_0$» er bare halve svaret. Konklusjonen må også sies med ord fra oppgaven, slik at den som spurte forstår den.

  Slik skriver du konklusjonen:

  1. Oppgi p-verdien og sammenlign den med signifikansnivået.
  2. Si om du forkaster $H_0$ eller ikke.
  3. Skriv hva det betyr, med ordene fra $H_1$: «Det er grunnlag for å si at ...» eller «Det er ikke grunnlag for å si at ...».

  Eksempel: du kaster en mynt 20 ganger og får 15 kron. P-verdien er $P(X \geq 15) \approx 0{,}021$. Det er mindre enn $0{,}05$, så vi forkaster $H_0$. Det er grunnlag for å si at mynten gir kron oftere enn halvparten av gangene.

  Vanlig feil: å stoppe etter «forkast $H_0$» uten å skrive hva det betyr i praksis. Da mangler tolkningen.

## Eksamensoppgaver
### eksamen-1: Smakstest av to merker
- eksamen: S2 vår 2023
- dato: 2023-05-24
- del: 2
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V23_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S2_2023_v%C3%A5r_L%C3%98SNING
- regel: hypoteser, p-verdi, konklusjon, forkastningsgrense

#### a)
Sara mener hun kan smake forskjell på to merker av brus. I en blindtest får hun 12 glass, og hvert glass inneholder et tilfeldig av de to merkene. La $X$ være antall riktige svar. Bestem $P(X = 7)$ hvis Sara bare gjetter. Hvilke antakelser gjør du?

##### Hint
Gjetting gir $p = \frac{1}{2}$ på hvert glass. Bruk binomisk fordeling.

##### Løsning
$$P(X = 7) = \binom{12}{7}\left(\frac{1}{2}\right)^{12} = \frac{792}{4096} \approx 0{,}193$$
Vi antar at svarene er uavhengige og at sannsynligheten for riktig svar er $\frac{1}{2}$ på hvert glass.

#### b)
Sara svarer riktig på 10 av de 12 glassene. Avgjør med en hypotesetest om det er grunnlag for å si at hun kan kjenne igjen merkene. Bruk signifikansnivå 5 %.

##### Hint
$H_0\colon p = 0{,}5$ og $H_1\colon p > 0{,}5$. Regn ut $P(X \geq 10)$.

##### Løsning
$$P(X \geq 10) = \frac{\binom{12}{10} + \binom{12}{11} + \binom{12}{12}}{4096} = \frac{66 + 12 + 1}{4096} \approx 0{,}019$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at Sara kan kjenne igjen merkene.

#### c)
I en ny test med 25 glass: hvor mange riktige svar må Sara minst ha for at vi skal forkaste $H_0$ på 5 % nivå?

##### Hint
Finn den minste $k$ der $P(X \geq k) < 0{,}05$ når $n = 25$ og $p = 0{,}5$.

##### Løsning
$$P(X \geq 17) \approx 0{,}054 \qquad P(X \geq 18) \approx 0{,}022$$
Sara må ha minst 18 riktige svar.

##### Svar
tall: 18

### eksamen-2: Er utvalget til intervju tilfeldig?
- eksamen: S2 høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S2_2024_h%C3%B8st_L%C3%98SNING
- regel: hypoteser, p-verdi, konklusjon

#### a)
En bedrift har 80 søkere til en stilling, 50 kvinner og 30 menn. 12 søkere blir invitert til intervju: 4 kvinner og 8 menn. Ledelsen sier utvalget var tilfeldig. Formuler $H_0$ og $H_1$ for en test av om menn blir foretrukket, og forklar hvorfor hypergeometrisk fordeling passer.

##### Hint
La $X$ være antall menn blant de 12. Hva er forventet antall menn hvis utvalget er tilfeldig?

##### Løsning
$H_0$: utvalget er tilfeldig. $H_1$: menn har større sjanse for å bli valgt.

Under $H_0$ trekkes 12 av 80 uten tilbakelegging, og gruppen er så liten at sannsynligheten endrer seg for hver trekning. Da er $X$ hypergeometrisk fordelt, med forventning $12 \cdot \frac{30}{80} = 4{,}5$ menn.

#### b)
Gjennomfør testen med signifikansnivå 5 %.

##### Hint
P-verdien er $P(X \geq 8)$. Bruk sannsynlighetskalkulatoren eller summer de hypergeometriske sannsynlighetene for 8 til 12 menn.

##### Løsning
$$P(X \geq 8) = \sum_{k=8}^{12} \frac{\binom{30}{k}\binom{50}{12 - k}}{\binom{80}{12}} \approx 0{,}028$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at menn blir foretrukket.

## Øvingsoppgaver
### oving-1: Hypoteser og konklusjon
- nivå: lett
- regel: hypoteser, konklusjon

#### a)
En frøprodusent påstår at 90 % av frøene spirer. Du mistenker at andelen er lavere. Sett opp $H_0$ og $H_1$. En test gir p-verdi 0,08. Hva er konklusjonen med signifikansnivå 5 %?

##### Hint
Mistanken om «lavere» bestemmer retningen på $H_1$. Sammenlign p-verdien med 0,05.

##### Løsning
$$H_0\colon p = 0{,}9 \qquad H_1\colon p < 0{,}9$$
P-verdien $0{,}08$ er større enn $0{,}05$, så vi forkaster ikke $H_0$. Dataene gir ikke grunnlag for å si at færre enn 90 % spirer.

### oving-2: Er mynten skjev?
- nivå: middels
- regel: hypoteser, p-verdi, konklusjon

#### a)
Du kaster en mynt 20 ganger og får 15 kron. Test med signifikansnivå 5 % om mynten gir kron oftere enn halvparten av gangene.

##### Hint
$H_0\colon p = 0{,}5$ og $H_1\colon p > 0{,}5$. Regn ut $P(X \geq 15)$ med $n = 20$.

##### Løsning
$$P(X \geq 15) = \sum_{k=15}^{20} \binom{20}{k}\left(\frac{1}{2}\right)^{20} \approx 0{,}021$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at mynten gir kron oftere enn halvparten av gangene.

## Flervalg
### flervalg-1
- regel: hypoteser

Tidligere fikk 20 % av pasientene bivirkninger av en medisin. En lege tror at andelen er lavere med en ny medisin. Hvilke hypoteser skal hun teste?

- [x] $H_0\colon p = 0{,}2$ og $H_1\colon p < 0{,}2$
  Riktig. $H_0$ har den gamle verdien med likhetstegn, og mistanken om en lavere andel står i $H_1$.
- [ ] $H_0\colon p < 0{,}2$ og $H_1\colon p = 0{,}2$
  Du har skrevet mistanken i $H_0$. Det du vil vise, hører hjemme i $H_1$, og $H_0$ skal ha likhetstegn.
- [ ] $H_0\colon p = 0{,}2$ og $H_1\colon p > 0{,}2$
  Retningen er feil. Legen tror andelen er lavere, så $H_1$ skal ha $<$.
- [ ] $H_0\colon p > 0{,}2$ og $H_1\colon p < 0{,}2$
  $H_0$ skal alltid ha likhetstegn og den gamle verdien: $H_0\colon p = 0{,}2$.

### flervalg-2
- regel: hypoteser

En bedrift har hatt 30 % reklamasjoner. Etter en ny rutine håper den at andelen har gått ned. I en stikkprøve er 35 % av varene reklamert. Hva er $H_1$?

- [x] $H_1\colon p < 0{,}3$
  Riktig. Retningen kommer fra spørsmålet: bedriften vil vise en nedgang. Stikkprøven gir da bare en stor p-verdi.
- [ ] $H_1\colon p > 0{,}3$
  Du har valgt retning ut fra stikkprøven. Hypotesene skal settes opp ut fra mistanken før du ser på dataene.
- [ ] $H_1\colon p = 0{,}35$
  $0{,}35$ er andelen i utvalget. Hypotesene handler om den ukjente andelen $p$, og $H_1$ sier bare hvilken retning du mistenker.
- [ ] $H_1\colon p = 0{,}3$
  Det er nullhypotesen. $H_1$ skal uttrykke det bedriften håper å vise, altså at andelen er lavere enn $0{,}3$.

### flervalg-3
- regel: p-verdi

Du kaster en mynt 10 ganger og får 9 kron. Du tester $H_0\colon p = 0{,}5$ mot $H_1\colon p > 0{,}5$. Hva er p-verdien?

- [x] $\frac{11}{1024}$
  Riktig. $P(X \geq 9) = P(X = 9) + P(X = 10) = \frac{10 + 1}{1024} = \frac{11}{1024} \approx 0{,}011$.
- [ ] $\frac{10}{1024}$
  Det er bare $P(X = 9)$. P-verdien skal også ta med det som er mer ekstremt, altså $X = 10$.
- [ ] $\frac{1}{1024}$
  Du har regnet $1 - P(X \leq 9)$. Da trekker du fra $P(X = 9)$, som skal være med. Bruk $1 - P(X \leq 8)$.
- [ ] $\frac{1023}{1024}$
  Det er $P(X \leq 9)$, den gale halen. Ved en test oppover er p-verdien $P(X \geq 9)$.

### flervalg-4
- regel: p-verdi

En produsent påstår at 90 % av frøene spirer. Du sår 10 frø, og 8 spirer. Du mistenker at andelen er lavere. Hva er p-verdien?

- [x] $P(X \leq 8) \approx 0{,}264$
  Riktig. Ved mistanke om nedgang tar p-verdien med 8 og alt under: $P(X \leq 8) = 1 - P(X = 9) - P(X = 10) \approx 0{,}264$.
- [ ] $P(X \geq 8) \approx 0{,}930$
  Det er halen for en test oppover. Du mistenker nedgang, så du skal bruke $P(X \leq 8)$.
- [ ] $P(X = 8) \approx 0{,}194$
  Det er bare sannsynligheten for akkurat 8. P-verdien skal ta med alle utfall som er minst like ekstreme, altså 8 og færre.
- [ ] $P(X \leq 7) \approx 0{,}070$
  Du har ikke tatt med det observerte utfallet 8. P-verdien er $P(X \leq 8)$.

### flervalg-5
- regel: konklusjon

En kafé tester om flere kunder kjøper kake etter en ny meny. Testen gir p-verdi $0{,}03$, og signifikansnivået er 5 %. Hva er riktig konklusjon?

- [x] Vi forkaster $H_0$. Det er grunnlag for å si at andelen som kjøper kake, har økt.
  Riktig. $0{,}03 < 0{,}05$, så vi forkaster $H_0$. Konklusjonen er skrevet med ordene fra $H_1$.
- [ ] Vi forkaster ikke $H_0$, fordi p-verdien er mindre enn $0{,}05$.
  Regelen er snudd. En p-verdi under $\alpha$ betyr at vi forkaster $H_0$.
- [ ] Det er 3 % sannsynlighet for at $H_0$ er sann.
  P-verdien er sannsynligheten for et så ekstremt resultat hvis $H_0$ er sann. Den sier ikke hvor sannsynlig $H_0$ er.
- [ ] Det er bevist at andelen har økt.
  En test beviser ikke noe. Selv en sann $H_0$ blir forkastet i omtrent 5 % av testene. Skriv «det er grunnlag for å si at».

### flervalg-6
- regel: konklusjon, p-verdi

Du kaster en mynt 20 ganger og får 14 kron. Du tester om mynten gir kron oftere enn halvparten av gangene. Du har $P(X = 14) \approx 0{,}037$ og $P(X \geq 14) \approx 0{,}058$. Hva er riktig konklusjon på 5 % nivå?

- [x] Vi forkaster ikke $H_0$. Det er ikke grunnlag for å si at mynten gir kron oftere.
  Riktig. P-verdien er $P(X \geq 14) \approx 0{,}058$, og den er større enn $0{,}05$.
- [ ] Vi forkaster $H_0$, fordi $0{,}037 < 0{,}05$.
  $0{,}037$ er $P(X = 14)$. Det er halesannsynligheten $P(X \geq 14)$ som skal sammenlignes med $\alpha$.
- [ ] Vi forkaster ikke $H_0$. Det er bevist at mynten er rettferdig.
  Å ikke forkaste $H_0$ betyr ikke at $H_0$ er bevist. 20 kast er kanskje for få til å vise en skjevhet.
- [ ] Vi forkaster $H_0$, fordi p-verdien $0{,}058$ er større enn $0{,}05$.
  Regelen er snudd. Vi forkaster bare når p-verdien er mindre enn $\alpha$.

### flervalg-7
- regel: forkastningsgrense

Du kaster mynten 20 ganger og tester $H_0\colon p = 0{,}5$ mot $H_1\colon p > 0{,}5$ på 5 % nivå. Du har
$P(X \geq 13) \approx 0{,}132$, $P(X \geq 14) \approx 0{,}058$, $P(X \geq 15) \approx 0{,}021$ og $P(X \geq 16) \approx 0{,}006$.
Hva er forkastningsgrensen?

- [x] $15$
  Riktig. $15$ er den minste $k$ som gir $P(X \geq k) < 0{,}05$.
- [ ] $14$
  $P(X \geq 14) \approx 0{,}058$ er nærmest $0{,}05$, men den er over. Grensen er den første $k$ med p-verdi under $0{,}05$.
- [ ] $16$
  $16$ gir også p-verdi under $0{,}05$, men grensen er den minste slike $k$. Allerede $15$ er nok.
- [ ] $10$
  $10$ er forventet antall kron, $n \cdot p_0 = 20 \cdot 0{,}5$. Grensen ligger et godt stykke over forventningen.

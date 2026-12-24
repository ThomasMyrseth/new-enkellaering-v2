---
tittel: Sannsynlighet i spill og statistikk
rekkefølge: 1
---
Sannsynligheten for en hendelse er et tall mellom 0 og 1 som sier hvor trolig det er at hendelsen inntreffer. I spill finner vi den ved å telle utfall. I statistikk bruker vi den relative frekvensen fra mange observasjoner.

## Regler
- **Like sannsynlige utfall**: $$P(A) = \frac{\text{antall gunstige utfall}}{\text{antall mulige utfall}}$$

  $P(A)$ betyr sannsynligheten for hendelsen $A$. De mulige utfallene er alt som kan skje. De gunstige utfallene er de utfallene der $A$ skjer. Formelen gjelder bare når alle utfallene er like sannsynlige, som når du kaster en vanlig terning eller trekker et tilfeldig kort.

  Eksempel: I en pose ligger 3 røde, 5 blå og 2 grønne kuler. Du trekker én kule uten å se. Det er 10 mulige utfall, og 5 av dem er blå.

  $$P(\text{blå}) = \frac{5}{10} = \frac{1}{2}$$

  Vanlig feil: å bruke formelen når utfallene ikke er like sannsynlige. Summen av to terninger kan bli 2, 3, … , 12. Det er 11 mulige summer, men sannsynligheten for sum 7 er ikke $\frac{1}{11}$. Sum 7 kan komme på mange flere måter enn sum 2.
- **Komplementsetningen**: $$P(\text{ikke } A) = 1 - P(A)$$

  Enten skjer $A$, eller så skjer ikke $A$. Ett av dem skjer helt sikkert, så sannsynlighetene til sammen er 1. Derfor er sannsynligheten for at $A$ ikke skjer, lik 1 minus sannsynligheten for at $A$ skjer.

  Bruk setningen når det er lettere å regne ut det motsatte av det du blir spurt om.

  Eksempel: Sannsynligheten for regn i morgen er 0,3. Da er

  $$P(\text{ikke regn}) = 1 - 0{,}3 = 0{,}7$$

  Eksempel: I en pose med 10 kuler er 3 røde. Sannsynligheten for ikke å trekke en rød kule er $1 - \frac{3}{10} = \frac{7}{10}$.

  Vanlig feil: å trekke fra 100 når sannsynligheten står som desimaltall. Bruk 1 for brøk og desimaltall, og 100 % for prosent.
- **Relativ frekvens**: $$\text{relativ frekvens} = \frac{\text{antall ganger } A \text{ skjedde}}{\text{antall forsøk}}$$

  Den relative frekvensen er hvor stor andel av forsøkene der $A$ skjedde. Du teller hvor mange ganger $A$ skjedde, og deler på hvor mange forsøk du gjorde. Svaret er et tall mellom 0 og 1, akkurat som en sannsynlighet.

  Bruk relativ frekvens når du ikke kan telle like sannsynlige utfall. En tegnestift kan lande med spissen opp eller på siden, men de to utfallene er ikke like sannsynlige. Da må du prøve.

  Eksempel: Du kaster en tegnestift 200 ganger. Den lander med spissen opp 62 ganger.

  $$\text{relativ frekvens} = \frac{62}{200} = 0{,}31$$

  Et anslag for sannsynligheten er 0,31.

  Vanlig feil: å dele på antall ganger $A$ ikke skjedde, som $\frac{62}{138}$. Nevneren er alltid alle forsøkene.
- **Sannsynligheten ligger mellom 0 og 1**: $$0 \leq P(A) \leq 1$$

  En sannsynlighet er aldri mindre enn 0 og aldri større enn 1. Sannsynlighet 0 betyr at hendelsen er umulig. Sannsynlighet 1 betyr at den er helt sikker. Alt annet ligger mellom. I prosent går skalaen fra 0 % til 100 %.

  Det følger av formelen: Antall gunstige utfall kan ikke være negativt, og det kan ikke være flere enn alle de mulige utfallene.

  Eksempel: Med en vanlig terning er

  $$P(7) = \frac{0}{6} = 0, \qquad P(\text{mindre enn } 7) = \frac{6}{6} = 1$$

  Bruk regelen som kontroll. Får du en sannsynlighet som 1,2 eller $-0{,}3$, har du regnet feil. Gå tilbake og sjekk utregningen.

## Nøkkelpunkter
- Sannsynlighet kan skrives som brøk, desimaltall eller prosent: $\frac{1}{4} = 0{,}25 = 25\,\%$.

  En sannsynlighet kan skrives på tre måter som betyr det samme. Brøken viser antall gunstige av antall mulige. Desimaltallet er lett å sammenligne. Prosent er lett å forstå i hverdagen.

  Slik gjør du om:

  1. Fra brøk til desimaltall: del telleren på nevneren.
  2. Fra desimaltall til prosent: gang med 100.
  3. Fra prosent til desimaltall: del på 100.

  Eksempel:

  $$\frac{3}{8} = 0{,}375 = 37{,}5\,\%$$

  Skal du finne ut om $\frac{2}{5}$ eller 0,35 er mest sannsynlig, gjør du om brøken: $\frac{2}{5} = 0{,}4$. Den er størst.

  Vanlig feil: å lese 0,05 som 50 %. Riktig er 5 %.
- Store talls lov: jo flere forsøk, desto nærmere kommer den relative frekvensen den virkelige sannsynligheten.

  Gjør du få forsøk, kan den relative frekvensen bli langt unna den virkelige sannsynligheten. Gjør du mange forsøk, jevner tilfeldighetene seg ut. Da kommer den relative frekvensen nærmere og nærmere sannsynligheten. Dette kalles store talls lov.

  Eksempel: Du kaster en mynt 10 ganger og får kron 7 ganger. Den relative frekvensen er 0,7, langt fra 0,5. Kaster du 10 000 ganger, blir den relative frekvensen som regel svært nær 0,5, for eksempel 0,497.

  Bruk dette når du vurderer et forsøk. Et anslag fra mange forsøk er mer til å stole på enn et anslag fra få.

  Vanlig feil: å tro at mynten «skylder» deg mynt etter fem kron på rad. Mynten husker ingenting. Sannsynligheten er $\frac{1}{2}$ for hvert nye kast. Det er antallet forsøk som jevner ut, ikke at mynten retter opp.
- Statistikk kan gi sannsynligheter. Har et lag vunnet 45 % av kampene sine, kan vi bruke 0,45 som et anslag for sannsynligheten for seier.

  Mange hendelser har ikke like sannsynlige utfall. Da kan du bruke statistikk fra tidligere. Den relative frekvensen fra mange observasjoner brukes som et anslag for sannsynligheten.

  Eksempel: En basketballspiller har satt 72 av 90 straffekast denne sesongen.

  $$\frac{72}{90} = 0{,}8$$

  Et anslag for sannsynligheten for at hun setter neste straffekast, er 0,8, altså 80 %.

  Husk at det er et anslag, ikke en sikker sannsynlighet. Forholdene kan endre seg, for eksempel hvis spilleren er skadet. Jo flere observasjoner du har, desto bedre er anslaget.
- Et spill er rettferdig når alle spillerne har like stor sannsynlighet for å vinne.

  Et spill er rettferdig når ingen spiller har en fordel. Det betyr at alle har like stor sannsynlighet for å vinne. Med to spillere må hver av dem ha sannsynlighet $\frac{1}{2}$.

  Slik sjekker du:

  1. Skriv opp alle de mulige utfallene.
  2. Marker hvem som vinner i hvert utfall.
  3. Regn ut sannsynligheten for hver spiller.
  4. Sammenlign.

  Eksempel: Per og Kari kaster en terning. Per vinner på 1 eller 2, og Kari vinner på 3, 4, 5 eller 6.

  $$P(\text{Per}) = \frac{2}{6} = \frac{1}{3}, \qquad P(\text{Kari}) = \frac{4}{6} = \frac{2}{3}$$

  Spillet er ikke rettferdig. Det blir rettferdig hvis Per vinner på 1, 2 eller 3.

  Vanlig feil: å tro at spillet er rettferdig fordi hver spiller har ett vinnertall. Vinner Per på sum 7 og Kari på sum 12 med to terninger, er sannsynlighetene $\frac{6}{36}$ og $\frac{1}{36}$.
- «Ikke»-spørsmål løses ofte raskest med komplementsetningen.

  Når du blir spurt om sannsynligheten for at noe ikke skjer, er det ofte raskere å regne ut sannsynligheten for at det skjer. Så trekker du fra 1.

  Slik gjør du det:

  1. Finn hendelsen som er det motsatte av det du blir spurt om.
  2. Regn ut sannsynligheten for den.
  3. Trekk fra 1.

  Eksempel: Du kaster to terninger. Hva er sannsynligheten for ikke å få sum 12? Bare ett av de 36 utfallene gir sum 12, nemlig to seksere.

  $$P(\text{ikke sum } 12) = 1 - \frac{1}{36} = \frac{35}{36}$$

  Å telle de 35 andre utfallene én for én ville tatt mye lengre tid.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Terningkast
- nivå: lett
- regel: like-sannsynlige-utfall, komplementsetningen

#### a)
Du kaster en vanlig terning. Hva er sannsynligheten for å få mer enn 4?

##### Hint
Hvilke utfall er større enn 4?

##### Løsning
De gunstige utfallene er 5 og 6.
$$P(\text{mer enn } 4) = \frac{2}{6} = \frac{1}{3}$$

##### Svar
uttrykk: 1/3

#### b)
Hva er sannsynligheten for ikke å få en sekser?

##### Hint
Bruk komplementsetningen.

##### Løsning
$$P(\text{ikke } 6) = 1 - \frac{1}{6} = \frac{5}{6}$$

##### Svar
uttrykk: 5/6

### oving-2: Hvordan kommer elevene til skolen?
- nivå: middels
- regel: like-sannsynlige-utfall, komplementsetningen

#### a)
På en skole med 400 elever går 140 elever til skolen, 180 sykler og resten blir kjørt. Vi velger en elev tilfeldig. Hva er sannsynligheten for at eleven blir kjørt?

##### Hint
Finn først hvor mange elever som blir kjørt.

##### Løsning
$400 - 140 - 180 = 80$ elever blir kjørt.
$$P(\text{kjørt}) = \frac{80}{400} = 0{,}2 = 20\,\%$$

##### Svar
uttrykk: 1/5

#### b)
Hva er sannsynligheten for at eleven ikke sykler?

##### Hint
Bruk komplementsetningen, eller tell elevene som går eller blir kjørt.

##### Løsning
$$P(\text{ikke sykler}) = 1 - \frac{180}{400} = 1 - 0{,}45 = 0{,}55 = 55\,\%$$

##### Svar
uttrykk: 11/20

## Flervalg
### flervalg-1
- regel: like-sannsynlige-utfall

I en pose ligger 4 røde, 3 grønne og 5 gule drops. Du tar ett tilfeldig. Hva er sannsynligheten for et grønt drops?

- [x] $\frac{1}{4}$
  Riktig. Det er 12 drops, og 3 av dem er grønne. $P = \frac{3}{12} = \frac{1}{4}$.
- [ ] $\frac{1}{3}$
  Det er tre farger, men fargene er ikke like sannsynlige. Tell dropsene: 3 av 12 er grønne.
- [ ] $\frac{3}{4}$
  Det er sannsynligheten for ikke grønt. Grønt er $\frac{3}{12}$.
- [ ] $\frac{3}{5}$
  Du har delt antall grønne på antall gule. Nevneren skal være alle dropsene, 12.

### flervalg-2
- regel: like-sannsynlige-utfall

Du kaster to terninger og legger sammen øynene. Hva er sannsynligheten for sum 7?

- [x] $\frac{1}{6}$
  Riktig. Sum 7 kan skje på 6 måter av 36: (1, 6), (2, 5), (3, 4), (4, 3), (5, 2) og (6, 1). $\frac{6}{36} = \frac{1}{6}$.
- [ ] $\frac{1}{11}$
  Det er 11 mulige summer, men de er ikke like sannsynlige. Sum 7 kan komme på mange flere måter enn sum 2.
- [ ] $\frac{7}{36}$
  Det er 6 par med sum 7, ikke 7. Skriv opp parene og tell.
- [ ] $\frac{1}{36}$
  Det er sannsynligheten for ett bestemt par. Sum 7 kan komme på 6 ulike måter.

### flervalg-3
- regel: komplementsetningen

Sannsynligheten for at en buss er forsinket er 0,15. Hva er sannsynligheten for at den ikke er forsinket?

- [x] 0,85
  Riktig. $P(\text{ikke forsinket}) = 1 - 0{,}15 = 0{,}85$.
- [ ] 99,85
  Du har trukket fra 100. Når sannsynligheten står som desimaltall, trekker du fra 1.
- [ ] 1,15
  Du har lagt til 1. Komplementet er $1 - P(A)$.
- [ ] 0,5
  Enten er bussen forsinket eller ikke, men de to er ikke like sannsynlige. Bruk $1 - 0{,}15$.

### flervalg-4
- regel: komplementsetningen

Du kaster to terninger. Hva er sannsynligheten for minst én sekser?

- [x] $\frac{11}{36}$
  Riktig. $P(\text{ingen sekser}) = \frac{5}{6} \cdot \frac{5}{6} = \frac{25}{36}$, så $P(\text{minst én}) = 1 - \frac{25}{36} = \frac{11}{36}$.
- [ ] $\frac{1}{3}$
  Du har lagt sammen $\frac{1}{6} + \frac{1}{6}$. Da er utfallet med to seksere telt to ganger.
- [ ] $\frac{25}{36}$
  Det er sannsynligheten for ingen sekser. Trekk fra 1: $1 - \frac{25}{36}$.
- [ ] $\frac{1}{36}$
  Det er sannsynligheten for to seksere. «Minst én» tar også med én sekser.

### flervalg-5
- regel: relativ-frekvens

Ola kaster en tegnestift 250 ganger. Den lander med spissen opp 85 ganger. Hva er den relative frekvensen for spissen opp?

- [x] 0,34
  Riktig. $\frac{85}{250} = 0{,}34$.
- [ ] 0,52
  Du har delt på antall ganger den ikke landet med spissen opp, $\frac{85}{165}$. Nevneren er alle forsøkene, 250.
- [ ] 2,94
  Du har delt antall forsøk på antall treff. Den relative frekvensen er treff delt på forsøk, og den er aldri over 1.
- [ ] 0,85
  Du har delt på 100. Ola kastet 250 ganger, så du deler på 250.

### flervalg-6
- regel: sannsynligheten-ligger-mellom-0-og-1

Hvilket tall kan ikke være en sannsynlighet?

- [x] 1,2
  Riktig. En sannsynlighet ligger alltid mellom 0 og 1. 1,2 er større enn 1.
- [ ] 0
  0 kan være en sannsynlighet. Det betyr at hendelsen er umulig.
- [ ] 1
  1 kan være en sannsynlighet. Det betyr at hendelsen er sikker.
- [ ] 0,05
  0,05 kan være en sannsynlighet. Det er 5 %, altså lite sannsynlig.

### flervalg-7
- regel: like-sannsynlige-utfall

Du har kastet en vanlig mynt fem ganger og fått kron hver gang. Hva er sannsynligheten for mynt på neste kast?

- [x] $\frac{1}{2}$
  Riktig. Mynten husker ingenting. Hvert kast har 2 like sannsynlige utfall.
- [ ] $1$
  Mynten «skylder» deg ikke mynt. Det er like sannsynlig med kron og mynt i hvert nye kast.
- [ ] $0$
  Fem kron på rad betyr ikke at mynten bare gir kron. Mynt er like sannsynlig som før.
- [ ] $\frac{1}{32}$
  $\frac{1}{32}$ er sannsynligheten for fem kron på rad før du begynner. Spørsmålet gjelder bare neste kast.

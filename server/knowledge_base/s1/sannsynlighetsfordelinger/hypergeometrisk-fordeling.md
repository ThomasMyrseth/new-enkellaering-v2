---
tittel: Hypergeometrisk fordeling
rekkefølge: 3
---
Den hypergeometriske fordelingen beskriver trekning uten tilbakelegging fra en endelig populasjon med to typer elementer. Den brukes når populasjonen er så liten at sannsynligheten endrer seg merkbart for hvert trekk.

## Regler
- **Hypergeometrisk sannsynlighet** ($N$ i alt, $m$ av typen vi teller, $n$ trekkes): $$P(X = k) = \frac{\binom{m}{k} \cdot \binom{N - m}{n - k}}{\binom{N}{n}}$$

  Populasjonen har $N$ elementer, og $m$ av dem er av typen vi teller. Du trekker $n$ uten tilbakelegging. $X$ er antall av typen i utvalget. Alle utvalg på $n$ er like sannsynlige, så du bruker gunstige delt på mulige. Gunstige utvalg får du ved å velge $k$ av de $m$ og $n - k$ av de $N - m$ andre. Mulige utvalg er alle måter å velge $n$ av $N$.

  Eksempel: En avdeling har 30 ansatte, og 12 av dem er kvinner. 5 trekkes tilfeldig til en prosjektgruppe. Sannsynligheten for nøyaktig 2 kvinner er

  $$P(X = 2) = \frac{\binom{12}{2} \cdot \binom{18}{3}}{\binom{30}{5}} = \frac{66 \cdot 816}{142\,506} \approx 0{,}378$$

  Kontroll: øverst i telleren er $12 + 18 = 30 = N$. Nederst er $2 + 3 = 5 = n$.

  Vanlig feil: å bytte om $m$ og $n$. $m$ er hvor mange av typen som finnes i populasjonen. $n$ er hvor mange du trekker.
- **Minst $k$**: $$P(X \geq k) = \sum_{i = k}^{n} P(X = i)$$

  «Minst $k$» betyr $k$ eller flere. Hendelsene $X = k$, $X = k + 1$ og så videre kan ikke skje samtidig. Derfor legger du sammen sannsynlighetene. Tegnet $\sum$ betyr «summen av», her fra $i = k$ til $i = n$.

  Er det færre ledd på den andre siden, bruker du heller komplementet: $P(X \geq k) = 1 - P(X \leq k - 1)$.

  Eksempel: 30 ansatte, 12 kvinner, og 5 trekkes. Sannsynligheten for minst 4 kvinner er

  $$P(X \geq 4) = \frac{\binom{12}{4} \cdot \binom{18}{1} + \binom{12}{5} \cdot \binom{18}{0}}{\binom{30}{5}} = \frac{8910 + 792}{142\,506} \approx 0{,}068$$

  Vanlig feil: å glemme et av leddene, eller å starte summen på feil sted. «Minst 4» starter på 4. «Mer enn 4» starter på 5.
- **Tilnærming med binomisk** ($N$ mye større enn $n$): $$p \approx \frac{m}{N}$$

  Når populasjonen er mye større enn utvalget, endres andelen nesten ikke når du trekker. Da kan du bruke binomisk fordeling med $p = \frac{m}{N}$ og $n$ forsøk. Svaret blir nesten det samme, og regningen blir enklere.

  Eksempel: Et parti på 5000 varer har 250 med feil, altså 5 %. Du trekker 10. Sannsynligheten for ingen feil er hypergeometrisk omtrent $0{,}5985$. Binomisk med $p = \frac{250}{5000} = 0{,}05$ gir

  $$P(X = 0) = 0{,}95^{10} \approx 0{,}5987$$

  Forskjellen er bare 0,0003.

  En vanlig tommelfingerregel er at utvalget bør være mindre enn omtrent 10 % av populasjonen.

  Vanlig feil: å bruke tilnærmingen når utvalget er en stor del av populasjonen. Trekker du 8 av 20, endrer andelen seg mye underveis, og binomisk fordeling gir feil svar.

## Nøkkelpunkter
- Velg hypergeometrisk når du trekker uten tilbakelegging fra en liten gruppe: søkere, elever i en klasse, lodd i en hatt.

  Trekker du fra en liten gruppe uten å legge tilbake, endrer sammensetningen seg merkbart for hvert trekk. Da gjelder ikke vilkåret om fast $p$ i binomisk fordeling. Den hypergeometriske fordelingen tar hensyn til at gruppen blir mindre.

  Fremgangsmåte: se etter et oppgitt totalantall $N$, et antall $m$ av typen og et utvalg $n$ som trekkes uten tilbakelegging. Sjekk at $n$ er en merkbar del av $N$.

  Eksempel: En bedrift har 15 søkere, og 6 av dem har erfaring. 4 trekkes til intervju. Sannsynligheten for nøyaktig 2 med erfaring er

  $$P(X = 2) = \frac{\binom{6}{2} \cdot \binom{9}{2}}{\binom{15}{4}} = \frac{15 \cdot 36}{1365} \approx 0{,}396$$

  Vanlig feil: å bruke binomisk fordeling med $p = \frac{6}{15} = 0{,}4$. Det gir $0{,}346$, som er for lite. Svaret blir feil fordi andelen endres etter hvert trekk.
- Velg binomisk når populasjonen er stor (velgere i hele landet) eller når det trekkes med tilbakelegging.

  Binomisk fordeling krever at $p$ er den samme i hvert forsøk. Det er nøyaktig oppfylt når du legger tilbake. Det er nesten oppfylt når populasjonen er stor, fordi noen få trekk knapt endrer andelen.

  Fremgangsmåte: spør om totalantallet er oppgitt og lite. Er populasjonen «hele landet», «alle kundene» eller oppgitt bare som en prosent, bruker du binomisk fordeling.

  Eksempel: 30 % av kundene i en landsdekkende kjede er medlemmer. Du velger 12 tilfeldige kunder. Antall medlemmer er tilnærmet binomisk fordelt med $n = 12$ og $p = 0{,}3$. Da er $P(X \geq 5) \approx 0{,}276$.

  Vanlig feil: å lete etter $N$ når populasjonen er stor. Er bare prosenten oppgitt, trenger du ikke $N$. Det er et tegn på at oppgaven er ment binomisk.
- I GeoGebra legger du inn populasjonsstørrelsen $N$, antall av typen $m$ og utvalgsstørrelsen $n$.

  GeoGebra trenger tre tall for å beskrive trekningen: hvor mange det er i alt, hvor mange av typen du teller, og hvor mange du trekker. Når de er lagt inn, regner programmet ut sannsynligheter for hver verdi av $X$ og for intervaller.

  Fremgangsmåte:

  1. Velg hypergeometrisk fordeling i sannsynlighetskalkulatoren.
  2. Legg inn populasjonsstørrelsen $N$, antallet av typen $m$ og utvalgsstørrelsen $n$, i den rekkefølgen.
  3. Velg intervall, for eksempel $P(X \geq 2)$.
  4. Skriv opp verdiene i svaret.

  Eksempel: Av 40 ansatte jobber 10 deltid. 6 trekkes tilfeldig. Med $N = 40$, $m = 10$ og $n = 6$ gir GeoGebra $P(X \geq 2) \approx 0{,}474$.

  Vanlig feil: å bytte om $m$ og $n$. Navnene i GeoGebra er ikke nødvendigvis de samme bokstavene som i formelen. Se på hva hvert felt betyr, ikke bare på bokstaven.
- Begrunn alltid valget av fordeling med ord fra oppgaveteksten.

  Valget mellom binomisk og hypergeometrisk fordeling avgjør svaret. Derfor er begrunnelsen en del av løsningen. Den blir overbevisende når du peker på konkrete ord i oppgaven, som «uten tilbakelegging», «av de 60 søkerne» eller «i hele landet».

  Fremgangsmåte: siter eller gjengi ordene som viser hvordan trekningen skjer. Si om populasjonen er liten eller stor i forhold til utvalget. Konkluder med fordelingen og verdiene.

  Eksempel: «Vi trekker 6 av bare 40 ansatte uten å legge tilbake. Sannsynligheten for deltid endrer seg derfor for hvert trekk. Vi bruker hypergeometrisk fordeling med $N = 40$, $m = 10$ og $n = 6$.»

  Vanlig feil: å skrive «fordi det passer» eller bare navnet på fordelingen. Begrunnelsen må vise hvorfor vilkårene er oppfylt i akkurat denne situasjonen.

## Eksamensoppgaver
### eksamen-6: Søkere til sommerjobb
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver
- regel: hypergeometrisk-sannsynlighet, minst-k

#### a)
En butikk har fått 60 søknader på sommerjobber. 12 av søkerne er under 18 år. Butikken trekker tilfeldig 8 søkere til intervju. Bestem sannsynligheten for at minst 6 av dem er 18 år eller eldre.

##### Hint
$N = 60$, og $m = 48$ søkere er 18 år eller eldre. $n = 8$ trekkes uten tilbakelegging.

##### Løsning
$$P(X \geq 6) = \sum_{k = 6}^{8} \frac{\binom{48}{k} \cdot \binom{12}{8 - k}}{\binom{60}{8}} \approx 0{,}809$$

##### Svar
tall: 0,809 ± 0,001

#### b)
Hvor mange søkere må butikken minst trekke ut for å være 90 % sikker på at minst 8 av dem er 18 år eller eldre?

##### Hint
Øk antallet $n$ som trekkes, og regn ut $P(X \geq 8)$ for hvert.

##### Løsning
Med $n = 11$ er $P(X \geq 8) \approx 0{,}860$. Med $n = 12$ er $P(X \geq 8) \approx 0{,}949$. Butikken må trekke ut minst 12 søkere.

##### Svar
tall: 12

### eksamen-7: Binomisk eller hypergeometrisk?
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING
- regel: tilnaerming-med-binomisk, hypergeometrisk-sannsynlighet, minst-k

#### a)
Ved et valg fikk parti A 25 % av stemmene i hele landet. Vi velger tilfeldig 8 personer som stemte. Bestem sannsynligheten for at minst 3 av dem stemte på parti A.

##### Hint
Populasjonen er svært stor, så sannsynligheten endrer seg nesten ikke fra trekk til trekk.

##### Løsning
Binomisk med $n = 8$ og $p = 0{,}25$:
$$P(X \geq 3) \approx 0{,}321$$

##### Svar
tall: 0,321 ± 0,001

#### b)
I en liten valgkrets stemte 180 personer, og 54 av dem stemte på parti A. Vi velger tilfeldig 8 av dem. Bestem sannsynligheten for at minst 3 stemte på parti A, og begrunn valget av metode.

##### Hint
Her er populasjonen liten, og vi trekker uten tilbakelegging.

##### Løsning
Vi trekker uten tilbakelegging fra bare 180 personer, så vi bruker hypergeometrisk fordeling med $N = 180$, $m = 54$ og $n = 8$:
$$P(X \geq 3) = \sum_{k = 3}^{8} \frac{\binom{54}{k} \cdot \binom{126}{8 - k}}{\binom{180}{8}} \approx 0{,}449$$

##### Svar
tall: 0,449 ± 0,001

## Øvingsoppgaver
### oving-4: Lodd med gevinst
- nivå: middels
- regel: hypergeometrisk-sannsynlighet

#### a)
I en hatt ligger 20 lodd, og 5 av dem gir gevinst. Du trekker 4 lodd. Bestem sannsynligheten for minst én gevinst.

##### Hint
Bruk komplementet: ingen av de 4 loddene gir gevinst.

##### Løsning
$$P(\text{ingen}) = \frac{\binom{15}{4}}{\binom{20}{4}} = \frac{1365}{4845} = \frac{91}{323}$$
$$P(\text{minst én}) = 1 - \frac{91}{323} = \frac{232}{323} \approx 0{,}718$$

##### Svar
uttrykk: 232/323

## Flervalg
### flervalg-1
- regel: hypergeometrisk-sannsynlighet

15 personer søker på en jobb, og 6 av dem er kvinner. 5 søkere trekkes tilfeldig til intervju. Hvilket uttrykk gir sannsynligheten for at nøyaktig 2 av dem er kvinner?

- [x] $\frac{\binom{6}{2} \cdot \binom{9}{3}}{\binom{15}{5}}$
  Riktig. Velg 2 av 6 kvinner og 3 av de 9 mennene, og del på antall måter å velge 5 av 15.
- [ ] $\frac{\binom{6}{2} \cdot \binom{9}{5}}{\binom{15}{5}}$
  Feil tall nederst i den andre binomialkoeffisienten. Når 2 av de 5 er kvinner, er resten av utvalget $5 - 2 = 3$ menn.
- [ ] $\frac{\binom{6}{2} \cdot \binom{15}{3}}{\binom{15}{5}}$
  Øverst i den andre binomialkoeffisienten skal det stå antall menn, $15 - 6 = 9$, ikke alle 15.
- [ ] $\binom{5}{2} \cdot 0{,}4^2 \cdot 0{,}6^3$
  Det er binomisk fordeling med $p = \frac{6}{15}$. Gruppen er liten og trekkes uten tilbakelegging, så andelen endres underveis. Svaret blir for lite.

### flervalg-2
- regel: hypergeometrisk-sannsynlighet

En klasse har 10 elever, og 4 av dem er jenter. 3 elever trekkes tilfeldig. Hva er sannsynligheten for at ingen er jenter?

- [x] $\frac{1}{6}$
  Riktig. $\frac{\binom{4}{0} \cdot \binom{6}{3}}{\binom{10}{3}} = \frac{20}{120} = \frac{1}{6}$.
- [ ] $\frac{27}{125}$
  Det er binomisk, $0{,}6^3$. Uten tilbakelegging fra 10 elever endres andelen gutter for hvert trekk.
- [ ] $\frac{1}{120}$
  Du har glemt $\binom{6}{3}$, antall måter å velge 3 av de 6 guttene.
- [ ] $\frac{3}{25}$
  Du har bare gjort tellerne mindre: $\frac{6}{10} \cdot \frac{5}{10} \cdot \frac{4}{10}$. Nevneren skal også bli én mindre for hvert trekk.

### flervalg-3
- regel: minst-k

$X$ er hypergeometrisk fordelt, og det trekkes $n = 5$. Hvilket uttrykk er lik $P(X \geq 4)$?

- [x] $P(X = 4) + P(X = 5)$
  Riktig. «Minst 4» starter på 4 og går opp til $n = 5$.
- [ ] $P(X = 5)$
  Det er «mer enn 4». «Minst 4» tar også med $X = 4$.
- [ ] $1 - P(X \leq 4)$
  Det er også bare $P(X = 5)$. Komplementet til «minst 4» er «høyst 3».
- [ ] $P(X = 4)$
  Du har glemt leddet $P(X = 5)$. Summen går fra 4 til $n$.

### flervalg-4
- regel: hypergeometrisk-sannsynlighet, minst-k

I en hatt ligger 20 lodd, og 5 av dem gir gevinst. Du trekker 3 lodd. Hva er sannsynligheten for minst én gevinst?

- [x] $\frac{137}{228}$
  Riktig. $P(\text{ingen}) = \frac{\binom{15}{3}}{\binom{20}{3}} = \frac{455}{1140} = \frac{91}{228}$, så $P(\text{minst én}) = 1 - \frac{91}{228}$.
- [ ] $\frac{37}{64}$
  Det er binomisk, $1 - 0{,}75^3$. Uten tilbakelegging fra 20 lodd endres andelen etter hvert trekk.
- [ ] $\frac{91}{228}$
  Det er sannsynligheten for ingen gevinst. Du må trekke den fra 1.
- [ ] $\frac{3}{4}$
  Du har lagt sammen $3 \cdot \frac{5}{20}$. Da telles tilfellene med flere gevinster flere ganger. Bruk komplementet.

### flervalg-5
- regel: tilnaerming-med-binomisk

I hvilken situasjon kan du bruke binomisk fordeling som tilnærming?

- [x] Du trekker 10 av 50 000 velgere.
  Riktig. Utvalget er en svært liten del av populasjonen, så andelen endrer seg nesten ikke fra trekk til trekk.
- [ ] Du trekker 8 av 20 elever.
  Utvalget er en stor del av populasjonen. Andelen endrer seg mye underveis, så du må bruke hypergeometrisk fordeling.
- [ ] Du trekker 4 av 20 lodd.
  20 lodd er en liten populasjon. Hvert trekk endrer andelen merkbart.
- [ ] Du trekker 6 av 15 søkere.
  Med bare 15 søkere gir binomisk fordeling feil svar. Bruk hypergeometrisk.

### flervalg-6
- regel: tilnaerming-med-binomisk

Av 100 000 kunder er 40 000 medlemmer. Du trekker 10 kunder, og $X$ er antall medlemmer. Hvilken binomisk fordeling er en god tilnærming?

- [x] $n = 10$ og $p = 0{,}4$
  Riktig. $n$ er hvor mange du trekker, og $p \approx \frac{m}{N} = \frac{40\,000}{100\,000}$.
- [ ] $n = 40\,000$ og $p = 0{,}4$
  Du har brukt antall medlemmer $m$ som $n$. $n$ er hvor mange du trekker, altså 10.
- [ ] $n = 10$ og $p = 0{,}0001$
  Du har delt utvalget på populasjonen. $p$ er andelen medlemmer, $\frac{m}{N} = 0{,}4$.
- [ ] $n = 100\,000$ og $p = 0{,}4$
  $n$ er ikke populasjonen. Du trekker bare 10 kunder.

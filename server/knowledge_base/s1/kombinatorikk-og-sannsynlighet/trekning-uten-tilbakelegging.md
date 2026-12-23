---
tittel: Trekning uten tilbakelegging
rekkefølge: 3
---
Når vi trekker kuler, sokker eller personer uten å legge tilbake, endres sannsynlighetene for hvert trekk. Vi kan regne med brøker trekk for trekk eller telle med kombinasjoner.

## Regler
- **Trekk for trekk**: $$P(\text{to røde}) = \frac{r}{N} \cdot \frac{r - 1}{N - 1}$$

  Når du trekker uten å legge tilbake, endrer innholdet seg etter hvert trekk. $N$ er antall elementer i alt, og $r$ er antall røde. Første trekk gir rød med sannsynlighet $\frac{r}{N}$. Er den første rød, er det én rød og én kule mindre igjen. Da er sannsynligheten for rød i andre trekk $\frac{r - 1}{N - 1}$. Du ganger fordi begge trekkene skal skje.

  Eksempel: En eske har 20 varer, og 3 av dem er defekte. Du tar ut 2 varer. Sannsynligheten for at begge er i orden, er

  $$\frac{17}{20} \cdot \frac{16}{19} = \frac{272}{380} = \frac{68}{95} \approx 0{,}72$$

  Vanlig feil: å bruke samme brøk i begge trekkene, som $\frac{17}{20} \cdot \frac{17}{20}$. Det er regningen for trekning med tilbakelegging. Uten tilbakelegging blir både teller og nevner én mindre.
- **Med kombinasjoner** ($k$ av $m$ spesielle når $n$ trekkes fra $N$): $$P = \frac{\binom{m}{k} \cdot \binom{N - m}{n - k}}{\binom{N}{n}}$$

  Formelen teller gunstige og mulige utvalg når rekkefølgen ikke betyr noe. Det er $N$ elementer, og $m$ av dem er spesielle. Du trekker $n$, og vil ha nøyaktig $k$ spesielle. Velg da $k$ av de $m$ spesielle og $n - k$ av de $N - m$ vanlige. Del på alle måter å velge $n$ av $N$.

  Eksempel: En eske har 20 varer, og 3 er defekte. Du tar ut 4. Sannsynligheten for nøyaktig én defekt er

  $$P = \frac{\binom{3}{1} \cdot \binom{17}{3}}{\binom{20}{4}} = \frac{3 \cdot 680}{4845} \approx 0{,}42$$

  Kontroll: tallene øverst i telleren skal summere til $N$ ($3 + 17 = 20$). Tallene nederst skal summere til $n$ ($1 + 3 = 4$).

  Vanlig feil: å bruke feil tall i den andre binomialkoeffisienten. Den skal ha de vanlige elementene øverst og resten av utvalget nederst.
- **Minst to like**: $$P(\text{minst to like}) = 1 - P(\text{alle forskjellige})$$

  «Minst to like» omfatter mange tilfeller: nøyaktig to like, tre like og så videre. Det motsatte er at alle er forskjellige. Det er ett tilfelle, og det er ofte lett å telle. Derfor bruker du komplementsetningen.

  Fremgangsmåte: tell utvalgene der alle er forskjellige. Del på alle mulige utvalg. Trekk fra 1.

  Eksempel: En pose har 4 røde, 4 blå, 4 grønne og 4 gule drops. Du tar 3. For at alle skal ha forskjellig farge, velger du 3 av de 4 fargene, og én av de 4 dropsene i hver farge:

  $$P(\text{alle forskjellige}) = \frac{\binom{4}{3} \cdot 4 \cdot 4 \cdot 4}{\binom{16}{3}} = \frac{256}{560} = \frac{16}{35}$$

  Da er $P(\text{minst to like}) = 1 - \frac{16}{35} = \frac{19}{35} \approx 0{,}54$.

  Vanlig feil: å regne ut bare «nøyaktig to like» og glemme at alle tre kan ha samme farge.

## Nøkkelpunkter
- Trekk for trekk passer når det er få trekk. Kombinasjoner passer når det er mange, eller når rekkefølgen er likegyldig.

  Trekk for trekk er raskt når alle trekkene skal gi samme type, for eksempel «begge røde». Skal utvalget inneholde ulike typer, kan de komme i flere rekkefølger. Da må du regne med hver rekkefølge og legge sammen. Med kombinasjoner er rekkefølgen allerede tatt hensyn til.

  Eksempel: En pose har 5 røde og 4 blå kuler. Du trekker 2. Hva er sannsynligheten for én av hver farge?

  Trekk for trekk må du ta med både rød-blå og blå-rød:

  $$\frac{5}{9} \cdot \frac{4}{8} + \frac{4}{9} \cdot \frac{5}{8} = \frac{40}{72} = \frac{5}{9}$$

  Med kombinasjoner får du det samme direkte: $\frac{\binom{5}{1} \cdot \binom{4}{1}}{\binom{9}{2}} = \frac{20}{36} = \frac{5}{9}$.

  Vanlig feil: å regne bare rød-blå trekk for trekk. Da får du halvparten av riktig svar.
- «Samme farge» betyr summen over alle fargene.

  «Samme farge» kan skje på flere måter: alle røde, alle blå eller alle grønne. Disse hendelsene kan ikke skje samtidig. Derfor regner du ut sannsynligheten for hver farge og legger sammen.

  Fremgangsmåte: list opp fargene. Regn ut sannsynligheten for at alle trukne har den fargen. Legg sammen.

  Eksempel: En skuff har 5 røde, 4 blå og 3 grønne sokker. Du tar 2. Da er

  $$P(\text{samme farge}) = \frac{5}{12} \cdot \frac{4}{11} + \frac{4}{12} \cdot \frac{3}{11} + \frac{3}{12} \cdot \frac{2}{11} = \frac{38}{132} = \frac{19}{66}$$

  Det er omtrent 0,29.

  Vanlig feil: å regne bare med den vanligste fargen. Det gir bare ett av leddene. Husk at «samme farge» betyr hvilken som helst farge, så lenge alle er like.
- Ukjente antall: sett opp sannsynligheten som et uttrykk og prøv systematisk, gjerne med et program.

  Noen oppgaver gir sannsynligheten og spør etter antallet. Da setter du opp sannsynligheten som et uttrykk med det ukjente antallet. Ofte er likningen vanskelig å løse direkte. Det er da enklere å prøve verdiene én etter én, for hånd eller med et program.

  Fremgangsmåte:

  1. Kall det ukjente antallet for eksempel $v$.
  2. Skriv sannsynligheten som et uttrykk i $v$.
  3. Prøv $v = 0, 1, 2, \ldots$ og stopp ved den første verdien som oppfyller kravet.

  Eksempel: Det er 10 lodd, og du kjøper 2. Hvor mange vinnerlodd $v$ må det minst være for at $P(\text{minst én gevinst}) \geq 0{,}5$?

  $$P(\text{minst én gevinst}) = 1 - \frac{10 - v}{10} \cdot \frac{9 - v}{9}$$

  $v = 2$ gir omtrent $0{,}378$, og $v = 3$ gir omtrent $0{,}533$. Svaret er 3 vinnerlodd. Et program gjør det samme:

  ```python
  for v in range(11):
      p = 1 - (10 - v) / 10 * (9 - v) / 9
      if p >= 0.5:
          print(v, p)
          break
  ```

  Vanlig feil: å finne én verdi som passer, uten å sjekke at de mindre verdiene ikke gjør det.
- Dette er grunnlaget for den [hypergeometriske fordelingen](kb:s1/sannsynlighetsfordelinger/hypergeometrisk-fordeling).

  Kombinasjonsformelen gir sannsynligheten for nøyaktig $k$ spesielle i utvalget. La $X$ være antall spesielle. Regner du ut sannsynligheten for hver mulig verdi av $X$, får du en sannsynlighetsfordeling. Den heter den hypergeometriske fordelingen.

  Eksempel: En eske har 20 varer, og 3 er defekte. Du tar ut 4, og $X$ er antall defekte. Formelen gir

  $$P(X = 0) \approx 0{,}491, \quad P(X = 1) \approx 0{,}421, \quad P(X = 2) \approx 0{,}084, \quad P(X = 3) \approx 0{,}004$$

  Sannsynlighetene summerer til 1, slik de skal i en fordeling.

  Med fordelingen kan du svare på spørsmål som «høyst én defekt» eller «minst to defekte» ved å legge sammen sannsynligheter. Det samme kan CAS eller sannsynlighetskalkulatoren gjøre.

  Vanlig feil: å bruke binomisk fordeling her. Den forutsetter at sannsynligheten er den samme i hvert trekk. Uten tilbakelegging endrer den seg.

## Eksamensoppgaver
### eksamen-5: Sokker i en skuff
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING
- regel: trekk-for-trekk, minst-to-like, med-kombinasjoner

#### a)
I en skuff ligger 5 røde, 4 blå og 3 grønne sokker. Du tar 2 sokker tilfeldig. Bestem sannsynligheten for at begge er røde.

##### Hint
Det er 12 sokker. Regn trekk for trekk.

##### Løsning
$$P = \frac{5}{12} \cdot \frac{4}{11} = \frac{20}{132} = \frac{5}{33}$$

##### Svar
uttrykk: 5/33

#### b)
Du tar 3 sokker tilfeldig. Bestem sannsynligheten for at minst 2 av dem har samme farge.

##### Hint
Bruk komplementet: alle tre har forskjellig farge.

##### Løsning
$$P(\text{alle forskjellige}) = \frac{5 \cdot 4 \cdot 3}{\binom{12}{3}} = \frac{60}{220} = \frac{3}{11}$$
$$P(\text{minst to like}) = 1 - \frac{3}{11} = \frac{8}{11}$$

##### Svar
uttrykk: 8/11

### eksamen-6: Hvor mange kuler er det i boksen?
- eksamen: S1 vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S1_2024_V%C3%A5r_L%C3%98SNING
- regel: trekk-for-trekk

#### a)
En boks inneholder et ukjent antall røde og hvite kuler. Du trekker tre kuler uten tilbakelegging. Hva er det minste antallet kuler boksen kan inneholde, og hvor mange er da hvite og røde, dersom sannsynligheten for at alle tre er hvite skal ligge mellom 20 % og 21 %?

##### Hint
Med $h$ hvite og $N$ kuler i alt er $P = \frac{h}{N} \cdot \frac{h - 1}{N - 1} \cdot \frac{h - 2}{N - 2}$. Prøv systematisk med et program.

##### Løsning
```python
from math import comb

funnet = False
for N in range(3, 100):
    for h in range(3, N + 1):
        p = comb(h, 3) / comb(N, 3)
        if 0.20 < p < 0.21 and not funnet:
            print(N, h, p)
            funnet = True
```
Programmet gir $N = 18$ og $h = 11$:
$$\frac{11}{18} \cdot \frac{10}{17} \cdot \frac{9}{16} = \frac{990}{4896} \approx 0{,}202$$
Boksen må inneholde minst 18 kuler: 11 hvite og 7 røde.

##### Svar
[Kuler i alt] tall: 18
[Hvite] tall: 11
[Røde] tall: 7

## Øvingsoppgaver
### oving-5: Gruppe med gutter og jenter
- nivå: middels
- regel: med-kombinasjoner

#### a)
Fra 6 gutter og 4 jenter trekkes 3 personer tilfeldig. Bestem sannsynligheten for at nøyaktig 2 er gutter.

##### Hint
Velg 2 av 6 gutter og 1 av 4 jenter, og del på antall måter å velge 3 av 10.

##### Løsning
$$P = \frac{\binom{6}{2} \cdot \binom{4}{1}}{\binom{10}{3}} = \frac{15 \cdot 4}{120} = \frac{1}{2}$$

##### Svar
tall: 0,5

## Flervalg
### flervalg-1
- regel: trekk-for-trekk

En pose har 6 røde og 4 blå kuler. Du trekker 2 kuler uten tilbakelegging. Hva er sannsynligheten for at begge er røde?

- [x] $\frac{1}{3}$
  Riktig. $\frac{6}{10} \cdot \frac{5}{9} = \frac{30}{90} = \frac{1}{3}$.
- [ ] $\frac{9}{25}$
  $\frac{6}{10} \cdot \frac{6}{10}$ er regningen med tilbakelegging. Uten tilbakelegging blir både teller og nevner én mindre i andre trekk.
- [ ] $\frac{3}{10}$
  Du har bare gjort telleren én mindre. Etter første trekk er det 9 kuler igjen, så nevneren er 9.
- [ ] $\frac{2}{3}$
  Du har ganget med 2 for to rekkefølger. To røde kan bare komme i én rekkefølge: rød, så rød.

### flervalg-2
- regel: trekk-for-trekk, med-kombinasjoner

Samme pose: 6 røde og 4 blå. Du trekker 2 kuler uten tilbakelegging. Hva er sannsynligheten for én av hver farge?

- [x] $\frac{8}{15}$
  Riktig. Rød-blå og blå-rød: $2 \cdot \frac{6}{10} \cdot \frac{4}{9} = \frac{48}{90} = \frac{8}{15}$. Med kombinasjoner: $\frac{\binom{6}{1}\binom{4}{1}}{\binom{10}{2}} = \frac{24}{45}$.
- [ ] $\frac{4}{15}$
  Du har bare regnet rød-blå. Blå-rød gir like mye, så svaret er det dobbelte.
- [ ] $\frac{6}{25}$
  Du har regnet med tilbakelegging og bare én rekkefølge. Nevneren i andre trekk er 9, og du må ta med begge rekkefølgene.
- [ ] $\frac{12}{25}$
  Begge rekkefølgene er med, men du har regnet med tilbakelegging. Etter første trekk er det 9 kuler igjen.

### flervalg-3
- regel: med-kombinasjoner

En eske har 8 røde og 4 blå kuler. Du trekker 4 kuler. Hvilket uttrykk gir sannsynligheten for nøyaktig 1 blå?

- [x] $\frac{\binom{4}{1} \binom{8}{3}}{\binom{12}{4}}$
  Riktig. Velg 1 av 4 blå og 3 av 8 røde, og del på antall måter å trekke 4 av 12.
- [ ] $\frac{\binom{4}{1} \binom{8}{4}}{\binom{12}{4}}$
  Feil tall nederst i den andre binomialkoeffisienten. Når 1 av de 4 trukne er blå, er bare 3 røde: $\binom{8}{3}$.
- [ ] $\frac{\binom{4}{1} \binom{12}{3}}{\binom{12}{4}}$
  Den andre binomialkoeffisienten skal ha de røde øverst, 8, ikke alle 12. Svaret blir over 1.
- [ ] $\frac{\binom{4}{1}}{\binom{12}{4}}$
  Du har glemt å velge de røde. Hvert utvalg består av 1 blå og 3 røde, så du ganger med $\binom{8}{3}$.

### flervalg-4
- regel: minst-to-like

En skuff har 4 røde, 4 blå og 4 grønne sokker. Du tar 3 sokker. Hva er sannsynligheten for at minst to har samme farge?

- [x] $\frac{39}{55}$
  Riktig. $P(\text{alle forskjellige}) = \frac{4 \cdot 4 \cdot 4}{\binom{12}{3}} = \frac{64}{220} = \frac{16}{55}$, så svaret er $1 - \frac{16}{55}$.
- [ ] $\frac{16}{55}$
  Det er sannsynligheten for at alle er forskjellige. Du må trekke den fra 1.
- [ ] $\frac{36}{55}$
  Det er «nøyaktig to like». Du har glemt at alle tre kan ha samme farge. Komplementet tar med begge deler.
- [ ] $\frac{157}{165}$
  Du har regnet $\frac{4}{12} \cdot \frac{4}{11} \cdot \frac{4}{10}$ for alle forskjellige, men det er bare én rekkefølge av fargene. Det er $3! = 6$ rekkefølger.

### flervalg-5
- regel: med-kombinasjoner

En pose har 5 røde og 3 blå kuler. Du trekker 2 kuler. Hva er sannsynligheten for at begge har samme farge?

- [x] $\frac{13}{28}$
  Riktig. «Samme farge» er to røde eller to blå: $\frac{\binom{5}{2} + \binom{3}{2}}{\binom{8}{2}} = \frac{10 + 3}{28}$.
- [ ] $\frac{5}{14}$
  Du har bare regnet med to røde. «Samme farge» betyr også to blå.
- [ ] $\frac{17}{32}$
  Du har regnet med tilbakelegging: $\left(\frac{5}{8}\right)^2 + \left(\frac{3}{8}\right)^2$. Uten tilbakelegging bruker du $\binom{8}{2}$ i nevneren.
- [ ] $\frac{3}{28}$
  Du har bare regnet med to blå. Legg til sannsynligheten for to røde.

### flervalg-6
- regel: trekk-for-trekk

Samme pose: 5 røde og 3 blå. Du trekker 3 kuler uten tilbakelegging. Hva er sannsynligheten for at alle er røde?

- [x] $\frac{5}{28}$
  Riktig. $\frac{5}{8} \cdot \frac{4}{7} \cdot \frac{3}{6} = \frac{60}{336} = \frac{5}{28}$.
- [ ] $\frac{125}{512}$
  $\left(\frac{5}{8}\right)^3$ gjelder med tilbakelegging. Uten blir både teller og nevner én mindre for hvert trekk.
- [ ] $\frac{15}{128}$
  Du har bare gjort tellerne mindre. Nevneren skal også bli én mindre for hvert trekk: 8, 7, 6.
- [ ] $\frac{15}{28}$
  Du har ganget med 3 for rekkefølger. Tre røde kan bare komme i én rekkefølge.

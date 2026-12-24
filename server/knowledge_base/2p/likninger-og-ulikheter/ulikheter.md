---
tittel: Ulikheter
rekkefølge: 3
---
En ulikhet har mange løsninger, ofte et helt intervall. Den løses nesten som en likning, men ulikhetstegnet snur når du ganger eller deler med et negativt tall. Grafisk leser du av hvor en graf ligger over eller under en annen.

## Regler
- **Legg til og trekk fra** (tegnet står): $$a < b \quad\Rightarrow\quad a + c < b + c$$

  Ulikheten $a < b$ betyr at $a$ ligger til venstre for $b$ på tallinjen. Legger du til det samme tallet $c$ på begge sider, flytter du begge tallene like langt. Da ligger $a + c$ fortsatt til venstre for $b + c$. Det samme gjelder når du trekker fra. Ulikhetstegnet står derfor som det er.

  Bruk regelen for å flytte ledd fra den ene siden til den andre, akkurat som i en likning.

  Eksempel: løs $x - 5 < 8$. Legg til 5 på begge sider:

  $$x - 5 + 5 < 8 + 5 \quad\Rightarrow\quad x < 13$$

  Alle tall som er mindre enn 13, er løsninger.

  Vanlig feil: å skrive svaret som $x = 13$. En ulikhet har vanligvis uendelig mange løsninger.
- **Gange eller dele med et positivt tall** ($c > 0$, tegnet står): $$a < b \quad\Rightarrow\quad a \cdot c < b \cdot c$$

  Ganger du begge sider med et positivt tall $c$, blir begge tallene $c$ ganger så store. Det minste tallet er fortsatt minst. Tegnet står. Det samme gjelder når du deler med et positivt tall.

  Tenk på et eksempel: $3 < 5$. Ganger du med 2, får du $6 < 10$. Det stemmer fortsatt.

  Bruk regelen når du skal få $x$ alene og tallet foran $x$ er positivt.

  Eksempel: løs $4x \leq 28$. Del begge sider på 4:

  $$\frac{4x}{4} \leq \frac{28}{4} \quad\Rightarrow\quad x \leq 7$$

  Tegnet $\leq$ betyr «mindre enn eller lik». Her er også $x = 7$ en løsning.

  Vanlig feil: å snu tegnet når tallet er positivt. Tegnet snur bare når du ganger eller deler med et negativt tall.
- **Gange eller dele med et negativt tall** ($c < 0$, tegnet snur): $$a < b \quad\Rightarrow\quad a \cdot c > b \cdot c$$

  Når du ganger med et negativt tall, speiles tallene om null på tallinjen. Da bytter de plass. Det som lå lengst til venstre, ligger nå lengst til høyre. Derfor må ulikhetstegnet snu. For eksempel er $2 < 5$, men $-2 > -5$.

  Bruk regelen når tallet foran $x$ er negativt og du deler på det.

  Eksempel: løs $-3x > 12$. Del begge sider på $-3$, og snu tegnet:

  $$x < \frac{12}{-3} \quad\Rightarrow\quad x < -4$$

  Kontroller med $x = -5$: $-3 \cdot (-5) = 15$, og $15 > 12$. Det stemmer.

  Vanlig feil: å glemme å snu tegnet. Du kan også unngå problemet ved å samle $x$-leddene på den siden der de blir positive.
- **Grafisk løsning**: $f(x) < g(x)$ der grafen til $f$ ligger under grafen til $g$. Grensene er $x$-verdiene der $$f(x) = g(x)$$

  $f(x) < g(x)$ betyr at funksjonsverdien til $f$ er mindre enn funksjonsverdien til $g$. I et koordinatsystem er det der grafen til $f$ ligger under grafen til $g$. Grafene bytter plass bare der de skjærer hverandre. Derfor er skjæringspunktene grensene for løsningen.

  Slik gjør du det:
  1. Tegn begge grafene, for eksempel i GeoGebra.
  2. Finn $x$-verdiene der $f(x) = g(x)$.
  3. Se hvilken graf som ligger nederst på hver side av skjæringspunktene.
  4. Skriv opp de $x$-verdiene der $f$ ligger under $g$.

  Eksempel: $f(x) = 2x + 1$ og $g(x) = 7 - x$. Grafene skjærer hverandre der $2x + 1 = 7 - x$, altså i $x = 2$. Til venstre for $x = 2$ ligger $f$ under $g$. Løsningen av $f(x) < g(x)$ er $x < 2$.

  Vanlig feil: å se på hvor grafen ligger under $x$-aksen. Det er bare riktig når $g(x) = 0$.

## Nøkkelpunkter
- Skriv svaret som en ulikhet eller et intervall, for eksempel $0 < x < 3$.

  Løsningen av en ulikhet er som regel mange tall. Du må derfor skrive den slik at det er tydelig hvilke tall som er med. Det kan du gjøre som en ulikhet, for eksempel $0 < x < 3$, eller som et intervall.

  I intervaller betyr klammen $[$ eller $]$ at endepunktet er med. Vinkelparentesen $\langle$ eller $\rangle$ betyr at endepunktet ikke er med.

  Slik gjør du det:
  1. Finn grensene.
  2. Avgjør om hver grense er med: $\leq$ og $\geq$ tar den med, mens $<$ og $>$ ikke gjør det.
  3. Skriv svaret.

  Eksempel: løsningen $-1 \leq x < 4$ kan også skrives som

  $$x \in [-1, 4\rangle$$

  $-1$ er med, men $4$ er ikke med.

  Vanlig feil: å bruke feil parentes, slik at et endepunkt kommer med når det ikke skal. Sjekk hver grense for seg.
- Test ett tall inne i løsningsområdet og ett utenfor for å sjekke svaret.

  Det er lett å få ulikhetstegnet feil vei, for eksempel når du deler med et negativt tall. En rask test avslører det. Velg et tall som skal være en løsning, og et tall som ikke skal være det. Sett begge inn i den opprinnelige ulikheten.

  Slik gjør du det:
  1. Velg et tall inne i løsningsområdet. Ulikheten skal stemme.
  2. Velg et tall utenfor. Ulikheten skal ikke stemme.
  3. Vil du sjekke grensen, setter du inn selve grensen. Da avgjør du om tegnet skal være $<$ eller $\leq$.

  Eksempel: $2x - 1 > 5$ gir $x > 3$. Test $x = 4$: $2 \cdot 4 - 1 = 7$, og $7 > 5$ stemmer. Test $x = 0$: $2 \cdot 0 - 1 = -1$, og $-1 > 5$ stemmer ikke. Svaret er riktig.

  Vanlig feil: å bare teste et tall inne i området. Er tegnet feil vei, kan også et slikt tall stemme. Test derfor begge sider.
- I praktiske oppgaver gir svaret ofte hele tall, for eksempel «færre enn 7 timer», altså 6 timer eller mindre.

  I praktiske situasjoner kan du ofte bare ha hele antall, for eksempel billetter, timer eller personer. Da må du tolke svaret fra ulikheten. Er løsningen $x < 7$ og du bare kan ha hele timer, er svaret 6 timer eller mindre.

  Slik gjør du det:
  1. Løs ulikheten som vanlig.
  2. Spør om svaret må være et helt tall.
  3. Velg de hele tallene som oppfyller ulikheten.
  4. Svar med en hel setning.

  Eksempel: du har 500 kroner, og en kinobillett koster 120 kroner. Hvor mange billetter har du råd til?

  $$120x \leq 500 \quad\Rightarrow\quad x \leq \frac{500}{120} \approx 4{,}17$$

  Du har råd til høyst 4 billetter.

  Vanlig feil: å runde av til 5 billetter. Det koster 600 kroner, som er mer enn du har. Rund alltid av i den retningen som oppfyller ulikheten.
- Når du lager en ulikhet ut fra grafer, finn først skjæringspunktene. De er grensene.

  Når du skal lese en ulikhet ut av to grafer, er skjæringspunktene det viktigste. Der er de to funksjonene like store. Mellom skjæringspunktene er det den ene grafen som ligger øverst hele tiden. Derfor er skjæringspunktene grensene for løsningsområdet.

  Slik gjør du det:
  1. Finn $x$-verdiene til skjæringspunktene.
  2. Velg et tall mellom dem, og se hvilken funksjon som er størst der.
  3. Gjør det samme på utsiden av skjæringspunktene.
  4. Skriv ulikheten og løsningen.

  Eksempel: $f(x) = x^2$ og $g(x) = x + 2$ skjærer hverandre i $x = -1$ og $x = 2$. Test $x = 0$: $f(0) = 0$ og $g(0) = 2$, så $f$ ligger under $g$. Test $x = 3$: $f(3) = 9$ og $g(3) = 5$, så $f$ ligger over $g$. Altså er

  $$f(x) < g(x) \quad\text{for}\quad -1 < x < 2$$

  Vanlig feil: å bruke skjæringspunktene med $x$-aksen i stedet for skjæringspunktene mellom de to grafene.

## Eksamensoppgaver
### eksamen-5: Lag og løs likninger og ulikheter
- eksamen: 2P vår 2023
- dato: 2023-05-23
- del: 1
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V23_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/2P_2023_V%C3%A5r_L%C3%98SNING
- regel: grafisk-losning

#### a)
Gitt funksjonene $$f(x) = x + 2 \qquad g(x) = x^2 - 2x + 2 \qquad h(x) = -x + 6$$
Bruk to av funksjonene til å lage en likning som har to løsninger. Løs likningen.

##### Hint
En rett linje og en parabel kan skjære hverandre i to punkter. Prøv $g(x) = f(x)$.

##### Løsning
$$x^2 - 2x + 2 = x + 2 \quad\Rightarrow\quad x^2 - 3x = 0 \quad\Rightarrow\quad x(x - 3) = 0$$
Likningen $g(x) = f(x)$ har løsningene $x = 0$ og $x = 3$. Grafene skjærer hverandre i $(0, 2)$ og $(3, 5)$.

##### Svar
løsninger: 0; 3

#### b)
Bruk to av funksjonene til å lage en ulikhet som bare har positive løsninger. Løs ulikheten, og argumenter for at løsningen er riktig.

##### Hint
Mellom skjæringspunktene fra a) ligger den ene grafen under den andre.

##### Løsning
Vi velger $g(x) < f(x)$, altså $x^2 - 3x < 0$. Mellom $x = 0$ og $x = 3$ ligger parabelen under linjen. Test $x = 1$: $g(1) = 1$ og $f(1) = 3$, så $g(1) < f(1)$. Test $x = 4$: $g(4) = 10$ og $f(4) = 6$, så ulikheten stemmer ikke der.

Løsningen er $0 < x < 3$. Alle løsningene er positive.

## Øvingsoppgaver
### oving-4: Når lønner det seg?
- nivå: middels
- regel: legg-til-og-trekk-fra, gange-eller-dele-med-et-positivt-tall

#### a)
Treningssenter A koster 300 kroner per måned pluss 50 kroner per time. Treningssenter B koster 650 kroner per måned uansett hvor mye du trener. Hvor mange timer kan du trene per måned for at A skal være billigst?

##### Hint
La $x$ være antall timer. Sett opp $300 + 50x < 650$.

##### Løsning
$$300 + 50x < 650 \quad\Rightarrow\quad 50x < 350 \quad\Rightarrow\quad x < 7$$
A er billigst når du trener færre enn 7 timer per måned, altså 6 timer eller mindre i hele timer. Ved 7 timer koster de det samme.

##### Svar
[flest hele timer] tall: 6

### oving-5: Ulikhet der tegnet snur
- nivå: vanskelig
- regel: legg-til-og-trekk-fra, gange-eller-dele-med-et-negativt-tall

#### a)
Løs ulikheten $$12 - 3x \geq 2x - 8$$

##### Hint
Samle $x$-leddene på venstre side. Hva skjer når du deler med et negativt tall?

##### Løsning
$$-3x - 2x \geq -8 - 12 \quad\Rightarrow\quad -5x \geq -20$$
Vi deler med $-5$, og tegnet snur:
$$x \leq 4$$
Test $x = 0$: $12 \geq -8$ stemmer. Test $x = 5$: $-3 \geq 2$ stemmer ikke.

## Flervalg
### flervalg-1
- regel: legg-til-og-trekk-fra

Løs ulikheten $x - 5 < 8$.

- [x] $x < 13$
  Riktig. Legg til 5 på begge sider: $x < 8 + 5 = 13$.
- [ ] $x < 3$
  Du har trukket fra 5 i stedet for å legge til. Gjør det motsatte av $-5$, altså $+5$.
- [ ] $x = 13$
  En ulikhet har vanligvis uendelig mange løsninger. Alle tall mindre enn 13 passer.
- [ ] $x > 13$
  Du har snudd tegnet. Tegnet står når du legger til eller trekker fra.

### flervalg-2
- regel: gange-eller-dele-med-et-positivt-tall

Løs ulikheten $4x \leq 28$.

- [x] $x \leq 7$
  Riktig. Del begge sider på 4. Tallet er positivt, så tegnet står.
- [ ] $x \geq 7$
  Du har snudd tegnet, men 4 er positivt. Tegnet snur bare når du deler med et negativt tall.
- [ ] $x \leq 24$
  Du har trukket fra 4 i stedet for å dele. $4x$ betyr $4 \cdot x$, så du må dele på 4.
- [ ] $x < 7$
  Du har mistet «eller lik». Med $\leq$ er også $x = 7$ en løsning: $4 \cdot 7 = 28$.

### flervalg-3
- regel: gange-eller-dele-med-et-negativt-tall

Løs ulikheten $-3x > 12$.

- [x] $x < -4$
  Riktig. Del på $-3$ og snu tegnet: $x < \frac{12}{-3} = -4$. Kontroll med $x = -5$: $15 > 12$.
- [ ] $x > -4$
  Du har glemt å snu tegnet. Når du deler med et negativt tall, snur tegnet. Kontroll med $x = 0$: $0 > 12$ stemmer ikke.
- [ ] $x < 4$
  Du har snudd tegnet, men mistet fortegnet: $\frac{12}{-3} = -4$.
- [ ] $x > 15$
  Du har lagt til 3 i stedet for å dele på $-3$. $-3x$ betyr $-3 \cdot x$.

### flervalg-4
- regel: gange-eller-dele-med-et-negativt-tall, legg-til-og-trekk-fra

Løs ulikheten $12 - 3x \geq 2x - 8$.

- [x] $x \leq 4$
  Riktig. $-3x - 2x \geq -8 - 12$ gir $-5x \geq -20$. Del på $-5$ og snu tegnet: $x \leq 4$.
- [ ] $x \geq 4$
  Du har glemt å snu tegnet da du delte på $-5$. Test $x = 5$: $-3 \geq 2$ stemmer ikke.
- [ ] $x \leq -4$
  Du har fått feil fortegn på høyre side. $-8 - 12 = -20$, og $\frac{-20}{-5} = 4$.
- [ ] $x \leq 20$
  Du har glemt å dele på $-5$. $-5x \geq -20$ må deles på $-5$.

### flervalg-5
- regel: grafisk-losning

Grafene til $f(x) = 2x + 1$ og $g(x) = 7 - x$ skjærer hverandre i $(2, 5)$. For hvilke $x$ er $f(x) < g(x)$?

- [x] $x < 2$
  Riktig. Til venstre for $x = 2$ ligger grafen til $f$ under grafen til $g$. Test $x = 0$: $1 < 7$.
- [ ] $x > 2$
  Der ligger $f$ over $g$. Test $x = 3$: $f(3) = 7$ og $g(3) = 4$, så $f(3) > g(3)$.
- [ ] $x < -0{,}5$
  Du har funnet der $f$ ligger under $x$-aksen. Sammenlign med grafen til $g$, ikke med $x$-aksen.
- [ ] $x < 5$
  5 er $y$-verdien i skjæringspunktet. Grensen er $x$-verdien, $x = 2$.

### flervalg-6
- regel: grafisk-losning

Grafene til $f(x) = x^2$ og $g(x) = x + 2$ skjærer hverandre i $x = -1$ og $x = 2$. For hvilke $x$ er $f(x) < g(x)$?

- [x] $-1 < x < 2$
  Riktig. Test $x = 0$: $f(0) = 0$ og $g(0) = 2$, så $f$ ligger under $g$ mellom skjæringspunktene.
- [ ] $x < -1$ eller $x > 2$
  Der ligger $f$ over $g$. Test $x = 3$: $f(3) = 9$ og $g(3) = 5$.
- [ ] $-2 < x < 0$
  Du har brukt nullpunktene til grafene. Grensene er skjæringspunktene mellom de to grafene.
- [ ] $x < 2$
  Du har bare tatt med én grense. Test $x = -2$: $f(-2) = 4$ og $g(-2) = 0$, så der er $f$ over $g$.

### flervalg-7
- regel: gange-eller-dele-med-et-positivt-tall

Du har 500 kroner, og en kinobillett koster 120 kroner. Ulikheten $120x \leq 500$ gir $x \leq 4{,}17$. Hvor mange billetter har du råd til?

- [x] Høyst 4 billetter
  Riktig. Du kan bare kjøpe hele billetter, og 4 billetter koster 480 kroner.
- [ ] 5 billetter
  Du har rundet av oppover. 5 billetter koster 600 kroner, som er mer enn du har.
- [ ] $4{,}17$ billetter
  Du kan ikke kjøpe en del av en billett. Velg det største hele tallet som oppfyller ulikheten.
- [ ] Minst 4 billetter
  Ulikheten sier $x \leq 4{,}17$, altså høyst. Med 6 billetter har du ikke råd.

---
tittel: Ulikheter og fortegnslinjer
rekkefølge: 3
---
En ulikhet spør hvor et uttrykk er positivt eller negativt. For andregradsulikheter finner vi nullpunktene først og bruker fortegnslinje eller grafen.

## Regler
- **Gange eller dele med et negativt tall** snur ulikhetstegnet: $$-2x \leq 6 \quad\Leftrightarrow\quad x \geq -3$$

  En ulikhet sier hvilken side som er størst. Ganger eller deler du begge sider med et negativt tall, bytter alle tallene fortegn. Da bytter de også rekkefølge på tallinjen, og det største blir det minste. Derfor må ulikhetstegnet snus.

  Med tall: $2 < 5$. Ganger du med $-1$, får du $-2$ og $-5$. Nå er $-2 > -5$, så tegnet har snudd.

  Å legge til eller trekke fra et tall på begge sider endrer ikke tegnet.

  Eksempel:

  $$3 - 4x > 15 \;\Leftrightarrow\; -4x > 12 \;\Leftrightarrow\; x < -3$$

  Sjekk med $x = -4$, som skal være med: $3 + 16 = 19 > 15$. Det stemmer.

  Vanlig feil: å glemme å snu tegnet. Da får du $x > -3$. Sjekk med $x = 0$: $3 > 15$ er usant, så det svaret er feil.
- **Fortegn for et produkt** ($x_1 < x_2$): $$(x - x_1)(x - x_2) < 0 \quad\Leftrightarrow\quad x_1 < x < x_2$$

  Et produkt av to faktorer er negativt når faktorene har ulikt fortegn. Faktoren $x - x_1$ er positiv når $x > x_1$, og $x - x_2$ er positiv når $x > x_2$. Mellom $x_1$ og $x_2$ er den første positiv og den andre negativ. Da er produktet negativt. Utenfor har begge faktorene samme fortegn, og produktet er positivt.

  Bruk dette når uttrykket er faktorisert og den andre siden av ulikheten er 0.

  Eksempel: $(x + 2)(x - 4) < 0$. Nullpunktene er $x_1 = -2$ og $x_2 = 4$, så

  $$-2 < x < 4$$

  Sjekk med $x = 0$: $2 \cdot (-4) = -8 < 0$. Det stemmer.

  Vanlig feil: å bruke regelen når det står et negativt tall foran. $-(x - 1)(x - 4) < 0$ betyr at $(x - 1)(x - 4) > 0$. Løsningen er da $x < 1$ eller $x > 4$.
- **Andregradsulikhet med $a > 0$** (nullpunkter $x_1 < x_2$): $$ax^2 + bx + c > 0 \quad\Leftrightarrow\quad x < x_1 \text{ eller } x > x_2$$

  Med $a > 0$ vender parabelen den hule siden opp. Den ligger under $x$-aksen mellom nullpunktene og over $x$-aksen utenfor dem. Uttrykket er altså positivt til venstre for $x_1$ og til høyre for $x_2$. Det følger også av regelen over, fordi $ax^2 + bx + c = a(x - x_1)(x - x_2)$, og $a > 0$ endrer ikke fortegnet.

  Er $a < 0$, er det omvendt: uttrykket er positivt mellom nullpunktene. Har uttrykket ingen nullpunkter og $a > 0$, er det positivt for alle $x$.

  Eksempel: $x^2 - 2x - 3 > 0$. Nullpunktene er $x = -1$ og $x = 3$, så

  $$x < -1 \quad \text{eller} \quad x > 3$$

  Vanlig feil: å skrive $-1 > x > 3$. Ingen tall er både mindre enn $-1$ og større enn $3$. Bruk «eller» når svaret består av to deler.

## Nøkkelpunkter
- Samle alt på én side så den andre siden er 0, og faktoriser.

  Fortegnslinjer og grafen forteller når et uttrykk er positivt eller negativt, altså hvordan det forholder seg til 0. Står det noe annet enn 0 på den andre siden, kan du ikke lese av svaret. Flytt derfor alt over på én side først. Faktoriser så, slik at du ser nullpunktene.

  Fremgangsmåte:

  1. Flytt alle ledd over, så den ene siden er 0.
  2. Faktoriser, med nullpunktene eller kvadratsetningene.
  3. Lag fortegnslinje eller skisse, og les av.

  Eksempel: $x^2 > 2x + 8$ gir

  $$x^2 - 2x - 8 > 0 \;\Leftrightarrow\; (x - 4)(x + 2) > 0$$

  Uttrykket er positivt utenfor nullpunktene, altså for $x < -2$ eller $x > 4$.

  Vanlig feil: å dele på $x$ eller ta kvadratroten på begge sider. Du vet ikke fortegnet til $x$, så du vet ikke om tegnet skal snus.
- Lag fortegnslinje for hver faktor og for produktet. Grafen gir samme svar: der parabelen ligger over $x$-aksen, er uttrykket positivt.

  En fortegnslinje viser hvor et uttrykk er positivt og negativt. Lag én linje for hver faktor. Hver faktor skifter fortegn i sitt nullpunkt. Under dem lager du linjen for produktet. Der faktorene har likt fortegn, er produktet positivt. Der de har ulikt fortegn, er det negativt. Marker nullpunktene med 0.

  Fremgangsmåte for $(x + 1)(x - 3)$:

  1. $x + 1$ er negativ til venstre for $-1$ og positiv til høyre.
  2. $x - 3$ er negativ til venstre for $3$ og positiv til høyre.
  3. Produktet er positivt for $x < -1$, negativt for $-1 < x < 3$ og positivt for $x > 3$.

  Grafen gir samme svar. $y = (x + 1)(x - 3)$ er en parabel med nullpunktene $-1$ og $3$ og hul side opp. Den ligger over $x$-aksen der uttrykket er positivt.

  Eksempel: $(x + 1)(x - 3) \leq 0$ gir $-1 \leq x \leq 3$.

  Vanlig feil: å lage fortegnslinje bare for produktet, uten faktorene. Da er det lett å gjette feil.
- Ta med endepunktene når tegnet er $\leq$ eller $\geq$.

  I nullpunktene er uttrykket lik 0. Står det $<$ eller $>$, skal uttrykket være strengt negativt eller strengt positivt. Da er nullpunktene ikke med. Står det $\leq$ eller $\geq$, er også 0 tillatt, og nullpunktene skal være med.

  I intervallnotasjon viser hakeparentesene $[$ og $]$ at endepunktet er med. Vinkelparentesene $\langle$ og $\rangle$ viser at det ikke er med.

  Eksempel: $x^2 - 4 \geq 0$, altså $(x + 2)(x - 2) \geq 0$:

  $$x \leq -2 \quad \text{eller} \quad x \geq 2$$

  Med $>$ i stedet blir svaret $x < -2$ eller $x > 2$.

  Vanlig feil: å glemme endepunktene når tegnet er $\geq$. Sjekk med $x = -2$: $4 - 4 = 0 \geq 0$, så $-2$ skal være med.
- Skriv svaret som ulikhet eller intervall, for eksempel $-3 < x < 5$ eller $x \in \langle -3, 5 \rangle$.

  Løsningen av en ulikhet er en mengde tall, ikke ett tall. Du kan skrive den som en ulikhet, for eksempel $-3 < x < 5$, eller som et intervall, $x \in \langle -3, 5 \rangle$. Begge betyr alle tall mellom $-3$ og $5$, uten endepunktene.

  Intervallnotasjon: $[a, b]$ har med begge endepunktene, og $\langle a, b \rangle$ har med ingen av dem. $[a, b\rangle$ har med $a$, men ikke $b$. Et intervall uten ende skrives med pil, for eksempel $[2, \rightarrow\rangle$.

  Eksempel: $x \leq -2$ eller $x \geq 2$ skrives som to intervaller:

  $$x \in \langle \leftarrow, -2] \quad \text{eller} \quad x \in [2, \rightarrow\rangle$$

  Vanlig feil: å skrive det største tallet først, som $5 < x < -3$ eller $\langle 5, -3 \rangle$. Det minste tallet står alltid til venstre, slik som på tallinjen.
- Se figuren [Andregradsulikhet og graf](kb:1t/likninger-og-ulikheter/figur/andregradsulikhet) for hvordan løsningsmengden henger sammen med nullpunktene og fortegnet til $a$.

  Figuren viser grafen til $f(x) = ax^2 + bx + c$. Du endrer $a$, $b$ og $c$ med glidebrytere. Den gule delen av $x$-aksen viser hvor grafen ligger over aksen, altså der $f(x) > 0$. Under grafen står nullpunktene og løsningen av $f(x) > 0$.

  Slik bruker du den:

  1. Start med $a = 1$, $b = -2$ og $c = -3$. Nullpunktene er $x = -1$ og $x = 3$. Den gule delen ligger utenfor dem, så $f(x) > 0$ for $x < -1$ eller $x > 3$.
  2. Sett $a = -1$, $b = 2$ og $c = 3$. Da er $f(x) = -x^2 + 2x + 3$, med de samme nullpunktene, men hul side ned. Nå ligger den gule delen mellom nullpunktene: $-1 < x < 3$.
  3. Sett $a = 1$, $b = -2$ og $c = 3$. Da er $D = 4 - 12 = -8 < 0$. Parabelen treffer ikke $x$-aksen, og hele aksen blir gul.

  Poenget: nullpunktene er grensene, og fortegnet til $a$ avgjør om svaret ligger mellom eller utenfor dem.

  Vanlig feil: å tro at svaret alltid ligger mellom nullpunktene.

## Eksamensoppgaver
### eksamen-4: Andregradsulikhet med streng ulikhet
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: fortegn-for-et-produkt, andregradsulikhet-med-a-0

#### a)
Løs ulikheten $$x^2 - 2x - 15 < 0$$

##### Hint
Faktoriser venstre side og lag fortegnslinje.

##### Løsning
$$x^2 - 2x - 15 = (x + 3)(x - 5)$$
Produktet er negativt når faktorene har ulikt fortegn, altså mellom nullpunktene:
$$-3 < x < 5$$

##### Svar
tekst

### eksamen-5: Andregradsulikhet med likhetstegn
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 1
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING
- regel: andregradsulikhet-med-a-0

#### a)
Løs ulikheten $$x^2 + 5x + 4 \leq 0$$

##### Hint
Finn nullpunktene. Husk at endepunktene skal være med.

##### Løsning
$$x^2 + 5x + 4 = (x + 4)(x + 1)$$
Parabelen vender den hule siden opp, så den ligger under eller på $x$-aksen mellom nullpunktene:
$$-4 \leq x \leq -1$$

##### Svar
tekst

## Øvingsoppgaver
### oving-4: Lineær ulikhet
- nivå: lett
- regel: gange-eller-dele-med-et-negativt-tall

#### a)
Løs ulikheten $5 - 2x \leq 11$.

##### Hint
Trekk fra 5 på begge sider. Hva skjer med ulikhetstegnet når du deler på $-2$?

##### Løsning
$$-2x \leq 6 \quad\Rightarrow\quad x \geq -3$$
Tegnet snur fordi vi deler på et negativt tall.

##### Svar
tekst

### oving-5: Når har likningen to løsninger?
- nivå: vanskelig
- regel: andregradsulikhet-med-a-0, fortegn-for-et-produkt

#### a)
For hvilke verdier av $k$ har likningen $x^2 + kx + 9 = 0$ to løsninger?

##### Hint
To løsninger betyr at diskriminanten er positiv. Det gir en andregradsulikhet i $k$.

##### Løsning
$$D = k^2 - 4 \cdot 1 \cdot 9 = k^2 - 36 > 0$$
$$(k + 6)(k - 6) > 0 \quad\Rightarrow\quad k < -6 \text{ eller } k > 6$$

##### Svar
tekst

## Flervalg
### flervalg-1
- regel: gange-eller-dele-med-et-negativt-tall

Løs ulikheten $7 - 3x \geq 19$.

- [x] $x \leq -4$
  Riktig. Trekk fra 7: $-3x \geq 12$. Del på $-3$ og snu tegnet: $x \leq -4$. Sjekk med $x = -5$: $7 + 15 = 22 \geq 19$.
- [ ] $x \geq -4$
  Du har glemt å snu tegnet da du delte på $-3$. Sjekk med $x = 0$: $7 \geq 19$ er usant.
- [ ] $x \leq -\frac{26}{3}$
  Du har lagt til 7 i stedet for å trekke fra. $7 - 3x \geq 19$ gir $-3x \geq 19 - 7 = 12$.
- [ ] $x \geq 4$
  Du har mistet minustegnet foran $3x$. Sjekk med $x = 4$: $7 - 12 = -5$, som ikke er $\geq 19$.

### flervalg-2
- regel: fortegn-for-et-produkt

Løs ulikheten $(x + 1)(x - 5) < 0$.

- [x] $-1 < x < 5$
  Riktig. Nullpunktene er $-1$ og $5$. Mellom dem har faktorene ulikt fortegn, så produktet er negativt. Sjekk med $x = 0$: $1 \cdot (-5) = -5 < 0$.
- [ ] $x < -1$ eller $x > 5$
  Der er produktet positivt, fordi begge faktorene har samme fortegn. Det er løsningen av $(x + 1)(x - 5) > 0$.
- [ ] $1 < x < 5$
  Faktoren $x + 1$ er null for $x = -1$, ikke $x = 1$.
- [ ] $-5 < x < 1$
  Du har byttet fortegn på nullpunktene. $x - 5 = 0$ gir $x = 5$, og $x + 1 = 0$ gir $x = -1$.

### flervalg-3
- regel: fortegn-for-et-produkt

Løs ulikheten $-(x - 2)(x - 6) < 0$.

- [x] $x < 2$ eller $x > 6$
  Riktig. Gang med $-1$ og snu tegnet: $(x - 2)(x - 6) > 0$. Produktet er positivt utenfor nullpunktene. Sjekk med $x = 0$: $-(-2)(-6) = -12 < 0$.
- [ ] $2 < x < 6$
  Du har oversett minustegnet foran. Mellom nullpunktene er $(x - 2)(x - 6)$ negativ, så $-(x - 2)(x - 6)$ er positiv der.
- [ ] $-6 < x < -2$
  Nullpunktene er $x = 2$ og $x = 6$, ikke $-2$ og $-6$. Du har også oversett minustegnet foran.
- [ ] $x < -6$ eller $x > -2$
  Du har byttet fortegn på nullpunktene. $x - 2 = 0$ gir $x = 2$, og $x - 6 = 0$ gir $x = 6$.

### flervalg-4
- regel: andregradsulikhet-med-a-0

Løs ulikheten $x^2 - x - 6 \geq 0$.

- [x] $x \leq -2$ eller $x \geq 3$
  Riktig. $x^2 - x - 6 = (x + 2)(x - 3)$. Med $a > 0$ er uttrykket positivt utenfor nullpunktene, og $\geq$ tar med endepunktene.
- [ ] $x < -2$ eller $x > 3$
  Du har glemt endepunktene. Med $\geq$ er $0$ tillatt. Sjekk: $(-2)^2 + 2 - 6 = 0 \geq 0$.
- [ ] $-2 \leq x \leq 3$
  Der er uttrykket negativt eller null. Med $a > 0$ ligger parabelen under $x$-aksen mellom nullpunktene. Sjekk med $x = 0$: $-6 \geq 0$ er usant.
- [ ] $-2 \geq x \geq 3$
  Ingen tall er både mindre enn $-2$ og større enn $3$. Bruk «eller» når svaret består av to deler.

### flervalg-5
- regel: andregradsulikhet-med-a-0

Løs ulikheten $-x^2 + 2x + 8 > 0$.

- [x] $-2 < x < 4$
  Riktig. $-x^2 + 2x + 8 = -(x + 2)(x - 4)$. Med $a < 0$ vender parabelen den hule siden ned, så uttrykket er positivt mellom nullpunktene.
- [ ] $x < -2$ eller $x > 4$
  Det er svaret når $a > 0$. Her er $a = -1$, så parabelen ligger over $x$-aksen mellom nullpunktene. Sjekk med $x = 0$: $8 > 0$.
- [ ] $-4 < x < 2$
  Du har byttet fortegn på nullpunktene. $-x^2 + 2x + 8 = 0$ gir $x = -2$ og $x = 4$.
- [ ] $-2 \leq x \leq 4$
  Med $>$ er nullpunktene ikke med. For $x = -2$ er uttrykket $0$, som ikke er $> 0$.

### flervalg-6
- regel: andregradsulikhet-med-a-0

Løs ulikheten $x^2 + 2x + 5 > 0$.

- [x] Alle reelle tall $x$
  Riktig. $D = 2^2 - 4 \cdot 1 \cdot 5 = -16 < 0$, så uttrykket har ingen nullpunkter. Med $a > 0$ ligger parabelen helt over $x$-aksen.
- [ ] Ingen $x$
  Ingen nullpunkter betyr ikke ingen løsning. Parabelen treffer aldri $x$-aksen, men ligger over den. Sjekk med $x = 0$: $5 > 0$.
- [ ] $x > -1$
  $x = -1$ er der bunnpunktet ligger, men verdien der er $1 - 2 + 5 = 4 > 0$. Uttrykket er positivt også for $x < -1$.
- [ ] Alle $x$ unntatt $x = -1$
  Det ville vært svaret hvis $x = -1$ var et nullpunkt, med $D = 0$. Her er $D = -16$, og verdien i $x = -1$ er $4$.

### flervalg-7
- regel: fortegn-for-et-produkt

Løs ulikheten $x^2 > 3x$.

- [x] $x < 0$ eller $x > 3$
  Riktig. Flytt over: $x^2 - 3x > 0$, altså $x(x - 3) > 0$. Produktet er positivt utenfor nullpunktene $0$ og $3$.
- [ ] $x > 3$
  Du har delt på $x$. Da vet du ikke om tegnet skal snus, og du mister de negative løsningene. Sjekk med $x = -1$: $1 > -3$ stemmer.
- [ ] $0 < x < 3$
  Der er $x(x - 3)$ negativ. Sjekk med $x = 1$: $1 > 3$ er usant.
- [ ] $x \leq 0$ eller $x \geq 3$
  Med $>$ skal nullpunktene ikke være med. For $x = 0$ er $0 > 0$ usant.

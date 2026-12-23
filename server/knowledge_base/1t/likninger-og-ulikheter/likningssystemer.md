---
tittel: Likningssystemer
rekkefølge: 2
---
Et likningssystem er to eller flere likninger som skal være oppfylt samtidig. Grafisk er løsningene skjæringspunktene mellom grafene.

## Regler
- **Innsettingsmetoden**: $$\text{løs én likning for én variabel og sett inn i den andre}$$

  Når du løser én likning for én variabel, får du et uttrykk for den variabelen. Setter du uttrykket inn i den andre likningen, står du igjen med én likning med én ukjent. Den løser du som vanlig. Til slutt setter du svaret inn igjen og finner den andre variabelen.

  Bruk metoden når en av likningene lett kan løses for en variabel, for eksempel når en variabel står alene. Den virker også når den ene likningen er av andre grad.

  Eksempel:

  $$y = 2x - 1, \qquad 3x + y = 9$$

  Sett $y = 2x - 1$ inn i den andre likningen: $3x + 2x - 1 = 9$, altså $5x = 10$ og $x = 2$. Da er $y = 2 \cdot 2 - 1 = 3$. Løsningen er $x = 2$ og $y = 3$.

  Vanlig feil: å sette uttrykket tilbake i den samme likningen som du løste. Da får du bare $0 = 0$.
- **Addisjonsmetoden**: $$\text{multipliser og legg sammen likningene så én variabel faller bort}$$

  Er to likninger sanne, er også summen av dem sann. Du kan også gange en likning med et tall uten å endre løsningene. Velg tallet slik at koeffisientene foran én variabel blir motsatte tall. Når du legger sammen likningene, faller den variabelen bort.

  Bruk metoden for lineære systemer der ingen variabel står alene.

  Eksempel:

  $$3x + 2y = 12, \qquad x - y = -1$$

  Gang den andre likningen med 2: $2x - 2y = -2$. Legg den sammen med den første:

  $$5x = 10 \;\Leftrightarrow\; x = 2$$

  Sett inn i $x - y = -1$: $2 - y = -1$, så $y = 3$.

  Vanlig feil: å gange bare noen av leddene med tallet. Alle ledd på begge sider må ganges, også høyre side.
- **Grafisk løsning**: $$y = f(x) \text{ og } y = g(x) \quad\Rightarrow\quad f(x) = g(x)$$

  Et punkt ligger på begge grafene når det oppfyller begge likningene. Skjæringspunktene mellom grafene er derfor løsningene av systemet. I et skjæringspunkt er $y$-verdiene like, så $f(x) = g(x)$. Den likningen gir $x$-verdiene. $y$-verdiene finner du ved å sette inn i $f$ eller $g$.

  Bruk grafisk løsning med digitalt verktøy, eller som kontroll av en regning. En skisse for hånd gir sjelden eksakte svar.

  Eksempel: $y = x^2 - 1$ og $y = x + 1$. Skjæringspunktene oppfyller

  $$x^2 - 1 = x + 1 \;\Leftrightarrow\; x^2 - x - 2 = 0 \;\Leftrightarrow\; (x - 2)(x + 1) = 0$$

  $x = 2$ gir $y = 3$, og $x = -1$ gir $y = 0$. Grafene skjærer hverandre i $(2, 3)$ og $(-1, 0)$.

  Vanlig feil: å bare oppgi $x$-verdiene. En løsning av et system med to ukjente er et punkt.

## Nøkkelpunkter
- Et lineært system med to ukjente har én løsning, ingen løsning (parallelle linjer) eller uendelig mange (samme linje).

  Hver lineær likning med to ukjente er en rett linje. To linjer i planet kan skjære hverandre i ett punkt, være parallelle eller ligge oppå hverandre. Det gir én løsning, ingen løsning eller uendelig mange løsninger.

  Du ser det på stigningstallene når du skriver likningene på formen $y = ax + b$. Ulike stigningstall gir ett skjæringspunkt. Like stigningstall og ulike konstantledd gir parallelle linjer. Er begge like, er det samme linje.

  Eksempel: $y = 2x + 1$ og $4x - 2y = 6$. Den andre likningen er $y = 2x - 3$. Begge har stigningstall 2, men konstantleddene er ulike. Linjene er parallelle, og systemet har ingen løsning. Regner du, får du en umulig likning:

  $$2x + 1 = 2x - 3 \;\Leftrightarrow\; 1 = -3$$

  Får du $0 = 0$ i stedet, er det samme linje, og systemet har uendelig mange løsninger.

  Vanlig feil: å tro at du har regnet feil når du får $1 = -3$. Det er svaret: systemet har ingen løsning.
- Et system med en parabel og en linje kan ha null, én eller to løsninger. Innsetting gir en andregradslikning.

  En rett linje kan skjære en parabel i to punkter, berøre den i ett punkt eller gå forbi den. Setter du linjen inn i parabelen, får du en andregradslikning. Antall løsninger av den er antall skjæringspunkter, og diskriminanten avgjør hvor mange det er.

  Fremgangsmåte:

  1. Løs den lineære likningen for $y$.
  2. Sett uttrykket inn i likningen for parabelen, og samle alt på én side.
  3. Løs andregradslikningen. Hver $x$ gir ett punkt.
  4. Finn $y$ ved å sette hver $x$ inn i den lineære likningen.

  Eksempel: $y = x^2$ og $y = 2x - 1$. Innsetting gir

  $$x^2 = 2x - 1 \;\Leftrightarrow\; x^2 - 2x + 1 = 0 \;\Leftrightarrow\; (x - 1)^2 = 0$$

  Det gir bare $x = 1$. Linjen berører altså parabelen i $(1, 1)$, og den er en tangent.

  Vanlig feil: å regne ut $y$ for bare én av $x$-verdiene når det er to.
- Skriv løsningen som tallpar, og sett tallene inn i begge likningene for å kontrollere.

  En løsning av et system med to ukjente er et par av verdier, én for hver variabel. Skriv det som et punkt $(x, y)$, eller som $x = \ldots$ og $y = \ldots$. Et par er bare en løsning når det oppfyller begge likningene. Derfor må kontrollen gjøres i begge.

  Fremgangsmåte: Sett $x$ og $y$ inn i hver likning, og sjekk at venstre side er lik høyre side.

  Eksempel: Systemet $y = -x^2 + 9$ og $x + y = 3$ har løsningene $(3, 0)$ og $(-2, 5)$. Kontroll av $(-2, 5)$:

  $$-(-2)^2 + 9 = -4 + 9 = 5 \qquad \text{og} \qquad -2 + 5 = 3$$

  Begge stemmer.

  Vanlig feil: å kontrollere bare i likningen du brukte til å finne $y$. Den stemmer alltid, så den kontrollen avslører ingenting.
- I tekstoppgaver: definer variablene med enheter før du setter opp likningene.

  I en tekstoppgave må du lage likningene selv. Skriver du først hva hver variabel betyr, med enhet, blir det lettere å oversette teksten. Sensor ser også hva du har gjort. Hver opplysning i teksten blir vanligvis én likning.

  Fremgangsmåte:

  1. Skriv for eksempel: «La $x$ være antall voksenbilletter og $y$ antall barnebilletter.»
  2. Finn én opplysning om antall og én om pris, vekt eller lignende.
  3. Sett opp én likning for hver opplysning. Sjekk at enhetene er like på begge sider.
  4. Løs systemet, og svar med en hel setning.

  Eksempel: En kino solgte 120 billetter for til sammen 13 600 kr. En voksenbillett koster 130 kr og en barnebillett 90 kr.

  $$x + y = 120, \qquad 130x + 90y = 13\,600$$

  Innsetting med $y = 120 - x$ gir $40x + 10\,800 = 13\,600$, så $x = 70$ og $y = 50$. Kinoen solgte 70 voksenbilletter og 50 barnebilletter.

  Vanlig feil: å la $x$ være «voksne» uten å si om det er antall billetter eller kroner.

## Eksamensoppgaver
### eksamen-2: Parabel og linje
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING
- regel: innsettingsmetoden, grafisk-losning

#### a)
Løs likningssystemet ved regning:
$$y = -x^2 + 9, \qquad x + y = 3$$

##### Hint
Løs den lineære likningen for $y$ og sett inn i den første.

##### Løsning
$y = 3 - x$. Innsetting gir
$$3 - x = -x^2 + 9 \quad\Rightarrow\quad x^2 - x - 6 = 0 \quad\Rightarrow\quad (x - 3)(x + 2) = 0$$
$x = 3$ gir $y = 0$, og $x = -2$ gir $y = 5$. Løsningene er $(3, 0)$ og $(-2, 5)$.

##### Svar
tekst

#### b)
Løs likningssystemet grafisk.

##### Hint
Tegn parabelen $y = -x^2 + 9$ og linjen $y = 3 - x$ i samme koordinatsystem.

##### Løsning
Parabelen har toppunkt $(0, 9)$ og nullpunkter $x = -3$ og $x = 3$. Linjen går gjennom $(0, 3)$ og $(3, 0)$. Grafene skjærer hverandre i $(-2, 5)$ og $(3, 0)$, som er de samme løsningene som i a).

##### Svar
tekst

### eksamen-3: Store og små kasser
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: innsettingsmetoden

#### a)
En gårdsbutikk selger epler i små kasser på 2,5 kg og store kasser på 8 kg. En dag solgte butikken 60 kasser, som veide 260 kg til sammen. Hvor mange små og hvor mange store kasser solgte butikken?

##### Hint
La $x$ være antall små og $y$ antall store kasser. Sett opp én likning for antallet og én for vekten.

##### Løsning
$$x + y = 60, \qquad 2{,}5x + 8y = 260$$
Fra den første er $y = 60 - x$. Innsetting gir
$$2{,}5x + 8(60 - x) = 260 \quad\Rightarrow\quad 480 - 5{,}5x = 260 \quad\Rightarrow\quad x = 40$$
Da er $y = 20$. Butikken solgte 40 små og 20 store kasser.

##### Svar
[små kasser] tall: 40
[store kasser] tall: 20

## Øvingsoppgaver
### oving-3: Lineært likningssystem
- nivå: middels
- regel: addisjonsmetoden, innsettingsmetoden

#### a)
Løs likningssystemet $$3x + 2y = 12, \qquad x - y = -1$$

##### Hint
Gang den andre likningen med 2 og legg sammen, eller bruk innsetting med $x = y - 1$.

##### Løsning
$x = y - 1$ satt inn i den første gir $3(y - 1) + 2y = 12$, altså $5y = 15$ og $y = 3$. Da er $x = 2$.

Kontroll: $3 \cdot 2 + 2 \cdot 3 = 12$ og $2 - 3 = -1$. Løsningen er $x = 2$, $y = 3$.

##### Svar
[x] tall: 2
[y] tall: 3

## Flervalg
### flervalg-1
- regel: innsettingsmetoden

Løs likningssystemet $y = 3x - 2$ og $2x + y = 13$.

- [x] $x = 3$ og $y = 7$
  Riktig. Innsetting gir $2x + 3x - 2 = 13$, altså $5x = 15$ og $x = 3$. Da er $y = 3 \cdot 3 - 2 = 7$. Kontroll: $2 \cdot 3 + 7 = 13$.
- [ ] Systemet har uendelig mange løsninger.
  Du har satt uttrykket for $y$ tilbake i den samme likningen og fått $0 = 0$. Sett $y = 3x - 2$ inn i den andre likningen.
- [ ] $x = \frac{11}{5}$ og $y = \frac{23}{5}$
  Fortegnsfeil. $2x + (3x - 2) = 5x - 2$, ikke $5x + 2$. Da er $5x = 15$.
- [ ] $x = 3$ og $y = 9$
  Du har glemt $-2$ da du regnet ut $y$. $y = 3 \cdot 3 - 2 = 7$. Sjekk: $2 \cdot 3 + 9 = 15$, ikke 13.

### flervalg-2
- regel: addisjonsmetoden

Løs likningssystemet $2x + 3y = 7$ og $x - y = 1$.

- [x] $x = 2$ og $y = 1$
  Riktig. Gang den andre likningen med 3: $3x - 3y = 3$. Legg sammen med den første: $5x = 10$, så $x = 2$. Da gir $2 - y = 1$ at $y = 1$.
- [ ] $x = \frac{8}{5}$ og $y = \frac{3}{5}$
  Du har ganget bare venstre side med 3 og fått $3x - 3y = 1$. Høyre side må også ganges: $3x - 3y = 3$.
- [ ] $x = 2$ og $y = -1$
  Fortegnsfeil når du fant $y$. $2 - y = 1$ gir $y = 1$. Sjekk: $2 \cdot 2 + 3 \cdot (-1) = 1$, ikke 7.
- [ ] $x = 1$ og $y = 0$
  Det paret oppfyller bare den andre likningen. I den første er $2 \cdot 1 + 3 \cdot 0 = 2$, ikke 7. Sjekk alltid begge likningene.

### flervalg-3
- regel: grafisk-losning

Hvor skjærer grafene til $y = x^2 - 4$ og $y = 2x - 1$ hverandre?

- [x] I $(3, 5)$ og $(-1, -3)$
  Riktig. $x^2 - 4 = 2x - 1$ gir $x^2 - 2x - 3 = 0$, altså $(x - 3)(x + 1) = 0$. $x = 3$ gir $y = 5$, og $x = -1$ gir $y = -3$.
- [ ] I $x = 3$ og $x = -1$
  Det er bare $x$-verdiene. Et skjæringspunkt har to koordinater. Sett $x$-verdiene inn for å finne $y$.
- [ ] Bare i $(3, 5)$
  Andregradslikningen har to løsninger, så grafene skjærer hverandre to ganger. Regn ut $y$ for begge $x$-verdiene.
- [ ] I $(-3, -7)$ og $(1, 1)$
  Fortegnsfeil i faktoriseringen. $x^2 - 2x - 3 = (x - 3)(x + 1)$, som er null for $x = 3$ og $x = -1$.

### flervalg-4
- regel: grafisk-losning

Hvor mange løsninger har likningssystemet $y = 3x + 2$ og $6x - 2y = 4$?

- [x] Ingen løsning
  Riktig. Den andre likningen er $y = 3x - 2$. Begge linjene har stigningstall 3, men ulike konstantledd. De er parallelle og skjærer aldri hverandre.
- [ ] Uendelig mange løsninger
  Like stigningstall er ikke nok for samme linje. Konstantleddene er $2$ og $-2$, så linjene er parallelle. Innsetting gir $3x + 2 = 3x - 2$, altså $2 = -2$.
- [ ] Én løsning
  To linjer har ett skjæringspunkt bare når stigningstallene er ulike. Her har begge stigningstall 3.
- [ ] Én løsning, $x = 0$ og $y = 2$
  $(0, 2)$ ligger bare på den første linjen. I den andre likningen er $6 \cdot 0 - 2 \cdot 2 = -4$, ikke 4.

### flervalg-5
- regel: innsettingsmetoden

En klasse kjøpte 50 billetter for til sammen 4900 kr. En voksenbillett koster 120 kr og en barnebillett 70 kr. Hvor mange billetter av hver type kjøpte de?

- [x] 28 voksenbilletter og 22 barnebilletter
  Riktig. La $x$ være antall voksenbilletter og $y$ antall barnebilletter. $x + y = 50$ og $120x + 70y = 4900$. Med $y = 50 - x$ blir $50x + 3500 = 4900$, så $x = 28$ og $y = 22$.
- [ ] 22 voksenbilletter og 28 barnebilletter
  Du har byttet om variablene. Sjekk prisen: $120 \cdot 22 + 70 \cdot 28 = 4600$, ikke 4900. Skriv hva $x$ og $y$ står for før du regner.
- [ ] 40 voksenbilletter og 10 barnebilletter
  Du har delt 4900 på 120 og rundet av. Sjekk: $120 \cdot 40 + 70 \cdot 10 = 5500$. Sett opp én likning for antallet og én for prisen.
- [ ] 25 voksenbilletter og 25 barnebilletter
  Det oppfyller bare likningen for antallet. Prisen blir $120 \cdot 25 + 70 \cdot 25 = 4750$, ikke 4900.

### flervalg-6
- regel: innsettingsmetoden

Løs likningssystemet $y = x^2$ og $y = 4x - 4$.

- [x] Én løsning: $(2, 4)$
  Riktig. Innsetting gir $x^2 = 4x - 4$, altså $x^2 - 4x + 4 = (x - 2)^2 = 0$. Bare $x = 2$, og $y = 4 \cdot 2 - 4 = 4$. Linjen er en tangent.
- [ ] $(2, 4)$ og $(-2, 4)$
  $(x - 2)^2 = 0$ har bare løsningen $x = 2$. Du har løst den som $x^2 = 4$. Sjekk: $(-2, 4)$ gir $4 \cdot (-2) - 4 = -12$, ikke 4.
- [ ] Ingen løsning
  $D = 16 - 16 = 0$ betyr én løsning, ikke ingen. Linjen berører parabelen i ett punkt.
- [ ] Én løsning: $(-2, -12)$
  Fortegnsfeil. $(x - 2)^2 = 0$ gir $x = 2$. Sjekk: $(-2)^2 = 4$, men $4 \cdot (-2) - 4 = -12$.

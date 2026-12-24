---
tittel: Eksponentialfunksjoner og potensfunksjoner
rekkefølge: 3
---
I en eksponentialfunksjon står $x$ i eksponenten, og størrelsen endrer seg med samme prosent per enhet. I en potensfunksjon står $x$ i grunntallet.

## Regler
- **Eksponentialfunksjon** ($a > 0$, $b > 0$): $$f(x) = a \cdot b^x$$

  Når $x$ øker med 1, ganges funksjonsverdien med $b$. Endringen er altså den samme prosenten hver gang, ikke det samme tallet. $a$ er verdien når $x = 0$, fordi $b^0 = 1$. Kravene $a > 0$ og $b > 0$ gjør at $b^x$ er definert for alle $x$, og at funksjonsverdiene alltid er positive.

  Bruk modellen når en størrelse vokser eller avtar med en fast prosent per tidsenhet, som rente, befolkning eller verdifall.

  Eksempel: 5000 kr står i banken med 4 % rente per år. Etter $x$ år er beløpet $f(x) = 5000 \cdot 1{,}04^x$. Etter 10 år er det

  $$f(10) = 5000 \cdot 1{,}04^{10} \approx 7401$$

  Vanlig feil: å bruke en lineær modell som $5000 + 200x$. Den gir bare 7000 kr etter 10 år, fordi den ikke tar med renters rente.
- **Vekstfaktor** (økning eller nedgang på $p$ prosent per enhet): $$b = 1 + \frac{p}{100} \quad\text{eller}\quad b = 1 - \frac{p}{100}$$

  Øker en størrelse med $p$ prosent, har du det du hadde (100 %) pluss $p$ prosent. Det er $100 + p$ prosent av den gamle verdien. Derfor ganger du med $1 + \frac{p}{100}$. Ved en nedgang på $p$ prosent har du $100 - p$ prosent igjen, og vekstfaktoren er $1 - \frac{p}{100}$.

  Bruk vekstfaktoren som $b$ i $a \cdot b^x$.

  Eksempel: En økning på 8 % gir $b = 1 + \frac{8}{100} = 1{,}08$. En nedgang på 12 % gir $b = 1 - \frac{12}{100} = 0{,}88$. Motsatt vei: $b = 0{,}9$ betyr en nedgang på 10 % per enhet.

  Vanlig feil: å bruke $b = 0{,}12$ for en nedgang på 12 %. Da sier modellen at bare 12 % er igjen etter ett år. En annen feil er å skrive $b = 1{,}5$ for en økning på 5 %. Riktig er $1{,}05$.
- **Potensfunksjon**: $$f(x) = a \cdot x^b$$

  I en potensfunksjon står $x$ i grunntallet, og eksponenten $b$ er fast. Det er motsatt av en eksponentialfunksjon. Kjente eksempler er $x^2$, $x^3$, $\sqrt{x} = x^{\frac{1}{2}}$ og $\frac{1}{x} = x^{-1}$. Vanligvis ser vi bare på $x > 0$.

  Formen på grafen avhenger av $b$. Med $b > 1$ stiger grafen brattere og brattere. Med $0 < b < 1$ stiger den slakere og slakere. Med $b < 0$ synker den.

  Bruk potensfunksjoner når en størrelse avhenger av en annen som en potens, for eksempel areal og sidelengde, og i regresjon.

  Eksempel: $f(x) = 2x^{1{,}5}$ gir

  $$f(4) = 2 \cdot 4^{1{,}5} = 2 \cdot 4 \cdot \sqrt{4} = 16$$

  Vanlig feil: å blande sammen $x^2$ og $2^x$. $x^2$ er en potensfunksjon, mens $2^x$ er en eksponentialfunksjon. For $x = 10$ er $x^2 = 100$, men $2^x = 1024$.
- **Når $x$ dobles i en potensfunksjon**: $$f(2x) = 2^b \cdot f(x)$$

  I en potensfunksjon gir dobling av $x$ alltid den samme faktoren, uansett hvilken $x$ du starter med. Det følger av potensreglene:

  $$f(2x) = a \cdot (2x)^b = a \cdot 2^b \cdot x^b = 2^b \cdot f(x)$$

  Faktoren $2^b$ avhenger bare av eksponenten. Med $b = 2$ blir verdien 4 ganger så stor, og med $b = 3$ blir den 8 ganger så stor.

  Bruk regelen når en oppgave spør hvor mye større noe blir når en størrelse dobles.

  Eksempel: Arealet av et kvadrat er $A(s) = s^2$. Dobler du siden, blir arealet $2^2 = 4$ ganger så stort. Volumet av en kube, $V(s) = s^3$, blir $2^3 = 8$ ganger så stort.

  Vanlig feil: å tro at dobling av $x$ alltid dobler $f(x)$. Det gjelder bare når $b = 1$.

## Nøkkelpunkter
- I $a \cdot b^x$ er $a$ startverdien, $f(0) = a$, og $b$ er vekstfaktoren per enhet.

  Setter du inn $x = 0$, får du $f(0) = a \cdot b^0 = a \cdot 1 = a$. Derfor er $a$ verdien ved start. Øker $x$ med 1, ganges verdien med $b$. $b$ er altså vekstfaktoren for hver enhet $x$ måler, for eksempel per år eller per time.

  Bruk dette når du lager en modell fra en tekst, eller når du skal tolke en modell du har fått.

  Eksempel: «En bakteriekultur har 300 bakterier og vokser med 20 % per time.» Da er $a = 300$ og $b = 1{,}2$:

  $$f(x) = 300 \cdot 1{,}2^x$$

  Etter 3 timer er det $300 \cdot 1{,}2^3 = 300 \cdot 1{,}728 \approx 518$ bakterier.

  Vanlig feil: å blande sammen enhetene. Måler $x$ måneder, er $b$ vekstfaktoren per måned, ikke per år.
- $b > 1$ gir vekst, $0 < b < 1$ gir nedgang. Grafen til $a \cdot b^x$ har $y = 0$ som horisontal asymptote.

  Er $b > 1$, blir verdien større for hver enhet, og grafen stiger. Er $0 < b < 1$, blir verdien mindre, og grafen synker. $b^x$ blir aldri null eller negativ. Ved nedgang blir verdien bare mindre og mindre, og grafen nærmer seg $x$-aksen uten å nå den. Linjen $y = 0$ er derfor en horisontal asymptote.

  Ved vekst skjer det samme til venstre: når $x$ blir stor og negativ, nærmer $b^x$ seg 0.

  Eksempel: $f(x) = 1000 \cdot 0{,}5^x$ halveres for hver enhet: $1000$, $500$, $250$, $125$ og så videre. Verdien blir aldri 0. Men etter 10 enheter er den under 1, fordi

  $$1000 \cdot 0{,}5^{10} \approx 0{,}98$$

  Vanlig feil: å si at en størrelse med eksponentiell nedgang til slutt «blir null». I modellen nærmer den seg bare null.
- En modell $a \cdot b^x + k$ nærmer seg $k$ når $b < 1$. Les tolkningen av $k$ fra teksten.

  Når $0 < b < 1$, går $b^x$ mot 0 når $x$ blir stor. Da går hele leddet $a \cdot b^x$ mot 0, og bare $k$ står igjen. Grafen har den horisontale asymptoten $y = k$. Startverdien er $f(0) = a + k$, ikke $a$.

  Hva $k$ betyr, avhenger av situasjonen. Det kan være romtemperaturen en kopp kaffe kjøles ned mot, eller antall kunder som alltid blir værende. Les teksten for å tolke den.

  Eksempel: Kaffe kjøles etter modellen $T(x) = 70 \cdot 0{,}9^x + 20$, der $x$ er minutter. Ved start er $T(0) = 70 + 20 = 90$ grader. Over tid nærmer temperaturen seg 20 grader, som er romtemperaturen.

  Vanlig feil: å tro at $a$ er startverdien også her. Startverdien er $a + k$.
- Når to modeller skal sammenlignes, løs $f(x) > g(x)$ grafisk eller med CAS. Svar med årstall når $x$ er år etter et startår.

  Å finne når én modell er større enn en annen, er det samme som å løse ulikheten $f(x) > g(x)$. Med eksponentialfunksjoner kan den sjelden løses for hånd i 1T. Bruk graftegner eller CAS i stedet.

  Fremgangsmåte:

  1. Tegn begge grafene, eller skriv ulikheten inn i CAS.
  2. Finn skjæringspunktet. Der er modellene like.
  3. Avgjør hvilken side av skjæringspunktet som er svaret.
  4. Oversett $x$ til et årstall, og sjekk de hele årene på hver side.

  Eksempel: $f(x) = 1000 \cdot 1{,}1^x$ og $g(x) = 2000 \cdot 1{,}02^x$, der $x$ er år etter 2020. Grafene skjærer hverandre ved $x \approx 9{,}2$. Her er $f(9) \approx 2358 < g(9) \approx 2390$ og $f(10) \approx 2594 > g(10) \approx 2438$. Det første året med $f(x) > g(x)$ er altså 2030.

  Vanlig feil: å svare $x = 9{,}2$ når oppgaven spør om et årstall, eller å runde av feil vei.

## Eksamensoppgaver
### eksamen-6: Papiravis og digital avis
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 1
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING
- regel: eksponentialfunksjon, vekstfaktor

#### a)
Antall abonnenter på papirutgaven av en lokalavis $x$ år etter 2012 er gitt ved $$P(x) = 2400 \cdot 0{,}9^x + 400$$ Vis på to ulike måter hvor mange som abonnerte på papirutgaven i 2012.

##### Hint
Året 2012 svarer til $x = 0$. Du kan regne ut $P(0)$, eller lese av grafen.

##### Løsning
Regning: $P(0) = 2400 \cdot 0{,}9^0 + 400 = 2400 + 400 = 2800$.

Grafisk: tegn $P$ og les av skjæringen med $y$-aksen, som er $(0, 2800)$. I 2012 abonnerte 2800 personer på papirutgaven.

##### Svar
tall: 2800

#### b)
I 2018 abonnerte 800 personer på den digitale utgaven. Antallet økte med 8 % hvert år fra 2018 til 2025. Hvilket år var det for første gang flere abonnenter på den digitale utgaven enn på papirutgaven?

##### Hint
Med $x$ år etter 2012 er den digitale modellen $D(x) = 800 \cdot 1{,}08^{x - 6}$. Finn første hele $x$ der $D(x) > P(x)$.

##### Løsning
$$D(10) \approx 1088 < P(10) \approx 1237, \qquad D(11) \approx 1175 > P(11) \approx 1153$$
Det første året med flere digitale abonnenter er $x = 11$, altså 2023.

##### Svar
tall: 2023

## Øvingsoppgaver
### oving-4: Verdifall på en bil
- nivå: lett
- regel: eksponentialfunksjon, vekstfaktor

#### a)
En bil koster 250 000 kr og taper 12 % av verdien hvert år. Lag en modell for verdien etter $x$ år, og finn verdien etter 5 år.

##### Hint
Vekstfaktoren er $1 - \frac{12}{100}$.

##### Løsning
$$V(x) = 250\,000 \cdot 0{,}88^x, \qquad V(5) = 250\,000 \cdot 0{,}88^5 \approx 131\,933$$
Bilen er verdt omtrent 132 000 kr etter 5 år.

##### Svar
[modell] uttrykk: 250000 * 0,88^x
[verdi etter 5 år] tall: 131933 ± 100

### oving-5: Potensfunksjon og dobling
- nivå: middels
- regel: potensfunksjon, nar-x-dobles-i-en-potensfunksjon

#### a)
En potensfunksjon er gitt ved $f(x) = 2x^{1{,}5}$. Regn ut $f(4)$, og finn hvor mange ganger større funksjonsverdien blir når $x$ dobles.

##### Hint
$4^{1{,}5} = 4 \cdot \sqrt{4}$. Bruk $f(2x) = 2^b \cdot f(x)$.

##### Løsning
$$f(4) = 2 \cdot 4^{1{,}5} = 2 \cdot 8 = 16$$
$$f(2x) = 2 \cdot (2x)^{1{,}5} = 2^{1{,}5} \cdot f(x) \approx 2{,}83 \cdot f(x)$$
Funksjonsverdien blir omtrent 2,83 ganger så stor.

##### Svar
[f(4)] tall: 16
[ganger større] tall: 2,83 ± 0,01

## Flervalg
### flervalg-1
- regel: vekstfaktor

En størrelse øker med 5 % per år. Hva er vekstfaktoren?

- [x] $1{,}05$
  Riktig. $b = 1 + \frac{5}{100} = 1{,}05$.
- [ ] $1{,}5$
  Det er en økning på 50 %. 5 % er $\frac{5}{100} = 0{,}05$, så $b = 1 + 0{,}05 = 1{,}05$.
- [ ] $0{,}05$
  Du har bare tatt med økningen. Du har det du hadde (100 %) pluss 5 %, så $b = 1{,}05$.
- [ ] $0{,}95$
  Det er vekstfaktoren for en nedgang på 5 %. Ved økning legger du til: $b = 1 + 0{,}05$.

### flervalg-2
- regel: eksponentialfunksjon, vekstfaktor

En båt koster 300 000 kr og taper 12 % av verdien hvert år. Hvilken modell gir verdien etter $x$ år?

- [x] $V(x) = 300\,000 \cdot 0{,}88^x$
  Riktig. Startverdien er $a = 300\,000$, og vekstfaktoren ved 12 % nedgang er $b = 1 - \frac{12}{100} = 0{,}88$.
- [ ] $V(x) = 300\,000 \cdot 0{,}12^x$
  Med $b = 0{,}12$ er bare 12 % av verdien igjen etter ett år. Ved en nedgang på 12 % er 88 % igjen, så $b = 0{,}88$.
- [ ] $V(x) = 300\,000 \cdot 1{,}12^x$
  Det er en økning på 12 % per år. Ved nedgang trekker du fra: $b = 1 - 0{,}12$.
- [ ] $V(x) = 300\,000 - 36\,000x$
  Dette er en lineær modell der verdien synker med det samme beløpet hvert år. Verdien synker med samme prosent, og det gir $a \cdot b^x$.

### flervalg-3
- regel: eksponentialfunksjon

8000 kr står i banken med 3 % rente per år. Hvor mye står på kontoen etter 6 år?

- [x] Omtrent 9552 kr
  Riktig. $8000 \cdot 1{,}03^6 \approx 8000 \cdot 1{,}194 \approx 9552$.
- [ ] 9440 kr
  Du har brukt en lineær modell, $8000 + 240 \cdot 6$. Den tar ikke med renters rente.
- [ ] Omtrent 38 614 kr
  Du har brukt vekstfaktoren $1{,}3$. 3 % gir $1 + \frac{3}{100} = 1{,}03$.
- [ ] 49 440 kr
  Du har ganget med 6 i stedet for å opphøye i 6: $8000 \cdot 1{,}03 \cdot 6$. Riktig er $8000 \cdot 1{,}03^6$.

### flervalg-4
- regel: potensfunksjon, eksponentialfunksjon

Funksjonene er gitt ved $f(x) = x^3$ og $g(x) = 3^x$. Hva er $f(4)$ og $g(4)$?

- [x] $f(4) = 64$ og $g(4) = 81$
  Riktig. $f(4) = 4^3 = 64$ og $g(4) = 3^4 = 81$.
- [ ] $f(4) = 81$ og $g(4) = 64$
  Du har blandet sammen potensfunksjonen og eksponentialfunksjonen. I $x^3$ står $x$ i grunntallet, så $f(4) = 4^3$.
- [ ] $f(4) = 12$ og $g(4) = 12$
  Du har ganget i stedet for å opphøye. $4^3 = 4 \cdot 4 \cdot 4 = 64$, og $3^4 = 3 \cdot 3 \cdot 3 \cdot 3 = 81$.
- [ ] $f(4) = 64$ og $g(4) = 12$
  $f(4)$ er riktig, men $g(4) = 3^4 = 81$. $3 \cdot 4 = 12$ er ikke en potens.

### flervalg-5
- regel: nar-x-dobles-i-en-potensfunksjon

Funksjonen $f$ er gitt ved $f(x) = 5x^3$. Hvor mange ganger større blir $f(x)$ når $x$ dobles?

- [x] 8 ganger
  Riktig. $f(2x) = 5 \cdot (2x)^3 = 2^3 \cdot 5x^3 = 8 \cdot f(x)$.
- [ ] 2 ganger
  Dobling av $x$ dobler $f(x)$ bare når eksponenten er 1. Her er faktoren $2^3 = 8$.
- [ ] 6 ganger
  Du har regnet $2 \cdot 3$ i stedet for $2^3$. Faktoren er $2^b = 2^3 = 8$.
- [ ] 40 ganger
  $40 = 5 \cdot 2^3$ er $f(2)$, ikke faktoren. Konstanten $5$ står i både $f(2x)$ og $f(x)$ og forkortes bort, så faktoren er $2^3 = 8$.

### flervalg-6
- regel: eksponentialfunksjon

Te kjøles etter modellen $T(x) = 60 \cdot 0{,}85^x + 20$, der $x$ er minutter. Hva er starttemperaturen, og hvilken temperatur nærmer teen seg?

- [x] Starttemperaturen er 80 grader, og teen nærmer seg 20 grader.
  Riktig. $T(0) = 60 \cdot 1 + 20 = 80$. Når $x$ blir stor, går $0{,}85^x$ mot 0, så $T(x)$ nærmer seg 20.
- [ ] Starttemperaturen er 60 grader, og teen nærmer seg 20 grader.
  $a$ er ikke startverdien når modellen har et konstantledd. $T(0) = a + k = 60 + 20 = 80$.
- [ ] Starttemperaturen er 80 grader, og teen nærmer seg 0 grader.
  Leddet $60 \cdot 0{,}85^x$ går mot 0, men $+20$ blir stående. Asymptoten er $y = 20$.
- [ ] Starttemperaturen er 20 grader, og teen nærmer seg 80 grader.
  Du har byttet om tallene. $T(0) = 80$, og med $b = 0{,}85 < 1$ synker temperaturen mot 20.

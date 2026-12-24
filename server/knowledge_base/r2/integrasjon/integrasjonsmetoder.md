---
tittel: Integrasjonsmetoder
rekkefølge: 2
---
Når integranden ikke står direkte i tabellen, prøver vi substitusjon, delvis integrasjon eller delbrøkoppspalting. Sjekk alltid svaret ved å derivere.

## Regler
- **Grunnintegraler**: $$\int \sin x\,dx = -\cos x + C \qquad \int \cos x\,dx = \sin x + C \qquad \int e^{kx}\,dx = \frac{1}{k}e^{kx} + C$$

  Hver formel er en derivasjonsregel lest baklengs. Siden $(-\cos x)' = \sin x$, er $-\cos x$ en antiderivert til $\sin x$. Siden $(\sin x)' = \cos x$, er $\sin x$ en antiderivert til $\cos x$. For $e^{kx}$ gir kjerneregelen $\left(e^{kx}\right)' = k e^{kx}$. Derfor ganger vi med $\frac{1}{k}$ for å få $e^{kx}$ tilbake. Konstanten $C$ er med fordi alle konstanter har derivert $0$.

  Samme idé gir $\int \sin(kx)\,dx = -\frac{1}{k}\cos(kx) + C$ og $\int \cos(kx)\,dx = \frac{1}{k}\sin(kx) + C$.

  Eksempel:

  $$\int \left(2\cos x + e^{-4x}\right)dx = 2\sin x - \frac{1}{4}e^{-4x} + C$$

  Sjekk ved å derivere: $\left(-\frac{1}{4}e^{-4x}\right)' = -\frac{1}{4} \cdot (-4)e^{-4x} = e^{-4x}$.

  Vanlig feil: å få feil fortegn på $\int \sin x\,dx$. Den deriverte av $\cos x$ er $-\sin x$, så du trenger $-\cos x$ for å få $\sin x$.
- **Substitusjon** ($u = g(x)$, $du = g'(x)\,dx$): $$\int f\big(g(x)\big)\,g'(x)\,dx = \int f(u)\,du$$

  Substitusjon er kjerneregelen baklengs. Deriverer du $F\big(g(x)\big)$, får du $F'\big(g(x)\big) \cdot g'(x)$. Har integranden en indre funksjon $g(x)$ og den deriverte $g'(x)$ som faktor, kan du bytte variabel. Sett $u = g(x)$. Da er $du = g'(x)\,dx$, og hele integralet kan skrives med $u$.

  Slik gjør du det: Velg $u$ som den indre funksjonen, og regn ut $du$. Bytt ut alt som har med $x$ å gjøre. Integrer i $u$, og sett tilbake $u = g(x)$ til slutt.

  Eksempel: $\int 2x\left(x^2 + 1\right)^3 dx$. Sett $u = x^2 + 1$, så $du = 2x\,dx$:

  $$\int 2x\left(x^2 + 1\right)^3 dx = \int u^3\,du = \frac{u^4}{4} + C = \frac{\left(x^2 + 1\right)^4}{4} + C$$

  Vanlig feil: å la noen $x$-er stå igjen i integralet etter byttet. Integralet må være skrevet med bare $u$ før du integrerer. Går ikke det, har du valgt feil $u$.
- **Telleren er den deriverte av nevneren**: $$\int \frac{u'(x)}{u(x)}\,dx = \ln|u(x)| + C$$

  Dette er et spesialtilfelle av substitusjon. Sett $u = u(x)$, altså nevneren. Da er $du = u'(x)\,dx$, og integralet blir $\int \frac{1}{u}\,du = \ln|u| + C$. Tallverdien er med fordi $\ln$ bare er definert for positive tall. Kjerneregelen gir $\big(\ln|u|\big)' = \frac{u'}{u}$ også når $u < 0$.

  Se etter mønsteret når integranden er en brøk. Deriver nevneren og sammenlign med telleren. Mangler bare en konstant faktor, kan du justere for den.

  Eksempel: $\left(x^2 + 4\right)' = 2x$, og telleren er $x$, altså halvparten:

  $$\int \frac{x}{x^2 + 4}\,dx = \frac{1}{2}\int \frac{2x}{x^2 + 4}\,dx = \frac{1}{2}\ln\left(x^2 + 4\right) + C$$

  Her trengs ikke tallverdien, fordi $x^2 + 4 > 0$ for alle $x$.

  Vanlig feil: å bruke regelen når telleren ikke er den deriverte av nevneren ganget med en konstant. For eksempel er $\int \frac{1}{x^2 + 4}\,dx$ ikke lik $\ln\left(x^2 + 4\right) + C$.
- **Delvis integrasjon**: $$\int u'\,v\,dx = u\,v - \int u\,v'\,dx$$

  Formelen kommer fra produktregelen, $(u\,v)' = u'\,v + u\,v'$. Integrer begge sider: $u\,v = \int u'\,v\,dx + \int u\,v'\,dx$. Flytt det siste leddet over, så får du formelen.

  Bruk den når integranden er et produkt av to ulike typer funksjoner, som $x e^x$, $x\cos x$ eller $x\ln x$. Du bytter da et vanskelig integral med et enklere. Faktoren $v$ blir derivert, og faktoren $u'$ blir integrert.

  Eksempel: $\int x\cos x\,dx$. Velg $v = x$ og $u' = \cos x$. Da er $v' = 1$ og $u = \sin x$:

  $$\int x\cos x\,dx = x\sin x - \int \sin x\,dx = x\sin x + \cos x + C$$

  Sjekk: $(x\sin x + \cos x)' = \sin x + x\cos x - \sin x = x\cos x$.

  Vanlig feil: å glemme minustegnet foran det nye integralet, eller å integrere $u'$ feil. Skriv opp $u$, $u'$, $v$ og $v'$ før du setter inn i formelen.
- **Delbrøkoppspalting** ($a \neq b$): $$\frac{p x + q}{(x - a)(x - b)} = \frac{A}{x - a} + \frac{B}{x - b}$$

  En brøk med en faktorisert andregradsnevner kan skrives som en sum av to enkle brøker. Hver av dem gir et $\ln$-ledd når du integrerer: $\int \frac{A}{x - a}\,dx = A\ln|x - a| + C$. Kravet $a \neq b$ betyr at nevneren har to ulike faktorer. Telleren må ha lavere grad enn nevneren.

  Slik gjør du det: Gang begge sider med $(x - a)(x - b)$. Da får du $p x + q = A(x - b) + B(x - a)$, som skal gjelde for alle $x$. Sett inn $x = a$ og $x = b$ for å finne $A$ og $B$.

  Eksempel:

  $$\frac{5x - 1}{(x - 1)(x + 1)} = \frac{A}{x - 1} + \frac{B}{x + 1} \quad\Rightarrow\quad 5x - 1 = A(x + 1) + B(x - 1)$$

  $x = 1$ gir $4 = 2A$, så $A = 2$. $x = -1$ gir $-6 = -2B$, så $B = 3$. Da er

  $$\int \frac{5x - 1}{x^2 - 1}\,dx = 2\ln|x - 1| + 3\ln|x + 1| + C$$

  Vanlig feil: å bruke metoden når telleren har like høy grad som nevneren. Da må du først gjøre polynomdivisjon.

## Nøkkelpunkter
- Se etter en indre funksjon med den deriverte som faktor: $\sin^3 x \cdot \cos x$ har $u = \sin x$.

  Substitusjon virker når integranden har en indre funksjon og den deriverte av den som faktor. I $\sin^3 x \cdot \cos x$ er $\sin x$ den indre funksjonen, opphøyd i tredje. Faktoren $\cos x$ er den deriverte av $\sin x$. Derfor er $u = \sin x$ riktig valg.

  Slik gjør du det: Se etter et uttrykk inne i en potens, en rot, en eksponent eller en annen funksjon. Deriver det. Står den deriverte som faktor, eventuelt ganget med en konstant? Da er uttrykket din $u$.

  Eksempel: Med $u = \sin x$ er $du = \cos x\,dx$:

  $$\int \sin^3 x \cdot \cos x\,dx = \int u^3\,du = \frac{u^4}{4} + C = \frac{\sin^4 x}{4} + C$$

  I $\int x e^{x^2}\,dx$ er $u = x^2$ og $du = 2x\,dx$. Faktoren $x$ er halvparten av $2x$, så integralet blir $\frac{1}{2}e^{x^2} + C$.

  Vanlig feil: å velge $u = \cos x$ i det første eksempelet. Da er $du = -\sin x\,dx$, og den faktoren finnes ikke i integranden.
- Delvis integrasjon: velg $v$ slik at $v'$ blir enklere, ofte $v = x$.

  I formelen blir $v$ derivert og $u'$ integrert. Målet er at det nye integralet $\int u\,v'\,dx$ skal bli enklere enn det du startet med. Deriverer du $x$, får du $1$, og da forsvinner $x$-faktoren. Derfor velger du ofte $v = x$ når den andre faktoren er $e^{kx}$, $\sin x$ eller $\cos x$. De er lette å integrere.

  Unntaket er $\ln x$. Den er vanskelig å integrere, men lett å derivere. Da velger du $v = \ln x$.

  Eksempel: $\int x\ln x\,dx$. Velg $v = \ln x$ og $u' = x$. Da er $v' = \frac{1}{x}$ og $u = \frac{x^2}{2}$:

  $$\int x\ln x\,dx = \frac{x^2}{2}\ln x - \int \frac{x^2}{2} \cdot \frac{1}{x}\,dx = \frac{x^2}{2}\ln x - \frac{x^2}{4} + C$$

  Vanlig feil: å velge $v = e^x$ og $u' = x$ i $\int x e^x\,dx$. Da blir det nye integralet $\int \frac{x^2}{2}e^x\,dx$, som er verre enn det du startet med.
- Delbrøk: faktoriser nevneren og finn $A$ og $B$ ved å sette inn nullpunktene.

  Når du har ganget opp, har du en likning som $p x + q = A(x - b) + B(x - a)$. Den gjelder for alle $x$, så du kan velge $x$ fritt. Velger du et nullpunkt i nevneren, forsvinner det ene leddet. Da kan du lese av den andre konstanten direkte.

  Slik gjør du det: Faktoriser nevneren, for eksempel med abc-formelen. Skriv opp delbrøkene med $A$ og $B$, og gang med nevneren. Sett inn det ene nullpunktet og finn den ene konstanten. Sett inn det andre og finn den andre.

  Eksempel: $\frac{4}{x^2 - 4} = \frac{4}{(x - 2)(x + 2)}$ gir $4 = A(x + 2) + B(x - 2)$. Med $x = 2$ er $4 = 4A$, så $A = 1$. Med $x = -2$ er $4 = -4B$, så $B = -1$:

  $$\int \frac{4}{x^2 - 4}\,dx = \ln|x - 2| - \ln|x + 2| + C$$

  Sjekk ved å sette sammen igjen: $\frac{1}{x - 2} - \frac{1}{x + 2} = \frac{(x + 2) - (x - 2)}{x^2 - 4} = \frac{4}{x^2 - 4}$.

  Vanlig feil: å blande hvilket ledd som forsvinner. Med $x = 2$ blir faktoren $(x - 2)$ null, så det er leddet med $B$ som forsvinner, og du finner $A$.
- Bestemte integraler: bytt grenser ved substitusjon, eller sett tilbake før du setter inn grensene.

  Grensene i et bestemt integral er $x$-verdier. Etter en substitusjon integrerer du i $u$. Da må grensene også være $u$-verdier, eller så må du gå tilbake til $x$ før du setter inn.

  Metode 1: Regn ut nye grenser med $u = g(x)$. Nedre grense blir $g(a)$, og øvre grense blir $g(b)$. Sett dem inn i den antideriverte i $u$.

  Metode 2: Finn den antideriverte i $u$, sett tilbake $u = g(x)$, og bruk de opprinnelige grensene.

  Eksempel: $\int_0^2 2x\,e^{x^2}\,dx$ med $u = x^2$. Da gir $x = 0$ at $u = 0$, og $x = 2$ gir $u = 4$:

  $$\int_0^2 2x\,e^{x^2}\,dx = \int_0^4 e^u\,du = \Big[e^u\Big]_0^4 = e^4 - 1$$

  Vanlig feil: å bruke de gamle $x$-grensene på den antideriverte i $u$. Her ville det gitt $e^2 - 1$, som er feil.

## Eksamensoppgaver
### eksamen-2: To integraler uten hjelpemidler
- eksamen: R2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R2_2025_v%C3%A5r_L%C3%98SNING
- regel: grunnintegraler, telleren-er-den-deriverte-av-nevneren

#### a)
Regn ut $$\int_0^1 \left(3e^{3x} + 4x\right)dx$$

##### Hint
En antiderivert til $3e^{3x}$ er $e^{3x}$.

##### Løsning
$$\int_0^1 \left(3e^{3x} + 4x\right)dx = \Big[e^{3x} + 2x^2\Big]_0^1 = (e^3 + 2) - (1 + 0) = e^3 + 1$$

##### Svar
uttrykk: e^3 + 1

#### b)
Regn ut $$\int \frac{2x + 1}{x^2 + x - 2}\,dx$$

##### Hint
Deriver nevneren.

##### Løsning
$\left(x^2 + x - 2\right)' = 2x + 1$, som er telleren. Da er
$$\int \frac{2x + 1}{x^2 + x - 2}\,dx = \ln\left|x^2 + x - 2\right| + C$$

### eksamen-3: Substitusjon med trigonometriske funksjoner
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 1
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 9
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING
- regel: substitusjon

#### a)
Regn ut $$\int \cos^4 x \cdot \sin x\,dx$$

##### Hint
Sett $u = \cos x$. Da er $du = -\sin x\,dx$.

##### Løsning
$$\int \cos^4 x \cdot \sin x\,dx = -\int u^4\,du = -\frac{u^5}{5} + C = -\frac{\cos^5 x}{5} + C$$

## Øvingsoppgaver
### oving-3: Delvis integrasjon
- nivå: middels
- regel: delvis-integrasjon

#### a)
Regn ut $$\int x e^{2x}\,dx$$

##### Hint
Velg $v = x$ og $u' = e^{2x}$, så $u = \frac{1}{2}e^{2x}$.

##### Løsning
$$\int x e^{2x}\,dx = \frac{1}{2}x e^{2x} - \int \frac{1}{2}e^{2x}\,dx = \frac{1}{2}x e^{2x} - \frac{1}{4}e^{2x} + C = \frac{(2x - 1)e^{2x}}{4} + C$$

### oving-4: Delbrøkoppspalting
- nivå: middels
- regel: delbrokoppspalting

#### a)
Regn ut $$\int \frac{3}{x^2 - x - 2}\,dx$$

##### Hint
$x^2 - x - 2 = (x - 2)(x + 1)$.

##### Løsning
$$\frac{3}{(x - 2)(x + 1)} = \frac{A}{x - 2} + \frac{B}{x + 1} \quad\Rightarrow\quad 3 = A(x + 1) + B(x - 2)$$
$x = 2$ gir $A = 1$, og $x = -1$ gir $B = -1$.
$$\int \frac{3}{x^2 - x - 2}\,dx = \ln|x - 2| - \ln|x + 1| + C$$

### oving-5: Delvis integrasjon med grenser
- nivå: vanskelig
- regel: delvis-integrasjon

#### a)
Regn ut $$\int_0^{\pi} x\sin x\,dx$$

##### Hint
Velg $v = x$ og $u' = \sin x$.

##### Løsning
$$\int_0^{\pi} x\sin x\,dx = \Big[-x\cos x\Big]_0^{\pi} + \int_0^{\pi} \cos x\,dx = (-\pi \cdot (-1) - 0) + \Big[\sin x\Big]_0^{\pi} = \pi + 0 = \pi$$

##### Svar
uttrykk: pi

## Flervalg
### flervalg-1
- regel: grunnintegraler

Hva er $\int \sin(2x)\,dx$?

- [x] $-\frac{1}{2}\cos(2x) + C$
  Riktig. $\left(-\frac{1}{2}\cos(2x)\right)' = -\frac{1}{2} \cdot (-\sin(2x)) \cdot 2 = \sin(2x)$.
- [ ] $-2\cos(2x) + C$
  Du har ganget med den indre deriverte. Ved integrasjon deler du på $k = 2$.
- [ ] $\frac{1}{2}\cos(2x) + C$
  Fortegnsfeil. Den deriverte av $\cos u$ er $-\sin u$, så du trenger $-\cos$ for å få $\sin$.
- [ ] $-\cos(2x) + C$
  Du har glemt faktoren $\frac{1}{k}$. Deriverer du $-\cos(2x)$, får du $2\sin(2x)$.

### flervalg-2
- regel: grunnintegraler

Hva er $\int e^{-3x}\,dx$?

- [x] $-\frac{1}{3}e^{-3x} + C$
  Riktig. $\int e^{kx}\,dx = \frac{1}{k}e^{kx} + C$ med $k = -3$.
- [ ] $-3e^{-3x} + C$
  Det er den deriverte av $e^{-3x}$. Ved integrasjon deler du på $k$ i stedet for å gange.
- [ ] $\frac{1}{3}e^{-3x} + C$
  Du har mistet fortegnet til $k = -3$. $\frac{1}{k} = -\frac{1}{3}$.
- [ ] $e^{-3x} + C$
  Bare $e^x$ er sin egen antideriverte. Deriverer du $e^{-3x}$, får du $-3e^{-3x}$.

### flervalg-3
- regel: grunnintegraler

Regn ut $\int_0^{\pi} \sin x\,dx$.

- [x] $2$
  Riktig. $\Big[-\cos x\Big]_0^{\pi} = -\cos \pi - (-\cos 0) = 1 + 1 = 2$.
- [ ] $-2$
  Du har brukt $\cos x$ som antiderivert. Den riktige er $-\cos x$, fordi $(\cos x)' = -\sin x$.
- [ ] $0$
  Du har brukt $\sin x$ som antiderivert: $\sin \pi - \sin 0 = 0$. En antiderivert til $\sin x$ er $-\cos x$.
- [ ] $1$
  Du har glemt nedre grense. $-\cos 0 = -1$ skal trekkes fra.

### flervalg-4
- regel: substitusjon

Hva er $\int 3x^2\left(x^3 + 2\right)^4 dx$?

- [x] $\frac{1}{5}\left(x^3 + 2\right)^5 + C$
  Riktig. $u = x^3 + 2$ gir $du = 3x^2\,dx$, så integralet er $\int u^4\,du = \frac{u^5}{5} + C$.
- [ ] $\frac{3}{5}x^2\left(x^3 + 2\right)^5 + C$
  Du har latt $3x^2$ stå igjen. Den faktoren er $du$, og den forsvinner i byttet.
- [ ] $\left(x^3 + 2\right)^5 + C$
  Du har glemt å dele på 5. $\int u^4\,du = \frac{u^5}{5} + C$.
- [ ] $\frac{1}{15}\left(x^3 + 2\right)^5 + C$
  Du har delt på 3 én gang for mye. Faktoren $3x^2$ står allerede i integralet, så $du = 3x^2\,dx$ dekker den.

### flervalg-5
- regel: substitusjon

Du setter $u = \sin x$ i $\int \sin^3 x \cdot \cos x\,dx$. Hva blir integralet skrevet med $u$?

- [x] $\int u^3\,du$
  Riktig. $du = \cos x\,dx$, så $\sin^3 x \cdot \cos x\,dx = u^3\,du$. Svaret blir $\frac{\sin^4 x}{4} + C$.
- [ ] $\int u^3 \cos x\,du$
  Du har latt $\cos x$ stå igjen. Faktoren $\cos x\,dx$ er nettopp $du$, så den forsvinner i byttet.
- [ ] $-\int u^3\,du$
  Du har brukt $du = -\sin x\,dx$, som hører til $u = \cos x$. Med $u = \sin x$ er $du = \cos x\,dx$, uten minus.
- [ ] $\int 3u^2\,du$
  Du har derivert $u^3$. Integranden er $u^3$, og den skal integreres.

### flervalg-6
- regel: telleren-er-den-deriverte-av-nevneren

Hva er $\int \frac{x}{x^2 + 9}\,dx$?

- [x] $\frac{1}{2}\ln\left(x^2 + 9\right) + C$
  Riktig. $\left(x^2 + 9\right)' = 2x$, og telleren er halvparten av det.
- [ ] $\ln\left(x^2 + 9\right) + C$
  Du har glemt å justere for faktoren. Telleren er $x$, mens den deriverte av nevneren er $2x$.
- [ ] $2\ln\left(x^2 + 9\right) + C$
  Du har ganget med 2 i stedet for å dele. Deriver svaret: $2 \cdot \frac{2x}{x^2 + 9} = \frac{4x}{x^2 + 9}$.
- [ ] $\frac{x^2}{2} \cdot \ln\left(x^2 + 9\right) + C$
  Du har integrert telleren og nevneren hver for seg. Bruk at telleren er den deriverte av nevneren, bortsett fra faktoren $\frac{1}{2}$.

### flervalg-7
- regel: delvis-integrasjon

Hva er $\int x e^x\,dx$?

- [x] $x e^x - e^x + C$
  Riktig. $v = x$ og $u' = e^x$ gir $x e^x - \int e^x\,dx = x e^x - e^x + C$.
- [ ] $x e^x + e^x + C$
  Du har glemt minustegnet foran det nye integralet. Formelen er $u\,v - \int u\,v'\,dx$.
- [ ] $\frac{x^2}{2}e^x + C$
  Du har integrert begge faktorene hver for seg. Integralet av et produkt er ikke produktet av integralene.
- [ ] $x e^x + C$
  Du har glemt det nye integralet $\int u\,v'\,dx = \int e^x\,dx$.

### flervalg-8
- regel: delbrokoppspalting

$\frac{4}{(x - 1)(x + 3)} = \frac{A}{x - 1} + \frac{B}{x + 3}$. Finn $A$ og $B$.

- [x] $A = 1$ og $B = -1$
  Riktig. $4 = A(x + 3) + B(x - 1)$. $x = 1$ gir $4 = 4A$, og $x = -3$ gir $4 = -4B$.
- [ ] $A = -1$ og $B = 1$
  Du har byttet om $A$ og $B$. Med $x = 1$ forsvinner leddet med $B$, så du finner $A$.
- [ ] $A = 4$ og $B = 4$
  Du har satt begge tellerne lik 4. Gang begge sider med nevneren og sett inn nullpunktene.
- [ ] $A = 1$ og $B = 1$
  Fortegnsfeil. $x = -3$ gir $B(-3 - 1) = -4B = 4$, så $B = -1$.

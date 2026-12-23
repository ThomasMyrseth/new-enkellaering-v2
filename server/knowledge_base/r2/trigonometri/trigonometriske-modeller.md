---
tittel: Trigonometriske funksjoner og modeller
rekkefølge: 3
---
Periodiske fenomener som dagslengde, tidevann og temperatur over døgnet kan modelleres med en sinusfunksjon. Den deriverte forteller hvor raskt størrelsen endrer seg.

## Regler
- **Sinusmodell**: $$f(x) = A\sin(cx + \varphi) + d \qquad \text{periode } p = \frac{2\pi}{c}$$

  Grafen til $\sin x$ svinger mellom $-1$ og $1$ med periode $2\pi$. Hver konstant i modellen endrer grafen på sin måte. $A$ strekker grafen loddrett, så den svinger mellom $d - A$ og $d + A$. $d$ flytter grafen opp eller ned. $c$ bestemmer hvor raskt grafen svinger. $\varphi$ forskyver grafen sidelengs.

  Perioden følger av at $\sin u$ gjentar seg når $u$ øker med $2\pi$. Her er $u = cx + \varphi$. Når $x$ øker med $p$, øker $u$ med $c \cdot p$. Én hel svingning krever $c \cdot p = 2\pi$, altså $p = \frac{2\pi}{c}$.

  Bruk modellen for fenomener som gjentar seg med fast periode, som dagslengde, tidevann og temperatur.

  Eksempel: $f(x) = 3\sin\left(\frac{\pi}{6}x - \frac{\pi}{2}\right) + 10$ har amplitude $3$ og likevektslinje $y = 10$. Den svinger mellom $7$ og $13$, og perioden er

  $$p = \frac{2\pi}{\frac{\pi}{6}} = 12$$

  Vanlig feil: å tro at grafen er forskjøvet $\varphi$. Sett $c$ utenfor en parentes: $\frac{\pi}{6}x - \frac{\pi}{2} = \frac{\pi}{6}(x - 3)$. Grafen er altså forskjøvet $3$ mot høyre, ikke $\frac{\pi}{2}$.
- **Derivasjon**: $$(\sin x)' = \cos x \qquad (\cos x)' = -\sin x \qquad (\tan x)' = 1 + \tan^2 x$$

  Den deriverte forteller hvor bratt grafen er. $(\sin x)' = \cos x$ betyr at stigningstallet til sinusgrafen er lik cosinusverdien i samme punkt. I $x = 0$ stiger sinusgrafen med stigningstall $\cos 0 = 1$. I $x = \frac{\pi}{2}$ er sinus på toppen, og der er $\cos\frac{\pi}{2} = 0$. Tilsvarende synker cosinus der sinus er positiv, og derfor er $(\cos x)' = -\sin x$.

  Tangensregelen får du med brøkregelen:

  $$(\tan x)' = \frac{\cos x \cdot \cos x - \sin x \cdot (-\sin x)}{\cos^2 x} = \frac{\cos^2 x + \sin^2 x}{\cos^2 x}$$

  Deler du opp brøken, får du $1 + \tan^2 x$. Bruker du identiteten i telleren, får du $\frac{1}{\cos^2 x}$. Begge svarene er riktige.

  Reglene gjelder bare når $x$ er i radianer. I grader får du en ekstra faktor $\frac{\pi}{180}$.

  Eksempel: $g(x) = \sin x + 2\cos x$ gir $g'(x) = \cos x - 2\sin x$. Da er $g'\left(\frac{\pi}{2}\right) = 0 - 2 \cdot 1 = -2$, så grafen synker der.

  Vanlig feil: å glemme minustegnet i $(\cos x)' = -\sin x$.
- **Med kjerne**: $$\big(A\sin(cx + \varphi)\big)' = Ac\cos(cx + \varphi)$$

  Dette er kjerneregelen brukt på en sinusfunksjon. Kjernen er $u = cx + \varphi$, og $u' = c$. Den ytre funksjonen er $A\sin u$, med derivert $A\cos u$. Vi ganger den ytre deriverte med den deriverte av kjernen:

  $$\big(A\sin(cx + \varphi)\big)' = A\cos(cx + \varphi) \cdot c$$

  Konstantleddet $d$ i en sinusmodell forsvinner når du deriverer. Faseforskyvningen $\varphi$ blir stående inne i cosinus. For cosinus gjelder det samme, med minustegn: $\big(A\cos(cx + \varphi)\big)' = -Ac\sin(cx + \varphi)$.

  Bruk regelen hver gang du skal finne hvor raskt en sinusmodell endrer seg.

  Eksempel: $f(x) = 4\sin(3x - 1) + 2$ gir

  $$f'(x) = 4 \cdot 3\cos(3x - 1) = 12\cos(3x - 1)$$

  Vanlig feil: å glemme faktoren $c$. Da blir svaret feil med en faktor $c$. I modeller er $c$ ofte et lite tall, som $0{,}0172$, så feilen blir stor.

## Nøkkelpunkter
- $A$ er amplituden (halve forskjellen mellom største og minste verdi), og $d$ er likevektslinja (gjennomsnittet av største og minste verdi).

  Grafen svinger mellom en største verdi $f_{\max}$ og en minste verdi $f_{\min}$. Likevektslinja ligger midt mellom dem. Amplituden er avstanden fra likevektslinja opp til toppen:

  $$A = \frac{f_{\max} - f_{\min}}{2} \qquad d = \frac{f_{\max} + f_{\min}}{2}$$

  Dette følger av at sinus går mellom $-1$ og $1$. Da går $f$ mellom $d - A$ og $d + A$. Løser du $d + A = f_{\max}$ og $d - A = f_{\min}$, får du formlene over.

  Bruk dem når du skal lage en modell ut fra topp og bunn, eller tolke tallene i en gitt modell.

  Eksempel: Temperaturen i en by varierer mellom $-4^{\circ}\text{C}$ og $18^{\circ}\text{C}$ over året. Da er

  $$A = \frac{18 - (-4)}{2} = 11 \qquad d = \frac{18 + (-4)}{2} = 7$$

  Modellen svinger rundt $7^{\circ}\text{C}$, med utslag $11^{\circ}\text{C}$ hver vei.

  Vanlig feil: å bruke hele forskjellen $f_{\max} - f_{\min}$ som amplitude. Amplituden er bare halvparten.
- Perioden bestemmer $c$: én periode per år gir $c = \frac{2\pi}{365}$.

  Fra $p = \frac{2\pi}{c}$ får du $c = \frac{2\pi}{p}$. Du finner altså $c$ ved å dele en hel runde, $2\pi$, på perioden. Perioden må være målt i samme enhet som $x$. Måles $x$ i døgn og fenomenet gjentar seg hvert år, er $p = 365$. Det gir $c = \frac{2\pi}{365} \approx 0{,}0172$, som i dagslengdemodellen i eksamensoppgaven.

  Eksempel: Tidevannet har en periode på omtrent $12{,}4$ timer. Med $x$ i timer er

  $$c = \frac{2\pi}{12{,}4} \approx 0{,}507$$

  Måles $x$ i døgn i stedet, er perioden $\frac{12{,}4}{24} \approx 0{,}517$ døgn, og da er $c \approx 12{,}2$.

  Vanlig feil: å sette $c$ lik perioden, eller å glemme $2\pi$. Sjekk svaret ved å regne ut $\frac{2\pi}{c}$. Du skal få perioden tilbake.
- Endringen er raskest når grafen krysser likevektslinja, og da er $|f'(x)| = Ac$.

  Den deriverte er $f'(x) = Ac\cos(cx + \varphi)$. Den har størst tallverdi når $\cos(cx + \varphi) = 1$ eller $-1$. Da er $\sin(cx + \varphi) = 0$, så $f(x) = d$. Grafen ligger altså på likevektslinja. Der er den brattest, og stigningstallet er $Ac$ eller $-Ac$. På toppen og i bunnen er det motsatt: der er $f'(x) = 0$.

  Slik gjør du det: Sett $cx + \varphi = 0$ for raskest økning, eller $cx + \varphi = \pi$ for raskest nedgang. Legg til hele perioder, og løs for $x$. Den største endringen er $Ac$, målt i enheten til $f$ per enhet av $x$.

  Eksempel: $h(t) = 1{,}5\sin\left(\frac{\pi}{6}t\right) + 2$ er vannstanden i meter etter $t$ timer. Den største endringen er

  $$Ac = 1{,}5 \cdot \frac{\pi}{6} = \frac{\pi}{4} \approx 0{,}79 \text{ m per time}$$

  Vannstanden stiger raskest når $\frac{\pi}{6}t = 0$ eller $2\pi$, altså ved $t = 0$ og $t = 12$. Den synker raskest når $\frac{\pi}{6}t = \pi$, altså ved $t = 6$.

  Vanlig feil: å lete etter den raskeste endringen på toppen av grafen. Der står grafen stille, og $f'(x) = 0$.
- På del 2 kan du lage modellen med sinusregresjon i GeoGebra. Begrunn at modelltypen passer.

  Har du data i en tabell, kan GeoGebra finne konstantene i sinusmodellen for deg. Regresjon gir alltid en funksjon, også når modelltypen passer dårlig. Derfor må du begrunne valget. En sinusmodell passer når fenomenet gjentar seg med fast periode, og svingningene er omtrent like store opp og ned.

  Slik gjør du det: Legg dataene inn i regnearket og velg sinusregresjon. Skriv opp modellen med avrundede tall. Begrunn modelltypen: si hva som gjentar seg, og hvor lang perioden er. Sjekk til slutt at $\frac{2\pi}{c}$ fra modellen ligger nær den perioden du venter.

  Eksempel: Månedlige middeltemperaturer for to år gir en modell med $c \approx 0{,}52$, der $x$ er måneder. Da er perioden

  $$p = \frac{2\pi}{0{,}52} \approx 12{,}1 \text{ måneder}$$

  Det passer med at temperaturen gjentar seg hvert år, så modelltypen er rimelig.

  Vanlig feil: å skrive opp funksjonen uten noen begrunnelse. En annen feil er å bruke data fra mindre enn én hel periode. Da kan regresjonen gi en periode som ikke passer med fenomenet.
- Pass på enhetene: timer per døgn eller minutter per døgn.

  Modellen regner i de enhetene oppgaven har valgt. Er $D(x)$ dagslengde i timer og $x$ antall døgn, måler $D'(x)$ endringen i timer per døgn. Spør oppgaven om minutter per døgn, må du gjøre om.

  Slik gjør du det: Skriv enheten til funksjonsverdien og til $x$ ved siden av modellen. Enheten til den deriverte er enheten til funksjonsverdien per enhet av $x$. Gjør om før du løser en likning med $D'(x)$, slik at begge sider har samme enhet.

  Eksempel: Dagslengden skal endre seg med $4$ minutter per døgn. Det er

  $$\frac{4}{60} \approx 0{,}0667 \text{ timer per døgn}$$

  Du løser altså $D'(x) = 0{,}0667$, ikke $D'(x) = 4$. Andre veien gjør du om ved å gange med $60$: $0{,}1032$ timer per døgn er $0{,}1032 \cdot 60 \approx 6{,}2$ minutter per døgn.

  Vanlig feil: å sette minutter inn i en modell som regner i timer. Da får likningen ofte ingen løsning, fordi $|D'(x)|$ aldri blir så stor.

## Eksamensoppgaver
### eksamen-4: Dagslengde gjennom året
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 3
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING
- regel: sinusmodell, med-kjerne

#### a)
Antall timer med dagslys på et sted er gitt ved
$$D(x) = 6\sin(0{,}0172x - 1{,}39) + 12{,}5$$
der $x$ er antall døgn etter 31. desember 2024. Forklar hva tallene 6, 12,5 og 0,0172 betyr i praksis.

##### Hint
Finn største og minste verdi og perioden.

##### Løsning
- $12{,}5$ er likevektslinja: gjennomsnittlig dagslengde er 12,5 timer.
- $6$ er amplituden: dagslengden varierer mellom $12{,}5 - 6 = 6{,}5$ og $12{,}5 + 6 = 18{,}5$ timer.
- $0{,}0172$ gir perioden $\frac{2\pi}{0{,}0172} \approx 365$ døgn, altså ett år.

#### b)
Når endrer dagslengden seg med 3 minutter per døgn?

##### Hint
3 minutter er $0{,}05$ timer. Løs $D'(x) = 0{,}05$ og $D'(x) = -0{,}05$ med CAS.

##### Løsning
$$D'(x) = 6 \cdot 0{,}0172\cos(0{,}0172x - 1{,}39) = 0{,}1032\cos(0{,}0172x - 1{,}39)$$
CAS gir
$$D'(x) = 0{,}05 \quad\Rightarrow\quad x \approx 18{,}9 \;\text{eller}\; x \approx 142{,}7$$
$$D'(x) = -0{,}05 \quad\Rightarrow\quad x \approx 201{,}5 \;\text{eller}\; x \approx 325{,}4$$
Dagslengden øker med 3 minutter per døgn rundt 19. januar og 23. mai, og den minker med 3 minutter per døgn rundt 21. juli og 21. november.

#### c)
Når endrer dagslengden seg raskest, og hvor stor er endringen da?

##### Hint
$|D'(x)|$ er størst når cosinusleddet er $1$ eller $-1$.

##### Løsning
$$0{,}0172x - 1{,}39 = 0 \quad\Rightarrow\quad x \approx 80{,}8 \qquad 0{,}0172x - 1{,}39 = \pi \quad\Rightarrow\quad x \approx 263{,}5$$
$$|D'(x)| = 0{,}1032 \text{ timer per døgn} \approx 6{,}2 \text{ minutter per døgn}$$
Dagslengden endrer seg raskest rundt 22. mars (øker) og rundt 21. september (minker), med omtrent 6,2 minutter per døgn.

## Øvingsoppgaver
### oving-5: Derivasjon av en sinusmodell
- nivå: lett
- regel: derivasjon, med-kjerne

#### a)
Deriver $f(x) = 3\sin(2x) - \cos x$.

##### Hint
Bruk kjerneregelen på $\sin(2x)$.

##### Løsning
$$f'(x) = 3 \cdot 2\cos(2x) + \sin x = 6\cos(2x) + \sin x$$

##### Svar
uttrykk: 6cos(2x) + sin(x)

## Flervalg
### flervalg-1
- regel: sinusmodell

Hva er perioden til $f(x) = 5\sin\left(\frac{\pi}{4}x\right) + 2$?

- [x] $8$
  Riktig. $p = \frac{2\pi}{c} = \frac{2\pi}{\frac{\pi}{4}} = 8$.
- [ ] $\frac{\pi}{4}$
  Det er $c$, ikke perioden. Perioden er $\frac{2\pi}{c}$.
- [ ] $4$
  Du har glemt 2-tallet: $\frac{\pi}{\frac{\pi}{4}} = 4$. Perioden er $\frac{2\pi}{c}$.
- [ ] $\frac{\pi^2}{2}$
  Du har ganget $2\pi$ med $c$. Del i stedet: $\frac{2\pi}{c}$.

### flervalg-2
- regel: sinusmodell

En sinusmodell har største verdi 18 og minste verdi 6. Hva er amplituden $A$ og likevektslinja $d$?

- [x] $A = 6$ og $d = 12$
  Riktig. $A = \frac{18 - 6}{2} = 6$ og $d = \frac{18 + 6}{2} = 12$.
- [ ] $A = 12$ og $d = 12$
  Du har brukt hele forskjellen $18 - 6$ som amplitude. Amplituden er halvparten.
- [ ] $A = 6$ og $d = 6$
  Likevektslinja er gjennomsnittet av største og minste verdi, ikke den minste verdien.
- [ ] $A = 12$ og $d = 6$
  Begge er feil. $A$ er halve forskjellen, og $d$ er gjennomsnittet: $A = 6$ og $d = 12$.

### flervalg-3
- regel: sinusmodell

Hvor mye er grafen til $f(x) = \sin\left(2x - \frac{\pi}{2}\right)$ forskjøvet i forhold til $\sin(2x)$?

- [x] $\frac{\pi}{4}$ mot høyre
  Riktig. $2x - \frac{\pi}{2} = 2\left(x - \frac{\pi}{4}\right)$, så grafen er forskjøvet $\frac{\pi}{4}$ mot høyre.
- [ ] $\frac{\pi}{2}$ mot høyre
  Du har lest av $\varphi$ direkte. Sett $c = 2$ utenfor en parentes først.
- [ ] $\frac{\pi}{4}$ mot venstre
  Fortegnsfeil. $x - \frac{\pi}{4}$ betyr en forskyvning mot høyre.
- [ ] $\pi$ mot høyre
  Du har ganget med $c = 2$. Du skal dele: $\frac{\frac{\pi}{2}}{2} = \frac{\pi}{4}$.

### flervalg-4
- regel: sinusmodell

En temperaturmodell har periode 24 timer. Hva er $c$ i $A\sin(cx + \varphi) + d$?

- [x] $c = \frac{\pi}{12}$
  Riktig. $c = \frac{2\pi}{p} = \frac{2\pi}{24} = \frac{\pi}{12}$. Kontroll: $\frac{2\pi}{c} = 24$.
- [ ] $c = 24$
  Du har satt $c$ lik perioden. Da blir perioden $\frac{2\pi}{24} \approx 0{,}26$ timer.
- [ ] $c = 48\pi$
  Du har ganget $2\pi$ med perioden. Det er $c = \frac{2\pi}{p}$.
- [ ] $c = \frac{1}{24}$
  Du har glemt $2\pi$. Da blir perioden $2\pi \cdot 24 \approx 151$ timer.

### flervalg-5
- regel: derivasjon

Deriver $g(x) = 2\sin x + 3\cos x$.

- [x] $g'(x) = 2\cos x - 3\sin x$
  Riktig. $(\sin x)' = \cos x$ og $(\cos x)' = -\sin x$.
- [ ] $g'(x) = 2\cos x + 3\sin x$
  Du har glemt minustegnet i $(\cos x)' = -\sin x$.
- [ ] $g'(x) = -2\cos x + 3\sin x$
  Du har byttet om fortegnene. Det er cosinus som får minus når den deriveres, ikke sinus.
- [ ] $g'(x) = -2\cos x - 3\sin x$
  $(\sin x)' = \cos x$, uten minus. Bare $(\cos x)'$ gir minus.

### flervalg-6
- regel: derivasjon

$f(x) = \tan x$. Hva er $f'\left(\frac{\pi}{4}\right)$?

- [x] $2$
  Riktig. $f'(x) = 1 + \tan^2 x$, og $\tan\frac{\pi}{4} = 1$ gir $1 + 1 = 2$.
- [ ] $1$
  Det er $\tan\frac{\pi}{4}$, funksjonsverdien. Den deriverte er $1 + \tan^2 x$.
- [ ] $\frac{1}{2}$
  Du har regnet $\cos^2\frac{\pi}{4}$. Den deriverte er $\frac{1}{\cos^2 x}$.
- [ ] $\sqrt{2}$
  Du har regnet $\frac{1}{\cos x}$. Nevneren skal være kvadrert: $\frac{1}{\cos^2 x}$.

### flervalg-7
- regel: med-kjerne

Deriver $f(x) = 5\sin(0{,}5x + 1) + 3$.

- [x] $f'(x) = 2{,}5\cos(0{,}5x + 1)$
  Riktig. $5 \cdot 0{,}5\cos(0{,}5x + 1)$. Konstantleddet 3 forsvinner.
- [ ] $f'(x) = 5\cos(0{,}5x + 1)$
  Du har glemt den indre deriverte $c = 0{,}5$.
- [ ] $f'(x) = 2{,}5\cos(0{,}5x + 1) + 3$
  Konstantleddet $d = 3$ forsvinner når du deriverer.
- [ ] $f'(x) = 2{,}5\cos(0{,}5x)$
  Faseforskyvningen blir stående inne i cosinus. Kjernen $0{,}5x + 1$ er urørt.

### flervalg-8
- regel: med-kjerne, sinusmodell

Dagslengden er $D(x) = 6\sin(0{,}5x) + 10$. Hva er den største endringen per tidsenhet, $|D'(x)|$?

- [x] $3$
  Riktig. $D'(x) = 3\cos(0{,}5x)$, og $|\cos| \leq 1$. Den største endringen er $A \cdot c = 6 \cdot 0{,}5 = 3$.
- [ ] $6$
  Du har glemt faktoren $c = 0{,}5$ fra kjerneregelen.
- [ ] $0$
  Det er endringen på toppen av grafen. Den største endringen er der grafen krysser likevektslinja.
- [ ] $16$
  Det er den største verdien av $D(x)$, ikke av $D'(x)$.

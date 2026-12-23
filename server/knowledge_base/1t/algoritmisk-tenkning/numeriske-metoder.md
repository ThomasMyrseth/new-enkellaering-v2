---
tittel: Numeriske metoder med programmering
rekkefølge: 3
---
Noen problemer er vanskelige å løse eksakt, men lette å løse tilnærmet med et program. To typiske eksempler i 1T er halveringsmetoden for nullpunkter og areal under en graf med mange smale rektangler.

## Regler
- **Halveringsmetoden** ($f(a)$ og $f(b)$ har ulikt fortegn): $$m = \frac{a + b}{2}, \quad \text{behold den halvdelen der fortegnet skifter}$$

  Har grafen til $f$ ingen brudd, og $f(a)$ og $f(b)$ har ulikt fortegn, må grafen krysse $x$-aksen mellom $a$ og $b$. Da finnes et nullpunkt i intervallet. Du regner ut midtpunktet $m$ og ser på fortegnet til $f(m)$. Nullpunktet ligger i den halvdelen der fortegnet skifter. Den halvdelen blir det nye intervallet, og så gjentar du.

  Bruk metoden når du skal løse $f(x) = 0$ og ikke kan løse likningen eksakt, for eksempel en tredjegradslikning.

  Eksempel: $f(x) = x^2 - 2$ med $a = 1$ og $b = 2$. Her er $f(1) = -1$ og $f(2) = 2$.

  Runde 1: $m = 1{,}5$ og $f(1{,}5) = 0{,}25 > 0$. Fortegnet skifter mellom 1 og 1,5.

  Runde 2: $m = 1{,}25$ og $f(1{,}25) = -0{,}4375 < 0$. Nullpunktet ligger mellom 1,25 og 1,5.

  Runde 3: $m = 1{,}375$ og $f(1{,}375) \approx -0{,}11 < 0$. Nullpunktet ligger mellom 1,375 og 1,5. Det eksakte svaret er $\sqrt{2} \approx 1{,}414$.

  Vanlig feil: å beholde feil halvdel. Behold alltid halvdelen der $f$ har ulikt fortegn i de to endepunktene.
- **Areal med rektangler** (venstre endepunkt, bredde $\Delta x = \frac{b - a}{n}$): $$A \approx \sum_{i = 0}^{n - 1} f(a + i \cdot \Delta x) \cdot \Delta x$$

  Du deler intervallet fra $a$ til $b$ i $n$ like brede strimler med bredde $\Delta x = \frac{b - a}{n}$. Over hver strimmel står et rektangel med høyde lik funksjonsverdien i venstre endepunkt. Rektangel nummer $i$ starter i $x = a + i \cdot \Delta x$, der $i$ går fra $0$ til $n - 1$. Summen av arealene er omtrent arealet under grafen.

  Summetegnet $\sum$ betyr «legg sammen alle leddene». I et program blir det en løkke med `for i in range(n)`, som gir nettopp $i = 0, 1, \ldots, n - 1$.

  Eksempel: $f(x) = x^2$ fra $0$ til $2$ med $n = 4$. Da er $\Delta x = \frac{2 - 0}{4} = 0{,}5$, og venstre endepunkter er $0$, $0{,}5$, $1$ og $1{,}5$:

  $$A \approx (0 + 0{,}25 + 1 + 2{,}25) \cdot 0{,}5 = 1{,}75$$

  Det virkelige arealet er omtrent $2{,}67$. Summen er for liten fordi grafen stiger.

  Vanlig feil: å la $i$ gå fra 1 til $n$. Da bruker du høyre endepunkt i stedet for venstre.

## Nøkkelpunkter
- Halveringsmetoden halverer usikkerheten for hver runde. Etter 10 runder er intervallet omtrent 1000 ganger mindre.

  Nullpunktet ligger alltid et sted i intervallet du har igjen. Lengden av intervallet er derfor en øvre grense for feilen. Hver runde halverer lengden, så etter $k$ runder er den

  $$\frac{b - a}{2^k}$$

  Siden $2^{10} = 1024$, er intervallet omtrent 1000 ganger mindre etter 10 runder. Etter 20 runder er det omtrent en million ganger mindre.

  Bruk dette til å avgjøre hvor mange runder du trenger, og til å velge stoppbetingelsen i en `while`-løkke.

  Eksempel: Start med intervallet fra 1 til 2, som har lengde 1. Du vil ha lengde under $0{,}0001$. Etter 13 runder er lengden $\frac{1}{8192} \approx 0{,}00012$. Etter 14 runder er den $\frac{1}{16384} \approx 0{,}00006$. Du trenger altså 14 runder.

  Vanlig feil: å tro at feilen er like stor som $f(m)$. Det er lengden av intervallet som sier hvor nær du er nullpunktet.
- Med venstre endepunkt blir summen for stor når grafen synker, og for liten når den stiger.

  Med venstre endepunkt er høyden til hvert rektangel funksjonsverdien i starten av strimmelen. Synker grafen, er starten det høyeste punktet i strimmelen. Rektangelet stikker da over grafen, og summen blir for stor. Stiger grafen, er starten det laveste punktet. Rektangelet ligger da under grafen, og summen blir for liten.

  Bruk dette når du skal kommentere svaret. Det spør eksamen ofte om.

  Eksempel: $f(x) = 4 - \frac{x^2}{4}$ synker fra $x = 0$ til $x = 4$. Fire rektangler med bredde 1 gir

  $$f(0) + f(1) + f(2) + f(3) = 4 + 3{,}75 + 3 + 1{,}75 = 12{,}5$$

  Det virkelige arealet er omtrent $10{,}67$. Summen er for stor, slik det skal være når grafen synker.

  Tips: Med høyre endepunkt er det omvendt. Her gir høyre endepunkt $8{,}5$, som er for lite.

  Vanlig feil: å si at summen er for stor eller for liten uten å begrunne det med om grafen stiger eller synker.
- Flere og smalere rektangler gir en bedre tilnærming. Sammenlign svarene for 100, 1000 og 10 000 rektangler.

  Feilen i hver strimmel er den lille biten mellom rektangelet og grafen. Når strimlene blir smalere, følger rektanglene grafen tettere, og hver bit blir mindre. Summen nærmer seg da det virkelige arealet.

  Sammenligner du svarene for 100, 1000 og 10 000 rektangler, ser du hvilke sifre som har stabilisert seg. Sifrene som ikke endrer seg lenger, kan du stole på.

  Eksempel: For $f(x) = 4 - \frac{x^2}{4}$ fra 0 til 4 gir programmet omtrent

  $$n = 100\text{: } 10{,}7464 \qquad n = 1000\text{: } 10{,}6747 \qquad n = 10\,000\text{: } 10{,}6675$$

  De to siste er like til to desimaler, så arealet er omtrent $10{,}67$.

  Vanlig feil: å skrive av alle desimalene programmet gir. Gi bare de sifrene som er stabile, og rund av.
- Forklar hva hver linje i programmet gjør, særlig startverdiene og stoppbetingelsen.

  Eksamen ber ofte om å forklare et program eller rette en feil i det. Da må du vise at du forstår hva hver variabel betyr. Startverdiene og stoppbetingelsen er der feilene oftest ligger.

  Fremgangsmåte:

  1. Si hva hver variabel står for, for eksempel «`A` er summen av rektanglene så langt».
  2. Forklar startverdiene, for eksempel hvorfor `A = 0`.
  3. Forklar hva som skjer i hver runde.
  4. Forklar når og hvorfor løkka stopper.

  Eksempel: I halveringsprogrammet for $f(x) = x^3 + x - 5$ betyr `while b - a > 0.0001:` at løkka fortsetter så lenge intervallet er lengre enn 0,0001. Linjen `b = m` kjøres når $f(m) > 0$. Det er riktig, fordi $f(a) < 0$. Da skifter fortegnet mellom $a$ og $m$, og nullpunktet ligger der.

  Vanlig feil: å gjenta koden med ord, som «b blir m». Forklar hvorfor linjen står der, ikke bare hva den gjør.

## Eksamensoppgaver
### eksamen-5: Areal under en graf med rektangler
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 2
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING
- regel: areal-med-rektangler

#### a)
Funksjonen $f$ er gitt ved $f(x) = 4 - \frac{x^2}{4}$. Vi vil finne arealet av området mellom $y$-aksen, $x$-aksen og grafen til $f$ for $0 \leq x \leq 4$. Bestem summen av arealene av fire rektangler med bredde 1, der høyden til hvert rektangel er funksjonsverdien i venstre endepunkt.

##### Hint
Høydene er $f(0)$, $f(1)$, $f(2)$ og $f(3)$.

##### Løsning
$$f(0) + f(1) + f(2) + f(3) = 4 + 3{,}75 + 3 + 1{,}75 = 12{,}5$$
Summen av rektanglene er 12,5. Den er større enn det virkelige arealet fordi grafen synker.

##### Svar
tall: 12,5

#### b)
Lag et program som regner ut summen av arealene når du bruker $n$ rektangler.

##### Hint
Bredden er $\frac{4}{n}$. Rektangel nummer $i$ starter i $x = i \cdot \frac{4}{n}$.

##### Løsning
```python
def f(x):
    return 4 - x**2/4

n = 4000
b = 4/n
A = 0
for i in range(n):
    A = A + f(i*b)*b
print(A)
```

##### Svar
tekst

#### c)
Bruk programmet til å bestemme arealet med 4000 rektangler.

##### Hint
Kjør programmet med `n = 4000`.

##### Løsning
Programmet gir omtrent 10,669. Arealet er omtrent 10,67.

##### Svar
tall: 10,67 ± 0,01

## Øvingsoppgaver
### oving-3: Halveringsmetoden
- nivå: vanskelig
- regel: halveringsmetoden

#### a)
Likningen $x^3 + x - 5 = 0$ har én løsning mellom 1 og 2. Lag et program som bruker halveringsmetoden til å finne løsningen med tre desimaler.

##### Hint
Sjekk at $f(1) < 0$ og $f(2) > 0$. Velg midtpunktet, og behold den halvdelen der $f$ skifter fortegn. Gjenta til intervallet er kortere enn 0,0001.

##### Løsning
```python
def f(x):
    return x**3 + x - 5

a = 1
b = 2
while b - a > 0.0001:
    m = (a + b)/2
    if f(m) > 0:
        b = m
    else:
        a = m
print(a, b)
```
$f(1) = -3$ og $f(2) = 5$, så det finnes en løsning mellom. Programmet gir $x \approx 1{,}516$.

##### Svar
tall: 1,516 ± 0,0005

## Flervalg
### flervalg-1
- regel: halveringsmetoden

Du bruker halveringsmetoden på $f(x) = x^2 - 3$ med startintervall fra 1 til 2. Her er $f(1) = -2$ og $f(2) = 1$. Hvilket intervall har du etter to runder?

- [x] Fra 1,5 til 1,75
  Riktig. Runde 1: $f(1{,}5) = -0{,}75 < 0$, så fortegnet skifter mellom 1,5 og 2. Runde 2: $f(1{,}75) = 0{,}0625 > 0$, så fortegnet skifter mellom 1,5 og 1,75.
- [ ] Fra 1,75 til 2
  Du har beholdt feil halvdel i runde 2. $f(1{,}75) > 0$ og $f(2) > 0$ har samme fortegn, så nullpunktet ligger ikke der.
- [ ] Fra 1,25 til 1,5
  Du har beholdt feil halvdel i runde 1. $f(1) < 0$ og $f(1{,}5) < 0$ har samme fortegn, så nullpunktet ligger mellom 1,5 og 2.
- [ ] Fra 1,5 til 2
  Det er intervallet etter bare én runde. I runde 2 halverer du igjen med midtpunktet $1{,}75$.

### flervalg-2
- regel: halveringsmetoden

Startintervallet har lengde 1. Hvor mange runder med halveringsmetoden trenger du før intervallet er kortere enn 0,001?

- [x] 10
  Riktig. Etter $k$ runder er lengden $\frac{1}{2^k}$. $2^9 = 512$ gir $\frac{1}{512} \approx 0{,}002$, og $2^{10} = 1024$ gir $\frac{1}{1024} \approx 0{,}00098 < 0{,}001$.
- [ ] 9
  Etter 9 runder er lengden $\frac{1}{512} \approx 0{,}00195$, som er lengre enn 0,001.
- [ ] 3
  Én runde gir ikke én ny desimal. Hver runde halverer lengden, og du trenger $2^k > 1000$.
- [ ] 1000
  Lengden halveres i hver runde, den minker ikke med 0,001. $2^{10} = 1024 > 1000$, så 10 runder holder.

### flervalg-3
- regel: halveringsmetoden

Et halveringsprogram skal finne nullpunktet med en feil mindre enn 0,001. Hvilken linje skal styre løkka?

- [x] `while b - a > 0.001:`
  Riktig. Nullpunktet ligger alltid i intervallet, så lengden $b - a$ er en øvre grense for feilen. Løkka stopper når lengden er høyst 0,001.
- [ ] `while f(m) > 0.001:`
  Feilen er ikke $f(m)$. Det er lengden av intervallet som sier hvor nær du er nullpunktet. $f(m)$ kan dessuten være negativ, og da stopper løkka for tidlig.
- [ ] `while b - a < 0.001:`
  Ulikheten går feil vei. Intervallet starter lengre enn 0,001, så løkka kjøres aldri.
- [ ] `while a < b:`
  $a$ er alltid mindre enn $b$, så løkka har ingen fornuftig stoppbetingelse. Stopp når $b - a$ er lite nok.

### flervalg-4
- regel: areal-med-rektangler

Du bruker 6 rektangler med venstre endepunkt for å finne arealet under $f(x) = x^2$ fra $x = 0$ til $x = 3$. Hva blir summen av rektanglene?

- [x] $6{,}875$
  Riktig. $\Delta x = \frac{3 - 0}{6} = 0{,}5$. Venstre endepunkter er $0, 0{,}5, 1, 1{,}5, 2, 2{,}5$, så $A \approx (0 + 0{,}25 + 1 + 2{,}25 + 4 + 6{,}25) \cdot 0{,}5 = 6{,}875$.
- [ ] $11{,}375$
  Du har brukt høyre endepunkt, med $i$ fra 1 til $n$. Venstre endepunkt starter i $x = 0$ og slutter i $x = 2{,}5$.
- [ ] $13{,}75$
  Du har lagt sammen høydene, men glemt å gange med bredden $\Delta x = 0{,}5$.
- [ ] $9$
  Det er det eksakte arealet. Rektanglene med venstre endepunkt ligger under grafen, fordi den stiger, så summen blir mindre.

### flervalg-5
- regel: areal-med-rektangler

Du regner ut arealet under $f(x) = x^2 + 1$ fra $x = 0$ til $x = 2$ med 4 rektangler og venstre endepunkt. Summen blir $3{,}75$. Hvordan er den i forhold til det virkelige arealet?

- [x] For liten, fordi grafen stiger.
  Riktig. Når grafen stiger, er venstre endepunkt det laveste punktet i hver strimmel. Rektanglene ligger under grafen. Det virkelige arealet er $\frac{14}{3} \approx 4{,}67$.
- [ ] For stor, fordi grafen stiger.
  Med venstre endepunkt blir summen for stor bare når grafen synker. Her stiger den, så rektanglene ligger under grafen.
- [ ] Nøyaktig, fordi rektanglene er like brede.
  Like brede rektangler gir ikke eksakt areal. Biten mellom rektangelet og grafen mangler i hver strimmel.
- [ ] Det kan ikke avgjøres uten å regne ut det virkelige arealet.
  Det holder å vite om grafen stiger eller synker. $x^2 + 1$ stiger for $x > 0$, så summen er for liten.

### flervalg-6
- regel: areal-med-rektangler

Du deler intervallet fra $x = 1$ til $x = 5$ i $n = 8$ rektangler. Hvor starter rektangel nummer $i$, der $i = 0, 1, \ldots, 7$?

- [x] $x = 1 + 0{,}5i$
  Riktig. $\Delta x = \frac{5 - 1}{8} = 0{,}5$, og rektangel nummer $i$ starter i $a + i \cdot \Delta x = 1 + 0{,}5i$.
- [ ] $x = 0{,}5i$
  Du har glemt startpunktet $a = 1$. Med $i = 0$ skal første rektangel starte i $x = 1$, ikke i $x = 0$.
- [ ] $x = 1 + 0{,}625i$
  Du har regnet $\Delta x = \frac{5}{8}$. Bredden er $\frac{b - a}{n} = \frac{5 - 1}{8} = 0{,}5$.
- [ ] $x = 1 + 2i$
  Du har regnet $\frac{n}{b - a} = \frac{8}{4} = 2$. Bredden er $\frac{b - a}{n} = \frac{4}{8} = 0{,}5$.

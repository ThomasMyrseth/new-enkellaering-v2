---
tittel: Induksjonsbevis
rekkefølge: 1
---
Induksjon viser at en påstand $P(n)$ gjelder for alle naturlige tall. Vi viser at den gjelder for den første $n$, og at den alltid «arves» fra $n = k$ til $n = k + 1$.

## Regler
- **Induksjonsprinsippet**: $$P(1) \text{ sann} \;\text{ og }\; \big(P(k) \Rightarrow P(k + 1)\big) \;\Rightarrow\; P(n) \text{ sann for alle } n \geq 1$$

  $P(n)$ er en påstand som avhenger av et naturlig tall $n$. Et induksjonsbevis har to deler. I starten viser du at $P(1)$ er sann. I induksjonstrinnet antar du at $P(k)$ er sann for en vilkårlig $k$, og viser at da er også $P(k + 1)$ sann.

  Tenk på en rekke dominobrikker. Starten velter den første brikken. Induksjonstrinnet sier at hver brikke som faller, velter den neste. Da faller alle. På samme måte gir $P(1)$ at $P(2)$ er sann, som gir $P(3)$, og så videre.

  Eksempel: Vis at $2 + 4 + \dots + 2n = n(n + 1)$. Start: $n = 1$ gir $2 = 1 \cdot 2$. Trinn: anta at summen er $k(k + 1)$ for $n = k$. Legg til neste ledd, $2(k + 1)$:

  $$k(k + 1) + 2(k + 1) = (k + 1)(k + 2)$$

  Det er formelen med $n = k + 1$.

  Vanlig feil: å hoppe over starten. Påstanden $2 + 4 + \dots + 2n = n(n + 1) + 1$ har et induksjonstrinn som går opp, men for $n = 1$ gir den $2 = 3$. Den er usann for alle $n$.
- **Sum av kvadrattall**: $$1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$$

  Formelen gir summen av de $n$ første kvadrattallene uten at du må legge sammen ledd for ledd. Her er $n$ både antall ledd og grunntallet i det siste leddet. Formelen kan bevises ved induksjon: går du fra $n = k$ til $n = k + 1$, øker høyre side nøyaktig med neste ledd, $(k + 1)^2$.

  Det er også rimelig at svaret er et tredjegradspolynom. Du legger sammen $n$ ledd som er opptil $n^2$ store, og det største leddet i formelen er $\frac{2n^3}{6} = \frac{n^3}{3}$.

  Eksempel: $1^2 + 2^2 + \dots + 10^2 = \frac{10 \cdot 11 \cdot 21}{6} = 385$.

  Skal summen starte senere, trekker du fra det som mangler. Summen $4^2 + 5^2 + \dots + 10^2$ blir

  $$S_{10} - S_3 = 385 - 14 = 371$$

  Vanlig feil: å trekke fra $S_4$ i stedet for $S_3$. Da trekker du fra $4^2$, som skal være med i summen.
- **Sum av oddetall**: $$1 + 3 + 5 + \dots + (2n - 1) = n^2$$

  Summen av de $n$ første oddetallene er alltid et kvadrattall. Det $n$-te oddetallet er $2n - 1$, så $n$ er antall ledd i summen.

  Du kan se det med en figur. Start med ett kvadrat. Legg til en vinkel med 3 kvadrater, så får du et $2 \times 2$-kvadrat. Legg til 5, så får du $3 \times 3$. Hver vinkel rundt et $k \times k$-kvadrat har $2k + 1$ ruter, og $k^2 + 2k + 1 = (k + 1)^2$. Det er nettopp induksjonstrinnet i beviset.

  Eksempel: $1 + 3 + 5 + \dots + 19$. Siste ledd gir $2n - 1 = 19$, altså $n = 10$. Summen er $10^2 = 100$.

  Summen $21 + 23 + \dots + 39$ er oddetall nummer 11 til 20:

  $$20^2 - 10^2 = 400 - 100 = 300$$

  Vanlig feil: å kvadrere det siste leddet. $1 + 3 + \dots + 19$ er ikke $19^2$. Finn først antall ledd $n$ fra $2n - 1 = \text{siste ledd}$.

## Nøkkelpunkter
- Skriv tydelig hva du antar (induksjonsantakelsen) og hva du skal vise.

  Induksjonstrinnet er et lite «dersom–så»-bevis: dersom $P(k)$ er sann, så er $P(k + 1)$ sann. Skriver du begge ut før du regner, ser du hvor du starter og hvor du skal ende. Sensor ser også at du har forstått strukturen.

  Slik gjør du det:
  1. Skriv antakelsen: påstanden med $n$ byttet ut med $k$.
  2. Skriv målet: påstanden med $n$ byttet ut med $k + 1$ overalt.
  3. Regn fra venstre side av målet, og bruk antakelsen underveis.

  Eksempel: Påstanden er $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$.

  $$\text{Antakelse: } 1 + 2 + \dots + k = \frac{k(k + 1)}{2}$$

  $$\text{Skal vise: } 1 + 2 + \dots + (k + 1) = \frac{(k + 1)(k + 2)}{2}$$

  Vanlig feil: å bytte ut $n$ med $k + 1$ bare noen steder, for eksempel $\frac{k(k + 1)}{2} + 1$. En annen feil er å anta at påstanden gjelder for alle $n$. Da antar du det du skal bevise.
- I et sumbevis: skriv $S_{k+1} = S_k + a_{k+1}$ og bruk antakelsen på $S_k$.

  $S_k$ er summen av de $k$ første leddene, og $a_{k+1}$ er neste ledd. Summen av $k + 1$ ledd er summen av de $k$ første pluss ett ledd til. Antakelsen gir deg en formel for $S_k$, så du bytter ut hele den lange summen med formelen. Da står det bare ett uttrykk og ett ledd igjen, og det kan du forenkle.

  Slik gjør du det:
  1. Finn neste ledd $a_{k+1}$ ved å sette $n = k + 1$ i det generelle leddet.
  2. Skriv $S_{k+1} = S_k + a_{k+1}$ og sett inn formelen for $S_k$.
  3. Forenkle til du får formelen med $n = k + 1$.

  Eksempel: Vis at $2 + 6 + 18 + \dots + 2 \cdot 3^{n-1} = 3^n - 1$. Neste ledd er $a_{k+1} = 2 \cdot 3^k$, så

  $$S_{k+1} = 3^k - 1 + 2 \cdot 3^k = 3 \cdot 3^k - 1 = 3^{k+1} - 1$$

  Vanlig feil: å finne feil neste ledd. For oddetallene er leddet etter $2k - 1$ lik $2(k + 1) - 1 = 2k + 1$, ikke $2k$.
- Sammenlign med målet: regn gjerne ut $P(k + 1)$-uttrykket separat og vis at de er like.

  Det er ikke alltid lett å se hvordan $S_k + a_{k+1}$ skal faktoriseres for å bli lik målet. Da kan du regne ut begge sidene hver for seg, for eksempel gange ut til polynomer. Er de to resultatene like, er induksjonstrinnet ferdig.

  Tips: se etter en felles faktor tidlig. Ofte inneholder både $S_k$ og $a_{k+1}$ faktoren $(k + 1)$. Sett den utenfor før du ganger ut resten.

  Eksempel: Påstanden er $1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}$. Venstre side for $n = k + 1$ blir

  $$\frac{k(k + 1)(k + 2)}{3} + (k + 1)(k + 2) = \frac{k^3 + 6k^2 + 11k + 6}{3}$$

  Målet er $\frac{(k + 1)(k + 2)(k + 3)}{3}$. Ganger du ut telleren, får du også $k^3 + 6k^2 + 11k + 6$. Sidene er like.

  Vanlig feil: å gange ut bare den ene siden og så gi opp. Regn begge sidene til samme form før du sammenligner.
- Avslutt med en konklusjon: «Påstanden gjelder for alle $n \geq 1$.»

  Starten og induksjonstrinnet er hver for seg ikke nok. Det er induksjonsprinsippet som setter dem sammen til et bevis. Konklusjonen viser at du vet dette, og den forteller leseren nøyaktig hva som er bevist. På eksamen kan en manglende konklusjon koste poeng.

  Slik gjør du det: skriv at påstanden er sann for startverdien, og at den arves fra $k$ til $k + 1$. Skriv så at den derfor gjelder for alle $n$ fra startverdien og oppover.

  Eksempel: Påstanden $2^n > n^2$ er usann for $n = 2, 3, 4$, men sann for $n = 5$, fordi $32 > 25$. Starter du induksjonen i $n = 5$, blir konklusjonen: «Påstanden gjelder for alle $n \geq 5$.»

  Vanlig feil: å skrive «for alle $n \geq 1$» når starten var en annen verdi. Konklusjonen skal alltid starte der du startet induksjonen.

## Eksamensoppgaver
### eksamen-1: Summen av kvadrattall
- eksamen: R2 vår 2024
- dato: 2024-05-27
- del: 2
- oppgave: 4
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V24_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R2_2024_v%C3%A5r_L%C3%98SNING
- regel: sum-av-kvadrattall, induksjonsprinsippet

#### a)
La $S_n$ være summen av de $n$ første kvadrattallene $1^2, 2^2, 3^2, \dots$. Beskriv den rekursive sammenhengen mellom $S_n$ og $S_{n+1}$, og bestem en eksplisitt formel for $S_n$.

##### Hint
Bruk CAS eller regresjon på de første verdiene $1, 5, 14, 30, 55$ for å finne et tredjegradspolynom.

##### Løsning
$$S_{n+1} = S_n + (n + 1)^2, \quad S_1 = 1$$
$$S_n = \frac{n(n + 1)(2n + 1)}{6}$$

#### b)
Lag et program som regner ut $S_{40}$ ved hjelp av den rekursive sammenhengen.

##### Hint
Start med $S = 0$ og legg til $n^2$ i en løkke.

##### Løsning
```python
S = 0
for n in range(1, 41):
    S = S + n**2
print(S)
```
Programmet skriver ut $22\,140$. Det stemmer med formelen: $\frac{40 \cdot 41 \cdot 81}{6} = 22\,140$.

##### Svar
[S_40] tall: 22140

#### c)
Bruk induksjon til å bevise den eksplisitte formelen for $S_n$.

##### Hint
Anta formelen for $n = k$ og legg til $(k + 1)^2$.

##### Løsning
**Start:** $S_1 = 1$ og $\frac{1 \cdot 2 \cdot 3}{6} = 1$. Stemmer.

**Induksjonstrinn:** Anta $S_k = \frac{k(k + 1)(2k + 1)}{6}$. Da er
$$S_{k+1} = \frac{k(k + 1)(2k + 1)}{6} + (k + 1)^2 = \frac{(k + 1)\big(k(2k + 1) + 6(k + 1)\big)}{6} = \frac{(k + 1)\left(2k^2 + 7k + 6\right)}{6}$$
$$= \frac{(k + 1)(k + 2)(2k + 3)}{6}$$
som er formelen med $n = k + 1$. Formelen gjelder for alle $n \geq 1$.

## Øvingsoppgaver
### oving-1: Summen av oddetall
- nivå: middels
- regel: sum-av-oddetall, induksjonsprinsippet

#### a)
Bevis ved induksjon at $1 + 3 + 5 + \dots + (2n - 1) = n^2$.

##### Hint
Det neste oddetallet etter $2k - 1$ er $2k + 1$.

##### Løsning
**Start:** $n = 1$ gir $1 = 1^2$. Stemmer.

**Induksjonstrinn:** Anta at summen er $k^2$ for $n = k$. Da er
$$1 + 3 + \dots + (2k - 1) + (2k + 1) = k^2 + 2k + 1 = (k + 1)^2$$
Påstanden gjelder for alle $n \geq 1$.

### oving-2: Delelighet
- nivå: vanskelig
- regel: induksjonsprinsippet

#### a)
Bevis ved induksjon at $7^n - 1$ er delelig med 6 for alle $n \geq 1$.

##### Hint
Skriv $7^{k+1} - 1 = 7 \cdot 7^k - 1 = 7\left(7^k - 1\right) + 6$.

##### Løsning
**Start:** $7^1 - 1 = 6$, som er delelig med 6.

**Induksjonstrinn:** Anta at $7^k - 1 = 6m$ for et heltall $m$. Da er
$$7^{k+1} - 1 = 7\left(7^k - 1\right) + 6 = 7 \cdot 6m + 6 = 6(7m + 1)$$
som er delelig med 6. Påstanden gjelder for alle $n \geq 1$.

## Flervalg
### flervalg-1
- regel: induksjonsprinsippet

Hva må du vise i induksjonstrinnet?

- [x] At $P(k)$ medfører $P(k + 1)$ for en vilkårlig $k$.
  Riktig. Du antar $P(k)$ og viser at da gjelder også $P(k + 1)$. Sammen med starten gir det alle $n$.
- [ ] At $P(k + 1)$ er sann for $k = 1$.
  Det viser bare $P(2)$. Trinnet må gjelde for en vilkårlig $k$.
- [ ] At $P(n)$ er sann for alle $n$.
  Det er det du skal bevise. Antar du det, har du antatt konklusjonen.
- [ ] At $P(1)$ er sann.
  Det er starten, ikke induksjonstrinnet. Du trenger begge delene.

### flervalg-2
- regel: induksjonsprinsippet

En elev vil bevise at $2 + 4 + \dots + 2n = n(n + 1) + 1$. Induksjonstrinnet går opp. Hva er galt?

- [x] Starten feiler: $n = 1$ gir $2 = 3$.
  Riktig. Uten en sann start velter ingen brikker. Påstanden er faktisk usann for alle $n$.
- [ ] Induksjonstrinnet feiler.
  Trinnet går opp: $k(k + 1) + 1 + 2(k + 1) = (k + 1)(k + 2) + 1$. Feilen ligger i starten.
- [ ] Ingenting. Påstanden er sann.
  Sjekk $n = 1$: venstre side er 2, høyre side er 3. Påstanden er usann.
- [ ] Påstanden gjelder fra $n = 2$.
  $n = 2$ gir $6 = 7$, som også er usant. Påstanden stemmer ikke for noen $n$.

### flervalg-3
- regel: sum-av-oddetall, induksjonsprinsippet

I induksjonsbeviset for $1 + 3 + \dots + (2n - 1) = n^2$ går du fra $n = k$ til $n = k + 1$. Hvilket ledd legger du til?

- [x] $2k + 1$
  Riktig. Neste oddetall er $2(k + 1) - 1 = 2k + 1$.
- [ ] $2k$
  $2k$ er et partall. Bytt $n$ med $k + 1$ i $2n - 1$: $2(k + 1) - 1 = 2k + 1$.
- [ ] $2k - 1$
  Det er det siste leddet i summen for $n = k$. Du skal legge til leddet etter det.
- [ ] $(k + 1)^2$
  Det er summen for $n = k + 1$, ikke leddet du legger til.

### flervalg-4
- regel: sum-av-oddetall

Hva er $1 + 3 + 5 + \dots + 29$?

- [x] $225$
  Riktig. $2n - 1 = 29$ gir $n = 15$ ledd, så summen er $15^2 = 225$.
- [ ] $841$
  Du har kvadrert det siste leddet. Finn først antall ledd fra $2n - 1 = 29$.
- [ ] $196$
  Du har brukt $n = 14$. $2n - 1 = 29$ gir $2n = 30$, så $n = 15$.
- [ ] $900$
  Du har brukt $n = 30$. Det er bare 15 oddetall fra 1 til 29.

### flervalg-5
- regel: sum-av-kvadrattall

Hva er $1^2 + 2^2 + \dots + 6^2$?

- [x] $91$
  Riktig. $\frac{6 \cdot 7 \cdot 13}{6} = 91$.
- [ ] $546$
  Du har glemt å dele på 6.
- [ ] $21$
  Det er $1 + 2 + \dots + 6$. Du har glemt å kvadrere leddene.
- [ ] $36$
  Det er bare det siste leddet, $6^2$.

### flervalg-6
- regel: sum-av-kvadrattall

Hva er $5^2 + 6^2 + \dots + 10^2$? Du får vite at $1^2 + \dots + 10^2 = 385$.

- [x] $355$
  Riktig. Trekk fra leddene som mangler: $S_{10} - S_4 = 385 - 30 = 355$.
- [ ] $330$
  Du har trukket fra $S_5 = 55$. Da har du også trukket fra $5^2$, som skal være med.
- [ ] $385$
  Det er hele summen fra $1^2$. Leddene $1^2$ til $4^2$ skal ikke være med.
- [ ] $360$
  Du har bare trukket fra $5^2$. Det er $1^2 + 2^2 + 3^2 + 4^2 = 30$ som skal trekkes fra.

### flervalg-7
- regel: sum-av-kvadrattall, induksjonsprinsippet

I induksjonsbeviset for summen av kvadrattall er $S_k$ summen for $n = k$. Hva er $S_{k+1}$?

- [x] $S_k + (k + 1)^2$
  Riktig. Summen av ett ledd til er den gamle summen pluss det nye leddet $(k + 1)^2$.
- [ ] $S_k + k^2$
  $k^2$ er allerede med i $S_k$. Det nye leddet er $(k + 1)^2$.
- [ ] $S_k + (k + 1)$
  Leddene er kvadrattall. Det nye leddet er $(k + 1)^2$, ikke $k + 1$.
- [ ] $(k + 1)^2$
  Det er bare det nye leddet. Du må legge det til den gamle summen $S_k$.

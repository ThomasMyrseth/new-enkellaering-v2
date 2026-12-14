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

#### a)
Bevis ved induksjon at $7^n - 1$ er delelig med 6 for alle $n \geq 1$.

##### Hint
Skriv $7^{k+1} - 1 = 7 \cdot 7^k - 1 = 7\left(7^k - 1\right) + 6$.

##### Løsning
**Start:** $7^1 - 1 = 6$, som er delelig med 6.

**Induksjonstrinn:** Anta at $7^k - 1 = 6m$ for et heltall $m$. Da er
$$7^{k+1} - 1 = 7\left(7^k - 1\right) + 6 = 7 \cdot 6m + 6 = 6(7m + 1)$$
som er delelig med 6. Påstanden gjelder for alle $n \geq 1$.

---
tittel: Induksjonsbevis
rekkefølge: 1
---
Induksjon viser at en påstand $P(n)$ gjelder for alle naturlige tall. Vi viser at den gjelder for den første $n$, og at den alltid «arves» fra $n = k$ til $n = k + 1$.

## Regler
- **Induksjonsprinsippet**: $$P(1) \text{ sann} \;\text{ og }\; \big(P(k) \Rightarrow P(k + 1)\big) \;\Rightarrow\; P(n) \text{ sann for alle } n \geq 1$$
- **Sum av kvadrattall**: $$1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$$
- **Sum av oddetall**: $$1 + 3 + 5 + \dots + (2n - 1) = n^2$$

## Nøkkelpunkter
- Skriv tydelig hva du antar (induksjonsantakelsen) og hva du skal vise.
- I et sumbevis: skriv $S_{k+1} = S_k + a_{k+1}$ og bruk antakelsen på $S_k$.
- Sammenlign med målet: regn gjerne ut $P(k + 1)$-uttrykket separat og vis at de er like.
- Avslutt med en konklusjon: «Påstanden gjelder for alle $n \geq 1$.»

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

---
tittel: Sammenligne funksjoner
rekkefølge: 4
---
De fire funksjonstypene i 10. trinn har hver sin form på grafen og hver sin måte å vokse på. Når du kjenner kjennetegnene, kan du koble uttrykk, tabell og graf.

## Regler
- **Lineær funksjon** (fast endring per enhet): $$f(x) = ax + b$$
- **Eksponentialfunksjon** (fast prosentvis endring, $c > 0$ og $a > 0$): $$f(x) = c \cdot a^x$$
- **Andregradsfunksjon**: $$f(x) = ax^2 + bx + c$$
- **Brøkfunksjon**: $$f(x) = \frac{k}{x}$$

## Nøkkelpunkter
- Kjennetegn på grafen: rett linje (lineær), parabel (andregrads), kurve som hele tiden ligger over $x$-aksen og går gjennom $(0, c)$ (eksponentiell), to grener som nærmer seg aksene (brøk).
- I en tabell med $x = 0, 1, 2, 3$: lik differanse betyr lineær funksjon, lik faktor betyr eksponentialfunksjon.
- På lang sikt vokser en eksponentialfunksjon med $a > 1$ forbi både lineære funksjoner og andregradsfunksjoner.
- Tegn flere funksjoner i samme koordinatsystem i GeoGebra for å sammenligne dem.

## Eksamensoppgaver
### eksamen-3: Koble funksjonsuttrykk og graf
- eksamen: 10. trinn vår 2022
- dato: 2022-05-24
- del: 1
- oppgave: 8
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v22_del1.pdf
- side: 8
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_utrinn_V%C3%A5r_22

#### a)
Her er fire funksjonsuttrykk:
$$f(x) = -3x + 2 \qquad g(x) = 0{,}5^x \qquad h(x) = \frac{24}{x} \qquad i(x) = x^2 - 4x + 3$$
Her er beskrivelser av fire grafer:

- Graf A er en parabel som skjærer $x$-aksen i $x = 1$ og $x = 3$.
- Graf B har to grener, én i første kvadrant og én i tredje kvadrant.
- Graf C er en rett linje som synker og skjærer $y$-aksen i 2.
- Graf D ligger over $x$-aksen, synker hele tiden og går gjennom $(0, 1)$.

Skriv riktig funksjonsuttrykk til hver graf, og begrunn valget.

##### Hint
Bestem først hvilken type funksjon hvert uttrykk er. Sjekk så nullpunkter, startverdi og om grafen stiger eller synker.

##### Løsning
- Graf A er $i(x)$: andregradsfunksjon, og $x^2 - 4x + 3 = (x - 1)(x - 3)$ har nullpunktene 1 og 3.
- Graf B er $h(x)$: brøkfunksjon med $k = 24 > 0$, så grenene ligger i første og tredje kvadrant.
- Graf C er $f(x)$: lineær med negativt stigningstall og konstantledd 2.
- Graf D er $g(x)$: eksponentialfunksjon med $g(0) = 1$, og vekstfaktoren $0{,}5 < 1$ gjør at den synker.

## Øvingsoppgaver
### oving-7: Lineær eller eksponentiell?
- nivå: middels

#### a)
Avgjør om hver tabell passer med en lineær funksjon eller en eksponentialfunksjon, og lag funksjonsuttrykket.

| $x$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| A | 5 | 8 | 11 | 14 |
| B | 5 | 10 | 20 | 40 |
| C | 64 | 48 | 36 | 27 |

##### Hint
Regn ut differansen og forholdet mellom tall som står ved siden av hverandre.

##### Løsning
- A: differansen er alltid 3, så den er lineær: $A(x) = 3x + 5$.
- B: hvert tall er det forrige ganget med 2, så den er eksponentiell: $B(x) = 5 \cdot 2^x$.
- C: hvert tall er det forrige ganget med $\frac{48}{64} = 0{,}75$, så den er eksponentiell: $C(x) = 64 \cdot 0{,}75^x$.

### oving-8: Når går eksponentiell vekst forbi?
- nivå: vanskelig

#### a)
Gitt $f(x) = 50x + 100$ og $g(x) = 10 \cdot 1{,}5^x$. For hvilket minste hele tall $x$ er $g(x) > f(x)$? Bruk tabell, regneark eller GeoGebra.

##### Hint
Lag en tabell med $x = 9, 10, 11$ og sammenlign. $1{,}5^{10} \approx 57{,}67$.

##### Løsning
| $x$ | $f(x)$ | $g(x)$ |
|---|---|---|
| 9 | 550 | 384,4 |
| 10 | 600 | 576,7 |
| 11 | 650 | 865,0 |

$g(x)$ går forbi $f(x)$ mellom $x = 10$ og $x = 11$. Det minste hele tallet er $x = 11$. Selv om $g$ starter mye lavere, vinner den eksponentielle veksten til slutt.

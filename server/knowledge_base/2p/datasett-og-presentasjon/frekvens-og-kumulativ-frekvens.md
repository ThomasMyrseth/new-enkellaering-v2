---
tittel: Frekvens og kumulativ frekvens
rekkefølge: 1
---
Frekvensen er hvor mange ganger en verdi forekommer. Den relative frekvensen gjør tallet om til en andel, og den kumulative frekvensen summerer opp til og med en verdi. Et kumulativt diagram gjør det lett å lese av medianen.

## Regler
- **Relativ frekvens** ($f$ = frekvens, $n$ = antall observasjoner): $$\text{relativ frekvens} = \frac{f}{n}$$
- **Kumulativ frekvens** for verdien $a$: $$\text{antall observasjoner} \leq a$$
- **Kumulativ relativ frekvens** (i prosent): $$\frac{\text{kumulativ frekvens}}{n} \cdot 100\,\%$$
- **Median fra et kumulativt diagram**: $x$-verdien der kurven når $$50\,\%$$

## Nøkkelpunkter
- Summen av alle relative frekvenser er 1, altså 100 %.
- Et punkt $(40, 65)$ på et kumulativt diagram betyr at 65 % har en verdi under 40.
- Når du leser av medianen i et klassedelt materiale, antar du at verdiene er jevnt fordelt i hver klasse, slik at linjestykkene i diagrammet er rette.
- Kumulativ frekvens kan aldri synke når verdien øker.

## Eksamensoppgaver
### eksamen-1: Les av et kumulativt diagram
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 13
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Tabellen viser alderen til de 400 beboerne i et borettslag.

| Alder (år) | Antall |
|---|---|
| $[0, 20)$ | 80 |
| $[20, 30)$ | 100 |
| $[30, 40)$ | 80 |
| $[40, 60)$ | 80 |
| $[60, 90)$ | 60 |

Kristian lager et diagram over den kumulative relative frekvensen i prosent. Punktene er forbundet med rette linjer. Ett av punktene er $A(40, 65)$. Hva forteller koordinatene til $A$?

##### Hint
Regn ut den kumulative frekvensen til og med klassen $[30, 40)$, og gjør den om til prosent.

##### Løsning
$80 + 100 + 80 = 260$ beboere er under 40 år, og $\frac{260}{400} = 0{,}65$. Punktet $A(40, 65)$ forteller at 65 % av beboerne er yngre enn 40 år.

#### b)
Kristian kan bruke diagrammet til å finne et anslag for medianalderen. Hvilken verdi er det, og hvilken antakelse må han gjøre?

##### Hint
Den kumulative prosenten er 45 ved 30 år og 65 ved 40 år. Hvor når kurven 50?

##### Løsning
Kurven går rett fra $(30, 45)$ til $(40, 65)$. Den stiger 20 prosentpoeng på 10 år, altså 2 prosentpoeng per år. Fra 45 til 50 trengs 2,5 år:
$$30 + 2{,}5 = 32{,}5$$
Medianalderen er omtrent 32,5 år. Antakelsen er at alderen er jevnt fordelt innenfor klassen $[30, 40)$.

## Øvingsoppgaver
### oving-1: Søsken i klassen
- nivå: lett

#### a)
I en klasse på 25 elever har 5 elever ingen søsken, 10 har ett søsken, 7 har to og 3 har tre søsken. Finn den relative og den kumulative frekvensen for to søsken.

##### Hint
Relativ frekvens: del på 25. Kumulativ frekvens: legg sammen alle med to søsken eller færre.

##### Løsning
Relativ frekvens: $\frac{7}{25} = 0{,}28$, altså 28 %.

Kumulativ frekvens: $5 + 10 + 7 = 22$. Det betyr at 22 elever har to søsken eller færre.

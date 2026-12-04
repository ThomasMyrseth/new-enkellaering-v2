---
tittel: Spredningsmål
rekkefølge: 2
---
To datamaterialer kan ha samme gjennomsnitt og likevel være svært ulike. Spredningsmålene viser hvor mye verdiene varierer: variasjonsbredde, kvartilbredde og standardavvik.

## Regler
- **Variasjonsbredde**: $$\text{største verdi} - \text{minste verdi}$$
- **Kvartilbredde** ($Q_1$ er medianen av nedre halvdel, $Q_3$ av øvre halvdel): $$Q_3 - Q_1$$
- **Standardavvik** (hele populasjonen, $n$ observasjoner): $$s = \sqrt{\frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \cdots + (x_n - \bar{x})^2}{n}}$$
- **Kumulativ frekvens** for verdien $a$: antall observasjoner som er mindre enn eller lik $a$.

## Nøkkelpunkter
- Standardavviket er omtrent hvor langt en typisk verdi ligger fra gjennomsnittet. Stort standardavvik betyr stor spredning.
- Variasjonsbredden bruker bare to verdier og påvirkes mye av ekstreme verdier. Kvartilbredden gjør det ikke.
- Standardavviket regnes med digitale verktøy på del 2. I GeoGebra gir `SD` populasjonsstandardavviket og `stdev` utvalgsstandardavviket. Begge godtas når du skriver hva du har brukt.
- Sammenlign to grupper med både sentralmål og spredningsmål, og skriv hva tallene betyr i praksis.
- Lavere standardavvik betyr ikke automatisk høyere kumulativ frekvens. Finn et moteksempel hvis du skal avvise en slik påstand.

## Eksamensoppgaver
### eksamen-3: Fraværsdager i to bedrifter
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 2
- poeng: 7
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Her er antall fraværsdager for de 15 ansatte i bedrift A i fjor:
$$1 \quad 0 \quad 3 \quad 0 \quad 6 \quad 2 \quad 1 \quad 14 \quad 10 \quad 0 \quad 1 \quad 2 \quad 0 \quad 1 \quad 4$$
Bestem gjennomsnittet, medianen og standardavviket.

##### Hint
Bruk regneark, CAS eller et program. Medianen er verdi nummer 8 når tallene er sortert.

##### Løsning
Sortert: $0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 4, 6, 10, 14$.
$$\bar{x} = \frac{45}{15} = 3 \qquad \text{median} = 1 \qquad s \approx 3{,}95$$
(Med utvalgsstandardavvik blir $s \approx 4{,}09$.)

#### b)
Bestem den kumulative frekvensen for 4 fraværsdager. Gi en praktisk tolkning.

##### Hint
Tell hvor mange som hadde 4 dager eller færre.

##### Løsning
Den kumulative frekvensen er 12. Det betyr at 12 av de 15 ansatte hadde 4 eller færre fraværsdager.

#### c)
Bedrift B har også 15 ansatte. Gjennomsnittet er det samme som i A, medianen er høyere og standardavviket er lavere. Hva forteller dette om fraværet i B sammenlignet med A?

##### Hint
Tolk hvert mål for seg.

##### Løsning
De ansatte i B har like mange fraværsdager i snitt. Den høyere medianen viser at en typisk ansatt i B har mer fravær enn en typisk ansatt i A. Det lavere standardavviket viser at fraværet i B er jevnere fordelt. I A skyldes mye av fraværet noen få ansatte med svært mange fraværsdager.

#### d)
Kari påstår at den kumulative frekvensen for 4 fraværsdager må være høyere i B enn i A. Er påstanden riktig?

##### Hint
Prøv å finne et datasett for B som passer med opplysningene, men der den kumulative frekvensen for 4 ikke er høyere enn 12.

##### Løsning
Påstanden er ikke riktig. Et moteksempel er at elleve ansatte i B har 2 fraværsdager, tre har 5 og én har 8. Da er summen 45, så gjennomsnittet er 3. Medianen er 2, som er høyere enn 1, og standardavviket er omtrent 1,79, som er lavere enn 3,95. Den kumulative frekvensen for 4 dager er bare 11.

## Øvingsoppgaver
### oving-2: Standardavvik for hånd
- nivå: middels

#### a)
Regn ut standardavviket for tallene $4, 6, 6, 8, 11$.

##### Hint
Finn gjennomsnittet, så kvadratet av avviket for hvert tall.

##### Løsning
$\bar{x} = \frac{35}{5} = 7$. Avvikene er $-3, -1, -1, 1, 4$, og kvadratene er $9, 1, 1, 1, 16$.
$$s = \sqrt{\frac{9 + 1 + 1 + 1 + 16}{5}} = \sqrt{5{,}6} \approx 2{,}37$$

### oving-3: Kvartilbredde
- nivå: middels

#### a)
Finn kvartilbredden for $3, 5, 6, 8, 9, 11, 14, 15$.

##### Hint
Del tallene i en nedre og en øvre halvdel med fire tall i hver. Finn medianen i hver halvdel.

##### Løsning
$$Q_1 = \frac{5 + 6}{2} = 5{,}5 \qquad Q_3 = \frac{11 + 14}{2} = 12{,}5$$
$$Q_3 - Q_1 = 12{,}5 - 5{,}5 = 7$$

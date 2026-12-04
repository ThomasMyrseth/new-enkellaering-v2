---
tittel: Funksjoner med digitale verktøy
rekkefølge: 3
---
På del 2 bruker du graftegner eller CAS til å finne egenskaper ved funksjoner. Det viktigste er å velge riktig kommando, lese av svaret og tolke det i situasjonen.

## Regler
- **Gjennomsnittlig vekstfart** fra $x_1$ til $x_2$ (stigningstallet til linja gjennom punktene): $$\frac{f(x_2) - f(x_1)}{x_2 - x_1}$$
- **Toppunkt og bunnpunkt** (GeoGebra): $$\text{Ekstremalpunkt}(f, \text{start}, \text{slutt})$$
- **Når er $f(x)$ lik en verdi $c$** (GeoGebra): $$\text{Skjæring}(f, y = c)$$
- **Nullpunkter** (GeoGebra): $$\text{Nullpunkt}(f, \text{start}, \text{slutt})$$

## Nøkkelpunkter
- Tegn grafen bare i definisjonsområdet, med navn og enheter på aksene.
- Høyeste og laveste verdi: sjekk både toppunkter, bunnpunkter og endepunktene i definisjonsområdet. Endepunktene kan gi den største eller minste verdien.
- «Hvor lenge var temperaturen under 3 °C?» Finn skjæringspunktene med linja $y = 3$, og legg sammen lengdene av intervallene der grafen ligger under linja.
- Gjennomsnittlig vekstfart har enhet, for eksempel grader per time eller kroner per enhet. Tolk fortegnet: negativt betyr nedgang.
- Ta med et skjermbilde av grafen og kommandoene du brukte.

## Eksamensoppgaver
### eksamen-3: Utslipp fra en bil
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING

#### a)
Når en bil kjører med farten $x$ km/h, slipper den ut $C(x)$ gram CO₂ per kilometer, der
$$C(x) = \frac{4800}{x} + 0{,}006x^2 + 60, \quad 30 < x < 110$$
Hvor mange gram CO₂ slipper bilen ut per kilometer når farten er 60 km/h?

##### Hint
Regn ut $C(60)$.

##### Løsning
$$C(60) = \frac{4800}{60} + 0{,}006 \cdot 60^2 + 60 = 80 + 21{,}6 + 60 = 161{,}6$$
Bilen slipper ut 161,6 gram CO₂ per kilometer.

#### b)
Hvilken fart gir minst utslipp per kilometer? Hvor stort er utslippet da?

##### Hint
Tegn grafen for $30 < x < 110$ og bruk kommandoen Ekstremalpunkt.

##### Løsning
Bunnpunktet er omtrent $(73{,}7; 157{,}7)$. En fart på omtrent 74 km/h gir minst utslipp, omtrent 158 gram CO₂ per kilometer.

#### c)
Bilen kjører med 80 km/h i 15 minutter. Hvor mange gram CO₂ slipper den ut?

##### Hint
Finn hvor langt bilen kjører, og gang med $C(80)$.

##### Løsning
På 15 minutter kjører bilen $80 \cdot 0{,}25 = 20$ km.
$$C(80) = \frac{4800}{80} + 0{,}006 \cdot 80^2 + 60 = 60 + 38{,}4 + 60 = 158{,}4$$
$$20 \cdot 158{,}4 = 3168$$
Bilen slipper ut omtrent 3168 gram, altså omtrent 3,2 kg CO₂.

### eksamen-4: Temperaturen gjennom et døgn
- eksamen: 1P høst 2026
- dato: 2026-11-27
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/MAT1019%20Matematikk%201P%20H26%20pdfx.pdf
- side: 22
- løsningsforslag: https://matematikk.net/side/1P_2026_h%C3%B8st_LK20_L%C3%98SNING

#### a)
Funksjonen $T$ gitt ved
$$T(x) = -0{,}003x^3 + 0{,}12x^2 - 1{,}3x + 6, \quad 0 \leq x \leq 24$$
er en modell for utetemperaturen i grader celsius et sted $x$ timer etter midnatt et vinterdøgn.

Hvor mange timer var temperaturen lavere enn 3 °C dette døgnet, ifølge modellen?

##### Hint
Tegn grafen og linja $y = 3$. Finn skjæringspunktene med kommandoen Skjæring.

##### Løsning
Grafen skjærer linja $y = 3$ når $x \approx 3{,}15$, $x \approx 13{,}70$ og $x \approx 23{,}14$. Grafen ligger under linja mellom de to første og fra den tredje til $x = 24$.
$$(13{,}70 - 3{,}15) + (24 - 23{,}14) = 10{,}55 + 0{,}86 = 11{,}41$$
Temperaturen var lavere enn 3 °C i omtrent 11,4 timer.

#### b)
Når var temperaturen på sitt høyeste, og når var den på sitt laveste?

##### Hint
Finn toppunkt og bunnpunkt med Ekstremalpunkt, og sammenlign med verdiene i endepunktene $x = 0$ og $x = 24$.

##### Løsning
Bunnpunktet er omtrent $(7{,}56; 1{,}73)$, og toppunktet er omtrent $(19{,}1; 4{,}04)$. I endepunktene er $T(0) = 6$ og $T(24) \approx 2{,}45$.

Temperaturen var høyest ved midnatt i starten av døgnet, 6 °C. Den var lavest omtrent klokka 07.30, omtrent 1,7 °C.

#### c)
Bestem stigningstallet til linja gjennom punktene $(1, T(1))$ og $(6, T(6))$. Gi en praktisk tolkning av svaret.

##### Hint
Regn ut $T(1)$ og $T(6)$ med CAS, og bruk formelen for gjennomsnittlig vekstfart.

##### Løsning
$$T(1) = 4{,}817 \qquad T(6) = 1{,}872$$
$$\frac{T(6) - T(1)}{6 - 1} = \frac{1{,}872 - 4{,}817}{5} = -0{,}589$$
Fra klokka 01 til klokka 06 sank temperaturen i gjennomsnitt med omtrent 0,6 grader per time.

## Øvingsoppgaver
### oving-3: Størst mulig overskudd
- nivå: vanskelig

#### a)
En bedrift har overskuddet $O(x) = -0{,}5x^2 + 40x - 350$ tusen kroner når den produserer $x$ enheter. Bruk et digitalt verktøy til å finne hvor mange enheter som gir størst overskudd, og hvor stort overskuddet er da.

##### Hint
Tegn grafen og bruk Ekstremalpunkt.

##### Løsning
Toppunktet er $(40, 450)$. Produksjon av 40 enheter gir størst overskudd, 450 000 kroner.

#### b)
For hvilke produksjonsmengder går bedriften med overskudd?

##### Hint
Finn nullpunktene til $O$. Overskudd betyr $O(x) > 0$.

##### Løsning
Nullpunktene er $x = 10$ og $x = 70$. Grafen ligger over $x$-aksen mellom dem, så bedriften går med overskudd når den produserer mellom 10 og 70 enheter.

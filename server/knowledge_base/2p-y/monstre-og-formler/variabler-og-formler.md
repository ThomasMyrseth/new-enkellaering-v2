---
tittel: Variabler og formler
rekkefølge: 2
---
I praktiske situasjoner er det ofte én størrelse som varierer, for eksempel tid, antall eller avstand, og en annen som avhenger av den. Når du har funnet variablene, kan du lage en formel, bruke den og vurdere hvor langt den gjelder.

## Regler
- **Fast del pluss lik økning** (startverdi $b$, økning $a$ per enhet): $$y = a \cdot x + b$$
- **Økning per enhet** fra to verdier: $$a = \frac{y_2 - y_1}{x_2 - x_1}$$
- **Løse for $x$**: $$a \cdot x + b = c \quad\Rightarrow\quad x = \frac{c - b}{a}$$

## Nøkkelpunkter
- Skriv hva hver variabel står for, med enhet: «$x$ er antall dager», «$L(x)$ er lengden i meter».
- Kontroller formelen mot opplysningene i teksten, for eksempel startverdien og målet.
- Tenk over definisjonsmengden. Et antall personer kan ikke være negativt eller et desimaltall.
- Generalisering betyr å gå fra noen eksempler til en formel som gjelder for alle $n$. Begrunn den med hvordan situasjonen er bygd opp.

## Eksamensoppgaver
### eksamen-3: Maling av et gjerde
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 5
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 25
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
En dugnadsgjeng maler et langt gjerde. I dag er 12 m malt. De vil male like mange meter hver dag, og målet er at 60 m skal være malt etter 16 dager. Sett opp en modell for hvor mange meter som er malt etter $x$ dager.

##### Hint
Hvor mange meter skal males på 16 dager? Del på antall dager.

##### Løsning
De skal male $60 - 12 = 48$ m på 16 dager, altså $\frac{48}{16} = 3$ m per dag.
$$L(x) = 3x + 12, \quad 0 \leq x \leq 16$$

#### b)
Hvor mange dager tar det før 33 m er malt ifølge modellen?

##### Hint
Løs $L(x) = 33$.

##### Løsning
$$3x + 12 = 33 \quad\Rightarrow\quad 3x = 21 \quad\Rightarrow\quad x = 7$$
Det tar 7 dager.

## Øvingsoppgaver
### oving-2: Taxiprisen
- nivå: middels

#### a)
En taxi har startpris 60 kroner og tar 18 kroner per kilometer. Lag en formel for prisen $P(x)$ for en tur på $x$ km. Hva koster 25 km, og hvor langt kan du kjøre for 600 kroner?

##### Hint
Startprisen er den faste delen. Prisen per kilometer er økningen.

##### Løsning
$$P(x) = 18x + 60$$
$$P(25) = 18 \cdot 25 + 60 = 510$$
$$18x + 60 = 600 \quad\Rightarrow\quad x = 30$$
25 km koster 510 kroner, og for 600 kroner kan du kjøre 30 km.

### oving-3: Håndhilsninger
- nivå: vanskelig

#### a)
På et møte hilser alle på alle én gang. Med 2 personer blir det 1 håndhilsning, med 3 blir det 3 og med 4 blir det 6. Lag en formel for antall håndhilsninger med $n$ personer, og bruk den for 10 personer.

##### Hint
Hver person hilser på $n - 1$ andre. Hvor mange ganger blir hver håndhilsning da telt?

##### Løsning
Hver av de $n$ personene hilser på $n - 1$ andre, men da er hver håndhilsning telt to ganger:
$$H(n) = \frac{n(n - 1)}{2}$$
Kontroll: $H(4) = \frac{4 \cdot 3}{2} = 6$. Med 10 personer:
$$H(10) = \frac{10 \cdot 9}{2} = 45$$

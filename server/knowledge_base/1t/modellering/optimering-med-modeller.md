---
tittel: Optimering med modeller
rekkefølge: 2
---
Mange praktiske spørsmål handler om størst eller minst mulig: areal, overflate, utslipp. Da setter vi opp en funksjon av én variabel og finner topp- eller bunnpunktet, grafisk eller med derivasjon.

## Regler
- **Fra to variabler til én**: $$\text{bruk betingelsen (for eksempel fast gjerdelengde eller volum) til å uttrykke den ene variabelen ved den andre}$$
- **Ekstremalpunkt med derivasjon**: $$f'(x) = 0 \text{ og fortegnsskifte}$$
- **Volum og overflate av en sylinder uten lokk**: $$V = \pi r^2 h, \qquad O = \pi r^2 + 2\pi r h$$

## Nøkkelpunkter
- Lag gjerne en tabell først. Den gir en følelse for hvor optimum ligger, og eksamen ber ofte om den.
- Skriv opp gyldighetsområdet: lengder må være positive, og gjerdet kan ikke bli lengre enn det du har.
- På del 2 kan du finne ekstremalpunktet med graftegner eller CAS. Vis kommandoen og skriv svaret med enhet.
- Sjekk at svaret er rimelig: et rektangel med størst areal langs en vegg har lengden dobbelt så stor som bredden.

## Eksamensoppgaver
### eksamen-2: Inngjerding langs en mur
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 2
- oppgave: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En bonde har 120 m gjerde og vil gjerde inn et rektangulært område langs en lang mur. Det skal ikke være gjerde langs muren. Lengden $L$ går langs muren, og bredden $b$ står vinkelrett på den. Hvor stort blir arealet dersom lengden er 80 m?

##### Hint
Gjerdet går langs én lengde og to bredder: $L + 2b = 120$.

##### Løsning
$80 + 2b = 120$ gir $b = 20$. Arealet er $80 \cdot 20 = 1600$ m².

#### b)
Ida påstår at arealet blir størst når lengden er dobbelt så stor som bredden. Lag en oversikt over arealet for ulike bredder, og bruk den til å argumentere for at påstanden kan stemme.

##### Hint
Velg for eksempel $b = 10, 20, 25, 30, 35, 40, 50$ og regn ut $L = 120 - 2b$ og arealet.

##### Løsning
| $b$ (m) | 10 | 20 | 25 | 30 | 35 | 40 | 50 |
|---|---|---|---|---|---|---|---|
| $L$ (m) | 100 | 80 | 70 | 60 | 50 | 40 | 20 |
| Areal (m²) | 1000 | 1600 | 1750 | 1800 | 1750 | 1600 | 1000 |

Det største arealet i tabellen er 1800 m², for $b = 30$ og $L = 60$. Da er lengden dobbelt så stor som bredden.

#### c)
Sett opp et funksjonsuttrykk for arealet $A(b)$, og vis at Ida har rett.

##### Hint
Sett $L = 120 - 2b$ inn i $A = L \cdot b$. Finn toppunktet.

##### Løsning
$$A(b) = b(120 - 2b) = 120b - 2b^2, \qquad 0 < b < 60$$
$$A'(b) = 120 - 4b = 0 \quad\Rightarrow\quad b = 30$$
$A'$ skifter fra positiv til negativ, så $b = 30$ gir toppunkt. Da er $L = 60 = 2b$, og arealet er 1800 m². Ida har rett.

### eksamen-3: Boks med minst mulig overflate
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 5
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En designer lager sylinderformede bokser uten lokk. Hver boks skal romme 750 cm³. Overflaten er $O = \pi r^2 + 2\pi r h$. Lag en tabell som viser høyde og overflate for radiene 2, 4, 6 og 8 cm.

##### Hint
Finn høyden fra $V = \pi r^2 h = 750$, altså $h = \frac{750}{\pi r^2}$.

##### Løsning
| $r$ (cm) | 2 | 4 | 6 | 8 |
|---|---|---|---|---|
| $h$ (cm) | 59,7 | 14,9 | 6,6 | 3,7 |
| $O$ (cm²) | 762,6 | 425,3 | 363,1 | 388,6 |

#### b)
Sett opp et funksjonsuttrykk $O(r)$ for overflaten, og tegn grafen.

##### Hint
Sett inn $h = \frac{750}{\pi r^2}$ i formelen for $O$, og forkort.

##### Løsning
$$O(r) = \pi r^2 + 2\pi r \cdot \frac{750}{\pi r^2} = \pi r^2 + \frac{1500}{r}, \qquad r > 0$$
Grafen synker bratt for små $r$, har et bunnpunkt og stiger så igjen.

#### c)
Hvor stor må radien være for at overflaten skal bli minst mulig, og hvor stor er overflaten da?

##### Hint
Finn bunnpunktet med graftegner, eller løs $O'(r) = 0$ med CAS.

##### Løsning
$$O'(r) = 2\pi r - \frac{1500}{r^2} = 0 \quad\Rightarrow\quad r^3 = \frac{750}{\pi} \quad\Rightarrow\quad r \approx 6{,}20$$
$$O(6{,}20) \approx 362{,}7$$
Radien bør være omtrent 6,2 cm. Da er overflaten omtrent 363 cm², og høyden er også omtrent 6,2 cm.

### eksamen-4: Utslipp og fart
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En varebil som kjører med farten $x$ km/h, slipper ut $U(x)$ gram CO₂ per kilometer, der
$$U(x) = \frac{4800}{x} + 0{,}006x^2 + 60, \qquad 30 < x < 120$$
Hvor mye CO₂ slipper bilen ut per kilometer ved 60 km/h?

##### Hint
Regn ut $U(60)$.

##### Løsning
$$U(60) = 80 + 21{,}6 + 60 = 161{,}6$$
Bilen slipper ut omtrent 162 gram CO₂ per kilometer.

#### b)
Hvilken fart gir minst utslipp per kilometer, og hvor stort er utslippet da?

##### Hint
Finn bunnpunktet på grafen til $U$, eller løs $U'(x) = 0$.

##### Løsning
$$U'(x) = -\frac{4800}{x^2} + 0{,}012x = 0 \quad\Rightarrow\quad x^3 = 400\,000 \quad\Rightarrow\quad x \approx 73{,}7$$
$$U(73{,}7) \approx 157{,}7$$
Farten omtrent 74 km/h gir minst utslipp, omtrent 158 gram per kilometer.

#### c)
Bilen kjører i 80 km/h i 30 minutter. Hvor mye CO₂ slipper den ut?

##### Hint
Finn først hvor langt bilen kjører. Utslippet er avstand ganger $U(80)$.

##### Løsning
Bilen kjører 40 km. $U(80) = 60 + 38{,}4 + 60 = 158{,}4$ gram per km.
$$40 \cdot 158{,}4 = 6336$$
Bilen slipper ut omtrent 6,3 kg CO₂.

## Øvingsoppgaver
### oving-3: Eske uten lokk
- nivå: middels

#### a)
Fra en kvadratisk papp med side 30 cm klipper vi bort et kvadrat med side $x$ i hvert hjørne og bretter opp kantene til en eske uten lokk. Finn $x$ slik at volumet blir størst mulig.

##### Hint
Bunnen blir et kvadrat med side $30 - 2x$, og høyden er $x$.

##### Løsning
$$V(x) = x(30 - 2x)^2, \qquad 0 < x < 15$$
$$V'(x) = (30 - 2x)^2 - 4x(30 - 2x) = (30 - 2x)(30 - 6x) = 0 \quad\Rightarrow\quad x = 5$$
$V(5) = 5 \cdot 20^2 = 2000$. Det største volumet er 2000 cm³, når $x = 5$ cm.

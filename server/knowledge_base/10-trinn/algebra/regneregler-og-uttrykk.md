---
tittel: Regneregler og algebraiske uttrykk
rekkefølge: 1
---
Med regnereglene kan vi gange ut parenteser, trekke sammen like ledd og faktorisere. Det trengs når vi lager uttrykk for areal og omkrets av figurer med ukjente sider.

## Regler
- **Distributiv lov**: $$a(b + c) = ab + ac$$
- **Gange to parenteser**: $$(a + b)(c + d) = ac + ad + bc + bd$$
- **Faktorisere ut en felles faktor**: $$ab + ac = a(b + c)$$
- **Potensregler**: $$a^m \cdot a^n = a^{m + n}, \qquad \frac{a^m}{a^n} = a^{m - n}, \qquad \left(a^m\right)^n = a^{m \cdot n}$$
- **Regnerekkefølge** (parenteser, potenser, ganging og deling, pluss og minus): $$2 + 3 \cdot 4^2 = 2 + 3 \cdot 16 = 50$$

## Nøkkelpunkter
- Minus foran en parentes skifter fortegn på alle leddene inne i parentesen.
- Bare like ledd kan trekkes sammen: $3x + 2x^2$ kan ikke skrives enklere.
- Sjekk et forenklet uttrykk ved å sette inn et tall, for eksempel $x = 2$, i både det opprinnelige og det forenklede uttrykket.
- Uttrykk for areal: del figuren i rektangler og trekanter, eller bruk en kjent arealformel, og forenkle til slutt.

## Eksamensoppgaver
### eksamen-1: Lag et uttrykk for arealet av et trapes
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 1
- oppgave: 11
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del1.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_26

#### a)
Trapeset $ABCD$ har grunnlinje $AB$ og toppside $CD$, som er parallelle. Høyden i trapeset er $x + 1$. Når vi feller ned normaler fra $C$ og $D$ på $AB$, blir $AB$ delt i tre stykker med lengdene $3$, $x + 1$ og $3$. Toppsiden $CD$ er like lang som det midterste stykket.

Lag et uttrykk for arealet av trapeset, og skriv det så enkelt som mulig.

##### Hint
Finn lengden av $AB$ og $CD$ uttrykt med $x$. Bruk formelen for areal av trapes, eller del figuren i et rektangel og to trekanter.

##### Løsning
$AB = 3 + (x + 1) + 3 = x + 7$ og $CD = x + 1$.
$$A = \frac{(AB + CD) \cdot h}{2} = \frac{(x + 7 + x + 1)(x + 1)}{2} = \frac{(2x + 8)(x + 1)}{2} = (x + 4)(x + 1) = x^2 + 5x + 4$$
Kontroll med et rektangel og to trekanter:
$$(x + 1)^2 + 2 \cdot \frac{3(x + 1)}{2} = x^2 + 2x + 1 + 3x + 3 = x^2 + 5x + 4$$

## Øvingsoppgaver
### oving-1: Trekk sammen
- nivå: lett

#### a)
Forenkle uttrykket $3(2x - 4) - 2(x - 5)$.

##### Hint
Gang ut begge parentesene. Husk at minus foran 2 skifter fortegn inne i den andre parentesen.

##### Løsning
$$3(2x - 4) - 2(x - 5) = 6x - 12 - 2x + 10 = 4x - 2$$

### oving-2: Gang ut og bruk potensregler
- nivå: middels

#### a)
Gang ut og forenkle $(2x + 3)(x - 4)$.

##### Hint
Gang hvert ledd i den første parentesen med hvert ledd i den andre.

##### Løsning
$$(2x + 3)(x - 4) = 2x^2 - 8x + 3x - 12 = 2x^2 - 5x - 12$$

#### b)
Skriv så enkelt som mulig: $$\frac{a^5 \cdot a^2}{a^4}$$

##### Hint
Legg sammen eksponentene i telleren, og trekk så fra eksponenten i nevneren.

##### Løsning
$$\frac{a^5 \cdot a^2}{a^4} = \frac{a^7}{a^4} = a^{7 - 4} = a^3$$

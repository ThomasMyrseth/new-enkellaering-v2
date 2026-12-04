---
tittel: Identitet, likning, uttrykk og funksjon
rekkefølge: 2
---
Et algebraisk uttrykk har ingen likhetstegn. En likning er sann bare for noen verdier av $x$, mens en identitet er sann for alle. En funksjon er en regel som gir én verdi $f(x)$ for hver $x$ i definisjonsmengden.

## Regler
- **Algebraisk uttrykk** (kan forenkles, ikke løses): $$2x^2 - 3x + 1$$
- **Likning** (sann for noen $x$): $$2x - 3 = 5 \quad\Leftrightarrow\quad x = 4$$
- **Identitet** (sann for alle $x$): $$x^2 - 9 = (x + 3)(x - 3)$$
- **Funksjon** (én verdi for hver $x$): $$f(x) = 2x^2 - 3x + 1$$
- **Like polynomer** (identitet mellom polynomer): $$a_2x^2 + a_1x + a_0 = b_2x^2 + b_1x + b_0 \text{ for alle } x \quad\Leftrightarrow\quad a_2 = b_2,\ a_1 = b_1,\ a_0 = b_0$$

## Nøkkelpunkter
- Et CAS-verktøy svarer «true» eller $x = x$ når du ber det løse en identitet. Det betyr at alle $x$ er løsninger.
- For å bestemme konstanter som gjør en likning til en identitet: multipliser ut og sammenlign koeffisientene ledd for ledd.
- Når én faktor er kjent, kan du bruke [polynomdivisjon](kb:1t/polynomdivisjon/polynomdivisjon) for å finne resten av faktoriseringen.
- Vis forskjellen med samme uttrykk: $x^2 - 9$ (uttrykk), $x^2 - 9 = 0$ (likning), $x^2 - 9 = (x + 3)(x - 3)$ (identitet), $f(x) = x^2 - 9$ (funksjon).

## Eksamensoppgaver
### eksamen-3: Bestem konstanter i en identitet
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Bestem $a$, $b$ og $c$ slik at $$a(x - b)^2 = 3x^2 - 12x + c$$ blir en identitet.

##### Hint
Multipliser ut venstre side med andre kvadratsetning, og sammenlign koeffisientene foran $x^2$, foran $x$ og konstantleddet.

##### Løsning
$$a(x - b)^2 = ax^2 - 2abx + ab^2$$
Sammenligning med $3x^2 - 12x + c$ gir
$$a = 3, \qquad -2ab = -12 \;\Rightarrow\; b = 2, \qquad c = ab^2 = 3 \cdot 4 = 12$$

### eksamen-4: Faktoriser et tredjegradspolynom som identitet
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Gitt likningen $$x^3 + 2x^2 - 5x - 6 = (x + 1)(x + a)(x - b)$$ Bestem $a$ og $b$ slik at likningen blir en identitet.

##### Hint
Del venstre side på $(x + 1)$ med polynomdivisjon, og faktoriser kvotienten.

##### Løsning
$$(x^3 + 2x^2 - 5x - 6) : (x + 1) = x^2 + x - 6$$
$$x^2 + x - 6 = (x + 3)(x - 2)$$
Altså er $x^3 + 2x^2 - 5x - 6 = (x + 1)(x + 3)(x - 2)$, så $a = 3$ og $b = 2$.

### eksamen-5: Forklar hva en identitet er
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 6
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Mia skriver $(x - 3)^2 = x^2 - 6x + 9$ inn i et CAS-verktøy og ber det løse likningen. Svaret blir $x = x$. Ta utgangspunkt i dette og forklar Mia hva en identitet er.

##### Hint
Hvilke verdier av $x$ gjør at $x = x$ er sant?

##### Løsning
$x = x$ er sant for alle $x$. CAS sier altså at alle tall er løsninger. En identitet er en likhet mellom to uttrykk som er sann for alle verdier av variabelen. Her er høyre side bare venstre side multiplisert ut med andre kvadratsetning. Til sammenligning har likningen $(x - 3)^2 = 0$ bare løsningen $x = 3$.

## Øvingsoppgaver
### oving-3: Identitet eller likning?
- nivå: middels

#### a)
Avgjør om $(x + 1)^2 = x^2 + 1$ er en identitet eller en likning. Løs den hvis det er en likning.

##### Hint
Multipliser ut venstre side og sammenlign.

##### Løsning
$(x + 1)^2 = x^2 + 2x + 1$. Likheten blir $x^2 + 2x + 1 = x^2 + 1$, altså $2x = 0$. Den er bare sann for $x = 0$, så det er en likning med løsningen $x = 0$.

#### b)
Avgjør om $(x + 2)^2 - (x - 2)^2 = 8x$ er en identitet eller en likning.

##### Hint
Multipliser ut begge kvadratene.

##### Løsning
$$(x + 2)^2 - (x - 2)^2 = (x^2 + 4x + 4) - (x^2 - 4x + 4) = 8x$$
Venstre side er lik høyre side for alle $x$, så det er en identitet.

### oving-4: Fullstendig kvadrat og minste verdi
- nivå: vanskelig

#### a)
Bestem $a$, $b$ og $c$ slik at $$2x^2 + 12x + 7 = a(x + b)^2 + c$$ er en identitet.

##### Hint
Multipliser ut høyre side og sammenlign koeffisientene.

##### Løsning
$$a(x + b)^2 + c = ax^2 + 2abx + ab^2 + c$$
$$a = 2, \qquad 2ab = 12 \;\Rightarrow\; b = 3, \qquad ab^2 + c = 7 \;\Rightarrow\; 18 + c = 7 \;\Rightarrow\; c = -11$$
$$2x^2 + 12x + 7 = 2(x + 3)^2 - 11$$

#### b)
Bruk svaret i a) til å finne den minste verdien uttrykket $2x^2 + 12x + 7$ kan ha.

##### Hint
Hva er den minste verdien $(x + 3)^2$ kan ha?

##### Løsning
$(x + 3)^2 \geq 0$, med likhet når $x = -3$. Den minste verdien er derfor $2 \cdot 0 - 11 = -11$, når $x = -3$.

---
tittel: Likningssystemer
rekkefølge: 2
---
Et likningssystem er to eller flere likninger som skal være oppfylt samtidig. Grafisk er løsningene skjæringspunktene mellom grafene.

## Regler
- **Innsettingsmetoden**: $$\text{løs én likning for én variabel og sett inn i den andre}$$
- **Addisjonsmetoden**: $$\text{multipliser og legg sammen likningene så én variabel faller bort}$$
- **Grafisk løsning**: $$y = f(x) \text{ og } y = g(x) \quad\Rightarrow\quad f(x) = g(x)$$

## Nøkkelpunkter
- Et lineært system med to ukjente har én løsning, ingen løsning (parallelle linjer) eller uendelig mange (samme linje).
- Et system med en parabel og en linje kan ha null, én eller to løsninger. Innsetting gir en andregradslikning.
- Skriv løsningen som tallpar, og sett tallene inn i begge likningene for å kontrollere.
- I tekstoppgaver: definer variablene med enheter før du setter opp likningene.

## Eksamensoppgaver
### eksamen-2: Parabel og linje
- eksamen: 1T vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V26_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/1T_2026_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Løs likningssystemet ved regning:
$$y = -x^2 + 9, \qquad x + y = 3$$

##### Hint
Løs den lineære likningen for $y$ og sett inn i den første.

##### Løsning
$y = 3 - x$. Innsetting gir
$$3 - x = -x^2 + 9 \quad\Rightarrow\quad x^2 - x - 6 = 0 \quad\Rightarrow\quad (x - 3)(x + 2) = 0$$
$x = 3$ gir $y = 0$, og $x = -2$ gir $y = 5$. Løsningene er $(3, 0)$ og $(-2, 5)$.

#### b)
Løs likningssystemet grafisk.

##### Hint
Tegn parabelen $y = -x^2 + 9$ og linjen $y = 3 - x$ i samme koordinatsystem.

##### Løsning
Parabelen har toppunkt $(0, 9)$ og nullpunkter $x = -3$ og $x = 3$. Linjen går gjennom $(0, 3)$ og $(3, 0)$. Grafene skjærer hverandre i $(-2, 5)$ og $(3, 0)$, som er de samme løsningene som i a).

### eksamen-3: Store og små kasser
- eksamen: 1T vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1T_2025_v%C3%A5r_LK20_L%C3%98SNING

#### a)
En gårdsbutikk selger epler i små kasser på 2,5 kg og store kasser på 8 kg. En dag solgte butikken 60 kasser, som veide 260 kg til sammen. Hvor mange små og hvor mange store kasser solgte butikken?

##### Hint
La $x$ være antall små og $y$ antall store kasser. Sett opp én likning for antallet og én for vekten.

##### Løsning
$$x + y = 60, \qquad 2{,}5x + 8y = 260$$
Fra den første er $y = 60 - x$. Innsetting gir
$$2{,}5x + 8(60 - x) = 260 \quad\Rightarrow\quad 480 - 5{,}5x = 260 \quad\Rightarrow\quad x = 40$$
Da er $y = 20$. Butikken solgte 40 små og 20 store kasser.

## Øvingsoppgaver
### oving-3: Lineært likningssystem
- nivå: middels

#### a)
Løs likningssystemet $$3x + 2y = 12, \qquad x - y = -1$$

##### Hint
Gang den andre likningen med 2 og legg sammen, eller bruk innsetting med $x = y - 1$.

##### Løsning
$x = y - 1$ satt inn i den første gir $3(y - 1) + 2y = 12$, altså $5y = 15$ og $y = 3$. Da er $x = 2$.

Kontroll: $3 \cdot 2 + 2 \cdot 3 = 12$ og $2 - 3 = -1$. Løsningen er $x = 2$, $y = 3$.

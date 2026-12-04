---
tittel: Hypotesetest med binomisk og hypergeometrisk fordeling
rekkefølge: 1
---
Når vi teller antall suksesser i $n$ forsøk, er testobservatoren binomisk fordelt under nullhypotesen. Trekker vi fra en liten gruppe uten tilbakelegging, er den hypergeometrisk. P-verdien er sannsynligheten for det vi observerte eller noe enda mer ekstremt.

## Regler
- **Hypoteser** (ensidig test oppover): $$H_0\colon p = p_0 \qquad H_1\colon p > p_0$$
- **P-verdi** (observert $k$ suksesser): $$P(X \geq k \mid p = p_0)$$
- **Konklusjon** (signifikansnivå $\alpha$): $$P(X \geq k) < \alpha \quad\Rightarrow\quad \text{forkast } H_0$$
- **Forkastningsgrense**: den minste $k$ som gir $$P(X \geq k) < \alpha$$

## Nøkkelpunkter
- $H_0$ er alltid «ingen endring» eller «påstanden stemmer». $H_1$ er det vi vil vise.
- Sett opp hypotesene før du ser på dataene, og velg retning ut fra hva oppgaven mistenker.
- Bruk $P(X \geq k)$ for mistanke om økning og $P(X \leq k)$ for mistanke om nedgang. Det er ikke nok å regne ut $P(X = k)$.
- Å ikke forkaste $H_0$ betyr ikke at $H_0$ er bevist sann. Vi har bare ikke nok grunnlag mot den.
- Tolk i sammenhengen: «Det er grunnlag for å si at Sara kan kjenne igjen merkene.»

## Eksamensoppgaver
### eksamen-1: Smakstest av to merker
- eksamen: S2 vår 2023
- dato: 2023-05-24
- del: 2
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V23_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/S2_2023_v%C3%A5r_L%C3%98SNING

#### a)
Sara mener hun kan smake forskjell på to merker av brus. I en blindtest får hun 12 glass, og hvert glass inneholder et tilfeldig av de to merkene. La $X$ være antall riktige svar. Bestem $P(X = 7)$ hvis Sara bare gjetter. Hvilke antakelser gjør du?

##### Hint
Gjetting gir $p = \frac{1}{2}$ på hvert glass. Bruk binomisk fordeling.

##### Løsning
$$P(X = 7) = \binom{12}{7}\left(\frac{1}{2}\right)^{12} = \frac{792}{4096} \approx 0{,}193$$
Vi antar at svarene er uavhengige og at sannsynligheten for riktig svar er $\frac{1}{2}$ på hvert glass.

#### b)
Sara svarer riktig på 10 av de 12 glassene. Avgjør med en hypotesetest om det er grunnlag for å si at hun kan kjenne igjen merkene. Bruk signifikansnivå 5 %.

##### Hint
$H_0\colon p = 0{,}5$ og $H_1\colon p > 0{,}5$. Regn ut $P(X \geq 10)$.

##### Løsning
$$P(X \geq 10) = \frac{\binom{12}{10} + \binom{12}{11} + \binom{12}{12}}{4096} = \frac{66 + 12 + 1}{4096} \approx 0{,}019$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at Sara kan kjenne igjen merkene.

#### c)
I en ny test med 25 glass: hvor mange riktige svar må Sara minst ha for at vi skal forkaste $H_0$ på 5 % nivå?

##### Hint
Finn den minste $k$ der $P(X \geq k) < 0{,}05$ når $n = 25$ og $p = 0{,}5$.

##### Løsning
$$P(X \geq 17) \approx 0{,}054 \qquad P(X \geq 18) \approx 0{,}022$$
Sara må ha minst 18 riktige svar.

### eksamen-2: Er utvalget til intervju tilfeldig?
- eksamen: S2 høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S2_2024_h%C3%B8st_L%C3%98SNING

#### a)
En bedrift har 80 søkere til en stilling, 50 kvinner og 30 menn. 12 søkere blir invitert til intervju: 4 kvinner og 8 menn. Ledelsen sier utvalget var tilfeldig. Formuler $H_0$ og $H_1$ for en test av om menn blir foretrukket, og forklar hvorfor hypergeometrisk fordeling passer.

##### Hint
La $X$ være antall menn blant de 12. Hva er forventet antall menn hvis utvalget er tilfeldig?

##### Løsning
$H_0$: utvalget er tilfeldig. $H_1$: menn har større sjanse for å bli valgt.

Under $H_0$ trekkes 12 av 80 uten tilbakelegging, og gruppen er så liten at sannsynligheten endrer seg for hver trekning. Da er $X$ hypergeometrisk fordelt, med forventning $12 \cdot \frac{30}{80} = 4{,}5$ menn.

#### b)
Gjennomfør testen med signifikansnivå 5 %.

##### Hint
P-verdien er $P(X \geq 8)$. Bruk sannsynlighetskalkulatoren eller summer de hypergeometriske sannsynlighetene for 8 til 12 menn.

##### Løsning
$$P(X \geq 8) = \sum_{k=8}^{12} \frac{\binom{30}{k}\binom{50}{12 - k}}{\binom{80}{12}} \approx 0{,}028$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at menn blir foretrukket.

## Øvingsoppgaver
### oving-1: Hypoteser og konklusjon
- nivå: lett

#### a)
En frøprodusent påstår at 90 % av frøene spirer. Du mistenker at andelen er lavere. Sett opp $H_0$ og $H_1$. En test gir p-verdi 0,08. Hva er konklusjonen med signifikansnivå 5 %?

##### Hint
Mistanken om «lavere» bestemmer retningen på $H_1$. Sammenlign p-verdien med 0,05.

##### Løsning
$$H_0\colon p = 0{,}9 \qquad H_1\colon p < 0{,}9$$
P-verdien $0{,}08$ er større enn $0{,}05$, så vi forkaster ikke $H_0$. Dataene gir ikke grunnlag for å si at færre enn 90 % spirer.

### oving-2: Er mynten skjev?
- nivå: middels

#### a)
Du kaster en mynt 20 ganger og får 15 kron. Test med signifikansnivå 5 % om mynten gir kron oftere enn halvparten av gangene.

##### Hint
$H_0\colon p = 0{,}5$ og $H_1\colon p > 0{,}5$. Regn ut $P(X \geq 15)$ med $n = 20$.

##### Løsning
$$P(X \geq 15) = \sum_{k=15}^{20} \binom{20}{k}\left(\frac{1}{2}\right)^{20} \approx 0{,}021$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at mynten gir kron oftere enn halvparten av gangene.

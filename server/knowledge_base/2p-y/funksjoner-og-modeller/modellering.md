---
tittel: Modellering i praksis
rekkefølge: 3
---
Å modellere er å beskrive en virkelig situasjon med matematikk, bruke modellen og vurdere svaret. I 2P-Y skal eleven planlegge og presentere et selvstendig arbeid der en funksjon beskriver noe fra samfunnet, for eksempel sparing, befolkning eller priser.

## Regler
- **Modelleringssyklusen**: $$\text{problem} \rightarrow \text{modell} \rightarrow \text{beregning} \rightarrow \text{tolkning} \rightarrow \text{vurdering}$$
- **Sum av beløp som vokser med samme prosent** (første beløp $a$, vekstfaktor $b$, $n$ beløp): $$a + ab + ab^2 + \cdots + ab^{n-1}$$
- **Lineær modell**: $$f(x) = ax + b$$
- **Eksponentiell modell**: $$f(x) = a \cdot b^x$$

## Nøkkelpunkter
- Start med å skrive hva variablene betyr og hvilke antakelser du gjør.
- Velg modelltype ut fra situasjonen: fast økning i kroner gir lineær modell, fast økning i prosent gir eksponentiell modell.
- En summering over mange perioder gjøres best med regneark eller en løkke i et program.
- Vurder gyldighetsområdet: en modell som passer i ett år, passer ikke nødvendigvis i ti.
- En god presentasjon har problemstilling, modell, beregninger, en graf og en kritisk vurdering.

## Eksamensoppgaver
### eksamen-3: Sparing til klassetur
- eksamen: 2P-Y vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v23-LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/2PY_2023_v%C3%A5r_L%C3%98SNING_LK20

#### a)
En klasse vil samle inn 30 000 kroner til en klassetur i løpet av ti måneder. De bruker modellen
$$P(x) = 2000 \cdot 1{,}06^x, \quad 0 \leq x \leq 9$$
for hvor mange kroner $P(x)$ de må samle inn i måned $x$, der $x = 0$ er den første måneden. Gjør rede for hva modellen forteller om planen.

##### Hint
Hva betyr 2000, og hva betyr 1,06?

##### Løsning
Klassen skal samle inn 2000 kroner den første måneden. Deretter skal beløpet de samler inn, øke med 6 % hver måned.

#### b)
Hvor mye regner klassen med å samle inn i den siste måneden?

##### Hint
Den siste måneden er $x = 9$.

##### Løsning
$$P(9) = 2000 \cdot 1{,}06^9 \approx 3379$$
De regner med å samle inn omtrent 3380 kroner den siste måneden.

#### c)
Klassen lager programmet nedenfor. Bruk det til å vise at de ikke når målet, og foreslå en endring i modellen som gjør at de når det.

```python
sum = 0
for x in range(0, 10):
    sum = sum + 2000 * 1.06**x
print(round(sum))
```

##### Hint
Programmet legger sammen $P(0) + P(1) + \cdots + P(9)$. Prøv deg fram med en høyere vekstfaktor eller et høyere startbeløp.

##### Løsning
Programmet skriver ut 26362. Klassen samler inn omtrent 26 400 kroner, som er mindre enn 30 000. Med vekstfaktor 1,09 i stedet for 1,06 blir summen omtrent 30 386 kroner. Med startbeløp 2300 og vekstfaktor 1,06 blir summen omtrent 30 316 kroner. Begge endringene gjør at klassen når målet.

## Øvingsoppgaver
### oving-3: Planlegg et modelleringsarbeid
- nivå: vanskelig

#### a)
En kommune hadde 12 000 innbyggere i 2020 og 12 900 i 2025. Lag både en lineær og en eksponentiell modell for folketallet, der $x$ er antall år etter 2020. Hva sier modellene om folketallet i 2040, og hvilken vil du bruke i en presentasjon?

##### Hint
Lineær: økningen per år er $\frac{900}{5}$. Eksponentiell: finn $b$ fra $b^5 = \frac{12\,900}{12\,000}$.

##### Løsning
Lineær modell: $\frac{900}{5} = 180$ innbyggere per år.
$$L(x) = 12\,000 + 180x \qquad L(20) = 15\,600$$
Eksponentiell modell: $b = 1{,}075^{\frac{1}{5}} \approx 1{,}0146$.
$$E(x) = 12\,000 \cdot 1{,}0146^x \qquad E(20) \approx 16\,000$$
Modellene gir omtrent 15 600 og 16 000 innbyggere i 2040. Forskjellen er liten på kort sikt, men vokser med tiden. I en presentasjon bør du vise begge, si hvilke antakelser de bygger på, og kommentere at mer data trengs for å velge mellom dem.

---
tittel: Eksponentielle modeller
rekkefølge: 3
---
Når en størrelse endrer seg med samme prosent hver periode, er modellen $f(x) = a \cdot b^x$. Her er $a$ startverdien og $b$ vekstfaktoren. På del 2 lager og bruker du modellene med regneark, graftegner eller CAS.

## Regler
- **Eksponentiell modell** ($a$ = startverdi, $b$ = vekstfaktor per periode): $$f(x) = a \cdot b^x$$
- **Vekstfaktor fra halveringstid** (halveres hver $T$-te periode): $$b = \left(\frac{1}{2}\right)^{\frac{1}{T}}$$
- **Vekstfaktor fra dobling** (dobles hver $T$-te periode): $$b = 2^{\frac{1}{T}}$$
- **Gjennomsnittlig endring per periode** (fra $x_1$ til $x_2$): $$\frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

## Nøkkelpunkter
- Les av modellen: $f(x) = 8000 \cdot 0{,}92^x + 2000$ betyr at 8000 minker med 8 % per år, mens 2000 er konstant.
- En modell med et konstant ledd kommer aldri under konstanten. Bruk det når du vurderer om et krav kan nås.
- Løs likninger som $a \cdot b^x = c$ grafisk eller med CAS på del 2. Skriv hvilket verktøy du har brukt.
- Eksponentiell regresjon (RegEksp i GeoGebra) gir en modell ut fra en tabell. Sjekk at forholdet mellom to påfølgende verdier er omtrent likt.
- «Øker med 5 prosentpoeng hver måned» betyr at vekstfaktoren endrer seg: $1{,}24$, $1{,}28$, $1{,}32$ … Modellen er da ikke lenger eksponentiell.
- Et lite program med en løkke kan regne ut verdien periode for periode og vise når et mål nås.

## Eksamensoppgaver
### eksamen-6: Utslipp som halveres
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 2
- oppgave: 1
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
En fabrikk slipper i dag ut 24 000 tonn av et miljøskadelig stoff per år. Kravet er at utslippet skal halveres hvert åttende år. Ledelsen bruker modellen $U(x) = 24\,000 \cdot 0{,}917^x$ for utslippet $U(x)$ tonn per år om $x$ år. Vis hvordan ledelsen kan ha kommet fram til modellen.

##### Hint
Etter 8 år skal utslippet være halvparten. Hvilken vekstfaktor $b$ gir $b^8 = 0{,}5$?

##### Løsning
Vi skal ha $24\,000 \cdot b^8 = 12\,000$, altså $b^8 = 0{,}5$.
$$b = 0{,}5^{\frac{1}{8}} \approx 0{,}917$$
Det gir modellen $U(x) = 24\,000 \cdot 0{,}917^x$.

#### b)
Hvor mange prosent reduseres utslippet med per år ifølge modellen?

##### Hint
Vekstfaktoren er $1 - \frac{p}{100}$.

##### Løsning
$$1 - 0{,}917 = 0{,}083$$
Utslippet reduseres med omtrent 8,3 % per år.

#### c)
Hvor mange tonn reduseres utslippet i gjennomsnitt med per år de fire første årene?

##### Hint
Regn ut $U(0)$ og $U(4)$, og del endringen på antall år.

##### Løsning
$$U(4) = 24\,000 \cdot 0{,}917^4 \approx 16\,970$$
$$\frac{U(4) - U(0)}{4 - 0} \approx \frac{16\,970 - 24\,000}{4} \approx -1757$$
Utslippet reduseres i gjennomsnitt med omtrent 1760 tonn per år de fire første årene.

### eksamen-7: Utslipp fra to prosesser
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING

#### a)
En bedrift har to prosesser. Den ene slipper ut 8000 tonn per år, den andre 2000 tonn per år. Ledelsen mener at $U(x) = 8000 \cdot 0{,}92^x + 2000$ er en god modell for utslippet $U(x)$ tonn per år etter $x$ år. Forklar hva modellen forteller om planen.

##### Hint
Se på hvert ledd for seg. Hva betyr $0{,}92$?

##### Løsning
Utslippet fra den første prosessen skal reduseres med 8 % hvert år. Utslippet fra den andre prosessen skal holdes konstant på 2000 tonn per år.

#### b)
Hvor lang tid går det før det årlige utslippet er halvert?

##### Hint
I dag er utslippet $U(0) = 10\,000$. Løs $U(x) = 5000$ grafisk eller med CAS.

##### Løsning
$$8000 \cdot 0{,}92^x + 2000 = 5000 \quad\Rightarrow\quad 0{,}92^x = \frac{3}{8} \quad\Rightarrow\quad x \approx 11{,}8$$
Det tar omtrent 12 år.

#### c)
Hvor mange prosent er det årlige utslippet redusert med etter 10 år?

##### Hint
Regn ut $U(10)$ og sammenlign med $U(0)$.

##### Løsning
$$U(10) = 8000 \cdot 0{,}92^{10} + 2000 \approx 5475$$
$$\frac{5475 - 10\,000}{10\,000} \cdot 100\,\% \approx -45{,}2\,\%$$
Utslippet er redusert med omtrent 45 %.

#### d)
Myndighetene krever at utslippet skal ned til 1500 tonn per år. Vurder om modellen kan oppfylle kravet.

##### Hint
Hva skjer med leddet $8000 \cdot 0{,}92^x$ når $x$ blir stor?

##### Løsning
Leddet $8000 \cdot 0{,}92^x$ blir mindre og mindre, men aldri negativt. Utslippet blir derfor alltid større enn 2000 tonn per år. Kravet på 1500 tonn kan ikke oppfylles med denne planen. Bedriften må også redusere utslippet fra den andre prosessen.

### eksamen-8: Følgere som øker med prosentpoeng
- eksamen: 2P vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 1
- poeng: 6
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V24_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2P_2024_V%C3%A5r_L%C3%98SNING

#### a)
Ida har en YouTube-kanal. Tabellen viser antall abonnenter de siste seks månedene.

| Måned | Nov | Des | Jan | Feb | Mar | Apr |
|---|---|---|---|---|---|---|
| Abonnenter | 4020 | 4830 | 5780 | 6950 | 8330 | 10 000 |

La $x$ være antall måneder etter november. Vis at antallet har økt med omtrent 20 % per måned, og lag en modell.

##### Hint
Del hver verdi på verdien måneden før. Bruk eksponentiell regresjon på del 2.

##### Løsning
Forholdene er $\frac{4830}{4020} \approx 1{,}20$, $\frac{5780}{4830} \approx 1{,}20$, $\frac{6950}{5780} \approx 1{,}20$, $\frac{8330}{6950} \approx 1{,}20$ og $\frac{10\,000}{8330} \approx 1{,}20$. Eksponentiell regresjon gir
$$f(x) \approx 4021 \cdot 1{,}20^x$$
Vekstfaktoren $1{,}20$ betyr 20 % økning per måned.

#### b)
Etter april vil Ida at den månedlige økningen skal øke med 4 prosentpoeng hver måned, altså 24 % i mai og 28 % i juni. Vis at hun da får 12 400 abonnenter i mai og 15 872 i juni.

##### Hint
Bruk vekstfaktorene $1{,}24$ og $1{,}28$ etter hverandre.

##### Løsning
$$10\,000 \cdot 1{,}24 = 12\,400 \qquad 12\,400 \cdot 1{,}28 = 15\,872$$

#### c)
Hvor mange prosent flere abonnenter har Ida i august hvis hun når målet hver måned, sammenlignet med om økningen holder seg på 20 % per måned?

##### Hint
Juli og august gir vekstfaktorene $1{,}32$ og $1{,}36$. Sammenlign med $10\,000 \cdot 1{,}20^4$.

##### Løsning
Med det nye målet:
$$10\,000 \cdot 1{,}24 \cdot 1{,}28 \cdot 1{,}32 \cdot 1{,}36 \approx 28\,493$$
Med 20 % per måned:
$$10\,000 \cdot 1{,}20^4 = 20\,736$$
$$\frac{28\,493 - 20\,736}{20\,736} \cdot 100\,\% \approx 37{,}4\,\%$$
Hun får omtrent 37 % flere abonnenter.

## Øvingsoppgaver
### oving-5: Når kommer bestanden under 3000?
- nivå: vanskelig

#### a)
En dyrebestand er i dag på 5000 dyr og minker med 6 % per år. Etter hvor mange hele år er bestanden for første gang under 3000 dyr?

##### Hint
Sett opp modellen $B(x) = 5000 \cdot 0{,}94^x$ og løs $B(x) = 3000$. Tenk over hva svaret betyr for hele år.

##### Løsning
$$5000 \cdot 0{,}94^x = 3000 \quad\Rightarrow\quad 0{,}94^x = 0{,}6 \quad\Rightarrow\quad x \approx 8{,}26$$
Etter 8 år er det $5000 \cdot 0{,}94^8 \approx 3048$ dyr, og etter 9 år er det omtrent 2865. Bestanden er under 3000 for første gang etter 9 år.

### oving-6: Les av en modell
- nivå: lett

#### a)
Verdien av en bil er gitt ved $V(x) = 320\,000 \cdot 0{,}85^x$, der $x$ er antall år etter kjøpet. Hva var bilen verdt da den ble kjøpt, og hvor mange prosent taper den seg i verdi per år?

##### Hint
Sett inn $x = 0$. Se på vekstfaktoren.

##### Løsning
$V(0) = 320\,000$, så bilen kostet 320 000 kroner. Vekstfaktoren $0{,}85 = 1 - 0{,}15$ betyr at verdien synker med 15 % per år.

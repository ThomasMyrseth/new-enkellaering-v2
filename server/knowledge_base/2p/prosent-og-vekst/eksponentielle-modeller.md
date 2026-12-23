---
tittel: Eksponentielle modeller
rekkefølge: 3
---
Når en størrelse endrer seg med samme prosent hver periode, er modellen $f(x) = a \cdot b^x$. Her er $a$ startverdien og $b$ vekstfaktoren. På del 2 lager og bruker du modellene med regneark, graftegner eller CAS.

## Regler
- **Eksponentiell modell** ($a$ = startverdi, $b$ = vekstfaktor per periode): $$f(x) = a \cdot b^x$$

  En eksponentiell modell beskriver noe som endrer seg med samme prosent hver periode. $a$ er startverdien, altså verdien når $x = 0$. $b$ er vekstfaktoren per periode. $x$ er antall perioder, for eksempel år eller måneder. Hver gang $x$ øker med 1, ganger du verdien med $b$ én gang til.

  Er $b > 1$, vokser størrelsen. Er $0 < b < 1$, minker den. Bruk modellen på folketall, priser, sparing, verditap og utslipp som endrer seg med en fast prosent.

  Eksempel: en kommune har 12 000 innbyggere, og folketallet øker med 1,5 % per år. Da er $a = 12\,000$ og $b = 1{,}015$:

  $$f(x) = 12\,000 \cdot 1{,}015^x$$

  Om 10 år er folketallet $f(10) = 12\,000 \cdot 1{,}015^{10} \approx 13\,926$.

  Vanlig feil: å skrive $0{,}015$ i stedet for $1{,}015$ som vekstfaktor. Et annet feilsvar er å regne $(12\,000 \cdot 1{,}015)^{10}$. Bare vekstfaktoren skal opphøyes i $x$.
- **Vekstfaktor fra halveringstid** (halveres hver $T$-te periode): $$b = \left(\frac{1}{2}\right)^{\frac{1}{T}}$$

  Halveringstid er tiden det tar før en størrelse er blitt halvparten så stor. Halveres størrelsen hver $T$-te periode, må vekstfaktoren ganget med seg selv $T$ ganger bli $\frac{1}{2}$. Altså er $b^T = \frac{1}{2}$. Da er $b$ $T$-roten av $\frac{1}{2}$, som vi skriver $\left(\frac{1}{2}\right)^{\frac{1}{T}}$.

  Bruk regelen når oppgaven gir et krav om halvering, for eksempel «utslippet skal halveres hvert åttende år».

  Eksempel: verdien av en bil halveres hvert femte år. Da er $T = 5$:

  $$b = \left(\frac{1}{2}\right)^{\frac{1}{5}} \approx 0{,}871$$

  Bilen taper omtrent $1 - 0{,}871 = 0{,}129$, altså 12,9 % av verdien per år. Kontroller: $0{,}871^5 \approx 0{,}50$.

  Vanlig feil: å tro at bilen taper $\frac{50}{5} = 10\,\%$ per år. Prosenten regnes av en verdi som stadig blir mindre, så den må være større enn 10 %.
- **Vekstfaktor fra dobling** (dobles hver $T$-te periode): $$b = 2^{\frac{1}{T}}$$

  Doblingstid er tiden det tar før en størrelse er blitt dobbelt så stor. Dobles størrelsen hver $T$-te periode, er $b^T = 2$. Da finner du vekstfaktoren per periode som $2^{\frac{1}{T}}$. Det er det samme som $T$-roten av 2.

  Bruk regelen når du vet hvor lang tid en dobling tar, og vil vite hvor mange prosent størrelsen vokser med per periode.

  Eksempel: en sum penger dobles på 12 år. Da er $T = 12$:

  $$b = 2^{\frac{1}{12}} \approx 1{,}059$$

  Pengene vokser med omtrent 5,9 % per år. Et annet eksempel: antall følgere dobles hver tredje måned. Da er $b = 2^{\frac{1}{3}} \approx 1{,}26$, altså omtrent 26 % vekst per måned.

  Vanlig feil: å dele 100 % på $T$. Det gir $\frac{100}{12} \approx 8{,}3\,\%$ per år, som er for mye. Veksten regnes av en stadig større verdi, så det trengs mindre enn 8,3 % per år.
- **Gjennomsnittlig endring per periode** (fra $x_1$ til $x_2$): $$\frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

  Gjennomsnittlig endring forteller hvor mye størrelsen i snitt har endret seg per periode mellom $x_1$ og $x_2$. Telleren er den samlede endringen i verdi. Nevneren er antall perioder. Svaret har en enhet, for eksempel «innbyggere per år» eller «tonn per år».

  På grafen er dette stigningstallet til den rette linjen mellom de to punktene. For en eksponentiell modell er endringen ikke lik hvert år. Gjennomsnittet sier hvor stor endringen hadde vært hvert år hvis den hadde vært lik.

  Eksempel: med $f(x) = 12\,000 \cdot 1{,}015^x$ er $f(0) = 12\,000$ og $f(10) \approx 13\,926$.

  $$\frac{f(10) - f(0)}{10 - 0} \approx \frac{13\,926 - 12\,000}{10} \approx 193$$

  Folketallet øker i gjennomsnitt med omtrent 193 innbyggere per år de ti første årene.

  Vanlig feil: å blande dette med prosentvis endring. Gjennomsnittlig endring er i enheter per periode, ikke i prosent. Et negativt svar betyr at størrelsen minker.

## Nøkkelpunkter
- Les av modellen: $f(x) = 8000 \cdot 0{,}92^x + 2000$ betyr at 8000 minker med 8 % per år, mens 2000 er konstant.

  En modell med flere ledd beskriver flere deler som oppfører seg ulikt. Leddet med $b^x$ endrer seg med en fast prosent. Det konstante leddet endrer seg ikke. Summen av leddene er den samlede verdien.

  Slik leser du en modell som $f(x) = 8000 \cdot 0{,}92^x + 2000$:
  1. Finn leddet med $b^x$. Startverdien er 8000, og $0{,}92 = 1 - 0{,}08$ betyr 8 % nedgang per periode.
  2. Finn det konstante leddet, 2000. Det er like stort hele tiden.
  3. Regn ut startverdien for hele modellen med $x = 0$: $8000 + 2000 = 10\,000$.

  Eksempel: antall brukere av en app er gitt ved $f(x) = 6000 \cdot 0{,}85^x + 1500$, der $x$ er antall år. Det er 7500 brukere i starten. 6000 av dem forsvinner gradvis, med 15 % per år. 1500 faste brukere blir værende.

  Vanlig feil: å tro at hele verdien minker med 8 %. Bare leddet med vekstfaktoren gjør det.
- En modell med et konstant ledd kommer aldri under konstanten. Bruk det når du vurderer om et krav kan nås.

  Leddet $a \cdot b^x$ med $0 < b < 1$ blir mindre og mindre, men det blir aldri null og aldri negativt. Da blir summen $a \cdot b^x + c$ alltid litt større enn konstanten $c$. Grafen nærmer seg den vannrette linjen $y = c$, men krysser den aldri.

  Slik vurderer du et krav:
  1. Finn konstanten $c$.
  2. Ligger kravet over $c$, kan det nås. Løs likningen for å finne når.
  3. Ligger kravet på eller under $c$, kan det aldri nås med denne modellen.

  Eksempel: strømforbruket i et bygg er $E(x) = 40\,000 \cdot 0{,}9^x + 15\,000$ kWh per år. Målet om under 20 000 kWh kan nås. GeoGebra gir $x \approx 19{,}7$, så målet nås etter 20 år. Målet om under 12 000 kWh kan aldri nås, fordi forbruket alltid er over 15 000 kWh.

  Vanlig feil: å tro at et minkende ledd til slutt blir null. Begrunn alltid svaret med konstanten.
- Løs likninger som $a \cdot b^x = c$ grafisk eller med CAS på del 2. Skriv hvilket verktøy du har brukt.

  I 2P løser du slike likninger med digitale verktøy, ikke for hånd. Den ukjente står i eksponenten. Da er det enklest å la GeoGebra finne svaret.

  Slik gjør du det i GeoGebra:
  1. Skriv inn modellen, for eksempel `f(x) = 5000 * 1.04^x`.
  2. Skriv inn den vannrette linjen `y = 8000`.
  3. Bruk `Skjæring(f, g)` eller verktøyet for skjæring, og les av $x$-verdien.
  4. Eller bruk CAS og skriv `Løs(5000 * 1.04^x = 8000)`.

  Eksempel: du sparer 5000 kroner med 4 % rente per år. Når har du 8000 kroner? Skjæringspunktet gir $x \approx 12{,}0$. Etter 12 år har du $5000 \cdot 1{,}04^{12} \approx 8005$ kroner.

  Skriv i besvarelsen hvilket verktøy du brukte og hva du gjorde, for eksempel: «Jeg tegnet grafen og linjen $y = 8000$ i GeoGebra og fant skjæringspunktet.»

  Vanlig feil: å bare skrive svaret. Uten forklaring kan sensor ikke se hvordan du fant det. Tenk også over om svaret skal være et helt antall år.
- Eksponentiell regresjon (RegEksp i GeoGebra) gir en modell ut fra en tabell. Sjekk at forholdet mellom to påfølgende verdier er omtrent likt.

  Regresjon betyr at programmet finner den modellen som passer best med tallene i en tabell. Med RegEksp i GeoGebra får du en modell på formen $f(x) = a \cdot b^x$. Men regresjonen gir alltid et svar, også når en eksponentiell modell passer dårlig. Derfor må du sjekke tabellen først.

  Slik gjør du det:
  1. Del hver verdi på verdien før. Er forholdene omtrent like, passer en eksponentiell modell.
  2. La $x$ starte på 0. Da blir $a$ startverdien.
  3. Skriv tallene inn i regnearket i GeoGebra, marker dem og lag en liste med punkter.
  4. Bruk `RegEksp(liste)` og skriv opp modellen.

  Eksempel: en tabell viser 2500, 2750, 3025 og 3330 for $x = 0, 1, 2, 3$. Forholdene er $\frac{2750}{2500} = 1{,}10$, $\frac{3025}{2750} = 1{,}10$ og $\frac{3330}{3025} \approx 1{,}10$. RegEksp gir omtrent $f(x) = 2500 \cdot 1{,}10^x$, altså 10 % vekst per periode.

  Vanlig feil: å bruke årstall som 2021 og 2022 som $x$-verdier. Da gir $a$ ingen mening. Er det differansene som er like, er modellen lineær, og da bruker du RegLin.
- «Øker med 5 prosentpoeng hver måned» betyr at vekstfaktoren endrer seg: $1{,}24$, $1{,}28$, $1{,}32$ … Modellen er da ikke lenger eksponentiell.

  I en eksponentiell modell er vekstfaktoren den samme i hver periode. Øker selve vekstprosenten med noen prosentpoeng hver gang, får du en ny vekstfaktor hver periode. Da kan du ikke bruke $a \cdot b^x$.

  Slik regner du i stedet:
  1. Skriv opp vekstprosenten for hver periode.
  2. Gjør hver prosent om til en vekstfaktor.
  3. Gang startverdien med vekstfaktorene én etter én.

  Eksempel: en kanal har 1000 følgere og vokser med 10 % den første måneden. Deretter øker vekstprosenten med 2 prosentpoeng hver måned, til 12 % og 14 %. Vekstfaktorene er $1{,}10$, $1{,}12$ og $1{,}14$:

  $$1000 \cdot 1{,}10 \cdot 1{,}12 \cdot 1{,}14 \approx 1404$$

  Et regneark eller et lite program gjør dette raskt over mange perioder.

  Vanlig feil: å lese «2 prosentpoeng» som en vekstfaktor på $1{,}02$. Prosentpoengene legges til vekstprosenten, ikke ganges med verdien.
- Et lite program med en løkke kan regne ut verdien periode for periode og vise når et mål nås.

  En løkke gjentar den samme utregningen. For hver periode ganger programmet verdien med vekstfaktoren og teller én periode til. Løkken stopper når målet er nådd. Da viser telleren hvor mange perioder det tok. Dette er det samme som å fylle ut en tabell rad for rad.

  Eksempel: du setter inn 10 000 kroner med 4 % rente per år. Når har du mer enn 15 000 kroner?

  ```python
  verdi = 10000
  år = 0
  while verdi <= 15000:
      verdi = verdi * 1.04
      år = år + 1
  print(år, round(verdi))
  ```

  Programmet skriver ut `11 15395`. Etter 10 år har du omtrent 14 802 kroner, så det er først etter 11 år at du har mer enn 15 000 kroner.

  Programmet er særlig nyttig når vekstfaktoren endrer seg fra periode til periode, eller når det kommer et fast beløp i tillegg hvert år.

  Vanlig feil: å bytte om rekkefølgen på linjene, eller å bruke feil ulikhet i `while`. Sjekk programmet ved å regne de første periodene for hånd.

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
- regel: vekstfaktor-fra-halveringstid, eksponentiell-modell, gjennomsnittlig-endring-per-periode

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

##### Svar
tall: 8,3 ± 0,1

#### c)
Hvor mange tonn reduseres utslippet i gjennomsnitt med per år de fire første årene?

##### Hint
Regn ut $U(0)$ og $U(4)$, og del endringen på antall år.

##### Løsning
$$U(4) = 24\,000 \cdot 0{,}917^4 \approx 16\,970$$
$$\frac{U(4) - U(0)}{4 - 0} \approx \frac{16\,970 - 24\,000}{4} \approx -1757$$
Utslippet reduseres i gjennomsnitt med omtrent 1760 tonn per år de fire første årene.

##### Svar
tall: 1757 ± 10

### eksamen-7: Utslipp fra to prosesser
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 1
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING
- regel: eksponentiell-modell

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

##### Svar
tall: 11,8 ± 0,3

#### c)
Hvor mange prosent er det årlige utslippet redusert med etter 10 år?

##### Hint
Regn ut $U(10)$ og sammenlign med $U(0)$.

##### Løsning
$$U(10) = 8000 \cdot 0{,}92^{10} + 2000 \approx 5475$$
$$\frac{5475 - 10\,000}{10\,000} \cdot 100\,\% \approx -45{,}2\,\%$$
Utslippet er redusert med omtrent 45 %.

##### Svar
tall: 45,2 ± 0,5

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
- regel: eksponentiell-modell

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

##### Svar
tall: 37,4 ± 0,5

## Øvingsoppgaver
### oving-5: Når kommer bestanden under 3000?
- nivå: vanskelig
- regel: eksponentiell-modell

#### a)
En dyrebestand er i dag på 5000 dyr og minker med 6 % per år. Etter hvor mange hele år er bestanden for første gang under 3000 dyr?

##### Hint
Sett opp modellen $B(x) = 5000 \cdot 0{,}94^x$ og løs $B(x) = 3000$. Tenk over hva svaret betyr for hele år.

##### Løsning
$$5000 \cdot 0{,}94^x = 3000 \quad\Rightarrow\quad 0{,}94^x = 0{,}6 \quad\Rightarrow\quad x \approx 8{,}26$$
Etter 8 år er det $5000 \cdot 0{,}94^8 \approx 3048$ dyr, og etter 9 år er det omtrent 2865. Bestanden er under 3000 for første gang etter 9 år.

##### Svar
tall: 9

### oving-6: Les av en modell
- nivå: lett
- regel: eksponentiell-modell

#### a)
Verdien av en bil er gitt ved $V(x) = 320\,000 \cdot 0{,}85^x$, der $x$ er antall år etter kjøpet. Hva var bilen verdt da den ble kjøpt, og hvor mange prosent taper den seg i verdi per år?

##### Hint
Sett inn $x = 0$. Se på vekstfaktoren.

##### Løsning
$V(0) = 320\,000$, så bilen kostet 320 000 kroner. Vekstfaktoren $0{,}85 = 1 - 0{,}15$ betyr at verdien synker med 15 % per år.

##### Svar
[verdi ved kjøpet (kr)] tall: 320000
[verditap per år (%)] tall: 15

## Flervalg
### flervalg-1
- regel: eksponentiell-modell

En kommune har 8000 innbyggere, og folketallet øker med 2 % per år. Hvilken modell gir folketallet $f(x)$ om $x$ år?

- [x] $f(x) = 8000 \cdot 1{,}02^x$
  Riktig. Startverdien er $a = 8000$, og vekstfaktoren ved 2 % økning er $b = 1{,}02$.
- [ ] $f(x) = 8000 \cdot 0{,}02^x$
  $0{,}02$ er bare økningen. Vekstfaktoren er $1 + 0{,}02 = 1{,}02$.
- [ ] $f(x) = 8000 \cdot 1{,}2^x$
  $1{,}2$ er vekstfaktoren ved 20 % økning. Ved 2 % er $b = 1{,}02$.
- [ ] $f(x) = 8000 + 160x$
  Dette er en lineær modell der folketallet øker med 2 % av 8000 hvert år. Lik prosent hvert år gir en eksponentiell modell.

### flervalg-2
- regel: eksponentiell-modell

Verdien av en båt er $f(x) = 5000 \cdot 0{,}9^x$ kroner etter $x$ år. Hva er båten verdt etter 2 år?

- [x] 4050 kroner
  Riktig. $f(2) = 5000 \cdot 0{,}9^2 = 5000 \cdot 0{,}81 = 4050$.
- [ ] 4000 kroner
  Du har trukket 10 % av 5000 fra to ganger. Den andre nedgangen regnes av en lavere verdi, så bruk $0{,}9^2$.
- [ ] 9000 kroner
  Du har ganget med 2 i stedet for å opphøye i 2. $0{,}9^2 = 0{,}9 \cdot 0{,}9$.
- [ ] 20 250 000 kroner
  Du har regnet $(5000 \cdot 0{,}9)^2$. Bare vekstfaktoren skal opphøyes i $x$.

### flervalg-3
- regel: eksponentiell-modell

Antall brukere av en app er $f(x) = 6000 \cdot 0{,}85^x + 1500$, der $x$ er antall år. Hvor mange brukere er det i starten?

- [x] 7500 brukere
  Riktig. $f(0) = 6000 \cdot 0{,}85^0 + 1500 = 6000 \cdot 1 + 1500 = 7500$.
- [ ] 6000 brukere
  Du har glemt det konstante leddet. De 1500 faste brukerne er med fra starten.
- [ ] 1500 brukere
  Du har tenkt at leddet med $0{,}85^x$ blir null for $x = 0$. Men $0{,}85^0 = 1$, så leddet er 6000.
- [ ] 6600 brukere
  Du har satt inn $x = 1$. Starten er $x = 0$.

### flervalg-4
- regel: eksponentiell-modell

Strømforbruket i et bygg er $E(x) = 40\,000 \cdot 0{,}9^x + 15\,000$ kWh per år, der $x$ er antall år. Hvilket mål kan modellen aldri nå?

- [x] Under 12 000 kWh per år
  Riktig. Leddet $40\,000 \cdot 0{,}9^x$ blir aldri null eller negativt, så forbruket er alltid over 15 000 kWh.
- [ ] Under 20 000 kWh per år
  Dette målet kan nås, fordi 20 000 ligger over konstanten 15 000. GeoGebra gir at det skjer etter omtrent 20 år.
- [ ] Under 30 000 kWh per år
  Dette målet kan nås, fordi 30 000 ligger over konstanten 15 000. Det skjer etter omtrent 9 år.
- [ ] Under 16 000 kWh per år
  Dette målet kan nås, fordi 16 000 ligger over konstanten 15 000. Det tar lang tid, omtrent 35 år, men det går.

### flervalg-5
- regel: vekstfaktor-fra-halveringstid

Verdien av en maskin halveres hvert fjerde år. Hva er vekstfaktoren per år?

- [x] Omtrent $0{,}841$
  Riktig. $b = \left(\frac{1}{2}\right)^{\frac{1}{4}} \approx 0{,}841$. Kontroll: $0{,}841^4 \approx 0{,}50$.
- [ ] $0{,}875$
  Du har delt 50 % på 4 år og fått 12,5 % per år. Prosenten regnes av en verdi som blir mindre, så nedgangen må være større.
- [ ] $0{,}5$
  $0{,}5$ betyr halvering hvert år. Her tar halveringen fire år, så du må ta fjerderoten av $\frac{1}{2}$.
- [ ] $0{,}0625$
  Du har regnet $\left(\frac{1}{2}\right)^4$. Eksponenten skal være $\frac{1}{T} = \frac{1}{4}$, ikke $T$.

### flervalg-6
- regel: vekstfaktor-fra-dobling

Antall følgere på en konto dobles hver femte måned. Omtrent hvor mange prosent øker antallet med per måned?

- [x] Omtrent 14,9 %
  Riktig. $b = 2^{\frac{1}{5}} \approx 1{,}149$, altså omtrent 14,9 % vekst per måned.
- [ ] 20 %
  Du har delt 100 % på 5. Veksten regnes av et stadig større tall, så det trengs mindre enn 20 % per måned.
- [ ] 40 %
  Du har delt 2 på 5. Vekstfaktoren er femteroten av 2, $2^{\frac{1}{5}}$, ikke $\frac{2}{5}$.
- [ ] 3100 %
  Du har regnet $2^5 = 32$. Eksponenten skal være $\frac{1}{5}$, ikke 5.

### flervalg-7
- regel: gjennomsnittlig-endring-per-periode

Et beløp er $f(x) = 10\,000 \cdot 1{,}1^x$ kroner etter $x$ år. Hva er den gjennomsnittlige endringen per år de to første årene?

- [x] 1050 kroner per år
  Riktig. $f(2) = 12\,100$, og $\frac{12\,100 - 10\,000}{2 - 0} = 1050$.
- [ ] 2100 kroner per år
  2100 kroner er den samlede endringen. Del på antall år, 2.
- [ ] $10{,}5$ % per år
  Gjennomsnittlig endring måles i kroner per år, ikke i prosent. Regn $\frac{f(2) - f(0)}{2 - 0}$.
- [ ] 6050 kroner per år
  Du har delt $f(2)$ på 2. I telleren skal endringen stå, $f(2) - f(0)$.

### flervalg-8
- regel: gjennomsnittlig-endring-per-periode

Mengden av et stoff er $f(x) = 3200 \cdot 0{,}5^x$ gram etter $x$ timer. Hva er den gjennomsnittlige endringen per time fra $x = 0$ til $x = 4$?

- [x] $-750$ gram per time
  Riktig. $f(4) = 3200 \cdot 0{,}0625 = 200$, og $\frac{200 - 3200}{4 - 0} = -750$.
- [ ] $-3000$ gram per time
  $-3000$ gram er den samlede endringen. Del på antall timer, 4.
- [ ] $750$ gram per time
  Du har byttet om $f(x_1)$ og $f(x_2)$. Mengden minker, så svaret skal være negativt.
- [ ] $-50$ % per time
  $-50$ % er den prosentvise endringen per time. Gjennomsnittlig endring måles i gram per time.

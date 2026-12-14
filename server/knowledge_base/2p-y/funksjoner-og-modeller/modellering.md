---
tittel: Modellering i praksis
rekkefølge: 3
---
Å modellere er å beskrive en virkelig situasjon med matematikk, bruke modellen og vurdere svaret. I 2P-Y skal eleven planlegge og presentere et selvstendig arbeid der en funksjon beskriver noe fra samfunnet, for eksempel sparing, befolkning eller priser.

## Regler
- **Modelleringssyklusen**: $$\text{problem} \rightarrow \text{modell} \rightarrow \text{beregning} \rightarrow \text{tolkning} \rightarrow \text{vurdering}$$

  Modellering skjer i fem trinn. Du starter med et problem fra virkeligheten. Så lager du en matematisk modell, for eksempel en funksjon. Med modellen gjør du beregninger. Deretter tolker du svarene i situasjonen. Til slutt vurderer du om modellen og svarene er rimelige.

  Syklusen kan gå flere runder. Viser vurderingen at modellen er for enkel, går du tilbake og lager en bedre.

  Eksempel: problemet er hvor lang tid det tar å spare 20 000 kroner til en tur. Du har 3500 kroner og sparer 1500 kroner i måneden, så modellen er $S(x) = 1500x + 3500$. Beregningen gir

  $$1500x + 3500 = 20\,000 \quad\Rightarrow\quad x = 11$$

  Tolkningen er at du har nok etter 11 måneder. I vurderingen skriver du at modellen antar like stort sparebeløp hver måned og ser bort fra renter.

  Vanlig feil: å stoppe etter beregningen. Tolkning og vurdering er en del av svaret.
- **Sum av beløp som vokser med samme prosent** (første beløp $a$, vekstfaktor $b$, $n$ beløp): $$a + ab + ab^2 + \cdots + ab^{n-1}$$

  Når et beløp vokser med samme prosent hver periode, og du skal legge sammen alle beløpene, får du denne summen. $a$ er det første beløpet, $b$ er vekstfaktoren, og $n$ er antall beløp. Det siste leddet er $ab^{n-1}$, fordi det første beløpet har eksponent 0.

  Hvert ledd er det forrige ganget med $b$. Summen er altså verdiene $f(0), f(1), \dots, f(n - 1)$ til den eksponentielle modellen $f(x) = a \cdot b^x$, lagt sammen.

  Eksempel: du sparer 500 kroner første måned og øker sparebeløpet med 5 % hver måned. Etter 6 måneder har du spart

  $$500 + 500 \cdot 1{,}05 + 500 \cdot 1{,}05^2 + \dots + 500 \cdot 1{,}05^5 \approx 3401$$

  altså omtrent 3401 kroner. Med få ledd kan du regne ut hvert ledd og legge sammen. Med mange ledd bruker du regneark eller en løkke i et program.

  Vanlig feil: å ta med $ab^n$ som siste ledd. Da får du $n + 1$ beløp. Tell leddene: eksponentene går fra 0 til $n - 1$.
- **Lineær modell**: $$f(x) = ax + b$$

  En lineær modell passer når noe øker eller synker med like mye hver periode. $a$ er endringen per periode, og $b$ er startverdien når $x = 0$.

  I et modelleringsarbeid er den lineære modellen ofte et godt første forsøk. Den er lett å forklare, for eksempel «prisen øker med 5 kroner per år». Du finner $a$ fra to kjente verdier med $a = \frac{y_2 - y_1}{x_2 - x_1}$, og $b$ fra startverdien.

  Eksempel: en kinobillett kostet 120 kroner i 2018 og 150 kroner i 2024. La $x$ være antall år etter 2018. Da er $a = \frac{150 - 120}{6} = 5$, og

  $$f(x) = 5x + 120$$

  Modellen gir $f(12) = 180$ kroner i 2030.

  Vanlig feil: å bruke selve årstallet som $x$, slik at du regner ut $f(2030)$. Velg et startår, og la $x$ være antall år etter det.
- **Eksponentiell modell**: $$f(x) = a \cdot b^x$$

  En eksponentiell modell passer når noe endres med samme prosent hver periode. $a$ er startverdien, og $b$ er vekstfaktoren. Typiske eksempler er renter, befolkningsvekst og verditap.

  Kjenner du to verdier med $n$ perioder imellom, er $b^n$ lik forholdet mellom siste og første verdi. Da finner du $b$ ved å opphøye forholdet i $\frac{1}{n}$.

  Eksempel: kinobilletten gikk fra 120 til 150 kroner på 6 år. Forholdet er $\frac{150}{120} = 1{,}25$, og

  $$b = 1{,}25^{\frac{1}{6}} \approx 1{,}038$$

  Prisen øker med omtrent 3,8 % per år, og $f(x) = 120 \cdot 1{,}038^x$. Modellen gir $f(12) \approx 188$ kroner i 2030. Det er litt mer enn den lineære modellen gir.

  Vanlig feil: å dele den samlede økningen på antall år og kalle det en fast prosent per år. 25 % på 6 år er ikke $\frac{25}{6} \approx 4{,}2$ % per år.

## Nøkkelpunkter
- Start med å skrive hva variablene betyr og hvilke antakelser du gjør.

  Før du regner, skriver du hva $x$ og $f(x)$ står for, med enhet. Skriv også hvilke antakelser modellen bygger på. Antakelser er forenklinger du gjør med vilje, for eksempel at renten er fast, eller at prisen øker like mye hvert år.

  Antakelsene forteller leseren når modellen kan brukes. De gjør det også lettere å vurdere modellen til slutt, for du vet hva som kan svikte.

  Slik gjør du det. Skriv «$x$ er ...» og «$f(x)$ er ...» med enheter. List opp to eller tre antakelser. Nevn hvor tallene kommer fra.

  Eksempel: «$x$ er antall år etter 2024. $f(x)$ er antall innbyggere i kommunen. Jeg antar at folketallet vokser med samme prosent hvert år, og at det ikke skjer store endringer i inn- og utflytting. Tallene er hentet fra kommunens nettside.»

  Vanlig feil: å hoppe rett til formelen. Da vet ikke leseren hva tallene betyr, og vurderingen blir tynn.
- Velg modelltype ut fra situasjonen: fast økning i kroner gir lineær modell, fast økning i prosent gir eksponentiell modell.

  Situasjonen forteller ofte hvilken modell du skal bruke. Øker noe med like mange kroner hver gang, er modellen lineær. Øker noe med like mange prosent hver gang, er modellen eksponentiell.

  Lineær vekst legger til et fast tall hver periode. Eksponentiell vekst ganger med en fast vekstfaktor, så økningen i kroner blir større og større.

  Slik gjør du det. Let etter ord i teksten. «Kroner per år» eller «øker med 500 kroner» tyder på lineær modell. «Prosent per år», «rente» eller «halveres» tyder på eksponentiell modell.

  Eksempel: en lønn starter på 450 000 kroner og øker med 15 000 kroner per år. Modellen er $L(x) = 15\,000x + 450\,000$. En sparekonto med 50 000 kroner får 4 % rente per år. Modellen er $S(x) = 50\,000 \cdot 1{,}04^x$.

  Vanlig feil: å velge modelltype bare ut fra grafen. Over kort tid ser eksponentiell vekst nesten lineær ut.
- En summering over mange perioder gjøres best med regneark eller en løkke i et program.

  Når du skal legge sammen beløp over mange perioder, blir det tungt å regne for hånd. Et regneark eller et program gjør det raskt og uten slurvefeil.

  Med regneark lager du én rad per periode. Kolonne A har periodenummeret, og kolonne B har beløpet. Den første cellen i kolonne B er startbeløpet. Cellen under ganger cellen over med vekstfaktoren, for eksempel `=B2*1,05`. Kopier formelen nedover, og summer kolonnen med `=SUMMER(B2:B25)`.

  Med Python bruker du en løkke. Programmet starter med summen 0. For hver periode legger det beløpet til summen, for eksempel med `sum = sum + a * b**x`. Etter løkken skriver det ut summen.

  Eksempel: du setter av 1000 kroner første måned, og beløpet øker med 1 % per måned i 24 måneder. Både regnearket og løkken gir omtrent 26 973 kroner til sammen.

  Vanlig feil: at løkken går én gang for mye eller for lite. I Python gir `range(0, 24)` verdiene 0 til 23, altså 24 perioder.
- Vurder gyldighetsområdet: en modell som passer i ett år, passer ikke nødvendigvis i ti.

  Gyldighetsområdet er de verdiene av $x$ der modellen gir svar du kan stole på. En modell lages fra data i en bestemt periode. Utenfor den perioden kan virkeligheten endre seg, mens modellen fortsetter som før.

  Slik gjør du det. Se hvilke $x$-verdier dataene dekker. Tenk over hva som kan endre seg senere, som priser, politikk eller naturlige grenser. Skriv et gyldighetsområde, og begrunn det.

  Eksempel: en ny butikk får 10 % flere kunder hver måned det første året. Den starter med 2000 kunder i måneden. Etter ti år, altså 120 måneder, gir modellen

  $$2000 \cdot 1{,}1^{120} \approx 1{,}9 \cdot 10^8$$

  kunder i måneden. Det er over 30 ganger så mange som det bor i Norge. Modellen gjelder bare den første tiden.

  Vanlig feil: å bruke modellen langt fram i tid uten å kommentere det.
- En god presentasjon har problemstilling, modell, beregninger, en graf og en kritisk vurdering.

  I 2P-Y skal du planlegge og presentere et modelleringsarbeid. En god presentasjon følger modelleringssyklusen, slik at tilhøreren kan følge tankegangen fra spørsmål til svar.

  Ta med fem deler. Problemstillingen er spørsmålet du vil svare på. Modellen er funksjonen, med forklaring av variablene og antakelsene. Beregningene viser hvordan du bruker modellen. Grafen gjør utviklingen lett å se. Den kritiske vurderingen sier hvor godt modellen passer og hvor lenge den gjelder.

  Eksempel: problemstillingen er «Når kan jeg kjøpe en brukt bil til 60 000 kroner?». Modellen er $S(x) = 2500x + 10\,000$ kroner etter $x$ måneder. Beregningen $S(x) = 60\,000$ gir $x = 20$. Grafen viser linjen og den vannrette linjen $y = 60\,000$ i GeoGebra. I vurderingen skriver du at modellen ser bort fra renter og uventede utgifter, og at bilprisen kan endre seg.

  Vanlig feil: å vise mange utregninger, men ingen vurdering. Vurderingen viser at du forstår hva modellen kan og ikke kan.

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

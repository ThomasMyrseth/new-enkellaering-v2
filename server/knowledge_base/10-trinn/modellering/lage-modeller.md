---
tittel: Lage og bruke modeller
rekkefølge: 1
---
Mange priser og lønninger kan beskrives med en lineær modell: et fast beløp pluss et beløp per enhet. Fast prosentvis vekst gir en eksponentiell modell. Med modellene kan vi finne når ulike tilbud lønner seg.

## Regler
- **Lineær modell** (fast beløp $b$ pluss $a$ per enhet): $$f(x) = ax + b$$

  En lineær modell passer når noe består av et fast beløp og et beløp per enhet. Det faste beløpet er $b$. Det betaler du uansett. Beløpet per enhet er $a$, og $x$ er antall enheter, for eksempel timer, kilometer eller elever.

  Grafen blir en rett linje, fordi hver ny enhet legger til like mye.

  Slik lager du modellen:

  1. Finn det faste beløpet. Det blir $b$.
  2. Finn beløpet per enhet. Det blir $a$.
  3. Skriv $f(x) = ax + b$.

  Eksempel: du får $500$ kr for å møte opp og $160$ kr per time. Lønnen for $x$ timer er $f(x) = 160x + 500$. For $6$ timer får du $f(6) = 160 \cdot 6 + 500 = 1460$ kr.

  Vanlig feil: å bytte om $a$ og $b$, slik at du skriver $500x + 160$. Tallet som skal ganges med antallet, er beløpet per enhet.
- **Eksponentiell modell** (startverdi $c$, vekstfaktor $a$): $$f(x) = c \cdot a^x$$

  En eksponentiell modell passer når noe endrer seg med den samme prosenten hver periode. $c$ er startverdien. $a$ er vekstfaktoren, og $x$ er antall perioder, for eksempel år.

  Vekstfaktoren finner du fra prosenten. En økning på $p$ prosent gir $a = 1 + \frac{p}{100}$. En nedgang på $p$ prosent gir $a = 1 - \frac{p}{100}$.

  Eksempel: en sykkel koster $8000$ kr og taper $15$ prosent av verdien hvert år. Vekstfaktoren er $1 - 0{,}15 = 0{,}85$.

  $$f(x) = 8000 \cdot 0{,}85^x$$

  Etter $3$ år er verdien $f(3) = 8000 \cdot 0{,}85^3 \approx 4913$ kr.

  Vanlig feil: å bruke $0{,}15$ som vekstfaktor. Det betyr at bare $15$ prosent er igjen. En annen feil er å trekke fra like mye hvert år, som gir en lineær modell i stedet.
- **Overskudd** (inntekt minus kostnad): $$O(x) = I(x) - K(x)$$

  Overskudd er det du sitter igjen med. Du tar inntekten og trekker fra kostnadene. $I(x)$ er inntekten og $K(x)$ er kostnaden når du lager eller selger $x$ enheter. Er $O(x)$ positiv, tjener du penger. Er den negativ, taper du penger.

  Eksempel: klassen selger vafler for $20$ kr stykket. Utstyret koster $300$ kr, og hver vaffel koster $5$ kr å lage. Da er $I(x) = 20x$ og $K(x) = 5x + 300$.

  $$O(x) = 20x - (5x + 300) = 15x - 300$$

  Med $50$ vafler blir overskuddet $15 \cdot 50 - 300 = 450$ kr. Overskuddet er null når $15x = 300$, altså ved $20$ vafler. Da går klassen akkurat i null.

  Vanlig feil: å glemme parentesen rundt $K(x)$. Da får du $20x - 5x + 300$, og fastkostnaden blir lagt til i stedet for trukket fra.
- **To tilbud koster like mye** (skjæringspunktet): $$f(x) = g(x)$$

  To tilbud koster like mye når funksjonene har samme verdi. På grafen er det skjæringspunktet mellom linjene. Du finner det ved å sette uttrykkene lik hverandre og løse likningen.

  Skjæringspunktet er viktig fordi det er der det billigste tilbudet bytter. På den ene siden er det ene billigst. På den andre siden er det andre billigst.

  Eksempel: sykkelutleie A koster $120$ kr pluss $40$ kr per time, $f(x) = 40x + 120$. Utleie B koster $70$ kr per time, $g(x) = 70x$.

  $$40x + 120 = 70x \quad\Rightarrow\quad 120 = 30x \quad\Rightarrow\quad x = 4$$

  Etter $4$ timer koster begge $280$ kr. Med færre timer er B billigst. Med flere timer er A billigst.

  Vanlig feil: å stoppe når du har funnet $x = 4$. Oppgaven spør som regel hvilket tilbud som lønner seg, og da må du si det med ord.

## Nøkkelpunkter
- Bestem hva $x$ og $f(x)$ står for, med enheter, før du lager uttrykket.

  En modell er bare nyttig når du vet hva tallene betyr. Bestem derfor hva $x$ og $f(x)$ står for før du lager uttrykket. Skriv enhetene, for eksempel timer, kilometer, elever eller kroner.

  Slik gjør du det:

  1. Skriv: «La $x$ være …», med enhet.
  2. Skriv: «$f(x)$ er …», med enhet.
  3. Sjekk at tallene i uttrykket bruker de samme enhetene.

  Eksempel: parkering koster $30$ kr per time. Er $x$ antall timer, blir $f(x) = 30x$. Er $x$ antall minutter, blir $f(x) = 0{,}5x$, fordi $30$ kr per time er $0{,}50$ kr per minutt. Samme situasjon gir to ulike uttrykk.

  Vanlig feil: å blande enheter, for eksempel å sette inn minutter i en modell som er laget for timer. Da blir svaret $60$ ganger for stort.
- Tegn alle tilbudene i samme koordinatsystem i GeoGebra, og finn skjæringspunktene.

  Når du tegner alle tilbudene i samme koordinatsystem, ser du med en gang hvilket som er billigst for hvert antall. Skjæringspunktene viser hvor det billigste tilbudet bytter.

  Slik gjør du det i GeoGebra:

  1. Skriv hvert tilbud som en funksjon, for eksempel `f(x) = 40x + 120` og `g(x) = 70x`.
  2. Juster aksene slik at du ser hele området oppgaven spør om.
  3. Finn skjæringspunktene med `Skjæring(f, g)`.
  4. Se hvilken graf som ligger lavest mellom skjæringspunktene.

  Eksempel: for sykkelutleiene gir `Skjæring(f, g)` punktet $(4, 280)$. Til venstre for punktet ligger $g$ lavest. Til høyre ligger $f$ lavest.

  Har du tre tilbud, må du finne skjæringspunktet mellom hvert par.

  Vanlig feil: å bare lese av skjæringspunktene uten å sjekke hvilken graf som ligger lavest mellom dem.
- Et fast tilbud (samme pris uansett antall) er en vannrett linje, ofte med en øvre grense for antallet.

  Et fast tilbud koster det samme uansett hvor mange som bruker det. Funksjonen er da et tall, uten $x$. Stigningstallet er null, og grafen er en vannrett linje. Ofte gjelder tilbudet bare opp til et visst antall.

  Eksempel: en bowlinghall tar $150$ kr per person, eller $1500$ kr for hele banen for inntil $12$ personer.

  $$f(x) = 150x \qquad g(x) = 1500, \quad 0 \le x \le 12$$

  $150x = 1500$ gir $x = 10$. Med færre enn $10$ personer er prisen per person billigst. Med nøyaktig $10$ personer koster begge $1500$ kr. Med $11$ eller $12$ personer er fastprisen billigst. Med $13$ personer gjelder ikke fastpristilbudet.

  Vanlig feil: å skrive $g(x) = 1500x$. Det betyr $1500$ kr per person. En annen feil er å glemme grensen og tegne den vannrette linjen videre.
- Skriv konklusjonen med ord: «For færre enn 40 elever er tilbud 1 billigst …»

  Et svar i en modelleringsoppgave er ikke ferdig før du har forklart det med ord. Sensor vil se at du kan bruke matematikken til å ta et valg.

  Slik skriver du konklusjonen:

  1. Finn alle skjæringspunktene.
  2. Sjekk hvilket tilbud som er billigst i hvert område, for eksempel ved å sette inn en verdi.
  3. Skriv én setning for hvert område.
  4. Si hva som skjer akkurat i skjæringspunktene.

  Eksempel med sykkelutleiene: sjekk $x = 1$. A koster $160$ kr og B koster $70$ kr, så B er billigst før skjæringspunktet. Konklusjon: «Leier du kortere enn $4$ timer, er B billigst. Leier du lenger enn $4$ timer, er A billigst. Ved nøyaktig $4$ timer koster begge $280$ kr.»

  Vanlig feil: å bare skrive skjæringspunktet $(4, 280)$ og stoppe der.
- Eksponentielle tilbud starter lavt, men kan gå forbi alle de lineære tilbudene.

  Et eksponentielt tilbud kan starte svært lavt. Men når beløpet ganges med det samme tallet hver gang, blir økningene større og større. Til slutt går det forbi alle lineære tilbud, som bare øker med like mye hver gang.

  Om det rekker å gå forbi, avhenger av hvor lenge tilbudet varer. Derfor må du alltid se på hvilke verdier av $x$ som gjelder.

  Eksempel: tilbud A gir $500$ kr per dag, $A(x) = 500x$. Tilbud B gir $2^x$ kr totalt etter $x$ dager. Etter $10$ dager gir A $5000$ kr og B bare $1024$ kr. Etter $12$ dager gir A $6000$ kr og B $4096$ kr. Etter $13$ dager gir A $6500$ kr og B $8192$ kr. Nå har B gått forbi.

  Varer jobben bare $10$ dager, er A best. Varer den $13$ dager eller mer, er B best.

  Vanlig feil: å avvise det eksponentielle tilbudet fordi det starter lavt, eller å tro at det alltid vinner uten å sjekke hvor lenge tilbudet varer.

## Eksamensoppgaver
### eksamen-1: Tre tilbud på buss til klassetur
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_25

#### a)
10. trinn skal på tur og har fått tre tilbud på buss:

- Tilbud 1: 120 kroner per elev
- Tilbud 2: 2 400 kroner i fast pris pluss 60 kroner per elev
- Tilbud 3: 5 400 kroner for inntil 70 elever

Lag funksjonsuttrykk for de tre tilbudene, og tegn dem i samme koordinatsystem for 0 til 70 elever.

##### Hint
La $x$ være antall elever. Tilbud 3 koster det samme uansett antall elever.

##### Løsning
$$T_1(x) = 120x, \qquad T_2(x) = 60x + 2400, \qquad T_3(x) = 5400, \qquad 0 \leq x \leq 70$$
$T_1$ er en rett linje gjennom origo, $T_2$ en slakere linje som starter i 2 400, og $T_3$ en vannrett linje i høyden 5 400.

#### b)
Sammenlign tilbudene, og finn ut når klassen bør velge hvert av dem.

##### Hint
Finn skjæringspunktene: når er $T_1 = T_2$, og når er $T_2 = T_3$?

##### Løsning
$$120x = 60x + 2400 \;\Rightarrow\; x = 40, \qquad 60x + 2400 = 5400 \;\Rightarrow\; x = 50$$
- Under 40 elever er tilbud 1 billigst.
- Mellom 40 og 50 elever er tilbud 2 billigst.
- Over 50 elever (opp til 70) er tilbud 3 billigst.

Ved nøyaktig 40 elever koster tilbud 1 og 2 det samme, og ved 50 elever koster tilbud 2 og 3 det samme.

### eksamen-2: Tre lønnstilbud
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 2
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del2.pdf
- side: 5
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_26

#### a)
Amir skal hjelpe til på en gård. Han får betalt for høyst 10 timer og kan velge mellom tre lønnstilbud:

- Tilbud 1: 175 kroner per time
- Tilbud 2: 900 kroner for å møte opp, pluss 50 kroner per time
- Tilbud 3: 2 kroner for å møte opp, og beløpet dobles for hver time han jobber

Lag funksjonsuttrykk for tilbudene, og tegn dem i samme koordinatsystem.

##### Hint
Tilbud 3 er eksponentielt: etter $x$ timer er beløpet $2 \cdot 2^x$.

##### Løsning
$$T_1(x) = 175x, \qquad T_2(x) = 50x + 900, \qquad T_3(x) = 2 \cdot 2^x, \qquad 0 \leq x \leq 10$$
$T_1$ og $T_2$ er rette linjer. $T_3$ ligger nesten langs $x$-aksen de første timene og stiger svært bratt til slutt.

#### b)
Sammenlign tilbudene. Hvor mange timer må Amir jobbe for at hvert av tilbudene skal lønne seg best?

##### Hint
Finn skjæringspunktet mellom $T_1$ og $T_2$ ved regning. Lag en tabell for $x = 7, 8, 9, 10$ for å sammenligne med $T_3$.

##### Løsning
$$175x = 50x + 900 \;\Rightarrow\; 125x = 900 \;\Rightarrow\; x = 7{,}2$$

| Timer | $T_1$ | $T_2$ | $T_3$ |
|---|---|---|---|
| 7 | 1225 | 1250 | 256 |
| 8 | 1400 | 1300 | 512 |
| 9 | 1575 | 1350 | 1024 |
| 10 | 1750 | 1400 | 2048 |

- Jobber Amir 7 timer eller mindre, lønner tilbud 2 seg best.
- Jobber han 8 eller 9 timer, lønner tilbud 1 seg best.
- Jobber han alle 10 timene, lønner tilbud 3 seg best, med 2 048 kroner.

Tilbud 3 er et sjansespill: blir jobben ferdig etter 9 timer, får han bare 1 024 kroner.

## Øvingsoppgaver
### oving-1: Taxipris
- nivå: lett

#### a)
En taxi koster 85 kroner i startpris og 16 kroner per kilometer. Lag en modell for prisen, og finn prisen for en tur på 12 km.

##### Hint
Startprisen er konstantleddet, og prisen per kilometer er stigningstallet.

##### Løsning
$$f(x) = 16x + 85, \qquad f(12) = 16 \cdot 12 + 85 = 277$$
En tur på 12 km koster 277 kroner.

### oving-2: Modell fra en tabell
- nivå: middels

#### a)
Temperaturen i en ovn blir målt annenhver minutt etter at den er slått på:

| Minutter | 0 | 2 | 4 | 6 |
|---|---|---|---|---|
| Grader | 20 | 50 | 80 | 110 |

Lag en lineær modell for temperaturen, og finn når ovnen er 200 grader ifølge modellen.

##### Hint
Hvor mye stiger temperaturen per minutt? Hva er temperaturen ved start?

##### Løsning
Temperaturen stiger med 30 grader på 2 minutter, altså 15 grader per minutt:
$$T(x) = 15x + 20$$
$$15x + 20 = 200 \quad\Rightarrow\quad x = 12$$
Ifølge modellen er ovnen 200 grader etter 12 minutter.

#### b)
Hvorfor kan ikke modellen brukes for alle verdier av $x$?

##### Hint
Hva skjer når ovnen når temperaturen den er stilt inn på?

##### Løsning
Når ovnen når innstilt temperatur, slutter den å varme opp, og temperaturen holder seg omtrent konstant. Modellen gjelder bare fra $x = 0$ til ovnen er varm, ikke for alle $x$.

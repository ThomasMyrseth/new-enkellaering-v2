---
tittel: Likningssett med innsetting og addisjon
rekkefølge: 2
---
Et likningssett er to likninger med to ukjente som skal gjelde samtidig. Vi løser det ved å fjerne den ene ukjente, enten ved innsetting eller ved å legge sammen eller trekke fra likningene.

## Regler
- **Likningssett med to ukjente**: $$\begin{cases} a_1 x + b_1 y = c_1 \\ a_2 x + b_2 y = c_2 \end{cases}$$

  Et likningssett er to likninger med de samme to ukjente, $x$ og $y$. Tallene $a_1$, $b_1$, $a_2$ og $b_2$ står foran de ukjente og kalles koeffisienter. $c_1$ og $c_2$ er tallene på høyre side. Begge likningene skal gjelde samtidig.

  Én likning alene har mange løsninger. $x + y = 10$ passer for eksempel med $(1, 9)$, $(2, 8)$ og $(7, 3)$. Den andre likningen plukker ut det ene paret som passer i begge.

  Eksempel:

  $$\begin{cases} x + y = 10 \\ x - y = 4 \end{cases}$$

  Løsningen er $x = 7$ og $y = 3$. Sjekk: $7 + 3 = 10$ og $7 - 3 = 4$.

  Du kan løse et likningssett ved innsetting, ved addisjon eller grafisk.

  Vanlig feil: å finne et par som passer i den ene likningen, men ikke i den andre.
- **Innsettingsmetoden** (løs den ene likningen for $y$ og sett inn i den andre): $$x + y = c_1 \;\Rightarrow\; y = c_1 - x$$

  I innsettingsmetoden løser du den ene likningen for én av de ukjente. Så setter du uttrykket inn i den andre likningen. Da har den andre likningen bare én ukjent, og den kan du løse som vanlig.

  Metoden passer best når en av de ukjente står alene, uten tall foran.

  Slik gjør du det:

  1. Løs en av likningene for $y$, for eksempel $y = 9 - x$.
  2. Sett uttrykket inn for $y$ i den andre likningen. Bruk parentes.
  3. Løs likningen for $x$.
  4. Sett $x$ inn i uttrykket for $y$.

  Eksempel: $x + y = 9$ og $2x + 3y = 22$. Fra den første er $y = 9 - x$.

  $$2x + 3(9 - x) = 22 \quad\Rightarrow\quad 2x + 27 - 3x = 22 \quad\Rightarrow\quad x = 5$$

  Da er $y = 9 - 5 = 4$. Sjekk: $2 \cdot 5 + 3 \cdot 4 = 22$.

  Vanlig feil: å glemme parentesen rundt $9 - x$. Da ganges bare $9$ med $3$.
- **Addisjonsmetoden** (samme koeffisient foran $y$ i begge likningene): $$(a_1 - a_2)x = c_1 - c_2$$

  I addisjonsmetoden fjerner du en ukjent ved å trekke den ene likningen fra den andre. Står det like mye $y$ i begge likningene, forsvinner $y$ når du trekker fra. Da står du igjen med en likning med bare $x$.

  Har $y$ motsatt fortegn i de to likningene, legger du dem sammen i stedet.

  Eksempel: $3x + 2y = 16$ og $x + 2y = 8$. Trekk den andre fra den første:

  $$(3x + 2y) - (x + 2y) = 16 - 8 \quad\Rightarrow\quad 2x = 8 \quad\Rightarrow\quad x = 4$$

  Sett inn: $4 + 2y = 8$, så $y = 2$. Sjekk: $3 \cdot 4 + 2 \cdot 2 = 16$.

  Er tallene foran $y$ ulike, ganger du først en av likningene. I $2x + y = 7$ og $x + 3y = 11$ ganger du den første med $3$ og får $6x + 3y = 21$. Trekk fra den andre: $5x = 10$, så $x = 2$ og $y = 3$.

  Vanlig feil: å trekke fra på bare én side, eller å gjøre fortegnsfeil når du trekker fra et negativt ledd.

## Nøkkelpunkter
- Definer de ukjente med ord, for eksempel «$x$ er prisen for én toast i kroner».

  Før du lager likningene, skriver du hva $x$ og $y$ står for. Skriv det med ord og enhet. Da blandes ikke størrelsene sammen, og likningene blir lettere å sette opp. Svaret blir også tydeligere til slutt.

  Slik gjør du det:

  1. Finn de to størrelsene oppgaven spør etter.
  2. Skriv for eksempel: «La $x$ være prisen for én brus i kroner, og $y$ prisen for én bolle i kroner.»
  3. Bruk de samme bokstavene og den samme betydningen hele veien.

  Eksempel: oppgaven sier at $2$ brus og $3$ boller koster $105$ kr. Med definisjonen over blir likningen $2x + 3y = 105$.

  Vanlig feil: å skrive «$x$ = brus». Det er uklart om $x$ er antall brus eller prisen for én brus. Det gir ofte feil likninger.
- Når to handlekurver bare skiller seg i én vare, gir differansen i pris prisen på den varen. Det er addisjonsmetoden i praksis.

  Når to handlekurver har like mye av alle varer unntatt én, skyldes prisforskjellen bare den ene varen. Da finner du prisen på varen ved å trekke den ene summen fra den andre. Det er akkurat det addisjonsmetoden gjør.

  Slik gjør du det:

  1. Finn varen som det er ulikt antall av.
  2. Trekk den billigste kurven fra den dyreste. Forskjellen i pris skyldes den ekstra mengden av varen.
  3. Del på forskjellen i antall for å finne prisen per stykk.
  4. Sett prisen inn i en av kurvene for å finne prisen på den andre varen.

  Eksempel: $2$ boller og $3$ brus koster $105$ kr. $2$ boller og $4$ brus koster $130$ kr. Forskjellen er én brus, som koster $130 - 105 = 25$ kr. Da koster $2$ boller $105 - 3 \cdot 25 = 30$ kr, og én bolle koster $15$ kr.

  Sjekk: $2 \cdot 15 + 4 \cdot 25 = 130$.

  Dette er raskt å regne i hodet, og det passer godt på del 1.
- Antall og pris: én likning for antallet varer og én for beløpet.

  Mange oppgaver handler om antall varer og hva de kostet til sammen. Da lager du to likninger av ulike typer. Den ene teller antall. Den andre regner ut beløpet. Her står $x$ og $y$ for antall, ikke for pris.

  Slik gjør du det:

  1. La $x$ og $y$ være antall av hver vare.
  2. Antall: $x + y = \text{totalt antall}$.
  3. Beløp: $\text{pris} \cdot x + \text{pris} \cdot y = \text{totalt beløp}$.

  Eksempel: det ble solgt $200$ konsertbilletter for til sammen $24\,400$ kr. Voksenbilletten kostet $150$ kr og barnebilletten $80$ kr. La $x$ være antall voksenbilletter og $y$ antall barnebilletter.

  $$\begin{cases} x + y = 200 \\ 150x + 80y = 24\,400 \end{cases}$$

  Innsetting med $y = 200 - x$ gir $70x + 16\,000 = 24\,400$, altså $x = 120$ og $y = 80$.

  Vanlig feil: å blande antall og kroner i samme likning, for eksempel $x + y = 24\,400$.
- Sett prøve i begge de opprinnelige likningene.

  En løsning av et likningssett må passe i begge likningene. Et feil svar kan godt passe i den ene ved et tilfelle. Derfor setter du prøve i begge, og du bruker likningene slik de var før du begynte å regne.

  Slik gjør du det:

  1. Sett $x$ og $y$ inn i den første opprinnelige likningen. Sjekk at sidene er like.
  2. Gjør det samme i den andre.

  Eksempel: $x + y = 9$ og $2x + 3y = 22$. Svaret $x = 6$ og $y = 3$ passer i den første, fordi $6 + 3 = 9$. Men i den andre får du $12 + 9 = 21$, ikke $22$. Svaret er feil. Det riktige svaret $x = 5$ og $y = 4$ gir $9$ og $22$.

  Vanlig feil: å sette prøve bare i likningen du brukte sist. Den stemmer nesten alltid, fordi du regnet ut svaret fra den.
- På del 2 kan du løse likningssettet med CAS i GeoGebra, men du må vise hvilke likninger du har laget.

  På del 2 kan du la CAS i GeoGebra løse likningssettet. Men sensor må se at du har forstått oppgaven. Derfor må du vise hvilke likninger du har laget, og hva $x$ og $y$ står for.

  Slik gjør du det:

  1. Definer $x$ og $y$ med ord.
  2. Skriv opp de to likningene.
  3. Skriv i CAS: `Løs({x + y = 200, 150x + 80y = 24400}, {x, y})`.
  4. Skriv svaret med ord.

  Eksempel: kommandoen over gir $x = 120$ og $y = 80$. Svar: det ble solgt $120$ voksenbilletter og $80$ barnebilletter.

  Vanlig feil: å bare vise CAS-linjen med svaret uten å forklare hvor likningene kommer fra. Da mangler framgangsmåten, og det kan koste poeng selv om svaret er riktig.

## Eksamensoppgaver
### eksamen-1: Finn prisen fra to dagers salg
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 5
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_25
- regel: addisjonsmetoden

#### a)
En kiosk selger toast og smoothies. På mandag selger kiosken 25 toast og 30 smoothies for til sammen 2 150 kroner. På tirsdag selger den 15 toast og 30 smoothies for til sammen 1 650 kroner. Prisene er de samme begge dagene.

Hvor mye koster én smoothie?

##### Hint
Antall smoothies er det samme begge dagene. Hva skyldes forskjellen i inntekt?

##### Løsning
La $x$ være prisen for én toast og $y$ prisen for én smoothie.
$$\begin{cases} 25x + 30y = 2150 \\ 15x + 30y = 1650 \end{cases}$$
Trekker vi den andre likningen fra den første, får vi
$$10x = 500 \quad\Rightarrow\quad x = 50$$
$$25 \cdot 50 + 30y = 2150 \quad\Rightarrow\quad 30y = 900 \quad\Rightarrow\quad y = 30$$
Én smoothie koster 30 kroner.

##### Svar
[smoothie (kr)] tall: 30

### eksamen-2: Lag et likningssett for salg på kafé
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 2
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del2.pdf
- side: 6
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_26
- regel: likningssett-med-to-ukjente, innsettingsmetoden

#### a)
På en skolekafé solgte 10B til sammen 148 vafler og kopper kaffe for 3 040 kroner. En vaffel kostet 25 kroner og en kopp kaffe 15 kroner.

Lag et likningssett, og finn ut hvor mange vafler og hvor mange kopper kaffe klassen solgte.

##### Hint
La $x$ være antall vafler og $y$ antall kopper kaffe. Lag én likning for antallet og én for beløpet.

##### Løsning
$$\begin{cases} x + y = 148 \\ 25x + 15y = 3040 \end{cases}$$
Fra den første likningen er $y = 148 - x$. Innsatt i den andre:
$$25x + 15(148 - x) = 3040 \quad\Rightarrow\quad 10x + 2220 = 3040 \quad\Rightarrow\quad x = 82$$
$$y = 148 - 82 = 66$$
Klassen solgte 82 vafler og 66 kopper kaffe. Prøve: $82 \cdot 25 + 66 \cdot 15 = 2050 + 990 = 3040$.

##### Svar
[vafler] tall: 82
[kopper kaffe] tall: 66

## Øvingsoppgaver
### oving-3: Løs ved innsetting
- nivå: middels
- regel: innsettingsmetoden

#### a)
Løs likningssettet $$\begin{cases} y = 2x - 1 \\ 3x + 2y = 12 \end{cases}$$

##### Hint
Sett uttrykket for $y$ fra den første likningen inn i den andre.

##### Løsning
$$3x + 2(2x - 1) = 12 \quad\Rightarrow\quad 7x - 2 = 12 \quad\Rightarrow\quad x = 2$$
$$y = 2 \cdot 2 - 1 = 3$$
Løsningen er $x = 2$ og $y = 3$.

##### Svar
[x] tall: 2
[y] tall: 3

### oving-4: Kinobilletter
- nivå: vanskelig
- regel: likningssett-med-to-ukjente, innsettingsmetoden

#### a)
To voksne og tre barn betaler til sammen 590 kroner for kinobilletter. Tre voksne og ett barn betaler 570 kroner. Hva koster en voksenbillett og en barnebillett?

##### Hint
Her har ingen av de ukjente samme koeffisient i begge likningene. Løs den andre likningen for barneprisen og sett inn i den første.

##### Løsning
La $v$ være prisen for en voksenbillett og $b$ for en barnebillett.
$$\begin{cases} 2v + 3b = 590 \\ 3v + b = 570 \end{cases}$$
Fra den andre likningen er $b = 570 - 3v$. Innsatt i den første:
$$2v + 3(570 - 3v) = 590 \quad\Rightarrow\quad -7v + 1710 = 590 \quad\Rightarrow\quad v = 160$$
$$b = 570 - 3 \cdot 160 = 90$$
En voksenbillett koster 160 kroner og en barnebillett 90 kroner.

##### Svar
[voksenbillett (kr)] tall: 160
[barnebillett (kr)] tall: 90

## Flervalg
### flervalg-1
- regel: likningssett-med-to-ukjente

Hvilket tallpar er løsningen av likningssettet $x + y = 10$ og $x - y = 4$?

- [x] $x = 7$ og $y = 3$
  Riktig. $7 + 3 = 10$ og $7 - 3 = 4$. Paret passer i begge likningene.
- [ ] $x = 6$ og $y = 4$
  $6 + 4 = 10$ stemmer, men $6 - 4 = 2$, ikke $4$. Paret må passe i begge likningene.
- [ ] $x = 5$ og $y = 1$
  $5 - 1 = 4$ stemmer, men $5 + 1 = 6$, ikke $10$.
- [ ] $x = 3$ og $y = 7$
  Du har byttet om $x$ og $y$. $3 - 7 = -4$, ikke $4$.

### flervalg-2
- regel: innsettingsmetoden

Likningssettet er $x + y = 9$ og $2x + 3y = 22$. Fra den første likningen er $y = 9 - x$. Hva blir $x$?

- [x] $x = 5$
  Riktig. $2x + 3(9 - x) = 22$ gir $2x + 27 - 3x = 22$, altså $-x = -5$ og $x = 5$.
- [ ] $x = -5$
  Du har glemt parentesen og skrevet $2x + 3 \cdot 9 - x$. Da ganges bare $9$ med $3$. Riktig er $3(9 - x) = 27 - 3x$.
- [ ] $x = -1$
  Du har skrevet $27 + 3x$. Minus inne i parentesen gir $3 \cdot (-x) = -3x$.
- [ ] $x = 4$
  $4$ er verdien av $y$. Når $x = 5$, er $y = 9 - 5 = 4$.

### flervalg-3
- regel: innsettingsmetoden

Likningssettet er $y = 2x + 1$ og $x + y = 13$. Hva blir $y$?

- [x] $y = 9$
  Riktig. $x + (2x + 1) = 13$ gir $3x = 12$ og $x = 4$. Da er $y = 2 \cdot 4 + 1 = 9$. Sjekk: $4 + 9 = 13$.
- [ ] $y = 4$
  $4$ er $x$. Sett $x = 4$ inn i $y = 2x + 1$ for å finne $y$.
- [ ] $y = 13$
  $13$ er summen $x + y$. Du må løse likningssettet for å finne $y$.
- [ ] $y = 8$
  Du har glemt $+1$ når du regnet ut $y$. $y = 2 \cdot 4 + 1 = 9$.

### flervalg-4
- regel: addisjonsmetoden

Løs likningssettet $5x + 2y = 26$ og $2x + 2y = 14$. Hva blir $x$?

- [x] $x = 4$
  Riktig. Trekk den andre likningen fra den første: $3x = 12$, så $x = 4$. Da er $2y = 14 - 8 = 6$ og $y = 3$.
- [ ] $x = 12$
  Du har glemt å dele på $3$ til slutt. $3x = 12$ gir $x = 4$.
- [ ] $x = 8{,}67$
  Du har trukket fra bare på venstre side og fått $3x = 26$. Trekk fra på begge sider: $26 - 14 = 12$.
- [ ] $x = 3$
  $3$ er verdien av $y$. Spørsmålet gjelder $x$.

### flervalg-5
- regel: addisjonsmetoden

Løs likningssettet $x + y = 11$ og $2x - y = 7$. Hva blir $x$?

- [x] $x = 6$
  Riktig. $y$ har motsatt fortegn, så du legger likningene sammen: $3x = 18$ og $x = 6$. Da er $y = 5$.
- [ ] $x = 18$
  Du har glemt å dele på $3$. $3x = 18$ gir $x = 6$.
- [ ] $x = 5$
  $5$ er verdien av $y$. $x + y = 11$ gir $y = 11 - 6 = 5$.
- [ ] $x = 4$
  Du har trukket fra i stedet for å legge sammen og bare sett på høyre side: $11 - 7 = 4$. Når $y$ har motsatt fortegn, legger du likningene sammen.

### flervalg-6
- regel: addisjonsmetoden

$3$ epler og $2$ bananer koster $34$ kr. $3$ epler og $4$ bananer koster $50$ kr. Hva koster én banan?

- [x] $8$ kr
  Riktig. Kurvene skiller seg bare i $2$ bananer, og prisforskjellen er $50 - 34 = 16$ kr. Én banan koster $\frac{16}{2} = 8$ kr.
- [ ] $16$ kr
  $16$ kr er prisen for de $2$ ekstra bananene. Del på $2$ for å få prisen for én.
- [ ] $6$ kr
  $6$ kr er prisen for ett eple: $3$ epler koster $34 - 2 \cdot 8 = 18$ kr.
- [ ] $12{,}5$ kr
  Du har delt $50$ på $4$ og glemt at eplene også koster noe. Trekk den ene kurven fra den andre.

### flervalg-7
- regel: likningssett-med-to-ukjente

Det ble solgt $200$ billetter for til sammen $24\,400$ kr. En voksenbillett kostet $150$ kr og en barnebillett $80$ kr. La $x$ være antall voksenbilletter og $y$ antall barnebilletter. Hvilket likningssett passer?

- [x] $x + y = 200$ og $150x + 80y = 24\,400$
  Riktig. Den ene likningen teller billettene, og den andre regner ut beløpet. Løsningen er $x = 120$ og $y = 80$.
- [ ] $x + y = 24\,400$ og $150x + 80y = 200$
  Du har blandet antall og kroner. $x + y$ er antall billetter, så den skal være $200$.
- [ ] $x + y = 200$ og $80x + 150y = 24\,400$
  Prisene står på feil plass. $x$ er antall voksenbilletter, og de koster $150$ kr, så det skal stå $150x$.
- [ ] $150x + 80y = 24\,400$ og $x - y = 200$
  Antall billetter er summen $x + y$, ikke differansen.

---
tittel: Likningssystemer
rekkefølge: 2
---
Et likningssystem er to likninger med to ukjente som skal stemme samtidig. Løsningen er et tallpar, og grafisk er det skjæringspunktet mellom to linjer.

## Regler
- **Innsettingsmetoden**: løs den ene likningen for én ukjent og sett uttrykket inn i den andre, for eksempel $$y = 7 - 2x \quad\Rightarrow\quad 3x - (7 - 2x) = 8$$

  Med to ukjente kan du ikke løse én likning alene. Innsettingsmetoden gjør systemet om til én likning med én ukjent. Du løser den ene likningen for $y$ eller $x$. Så setter du uttrykket inn i den andre likningen. Da er bare én ukjent igjen.

  Metoden passer best når en av likningene allerede er løst for en ukjent, eller lett kan bli det.

  Eksempel: løs systemet $y = 2x + 1$ og $3x + y = 21$. Sett $2x + 1$ inn for $y$ i den andre likningen:

  $$3x + (2x + 1) = 21 \quad\Rightarrow\quad 5x = 20 \quad\Rightarrow\quad x = 4$$

  Sett $x = 4$ inn i den første: $y = 2 \cdot 4 + 1 = 9$. Løsningen er $x = 4$ og $y = 9$.

  Vanlig feil: å glemme parentesen når det står minus foran. I $3x - (7 - 2x)$ blir det $3x - 7 + 2x$, ikke $3x - 7 - 2x$.
- **Addisjonsmetoden** (koeffisientene foran én ukjent er motsatte tall): $$\begin{aligned} 2x + y &= 7 \\ 3x - y &= 8 \end{aligned} \quad\Rightarrow\quad 5x = 15$$

  Når du legger sammen to likninger, legger du til det samme på begge sider. Venstre side legges til venstre side, og høyre side til høyre side. Er tallene foran den ene ukjente motsatte tall, som $+2y$ og $-2y$, blir summen null. Da forsvinner den ukjente.

  Er tallene ikke motsatte, kan du først gange en av likningene med et tall som gjør dem motsatte.

  Eksempel: løs systemet $x + 2y = 11$ og $3x - 2y = 1$. Legg sammen likningene:

  $$4x = 12 \quad\Rightarrow\quad x = 3$$

  Sett inn i den første: $3 + 2y = 11$, så $2y = 8$ og $y = 4$.

  Kontroller i den andre: $3 \cdot 3 - 2 \cdot 4 = 1$. Det stemmer.

  Vanlig feil: å stoppe når du har funnet $x$. Løsningen er et tallpar, så du må også finne $y$.
- **Grafisk løsning**: skriv begge likningene på formen $y = ax + b$. Løsningen er skjæringspunktet $$(x, y)$$

  Hver likning med to ukjente er en rett linje i koordinatsystemet. Alle punktene på linjen passer i den likningen. Skjæringspunktet ligger på begge linjene, og passer derfor i begge likningene. Det er løsningen av systemet.

  Slik gjør du det:
  1. Løs hver likning for $y$, slik at du får $y = ax + b$.
  2. Tegn begge linjene.
  3. Les av koordinatene til skjæringspunktet.

  Eksempel: $x + y = 6$ og $y - x = 2$ gir $y = -x + 6$ og $y = x + 2$. Linjene skjærer hverandre i $(2, 4)$. Løsningen er $x = 2$ og $y = 4$. Kontroller: $2 + 4 = 6$ og $4 - 2 = 2$.

  Er linjene parallelle, skjærer de aldri hverandre. Da har systemet ingen løsning.

  Vanlig feil: å oppgi bare $x$-verdien. Svaret skal ha både $x$ og $y$.

## Nøkkelpunkter
- Sett prøve i begge likningene, ikke bare i den ene.

  Hver likning for seg har uendelig mange løsninger. Det er bare ett tallpar som passer i begge. Et feil tallpar kan godt passe i den ene likningen. Prøver du bare i den ene, kan du derfor tro at et feil svar er riktig.

  Slik gjør du det:
  1. Sett $x$ og $y$ inn i den første likningen, og sjekk at begge sidene blir like.
  2. Gjør det samme i den andre likningen.
  3. Stemmer det bare i den ene, har du gjort en feil.

  Eksempel: systemet $x + 2y = 11$ og $3x - 2y = 1$. Tallparet $(5, 3)$ gir $5 + 6 = 11$ i den første likningen. Det stemmer. Men i den andre gir det $15 - 6 = 9$, og det er ikke 1. Tallparet er feil.

  Det riktige tallparet $(3, 4)$ gir $3 + 8 = 11$ og $9 - 8 = 1$. Det stemmer i begge.

  Vanlig feil: å sette prøve i likningen du brukte til å finne den siste ukjente. Den stemmer nesten alltid, uansett.
- I tekstoppgaver: la $x$ og $y$ stå for hver sin ukjente, og skriv det ned.

  Når to ting er ukjente, trenger du to bokstaver. Skriv nøyaktig hva hver bokstav står for, med enhet. Da er det lett å sette opp likningene og å tolke svaret. Hver opplysning i teksten blir som regel én likning.

  Slik gjør du det:
  1. Skriv «La $x$ være … og $y$ være …».
  2. Gjør hver opplysning om til en likning.
  3. Løs systemet med en metode du velger.
  4. Svar med en setning, og sett prøve i teksten.

  Eksempel: to kaffe og tre boller koster 135 kroner. Én kaffe og to boller koster 80 kroner. La $x$ være prisen for en kaffe og $y$ prisen for en bolle, i kroner:

  $$2x + 3y = 135 \qquad x + 2y = 80$$

  Den andre gir $x = 80 - 2y$. Innsatt i den første gir det $160 - y = 135$, så $y = 25$ og $x = 30$. En kaffe koster 30 kroner, og en bolle koster 25 kroner.

  Vanlig feil: å blande hva $x$ og $y$ står for midt i oppgaven.
- «Store sekker veier 7 kg mer enn små» gir $y = x + 7$. Da kan du bruke innsetting med én gang.

  Når teksten sier at én ting er et visst antall mer enn en annen, kan du skrive det som en likning med én gang. Den ene ukjente er da uttrykt ved den andre. Derfor passer innsettingsmetoden perfekt. Ofte trenger du ikke engang $y$, du kan skrive $x + 7$ direkte.

  Slik gjør du det:
  1. La $x$ være vekten av en liten sekk i kg.
  2. En stor sekk veier da $x + 7$ kg.
  3. Sett opp likningen for den samlede vekten, og løs den.

  Eksempel: fire små og tre store sekker veier til sammen 91 kg.

  $$4x + 3(x + 7) = 91 \quad\Rightarrow\quad 7x + 21 = 91 \quad\Rightarrow\quad x = 10$$

  En liten sekk veier 10 kg, og en stor sekk veier 17 kg. Prøve: $4 \cdot 10 + 3 \cdot 17 = 91$.

  Vanlig feil: å snu sammenhengen og skrive $x = y + 7$. Test med tall: veier en liten sekk 10 kg, skal en stor veie 17 kg.
- Grafisk løsning på del 1: finn to punkter på hver linje, for eksempel skjæringen med $y$-aksen og ett punkt til.

  En rett linje er bestemt av to punkter. På del 1 har du ikke graftegner, så du må finne to punkter på hver linje og tegne linjene selv. Skjæringen med $y$-aksen er lett å finne, fordi den er konstantleddet $b$.

  Slik gjør du det:
  1. Skriv hver likning på formen $y = ax + b$.
  2. Første punkt: $(0, b)$.
  3. Andre punkt: velg en $x$-verdi, for eksempel 3, og regn ut $y$.
  4. Tegn linjene med linjal, og les av skjæringspunktet.
  5. Kontroller ved å sette inn i begge likningene.

  Eksempel: $y = 2x - 1$ går gjennom $(0, -1)$ og $(3, 5)$. $y = -x + 5$ går gjennom $(0, 5)$ og $(3, 2)$. Linjene skjærer hverandre i $(2, 3)$. Kontroller: $2 \cdot 2 - 1 = 3$ og $-2 + 5 = 3$.

  Tips: velg $x$-verdier som gir hele tall for $y$. Det gjør tegningen mer nøyaktig.
- På del 2 kan du bruke CAS eller verktøyet «Skjæring» i GeoGebra. Dokumenter hva du gjør.

  På del 2 har du digitale verktøy. Da kan GeoGebra løse systemet for deg. Sensor må likevel se hva du har gjort. Derfor må du dokumentere framgangsmåten, for eksempel med et skjermbilde eller ved å skrive hva du skrev inn.

  Slik gjør du det i GeoGebra:
  1. CAS: skriv begge likningene i en liste, for eksempel `Løs({x + y = 120, 50x + 80y = 7500}, {x, y})`.
  2. Eller grafisk: skriv inn begge likningene i algebrafeltet, og bruk `Skjæring` for å finne skjæringspunktet.
  3. Lim inn et skjermbilde, og skriv svaret med ord.

  Eksempel: det ble solgt 120 billetter, barnebilletter til 50 kroner og voksenbilletter til 80 kroner. Salget ga 7 500 kroner. La $x$ være antall barnebilletter og $y$ antall voksenbilletter. CAS gir $x = 70$ og $y = 50$. Kontroller: $70 \cdot 50 + 50 \cdot 80 = 3500 + 4000 = 7500$.

  Vanlig feil: å bare skrive svaret uten å vise hvordan du fikk det.

## Eksamensoppgaver
### eksamen-2: Løs ved regning og grafisk
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 11
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: addisjonsmetoden, grafisk-losning

#### a)
Løs likningssystemet ved regning.
$$\begin{aligned} 2x + y &= 7 \\ 3x - y &= 8 \end{aligned}$$

##### Hint
Legg sammen likningene. Da forsvinner $y$.

##### Løsning
$$5x = 15 \quad\Rightarrow\quad x = 3$$
Satt inn i den første: $2 \cdot 3 + y = 7$, så $y = 1$.

Løsningen er $x = 3$ og $y = 1$.

##### Svar
[x] tall: 3
[y] tall: 1

#### b)
Løs likningssystemet grafisk.

##### Hint
Skriv likningene som $y = -2x + 7$ og $y = 3x - 8$, og tegn begge linjene.

##### Løsning
Linjen $y = -2x + 7$ går gjennom $(0, 7)$ og $(3, 1)$. Linjen $y = 3x - 8$ går gjennom $(0, -8)$ og $(3, 1)$. Linjene skjærer hverandre i $(3, 1)$, så $x = 3$ og $y = 1$.

### eksamen-3: Små og store kasser
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING
- regel: innsettingsmetoden

#### a)
Emil har tre små og to store kasser. Til sammen veier de 41 kg. En stor kasse veier 8 kg mer enn en liten. Hvor mye veier en liten og en stor kasse?

##### Hint
La $x$ være vekten av en liten kasse. Da veier en stor kasse $x + 8$.

##### Løsning
$$3x + 2(x + 8) = 41 \quad\Rightarrow\quad 5x + 16 = 41 \quad\Rightarrow\quad x = 5$$
En liten kasse veier 5 kg, og en stor kasse veier 13 kg. Prøve: $3 \cdot 5 + 2 \cdot 13 = 41$.

##### Svar
[liten kasse (kg)] tall: 5
[stor kasse (kg)] tall: 13

### eksamen-4: Boller og kakao
- eksamen: 2P vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/2P_2024_V%C3%A5r_L%C3%98SNING
- regel: innsettingsmetoden

#### a)
En klasse kjøpte 20 boller og 20 kopper kakao. Til sammen betalte de 700 kroner. En kopp kakao kostet 5 kroner mer enn en bolle. Hva kostet en bolle, og hva kostet en kopp kakao?

##### Hint
La $x$ være prisen for en bolle. Skriv prisen for kakao med $x$.

##### Løsning
$$20x + 20(x + 5) = 700 \quad\Rightarrow\quad 40x + 100 = 700 \quad\Rightarrow\quad x = 15$$
En bolle kostet 15 kroner, og en kopp kakao kostet 20 kroner.

##### Svar
[bolle (kr)] tall: 15
[kakao (kr)] tall: 20

## Øvingsoppgaver
### oving-3: Kinobilletter
- nivå: middels
- regel: addisjonsmetoden

#### a)
Tre voksenbilletter og to barnebilletter koster 620 kroner. To voksenbilletter og fire barnebilletter koster 600 kroner. Hva koster hver billett?

##### Hint
La $v$ være prisen for en voksenbillett og $b$ prisen for en barnebillett. Gang den første likningen med 2, og trekk fra den andre.

##### Løsning
$$\begin{aligned} 3v + 2b &= 620 \\ 2v + 4b &= 600 \end{aligned}$$
Den første likningen ganget med 2 gir $6v + 4b = 1240$. Vi trekker fra den andre:
$$4v = 640 \quad\Rightarrow\quad v = 160$$
$$3 \cdot 160 + 2b = 620 \quad\Rightarrow\quad b = 70$$
En voksenbillett koster 160 kroner, og en barnebillett koster 70 kroner.

##### Svar
[voksenbillett (kr)] tall: 160
[barnebillett (kr)] tall: 70

## Flervalg
### flervalg-1
- regel: innsettingsmetoden

Løs likningssystemet $y = 2x + 1$ og $3x + y = 21$.

- [x] $x = 4$ og $y = 9$
  Riktig. $3x + (2x + 1) = 21$ gir $5x = 20$, så $x = 4$ og $y = 2 \cdot 4 + 1 = 9$.
- [ ] $x = 4{,}4$ og $y = 9{,}8$
  Du har lagt til 1 i stedet for å trekke fra, og fått $5x = 22$. Trekk 1 fra begge sider: $5x = 20$.
- [ ] $x = 20$ og $y = 41$
  Du har glemt å dele på 5. $5x = 20$ gir $x = 4$.
- [ ] Bare $x = 4$
  Løsningen er et tallpar. Sett $x = 4$ inn i $y = 2x + 1$ for å finne $y$ også.

### flervalg-2
- regel: innsettingsmetoden

Løs likningssystemet $y = 7 - 2x$ og $3x - y = 8$.

- [x] $x = 3$ og $y = 1$
  Riktig. $3x - (7 - 2x) = 8$ gir $3x - 7 + 2x = 8$, så $5x = 15$ og $x = 3$. Da er $y = 7 - 6 = 1$.
- [ ] $x = 15$ og $y = -23$
  Du har glemt å snu fortegnet inne i parentesen. $-(7 - 2x)$ blir $-7 + 2x$, ikke $-7 - 2x$.
- [ ] $x = 3$ og $y = 13$
  $x$ er riktig, men du har regnet $y = 7 + 2 \cdot 3$. Riktig er $y = 7 - 2 \cdot 3 = 1$.
- [ ] Bare $x = 3$
  Løsningen er et tallpar. Sett $x = 3$ inn for å finne $y$ også.

### flervalg-3
- regel: addisjonsmetoden

Løs likningssystemet $x + 2y = 11$ og $3x - 2y = 1$.

- [x] $x = 3$ og $y = 4$
  Riktig. Legg sammen likningene: $4x = 12$, så $x = 3$. Da gir $3 + 2y = 11$ at $y = 4$.
- [ ] $x = 5$ og $y = 3$
  Tallparet passer i den første likningen, men i den andre gir det $15 - 6 = 9$, ikke 1. Sett prøve i begge likningene.
- [ ] $x = 3$ og $y = 8$
  Du har glemt å dele på 2. $2y = 8$ gir $y = 4$.
- [ ] $x = 12$ og $y = -0{,}5$
  Du har glemt å dele på 4. $4x = 12$ gir $x = 3$.

### flervalg-4
- regel: addisjonsmetoden

Tre voksenbilletter og to barnebilletter koster 620 kroner. To voksenbilletter og fire barnebilletter koster 600 kroner. Hva koster billettene?

- [x] Voksen 160 kroner og barn 70 kroner
  Riktig. Gang den første likningen med 2: $6v + 4b = 1240$. Trekk fra $2v + 4b = 600$: $4v = 640$, så $v = 160$ og $b = 70$.
- [ ] Voksen 140 kroner og barn 100 kroner
  Prisene passer i den første likningen, men to voksne og fire barn blir da 680 kroner. Sett prøve i begge likningene.
- [ ] Voksen 5 kroner og barn 302,50 kroner
  Du har ganget bare venstre side med 2 og fått $6v + 4b = 620$. Gang begge sidene: $6v + 4b = 1240$.
- [ ] Voksen 70 kroner og barn 160 kroner
  Du har byttet om prisene. Skriv ned hva hver bokstav står for før du regner.

### flervalg-5
- regel: grafisk-losning

Du løser systemet $x + y = 6$ og $y - x = 2$ grafisk med linjene $y = -x + 6$ og $y = x + 2$. Hva er løsningen?

- [x] $x = 2$ og $y = 4$
  Riktig. Linjene skjærer hverandre i $(2, 4)$. Kontroll: $2 + 4 = 6$ og $4 - 2 = 2$.
- [ ] $x = 4$ og $y = 2$
  Du har byttet om koordinatene. Den første koordinaten er $x$. Kontroll: $2 - 4 = -2$, ikke 2.
- [ ] $x = 0$ og $y = 6$
  $(0, 6)$ er der den ene linjen skjærer $y$-aksen. Løsningen er der de to linjene skjærer hverandre.
- [ ] Bare $x = 2$
  Svaret skal ha både $x$ og $y$. Les av begge koordinatene til skjæringspunktet.

### flervalg-6
- regel: grafisk-losning

Hvor mange løsninger har systemet $y = 2x + 1$ og $y = 2x - 3$?

- [x] Ingen løsning
  Riktig. Linjene har samme stigningstall, 2, men ulike konstantledd. De er parallelle og skjærer aldri hverandre.
- [ ] Uendelig mange løsninger
  Like stigningstall og like konstantledd gir samme linje. Her er konstantleddene ulike, så linjene er parallelle.
- [ ] To løsninger, $(0, 1)$ og $(0, -3)$
  Dette er punktene der linjene skjærer $y$-aksen. Løsningen er et punkt som ligger på begge linjene.
- [ ] Én løsning, $x = -1$ og $y = -1$
  Du har fått feil fortegn da du flyttet $2x$. $2x + 1 = 2x - 3$ gir $1 = -3$, som aldri stemmer.

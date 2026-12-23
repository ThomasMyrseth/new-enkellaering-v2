---
tittel: Kvadratsetningene og faktorisering
rekkefølge: 1
video-konjugatsetningen-tredje-kvadratsetning: https://www.youtube.com/watch?v=S_B--T1bd7E
video-fullstendig-kvadrat: https://www.youtube.com/watch?v=BbsOzrotLdQ
---
Kvadratsetningene gjør om et kvadrat av en sum eller differanse til et polynom, og omvendt. Brukt baklengs er de det viktigste verktøyet for å faktorisere andregradsuttrykk.

## Regler
- **Første kvadratsetning**: $$(a + b)^2 = a^2 + 2ab + b^2$$

  Kvadratet av en sum er ikke bare summen av kvadratene. Du får også et dobbelt produkt $2ab$ i midten. Det ser du når du multipliserer ut:

  $$(a + b)^2 = (a + b)(a + b) = a^2 + ab + ba + b^2 = a^2 + 2ab + b^2$$

  Med areal: et kvadrat med side $a + b$ består av kvadratene $a^2$ og $b^2$ og to rektangler $ab$.

  Bruk setningen begge veier. Forlengs multipliserer du ut. Baklengs faktoriserer du et uttrykk der to ledd er kvadrater og det tredje er det doble produktet.

  Eksempel: $(2x + 3)^2 = (2x)^2 + 2 \cdot 2x \cdot 3 + 3^2 = 4x^2 + 12x + 9$. Baklengs:

  $$x^2 + 10x + 25 = x^2 + 2 \cdot 5 \cdot x + 5^2 = (x + 5)^2$$

  Vanlig feil: å glemme å kvadrere koeffisienten. $(2x)^2$ er $4x^2$, ikke $2x^2$.
- **Andre kvadratsetning**: $$(a - b)^2 = a^2 - 2ab + b^2$$

  Andre kvadratsetning er den første med $-b$ i stedet for $b$. Kvadratene blir positive, men det doble produktet får minus:

  $$(a - b)^2 = (a - b)(a - b) = a^2 - ab - ba + b^2 = a^2 - 2ab + b^2$$

  Det siste leddet er $+b^2$, fordi $(-b)^2 = b^2$.

  Bruk den til å multiplisere ut. Baklengs faktoriserer du uttrykk der midtleddet er negativt og de to andre leddene er kvadrater.

  Eksempel: $(x - 4)^2 = x^2 - 8x + 16$. Baklengs:

  $$9x^2 - 12x + 4 = (3x)^2 - 2 \cdot 3x \cdot 2 + 2^2 = (3x - 2)^2$$

  Vanlig feil: å skrive $(a - b)^2 = a^2 - b^2$ eller $a^2 - 2ab - b^2$. Det siste leddet er alltid positivt.
- **Konjugatsetningen (tredje kvadratsetning)**: $$(a + b)(a - b) = a^2 - b^2$$

  Produktet av en sum og en differanse av de samme to leddene er differansen av kvadratene. De to midtleddene opphever hverandre:

  $$(a + b)(a - b) = a^2 - ab + ab - b^2 = a^2 - b^2$$

  Baklengs er dette den raskeste måten å faktorisere en differanse av to kvadrater. Se etter to ledd med minus mellom, der begge leddene er kvadrater.

  Eksempel: $4x^2 - 25 = (2x)^2 - 5^2 = (2x + 5)(2x - 5)$. Setningen hjelper også i hoderegning:

  $$21 \cdot 19 = (20 + 1)(20 - 1) = 400 - 1 = 399$$

  Vanlig feil: å faktorisere en sum av kvadrater, som $x^2 + 9$, med konjugatsetningen. En sum av kvadrater kan ikke faktoriseres slik, og $x^2 + 9$ har ingen reelle nullpunkter.
- **Fullstendig kvadrat**: $$x^2 + bx = \left(x + \frac{b}{2}\right)^2 - \left(\frac{b}{2}\right)^2$$

  Du gjør om $x^2 + bx$ til et kvadrat ved å bruke halvparten av koeffisienten foran $x$. Første kvadratsetning gir

  $$\left(x + \frac{b}{2}\right)^2 = x^2 + bx + \left(\frac{b}{2}\right)^2$$

  Det er ett ledd for mye i forhold til $x^2 + bx$. Derfor trekker du fra $\left(\frac{b}{2}\right)^2$ igjen.

  Bruk metoden til å finne toppunkt eller bunnpunkt uten derivasjon, til å løse andregradslikninger og til å faktorisere.

  Eksempel: $x^2 + 6x + 2$. Halvparten av 6 er 3:

  $$x^2 + 6x + 2 = (x + 3)^2 - 9 + 2 = (x + 3)^2 - 7$$

  Siden $(x + 3)^2 \geq 0$, er den minste verdien $-7$. Den nås når $x = -3$.

  Vanlig feil: å legge til $\left(\frac{b}{2}\right)^2$ uten å trekke det fra igjen. Da har du endret uttrykket. Står det et tall foran $x^2$, må du faktorisere det ut først.

## Nøkkelpunkter
- Den vanligste feilen er $(a + b)^2 = a^2 + b^2$. Vis med et kvadrat med side $a + b$ at de to rektanglene $ab$ mangler.

  Mange tror at kvadrering virker ledd for ledd, slik som ganging med et tall. Det gjør den ikke. $(a + b)^2$ betyr $(a + b)(a + b)$, og da må hvert ledd ganges med hvert ledd.

  Slik viser du det med en figur: Tegn et kvadrat med side $a + b$. Del hver side i en bit $a$ og en bit $b$. Da får du fire deler: kvadratene $a^2$ og $b^2$ og to rektangler med areal $ab$. Skriver du bare $a^2 + b^2$, mangler de to rektanglene, altså $2ab$.

  Eksempel: $(3 + 4)^2 = 7^2 = 49$, men $3^2 + 4^2 = 9 + 16 = 25$. Forskjellen er

  $$49 - 25 = 24 = 2 \cdot 3 \cdot 4$$

  Det er nettopp de to rektanglene.

  Tips: Er du usikker på en omforming, test den med enkle tall.
- Faktoriser alltid ut felles faktor først: $2x^2 - 18 = 2(x^2 - 9) = 2(x + 3)(x - 3)$.

  Et uttrykk som $2x^2 - 18$ ligner ikke på noen kvadratsetning, fordi $2x^2$ og $18$ ikke er kvadrater. Faktoriserer du ut 2, får du $x^2 - 9$. Det er en differanse av kvadrater. En felles faktor skjuler ofte mønsteret.

  Fremgangsmåte:

  1. Finn den største faktoren som går opp i alle leddene, også en eventuell $x$.
  2. Sett den utenfor en parentes.
  3. Se etter en kvadratsetning i parentesen.

  Eksempel:

  $$3x^3 - 12x^2 + 12x = 3x(x^2 - 4x + 4) = 3x(x - 2)^2$$

  Vanlig feil: å stoppe etter første steg. $2(x^2 - 9)$ er ikke ferdig faktorisert, for parentesen kan skrives som $(x + 3)(x - 3)$.
- Sjekk en faktorisering ved å multiplisere ut igjen.

  Faktorisering og utmultiplisering er motsatte operasjoner. Multipliserer du svaret ut og får det opprinnelige uttrykket tilbake, er faktoriseringen riktig. Kontrollen tar kort tid og fanger fortegnsfeil.

  Fremgangsmåte: Multipliser ut faktorene, samle leddene og sammenlign med uttrykket i oppgaven ledd for ledd.

  Eksempel: Du har faktorisert $x^2 - x - 12 = (x - 4)(x + 3)$. Sjekk:

  $$(x - 4)(x + 3) = x^2 + 3x - 4x - 12 = x^2 - x - 12$$

  Det stemmer. Hadde du skrevet $(x + 4)(x - 3)$, ville midtleddet blitt $+x$, og du ville sett feilen.

  Tips: Du kan også sette inn et tall på begge sider, for eksempel $x = 1$. Venstre side gir $1 - 1 - 12 = -12$, og høyre side gir $(-3) \cdot 4 = -12$. Er verdiene ulike, er faktoriseringen feil.
- Eksamen ber ofte om en identitet ut fra en arealfigur: regn ut det samme arealet på to måter og sett dem lik hverandre.

  En figur kan deles opp på flere måter, men arealet er det samme uansett. Regner du ut arealet på to måter, får du to uttrykk som alltid er like. Det er en identitet. Den gjelder for alle mål, fordi figuren kan tegnes med alle mål.

  Fremgangsmåte:

  1. Finn arealet av hele figuren, ofte et kvadrat eller et rektangel.
  2. Finn arealet som summen av delene, eller som hele figuren minus det som er klippet bort.
  3. Sett de to uttrykkene lik hverandre.
  4. Si gjerne hvilken kvadratsetning identiteten er.

  Eksempel: Et kvadrat med side $x + 1$ består av et kvadrat $x^2$, to rektangler med areal $x \cdot 1$ og et kvadrat med areal $1$. Det gir

  $$(x + 1)^2 = x^2 + 2x + 1$$

  Dette er første kvadratsetning med $a = x$ og $b = 1$.

  Vanlig feil: å regne ut bare ett av arealene. En identitet har to sider med likhetstegn mellom.
- Når du forkorter en brøk, må du bare stryke faktorer, aldri ledd.

  Å forkorte betyr å dele teller og nevner på det samme. Det går bare når det du deler på er en faktor i hele telleren og i hele nevneren. Et ledd er bare en del av en sum. Stryker du et ledd, deler du bare en del av telleren, og brøken endrer verdi.

  Fremgangsmåte:

  1. Faktoriser teller og nevner fullstendig.
  2. Stryk faktorer som er like oppe og nede.
  3. Skriv hvilke $x$ som ikke er tillatt, altså der den opprinnelige nevneren er null.

  Eksempel:

  $$\frac{x^2 - 4}{x^2 - 2x} = \frac{(x + 2)(x - 2)}{x(x - 2)} = \frac{x + 2}{x}$$

  Svaret gjelder for $x \neq 0$ og $x \neq 2$.

  Vanlig feil: å stryke $x^2$ oppe og nede og få $\frac{-4}{-2x}$. Sjekk med $x = 1$: den opprinnelige brøken er $\frac{-3}{-1} = 3$, men $\frac{-4}{-2} = 2$. Svaret er altså feil.

## Eksamensoppgaver
### eksamen-1: Identitet fra et areal med et utklipt kvadrat
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING
- regel: konjugatsetningen-tredje-kvadratsetning

#### a)
Et kvadrat har side $x$, der $x > 2$. I det ene hjørnet klipper vi ut et lite kvadrat med side $2$. Resten av figuren er farget og kan deles i et rektangel med sider $x$ og $x - 2$ og et rektangel med sider $2$ og $x - 2$.

Sett opp en matematisk identitet med utgangspunkt i arealet av det fargede området.

##### Hint
Finn arealet på to måter: som stort kvadrat minus lite kvadrat, og som summen av de to rektanglene.

##### Løsning
Stort kvadrat minus lite kvadrat: $x^2 - 2^2 = x^2 - 4$.

Summen av rektanglene:
$$x(x - 2) + 2(x - 2) = (x + 2)(x - 2)$$
Arealet er det samme uansett hvordan vi regner, så
$$x^2 - 4 = (x + 2)(x - 2)$$
Dette er konjugatsetningen med $a = x$ og $b = 2$.

##### Svar
tekst

### eksamen-2: Identitet fra et oppdelt kvadrat
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING
- regel: forste-kvadratsetning

#### a)
Et stort kvadrat har side $p + 2$. Det er delt i et kvadrat med side $p$, et kvadrat med side $2$ og to like rektangler med sider $p$ og $2$.

Sett opp en matematisk identitet med utgangspunkt i arealet av det store kvadratet.

##### Hint
Arealet av det store kvadratet er $(p + 2)^2$. Legg sammen arealene av de fire delene.

##### Løsning
Delene har arealene $p^2$, $2^2 = 4$ og $2 \cdot 2p = 4p$. Da er
$$(p + 2)^2 = p^2 + 4p + 4$$
Dette er første kvadratsetning med $a = p$ og $b = 2$.

##### Svar
tekst

## Øvingsoppgaver
### oving-1: Bruk kvadratsetningene
- nivå: lett
- regel: andre-kvadratsetning, konjugatsetningen-tredje-kvadratsetning

#### a)
Multipliser ut $(3x - 2)^2$.

##### Hint
Bruk andre kvadratsetning med $a = 3x$ og $b = 2$.

##### Løsning
$$(3x - 2)^2 = (3x)^2 - 2 \cdot 3x \cdot 2 + 2^2 = 9x^2 - 12x + 4$$

##### Svar
uttrykk: 9x^2 - 12x + 4

#### b)
Multipliser ut $(x + 5)(x - 5)$.

##### Hint
Dette er konjugatsetningen.

##### Løsning
$$(x + 5)(x - 5) = x^2 - 25$$

##### Svar
uttrykk: x^2 - 25

### oving-2: Faktoriser og forkort
- nivå: middels
- regel: konjugatsetningen-tredje-kvadratsetning, forste-kvadratsetning

#### a)
Forkort brøken $$\frac{x^2 - 9}{x^2 + 6x + 9}$$

##### Hint
Faktoriser telleren med konjugatsetningen og nevneren med første kvadratsetning.

##### Løsning
$$\frac{x^2 - 9}{x^2 + 6x + 9} = \frac{(x + 3)(x - 3)}{(x + 3)^2} = \frac{x - 3}{x + 3}, \quad x \neq -3$$

##### Svar
uttrykk: (x - 3)/(x + 3)

## Flervalg
### flervalg-1
- regel: forste-kvadratsetning

Multipliser ut $(2x + 3)^2$.

- [x] $4x^2 + 12x + 9$
  Riktig. $(2x)^2 + 2 \cdot 2x \cdot 3 + 3^2 = 4x^2 + 12x + 9$.
- [ ] $4x^2 + 9$
  Du har kvadrert ledd for ledd og glemt det doble produktet $2 \cdot 2x \cdot 3 = 12x$.
- [ ] $2x^2 + 12x + 9$
  Du har glemt å kvadrere koeffisienten. $(2x)^2 = 4x^2$, ikke $2x^2$.
- [ ] $4x^2 + 6x + 9$
  Du har glemt 2-tallet i det doble produktet. Midtleddet er $2 \cdot 2x \cdot 3 = 12x$.

### flervalg-2
- regel: andre-kvadratsetning

Multipliser ut $(x - 4)^2$.

- [x] $x^2 - 8x + 16$
  Riktig. $x^2 - 2 \cdot x \cdot 4 + 4^2 = x^2 - 8x + 16$.
- [ ] $x^2 - 16$
  Du har kvadrert ledd for ledd. $(a - b)^2$ har også midtleddet $-2ab$, og det siste leddet er $+b^2$.
- [ ] $x^2 - 8x - 16$
  Det siste leddet er alltid positivt, fordi $(-4)^2 = 16$.
- [ ] $x^2 - 4x + 16$
  Du har glemt 2-tallet i det doble produktet. Midtleddet er $-2 \cdot x \cdot 4 = -8x$.

### flervalg-3
- regel: konjugatsetningen-tredje-kvadratsetning

Faktoriser $4x^2 - 25$.

- [x] $(2x + 5)(2x - 5)$
  Riktig. $4x^2 - 25 = (2x)^2 - 5^2$, og konjugatsetningen gir $(2x + 5)(2x - 5)$.
- [ ] $(2x - 5)^2$
  Det er andre kvadratsetning. $(2x - 5)^2 = 4x^2 - 20x + 25$, som har et midtledd og $+25$.
- [ ] $(4x + 5)(4x - 5)$
  Du har ikke tatt kvadratroten av $4x^2$. $(4x)^2 = 16x^2$, så dette blir $16x^2 - 25$.
- [ ] $4(x + 5)(x - 5)$
  $4(x + 5)(x - 5) = 4x^2 - 100$. Faktoren 4 går ikke opp i 25, så den kan ikke settes utenfor.

### flervalg-4
- regel: konjugatsetningen-tredje-kvadratsetning

Hvordan faktoriserer du $x^2 + 9$?

- [x] Det kan ikke faktoriseres med reelle faktorer.
  Riktig. Det er en sum av kvadrater, ikke en differanse. $x^2 + 9 \geq 9$, så uttrykket har ingen reelle nullpunkter.
- [ ] $(x + 3)(x - 3)$
  Konjugatsetningen gjelder en differanse. $(x + 3)(x - 3) = x^2 - 9$.
- [ ] $(x + 3)^2$
  $(x + 3)^2 = x^2 + 6x + 9$. Du mangler midtleddet $6x$.
- [ ] $(x + 9)(x - 9)$
  Du har ikke tatt kvadratroten av 9, og fortegnet er feil. $(x + 9)(x - 9) = x^2 - 81$.

### flervalg-5
- regel: konjugatsetningen-tredje-kvadratsetning

Faktoriser $2x^2 - 18$ så langt det går.

- [x] $2(x + 3)(x - 3)$
  Riktig. Sett 2 utenfor: $2(x^2 - 9)$. Konjugatsetningen gir $x^2 - 9 = (x + 3)(x - 3)$.
- [ ] $2(x^2 - 9)$
  Du har stoppet etter første steg. Parentesen er en differanse av kvadrater og kan faktoriseres videre.
- [ ] $(x + 3)(x - 3)$
  Du har glemt faktoren 2. $(x + 3)(x - 3) = x^2 - 9$, som bare er halvparten av uttrykket.
- [ ] $2(x - 3)^2$
  Det er andre kvadratsetning. $2(x - 3)^2 = 2x^2 - 12x + 18$, som har et midtledd og $+18$.

### flervalg-6
- regel: konjugatsetningen-tredje-kvadratsetning

Forkort brøken $\dfrac{x^2 - 4}{x^2 - 2x}$.

- [x] $\dfrac{x + 2}{x}$
  Riktig. $\dfrac{(x + 2)(x - 2)}{x(x - 2)} = \dfrac{x + 2}{x}$, for $x \neq 0$ og $x \neq 2$.
- [ ] $\dfrac{2}{x}$
  Du har strøket leddet $x^2$ oppe og nede. Bare faktorer kan strykes. Sjekk med $x = 1$: brøken er $\frac{-3}{-1} = 3$, men $\frac{2}{1} = 2$.
- [ ] $\dfrac{x - 2}{x}$
  Du har strøket feil faktor. Telleren er $(x + 2)(x - 2)$, og det er $x - 2$ som også står i nevneren.
- [ ] $\dfrac{x + 2}{x - 2}$
  Nevneren er $x(x - 2)$, ikke $(x - 2)^2$. Etter at $x - 2$ er strøket, står $x$ igjen.

### flervalg-7
- regel: fullstendig-kvadrat

Skriv $x^2 - 8x + 3$ med fullstendig kvadrat.

- [x] $(x - 4)^2 - 13$
  Riktig. Halvparten av $-8$ er $-4$. $(x - 4)^2 = x^2 - 8x + 16$, så $x^2 - 8x + 3 = (x - 4)^2 - 16 + 3 = (x - 4)^2 - 13$.
- [ ] $(x - 4)^2 + 3$
  Du har lagt til $16$ i kvadratet uten å trekke det fra igjen. $(x - 4)^2 + 3 = x^2 - 8x + 19$.
- [ ] $(x - 4)^2 + 19$
  Du har lagt til $16$ i stedet for å trekke det fra. Kvadratet gir allerede $+16$, så du må trekke fra $16$.
- [ ] $(x - 8)^2 - 61$
  Du har brukt hele koeffisienten $8$, ikke halvparten. $(x - 8)^2 = x^2 - 16x + 64$.

### flervalg-8
- regel: fullstendig-kvadrat

Hva er den minste verdien til $x^2 + 10x + 7$, og for hvilken $x$ nås den?

- [x] $-18$, når $x = -5$
  Riktig. $x^2 + 10x + 7 = (x + 5)^2 - 25 + 7 = (x + 5)^2 - 18$. Kvadratet er minst $0$, når $x = -5$.
- [ ] $-18$, når $x = 5$
  Fortegnsfeil. $(x + 5)^2 = 0$ når $x = -5$. Med $x = 5$ er verdien $25 + 50 + 7 = 82$.
- [ ] $7$, når $x = 0$
  $7$ er bare konstantleddet. For $x = -1$ er verdien $1 - 10 + 7 = -2$, som er mindre.
- [ ] $-25$, når $x = -5$
  Du har trukket fra $\left(\frac{10}{2}\right)^2 = 25$, men glemt konstantleddet $7$. $-25 + 7 = -18$.

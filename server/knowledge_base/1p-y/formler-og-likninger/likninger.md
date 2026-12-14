---
tittel: Strategier for å løse likninger
rekkefølge: 2
---
En likning er en påstand om at to uttrykk er like. Du kan løse den ved å prøve deg fram, ved å gjøre det samme på begge sider, eller grafisk og digitalt.

## Regler
- **Balansemetoden** (gjør det samme på begge sider): $$4x + 7 = 31 \quad\Rightarrow\quad 4x = 24 \quad\Rightarrow\quad x = 6$$

  Tenk på likningen som en skålvekt i balanse. Venstre side veier like mye som høyre side. Tar du bort like mye fra begge skålene, er vekten fortsatt i balanse. Det samme gjelder når du legger til, ganger eller deler likt på begge sider.

  Målet er å få $x$ alene. Fjern først tallet som er lagt til eller trukket fra. Del eller gang deretter bort tallet foran $x$. I eksempelet over trekker du fra 7 på begge sider og deler så begge sider på 4.

  Eksempel: Løs $3x + 12 = 45$.

  $$3x + 12 - 12 = 45 - 12 \quad\Rightarrow\quad 3x = 33 \quad\Rightarrow\quad x = 11$$

  Vanlig feil: å gjøre noe med bare den ene siden, for eksempel å trekke fra 12 bare til venstre.
- **Løse opp parenteser**: $$a \cdot (x + b) = ax + ab$$

  Tallet foran parentesen skal ganges med hvert ledd inne i parentesen. Tenk på en terrasse som er $a$ meter bred. Den består av ett felt på $x$ meter og ett felt på $b$ meter i lengden. Hele arealet er $a \cdot (x + b)$. Det er det samme som de to feltene lagt sammen, $ax + ab$.

  Løs opp parentesene først når du skal løse en likning med parenteser. Da kan du samle leddene etterpå.

  Eksempel:

  $$4 \cdot (x + 5) = 4x + 20$$

  Står det minus foran tallet, ganger du med et negativt tall. Da skifter fortegnet på leddene inni:

  $$-2 \cdot (x - 3) = -2x + 6$$

  Vanlig feil: å gange bare med det første leddet og skrive $4x + 5$.
- **Lineær likning på formen** $ax + b = c$ ($a \neq 0$): $$x = \frac{c - b}{a}$$

  Mange praktiske oppgaver gir en slik likning. Det er et fast beløp $b$ pluss en pris $a$ per enhet, og totalen er $c$. Formelen er balansemetoden gjort én gang for alle. Trekk fra $b$ på begge sider, og del så på $a$. Kravet $a \neq 0$ er der fordi du ikke kan dele på null.

  Eksempel: En taxitur koster 60 kroner i startpris og 15 kroner per kilometer. Turen kostet 285 kroner. Hvor langt kjørte du? Likningen er $15x + 60 = 285$.

  $$x = \frac{285 - 60}{15} = \frac{225}{15} = 15$$

  Turen var 15 km.

  Vanlig feil: å dele bare $c$ på $a$ og så trekke fra $b$. Trekk fra $b$ først, og del hele differansen på $a$.
- **Grafisk løsning**: $$f(x) = g(x) \quad\Leftrightarrow\quad x\text{-verdien til skjæringspunktet}$$

  Du kan tegne hver side av likningen som en graf. Der grafene krysser hverandre, har de samme $y$-verdi. Da er venstre og høyre side like store. $x$-verdien i skjæringspunktet er derfor løsningen av likningen.

  I GeoGebra skriver du inn de to sidene som funksjoner og bruker kommandoen Skjæring.

  Eksempel: Firma A tar 500 kroner i oppmøte og 300 kroner per time. Firma B tar 200 kroner i oppmøte og 400 kroner per time. Når koster de like mye? Tegn $f(x) = 500 + 300x$ og $g(x) = 200 + 400x$. Grafene skjærer hverandre i $(3, 1400)$. Etter 3 timer koster begge 1400 kroner. Før det er B billigst, og etter det er A billigst.

  Vanlig feil: å svare med $y$-verdien. Løsningen er $x$-verdien, her $x = 3$ timer.

## Nøkkelpunkter
- Sett prøve: sett løsningen inn i den opprinnelige likningen og sjekk at venstre og høyre side blir like.

  En prøve viser om svaret ditt er riktig. Bruk alltid den opprinnelige likningen, ikke en av mellomstegene. Har du gjort en feil underveis, finnes feilen kanskje også i mellomsteget.

  Slik gjør du det:
  - Regn ut venstre side med løsningen satt inn.
  - Regn ut høyre side med løsningen satt inn.
  - Sjekk at du får samme tall.

  Eksempel: Du har løst $5x - 8 = 2x + 13$ og fått $x = 7$.

  $$\text{venstre: } 5 \cdot 7 - 8 = 27 \qquad \text{høyre: } 2 \cdot 7 + 13 = 27$$

  Sidene er like, så $x = 7$ stemmer. Hadde du fått $x = 8$, ville venstre side blitt 32 og høyre side 29. Da vet du at noe er galt.
- Prøving og feiling fungerer godt med enkle tall og er en gyldig strategi, men vis forsøkene.

  Du kan løse en likning ved å gjette en verdi, sette den inn og se om det stemmer. Blir det for mye, prøver du et mindre tall. Blir det for lite, prøver du et større. Metoden passer best når svaret er et helt tall. Den passer dårlig når svaret er et desimaltall.

  Eksempel: Du har 200 kroner. Frakten koster 50 kroner, og hver boks koster 25 kroner. Hvor mange bokser kan du kjøpe? Likningen er $25x + 50 = 200$.
  - $x = 4$: $25 \cdot 4 + 50 = 150$. For lite.
  - $x = 5$: $25 \cdot 5 + 50 = 175$. For lite.
  - $x = 6$: $25 \cdot 6 + 50 = 200$. Stemmer.

  Du kan kjøpe 6 bokser.

  Vanlig feil: å skrive bare svaret. Uten forsøkene kan ikke sensor se hvordan du fant det.
- I praktiske oppgaver: la $x$ stå for den ukjente størrelsen, og skriv hva den betyr (antall timer, antall meter).

  Det første steget i en tekstoppgave er å finne ut hva du ikke vet. Gi den størrelsen et navn, som regel $x$. Skriv med ord hva $x$ står for. Da blir det lettere å sette opp likningen, og lettere å tolke svaret.

  Eksempel: En henger koster 250 kroner pluss 120 kroner per time å leie. Du har 850 kroner. Hvor lenge kan du leie den?

  La $x$ være antall timer du leier hengeren.

  $$250 + 120x = 850 \quad\Rightarrow\quad 120x = 600 \quad\Rightarrow\quad x = 5$$

  Du kan leie hengeren i 5 timer.

  Vanlig feil: å la $x$ stå for «prisen» eller «tiden» uten enhet. Skriv «antall timer», så vet du hva svaret betyr.
- Med CAS skriver du likningen og bruker Løs. Skriv likningen og svaret i besvarelsen.

  CAS i GeoGebra løser likninger for deg. Skriv likningen i en rad i CAS-vinduet og trykk på Løs-knappen. Du kan også skrive kommandoen `Løs(<likning>)`. Svaret kommer ofte som brøk. Vil du ha desimaltall, bruker du NLøs.

  På eksamen må sensor kunne se hva du har gjort. Ta med et bilde eller en utskrift av CAS-raden. Skriv svaret med ord og enhet under.

  Eksempel: En elektriker tar 650 kroner i oppmøte og 780 kroner per time, og regningen ble 4940 kroner. Skriv $650 + 780x = 4940$ i CAS og trykk Løs. CAS svarer $x = \frac{11}{2}$. Elektrikeren arbeidet 5,5 timer.

  Vanlig feil: å bare skrive «løst i CAS» uten likningen. Da kan ikke sensor sjekke at likningen er riktig satt opp.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-4: Løs en likning
- nivå: lett

#### a)
Løs likningen $4x + 7 = 31$.

##### Hint
Trekk fra 7 på begge sider, og del så på 4.

##### Løsning
$$4x + 7 = 31 \quad\Rightarrow\quad 4x = 24 \quad\Rightarrow\quad x = 6$$
Prøve: $4 \cdot 6 + 7 = 31$.

### oving-5: Timer på en regning
- nivå: vanskelig

#### a)
En elektriker tar 650 kroner i oppmøtepris og 780 kroner per time. En regning ble på 4940 kroner. Hvor mange timer arbeidet elektrikeren?

##### Hint
La $x$ være antall timer. Sett opp en likning for regningen.

##### Løsning
$$650 + 780x = 4940 \quad\Rightarrow\quad 780x = 4290 \quad\Rightarrow\quad x = 5{,}5$$
Elektrikeren arbeidet 5,5 timer.

#### b)
Løs likningen $3 \cdot (x - 2) + 4 = 2x + 7$.

##### Hint
Løs opp parentesen først. Samle $x$-leddene på venstre side.

##### Løsning
$$3x - 6 + 4 = 2x + 7 \quad\Rightarrow\quad 3x - 2 = 2x + 7 \quad\Rightarrow\quad x = 9$$
Prøve: $3 \cdot 7 + 4 = 25$ og $2 \cdot 9 + 7 = 25$.

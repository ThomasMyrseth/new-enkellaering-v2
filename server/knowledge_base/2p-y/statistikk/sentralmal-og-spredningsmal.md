---
tittel: Sentralmål og spredningsmål
rekkefølge: 1
---
Sentralmålene gjennomsnitt, median og typetall beskriver hva som er typisk. Spredningsmålene variasjonsbredde og standardavvik beskriver hvor mye verdiene varierer. Sammen gir de et godt bilde av et datasett.

## Regler
- **Gjennomsnitt**: $$\bar{x} = \frac{\text{summen av verdiene}}{\text{antall verdier}}$$

  Gjennomsnittet $\bar{x}$ finner du ved å legge sammen alle verdiene og dele på hvor mange verdier det er. Symbolet $\bar{x}$ leses «x strek».

  Tenk deg at alle verdiene legges i en felles pott og fordeles likt. Gjennomsnittet er det hver får. Det tar hensyn til alle verdiene, også dem som er svært store eller svært små.

  Eksempel: fem venner har 120, 80, 150, 90 og 60 kroner.

  $$\bar{x} = \frac{120 + 80 + 150 + 90 + 60}{5} = \frac{500}{5} = 100$$

  Deler de pengene likt, får hver 100 kroner.

  Bruk gjennomsnittet når dataene ikke har ekstreme verdier, eller når summen betyr noe, for eksempel samlet forbruk.

  Vanlig feil: å dele på feil antall, for eksempel å glemme verdier som er null. En dag med 0 mm nedbør teller også med.
- **Median**: den midterste verdien når verdiene er sortert. Ved partall antall er den gjennomsnittet av de to midterste.

  Medianen er verdien i midten når alle verdiene er sortert fra minst til størst. Halvparten av verdiene ligger under medianen, og halvparten ligger over.

  Med et oddetall verdier er det én midterste verdi. Med $n$ verdier er den verdi nummer $\frac{n + 1}{2}$. Med et partall verdier er det to midterste, og da tar du gjennomsnittet av dem.

  Eksempel med 7 verdier: $3, 5, 6, 8, 9, 12, 40$. Medianen er verdi nummer 4, altså 8.

  Eksempel med 6 verdier: $2, 4, 7, 9, 10, 15$. De to midterste er 7 og 9, så medianen er

  $$\frac{7 + 9}{2} = 8$$

  Vanlig feil: å finne midten uten å sortere først. En annen feil er å svare med plassnummeret, for eksempel 3,5, i stedet for verdien.
- **Variasjonsbredde**: $$\text{største verdi} - \text{minste verdi}$$

  Variasjonsbredden er avstanden mellom den største og den minste verdien. Den sier hvor stort område dataene dekker.

  Den er det enkleste spredningsmålet og rask å regne ut. Men den bruker bare to av verdiene. Én uvanlig verdi kan gjøre den mye større, selv om resten av dataene ligger tett.

  Eksempel: dagstemperaturene en uke var 4, 7, 6, 9, 5, 8 og 11 grader. Variasjonsbredden er

  $$11 - 4 = 7$$

  altså 7 grader.

  Bruk variasjonsbredden for å gi et raskt inntrykk av spredningen. Vil du ha et mål som tar hensyn til alle verdiene, bruker du standardavviket.

  Vanlig feil: å svare med begge tallene, «fra 4 til 11». Variasjonsbredden er ett tall, nemlig differansen.
- **Standardavvik** ($n$ verdier): $$s = \sqrt{\frac{(x_1 - \bar{x})^2 + \cdots + (x_n - \bar{x})^2}{n}}$$

  Standardavviket $s$ måler hvor langt verdiene i gjennomsnitt ligger fra gjennomsnittet $\bar{x}$. Lite standardavvik betyr at verdiene ligger tett rundt gjennomsnittet. Stort standardavvik betyr at de er spredt.

  Formelen gjør dette i trinn. For hver verdi finner du avviket $x_i - \bar{x}$. Avvikene kvadreres, så negative og positive avvik ikke opphever hverandre. Så tar du gjennomsnittet av kvadratene, og til slutt kvadratroten. Da får svaret samme enhet som dataene.

  Eksempel: verdiene 2, 4 og 6 har $\bar{x} = 4$. Avvikene er $-2$, $0$ og $2$.

  $$s = \sqrt{\frac{(-2)^2 + 0^2 + 2^2}{3}} = \sqrt{\frac{8}{3}} \approx 1{,}63$$

  Bruk standardavviket når du vil beskrive spredningen med ett tall som tar hensyn til alle verdiene.

  Vanlig feil: å legge sammen avvikene uten å kvadrere dem. Da blir summen alltid null.

## Nøkkelpunkter
- Medianen er lite påvirket av ekstreme verdier. Gjennomsnittet kan trekkes langt opp eller ned av noen få.

  En ekstrem verdi ligger langt unna de andre. Den påvirker gjennomsnittet mye, fordi gjennomsnittet bruker størrelsen på alle verdiene. Medianen bryr seg bare om rekkefølgen, så den flytter seg lite.

  Slik ser du det. Regn ut både gjennomsnitt og median. Bytt så ut én verdi med en svært stor verdi, og regn på nytt.

  Eksempel: fem ansatte tjener 400, 420, 450, 480 og 500 tusen kroner. Både gjennomsnittet og medianen er 450 tusen kroner. Bytt så ut lønnen på 500 tusen med sjefens lønn på 3000 tusen. Gjennomsnittet blir

  $$\frac{400 + 420 + 450 + 480 + 3000}{5} = 950$$

  tusen kroner, men medianen er fortsatt 450 tusen. Derfor oppgis lønn og boligpriser ofte som median.

  Vanlig feil: å bruke gjennomsnittet som «typisk verdi» når datasettet har noen få ekstreme verdier.
- Når gjennomsnittet er mye større enn medianen, er det noen få store verdier i datasettet.

  Gjennomsnittet trekkes mot de ekstreme verdiene, mens medianen ligger i midten av rekkefølgen. Er gjennomsnittet mye større enn medianen, finnes det noen få svært store verdier som drar gjennomsnittet opp. Er gjennomsnittet mye mindre, finnes det noen få svært små verdier.

  Slik bruker du dette. Sammenlign gjennomsnittet og medianen. Er de omtrent like, er dataene ganske jevnt fordelt rundt midten. Er de ulike, ser du hvilken vei gjennomsnittet er trukket, og beskriver det med ord.

  Eksempel: i en undersøkelse om skjermtid er medianen 3 timer per dag, mens gjennomsnittet er 4,5 timer. Halvparten bruker 3 timer eller mindre. Noen få bruker svært mye tid foran skjermen, og de trekker gjennomsnittet opp.

  Vanlig feil: å skrive at «de fleste» ligger rundt gjennomsnittet. Halvparten ligger under medianen, uansett hvor høyt gjennomsnittet er.
- Stort standardavvik betyr stor variasjon. Sammenlign alltid to grupper med både sentralmål og spredningsmål.

  Standardavviket sier hvor mye verdiene varierer rundt gjennomsnittet. To grupper kan ha samme gjennomsnitt og likevel være svært ulike. I den ene kan verdiene ligge tett, og i den andre kan de sprike.

  Slik sammenligner du to grupper. Regn ut et sentralmål, for eksempel gjennomsnitt eller median, for hver gruppe. Regn ut et spredningsmål, for eksempel standardavvik. Skriv én setning om hvert mål: hvem ligger høyest, og hvem varierer mest?

  Eksempel: to klasser har begge gjennomsnittskarakter 4,0. Klasse A har standardavvik 0,5, og klasse B har standardavvik 1,4. I klasse A ligger de fleste karakterene nær 4. I klasse B er det både mange lave og mange høye karakterer.

  Vanlig feil: å sammenligne bare gjennomsnittene og si at gruppene er like. Da overser du forskjellen i spredning.
- På del 2 regner du ut standardavviket med regneark, GeoGebra eller Python. Skriv hvilket verktøy du har brukt.

  Standardavviket tar lang tid å regne ut for hånd. Derfor bruker du et digitalt verktøy. Skriv alltid hvilket verktøy og hvilken funksjon du brukte, så leseren kan sjekke det.

  Formelen i regelen over deler på $n$. Velg en funksjon som gjør det samme. I Excel legger du dataene i én kolonne og bruker `=STDAV.P(A1:A15)`. I Python kan du bruke `statistics.pstdev(data)`. I GeoGebra legger du dataene i en liste og bruker kommandoen for standardavvik.

  Eksempel: for dataene 2, 4 og 6 gir `statistics.pstdev([2, 4, 6])` svaret $1{,}63$, det samme som formelen. Skriv for eksempel: «Jeg regnet ut standardavviket med pstdev i Python og fikk 1,63.»

  Vanlig feil: å bruke en funksjon som deler på $n - 1$, som STDAV.S i Excel eller `statistics.stdev` i Python. Da blir svaret litt større, særlig med få verdier. For dataene over gir den 2 i stedet for 1,63.

## Eksamensoppgaver
### eksamen-1: Personer i skiheisen
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 2
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
Ina og Emil teller hvor mange personer som sitter i hver gondol som passerer.
$$5 \quad 2 \quad 3 \quad 6 \quad 3 \quad 5 \quad 1 \quad 6 \quad 7 \quad 2$$
Bestem medianen og gjennomsnittet.

##### Hint
Sorter tallene. Med 10 tall er medianen gjennomsnittet av tall nummer 5 og 6.

##### Løsning
Sortert: $1, 2, 2, 3, 3, 5, 5, 6, 6, 7$.
$$\text{median} = \frac{3 + 5}{2} = 4 \qquad \bar{x} = \frac{40}{10} = 4$$

#### b)
Bestem den kumulative frekvensen for 5 personer. Gi en praktisk tolkning.

##### Hint
Tell gondolene med 5 personer eller færre.

##### Løsning
Den kumulative frekvensen er 7. Sju av de ti gondolene hadde 5 eller færre personer.

### eksamen-2: Sykkelturer
- eksamen: 2P-Y vår 2024
- dato: 2024-05-24
- del: 2
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v24-LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Jonas syklet 15 turer i sommer. Lengdene i kilometer var:
$$12 \quad 18 \quad 15 \quad 20 \quad 9 \quad 14 \quad 16 \quad 22 \quad 13 \quad 15 \quad 17 \quad 11 \quad 19 \quad 15 \quad 14$$
Vennen Lars syklet også 15 turer. Gjennomsnittet hans var 13,0 km, medianen 10 km og standardavviket 8,5 km. Hva kan du si om turene til Lars sammenlignet med turene til Jonas?

##### Hint
Regn ut gjennomsnitt, median og standardavvik for Jonas med et digitalt verktøy, og sammenlign målene ett for ett.

##### Løsning
For Jonas er $\bar{x} \approx 15{,}3$ km, medianen 15 km og $s \approx 3{,}4$ km.

Lars har kortere turer både i gjennomsnitt og i median. Standardavviket hans er mye større, så lengden på turene varierer mye mer. At gjennomsnittet hans er høyere enn medianen, tyder på at han hadde noen få svært lange turer og mange korte.

#### b)
Noen av turene syklet de sammen. Tabellen viser den kumulative frekvensen for lengden på fellesturene.

| Lengde (km) | 9 | 12 | 14 | 15 | 22 |
|---|---|---|---|---|---|
| Kumulativ frekvens | 1 | 2 | 4 | 6 | 7 |

Argumenter for at begge påstandene er riktige:
1. De syklet to turer på 14 km sammen.
2. Lars var ikke med på alle turene Jonas syklet på 15 km.

##### Hint
Frekvensen for én lengde er differansen mellom to kumulative frekvenser. Hvor mange turer på 15 km syklet Jonas?

##### Løsning
1. Frekvensen for 14 km er $4 - 2 = 2$, så de syklet to turer på 14 km sammen.
2. Frekvensen for 15 km er $6 - 4 = 2$. Jonas syklet tre turer på 15 km, så Lars var med på bare to av dem.

## Øvingsoppgaver
### oving-1: Typetall og variasjonsbredde
- nivå: lett

#### a)
Skostørrelsene i en gruppe er $38, 42, 40, 38, 44, 39, 38, 41$. Finn typetallet og variasjonsbredden. Hvorfor er typetallet nyttig for en skobutikk?

##### Hint
Typetallet er verdien som forekommer flest ganger.

##### Løsning
Typetallet er 38, og variasjonsbredden er $44 - 38 = 6$. En skobutikk bør ha flest sko i den størrelsen som selges oftest, og den forteller typetallet.

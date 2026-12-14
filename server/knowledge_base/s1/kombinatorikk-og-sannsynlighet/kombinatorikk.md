---
tittel: Ordnede og uordnede utvalg
rekkefølge: 2
---
Kombinatorikk er systematisk telling. Det avgjørende spørsmålet er om rekkefølgen betyr noe (ordnet utvalg) og om samme element kan velges flere ganger (med tilbakelegging).

## Regler
- **Multiplikasjonsprinsippet**: $$\text{antall måter} = n_1 \cdot n_2 \cdot \ldots \cdot n_k$$

  Skjer et valg i flere trinn, ganger du antall muligheter i hvert trinn. $n_1$ er antall muligheter i første trinn, $n_2$ i andre trinn, og så videre. Forutsetningen er at antall muligheter i et trinn ikke avhenger av hva du valgte før.

  Tenk på et valgtre. Første trinn har $n_1$ greiner. Hver av dem deler seg i $n_2$ nye greiner. Da blir det $n_1 \cdot n_2$ greiner etter to trinn.

  Eksempel: En restaurant har 3 forretter, 5 hovedretter og 2 desserter. En treretters meny kan settes sammen på $3 \cdot 5 \cdot 2 = 30$ måter.

  Det samme gjelder produktvarianter. En jakke som finnes i 4 farger, 3 størrelser og 2 materialer, har $4 \cdot 3 \cdot 2 = 24$ varianter.

  Vanlig feil: å legge sammen i stedet for å gange. Du legger sammen bare når du velger enten det ene eller det andre, for eksempel enten en forrett eller en dessert.
- **Ordnet med tilbakelegging**: $$n^k$$

  Du gjør $k$ valg, og hver gang kan du velge blant alle $n$ muligheter. Det samme elementet kan altså velges flere ganger, og rekkefølgen betyr noe. Multiplikasjonsprinsippet gir $n \cdot n \cdot \ldots \cdot n$ med $k$ faktorer, som er $n^k$.

  Eksempel: En PIN-kode har 4 siffer, og hvert siffer kan være 0 til 9. Det gir $10^4 = 10\,000$ koder.

  En flervalgsprøve har 5 spørsmål med 3 svaralternativer hver. Det finnes $3^5 = 243$ måter å svare på.

  Vanlig feil: å bytte om $n$ og $k$. Fire siffer med ti muligheter gir $10^4$, ikke $4^{10}$. Husk: grunntallet er antall muligheter, og eksponenten er antall valg.
- **Ordnet uten tilbakelegging**: $$n \cdot (n - 1) \cdots (n - k + 1) = \frac{n!}{(n - k)!}$$

  Rekkefølgen betyr noe, men et element kan bare velges én gang. Første valg har $n$ muligheter. Andre valg har én mindre, altså $n - 1$, og så videre. Etter $k$ valg har du ganget sammen $k$ faktorer. Den siste er $n - k + 1$.

  Formen med fakultet gir det samme. $n!$ ganger sammen alle tallene fra $n$ og ned til 1. Deler du på $(n - k)!$, forkortes de faktorene du ikke skal ha med.

  Eksempel: Et styre skal velge leder, nestleder og kasserer blant 10 medlemmer:

  $$10 \cdot 9 \cdot 8 = \frac{10!}{7!} = 720$$

  På kalkulatoren heter dette ofte nPr.

  Vanlig feil: å bruke $10^3$. Det tillater at samme person får flere verv. En annen feil er å ta med feil antall faktorer. Du skal ha nøyaktig $k$ faktorer.
- **Uordnet uten tilbakelegging (kombinasjoner)**: $$\binom{n}{k} = \frac{n!}{k! \cdot (n - k)!}$$

  I et uordnet utvalg er det bare hvem som er med, som teller. Hver gruppe på $k$ kan ordnes på $k!$ måter. Teller du ordnede utvalg, telles derfor hver gruppe $k!$ ganger. Del på $k!$, så får du antall grupper:

  $$\binom{n}{k} = \frac{n!}{(n - k)!} \cdot \frac{1}{k!}$$

  $\binom{n}{k}$ leses «$n$ over $k$». På kalkulatoren heter den ofte nCr.

  Eksempel: En komité på 3 skal velges blant 10 ansatte. Ordnet gir det $10 \cdot 9 \cdot 8 = 720$. Hver komité er da telt $3! = 6$ ganger, så antall komiteer er

  $$\binom{10}{3} = \frac{720}{6} = 120$$

  Vanlig feil: å bruke det ordnede antallet når rekkefølgen ikke betyr noe. Da blir svaret $k!$ ganger for stort.

## Nøkkelpunkter
- Spør: «Blir det et annet utfall om jeg bytter rekkefølge?» Ja gir ordnet, nei gir uordnet.

  Dette spørsmålet avgjør om du skal bruke et ordnet eller et uordnet utvalg. Tenk deg to konkrete elementer i utvalget, og bytt plass på dem. Blir det et annet utfall, er utvalget ordnet. Er det samme utfall, er det uordnet.

  Fremgangsmåte:

  1. Bytt rekkefølge på to elementer. Annet utfall? Da er det ordnet.
  2. Spør så: kan samme element velges flere ganger? Ja gir med tilbakelegging.
  3. Velg formel ut fra svarene.

  Eksempel: 20 ansatte, og 5 skal på kurs. Kari og Ola på kurs er det samme som Ola og Kari. Utvalget er uordnet: $\binom{20}{5} = 15\,504$. Skal de 20 konkurrere om 1., 2. og 3. premie, betyr rekkefølgen noe: $20 \cdot 19 \cdot 18 = 6840$.

  Vanlig feil: å tro at utvalget er ordnet fordi personene trekkes én og én. Det avgjørende er om resultatet blir et annet når rekkefølgen byttes.
- Grupper, lag og komiteer er uordnede. Koder, passord og plasseringer er ordnede.

  I en gruppe har alle medlemmene samme rolle. Det spiller ingen rolle hvem som ble valgt først. I en kode eller en plassering har hver posisjon sin egen betydning. Koden 123 er ikke den samme som 321, og første plass er ikke det samme som andre plass.

  Fremgangsmåte: spør om medlemmene har ulike roller. Har de det, er utvalget ordnet, selv om det kalles en gruppe.

  Eksempel: Et lag på 5 velges blant 12 spillere: $\binom{12}{5} = 792$. En kode med 3 ulike siffer: $10 \cdot 9 \cdot 8 = 720$.

  Vanlig feil: å behandle en gruppe med roller som uordnet. Et styre med leder, nestleder og sekretær er ordnet, fordi det blir et annet styre om leder og sekretær bytter verv.
- $\binom{n}{k} = \binom{n}{n - k}$: å velge 2 til ett rom er det samme som å velge 4 til det andre.

  Velger du $k$ elementer som skal være med, har du samtidig valgt de $n - k$ som ikke skal være med. Hvert valg av den ene gruppen svarer til nøyaktig ett valg av den andre. Derfor er antallene like. Du ser det også i formelen: $k!$ og $(n - k)!$ bytter bare plass.

  Eksempel: Seks venner skal fordeles på et rom for to og et rom for fire:

  $$\binom{6}{2} = \binom{6}{4} = 15$$

  Regelen gjør hoderegning enklere på del 1. $\binom{20}{18}$ ser vanskelig ut, men den er lik $\binom{20}{2} = \frac{20 \cdot 19}{2} = 190$.

  Vanlig feil: å gange begge valgene, $\binom{6}{2} \cdot \binom{6}{4} = 225$. Når de to til tomannsrommet er valgt, er firemannsrommet bestemt. Skal du gange, er det med $\binom{4}{4} = 1$.
- Når grupper er like store og ikke har navn, må du dele på antall måter å ordne gruppene på.

  Når du velger gruppe etter gruppe, teller du som om gruppene hadde navn, for eksempel gruppe 1 og gruppe 2. Har gruppene ingen navn og er like store, telles den samme oppdelingen flere ganger. Med $m$ grupper telles hver oppdeling $m!$ ganger, én gang for hver rekkefølge av gruppene. Derfor deler du på $m!$.

  Fremgangsmåte:

  1. Velg gruppene etter tur og gang antallene.
  2. Er gruppene like store og uten navn, del på $m!$.

  Eksempel: Fire personer A, B, C og D skal deles i to par. Først gir det $\binom{4}{2} \cdot \binom{2}{2} = 6$. Men AB med CD er samme oppdeling som CD med AB. Del på $2! = 2$, så får du 3. Kontroll: AB og CD, AC og BD, AD og BC.

  Seks personer i tre par gir $\frac{15 \cdot 6 \cdot 1}{3!} = 15$, samme svar som i eksamensoppgaven.

  Vanlig feil: å dele når gruppene har navn eller ulik størrelse. Rom for to og rom for fire kan ikke byttes, så der skal du ikke dele.

## Eksamensoppgaver
### eksamen-3: Arbeidsgruppe trukket fra en hatt
- eksamen: S1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V25_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/S1_2025_V%C3%A5r_L%C3%98SNING

#### a)
Fra en klasse på 12 elever trekkes 5 tilfeldig til en arbeidsgruppe. På hvor mange måter kan gruppen settes sammen?

##### Hint
Rekkefølgen betyr ikke noe.

##### Løsning
$$\binom{12}{5} = 792$$

#### b)
8 av elevene er jenter og 4 er gutter. Bestem sannsynligheten for at minst to gutter kommer med i gruppen.

##### Hint
Bruk komplementet: ingen gutter eller nøyaktig én gutt.

##### Løsning
$$P(\text{0 gutter}) = \frac{\binom{8}{5}}{792} = \frac{56}{792}, \qquad P(\text{1 gutt}) = \frac{\binom{4}{1}\binom{8}{4}}{792} = \frac{280}{792}$$
$$P(\text{minst 2 gutter}) = 1 - \frac{336}{792} = \frac{19}{33} \approx 0{,}576$$

#### c)
Ida og Sara er to av jentene. Bestem sannsynligheten for at nøyaktig én av dem kommer med.

##### Hint
Velg hvem av de to som kommer med, og fyll de fire andre plassene med elever som ikke er Ida eller Sara.

##### Løsning
$$P = \frac{2 \cdot \binom{10}{4}}{792} = \frac{420}{792} = \frac{35}{66} \approx 0{,}530$$

### eksamen-4: Fordeling på soverom
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 8
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Seks venner skal sove i en hytte med ett rom for to og ett rom for fire. Det spiller ingen rolle hvem som får hvilken seng i rommet. På hvor mange måter kan de fordele seg?

##### Hint
Når du har valgt hvem som skal på tomannsrommet, er resten bestemt.

##### Løsning
$$\binom{6}{2} = 15$$

#### b)
Anna får velge rom først, og de fem andre trekker lodd om de resterende plassene. Anna vil helst ikke dele rom med Eva. Hvilket rom bør hun velge, og hva er da sannsynligheten for at hun likevel må dele rom med Eva?

##### Hint
Regn ut sannsynligheten for at Eva havner på samme rom som Anna for hvert av valgene.

##### Løsning
Velger Anna tomannsrommet, er det én ledig plass der av fem: $P = \frac{1}{5}$. Velger hun firemannsrommet, er det tre ledige plasser der av fem: $P = \frac{3}{5}$. Hun bør velge tomannsrommet, og da er sannsynligheten $\frac{1}{5} = 0{,}2$.

#### c)
Senere flytter de til en hytte med tre rom for to personer hver. Vi bryr oss bare om hvem som sover sammen med hvem. På hvor mange måter kan de dele seg i tre par?

##### Hint
Velg partneren til én bestemt person først, så partneren til en av de gjenværende.

##### Løsning
Den første personen kan få 5 ulike partnere. Blant de fire som er igjen, kan én bestemt person få 3 ulike partnere. De siste to blir et par.
$$5 \cdot 3 \cdot 1 = 15$$

## Øvingsoppgaver
### oving-4: Pallplasser og lag
- nivå: middels

#### a)
Åtte løpere stiller til start. På hvor mange måter kan gull, sølv og bronse fordeles? Hvor mange ulike tremannslag kan velges blant de åtte?

##### Hint
Medaljene er et ordnet utvalg. Et lag er et uordnet utvalg.

##### Løsning
$$8 \cdot 7 \cdot 6 = 336, \qquad \binom{8}{3} = 56$$
Hvert lag kan stå på pallen i $3! = 6$ rekkefølger, og $56 \cdot 6 = 336$.

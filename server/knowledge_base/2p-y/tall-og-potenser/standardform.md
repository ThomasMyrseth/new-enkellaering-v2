---
tittel: Standardform
rekkefølge: 3
---
Et tall på standardform skrives som et tall mellom 1 og 10 ganget med en tierpotens. Det gjør store og små tall lette å lese, sammenligne og regne med, for eksempel i overslag over befolkning, forbruk og avstander.

## Regler
- **Standardform** ($n$ er et helt tall): $$a \cdot 10^n \qquad 1 \leq a < 10$$

  Et tall på standardform har to faktorer. Den første, $a$, er et tall fra og med 1 og opp til 10, men ikke 10. Den andre er en tierpotens $10^n$, der $n$ er et helt tall. Eksponenten $n$ sier hvor mange plasser kommaet er flyttet.

  Store tall får positiv $n$. Små tall mellom 0 og 1 får negativ $n$. Med standardform ser du størrelsen med en gang, og du slipper å telle nuller.

  Eksempel: Norge har omtrent $5\,500\,000$ innbyggere. På standardform er det $5{,}5 \cdot 10^6$. En bakterie kan være omtrent $0{,}000\,002$ m lang, altså $2 \cdot 10^{-6}$ m.

  Mange kalkulatorer og regneark viser $5{,}5 \cdot 10^6$ som 5,5E6. E-en betyr «ganger 10 opphøyd i».

  Vanlig feil: $55 \cdot 10^5$ har riktig verdi, men er ikke standardform, for 55 er større enn 10. Det samme gjelder $0{,}55 \cdot 10^7$, for 0,55 er mindre enn 1.
- **Gange tall på standardform**: $$\left(a \cdot 10^m\right) \cdot \left(b \cdot 10^n\right) = (a \cdot b) \cdot 10^{m + n}$$

  Når du ganger to tall på standardform, ganger du faktorene for seg og tierpotensene for seg. Tierpotensene ganges med potensregelen $a^m \cdot a^n = a^{m + n}$, så eksponentene legges sammen.

  Det er lov fordi rekkefølgen ikke spiller noen rolle når alt er ganging. Du kan stokke om og samle like ting.

  Eksempel: en kommune har $2{,}5 \cdot 10^4$ innbyggere. Hver kaster i snitt omtrent $4 \cdot 10^2$ kg avfall i året. Til sammen blir det

  $$\left(2{,}5 \cdot 10^4\right) \cdot \left(4 \cdot 10^2\right) = (2{,}5 \cdot 4) \cdot 10^{4 + 2} = 10 \cdot 10^6 = 1 \cdot 10^7$$

  altså omtrent $1 \cdot 10^7$ kg. Faktoren ble 10, så vi justerte til slutt.

  Med negative eksponenter går det på samme måte: $\left(2 \cdot 10^6\right) \cdot \left(3 \cdot 10^{-4}\right) = 6 \cdot 10^{6 + (-4)} = 6 \cdot 10^2$.

  Vanlig feil: å gange eksponentene i stedet for å legge dem sammen. En annen feil er å glemme å justere når faktoren blir 10 eller mer.
- **Dele tall på standardform**: $$\frac{a \cdot 10^m}{b \cdot 10^n} = \frac{a}{b} \cdot 10^{m - n}$$

  Når du deler to tall på standardform, deler du faktorene for seg og tierpotensene for seg. Tierpotensene deles med potensregelen $\frac{a^m}{a^n} = a^{m - n}$. Du trekker eksponenten i nevneren fra eksponenten i telleren.

  Eksempel: hvor lang tid bruker lyset fra sola til jorda? Avstanden er omtrent $1{,}5 \cdot 10^{11}$ m, og lyset går omtrent $3 \cdot 10^8$ m per sekund.

  $$\frac{1{,}5 \cdot 10^{11}}{3 \cdot 10^8} = \frac{1{,}5}{3} \cdot 10^{11 - 8} = 0{,}5 \cdot 10^3 = 5 \cdot 10^2$$

  Lyset bruker omtrent 500 sekunder, litt over 8 minutter. Her ble faktoren mindre enn 1, så vi justerte: $0{,}5 \cdot 10^3 = 5 \cdot 10^2$.

  Bruk regelen når du skal finne hvor mange ganger et tall går opp i et annet, eller fordele en stor mengde på mange.

  Vanlig feil: å trekke fra feil når eksponenten i nevneren er negativ. $\frac{10^3}{10^{-2}} = 10^{3 - (-2)} = 10^5$, ikke $10^1$.

## Nøkkelpunkter
- Flytt kommaet: hver plass mot venstre øker eksponenten med 1. $62\,000 = 6{,}2 \cdot 10^4$ og $0{,}0035 = 3{,}5 \cdot 10^{-3}$.

  Slik skriver du et vanlig tall på standardform. Flytt kommaet til det står rett etter det første sifferet som ikke er null. Tell hvor mange plasser du flyttet det. Det antallet er eksponenten.

  Flytter du kommaet mot venstre, blir tallet mindre. Da må tierpotensen gjøre det like mye større igjen, så eksponenten blir positiv. Flytter du kommaet mot høyre, blir tallet større, og eksponenten blir negativ.

  Eksempel: $62\,000$. Kommaet står etter den siste nullen. Flytt det 4 plasser mot venstre, så står det $6{,}2$. Altså er $62\,000 = 6{,}2 \cdot 10^4$. Sjekk: $6{,}2 \cdot 10\,000 = 62\,000$.

  Eksempel: $0{,}0035$. Flytt kommaet 3 plasser mot høyre, så står det $3{,}5$. Altså er $0{,}0035 = 3{,}5 \cdot 10^{-3}$.

  Vanlig feil: å telle nullene i stedet for plassene. $62\,000$ har tre nuller, men kommaet flyttes fire plasser.
- Etter ganging kan faktoren bli større enn 10: $15 \cdot 10^3 = 1{,}5 \cdot 10^4$. Juster til slutt.

  Når du ganger to faktorer mellom 1 og 10, kan produktet bli 10 eller mer. Da er svaret ikke på standardform ennå, og du må justere.

  Slik gjør du det. Skriv faktoren selv på standardform: $15 = 1{,}5 \cdot 10^1$. Gang så tierpotensene sammen: $1{,}5 \cdot 10^1 \cdot 10^3 = 1{,}5 \cdot 10^4$. Kort sagt flytter du kommaet én plass mot venstre i faktoren og øker eksponenten med 1. Verdien endrer seg ikke, for begge er $15\,000$.

  Eksempel:

  $$\left(6 \cdot 10^5\right) \cdot \left(4 \cdot 10^2\right) = 24 \cdot 10^7 = 2{,}4 \cdot 10^8$$

  Ved deling kan det motsatte skje. Blir faktoren mindre enn 1, flytter du kommaet mot høyre og senker eksponenten: $0{,}5 \cdot 10^3 = 5 \cdot 10^2$.

  Vanlig feil: å justere feil vei, slik at $24 \cdot 10^7$ blir $2{,}4 \cdot 10^6$. Gjør du faktoren mindre, må tierpotensen bli større.
- Gjør om til samme enhet før du regner, for eksempel meter og millimeter.

  Standardform hjelper ikke hvis tallene har ulike enheter. Gjør alle tallene om til samme enhet før du ganger eller deler. Ellers blir svaret feil med en faktor 10, 100 eller 1000.

  Slik gjør du det. Velg én enhet, gjerne den som tallet du deler på har. Gjør om de andre tallene. Skriv dem på standardform, og regn. Husk at $1\text{ m} = 1000\text{ mm} = 10^3\text{ mm}$ og $1\text{ km} = 10^3\text{ m}$.

  Eksempel: hvor mange mynter som er 2 mm tykke, må stables for å bli $1{,}5$ km høye? Først gjør du om: $1{,}5\text{ km} = 1500\text{ m} = 1\,500\,000\text{ mm} = 1{,}5 \cdot 10^6\text{ mm}$. Så deler du:

  $$\frac{1{,}5 \cdot 10^6}{2} = 0{,}75 \cdot 10^6 = 7{,}5 \cdot 10^5$$

  Du trenger $7{,}5 \cdot 10^5$ mynter.

  Vanlig feil: å dele $1{,}5$ på 2 direkte og få $0{,}75$ mynter. Spør deg selv om svaret er rimelig. Under én mynt for en stabel på over en kilometer kan ikke stemme.
- I overslag: rund av til ett eller to sifre, og skriv «omtrent».

  Et overslag er en rask beregning som gir riktig størrelsesorden. Du trenger ikke et nøyaktig svar, bare et svar du kan stole på. Derfor runder du av tallene til ett eller to sifre som er lette å regne med.

  Avrundingen gjør svaret unøyaktig. Skriv derfor «omtrent» eller bruk tegnet $\approx$, så leseren vet at svaret er avrundet. Rund gjerne ett tall opp og et annet ned, så jevner feilene seg litt ut.

  Slik gjør du det. Rund av hvert tall. Skriv tallene på standardform. Regn i hodet, og skriv svaret med ett eller to sifre.

  Eksempel: en by har $52\,300$ innbyggere, og hver bruker i snitt 185 liter vann per døgn. Rund av til $5 \cdot 10^4$ og $2 \cdot 10^2$:

  $$5 \cdot 10^4 \cdot 2 \cdot 10^2 = 10 \cdot 10^6 = 1 \cdot 10^7$$

  Byen bruker omtrent $1 \cdot 10^7$ liter per døgn. Det nøyaktige svaret er $9\,675\,500$ liter, så overslaget er godt.

  Vanlig feil: å skrive alle sifrene fra kalkulatoren i et overslag. Det gir inntrykk av en nøyaktighet som tallene ikke har.

## Eksamensoppgaver
### eksamen-2: Vannforbruk i en by
- eksamen: 2P-Y vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v24-LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
I en by bor det omtrent 300 000 mennesker. Hver person bruker i gjennomsnitt 180 liter vann per døgn. Omtrent hvor mange liter vann blir dette på én måned med 30 døgn? Skriv svaret på standardform.

##### Hint
Skriv hvert tall på standardform, og gang sammen tallene og tierpotensene hver for seg.

##### Løsning
$$3 \cdot 10^5 \cdot 1{,}8 \cdot 10^2 \cdot 3 \cdot 10^1 = (3 \cdot 1{,}8 \cdot 3) \cdot 10^{8} = 16{,}2 \cdot 10^8 = 1{,}62 \cdot 10^9$$
Det blir omtrent $1{,}6 \cdot 10^9$ liter.

### eksamen-3: Et tårn av papirark
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 2
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
Mount Everest er 8849 m høyt. Et papirark er 0,1 mm tykt. Omtrent hvor mange ark må du stable for at stabelen skal bli like høy som fjellet? Skriv svaret på standardform.

##### Hint
Gjør meter om til millimeter først.

##### Løsning
$8849\text{ m} = 8\,849\,000\text{ mm} = 8{,}849 \cdot 10^6\text{ mm}$.
$$\frac{8{,}849 \cdot 10^6}{1 \cdot 10^{-1}} = 8{,}849 \cdot 10^7$$
Du trenger omtrent $8{,}8 \cdot 10^7$ ark.

### eksamen-4: Regn ut uten kalkulator
- eksamen: 2P-Y vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 7
- poeng: 1
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v26-LK20.pdf
- side: 4
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Regn ut $$4\,000\,000 \cdot 0{,}000\,015$$

##### Hint
Skriv begge tallene på standardform.

##### Løsning
$$4 \cdot 10^6 \cdot 1{,}5 \cdot 10^{-5} = 6 \cdot 10^1 = 60$$

## Øvingsoppgaver
### oving-4: Gang to tall på standardform
- nivå: lett

#### a)
Regn ut $\left(3 \cdot 10^4\right) \cdot \left(5 \cdot 10^{-7}\right)$, og skriv svaret på standardform.

##### Hint
Gang $3 \cdot 5$ og legg sammen eksponentene. Juster hvis faktoren blir 10 eller mer.

##### Løsning
$$15 \cdot 10^{-3} = 1{,}5 \cdot 10^{-2}$$

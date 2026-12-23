---
tittel: Spredningsmål
rekkefølge: 2
---
Spredningsmålene variasjonsbredde, kvartilbredde og standardavvik sier hvor mye dataene varierer. To datasett kan ha samme gjennomsnitt, men svært ulik spredning.

## Regler
- **Variasjonsbredde**: $$\text{variasjonsbredde} = \text{største verdi} - \text{minste verdi}$$

  Variasjonsbredden er avstanden mellom den største og den minste verdien. Den forteller hvor langt dataene strekker seg. Den er rask å regne ut, men den ser bare på to av verdiene.

  Eksempel: Temperaturen klokka 12 en uke i april var 4, 7, 9, 3, 8, 12 og 6 grader.

  $$\text{variasjonsbredde} = 12 - 3 = 9 \text{ grader}$$

  Bruk variasjonsbredden for å få et raskt inntrykk av spredningen.

  Vanlig feil: å svare «fra 3 til 12». Variasjonsbredden er ett tall, differansen 9. En annen feil er å bruke det første og det siste tallet i lista uten å finne det største og det minste.
- **Kvartilbredde** ($Q_1$ er medianen av den nedre halvdelen, $Q_3$ medianen av den øvre halvdelen): $$\text{kvartilbredde} = Q_3 - Q_1$$

  Kvartilene deler de sorterte dataene i fire like store deler. $Q_1$ er den nedre kvartilen og $Q_3$ den øvre. Mellom $Q_1$ og $Q_3$ ligger den midterste halvdelen av dataene. Kvartilbredden er hvor bred denne midterste halvdelen er.

  Slik gjør du det:

  1. Sorter dataene og finn medianen.
  2. Del dataene i en nedre og en øvre halvdel. Er antallet et oddetall, er medianen ikke med i noen av halvdelene.
  3. $Q_1$ er medianen av den nedre halvdelen, og $Q_3$ er medianen av den øvre.
  4. Regn ut $Q_3 - Q_1$.

  Eksempel: 2, 3, 5, 6, 8, 9, 11 og 14. Den nedre halvdelen er 2, 3, 5, 6, så $Q_1 = \frac{3 + 5}{2} = 4$. Den øvre halvdelen er 8, 9, 11, 14, så $Q_3 = \frac{9 + 11}{2} = 10$.

  $$\text{kvartilbredde} = 10 - 4 = 6$$
- **Standardavvik** ($n$ observasjoner, gjennomsnitt $\bar{x}$): $$s = \sqrt{\frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \dots + (x_n - \bar{x})^2}{n}}$$

  Standardavviket $s$ måler hvor langt verdiene i snitt ligger fra gjennomsnittet $\bar{x}$. $x_1, x_2, \dots, x_n$ er de $n$ observasjonene.

  Hvorfor ser formelen slik ut? Avstanden fra en verdi til gjennomsnittet er $x - \bar{x}$. Noen avstander er positive og noen negative, og summen av dem blir alltid 0. Derfor opphøyer du hver avstand i andre, så alle blir positive. Så tar du gjennomsnittet. Til slutt tar du kvadratroten, så svaret får samme enhet som dataene.

  Eksempel: 4, 6, 8, 10 og 12. Gjennomsnittet er 8. Avstandene er $-4, -2, 0, 2, 4$, og kvadratene er $16, 4, 0, 4, 16$.

  $$s = \sqrt{\frac{16 + 4 + 0 + 4 + 16}{5}} = \sqrt{8} \approx 2{,}83$$

  Vanlig feil: å glemme å ta kvadratroten til slutt, eller å glemme å kvadrere avstandene.

## Nøkkelpunkter
- Sentralmål sier hva som er typisk. Spredningsmål sier hvor mye verdiene varierer rundt det typiske.

  Et sentralmål forteller hva som er typisk, for eksempel gjennomsnittet. Men to datasett kan ha samme gjennomsnitt og likevel være svært ulike. Spredningsmålet viser om verdiene ligger tett samlet eller er spredt utover.

  Eksempel: To fotballag har scoret dette antallet mål i fire kamper:

  - Lag A: 2, 2, 3, 3
  - Lag B: 0, 0, 5, 5

  Begge lagene har gjennomsnitt 2,5 mål. Variasjonsbredden er 1 for lag A og 5 for lag B. Lag A er jevnt. Lag B scorer enten mye eller ingenting.

  Tips: Oppgi alltid både et sentralmål og et spredningsmål når du skal beskrive et datasett.
- Variasjonsbredden påvirkes sterkt av én ekstrem verdi. Kvartilbredden gjør det ikke, fordi den bare ser på den midterste halvdelen.

  Variasjonsbredden bruker bare den største og den minste verdien. Én ekstrem verdi kan derfor gjøre den mye større. Kvartilbredden ser bare på den midterste halvdelen av dataene. De ekstreme verdiene ligger utenfor, så de påvirker den nesten ikke.

  Eksempel: Sju elever leste 3, 4, 4, 5, 5, 6 og 8 bøker i fjor. Variasjonsbredden er $8 - 3 = 5$. $Q_1 = 4$ og $Q_3 = 6$, så kvartilbredden er 2.

  Bytt ut 8 med 30. Nå er variasjonsbredden $30 - 3 = 27$. Den øvre halvdelen er 5, 6, 30, så $Q_3$ er fortsatt 6. Kvartilbredden er fortsatt 2.

  Velg kvartilbredden når datasettet har noen få verdier som skiller seg mye ut.
- Standardavviket måler omtrent hvor langt verdiene i snitt ligger fra gjennomsnittet. Regn det ut i regneark (funksjonen STDAV.P) eller GeoGebra når datasettet er stort.

  Standardavviket er et mål på hvor langt verdiene typisk ligger fra gjennomsnittet. Et lite standardavvik betyr at verdiene ligger tett rundt gjennomsnittet. Et stort standardavvik betyr at de er spredt.

  For hånd tar det lang tid med mange verdier. Bruk regneark når datasettet er stort.

  Slik gjør du det i regneark:

  1. Skriv dataene i én kolonne, for eksempel A2 til A21.
  2. Skriv `=STDAV.P(A2:A21)` i en tom celle.

  Eksempel: For dataene 4, 6, 8, 10 og 12 gir `STDAV.P` svaret 2,83. Gjennomsnittet er 8, og verdiene ligger omtrent 2,8 unna det i snitt.

  Vanlig feil: å bruke `STDAV.S` i stedet for `STDAV.P`. Den deler på $n - 1$ i stedet for $n$ og gir et litt større tall, her 3,16.
- Sammenlign to grupper med både et sentralmål og et spredningsmål, og skriv konklusjonen med ord.

  Når du sammenligner to grupper, holder det ikke å se på gjennomsnittet. Grupper kan ha likt gjennomsnitt, men svært ulik spredning. Bruk derfor ett sentralmål og ett spredningsmål, og forklar hva tallene betyr.

  Slik gjør du det:

  1. Regn ut det samme sentralmålet for begge gruppene.
  2. Regn ut det samme spredningsmålet for begge gruppene.
  3. Skriv én setning om hva som er typisk, og én om spredningen.

  Eksempel: To nettbutikker har brukt så mange dager på å levere fem pakker:

  - Butikk A: 2, 3, 3, 4, 3
  - Butikk B: 1, 1, 6, 5, 2

  Begge har gjennomsnitt 3 dager. Variasjonsbredden er 2 for A og 5 for B.

  Konklusjon: «Begge butikkene bruker i gjennomsnitt 3 dager. Leveringstiden varierer mye mer hos B, så hos A vet du bedre når pakken kommer.»

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Sammenlign to klasser
- nivå: middels
- regel: variasjonsbredde, kvartilbredde

#### a)
Sju elever i 9A og sju elever i 9B har registrert hvor mange timer de trener i uka:

- 9A: 3, 4, 4, 5, 5, 6, 8
- 9B: 1, 2, 5, 5, 6, 7, 9

Finn gjennomsnitt, median, variasjonsbredde og kvartilbredde for begge klassene. Sammenlign klassene.

##### Hint
Med sju tall er medianen tall nummer 4. Den nedre halvdelen er de tre første tallene, og den øvre halvdelen er de tre siste.

##### Løsning
9A: $\bar{x} = \frac{35}{7} = 5$, median 5, variasjonsbredde $8 - 3 = 5$, $Q_1 = 4$, $Q_3 = 6$, kvartilbredde 2.

9B: $\bar{x} = \frac{35}{7} = 5$, median 5, variasjonsbredde $9 - 1 = 8$, $Q_1 = 2$, $Q_3 = 7$, kvartilbredde 5.

Klassene trener like mye i gjennomsnitt, og medianen er den samme. I 9B er spredningen mye større: noen trener svært lite og noen svært mye. I 9A trener elevene mer likt.

##### Svar
[9A gjennomsnitt] tall: 5
[9A median] tall: 5
[9A variasjonsbredde] tall: 5
[9A kvartilbredde] tall: 2
[9B gjennomsnitt] tall: 5
[9B median] tall: 5
[9B variasjonsbredde] tall: 8
[9B kvartilbredde] tall: 5

### oving-4: Standardavvik for hånd
- nivå: vanskelig
- regel: standardavvik

#### a)
Finn standardavviket til datasettet 2, 4, 4, 4, 5, 5, 7, 9.

##### Hint
Finn gjennomsnittet først. Regn så ut $(x - \bar{x})^2$ for hver verdi, finn gjennomsnittet av disse og ta kvadratroten.

##### Løsning
$$\bar{x} = \frac{40}{8} = 5$$
Kvadrerte avvik: $9, 1, 1, 1, 0, 0, 4, 16$. Summen er 32.
$$s = \sqrt{\frac{32}{8}} = \sqrt{4} = 2$$

##### Svar
tall: 2

## Flervalg
### flervalg-1
- regel: variasjonsbredde

Hva er variasjonsbredden til 5, 12, 3, 8 og 10?

- [x] 9
  Riktig. Største verdi er 12 og minste er 3, så $12 - 3 = 9$.
- [ ] 5
  Du har brukt det første og det siste tallet i lista, $10 - 5$. Finn den største og den minste verdien.
- [ ] 15
  Du har lagt sammen største og minste verdi. Variasjonsbredden er differansen.
- [ ] 7,6
  Det er gjennomsnittet. Variasjonsbredden er største verdi minus minste verdi.

### flervalg-2
- regel: variasjonsbredde

Den laveste temperaturen i en uke var $-4$ °C, og den høyeste var $6$ °C. Hva er variasjonsbredden?

- [x] 10 °C
  Riktig. $6 - (-4) = 6 + 4 = 10$ °C.
- [ ] 2 °C
  Du har regnet $6 - 4$ og glemt minustegnet. $6 - (-4) = 10$.
- [ ] 1 °C
  Du har tatt gjennomsnittet, $\frac{-4 + 6}{2}$. Variasjonsbredden er største minus minste verdi.
- [ ] −10 °C
  Du har trukket den største fra den minste. Variasjonsbredden er største minus minste, og den er aldri negativ.

### flervalg-3
- regel: kvartilbredde

Hva er kvartilbredden til 1, 3, 4, 6, 7, 8, 10 og 12?

- [x] 5,5
  Riktig. Nedre halvdel er 1, 3, 4, 6, så $Q_1 = \frac{3 + 4}{2} = 3{,}5$. Øvre halvdel er 7, 8, 10, 12, så $Q_3 = \frac{8 + 10}{2} = 9$. $9 - 3{,}5 = 5{,}5$.
- [ ] 11
  Det er variasjonsbredden, $12 - 1$. Kvartilbredden er $Q_3 - Q_1$.
- [ ] 9
  9 er $Q_3$. Trekk fra $Q_1 = 3{,}5$.
- [ ] 6,5
  Det er medianen, $\frac{6 + 7}{2}$. Kvartilbredden er $Q_3 - Q_1$.

### flervalg-4
- regel: kvartilbredde

Hva er kvartilbredden til 2, 4, 5, 7, 9, 11 og 14?

- [x] 7
  Riktig. Medianen er 7. Nedre halvdel er 2, 4, 5, så $Q_1 = 4$. Øvre halvdel er 9, 11, 14, så $Q_3 = 11$. $11 - 4 = 7$.
- [ ] 12
  Det er variasjonsbredden, $14 - 2$. Kvartilbredden er $Q_3 - Q_1$.
- [ ] 4
  4 er $Q_1$. Kvartilbredden er $Q_3 - Q_1 = 11 - 4$.
- [ ] 15
  Du har lagt sammen $Q_1$ og $Q_3$. Kvartilbredden er differansen.

### flervalg-5
- regel: standardavvik

Hva er standardavviket til 4, 6 og 8?

- [x] 1,63
  Riktig. $\bar{x} = 6$. Kvadrerte avvik: 4, 0 og 4. $s = \sqrt{\frac{8}{3}} \approx 1{,}63$.
- [ ] 2,67
  Du har glemt å ta kvadratroten til slutt. $\sqrt{\frac{8}{3}} \approx 1{,}63$.
- [ ] 1,33
  Du har glemt å kvadrere avstandene og regnet $\frac{2 + 0 + 2}{3}$. Kvadrer hver avstand først.
- [ ] 2
  Du har delt på $n - 1 = 2$, som `STDAV.S` gjør. Med regelen i dette emnet deler du på $n = 3$.

### flervalg-6
- regel: standardavvik

To klasser har samme gjennomsnitt på en prøve. Klasse A har standardavvik 1,2, og klasse B har standardavvik 3,5. Hva betyr det?

- [x] Resultatene i klasse B er mer spredt enn i klasse A.
  Riktig. Et større standardavvik betyr at verdiene i snitt ligger lenger fra gjennomsnittet.
- [ ] Klasse B gjorde det bedre enn klasse A.
  Gjennomsnittet er det samme. Standardavviket sier hvor spredt resultatene er, ikke hvor gode de er.
- [ ] Klasse B har flere elever enn klasse A.
  Standardavviket sier ingenting om antall elever.
- [ ] Klasse B har høyere median enn klasse A.
  Standardavviket sier ingenting om medianen. Det måler spredning.

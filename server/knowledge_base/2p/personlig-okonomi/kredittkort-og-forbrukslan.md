---
tittel: Kredittkort og forbrukslån
rekkefølge: 3
---
Kredittkort og forbrukslån er lån uten sikkerhet, og rentene er derfor høye. Ubetalt kredittkortgjeld vokser med renters rente hver måned. Effektiv rente viser hva lånet egentlig koster per år.

## Regler
- **Renters rente** ($r$ per termin, $n$ terminer): $$K_n = K_0 \cdot (1 + r)^n$$

  $K_0$ er beløpet du starter med, $r$ er renten per termin skrevet som desimaltall, og $n$ er antall terminer. $K_n$ er beløpet etter $n$ terminer. Hver termin blir rentene lagt til gjelden. Neste termin regnes rentene av den nye, høyere gjelden. Derfor får du renter av rentene, og gjelden vokser eksponentielt.

  Bruk formelen når en gjeld eller et sparebeløp står urørt i flere terminer. $1 + r$ er vekstfaktoren.

  Eksempel: du har 8 000 kroner i kredittkortgjeld med 2 % rente per måned og betaler ingenting på 6 måneder.

  $$K_6 = 8000 \cdot 1{,}02^6 \approx 9009 \text{ kroner}$$

  Gjelden har vokst med omtrent 1 009 kroner.

  Vanlig feil: å regne $8000 \cdot 0{,}02 \cdot 6 = 960$ kroner i renter. Da glemmer du at rentene også gir renter. En annen feil er å sette inn $r = 2$ i stedet for $r = 0{,}02$.
- **Effektiv årlig rente** (fra månedlig rente $r_m$): $$r_{\text{eff}} = (1 + r_m)^{12} - 1$$

  $r_m$ er renten per måned som desimaltall. Rentene legges til gjelden hver måned. Over 12 måneder blir vekstfaktoren derfor $(1 + r_m)^{12}$. Trekker du fra 1, står du igjen med økningen for hele året. Det er den effektive årlige renten.

  Bruk effektiv rente for å sammenligne lån og kredittkort. Den viser hva gjelden faktisk vokser med på ett år.

  Eksempel: et kredittkort har 1,5 % rente per måned.

  $$r_{\text{eff}} = 1{,}015^{12} - 1 \approx 0{,}196$$

  Den effektive renten er omtrent 19,6 % per år.

  Vanlig feil: å gange månedsrenten med 12, altså $1{,}5\,\% \cdot 12 = 18\,\%$. Det glemmer at rentene hver måned regnes av en stadig større gjeld. Den effektive renten blir derfor høyere.
- **Restgjeld etter en måned** (terminbeløp $T$): $$\text{ny restgjeld} = \text{restgjeld} \cdot (1 + r_m) - T$$

  Hver måned skjer to ting. Først legges månedens renter til gjelden. Det er derfor vi ganger med $1 + r_m$. Så betaler du terminbeløpet $T$, som trekkes fra. Det som er igjen, er den nye restgjelden.

  Den delen av terminbeløpet som ikke går til renter, er avdraget. Det er bare avdraget som gjør gjelden mindre.

  Eksempel: restgjelden er 20 000 kroner, renten er 1,8 % per måned, og du betaler 1 500 kroner.

  $$\text{ny restgjeld} = 20\,000 \cdot 1{,}018 - 1500 = 20\,360 - 1500 = 18\,860$$

  Rentene var 360 kroner, så avdraget var $1500 - 360 = 1140$ kroner.

  Bruk regelen igjen og igjen, gjerne i et regneark der hver rad bruker restgjelden fra raden over.

  Vanlig feil: å trekke fra terminbeløpet før du regner renter. Rentene regnes av gjelden før betalingen.

## Nøkkelpunkter
- 1,9 % per måned høres lite ut, men gir over 25 % effektiv rente per år.

  En månedsrente ser liten ut fordi den gjelder bare én måned. For å sammenligne med andre lån må du regne den om til en årlig rente. Siden rentene legges til hver måned, vokser gjelden med renters rente.

  Slik regner du:
  1. Gjør månedsrenten om til en vekstfaktor: $1 + 0{,}019 = 1{,}019$.
  2. Opphøy i 12 for å få vekstfaktoren for et år.
  3. Trekk fra 1 og gjør om til prosent.

  $$1{,}019^{12} - 1 \approx 0{,}253 = 25{,}3\,\%$$

  Eksempel: har du 10 000 kroner i kredittkortgjeld og betaler ingenting på et år, skylder du $10\,000 \cdot 1{,}019^{12} \approx 12\,534$ kroner. Det koster altså over 2 500 kroner i renter å låne 10 000 kroner i ett år.

  Vanlig feil: å tro at renten er $1{,}9\,\% \cdot 12 = 22{,}8\,\%$. Det riktige svaret er høyere.
- Rentefri periode: betaler du hele kredittkortregningen innen forfall, betaler du ingen renter.

  Med et kredittkort låner du penger fra kortselskapet hver gang du handler. Kjøpene samles på en regning. Betaler du hele regningen innen forfallsdatoen, er lånet gratis. Betaler du bare en del, begynner rentene å løpe på resten. Da blir kortet et dyrt lån.

  Slik bruker du kortet uten å betale renter:
  1. Handle bare for penger du har.
  2. Betal hele regningen, ikke bare minstebeløpet.
  3. Betal innen forfall.

  Eksempel: regningen er på 6 000 kroner. Betaler du alt, betaler du 0 kroner i renter. Betaler du bare 2 000 kroner og renten er 1,9 % per måned, får du

  $$4000 \cdot 0{,}019 = 76 \text{ kroner}$$

  i renter den første måneden. Rentene fortsetter så lenge gjelden står.

  Vanlig feil: å tro at det er nok å betale minstebeløpet. Da blir resten av gjelden stående, og den vokser med høy rente.
- Gebyrer og etableringskostnader er med i den effektive renten. Sammenlign lån ved å sammenligne effektiv rente.

  Den nominelle renten er bare én del av prisen for et lån. Mange lån har også et etableringsgebyr når du tar opp lånet, og et termingebyr hver måned. Den effektive renten tar med både rentene og alle gebyrene. Derfor viser den hva lånet faktisk koster per år.

  Slik sammenligner du lån:
  1. Finn den effektive renten for hvert lån.
  2. Velg lånet med lavest effektiv rente, hvis lånebeløp og nedbetalingstid er like.
  3. Se ikke bare på den nominelle renten i reklamen.

  Eksempel: du låner 10 000 kroner i ett år og betaler alt tilbake på en gang. Renten er 10 %, og etableringsgebyret er 500 kroner. Da betaler du $1000 + 500 = 1500$ kroner for lånet. Det tilsvarer

  $$\frac{1500}{10\,000} \cdot 100\,\% = 15\,\%$$

  Den virkelige kostnaden er 15 %, selv om renten er oppgitt som 10 %.

  Vanlig feil: å velge lånet med lavest nominell rente uten å se på gebyrene.
- Et lite terminbeløp gir lang nedbetalingstid og mye renter. Er terminbeløpet mindre enn rentene, vokser gjelden.

  Terminbeløpet dekker først rentene. Bare det som er igjen, går til avdrag. Er terminbeløpet lite, blir avdraget lite. Da tar det lang tid å betale ned lånet, og du betaler renter av en stor gjeld lenge. Er terminbeløpet mindre enn rentene, blir avdraget negativt. Da vokser gjelden selv om du betaler hver måned.

  Slik sjekker du terminbeløpet:
  1. Regn ut månedens renter: restgjeld ganget med månedsrenten.
  2. Sammenlign med terminbeløpet.
  3. Avdraget er terminbeløpet minus rentene.

  Eksempel: gjelden er 30 000 kroner, og renten er 2 % per måned. Rentene er $30\,000 \cdot 0{,}02 = 600$ kroner. Betaler du 500 kroner, blir gjelden

  $$30\,000 \cdot 1{,}02 - 500 = 30\,100 \text{ kroner}$$

  Gjelden har vokst med 100 kroner. Betaler du 1 000 kroner, går 400 kroner til avdrag, og gjelden synker til 29 600 kroner.

  Vanlig feil: å tro at gjelden alltid går ned når du betaler noe hver måned.
- Et program med en `while`-løkke kan regne ut hvor mange måneder det tar å betale ned et lån.

  En `while`-løkke gjentar noe så lenge en betingelse er sann. Her er betingelsen at det fortsatt er gjeld igjen. For hver runde regner programmet ut ny restgjeld og teller én måned til. Når gjelden er null eller mindre, stopper løkka. Telleren viser da hvor mange måneder det tok.

  Eksempel: 20 000 kroner i gjeld, 1,8 % rente per måned og 1 500 kroner i terminbeløp.

  ```python
  gjeld = 20000
  r = 0.018
  T = 1500
  måned = 0
  while gjeld > 0:
      gjeld = gjeld * (1 + r) - T
      måned = måned + 1
  print(måned)
  ```

  Programmet skriver ut `16`. Lånet er nedbetalt etter 16 måneder. Den siste måneden blir gjelden negativ, så det siste terminbeløpet er i virkeligheten mindre enn 1 500 kroner.

  Vanlig feil: å velge et terminbeløp som er mindre enn rentene. Da blir gjelden aldri null, og løkka stopper aldri. Sjekk at $T$ er større enn de første rentene, her 360 kroner.

## Eksamensoppgaver
### eksamen-4: Program for nedbetaling av et forbrukslån
- eksamen: 2P vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 7
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V23_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2P_2023_V%C3%A5r_L%C3%98SNING
- regel: restgjeld-etter-en-maned

#### a)
Jonas har tatt opp et forbrukslån på 50 000 kroner. Renten er 1,5 % per måned, og han betaler 2 500 kroner hver måned. Han har skrevet programmet nedenfor, men tallene i linje 7, 8 og 9 mangler.

```python
gjeld = 50000
rente = 1.5
termin = 2500
maaned = 0

while gjeld > 0:
    renter = 0
    avdrag = 0
    gjeld = 0
    maaned = maaned + 1
    print(maaned, round(renter), round(avdrag), round(gjeld))
```

Skriv riktige formler i linje 7, 8 og 9.

##### Hint
Rentene regnes av gjelden før betalingen. Avdraget er det som er igjen av terminbeløpet når rentene er trukket fra.

##### Løsning
```python
    renter = gjeld * rente / 100
    avdrag = termin - renter
    gjeld = gjeld - avdrag
```
Rentene er 1,5 % av gjelden, avdraget er terminbeløpet minus rentene, og den nye gjelden er den gamle minus avdraget.

#### b)
Hvor mange måneder tar det før lånet er betalt ned?

##### Hint
Kjør programmet og se på siste linje som skrives ut, eller løs det med regneark.

##### Løsning
Programmet skriver ut 24 linjer. Lånet er betalt ned etter 24 måneder. I den siste måneden blir gjelden litt negativ, så det siste terminbeløpet er i virkeligheten litt mindre enn 2 500 kroner.

##### Svar
tall: 24

## Øvingsoppgaver
### oving-4: Kredittkortgjeld som vokser
- nivå: middels
- regel: renters-rente, effektiv-arlig-rente

#### a)
Mia har 15 000 kroner i kredittkortgjeld. Renten er 1,9 % per måned. Hun betaler ingenting på et år. Hvor stor er gjelden etter 12 måneder, og hva er den effektive årlige renten?

##### Hint
Bruk renters rente med vekstfaktoren $1{,}019$.

##### Løsning
$$15\,000 \cdot 1{,}019^{12} \approx 18\,801$$
$$1{,}019^{12} - 1 \approx 0{,}253$$
Gjelden er omtrent 18 800 kroner, og den effektive renten er omtrent 25,3 % per år.

##### Svar
[gjeld etter 12 måneder (kr)] tall: 18801 ± 5
[effektiv rente (%)] tall: 25,3 ± 0,1

### oving-5: Lån eller spare?
- nivå: lett

#### a)
Kim vil kjøpe en PC til 12 000 kroner. Butikken tilbyr delbetaling med 12 terminer på 1 150 kroner. Hvor mye mer koster PC-en med delbetaling enn med kontant betaling? Gi ett råd til Kim.

##### Hint
Gang terminbeløpet med antall terminer.

##### Løsning
$$12 \cdot 1\,150 = 13\,800 \qquad 13\,800 - 12\,000 = 1\,800$$
Delbetaling koster 1 800 kroner mer. Et råd er å spare opp pengene først, eller å kjøpe en billigere PC.

## Flervalg
### flervalg-1
- regel: renters-rente

Du har 10 000 kroner i kredittkortgjeld med 2 % rente per måned og betaler ingenting på 3 måneder. Hvor stor er gjelden da?

- [x] Omtrent 10 612 kroner
  Riktig. $K_3 = 10\,000 \cdot 1{,}02^3 \approx 10\,612$.
- [ ] 10 600 kroner
  Du har regnet $10\,000 \cdot 0{,}02 \cdot 3 = 600$ kroner i renter. Da glemmer du at rentene også gir renter.
- [ ] 270 000 kroner
  Du har satt inn $r = 2$ i stedet for $r = 0{,}02$. Vekstfaktoren er $1 + 0{,}02 = 1{,}02$.
- [ ] 10 200 kroner
  Det er gjelden etter bare én måned. Etter tre måneder må du opphøye vekstfaktoren i 3.

### flervalg-2
- regel: effektiv-arlig-rente

Et kredittkort har 2 % rente per måned. Omtrent hvor stor er den effektive årlige renten?

- [x] 26,8 %
  Riktig. $1{,}02^{12} - 1 \approx 0{,}268$, altså omtrent 26,8 %.
- [ ] 24 %
  Du har ganget månedsrenten med 12. Rentene regnes hver måned av en stadig større gjeld, så den effektive renten blir høyere.
- [ ] 2 %
  2 % er renten for én måned. Den effektive renten gjelder for et helt år.
- [ ] 126,8 %
  Du har glemt å trekke fra 1. $1{,}02^{12} \approx 1{,}268$ er vekstfaktoren for et år, og økningen er $1{,}268 - 1$.

### flervalg-3
- regel: effektiv-arlig-rente

Kort A har 1,5 % rente per måned. Kort B har 19 % effektiv rente per år. Hvilket kort er billigst hvis du har gjeld på kortet i ett år?

- [x] Kort B, fordi kort A har en effektiv rente på omtrent 19,6 %.
  Riktig. $1{,}015^{12} - 1 \approx 0{,}196$. Det er litt mer enn 19 %, så kort B er billigst.
- [ ] Kort A, fordi den effektive renten er $1{,}5\,\% \cdot 12 = 18\,\%$.
  Du har ganget månedsrenten med 12. Med renters rente blir den effektive renten omtrent 19,6 %.
- [ ] Kort A, fordi 1,5 % er mye lavere enn 19 %.
  Du har sammenlignet en månedsrente med en årsrente. Regn om til effektiv årlig rente først.
- [ ] Kort B, fordi kort A har en effektiv rente på omtrent 119,6 %.
  Konklusjonen er riktig, men du har glemt å trekke fra 1. $1{,}015^{12} \approx 1{,}196$ er vekstfaktoren, og renten er omtrent 19,6 %.

### flervalg-4
- regel: restgjeld-etter-en-maned

Restgjelden er 20 000 kroner, renten er 1,8 % per måned, og du betaler 1 500 kroner. Hva er den nye restgjelden?

- [x] 18 860 kroner
  Riktig. $20\,000 \cdot 1{,}018 - 1500 = 20\,360 - 1500 = 18\,860$.
- [ ] 18 833 kroner
  Du har trukket fra terminbeløpet før du regnet renter, $18\,500 \cdot 1{,}018$. Rentene regnes av gjelden før betalingen.
- [ ] 18 500 kroner
  Du har glemt rentene. Først legges månedens renter til, så trekkes terminbeløpet fra.
- [ ] 21 860 kroner
  Du har lagt til terminbeløpet. Det du betaler, skal trekkes fra gjelden.

### flervalg-5
- regel: restgjeld-etter-en-maned

Gjelden er 30 000 kroner, og renten er 2 % per måned. Du betaler 500 kroner. Hva skjer med gjelden denne måneden?

- [x] Den øker til 30 100 kroner.
  Riktig. $30\,000 \cdot 1{,}02 - 500 = 30\,600 - 500 = 30\,100$. Terminbeløpet er mindre enn rentene på 600 kroner, så gjelden vokser.
- [ ] Den synker til 29 500 kroner.
  Du har glemt rentene. Rentene er 600 kroner, og det er mer enn du betaler.
- [ ] Den øker til 30 090 kroner.
  Du har trukket fra terminbeløpet før du regnet renter. Rentene regnes av gjelden før betalingen.
- [ ] Den synker til 28 900 kroner.
  Du har trukket rentene fra i stedet for å legge dem til. Rentene gjør gjelden større.

### flervalg-6
- regel: restgjeld-etter-en-maned

Restgjelden er 12 000 kroner, renten er 1,5 % per måned, og terminbeløpet er 1 000 kroner. Hvor stor del av terminbeløpet er avdrag?

- [x] 820 kroner
  Riktig. Rentene er $12\,000 \cdot 0{,}015 = 180$ kroner, så avdraget er $1000 - 180 = 820$ kroner.
- [ ] 1 000 kroner
  Hele terminbeløpet går ikke til avdrag. Først dekkes månedens renter.
- [ ] 180 kroner
  180 kroner er rentene. Avdraget er det som er igjen av terminbeløpet etter rentene.
- [ ] 11 180 kroner
  11 180 kroner er den nye restgjelden, $12\,000 \cdot 1{,}015 - 1000$. Spørsmålet spør etter avdraget.

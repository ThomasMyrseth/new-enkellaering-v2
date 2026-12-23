---
tittel: Vekstfaktor og gjentatte endringer
rekkefølge: 3
video-vekstfaktor-ved-okning: https://www.youtube.com/watch?v=yWLaOygiCLk
video-vekstfaktor-ved-nedgang: https://www.youtube.com/watch?v=Z1_zsGegtQM
---
Vekstfaktoren er tallet du ganger med når en størrelse endres med en fast prosent. Med vekstfaktor kan du regne ut flere endringer etter hverandre i én operasjon.

## Regler
- **Vekstfaktor ved økning** med $p$ %: $$V = 1 + \frac{p}{100}$$

  Den gamle verdien er 100 %, altså 1. Øker den med $p$ prosent, blir den nye verdien $100 + p$ prosent av den gamle. Som desimaltall er det $1 + \frac{p}{100}$. Det er vekstfaktoren $V$.

  Eksempel: En økning på 4 % gir

  $$V = 1 + \frac{4}{100} = 1{,}04$$

  En økning på 25 % gir $V = 1{,}25$, og en økning på 150 % gir $V = 2{,}5$.

  Vekstfaktoren ved økning er alltid større enn 1. Bruk den til lønnsøkning, prisøkning og rente.

  Vanlig feil: å skrive $V = 1{,}4$ for en økning på 4 %. $1{,}4$ betyr en økning på 40 %.
- **Vekstfaktor ved nedgang** med $p$ %: $$V = 1 - \frac{p}{100}$$

  Ved nedgang er den nye verdien $100 - p$ prosent av den gamle. Som desimaltall er det $1 - \frac{p}{100}$. Vekstfaktoren ved nedgang ligger mellom 0 og 1. Den brukes for rabatt, verdifall og nedgang i folketall.

  Eksempel: En vare får 30 % rabatt.

  $$V = 1 - \frac{30}{100} = 0{,}70$$

  Du betaler 70 % av prisen.

  Vanlig feil: å bruke $V = 0{,}3$ for 30 % nedgang. $0{,}3$ er delen du sparer, ikke delen du betaler. Pass også på små prosenter: 8 % nedgang gir $V = 0{,}92$, ikke $0{,}8$.
- **Ny verdi**: $$\text{ny verdi} = \text{gammel verdi} \cdot V$$

  Når du ganger med vekstfaktoren, gjør du hele endringen i ett steg. Du trenger ikke først finne endringen i kroner og så legge til eller trekke fra.

  Eksempel: Månedslønna er 32 000 kroner og øker med 3 %.

  $$\text{ny lønn} = 32\,000 \cdot 1{,}03 = 32\,960$$

  Uten vekstfaktor finner du først at 3 % av 32 000 er 960 kroner, og så $32\,000 + 960 = 32\,960$. Svaret blir det samme, men med vekstfaktoren blir regningen kortere. Den er også lett å bruke i regneark.

  Vanlig feil: å gange med $0{,}03$. Da får du bare økningen på 960 kroner, ikke den nye lønna.
- **Flere ulike endringer**: $$\text{ny verdi} = \text{startverdi} \cdot V_1 \cdot V_2 \cdot \ldots \cdot V_k$$

  Når en størrelse endres flere ganger, starter hver nye endring fra verdien etter den forrige. Derfor ganger du med den ene vekstfaktoren etter den andre. Rekkefølgen har ingen betydning for svaret.

  Eksempel: En jakke koster 2000 kroner. Prisen øker med 10 %, og så får du 20 % rabatt.

  $$\text{ny pris} = 2000 \cdot 1{,}10 \cdot 0{,}80 = 1760$$

  Den samlede vekstfaktoren er $1{,}10 \cdot 0{,}80 = 0{,}88$. Prisen er altså 12 % lavere enn før, ikke 10 %.

  Vanlig feil: å legge sammen prosentene, $10 - 20 = -10$ %. Det gir 1800 kroner, som er feil.
- **Samme endring $n$ ganger**: $$K_n = K_0 \cdot V^n$$

  Når den samme vekstfaktoren brukes mange ganger, kan du skrive den gjentatte gangingen som en potens. $K_0$ er startverdien, $V$ er vekstfaktoren, $n$ er antall perioder, og $K_n$ er verdien etter $n$ perioder. Dette kalles eksponentiell vekst.

  Eksempel: Du setter 10 000 kroner i banken til 3 % rente per år.

  $$K_5 = 10\,000 \cdot 1{,}03^5 \approx 11\,593$$

  Etter 5 år har du omtrent 11 593 kroner. Hvert år regnes renten av et større beløp enn året før. Det kalles renters rente.

  Vanlig feil: å regne $10\,000 \cdot 1{,}15$ fordi $5 \cdot 3 = 15$. Det gir 11 500 kroner og tar ikke med renters rente.
- **Tilbake til verdien før endringen**: $$\text{gammel verdi} = \frac{\text{ny verdi}}{V}$$

  Den nye verdien er den gamle ganget med $V$. Da finner du den gamle ved å dele på $V$, fordi deling opphever ganging.

  Eksempel: En sofa koster 6000 kroner etter 20 % rabatt. Hva var prisen før rabatten?

  $$\text{gammel pris} = \frac{6000}{0{,}80} = 7500$$

  Sjekk: $7500 \cdot 0{,}80 = 6000$.

  Samme metode gir prisen uten mva. Der er $V = 1{,}25$, og du deler på $1{,}25$.

  Vanlig feil: å legge 20 % til 6000. $6000 \cdot 1{,}20 = 7200$ kroner er feil. Rabatten var 20 % av den gamle prisen, ikke av den nye.

## Nøkkelpunkter
- 10 % opp og så 10 % ned gir ikke samme pris: $1{,}10 \cdot 0{,}90 = 0{,}99$, altså 1 % lavere enn før.

  Den andre endringen regnes av en annen verdi enn den første. Økningen på 10 % er 10 % av den lave prisen. Nedgangen på 10 % er 10 % av den høye prisen, og den er derfor større i kroner. Til sammen ender du lavere enn du startet.

  Eksempel: En vare koster 500 kroner.

  $$500 \cdot 1{,}10 = 550 \qquad 550 \cdot 0{,}90 = 495$$

  Prisen øker med 50 kroner og synker så med 55 kroner. Den ender på 495 kroner, som er 1 % lavere enn 500.

  Den samlede vekstfaktoren $1{,}10 \cdot 0{,}90 = 0{,}99$ viser det samme uten kroner. Rekkefølgen spiller ingen rolle: 10 % ned og så 10 % opp gir også $0{,}99$.
- Du kan ikke legge sammen prosentene ved flere endringer. Gang vekstfaktorene.

  Hver prosent regnes av en ny verdi. Derfor kan du ikke legge prosentene sammen. Gang vekstfaktorene i stedet. Da får du én samlet vekstfaktor for alle endringene.

  Slik gjør du det steg for steg. Skriv vekstfaktoren for hver endring. Gang dem sammen. Les av den samlede endringen. Er produktet $1{,}12$, er det en økning på 12 %. Er det $0{,}95$, er det en nedgang på 5 %.

  Eksempel: En aksje stiger 20 % én dag og 20 % dagen etter.

  $$1{,}20 \cdot 1{,}20 = 1{,}44$$

  Den samlede økningen er 44 %, ikke 40 %.

  Vanlig feil: å legge sammen og få 40 %. Den andre økningen regnes av en verdi som allerede er 20 % høyere. Derfor blir den større i kroner.
- Finn verdien før en endring ved å dele på vekstfaktoren, ikke ved å trekke prosenten av den nye verdien.

  Prosenten ble regnet av den gamle verdien, ikke av den nye. Trekker du prosenten fra den nye verdien, bruker du feil grunnlag. Del den nye verdien på vekstfaktoren i stedet.

  Slik gjør du det: Finn vekstfaktoren for endringen som skjedde. Del den nye verdien på vekstfaktoren. Kontroller ved å gange svaret med vekstfaktoren.

  Eksempel: Etter en lønnsøkning på 4 % tjener Sara 260 000 kroner i året. Hva tjente hun før?

  $$\frac{260\,000}{1{,}04} = 250\,000$$

  Sjekk: $250\,000 \cdot 1{,}04 = 260\,000$.

  Vanlig feil: å trekke 4 % fra 260 000. Det gir $260\,000 \cdot 0{,}96 = 249\,600$ kroner, som er 400 kroner for lite.
- Når oppgaven ber om «et uttrykk», skal du skrive regnestykket med vekstfaktorene. Du trenger ikke regne det ut på del 1.

  Når oppgaven ber om et uttrykk, vil den se at du setter opp regnestykket riktig. Startverdien og alle vekstfaktorene skal være med. Bruk en potens når den samme vekstfaktoren gjentas.

  Slik gjør du det: Skriv startverdien. Finn vekstfaktoren for hver periode. Gang dem sammen, og samle like vekstfaktorer i en potens.

  Eksempel: Et hus koster 3 000 000 kroner. Prisen stiger 5 % det første året og 2 % per år de tre neste årene. Uttrykket for prisen etter fire år er

  $$3\,000\,000 \cdot 1{,}05 \cdot 1{,}02^3$$

  Med hjelpemidler blir dette omtrent 3 342 805 kroner.

  Vanlig feil: å skrive $1{,}02 \cdot 3$ i stedet for $1{,}02^3$. Det betyr å gange med 3, ikke å bruke vekstfaktoren tre ganger.
- Se figuren [Lineær og eksponentiell vekst](kb:1p/modellering/figur/lineaer-og-eksponentiell-vekst) for hvordan en fast vekstfaktor gir eksponentiell vekst.

  Figuren viser to størrelser som begge starter på 1000. Grafen merket «Lineær» øker med et fast antall hvert år. Grafen merket «Eksponentiell» øker med en fast prosent hvert år, altså med en fast vekstfaktor.

  Med glidebryterne endrer du økningen per år for den lineære grafen og prosenten for den eksponentielle. Under grafen står formlene, verdiene etter 20 år og når den eksponentielle går forbi den lineære.

  Legg merke til at den eksponentielle kurven blir brattere og brattere. Prosenten regnes hvert år av et større tall, så økningen i antall vokser.

  Eksempel: Med 100 per år og 7 % per år er den lineære verdien 3000 etter 20 år, mens den eksponentielle er omtrent 3870. Den eksponentielle går forbi etter omtrent 11 år. Sett prosenten til 5, så ligger den lineære øverst i hele perioden.

  Vanlig feil: å tro at lineær vekst alltid vinner fordi den starter raskere. Etter lang nok tid går eksponentiell vekst alltid forbi.

## Eksamensoppgaver
### eksamen-3: Verdifall på en bil
- eksamen: 1P vår 2026
- dato: 2026-05-19
- del: 1
- oppgave: 7
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V26_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/1P_2026_V%C3%A5r_LK20_L%C3%98SNING
- regel: vekstfaktor-ved-nedgang, flere-ulike-endringer, samme-endring-n-ganger

#### a)
Ingrid har kjøpt en ny bil til 400 000 kroner. Anta at verdien faller med 15 % det første året og deretter med 8 % per år de neste fire årene.

Sett opp et uttrykk som kan brukes til å regne ut verdien av bilen etter fem år.

##### Hint
Finn vekstfaktoren for det første året og for hvert av de fire neste årene. Den siste brukes fire ganger.

##### Løsning
Vekstfaktorene er $1 - 0{,}15 = 0{,}85$ og $1 - 0{,}08 = 0{,}92$.
$$\text{verdi etter fem år} = 400\,000 \cdot 0{,}85 \cdot 0{,}92^4$$
Med hjelpemidler blir dette omtrent 243 574 kroner.

##### Svar
uttrykk: 400000 * 0,85 * 0,92^4

## Øvingsoppgaver
### oving-5: Penger i banken
- nivå: middels
- regel: vekstfaktor-ved-okning, samme-endring-n-ganger

#### a)
Emil setter 50 000 kroner i banken til 4 % rente per år. Hvor mye har han etter 6 år hvis han ikke tar ut noe?

##### Hint
Vekstfaktoren er $1{,}04$. Den brukes én gang for hvert år.

##### Løsning
$$K_6 = 50\,000 \cdot 1{,}04^6 \approx 63\,266$$
Emil har omtrent 63 266 kroner etter 6 år.

##### Svar
tall: 63266 ± 1

### oving-6: Tilbake til opprinnelig pris
- nivå: vanskelig
- regel: flere-ulike-endringer, tilbake-til-verdien-for-endringen

#### a)
En vare blir først 20 % dyrere. Senere settes prisen ned med 20 %. Hvor mange prosent må prisen nå økes med for at den skal bli lik den opprinnelige prisen?

##### Hint
Gang vekstfaktorene for å se hvor mange prosent av den opprinnelige prisen varen koster nå. Hvilken vekstfaktor tar deg tilbake til 1?

##### Løsning
$$1{,}20 \cdot 0{,}80 = 0{,}96$$
Varen koster nå 96 % av den opprinnelige prisen. Vekstfaktoren tilbake er
$$V = \frac{1}{0{,}96} \approx 1{,}0417$$
Prisen må økes med omtrent 4,2 %.

##### Svar
tall: 4,2 ± 0,05

## Flervalg
### flervalg-1
- regel: vekstfaktor-ved-okning

Hva er vekstfaktoren når en pris øker med 4 %?

- [x] $1{,}04$
  Riktig. $V = 1 + \frac{4}{100} = 1{,}04$.
- [ ] $1{,}4$
  $1{,}4$ betyr en økning på 40 %. 4 % er $0{,}04$, så $V = 1{,}04$.
- [ ] $0{,}96$
  $0{,}96$ er vekstfaktoren for en nedgang på 4 %. Ved økning legger du til: $1 + 0{,}04$.
- [ ] $4$
  Å gange med 4 firedobler prisen. Vekstfaktoren er $1 + \frac{p}{100}$.

### flervalg-2
- regel: vekstfaktor-ved-nedgang

Hva er vekstfaktoren når verdien synker med 8 %?

- [x] $0{,}92$
  Riktig. $V = 1 - \frac{8}{100} = 0{,}92$.
- [ ] $0{,}8$
  $0{,}8$ er vekstfaktoren for 20 % nedgang. 8 % er $0{,}08$, så $V = 1 - 0{,}08 = 0{,}92$.
- [ ] $0{,}08$
  $0{,}08$ er delen som forsvinner. Vekstfaktoren er delen som blir igjen: $1 - 0{,}08$.
- [ ] $1{,}08$
  $1{,}08$ er vekstfaktoren for 8 % økning. Ved nedgang trekker du fra.

### flervalg-3
- regel: ny-verdi

Sara tjener 32 000 kroner i måneden og får 3 % lønnsøkning. Hva blir den nye månedslønna?

- [x] 32 960 kroner
  Riktig. $32\,000 \cdot 1{,}03 = 32\,960$.
- [ ] 960 kroner
  Du har ganget med $0{,}03$. Da får du bare økningen, ikke den nye lønna.
- [ ] 41 600 kroner
  Du har brukt vekstfaktoren $1{,}3$, som er 30 % økning. 3 % gir $1{,}03$.
- [ ] 31 040 kroner
  Du har brukt $0{,}97$, som er 3 % nedgang. Ved lønnsøkning er vekstfaktoren $1{,}03$.

### flervalg-4
- regel: flere-ulike-endringer

En vare koster 2000 kroner. Prisen øker først med 10 %, og så settes den ned med 20 %. Hva koster varen nå?

- [x] 1760 kroner
  Riktig. $2000 \cdot 1{,}10 \cdot 0{,}80 = 1760$.
- [ ] 1800 kroner
  Du har lagt sammen prosentene, $10 - 20 = -10$ %. Den andre endringen regnes av den nye prisen, så du må gange vekstfaktorene.
- [ ] 440 kroner
  Du har brukt $0{,}20$ som vekstfaktor for nedgangen. 20 % nedgang gir $V = 0{,}80$.
- [ ] 2640 kroner
  Du har brukt $1{,}20$ for nedgangen. Ved nedgang trekker du fra: $1 - 0{,}20 = 0{,}80$.

### flervalg-5
- regel: samme-endring-n-ganger

Du setter 10 000 kroner i banken til 3 % rente per år. Omtrent hvor mye har du etter 5 år?

- [x] 11 593 kroner
  Riktig. $10\,000 \cdot 1{,}03^5 \approx 11\,593$.
- [ ] 11 500 kroner
  Du har lagt sammen rentene, $5 \cdot 3 = 15$ %. Da får du ikke med renters rente. Bruk $1{,}03^5$.
- [ ] 51 500 kroner
  Du har regnet $10\,000 \cdot 1{,}03 \cdot 5$. Vekstfaktoren skal brukes fem ganger, altså $1{,}03^5$, ikke ganges med 5.
- [ ] 11 255 kroner
  Du har brukt eksponenten 4. Etter 5 år er vekstfaktoren brukt fem ganger: $1{,}03^5$.

### flervalg-6
- regel: tilbake-til-verdien-for-endringen

Etter 20 % rabatt koster en jakke 6000 kroner. Hva kostet den før rabatten?

- [x] 7500 kroner
  Riktig. $\frac{6000}{0{,}80} = 7500$. Sjekk: $7500 \cdot 0{,}80 = 6000$.
- [ ] 7200 kroner
  Du har lagt 20 % til 6000. Rabatten var 20 % av den gamle prisen, ikke av den nye. Del på $0{,}80$.
- [ ] 4800 kroner
  Du har trukket 20 % fra 6000. Den gamle prisen må være høyere enn den nye.
- [ ] 30 000 kroner
  Du har delt på $0{,}20$. Vekstfaktoren for 20 % rabatt er $0{,}80$.

### flervalg-7
- regel: tilbake-til-verdien-for-endringen, vekstfaktor-ved-okning

Etter en prisøkning på 25 % koster en billett 500 kroner. Hva kostet den før økningen?

- [x] 400 kroner
  Riktig. $\frac{500}{1{,}25} = 400$. Sjekk: $400 \cdot 1{,}25 = 500$.
- [ ] 375 kroner
  Du har trukket 25 % fra 500. Økningen var 25 % av den gamle prisen. Del på $1{,}25$.
- [ ] 625 kroner
  Du har ganget med $1{,}25$. Da går du en økning til fremover, ikke tilbake.
- [ ] 2000 kroner
  Du har delt på $0{,}25$. Vekstfaktoren for 25 % økning er $1{,}25$.

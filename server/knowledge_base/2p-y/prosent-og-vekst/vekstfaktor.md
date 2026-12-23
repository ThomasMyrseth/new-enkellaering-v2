---
tittel: Vekstfaktor
rekkefølge: 2
---
Vekstfaktoren er tallet du ganger med ved en prosentvis endring. Den gjør det lett å regne flere endringer etter hverandre og å skille mellom lik økning i kroner og lik økning i prosent.

## Regler
- **Vekstfaktor** ($p\,\%$ økning eller nedgang): $$V = 1 + \frac{p}{100} \qquad V = 1 - \frac{p}{100}$$

  Vekstfaktoren $V$ er tallet du ganger med når en størrelse endres med $p$ prosent. Ved økning legger du $\frac{p}{100}$ til 1. Ved nedgang trekker du $\frac{p}{100}$ fra 1.

  Tallet 1 står for hele den gamle verdien, altså 100 %. Øker prisen med 25 %, har du 125 % av den gamle verdien, og det er $1{,}25$. Synker den med 25 %, har du 75 % igjen, og det er $0{,}75$.

  Eksempel: en økning på 8 % gir $V = 1 + \frac{8}{100} = 1{,}08$. En nedgang på 15 % gir $V = 1 - \frac{15}{100} = 0{,}85$. En økning på 120 % gir $V = 2{,}2$.

  Du kan også gå motsatt vei. $V = 0{,}92$ betyr en nedgang på 8 %, og $V = 1{,}035$ betyr en økning på 3,5 %.

  Vanlig feil: å bruke $V = 0{,}15$ for en nedgang på 15 %. Det er det som forsvinner, ikke det som er igjen. En annen feil er $V = 1{,}5$ for en økning på 5 %. Riktig er $V = 1{,}05$.
- **Ny verdi**: $$\text{ny verdi} = \text{gammel verdi} \cdot V$$

  Med vekstfaktoren finner du den nye verdien i én utregning. Du slipper å regne ut endringen først og så legge den til eller trekke den fra.

  Det virker fordi

  $$\text{gammel verdi} \cdot \left(1 + \frac{p}{100}\right) = \text{gammel verdi} + \text{gammel verdi} \cdot \frac{p}{100}$$

  Det første leddet er den gamle verdien, og det andre er økningen.

  Eksempel: en sykkel koster 6400 kroner og settes ned med 30 %. Vekstfaktoren er $0{,}70$.

  $$\text{ny verdi} = 6400 \cdot 0{,}70 = 4480$$

  Sykkelen koster nå 4480 kroner. Sjekk: 30 % av 6400 er 1920, og $6400 - 1920 = 4480$.

  Vanlig feil: å gange med prosenten i stedet for vekstfaktoren. $6400 \cdot 0{,}30 = 1920$ er avslaget, ikke den nye prisen.
- **Flere endringer**: $$\text{ny verdi} = \text{gammel verdi} \cdot V_1 \cdot V_2 \cdots V_n$$

  Når en størrelse endres flere ganger etter hverandre, ganger du med én vekstfaktor for hver endring. Hver endring regnes av verdien etter forrige endring, ikke av den opprinnelige verdien.

  Etter første endring er verdien $\text{gammel verdi} \cdot V_1$. Den andre endringen ganger dette med $V_2$, og så videre. Produktet $V_1 \cdot V_2 \cdots V_n$ er den samlede vekstfaktoren. Den forteller hvor mange prosent verdien har endret seg til sammen.

  Eksempel: en vare koster 500 kroner. Prisen øker først med 10 % og deretter med 20 %.

  $$500 \cdot 1{,}10 \cdot 1{,}20 = 500 \cdot 1{,}32 = 660$$

  Samlet vekstfaktor er $1{,}32$. Det er en økning på 32 %, ikke 30 %.

  Vanlig feil: å legge sammen prosentene. En økning på 10 % og så 20 % gir ikke 30 %, fordi den andre økningen regnes av en høyere pris.
- **Samme prosent $n$ ganger**: $$\text{ny verdi} = \text{gammel verdi} \cdot V^n$$

  Endres en størrelse med samme prosent hver periode, er alle vekstfaktorene like. Da kan du skrive produktet som en potens: $V \cdot V \cdots V = V^n$, der $n$ er antall perioder.

  Dette er eksponentiell vekst. Hver periode ganges verdien med det samme tallet. Derfor blir økningen i kroner større og større.

  Eksempel: du setter 10 000 kroner i banken med 4 % rente per år i 5 år.

  $$10\,000 \cdot 1{,}04^5 \approx 12\,167$$

  Du har omtrent 12 167 kroner etter 5 år. Rentene er 2167 kroner. Det er mer enn $5 \cdot 400 = 2000$ kroner, fordi du får renter på rentene.

  Vanlig feil: å regne $V \cdot n$ i stedet for $V^n$. $1{,}04 \cdot 5 = 5{,}2$ gir et helt urimelig svar. Bruk potenstasten på kalkulatoren.

## Nøkkelpunkter
- Lineær vekst: lik økning i kroner hver periode. Eksponentiell vekst: lik økning i prosent hver periode.

  Lineær vekst betyr at størrelsen øker med like mange kroner eller enheter hver periode. Eksponentiell vekst betyr at den øker med like mange prosent hver periode. Den første legger til et fast tall. Den andre ganger med en fast vekstfaktor.

  På en graf blir lineær vekst en rett linje. Eksponentiell vekst blir en kurve som blir brattere og brattere, fordi prosenten regnes av en stadig større verdi.

  Eksempel: to lønner starter på 400 000 kroner. Lønn A øker med 20 000 kroner per år. Lønn B øker med 5 % per år. Første år øker begge med 20 000 kroner. Etter 10 år er

  $$\text{A: } 400\,000 + 10 \cdot 20\,000 = 600\,000 \qquad \text{B: } 400\,000 \cdot 1{,}05^{10} \approx 651\,558$$

  Lønn B har vokst fra lønn A.

  Tips: i en tabell finner du veksttypen slik. Regn ut differansen mellom to verdier som følger etter hverandre. Er den lik hver gang, er veksten lineær. Er i stedet forholdet mellom dem likt hver gang, er veksten eksponentiell.
- Når økningen i kroner er lik, blir den prosentvise økningen mindre og mindre, fordi utgangspunktet vokser.

  Ved lineær vekst er økningen i kroner den samme hver gang. Men den prosentvise økningen regnes av verdien før økningen, og den verdien vokser hele tiden. Samme økning delt på et større tall gir en mindre prosent.

  Slik viser du det. Finn verdien i starten av hver periode. Del den faste økningen på denne verdien, og gang med $100\,\%$.

  Eksempel: en husleie er 8000 kroner og øker med 400 kroner hvert år.

  $$\frac{400}{8000} \cdot 100\,\% = 5\,\% \qquad \frac{400}{8400} \cdot 100\,\% \approx 4{,}8\,\% \qquad \frac{400}{8800} \cdot 100\,\% \approx 4{,}5\,\%$$

  Økningen i kroner er lik, men prosenten synker hvert år.

  Vanlig feil: å tro at prosenten er den samme hvert år fordi kronebeløpet er det samme. For eksponentiell vekst er det motsatt: prosenten er lik, og kronebeløpet vokser.
- En økning og en nedgang på samme prosent opphever ikke hverandre.

  Går en pris opp 20 % og så ned 20 %, havner du under startprisen. Nedgangen regnes av en høyere verdi enn økningen. Derfor blir nedgangen i kroner større enn økningen.

  Med vekstfaktorer ser du det direkte. Den samlede vekstfaktoren er $1{,}20 \cdot 0{,}80 = 0{,}96$. Det er mindre enn 1, så verdien har sunket med 4 %.

  Eksempel: en aksje er verdt 200 kroner. Den stiger 20 % til $200 \cdot 1{,}20 = 240$ kroner. Så faller den 20 % til $240 \cdot 0{,}80 = 192$ kroner. Økningen var 40 kroner, men nedgangen var 48 kroner.

  Rekkefølgen spiller ingen rolle. Først ned og så opp gir også $0{,}80 \cdot 1{,}20 = 0{,}96$.

  Vanlig feil: å svare at verdien er tilbake der den startet. Gang alltid sammen vekstfaktorene, og les av den samlede endringen.
- Finn verdien før en endring ved å dele på vekstfaktoren.

  Kjenner du verdien etter en endring og vil finne verdien før, går du baklengs. Den nye verdien er den gamle ganget med $V$. Da er den gamle verdien den nye delt på $V$:

  $$\text{gammel verdi} = \frac{\text{ny verdi}}{V}$$

  Slik gjør du det. Finn vekstfaktoren for endringen. Del den nye verdien på vekstfaktoren. Sjekk ved å gange svaret med vekstfaktoren.

  Eksempel: en jakke koster 1200 kroner etter 25 % rabatt. Hva kostet den før?

  $$\frac{1200}{0{,}75} = 1600$$

  Den kostet 1600 kroner. Sjekk: $1600 \cdot 0{,}75 = 1200$.

  Vanlig feil: å legge 25 % til den nye prisen. Da får du $1200 \cdot 1{,}25 = 1500$, som er feil. Rabatten ble regnet av den gamle prisen, ikke av den nye. Det samme gjelder moms: en pris med 25 % moms deler du på $1{,}25$ for å finne prisen uten moms.

## Eksamensoppgaver
### eksamen-4: Lik økning i kroner
- eksamen: 2P-Y vår 2023
- dato: 2023-05-23
- del: 1
- oppgave: 1
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v23-LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/2PY_2023_v%C3%A5r_L%C3%98SNING_LK20

#### a)
Prisen for en bussbillett steg fra 50 kroner i fjor til 54 kroner i år. Vis at prisen steg med 8 %.

##### Hint
Sammenlign økningen med prisen i fjor.

##### Løsning
$$\frac{54 - 50}{50} \cdot 100\,\% = \frac{4}{50} \cdot 100\,\% = 8\,\%$$

#### b)
Anta at prisen fortsetter å stige med 4 kroner hvert år. Vil prisen stige med 8 %, mindre enn 8 % eller mer enn 8 % hvert år? Argumenter.

##### Hint
Regn ut den prosentvise økningen fra 54 til 58 kroner.

##### Løsning
Økningen er alltid 4 kroner, men den regnes av en stadig høyere pris:
$$\frac{4}{54} \cdot 100\,\% \approx 7{,}4\,\% \qquad \frac{4}{58} \cdot 100\,\% \approx 6{,}9\,\%$$
Prisen stiger med mindre enn 8 % hvert år, og den prosentvise økningen blir mindre for hvert år.

## Øvingsoppgaver
### oving-2: Opp og ned
- nivå: middels
- regel: flere-endringer, vekstfaktor

#### a)
En aksje stiger med 30 % og faller deretter med 30 %. Hvor mange prosent har verdien endret seg til sammen?

##### Hint
Gang sammen vekstfaktorene $1{,}30$ og $0{,}70$.

##### Løsning
$$1{,}30 \cdot 0{,}70 = 0{,}91$$
Verdien har falt med 9 % til sammen.

##### Svar
tall: -9

## Flervalg
### flervalg-1
- regel: vekstfaktor

Hva er vekstfaktoren ved en økning på 5 %?

- [x] $1{,}05$
  Riktig. $V = 1 + \frac{5}{100} = 1{,}05$.
- [ ] $1{,}5$
  $1{,}5$ er vekstfaktoren ved en økning på 50 %. Ved 5 % er $\frac{5}{100} = 0{,}05$, så $V = 1{,}05$.
- [ ] $0{,}05$
  $0{,}05$ er bare økningen. Vekstfaktoren tar med hele den gamle verdien også: $1 + 0{,}05$.
- [ ] $0{,}95$
  $0{,}95$ er vekstfaktoren ved en nedgang på 5 %. Ved økning legger du til: $1 + 0{,}05$.

### flervalg-2
- regel: vekstfaktor

Prisen på en vare settes ned med 15 %. Hva er vekstfaktoren?

- [x] $0{,}85$
  Riktig. $V = 1 - \frac{15}{100} = 0{,}85$. Du har 85 % av prisen igjen.
- [ ] $0{,}15$
  $0{,}15$ er det som forsvinner. Vekstfaktoren er det som er igjen: $1 - 0{,}15$.
- [ ] $1{,}15$
  $1{,}15$ er vekstfaktoren ved en økning på 15 %. Ved nedgang trekker du fra: $1 - 0{,}15$.
- [ ] $0{,}985$
  $0{,}985$ er vekstfaktoren ved en nedgang på 1,5 %. 15 % er $0{,}15$, så $V = 1 - 0{,}15$.

### flervalg-3
- regel: vekstfaktor

Hva betyr vekstfaktoren $V = 0{,}92$?

- [x] En nedgang på 8 %
  Riktig. $(0{,}92 - 1) \cdot 100\,\% = -8\,\%$. Du har 92 % igjen, så 8 % har forsvunnet.
- [ ] En nedgang på 92 %
  92 % er det som er igjen, ikke det som forsvant. Nedgangen er $100\,\% - 92\,\% = 8\,\%$.
- [ ] En økning på 8 %
  En økning på 8 % gir $V = 1{,}08$. Når $V$ er mindre enn 1, er det en nedgang.
- [ ] En nedgang på $0{,}08$ %
  Du har glemt å gange med $100\,\%$. $1 - 0{,}92 = 0{,}08$, og det er 8 %.

### flervalg-4
- regel: ny-verdi, vekstfaktor

En sykkel koster 6000 kroner og settes ned med 30 %. Hva koster sykkelen nå?

- [x] 4200 kroner
  Riktig. $V = 0{,}70$, og $6000 \cdot 0{,}70 = 4200$.
- [ ] 1800 kroner
  1800 kroner er avslaget, $6000 \cdot 0{,}30$. Gang med vekstfaktoren $0{,}70$ for å få den nye prisen.
- [ ] 7800 kroner
  Du har brukt vekstfaktoren for økning, $1{,}30$. Prisen settes ned, så $V = 0{,}70$.
- [ ] 5970 kroner
  Du har trukket fra 30 kroner. Prosent er ikke kroner: $6000 \cdot 0{,}70 = 4200$.

### flervalg-5
- regel: flere-endringer

En vare koster 800 kroner. Prisen øker først med 10 % og settes så ned med 25 %. Hva koster varen nå?

- [x] 660 kroner
  Riktig. $800 \cdot 1{,}10 \cdot 0{,}75 = 660$.
- [ ] 680 kroner
  Du har slått sammen prosentene til en nedgang på 15 %. Hver endring regnes av prisen etter forrige endring, så gang vekstfaktorene.
- [ ] 220 kroner
  Du har ganget med $0{,}25$, som er nedgangen. Vekstfaktoren ved 25 % nedgang er $0{,}75$.
- [ ] 880 kroner
  Det er prisen etter bare den første endringen. Gang også med $0{,}75$ for nedgangen.

### flervalg-6
- regel: flere-endringer

En aksje stiger med 50 % og faller deretter med 50 %. Hva er den samlede endringen?

- [x] En nedgang på 25 %
  Riktig. $1{,}50 \cdot 0{,}50 = 0{,}75$, og $(0{,}75 - 1) \cdot 100\,\% = -25\,\%$.
- [ ] Ingen endring
  Du har lagt sammen prosentene. Nedgangen regnes av en høyere verdi, så den er større i kroner enn økningen.
- [ ] En nedgang på 75 %
  $0{,}75$ betyr at 75 % er igjen. Nedgangen er $100\,\% - 75\,\% = 25\,\%$.
- [ ] En økning på 25 %
  Den samlede vekstfaktoren er $0{,}75$. Den er mindre enn 1, så det er en nedgang.

### flervalg-7
- regel: samme-prosent-n-ganger

Du setter 20 000 kroner i banken med 3 % rente per år. Hvor mye har du etter 4 år?

- [x] Omtrent 22 510 kroner
  Riktig. $20\,000 \cdot 1{,}03^4 \approx 22\,510$.
- [ ] 22 400 kroner
  Du har lagt sammen til 12 %. Du får renter på rentene, så bruk $1{,}03^4$.
- [ ] 82 400 kroner
  Du har regnet $1{,}03 \cdot 4$ i stedet for $1{,}03^4$. Bruk potenstasten.
- [ ] 20 600 kroner
  Det er beløpet etter bare ett år. Etter fire år ganger du med $1{,}03$ fire ganger.

### flervalg-8
- regel: samme-prosent-n-ganger, vekstfaktor

En bil er verdt 300 000 kroner og taper 10 % av verdien hvert år. Hva er bilen verdt etter 3 år?

- [x] 218 700 kroner
  Riktig. $V = 0{,}90$, og $300\,000 \cdot 0{,}90^3 = 218\,700$.
- [ ] 210 000 kroner
  Du har lagt sammen til 30 %. Hvert år regnes tapet av en lavere verdi, så bruk $0{,}90^3$.
- [ ] 270 000 kroner
  Det er verdien etter bare ett år. Etter tre år ganger du med $0{,}90$ tre ganger.
- [ ] 300 kroner
  Du har brukt $0{,}10$, som er tapet. Vekstfaktoren er det som er igjen, $0{,}90$.

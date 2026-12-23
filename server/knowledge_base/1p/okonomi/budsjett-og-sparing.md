---
tittel: Budsjett og sparing
rekkefølge: 2
---
Et budsjett er en plan for inntekter og utgifter. Sparing med rente gir eksponentiell vekst, og med regneark eller programmering kan du se hvor lang tid det tar å nå et sparemål.

## Regler
- **Budsjett**: $$\text{overskudd} = \text{inntekter} - \text{utgifter}$$

  Et budsjett setter opp inntektene og utgiftene du regner med for en periode, for eksempel en måned. Overskuddet er det som blir igjen når alle utgiftene er betalt. Er tallet negativt, har du underskudd og bruker mer enn du tjener.

  Bruk nettoinntekten, altså det du får utbetalt etter skatt. Det er de pengene du faktisk har å bruke.

  Eksempel: Nettolønna er 21 000 kroner. Utgiftene er husleie 8500 kroner, mat 3800 kroner, transport 700 kroner og annet 5000 kroner.

  $$\text{overskudd} = 21\,000 - (8500 + 3800 + 700 + 5000) = 21\,000 - 18\,000 = 3000$$

  Overskuddet er 3000 kroner.

  Vanlig feil: å bruke bruttolønna som inntekt. Da ser budsjettet bedre ut enn det er.
- **Sparing med rente** ($p$ % per år i $n$ år): $$K_n = K_0 \cdot \left(1 + \frac{p}{100}\right)^n$$

  $K_0$ er beløpet du setter inn, $p$ er renten i prosent per år, og $n$ er antall år. Hvert år øker beløpet med $p$ %, så du ganger med vekstfaktoren $1 + \frac{p}{100}$ én gang per år. Etter $n$ år har du ganget $n$ ganger. Renten regnes også av rentene fra årene før. Det kalles renters rente, og det gir eksponentiell vekst.

  Eksempel: Du setter inn 20 000 kroner til 4 % rente i 10 år.

  $$K_{10} = 20\,000 \cdot 1{,}04^{10} \approx 29\,605$$

  Uten renters rente ville du fått $20\,000 + 10 \cdot 800 = 28\,000$ kroner. Forskjellen blir større jo lenger du sparer.

  Vanlig feil: å bruke $1{,}4$ som vekstfaktor for 4 %. Riktig er $1{,}04$.
- **Fast sparebeløp $S$ ved starten av hvert år**: $$K_{\text{ny}} = \left(K_{\text{gammel}} + S\right) \cdot \left(1 + \frac{p}{100}\right)$$

  Her setter du inn det samme beløpet $S$ hvert år. Formelen viser hva som skjer i ett år. Ved starten av året legger du $S$ til det som står på kontoen. Så får hele beløpet rente i løpet av året. Du bruker formelen én gang per år, og neste år starter du med det nye beløpet.

  Et regneark passer godt til dette. Bruk én rad per år, og kopier den samme formelen nedover.

  Eksempel: Du starter med 0 kroner og setter inn 10 000 kroner ved starten av hvert år. Renten er 3 %.

  $$K_1 = (0 + 10\,000) \cdot 1{,}03 = 10\,300$$

  $$K_2 = (10\,300 + 10\,000) \cdot 1{,}03 = 20\,909$$

  Etter to år har du 20 909 kroner.

  Vanlig feil: å regne renten før innskuddet. Da får det nye innskuddet ikke rente det året, og svaret blir for lite.

## Nøkkelpunkter
- Et budsjett er en plan, og et regnskap viser hva som faktisk skjedde. Sammenlign dem for å se hvor planen ikke holdt.

  Et budsjett lages før perioden og viser hva du tror kommer til å skje. Et regnskap føres underveis eller etterpå og viser hva som faktisk skjedde. Setter du dem ved siden av hverandre, ser du hvor planen ikke holdt. Da kan du lage et bedre budsjett neste gang.

  Slik gjør du det: Sett opp hver post med tallet fra budsjettet og tallet fra regnskapet. Regn ut avviket som regnskap minus budsjett. Et positivt avvik på en utgift betyr at du brukte mer enn planlagt.

  Eksempel: Du budsjetterte med 3500 kroner til mat. Regnskapet viser 4100 kroner.

  $$4100 - 3500 = 600$$

  Du brukte 600 kroner mer enn planlagt på mat.

  Vanlig feil: å blande begrepene. Budsjettet er planen, og regnskapet er fasiten.
- Bruk regneark med cellereferanser og formler, så oppdateres alt når du endrer ett tall.

  I et regneark kan en celle inneholde en formel som bruker tall fra andre celler. Skriver du `=B2-B3`, regner arket ut differansen mellom cellene B2 og B3. Endrer du tallet i B2, oppdateres svaret av seg selv.

  Slik gjør du det: Skriv hvert tall bare én gang, i sin egen celle. La alle utregninger være formler som peker på disse cellene. Da kan du prøve ulike tall uten å skrive om noe. Kopier formler nedover når du skal gjenta en utregning, for eksempel sparing år for år.

  Eksempel: Inntekten står i B2, og utgiftene står i B3 til B8. I B9 skriver du `=B2-SUMMER(B3:B8)`. Det gir overskuddet. Øker husleia, endrer du bare én celle, og overskuddet regnes ut på nytt.

  Vanlig feil: å skrive tall rett inn i formlene, for eksempel `=21000-18000`. Da oppdateres ingenting når du endrer et tall.
- Programmering: en `while`-løkke kan regne ut hvor mange år det tar å nå et sparemål. Les koden linje for linje og si hva hver variabel betyr.

  En `while`-løkke gjentar kodelinjene inni seg så lenge en betingelse er sann. Ved sparing er betingelsen gjerne at kontoen er mindre enn sparemålet. Hver runde i løkka er ett år. Når kontoen når målet, stopper løkka, og telleren viser antall år.

  Slik leser du koden: Finn startverdiene øverst. Se hva som skjer med hver variabel i én runde. Finn betingelsen som får løkka til å stoppe. Si til slutt hva som skrives ut.

  Eksempel: Et program starter med `konto = 10000` og `ar = 0`. Løkka `while konto < 15000:` ganger kontoen med vekstfaktoren for 5 % og øker `ar` med 1 i hver runde. Her er `konto` beløpet på kontoen, og `ar` teller år. Løkka stopper etter 9 år, fordi

  $$10\,000 \cdot 1{,}05^8 \approx 14\,775 \qquad 10\,000 \cdot 1{,}05^9 \approx 15\,513$$

  Vanlig feil: å tro at løkka stopper når kontoen er nøyaktig 15 000. Den stopper første gang betingelsen ikke er sann lenger, så sluttbeløpet er ofte litt over målet.
- «Gjør nødvendige antakelser»: skriv antakelsene tydelig, for eksempel priser og antall dager. Svaret er godt så lenge antakelsene er rimelige og utregningen stemmer.

  Noen oppgaver gir ikke alle tallene du trenger. Da må du selv velge rimelige verdier, for eksempel priser eller antall arbeidsdager. Det finnes ikke ett riktig svar. Det som teller, er at antakelsene er rimelige, at du skriver dem tydelig, og at utregningen stemmer med dem.

  Slik gjør du det: Skriv antakelsene før du regner. Begrunn dem kort hvis det trengs. Regn ut med tallene du har valgt. Skriv svaret med «med disse antakelsene».

  Eksempel: Hvor mye bruker du på buss i en måned? Anta 20 skoledager, to turer per dag og 40 kroner per tur.

  $$20 \cdot 2 \cdot 40 = 1600$$

  Med disse antakelsene bruker du 1600 kroner i måneden.

  Vanlig feil: å regne uten å skrive antakelsene. Da kan ingen se hvor tallene kommer fra.

## Eksamensoppgaver
### eksamen-3: Tolk et spareprogram
- eksamen: 1P vår 2025
- dato: 2025-05-21
- del: 1
- oppgave: 7
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V25_LK20.pdf
- side: 18
- løsningsforslag: https://matematikk.net/side/1P_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: fast-sparebelop-s-ved-starten-av-hvert-ar

#### a)
Lea har 50 000 kroner på en sparekonto. Hun har laget programmet nedenfor.

```python
konto = 50000
sparebelop = 12000
vekstfaktor = 1.04
ar = 0

while konto < 200000:
    konto = konto + sparebelop
    konto = konto * vekstfaktor
    ar = ar + 1

print(ar)
print(konto)
```

Hva forteller programmet om spareplanen til Lea?

##### Hint
Se på hva som skjer med `konto` i hver runde av løkka, og når løkka stopper.

##### Løsning
Lea setter inn 12 000 kroner hvert år, og deretter får hele beløpet 4 % rente. Løkka går så lenge kontoen har mindre enn 200 000 kroner, og `ar` teller antall år.

#### b)
Hva forteller verdiene som skrives ut?

##### Hint
Hva er verdien av `ar` og `konto` når løkka stopper?

##### Løsning
Programmet skriver ut hvor mange år det tar før kontoen har minst 200 000 kroner, og hvor mye som står på kontoen da. Kjører du programmet, får du 9 år og omtrent 203 239 kroner.

### eksamen-4: Lag frokosten selv
- eksamen: 1P vår 2025
- dato: 2025-05-21
- del: 2
- oppgave: 7
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/1P_V25_LK20.pdf
- side: 25
- løsningsforslag: https://matematikk.net/side/1P_2025_v%C3%A5r_LK20_L%C3%98SNING
- regel: budsjett

#### a)
Tobias kjøper kaffe og et rundstykke med ost på en kafé på vei til jobb hver arbeidsdag. Det koster 89 kroner. Han vurderer heller å lage frokosten hjemme og ta den med.

Gjør nødvendige antakelser og finn ut hvor mye Tobias kan spare i løpet av en måned.

##### Hint
Anta hvor mange arbeidsdager det er i en måned, og hva kaffe, rundstykke og pålegg koster per dag når han lager det selv.

##### Løsning
Antakelser: 21 arbeidsdager i måneden. Hjemmelaget: kaffe 5 kroner per kopp, rundstykke 8 kroner og ost og smør 7 kroner, altså 20 kroner per dag.
$$(89 - 20) \cdot 21 = 69 \cdot 21 = 1449$$
Med disse antakelsene sparer Tobias omtrent 1450 kroner i måneden. Andre rimelige antakelser gir et litt annet svar.

## Øvingsoppgaver
### oving-3: Månedsbudsjett
- nivå: middels
- regel: budsjett

#### a)
Eline har en nettoinntekt på 24 500 kroner i måneden. Hun budsjetterer med husleie 9800 kr, mat 4200 kr, transport 900 kr, mobil 399 kr, sparing 2000 kr og andre utgifter 3500 kr. Hvor stort overskudd har hun?

##### Hint
Legg sammen alle utgiftene og trekk summen fra inntekten.

##### Løsning
$$9800 + 4200 + 900 + 399 + 2000 + 3500 = 20\,799$$
$$24\,500 - 20\,799 = 3701$$
Eline har et overskudd på 3701 kroner.

##### Svar
tall: 3701

## Flervalg
### flervalg-1
- regel: budsjett

Jonas har bruttolønn 28 000 kroner og nettolønn 22 000 kroner i måneden. Utgiftene hans er husleie 8000 kr, mat 4000 kr, transport 3500 kr og andre utgifter 1500 kr. Hva blir resultatet i budsjettet hans?

- [x] Overskudd på 5000 kroner
  Riktig. Utgiftene er $8000 + 4000 + 3500 + 1500 = 17\,000$, og $22\,000 - 17\,000 = 5000$.
- [ ] Overskudd på 11 000 kroner
  Du har brukt bruttolønna. I et budsjett er inntekten det du får utbetalt, altså nettolønna.
- [ ] Underskudd på 5000 kroner
  Du har trukket fra i feil rekkefølge. Overskudd er inntekter minus utgifter, og inntektene er størst her.
- [ ] Overskudd på 39 000 kroner
  Du har lagt sammen inntekt og utgifter. Utgiftene skal trekkes fra inntekten.

### flervalg-2
- regel: sparing-med-rente

Du setter 20 000 kroner i banken til 5 % rente per år. Hvor mye har du etter 2 år?

- [x] 22 050 kroner
  Riktig. $20\,000 \cdot 1{,}05^2 = 22\,050$.
- [ ] 22 000 kroner
  Du har gitt 5 % av 20 000 begge årene. Det andre året får også renten fra første år rente. Bruk $1{,}05^2$.
- [ ] 45 000 kroner
  Du har brukt vekstfaktoren $1{,}5$, som er 50 %. 5 % gir $1{,}05$.
- [ ] 21 000 kroner
  Det er beløpet etter ett år. Etter 2 år har vekstfaktoren virket to ganger.

### flervalg-3
- regel: sparing-med-rente

Hvilket uttrykk gir hvor mye 8000 kroner vokser til på 10 år med 4 % rente per år?

- [x] $8000 \cdot 1{,}04^{10}$
  Riktig. Vekstfaktoren er $1{,}04$, og den brukes én gang per år.
- [ ] $8000 \cdot 1{,}4^{10}$
  $1{,}4$ er vekstfaktoren for 40 %. 4 % gir $1{,}04$.
- [ ] $8000 \cdot 1{,}04 \cdot 10$
  Å gange med 10 betyr ti ganger så mye penger. Vekstfaktoren skal brukes ti ganger, altså opphøyes i 10.
- [ ] $8000 \cdot 0{,}04^{10}$
  $0{,}04$ er bare renten. Vekstfaktoren er $1 + 0{,}04 = 1{,}04$.

### flervalg-4
- regel: fast-sparebelop-s-ved-starten-av-hvert-ar

Mia har 10 000 kroner på konto. Ved starten av året setter hun inn 2000 kroner til. Renten er 5 % per år. Hvor mye står på kontoen ved slutten av året?

- [x] 12 600 kroner
  Riktig. Innskuddet kommer først: $(10\,000 + 2000) \cdot 1{,}05 = 12\,600$.
- [ ] 12 500 kroner
  Du har regnet renten før innskuddet, $10\,000 \cdot 1{,}05 + 2000$. Pengene settes inn ved starten av året, så de får rente.
- [ ] 12 100 kroner
  Du har bare gitt rente på innskuddet. Hele beløpet på kontoen får rente.
- [ ] 18 000 kroner
  Du har brukt vekstfaktoren $1{,}5$. 5 % rente gir $1{,}05$.

### flervalg-5
- regel: fast-sparebelop-s-ved-starten-av-hvert-ar

Emma starter med 0 kroner og setter inn 1000 kroner ved starten av hvert år. Renten er 10 % per år. Hvor mye har hun ved slutten av år 2?

- [x] 2310 kroner
  Riktig. År 1: $1000 \cdot 1{,}10 = 1100$. År 2: $(1100 + 1000) \cdot 1{,}10 = 2310$.
- [ ] 2210 kroner
  Du har satt inn det andre beløpet etter renten. Innskuddet kommer ved starten av året: $(1100 + 1000) \cdot 1{,}10$.
- [ ] 2200 kroner
  Du har gitt begge innskuddene rente bare én gang. Det første innskuddet får rente i to år.
- [ ] 2000 kroner
  Det er bare summen av innskuddene. Pengene får 10 % rente hvert år.

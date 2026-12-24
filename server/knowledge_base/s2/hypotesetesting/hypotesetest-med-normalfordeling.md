---
tittel: Hypotesetest med normalfordeling
rekkefølge: 2
---
Når testobservatoren er et gjennomsnitt eller en andel fra et stort utvalg, er den tilnærmet normalfordelt etter sentralgrensesetningen. Vi regner ut en $z$-verdi og finner p-verdien i tabellen.

## Regler
- **Test av forventning** (kjent $\sigma$, $n$ målinger): $$Z = \frac{\bar X - \mu_0}{\frac{\sigma}{\sqrt{n}}}$$

  $Z$ måler hvor mange standardavvik gjennomsnittet $\bar X$ ligger fra verdien $\mu_0$ i nullhypotesen. Her er $\sigma$ standardavviket for én måling og $n$ antall målinger.

  Hvorfor $\frac{\sigma}{\sqrt{n}}$: gjennomsnittet av $n$ uavhengige målinger varierer mindre enn én måling. Standardavviket til $\bar X$ er $\frac{\sigma}{\sqrt{n}}$. Etter sentralgrensesetningen er $\bar X$ tilnærmet normalfordelt, så $Z$ er tilnærmet standard normalfordelt under $H_0$.

  Bruk formelen når du tester et gjennomsnitt og kjenner $\sigma$.

  Eksempel: kundene i en kaffebar handler i snitt for $85$ kr, med $\sigma = 20$ kr. Etter en kampanje handler 64 kunder for $89$ kr i snitt. Test $H_1\colon \mu > 85$:

  $$z = \frac{89 - 85}{\frac{20}{\sqrt{64}}} = \frac{4}{2{,}5} = 1{,}6$$

  P-verdien er $1 - G(1{,}6) = 1 - 0{,}9452 \approx 0{,}055$. Det er over $0{,}05$, så vi forkaster ikke $H_0$.

  Vanlig feil: å dele på $\sigma$ i stedet for $\frac{\sigma}{\sqrt{n}}$. Da blir $z$ alt for liten.
- **Test av andel** ($n$ personer, observert andel $\hat p$): $$Z = \frac{\hat p - p_0}{\sqrt{\frac{p_0(1 - p_0)}{n}}}$$

  Her er $\hat p$ andelen i utvalget og $p_0$ andelen i nullhypotesen. $Z$ sier hvor mange standardavvik $\hat p$ ligger fra $p_0$.

  Hvorfor: antallet $X$ er binomisk fordelt med forventning $np_0$ og varians $np_0(1 - p_0)$. Andelen $\hat p = \frac{X}{n}$ har da forventning $p_0$ og standardavvik $\sqrt{\frac{p_0(1 - p_0)}{n}}$. Når $n$ er stor, er $\hat p$ tilnærmet normalfordelt.

  Bruk formelen ved spørreundersøkelser og meningsmålinger med mange svar.

  Eksempel: 40 % av kundene har brukt en app. Etter en kampanje spør du 600 kunder, og 264 har brukt den. Da er $\hat p = \frac{264}{600} = 0{,}44$, og

  $$z = \frac{0{,}44 - 0{,}4}{\sqrt{\frac{0{,}4 \cdot 0{,}6}{600}}} = \frac{0{,}04}{0{,}02} = 2$$

  P-verdien er $1 - G(2) \approx 0{,}023 < 0{,}05$. Vi forkaster $H_0$. Det er grunnlag for å si at andelen har økt.

  Vanlig feil: å bruke $\hat p$ i stedet for $p_0$ under rottegnet.
- **P-verdi** (ensidig test oppover): $$P(Z \geq z) = 1 - G(z)$$

  $G(z)$ er den kumulative fordelingen til standard normalfordelingen: $G(z) = P(Z \leq z)$. Tabellen og sannsynlighetskalkulatoren gir arealet til venstre for $z$. Ved en test oppover trenger du arealet til høyre, og det er $1 - G(z)$.

  Ved en test nedover er p-verdien $P(Z \leq z) = G(z)$ direkte. Da er $z$ som regel negativ.

  Eksempel: kaffebaren fikk $z = 1{,}6$. Tabellen gir $G(1{,}6) = 0{,}9452$, så

  $$P(Z \geq 1{,}6) = 1 - 0{,}9452 = 0{,}0548$$

  For en test nedover med $z = -2{,}33$ er p-verdien $G(-2{,}33) \approx 0{,}010$.

  Tegn gjerne normalfordelingskurven og skraver halen. Da ser du om du skal bruke $G(z)$ eller $1 - G(z)$.

  Vanlig feil: å bruke $G(1{,}6) = 0{,}9452$ som p-verdi i en test oppover. En p-verdi nær $1$ i en slik test er et tegn på at du har tatt feil hale.
- **Kritisk verdi** (ensidig, 5 % nivå): forkast $H_0$ når $$z > 1{,}645$$

  Tabellen gir $G(1{,}645) \approx 0{,}95$. Arealet til høyre for $1{,}645$ er derfor $5\,\%$. Er $z > 1{,}645$, er p-verdien mindre enn $0{,}05$. Den kritiske verdien gir samme konklusjon som p-verdien, uten at du slår opp $z$.

  Ved en test nedover forkaster du $H_0$ når $z < -1{,}645$.

  Bruk den kritiske verdien når oppgaven spør hvor stort eller lite et resultat minst må være for å forkaste $H_0$. Sett $z = 1{,}645$ og løs for gjennomsnittet eller andelen.

  Eksempel: i kaffebaren er $\mu_0 = 85$ og standardavviket til gjennomsnittet $2{,}5$. Vi forkaster $H_0$ når

  $$\bar x > 85 + 1{,}645 \cdot 2{,}5 \approx 89{,}1$$

  Snittet $89$ kr var altså så vidt for lite.

  Vanlig feil: å bruke $1{,}96$. Det er den kritiske verdien for en tosidig test. En ensidig test på 5 % nivå bruker $1{,}645$.

## Nøkkelpunkter
- Bruk $\mu_0$ og $p_0$ fra nullhypotesen i formelen, ikke de observerte verdiene.

  P-verdien er sannsynligheten for resultatet hvis $H_0$ stemmer. Derfor må fordelingen du regner med, være fordelingen under $H_0$. Den har sentrum i $\mu_0$ eller $p_0$. For andeler bestemmer $p_0$ også standardavviket.

  Slik gjør du det:

  1. Skriv opp $H_0$ og les av $\mu_0$ eller $p_0$.
  2. Sett den observerte verdien, $\bar x$ eller $\hat p$, i telleren som første ledd.
  3. Bruk $p_0$, ikke $\hat p$, under rottegnet.

  Eksempel: i app-eksempelet med $\hat p = 0{,}44$ og $p_0 = 0{,}4$ blir nevneren $\sqrt{\frac{0{,}4 \cdot 0{,}6}{600}} = 0{,}02$ og $z = 2$. Med $\hat p$ under rottegnet får du $z \approx 1{,}97$. Forskjellen er liten her, men metoden er feil.

  Vanlig feil: å sette inn gjennomsnittet fra utvalget som $\mu_0$. Da blir telleren null.
- Normaltilnærming for en andel krever at $np_0$ og $n(1 - p_0)$ er store nok, for eksempel større enn 5.

  Antallet suksesser er binomisk fordelt. Den binomiske fordelingen ligner en normalfordeling bare når både forventet antall suksesser og forventet antall fiaskoer er store nok. Ellers er fordelingen skjev, og $z$-testen gir feil p-verdi.

  Slik sjekker du: regn ut $np_0$ og $n(1 - p_0)$ med $p_0$ fra $H_0$. Er begge større enn 5, kan du bruke normaltilnærming.

  Eksempel: app-testen har $n = 600$ og $p_0 = 0{,}4$. Da er $np_0 = 240$ og $n(1 - p_0) = 360$. Det er godt over 5. Med $n = 40$ og $p_0 = 0{,}05$ blir $np_0 = 2$. Da bør du heller regne med den binomiske fordelingen direkte.

  Skriv sjekken i besvarelsen når oppgaven spør hvorfor du kan bruke normalfordeling.

  Vanlig feil: å bare si at $n$ er stor. Er $p_0$ nær $0$ eller $1$, kan $np_0$ være lite selv om $n$ er stor.
- Én ekstrem enkeltmåling er ikke et godt argument. Gjennomsnittet av mange målinger har mye mindre spredning.

  En enkelt måling varierer med standardavviket $\sigma$. Et gjennomsnitt av $n$ målinger varierer bare med $\frac{\sigma}{\sqrt{n}}$. Tilfeldige utslag i hver sin retning jevner seg ut. Derfor sier gjennomsnittet mye mer om $\mu$ enn én måling gjør.

  Eksempel: i kaffebaren er $\mu_0 = 85$ kr og $\sigma = 20$ kr. Én kunde som handler for $110$ kr, ligger bare

  $$\frac{110 - 85}{20} = 1{,}25$$

  standardavvik over snittet. Det skjer for om lag 1 av 10 kunder. Et gjennomsnitt på $95$ kr for 64 kunder ligger derimot $\frac{95 - 85}{2{,}5} = 4$ standardavvik over. Det er nesten umulig hvis $H_0$ stemmer.

  Når en oppgave spør hva du synes om en påstand basert på én måling, er dette argumentet: én måling sier lite, fordi spredningen er stor.

  Vanlig feil: å bruke $\frac{\sigma}{\sqrt{n}}$ når det bare er én måling. Da er $n = 1$, og standardavviket er $\sigma$.
- Et signifikansnivå på 5 % betyr at vi forkaster en sann $H_0$ i omtrent 5 % av testene.

  Hvis $H_0$ er sann, havner $z$ likevel over $1{,}645$ i om lag $5\,\%$ av testene, bare på grunn av tilfeldig variasjon. Da forkaster vi $H_0$ feilaktig. Signifikansnivået er altså den risikoen vi godtar for en slik feil.

  Eksempel: 100 butikker tester hver sin kampanje, men ingen av kampanjene virker. Med $\alpha = 0{,}05$ vil om lag 5 av butikkene likevel få et «signifikant» resultat. Det er falske alarmer.

  Et lavere signifikansnivå, for eksempel $1\,\%$, gir færre falske alarmer. Men da blir det også vanskeligere å oppdage en endring som er ekte.

  Vanlig feil: å tro at p-verdien $0{,}03$ betyr at det er $3\,\%$ sjanse for at $H_0$ er sann. P-verdien er sannsynligheten for et så ekstremt resultat hvis $H_0$ er sann. Det er ikke det samme.

## Eksamensoppgaver
### eksamen-3: Varer det nye batteriet lenger?
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 6
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S2_2025_v%C3%A5r_L%C3%98SNING
- regel: test-av-forventning, p-verdi

#### a)
Et gammelt batteri varer i gjennomsnitt 40 timer, med standardavvik 5 timer. En produsent mener et nytt batteri varer lenger, og vil teste 25 batterier. Sett opp nullhypotese og alternativ hypotese.

##### Hint
Nullhypotesen sier at ingenting er endret.

##### Løsning
$$H_0\colon \mu = 40 \qquad H_1\colon \mu > 40$$

#### b)
De 25 batteriene varer i gjennomsnitt 42 timer. Gå ut fra at levetiden er normalfordelt med standardavvik 5 timer. Gjennomfør testen med signifikansnivå 5 %.

##### Hint
Gjennomsnittet har standardavvik $\frac{5}{\sqrt{25}} = 1$ under $H_0$.

##### Løsning
$$z = \frac{42 - 40}{\frac{5}{\sqrt{25}}} = \frac{2}{1} = 2$$
$$P\left(\bar X \geq 42\right) = 1 - G(2) = 1 - 0{,}9772 = 0{,}0228$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at det nye batteriet varer lenger.

### eksamen-4: Har oppslutningen økt?
- eksamen: S2 høst 2026
- dato: 2026-11-16
- del: 2
- oppgave: 2
- poeng: 5
- pdf: https://matematikk.net/res/eksamen/S2/LK20/S2_H26.pdf
- side: 24
- løsningsforslag: https://matematikk.net/side/S2_2026_h%C3%B8st_L%C3%98SNING
- regel: test-av-andel, p-verdi, kritisk-verdi

#### a)
Et parti fikk 12,0 % ved forrige valg. En kommentator tror oppslutningen har økt. Sett opp hypoteser, og forklar hvorfor vi kan bruke normaltilnærming når 1000 personer blir spurt.

##### Hint
Antall som svarer partiet er binomisk fordelt. Sjekk $np_0$ og $n(1 - p_0)$.

##### Løsning
$$H_0\colon p = 0{,}12 \qquad H_1\colon p > 0{,}12$$
Med $n = 1000$ er $np_0 = 120$ og $n(1 - p_0) = 880$, begge store. Da er antallet tilnærmet normalfordelt.

#### b)
I en måling med 1000 personer fikk partiet 13,8 %. Gjennomfør testen med signifikansnivå 5 %.

##### Hint
Bruk $Z = \frac{\hat p - p_0}{\sqrt{\frac{p_0(1 - p_0)}{n}}}$ med $\hat p = 0{,}138$.

##### Løsning
$$z = \frac{0{,}138 - 0{,}12}{\sqrt{\frac{0{,}12 \cdot 0{,}88}{1000}}} = \frac{0{,}018}{0{,}01028} \approx 1{,}75$$
$$P(Z \geq 1{,}75) = 1 - G(1{,}75) \approx 0{,}040$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at oppslutningen har økt.

#### c)
I en ny måling spørres 2500 personer. Hvor mange må svare partiet for at vi skal kunne konkludere med at oppslutningen har økt?

##### Hint
Forkast når $z > 1{,}645$. Løs for $\hat p$ og gang med 2500.

##### Løsning
$$\hat p > 0{,}12 + 1{,}645 \cdot \sqrt{\frac{0{,}12 \cdot 0{,}88}{2500}} \approx 0{,}1307$$
$$0{,}1307 \cdot 2500 \approx 326{,}7$$
Minst 327 av de 2500 må svare partiet.

##### Svar
tall: 327

## Øvingsoppgaver
### oving-3: Fylles posene for lett?
- nivå: vanskelig
- regel: test-av-forventning, p-verdi, kritisk-verdi

#### a)
En maskin skal fylle 500 g i hver pose. Fyllmengden er normalfordelt med standardavvik 6 g. En kontrollør veier 16 poser og får gjennomsnitt 496,5 g. Test med signifikansnivå 5 % om maskinen fyller for lite.

##### Hint
$H_0\colon \mu = 500$ og $H_1\colon \mu < 500$. Gjennomsnittet har standardavvik $\frac{6}{\sqrt{16}}$.

##### Løsning
$$z = \frac{496{,}5 - 500}{\frac{6}{\sqrt{16}}} = \frac{-3{,}5}{1{,}5} \approx -2{,}33$$
$$P(Z \leq -2{,}33) = G(-2{,}33) \approx 0{,}010$$
P-verdien er mindre enn 0,05, så vi forkaster $H_0$. Det er grunnlag for å si at maskinen fyller for lite.

#### b)
Hva er det største gjennomsnittet kontrolløren kunne fått og fortsatt forkastet $H_0$?

##### Hint
Forkast når $z < -1{,}645$. Løs $\frac{\bar x - 500}{1{,}5} = -1{,}645$.

##### Løsning
$$\bar x = 500 - 1{,}645 \cdot 1{,}5 \approx 497{,}5$$
Med gjennomsnitt under omtrent 497,5 g forkaster vi $H_0$.

##### Svar
tall: 497,5 ± 0,1

## Flervalg
### flervalg-1
- regel: test-av-forventning

En maskin skal ha gjennomsnitt $\mu_0 = 50$, med $\sigma = 8$. Du måler 16 enheter og får $\bar x = 53$. Hva er $z$?

- [x] $1{,}5$
  Riktig. $z = \frac{53 - 50}{\frac{8}{\sqrt{16}}} = \frac{3}{2} = 1{,}5$.
- [ ] $0{,}375$
  Du har delt på $\sigma = 8$. Gjennomsnittet har standardavvik $\frac{\sigma}{\sqrt{n}} = \frac{8}{4} = 2$.
- [ ] $6$
  Du har delt $\sigma$ på $n$ i stedet for $\sqrt{n}$. Standardavviket til gjennomsnittet er $\frac{8}{\sqrt{16}} = 2$.
- [ ] $-1{,}5$
  Du har byttet rekkefølgen i telleren. Det er $\bar x - \mu_0 = 53 - 50$.

### flervalg-2
- regel: test-av-andel

Du tester $H_0\colon p = 0{,}5$. I en måling med 400 personer svarer 220 ja. Hva er $z$?

- [x] $2$
  Riktig. $\hat p = 0{,}55$ og $z = \frac{0{,}55 - 0{,}5}{\sqrt{\frac{0{,}5 \cdot 0{,}5}{400}}} = \frac{0{,}05}{0{,}025} = 2$.
- [ ] Omtrent $2{,}01$
  Du har brukt $\hat p = 0{,}55$ under rottegnet. Fordelingen skal være den under $H_0$, så bruk $p_0 = 0{,}5$.
- [ ] $0{,}1$
  Du har glemt å dele på $n = 400$ under rottegnet. Standardavviket til andelen er $\sqrt{\frac{0{,}25}{400}} = 0{,}025$.
- [ ] $80$
  Du har glemt rottegnet. Nevneren er $\sqrt{\frac{0{,}25}{400}} = 0{,}025$, ikke $\frac{0{,}25}{400}$.

### flervalg-3
- regel: p-verdi

I en test oppover får du $z = 1{,}5$. Tabellen gir $G(1{,}5) = 0{,}9332$. Hva er p-verdien?

- [x] $0{,}0668$
  Riktig. Ved en test oppover er p-verdien arealet til høyre: $1 - G(1{,}5) = 1 - 0{,}9332 = 0{,}0668$.
- [ ] $0{,}9332$
  Det er arealet til venstre for $z$. En p-verdi nær 1 i en test oppover er tegn på at du har tatt feil hale.
- [ ] $0{,}1336$
  Du har doblet arealet, som i en tosidig test. Testen er ensidig, så p-verdien er $1 - G(1{,}5)$.
- [ ] $0{,}4332$
  Det er arealet mellom $0$ og $1{,}5$. P-verdien er hele halen til høyre for $z$.

### flervalg-4
- regel: p-verdi

I en test nedover får du $z = -2$. Tabellen gir $G(-2) = 0{,}0228$. Hva er p-verdien?

- [x] $0{,}0228$
  Riktig. Ved en test nedover er p-verdien arealet til venstre, $P(Z \leq -2) = G(-2)$.
- [ ] $0{,}9772$
  Du har brukt $1 - G(z)$, som gjelder en test oppover. Ved en test nedover bruker du $G(z)$ direkte.
- [ ] $0{,}0456$
  Du har doblet arealet, som i en tosidig test. Testen er ensidig.
- [ ] $0{,}4772$
  Det er arealet mellom $-2$ og $0$. P-verdien er hele halen til venstre for $z$.

### flervalg-5
- regel: kritisk-verdi

Du gjør en ensidig test oppover med signifikansnivå 5 %. Hvor stor må $z$ være for at du skal forkaste $H_0$?

- [x] $z > 1{,}645$
  Riktig. $G(1{,}645) \approx 0{,}95$, så arealet til høyre for $1{,}645$ er 5 %.
- [ ] $z > 1{,}96$
  $1{,}96$ er den kritiske verdien for en tosidig test. En ensidig test på 5 % nivå bruker $1{,}645$.
- [ ] $z > 0{,}95$
  $0{,}95$ er et areal, $G(1{,}645)$, ikke en $z$-verdi.
- [ ] $z < -1{,}645$
  Det gjelder en test nedover. Ved en test oppover forkaster du når $z > 1{,}645$.

### flervalg-6
- regel: kritisk-verdi, test-av-forventning

Du tester $H_0\colon \mu = 200$ mot $H_1\colon \mu > 200$ med $\sigma = 10$ og $n = 25$, på 5 % nivå. Hva er det minste gjennomsnittet som gir forkastning?

- [x] $\bar x > 203{,}29$
  Riktig. Gjennomsnittet har standardavvik $\frac{10}{\sqrt{25}} = 2$, så grensen er $200 + 1{,}645 \cdot 2 = 203{,}29$.
- [ ] $\bar x > 203{,}92$
  Du har brukt $1{,}96$, som gjelder en tosidig test. En ensidig test på 5 % nivå bruker $1{,}645$.
- [ ] $\bar x > 216{,}45$
  Du har brukt $\sigma = 10$ i stedet for $\frac{\sigma}{\sqrt{n}} = 2$. Gjennomsnittet av 25 målinger varierer mye mindre enn én måling.
- [ ] $\bar x < 196{,}71$
  Det er grensen for en test nedover. Her mistenker vi at $\mu$ er større enn 200.

### flervalg-7
- regel: kritisk-verdi, p-verdi

I en ensidig test oppover på 5 % nivå får du $z = 1{,}75$. Hva er riktig?

- [x] Vi forkaster $H_0$, fordi $1{,}75 > 1{,}645$.
  Riktig. $z$ er over den kritiske verdien. P-verdien er $1 - G(1{,}75) \approx 0{,}040$, som også er under $0{,}05$.
- [ ] Vi forkaster ikke $H_0$, fordi $1{,}75 < 1{,}96$.
  $1{,}96$ gjelder en tosidig test. En ensidig test på 5 % nivå bruker $1{,}645$.
- [ ] Vi forkaster ikke $H_0$, fordi p-verdien er $G(1{,}75) \approx 0{,}96$.
  Det er feil hale. Ved en test oppover er p-verdien $1 - G(1{,}75) \approx 0{,}040$.
- [ ] Det er 1,75 % sannsynlighet for at $H_0$ er sann.
  $z$ er ikke en sannsynlighet. Og selv p-verdien sier ikke hvor sannsynlig $H_0$ er.

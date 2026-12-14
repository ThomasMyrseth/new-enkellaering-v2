---
tittel: Sannsynlighetsregler
rekkefølge: 1
---
Når alle utfall er like sannsynlige, er sannsynligheten antall gunstige delt på antall mulige. Regnereglene lar oss kombinere hendelser.

## Regler
- **Uniform modell**: $$P(A) = \frac{\text{antall gunstige utfall}}{\text{antall mulige utfall}}$$

  I en uniform modell er alle utfallene like sannsynlige. Da er sannsynligheten for en hendelse $A$ andelen av utfallene som er gunstige for $A$. Det krever at du kan telle både de gunstige og de mulige utfallene. Kombinatorikken hjelper når antallene er store.

  Eksempel: I et lotteri er det 20 lodd, og 3 av dem vinner. Kjøper du ett lodd, er sannsynligheten for gevinst

  $$P(\text{gevinst}) = \frac{3}{20} = 0{,}15$$

  Med to terninger er det $6 \cdot 6 = 36$ like sannsynlige utfall. Seks av dem gir sum 7, så $P(\text{sum } 7) = \frac{6}{36} = \frac{1}{6}$.

  Vanlig feil: å bruke modellen når utfallene ikke er like sannsynlige. Summen av to terninger kan bli 2, 3, …, 12, som er 11 verdier. Men $P(\text{sum } 7)$ er ikke $\frac{1}{11}$, fordi sum 7 kan oppstå på flere måter enn sum 2.
- **Komplementsetningen**: $$P(\overline{A}) = 1 - P(A)$$

  $\overline{A}$ betyr «ikke $A$», altså at $A$ ikke skjer. Enten skjer $A$, eller så skjer $\overline{A}$. Det ene utelukker det andre, og til sammen dekker de alle utfall. Derfor er $P(A) + P(\overline{A}) = 1$.

  Bruk regelen når det motsatte er lettere å regne ut enn det du blir spurt om.

  Eksempel: En vare er defekt med sannsynlighet $0{,}04$. Da er sannsynligheten for at den er i orden $1 - 0{,}04 = 0{,}96$.

  Vanlig feil: å finne feil komplement. Komplementet til «minst 2» er «0 eller 1», altså «høyst 1». Det er ikke «høyst 2». Skriv opp alle mulige verdier og stryk dem som hører til hendelsen. Det som er igjen, er komplementet.
- **Addisjonssetningen**: $$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

  $A \cup B$ betyr «$A$ eller $B$ eller begge». Legger du sammen $P(A)$ og $P(B)$, teller du utfallene som er med i begge, to ganger. Derfor trekker du fra $P(A \cap B)$ én gang. $A \cap B$ betyr «både $A$ og $B$».

  Eksempel: En kafé har 200 kunder en dag. 120 kjøper kaffe ($K$), 70 kjøper bolle ($B$), og 40 kjøper begge. Da er

  $$P(K \cup B) = \frac{120}{200} + \frac{70}{200} - \frac{40}{200} = \frac{150}{200} = 0{,}75$$

  Kan $A$ og $B$ ikke skje samtidig, er de disjunkte. Da er $P(A \cap B) = 0$, og du kan bare legge sammen.

  Vanlig feil: å glemme å trekke fra overlappet. Et tegn på feilen er at du får en sannsynlighet over 1.
- **Produktsetningen** ($A$ og $B$ uavhengige): $$P(A \cap B) = P(A) \cdot P(B)$$

  To hendelser er uavhengige når det at $A$ skjer, ikke endrer sannsynligheten for $B$. Da er sannsynligheten for at begge skjer, produktet av sannsynlighetene. Andelen $P(A)$ av tilfellene gir $A$, og blant dem gir andelen $P(B)$ også $B$.

  Eksempel: En fabrikk har to maskiner som virker uavhengig av hverandre. Hver av dem stopper en gitt dag med sannsynlighet $0{,}05$. Sannsynligheten for at begge stopper, er $0{,}05 \cdot 0{,}05 = 0{,}0025$. Sannsynligheten for at begge virker, er $0{,}95^2 = 0{,}9025$.

  Vanlig feil: å bruke regelen når hendelsene avhenger av hverandre, som ved trekning uten tilbakelegging. Da må du bruke $P(A) \cdot P(B \mid A)$. En annen feil er å blande uavhengige og disjunkte hendelser. Disjunkte hendelser kan ikke skje samtidig, så de er nettopp avhengige.
- **Betinget sannsynlighet og Bayes' setning**: $$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{P(B \mid A) \cdot P(A)}{P(B)}$$

  $P(A \mid B)$ er sannsynligheten for $A$ når vi vet at $B$ har skjedd. Vi ser bare på tilfellene der $B$ skjer, og spør hvor stor andel av dem som også er $A$. Det er den første brøken. Bayes' setning kommer av at $P(A \cap B) = P(B \mid A) \cdot P(A)$. Den bruker du når du kjenner $P(B \mid A)$, men skal finne $P(A \mid B)$.

  Eksempel: 60 % av kundene er medlemmer ($M$). 30 % av medlemmene kjøper premium ($B$), mens 10 % av de andre gjør det. Da er

  $$P(B) = 0{,}6 \cdot 0{,}3 + 0{,}4 \cdot 0{,}1 = 0{,}22$$

  $$P(M \mid B) = \frac{0{,}6 \cdot 0{,}3}{0{,}22} = \frac{0{,}18}{0{,}22} \approx 0{,}82$$

  Omtrent 82 % av premiumkjøperne er medlemmer.

  Vanlig feil: å blande $P(A \mid B)$ og $P(B \mid A)$. Andelen medlemmer som kjøper premium (30 %) er noe helt annet enn andelen premiumkjøpere som er medlemmer (82 %).

## Nøkkelpunkter
- «Minst én» løses nesten alltid lettest med komplementet: $1 - P(\text{ingen})$.

  «Minst én» omfatter mange tilfeller: én, to, tre og så videre. Komplementet er bare ett tilfelle: ingen. Det er nesten alltid lettere å regne ut.

  Fremgangsmåte:

  1. Skriv komplementet: «minst én» blir «ingen».
  2. Regn ut $P(\text{ingen})$, ofte med produktsetningen.
  3. Trekk fra 1.

  Eksempel: En butikk bruker tre leverandører. Hver er forsinket med sannsynlighet $0{,}1$, uavhengig av de andre. Sannsynligheten for at ingen er forsinket, er $0{,}9^3 = 0{,}729$. Da er

  $$P(\text{minst én forsinket}) = 1 - 0{,}729 = 0{,}271$$

  Vanlig feil: å legge sammen og få $0{,}1 + 0{,}1 + 0{,}1 = 0{,}3$. Da telles tilfellene med flere forsinkelser flere ganger. Med 11 leverandører ville du fått over 1.
- Venndiagram eller krysstabell gir oversikt når to egenskaper overlapper.

  Når to egenskaper overlapper, deler de populasjonen i fire grupper: begge, bare $A$, bare $B$ og ingen av dem. Et venndiagram eller en krysstabell viser alle fire på en gang. Da kan du lese av både «og», «eller» og betingede sannsynligheter.

  Fremgangsmåte: start med overlappet. Fyll så inn resten, slik at summene stemmer.

  Eksempel: Av 200 kunder kjøper 120 kaffe, 70 bolle og 40 begge. Krysstabellen får fire ruter. 40 kjøper begge. $120 - 40 = 80$ kjøper kaffe uten bolle. $70 - 40 = 30$ kjøper bolle uten kaffe. Resten, $200 - 150 = 50$, kjøper ingen av dem.

  Nå ser du at $P(\text{bolle} \mid \text{kaffe}) = \frac{40}{120} = \frac{1}{3}$.

  Vanlig feil: å skrive 120 i feltet for bare kaffe. 40 av dem kjøper også bolle og hører til overlappet.
- Ved medisinske tester: lag et valgtre eller en tabell med for eksempel 10 000 personer. Det gjør Bayes' setning konkret.

  Med 10 000 tenkte personer blir sannsynlighetene til hele antall. Da ser du direkte hvor mange som tester positivt, og hvor mange av dem som er syke. Det er nettopp det Bayes' setning regner ut.

  Fremgangsmåte:

  1. Del de 10 000 i syke og friske etter hvor vanlig sykdommen er.
  2. Finn hvor mange syke som tester positivt.
  3. Finn hvor mange friske som tester positivt.
  4. Del antall syke positive på alle positive.

  Eksempel: 1 % er syke. Testen er positiv for 90 % av de syke og for 5 % av de friske. Av 10 000 er 100 syke og 9900 friske. Positive syke: 90. Positive friske: $0{,}05 \cdot 9900 = 495$. Til sammen tester 585 positivt, så

  $$P(\text{syk} \mid \text{positiv}) = \frac{90}{585} \approx 0{,}15$$

  Bare 15 % av de positive er syke, fordi det er så mange flere friske.

  Vanlig feil: å svare 0,90. Det er $P(\text{positiv} \mid \text{syk})$, ikke det oppgaven spør om.
- Skriv opp hvilken hendelse du regner ut, med symboler. Det er en del av argumentasjonen.

  Når du skriver opp hendelsene med symboler, ser leseren hva du regner ut og hvorfor. Det hindrer også at du blander for eksempel $P(A \mid B)$ og $P(B \mid A)$. Notasjonen er en del av begrunnelsen, og den hører med på både del 1 og del 2.

  Fremgangsmåte:

  1. Gi hver hendelse en bokstav, og forklar den med ord.
  2. Skriv hvilken sannsynlighet oppgaven spør om, med symboler.
  3. Skriv hvilken regel du bruker, og regn ut.

  Eksempel: «La $S$ være at personen er syk, og $T$ at testen er positiv. Vi skal finne $P(S \mid T)$. Med Bayes' setning er

  $$P(S \mid T) = \frac{P(T \mid S) \cdot P(S)}{P(T)} = \frac{0{,}019}{0{,}0484} \approx 0{,}39\text{.»}$$

  Vanlig feil: å skrive bare $\frac{0{,}019}{0{,}0484}$ uten å si hva tallene er. Da er det uklart hva du har regnet ut.

## Eksamensoppgaver
### eksamen-1: Verken det ene eller det andre
- eksamen: S1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 7b
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
I en klasse med 25 elever har 9 valgt fransk og 12 valgt fysikk. 4 elever har valgt begge. Bestem sannsynligheten for at en tilfeldig valgt elev verken har valgt fransk eller fysikk.

##### Hint
Finn hvor mange som har valgt minst ett av fagene med addisjonssetningen.

##### Løsning
Minst ett av fagene: $9 + 12 - 4 = 17$. Verken fransk eller fysikk: $25 - 17 = 8$.
$$P = \frac{8}{25} = 0{,}32$$

### eksamen-2: Positiv test, er personen syk?
- eksamen: S1 høst 2024
- dato: 2024-11-14
- del: 2
- oppgave: 7
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/S1/LK20/S1_H24_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/S1_2024_H%C3%B8st_L%C3%98SNING

#### a)
En hurtigtest for en sykdom har disse egenskapene:
- Er personen syk, viser testen det med sannsynlighet 0,95.
- Er personen frisk, viser testen det med sannsynlighet 0,97.

2 % av befolkningen er syke. En tilfeldig person tester positivt. Bestem sannsynligheten for at personen faktisk er syk.

##### Hint
Finn først $P(\text{positiv}) = P(\text{syk og positiv}) + P(\text{frisk og positiv})$.

##### Løsning
$$P(\text{positiv}) = 0{,}02 \cdot 0{,}95 + 0{,}98 \cdot 0{,}03 = 0{,}019 + 0{,}0294 = 0{,}0484$$
$$P(\text{syk} \mid \text{positiv}) = \frac{0{,}019}{0{,}0484} \approx 0{,}39$$
Bare omtrent 39 % av dem som tester positivt, er syke, fordi sykdommen er sjelden.

## Øvingsoppgaver
### oving-1: Terningkast
- nivå: lett

#### a)
Du kaster én terning. Hva er sannsynligheten for minst 5 øyne?

##### Hint
Hvilke utfall er gunstige?

##### Løsning
Gunstige utfall er 5 og 6:
$$P = \frac{2}{6} = \frac{1}{3}$$

### oving-2: Sum av to terninger
- nivå: middels

#### a)
Du kaster to terninger. Hva er sannsynligheten for at summen blir 8?

##### Hint
Det er $6 \cdot 6 = 36$ like sannsynlige utfall. Tell parene med sum 8.

##### Løsning
Parene er $(2,6)$, $(3,5)$, $(4,4)$, $(5,3)$ og $(6,2)$:
$$P = \frac{5}{36}$$

### oving-3: Minst én sekser
- nivå: vanskelig

#### a)
Du kaster en terning fire ganger. Hva er sannsynligheten for minst én sekser? Er det over eller under 50 %?

##### Hint
Bruk komplementet: ingen seksere på fire kast.

##### Løsning
$$P = 1 - \left(\frac{5}{6}\right)^4 = 1 - \frac{625}{1296} = \frac{671}{1296} \approx 0{,}518$$
Sannsynligheten er litt over 50 %.

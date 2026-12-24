---
tittel: Frekvens og kumulativ frekvens
rekkefølge: 1
---
Frekvensen er hvor mange ganger en verdi forekommer. Den relative frekvensen gjør tallet om til en andel, og den kumulative frekvensen summerer opp til og med en verdi. Et kumulativt diagram gjør det lett å lese av medianen.

## Regler
- **Relativ frekvens** ($f$ = frekvens, $n$ = antall observasjoner): $$\text{relativ frekvens} = \frac{f}{n}$$

  Frekvensen $f$ er hvor mange ganger en verdi forekommer. $n$ er det totale antallet observasjoner. Den relative frekvensen er brøken $\frac{f}{n}$. Den sier hvor stor andel av alle observasjonene som har denne verdien. Gang med $100\,\%$ hvis du vil ha svaret i prosent.

  Relativ frekvens er nyttig når du skal sammenligne datasett av ulik størrelse. 10 av 20 og 50 av 100 er ulike antall, men samme andel.

  Eksempel: 40 elever velger favorittidrett, og 14 av dem velger fotball.

  $$\text{relativ frekvens} = \frac{14}{40} = 0{,}35 = 35\,\%$$

  Vanlig feil: å dele på antall kategorier i stedet for antall observasjoner. Du skal alltid dele på $n$, altså alle som er med.
- **Kumulativ frekvens** for verdien $a$: $$\text{antall observasjoner} \leq a$$

  Kumulativ betyr «samlet opp». Den kumulative frekvensen for verdien $a$ er antall observasjoner som er lik $a$ eller mindre. Du finner den ved å legge sammen frekvensene fra den minste verdien og opp til og med $a$.

  Bruk kumulativ frekvens når du vil svare på spørsmål som «hvor mange fikk 3 eller lavere?».

  Eksempel: 30 elever fikk disse karakterene på en prøve.

  | Karakter | 1 | 2 | 3 | 4 | 5 | 6 |
  |---|---|---|---|---|---|---|
  | Frekvens | 2 | 5 | 9 | 8 | 4 | 2 |
  | Kumulativ frekvens | 2 | 7 | 16 | 24 | 28 | 30 |

  Den kumulative frekvensen for karakter 3 er $2 + 5 + 9 = 16$. Altså fikk 16 elever 3 eller lavere. Den siste kumulative frekvensen er alltid lik $n$, her 30.

  Vanlig feil: å ta med bare frekvensen for selve verdien, og glemme verdiene under.
- **Kumulativ relativ frekvens** (i prosent): $$\frac{\text{kumulativ frekvens}}{n} \cdot 100\,\%$$

  Den kumulative relative frekvensen gjør den kumulative frekvensen om til en andel av alle observasjonene. Den sier hvor mange prosent som har en verdi lik $a$ eller mindre. Den siste verdien er alltid $100\,\%$.

  Denne størrelsen er det du tegner i et kumulativt diagram. Med prosent på $y$-aksen kan du lese av medianen og andre andeler direkte.

  Eksempel: i karaktertabellen med 30 elever er den kumulative frekvensen for karakter 3 lik 16.

  $$\frac{16}{30} \cdot 100\,\% \approx 53{,}3\,\%$$

  Omtrent 53,3 % av elevene fikk 3 eller lavere.

  Vanlig feil: å dele den vanlige frekvensen på $n$. Da får du relativ frekvens, ikke kumulativ relativ frekvens. Summer først, og del etterpå.
- **Median fra et kumulativt diagram**: $x$-verdien der kurven når $$50\,\%$$

  Medianen er den midterste verdien når observasjonene er sortert. Halvparten har en lavere verdi, og halvparten har en høyere. I et kumulativt diagram med prosent på $y$-aksen er det der kurven når $50\,\%$.

  Slik leser du av:
  1. Gå fra $50\,\%$ på $y$-aksen vannrett bort til kurven.
  2. Gå loddrett ned til $x$-aksen.
  3. Les av $x$-verdien. Det er medianen.

  Eksempel: et diagram over tid brukt på lekser går gjennom punktene $(30, 20)$ og $(60, 60)$. Kurven stiger 40 prosentpoeng på 30 minutter. Fra 20 til 50 er det 30 prosentpoeng, som tar $\frac{30}{40} \cdot 30 = 22{,}5$ minutter:

  $$30 + 22{,}5 = 52{,}5$$

  Medianen er omtrent 52,5 minutter.

  Vanlig feil: å lese av ved $x$-verdien 50 i stedet for ved $y$-verdien 50 %.

## Nøkkelpunkter
- Summen av alle relative frekvenser er 1, altså 100 %.

  Hver observasjon hører til nøyaktig én verdi eller én klasse. Når du legger sammen alle frekvensene, får du derfor $n$. Deler du på $n$, får du $\frac{n}{n} = 1$, altså $100\,\%$.

  Bruk dette på to måter. Du kan kontrollere en tabell: blir summen ikke 1, har du regnet feil eller glemt en kategori. Og du kan finne en relativ frekvens som mangler.

  Eksempel: tre kategorier har relativ frekvens $0{,}35$, $0{,}25$ og $0{,}15$. Den fjerde kategorien må da ha

  $$1 - (0{,}35 + 0{,}25 + 0{,}15) = 1 - 0{,}75 = 0{,}25$$

  Vanlig feil: å bli usikker når summen blir 99 % eller 101 %. Det kommer ofte av avrunding. Si da at avvikket skyldes avrunding.
- Et punkt $(40, 65)$ på et kumulativt diagram betyr at 65 % har en verdi under 40.

  I et kumulativt diagram er $x$-koordinaten en verdi, ofte den øvre grensen i en klasse. $y$-koordinaten er den kumulative relative frekvensen i prosent. Punktet forteller hvor stor andel som ligger under denne verdien.

  Slik tolker du et punkt:
  1. Les $x$-verdien som en grense, for eksempel 40 år.
  2. Les $y$-verdien som andelen under grensen, for eksempel 65 %.
  3. Trenger du andelen over grensen, regner du $100\,\% - 65\,\% = 35\,\%$.

  Eksempel: i borettslaget med 400 beboere er $80 + 100 + 80 + 80 = 340$ beboere under 60 år. Det er $\frac{340}{400} = 0{,}85$, altså 85 %. Da ligger punktet $(60, 85)$ på diagrammet. 85 % av beboerne er yngre enn 60 år, og 15 % er 60 år eller eldre.

  Vanlig feil: å tro at 65 % har verdien 40, eller at 65 % ligger over 40.
- Når du leser av medianen i et klassedelt materiale, antar du at verdiene er jevnt fordelt i hver klasse, slik at linjestykkene i diagrammet er rette.

  I et klassedelt materiale vet du bare hvor mange som er i hver klasse, ikke de nøyaktige verdiene. For å lese av mellom to punkter må du derfor gjøre en antakelse. Vi antar at verdiene er jevnt fordelt inne i klassen. Da vokser den kumulative prosenten like mye per enhet i hele klassen, og linjestykket mellom punktene blir rett.

  Slik finner du medianen:
  1. Finn de to punktene der kurven går fra under til over $50\,\%$.
  2. Regn ut hvor mye kurven stiger per enhet mellom dem.
  3. Regn ut hvor mye som mangler opp til $50\,\%$, og del på stigningen.
  4. Legg svaret til $x$-verdien i det første punktet.

  Eksempel: høyden til en gruppe elever gir punktene $(150, 36)$ og $(160, 68)$. Kurven stiger $68 - 36 = 32$ prosentpoeng på 10 cm, altså 3,2 prosentpoeng per cm. Det mangler $50 - 36 = 14$ prosentpoeng:

  $$150 + \frac{14}{3{,}2} \approx 150 + 4{,}4 = 154{,}4$$

  Medianen er omtrent 154,4 cm. Skriv alltid antakelsen i svaret. Eksamen spør ofte etter den.
- Kumulativ frekvens kan aldri synke når verdien øker.

  Den kumulative frekvensen er en sum som stadig får nye ledd. Hvert ledd er en frekvens, og en frekvens kan aldri være negativ. Derfor kan summen bare øke eller stå stille. Kurven i et kumulativt diagram går dermed alltid oppover eller vannrett, aldri nedover.

  Bruk dette som kontroll:
  1. Sjekk at hver kumulativ frekvens er minst like stor som den før.
  2. Sjekk at den siste er lik $n$, eller $100\,\%$.
  3. Et vannrett stykke betyr at en klasse har frekvens 0.

  Eksempel: en elev har skrevet de kumulative frekvensene 3, 8, 15, 14. Her går tallet ned fra 15 til 14. Det er umulig, så det er en regnefeil. Kanskje har eleven skrevet den vanlige frekvensen i stedet for summen.

  Vanlig feil: å blande den kumulative kolonnen med frekvenskolonnen. En frekvens kan godt bli mindre fra en verdi til den neste, men en kumulativ frekvens kan det ikke.

## Eksamensoppgaver
### eksamen-1: Les av et kumulativt diagram
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 13
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING
- regel: kumulativ-relativ-frekvens, median-fra-et-kumulativt-diagram

#### a)
Tabellen viser alderen til de 400 beboerne i et borettslag.

| Alder (år) | Antall |
|---|---|
| $[0, 20)$ | 80 |
| $[20, 30)$ | 100 |
| $[30, 40)$ | 80 |
| $[40, 60)$ | 80 |
| $[60, 90)$ | 60 |

Kristian lager et diagram over den kumulative relative frekvensen i prosent. Punktene er forbundet med rette linjer. Ett av punktene er $A(40, 65)$. Hva forteller koordinatene til $A$?

##### Hint
Regn ut den kumulative frekvensen til og med klassen $[30, 40)$, og gjør den om til prosent.

##### Løsning
$80 + 100 + 80 = 260$ beboere er under 40 år, og $\frac{260}{400} = 0{,}65$. Punktet $A(40, 65)$ forteller at 65 % av beboerne er yngre enn 40 år.

#### b)
Kristian kan bruke diagrammet til å finne et anslag for medianalderen. Hvilken verdi er det, og hvilken antakelse må han gjøre?

##### Hint
Den kumulative prosenten er 45 ved 30 år og 65 ved 40 år. Hvor når kurven 50?

##### Løsning
Kurven går rett fra $(30, 45)$ til $(40, 65)$. Den stiger 20 prosentpoeng på 10 år, altså 2 prosentpoeng per år. Fra 45 til 50 trengs 2,5 år:
$$30 + 2{,}5 = 32{,}5$$
Medianalderen er omtrent 32,5 år. Antakelsen er at alderen er jevnt fordelt innenfor klassen $[30, 40)$.

## Øvingsoppgaver
### oving-1: Søsken i klassen
- nivå: lett
- regel: relativ-frekvens, kumulativ-frekvens

#### a)
I en klasse på 25 elever har 5 elever ingen søsken, 10 har ett søsken, 7 har to og 3 har tre søsken. Finn den relative og den kumulative frekvensen for to søsken.

##### Hint
Relativ frekvens: del på 25. Kumulativ frekvens: legg sammen alle med to søsken eller færre.

##### Løsning
Relativ frekvens: $\frac{7}{25} = 0{,}28$, altså 28 %.

Kumulativ frekvens: $5 + 10 + 7 = 22$. Det betyr at 22 elever har to søsken eller færre.

##### Svar
[relativ frekvens (desimaltall)] tall: 0,28
[kumulativ frekvens] tall: 22

## Flervalg
### flervalg-1
- regel: relativ-frekvens

40 elever velger favorittidrett blant fire idretter. 14 av dem velger fotball. Hva er den relative frekvensen for fotball?

- [x] $0{,}35$
  Riktig. $\frac{14}{40} = 0{,}35$, altså 35 %.
- [ ] $3{,}5$
  Du har delt på antall idretter, 4. Del på antall elever, $n = 40$.
- [ ] Omtrent $2{,}86$
  Du har snudd brøken, $\frac{40}{14}$. En relativ frekvens er aldri større enn 1.
- [ ] 14
  14 er frekvensen. Den relative frekvensen er frekvensen delt på $n$.

### flervalg-2
- regel: kumulativ-frekvens

30 elever fikk disse karakterene på en prøve.

| Karakter | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Frekvens | 2 | 5 | 9 | 8 | 4 | 2 |

Hva er den kumulative frekvensen for karakter 3?

- [x] 16
  Riktig. $2 + 5 + 9 = 16$. 16 elever fikk 3 eller lavere.
- [ ] 9
  9 er bare frekvensen for karakter 3. Den kumulative frekvensen tar med verdiene under også.
- [ ] 7
  7 er antallet som fikk lavere enn 3. Karakter 3 skal også med.
- [ ] 23
  23 er antallet som fikk 3 eller høyere. Den kumulative frekvensen teller fra den minste verdien og opp.

### flervalg-3
- regel: kumulativ-relativ-frekvens

I karaktertabellen med 30 elever er den kumulative frekvensen for karakter 4 lik 24. Hva er den kumulative relative frekvensen for karakter 4?

- [x] 80 %
  Riktig. $\frac{24}{30} \cdot 100\,\% = 80\,\%$. 80 % fikk 4 eller lavere.
- [ ] Omtrent 26,7 %
  Du har delt den vanlige frekvensen, 8, på 30. Summer først, og del etterpå.
- [ ] 24 %
  Du har skrevet den kumulative frekvensen som prosent. Del på $n = 30$ først.
- [ ] 20 %
  20 % er andelen som fikk mer enn 4. Den kumulative relative frekvensen gjelder 4 eller lavere.

### flervalg-4
- regel: kumulativ-relativ-frekvens

Punktet $(40, 65)$ ligger på et kumulativt diagram over alderen i et borettslag, med prosent på $y$-aksen. Hva betyr punktet?

- [x] 65 % av beboerne er yngre enn 40 år.
  Riktig. $x$-verdien er en grense, og $y$-verdien er andelen under grensen.
- [ ] 65 % av beboerne er 40 år.
  Den kumulative prosenten tar med alle under grensen, ikke bare dem som har akkurat verdien.
- [ ] 65 % av beboerne er eldre enn 40 år.
  Det er motsatt. Andelen som er eldre enn 40 år, er $100\,\% - 65\,\% = 35\,\%$.
- [ ] 40 % av beboerne er yngre enn 65 år.
  Du har byttet om koordinatene. Den første er alderen, og den andre er prosenten.

### flervalg-5
- regel: median-fra-et-kumulativt-diagram

Et kumulativt diagram over tid brukt på lekser går rett fra punktet $(30, 20)$ til punktet $(60, 60)$. Tiden er i minutter, og $y$-aksen er i prosent. Omtrent hva er medianen?

- [x] $52{,}5$ minutter
  Riktig. Kurven stiger 40 prosentpoeng på 30 minutter. Fra 20 til 50 trengs $\frac{30}{40} \cdot 30 = 22{,}5$ minutter, og $30 + 22{,}5 = 52{,}5$.
- [ ] 45 minutter
  45 er midt mellom 30 og 60. Medianen er der kurven når 50 %, og det er ikke midt i klassen her.
- [ ] Omtrent $46{,}7$ minutter
  Du har lest av $y$-verdien ved $x = 50$. Medianen er $x$-verdien der kurven når $y = 50$.
- [ ] $22{,}5$ minutter
  Du har glemt å legge til 30. $22{,}5$ minutter er hvor langt inn i klassen medianen ligger.

### flervalg-6
- regel: median-fra-et-kumulativt-diagram

Et kumulativt diagram over høyden til en gruppe elever går rett fra $(150, 36)$ til $(160, 68)$. Høyden er i cm, og $y$-aksen er i prosent. Omtrent hva er medianen?

- [x] $154{,}4$ cm
  Riktig. Kurven stiger $3{,}2$ prosentpoeng per cm. Det mangler $50 - 36 = 14$ prosentpoeng, og $150 + \frac{14}{3{,}2} \approx 154{,}4$.
- [ ] 155 cm
  155 er midt mellom 150 og 160. Regn ut hvor langt inn i klassen kurven når 50 %.
- [ ] $4{,}4$ cm
  Du har glemt å legge til 150. $4{,}4$ cm er hvor langt inn i klassen medianen ligger.
- [ ] Omtrent $165{,}6$ cm
  Du har delt 50 på $3{,}2$. Det er bare $50 - 36 = 14$ prosentpoeng som mangler.

### flervalg-7
- regel: kumulativ-frekvens

Hvilken rekke kan være kumulative frekvenser?

- [x] 3, 8, 15, 15, 20
  Riktig. Den kumulative frekvensen øker eller står stille. Et vannrett stykke betyr at en klasse har frekvens 0.
- [ ] 3, 8, 15, 14, 20
  Rekka går ned fra 15 til 14. En kumulativ frekvens kan aldri synke.
- [ ] 3, 5, 7, 2, 3
  Dette ligner vanlige frekvenser. Kumulative frekvenser summeres og kan ikke gå ned fra 7 til 2.
- [ ] 20, 15, 8, 3, 0
  Rekka synker hele veien. Kumulative frekvenser starter lavt og ender på $n$.

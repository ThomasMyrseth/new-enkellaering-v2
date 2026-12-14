---
tittel: Regneregler for potenser og standardform
rekkefølge: 2
---
Når potensene har samme grunntall, kan vi slå dem sammen ved å regne med eksponentene. Standardform bruker tierpotenser til å skrive svært store tall kort.

## Regler
- **Produkt med samme grunntall**: $$a^m \cdot a^n = a^{m+n}$$

  Når du ganger to potenser med samme grunntall, legger du sammen eksponentene. Grunntallet blir det samme.

  Hvorfor? $a^m$ er $m$ faktorer $a$, og $a^n$ er $n$ faktorer $a$. Ganger du dem, står alle faktorene på rad. Da har du $m + n$ faktorer $a$ til sammen.

  Eksempel:

  $$3^2 \cdot 3^4 = 3^{2+4} = 3^6 = 729$$

  Sjekk: $3^2 = 9$ og $3^4 = 81$, og $9 \cdot 81 = 729$.

  Et tall uten eksponent har eksponent $1$. Derfor er $5 \cdot 5^3 = 5^1 \cdot 5^3 = 5^4$.

  Vanlig feil: å gange eksponentene og skrive $3^8$. En annen feil er å gange grunntallene og skrive $9^6$. Grunntallet står, og eksponentene legges sammen.
- **Kvotient med samme grunntall** ($a \neq 0$): $$\frac{a^m}{a^n} = a^{m-n}$$

  Når du deler to potenser med samme grunntall, trekker du eksponenten i nevneren fra eksponenten i telleren.

  Hvorfor? Skriv potensene som produkter. Hver faktor i nevneren kan forkortes mot en faktor i telleren:

  $$\frac{2^5}{2^2} = \frac{2 \cdot 2 \cdot 2 \cdot 2 \cdot 2}{2 \cdot 2} = 2 \cdot 2 \cdot 2 = 2^3$$

  To faktorer forsvinner, så eksponenten blir $5 - 2 = 3$. Kravet $a \neq 0$ er der fordi du ikke kan dele på null.

  Eksempel:

  $$\frac{10^7}{10^4} = 10^{7-4} = 10^3 = 1000$$

  Vanlig feil: å dele eksponentene. $\frac{2^6}{2^2}$ er ikke $2^3$, men $2^{6-2} = 2^4 = 16$. Sjekk: $2^6 = 64$, og $64$ delt på $4$ er $16$.
- **Potens av en potens**: $$\left(a^m\right)^n = a^{m \cdot n}$$

  Når en potens står i en parentes med en ny eksponent utenfor, ganger du eksponentene.

  Hvorfor? $\left(a^m\right)^n$ betyr at $a^m$ ganges med seg selv $n$ ganger. Hver $a^m$ har $m$ faktorer. Da blir det $n$ grupper med $m$ faktorer, altså $m \cdot n$ faktorer.

  $$\left(2^3\right)^2 = 2^3 \cdot 2^3 = 2^{3+3} = 2^6 = 64$$

  Eksempel: $\left(5^2\right)^3 = 5^{2 \cdot 3} = 5^6 = 15\,625$. Sjekk: $5^2 = 25$, og $25^3 = 15\,625$.

  Vanlig feil: å legge sammen eksponentene og skrive $\left(2^3\right)^2 = 2^5$. Det er regelen for to potenser som står ved siden av hverandre. Står det en parentes med eksponent utenfor, skal eksponentene ganges.
- **Standardform** ($n$ er et helt tall): $$a \cdot 10^n, \quad 1 \leq a < 10$$

  Standardform er en fast måte å skrive tall på med en tierpotens. Tallet $a$ foran skal ha nøyaktig ett siffer foran kommaet, og det sifferet kan ikke være $0$. Derfor står det $1 \leq a < 10$. Eksponenten $n$ sier hvor mange plasser kommaet er flyttet.

  Standardform gjør store tall korte og lette å sammenligne. Du ser størrelsen på eksponenten med en gang.

  Gjør det i tre steg. Flytt kommaet til det står ett siffer foran det. Tell hvor mange plasser du flyttet. Skriv antallet som eksponent på $10$.

  Eksempel: I $380\,000$ flytter du kommaet $5$ plasser til venstre:

  $$380\,000 = 3{,}8 \cdot 10^5$$

  Jordas befolkning er omtrent $8\,000\,000\,000 = 8 \cdot 10^9$.

  Vanlig feil: å skrive $45 \cdot 10^6$. Verdien er riktig, men $45$ er større enn $10$, så det er ikke standardform. Riktig er $4{,}5 \cdot 10^7$.

## Nøkkelpunkter
- Forklar reglene ved å skrive ut faktorene: $2^3 \cdot 2^2 = (2 \cdot 2 \cdot 2) \cdot (2 \cdot 2) = 2^5$.

  Du trenger ikke pugge reglene. Skriver du ut faktorene, kan du alltid finne regelen på nytt. Da ser du også når en regel ikke gjelder.

  Gjør det i to steg. Skriv hver potens som et produkt. Tell hvor mange faktorer som blir igjen.

  Produkt: $2^3 \cdot 2^2 = (2 \cdot 2 \cdot 2) \cdot (2 \cdot 2)$. Det er fem totall, altså $2^5$.

  Kvotient: Tre treere over brøkstreken og én under. Én forkortes bort, og to blir igjen:

  $$\frac{3^3}{3} = \frac{3 \cdot 3 \cdot 3}{3} = 3 \cdot 3 = 3^2$$

  Potens av potens: $\left(4^2\right)^3 = 4^2 \cdot 4^2 \cdot 4^2$. Det er tre par med firere, altså seks firere: $4^6$.

  Tips: Er du usikker, sjekk med små tall. $2^3 \cdot 2^2 = 8 \cdot 4 = 32$, og $2^5 = 32$. Regelen stemmer.
- Reglene gjelder bare når grunntallet er det samme. $2^3 \cdot 3^2$ kan ikke slås sammen til én potens.

  Regnereglene teller faktorer av samme slag. I $2^3 \cdot 3^2$ er det tre totall og to treere. Det er ulike faktorer, så de kan ikke samles til én potens. Du kan bare regne ut hver potens og gange.

  $$2^3 \cdot 3^2 = 8 \cdot 9 = 72$$

  Eksempel: $5^2 \cdot 5^3 = 5^5$, fordi begge har grunntall $5$. Men $5^2 \cdot 2^3$ kan ikke skrives som én potens. Regn ut: $25 \cdot 8 = 200$.

  Vanlig feil: å gange grunntallene og legge sammen eksponentene, slik at $2^3 \cdot 3^2$ blir $6^5$. Det er $7776$, langt fra $72$. Sjekk alltid at grunntallene er like før du bruker en regel.
- Regelen for kvotient forklarer hvorfor $a^0 = 1$: $\frac{a^3}{a^3} = a^0$, og samtidig er brøken lik $1$.

  Kvotientregelen gir en god grunn til at $a^0 = 1$. Del en potens på seg selv. Med regelen får du

  $$\frac{a^3}{a^3} = a^{3-3} = a^0$$

  Men et tall delt på seg selv er alltid $1$. Brøken er altså både $a^0$ og $1$. Da må $a^0 = 1$, ellers ville regnereglene motsi hverandre.

  Eksempel: Med $a = 5$ er $5^3 = 125$, og $\frac{125}{125} = 1$. Regelen gir $5^{3-3} = 5^0$. Begge svarene er riktige, så $5^0 = 1$.

  Det stemmer med mønsteret $2^3 = 8$, $2^2 = 4$, $2^1 = 2$, $2^0 = 1$, der du deler på $2$ for hvert steg.

  Kravet $a \neq 0$ gjelder fortsatt. $\frac{0}{0}$ har ingen verdi, så $0^0$ er ikke definert her.
- Standardform brukes for svært store tall, for eksempel avstanden til sola, som er omtrent $1{,}5 \cdot 10^8$ km.

  Svært store tall har mange nuller. De er lette å skrive feil og vanskelige å sammenligne. På standardform ser du størrelsen på eksponenten med en gang. Avstanden til sola er omtrent $150\,000\,000$ km, og det skrives kort som $1{,}5 \cdot 10^8$ km.

  Avstanden til månen er omtrent $3{,}8 \cdot 10^5$ km. Eksponenten $8$ mot $5$ viser at sola er mye lenger unna. Den er omtrent $400$ ganger så langt borte.

  Du kan også regne med tall på standardform. Gang tallene for seg og tierpotensene for seg. Juster til slutt så tallet foran blir mellom $1$ og $10$.

  Eksempel:

  $$\left(3 \cdot 10^4\right) \cdot \left(5 \cdot 10^6\right) = 15 \cdot 10^{10} = 1{,}5 \cdot 10^{11}$$

  Vanlig feil: å stoppe ved $15 \cdot 10^{10}$. Tallet foran er større enn $10$, så du må flytte kommaet én plass og øke eksponenten med $1$.
- Noen skoler tar standardform i 8. trinn, andre i 9. trinn. I 9. trinn kommer også svært små tall med negative eksponenter: se [Standardform og svært store og små tall](kb:9-trinn/maleenheter/standardform).

  Skoler legger opp undervisningen litt ulikt. Noen tar standardform på 8. trinn, andre venter til 9. trinn. Lærer du det nå, starter du med store tall og positive eksponenter.

  På 9. trinn kommer også svært små tall. Da brukes negative eksponenter. Mønsteret med tierpotenser fortsetter nedover. For hvert steg deler du på $10$:

  $$10^2 = 100 \qquad 10^1 = 10 \qquad 10^0 = 1 \qquad 10^{-1} = 0{,}1 \qquad 10^{-2} = 0{,}01$$

  Eksempel: $0{,}003 = 3 \cdot 10^{-3}$. Kommaet flyttes tre plasser til høyre for å få $3$.

  Tips: Møter du svært små tall før du har lært negative eksponenter, kan du skrive dem som vanlige desimaltall. Standardform for små tall kommer på 9. trinn.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Skriv som én potens
- nivå: middels

#### a)
Skriv hvert uttrykk som én potens. Regn ut de to siste. $$5^4 \cdot 5^3 \qquad \frac{3^8}{3^5} \qquad \left(2^3\right)^2$$

##### Hint
Legg sammen, trekk fra eller gang eksponentene.

##### Løsning
$$5^4 \cdot 5^3 = 5^{4+3} = 5^7$$
$$\frac{3^8}{3^5} = 3^{8-5} = 3^3 = 27$$
$$\left(2^3\right)^2 = 2^{3 \cdot 2} = 2^6 = 64$$

### oving-4: Store tall på standardform
- nivå: vanskelig

#### a)
Skriv $45\,000\,000$ på standardform.

##### Hint
Flytt kommaet til det står ett siffer foran det. Tell hvor mange plasser du flyttet.

##### Løsning
Kommaet flyttes 7 plasser til venstre:
$$45\,000\,000 = 4{,}5 \cdot 10^7$$

#### b)
Regn ut og skriv svaret på standardform: $$\left(3 \cdot 10^4\right) \cdot \left(5 \cdot 10^6\right)$$

##### Hint
Gang tallene for seg og tierpotensene for seg. Sjekk at tallet foran er mellom 1 og 10.

##### Løsning
$$\left(3 \cdot 10^4\right) \cdot \left(5 \cdot 10^6\right) = 15 \cdot 10^{10} = 1{,}5 \cdot 10^{11}$$

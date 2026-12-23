---
tittel: Forkorting og fellesnevner
rekkefølge: 2
---
Når teller og nevner er primtallsfaktorisert, ser vi med en gang hvilke faktorer som kan forkortes, og hva den minste fellesnevneren er.

## Regler
- **Forkorte** (stryk felles faktorer i teller og nevner): $$\frac{84}{180} = \frac{2^2 \cdot 3 \cdot 7}{2^2 \cdot 3^2 \cdot 5} = \frac{7}{15}$$

  Å forkorte betyr å dele teller og nevner på det samme tallet. Verdien av brøken endrer seg ikke. Tenk på en pizza: $\frac{2}{4}$ av en pizza er like mye som $\frac{1}{2}$. Du har bare færre og større biter.

  Med primtallsfaktorisering ser du med en gang hva teller og nevner har felles. En faktor som står både over og under brøkstreken, kan strykes. Det er fordi $\frac{2}{2} = 1$, og å gange med $1$ endrer ingenting.

  Eksempel: Forkort $\frac{30}{42}$. Faktoriser teller og nevner, og stryk $2$ og $3$:

  $$\frac{30}{42} = \frac{2 \cdot 3 \cdot 5}{2 \cdot 3 \cdot 7} = \frac{5}{7}$$

  Det er ingen felles faktorer igjen, så brøken er forkortet så mye som mulig.

  Vanlig feil: å stryke en faktor bare i telleren eller bare i nevneren. Du må alltid stryke den samme faktoren begge steder.
- **Største felles faktor** (ta med de primfaktorene som finnes i begge, så mange ganger som i det tallet som har færrest): $$\text{SFF}(84, 180) = 2^2 \cdot 3 = 12$$

  Den største felles faktoren (SFF) er det største tallet som går opp i begge tallene. Du finner den fra primtallsfaktoriseringene. Ta med bare de primtallene som finnes i begge tallene. Ta hvert av dem med så mange ganger som i det tallet som har færrest.

  For $84 = 2^2 \cdot 3 \cdot 7$ og $180 = 2^2 \cdot 3^2 \cdot 5$ er det slik: $2$ finnes to ganger i begge, så du tar $2^2$. $3$ finnes én gang i $84$, så du tar $3$. $7$ og $5$ finnes bare i ett av tallene, så de er ikke med. SFF er $2^2 \cdot 3 = 12$. Sjekk: $84 = 12 \cdot 7$ og $180 = 12 \cdot 15$.

  Eksempel: $48 = 2^4 \cdot 3$ og $72 = 2^3 \cdot 3^2$. Da er

  $$\text{SFF}(48, 72) = 2^3 \cdot 3 = 24$$

  Vanlig feil: å ta det største antallet av hvert primtall. Da får du $2^4 \cdot 3^2 = 144$. Det er større enn begge tallene og kan ikke gå opp i dem.
- **Minste fellesnevner** (ta med hver primfaktor så mange ganger som den forekommer mest i én av nevnerne): $$12 = 2^2 \cdot 3,\quad 18 = 2 \cdot 3^2 \;\Rightarrow\; \text{fellesnevner } 2^2 \cdot 3^2 = 36$$

  Når du legger sammen brøker, må nevnerne være like. Den minste fellesnevneren er det minste tallet som alle nevnerne går opp i. Den må inneholde hele faktoriseringen til hver nevner. Derfor tar du med hvert primtall så mange ganger som det forekommer mest i én av nevnerne.

  $12 = 2^2 \cdot 3$ trenger to $2$-ere. $18 = 2 \cdot 3^2$ trenger to $3$-ere. Fellesnevneren $2^2 \cdot 3^2 = 36$ har begge deler. Den går opp i begge: $36 = 12 \cdot 3$ og $36 = 18 \cdot 2$.

  Eksempel: Regn ut $\frac{3}{8} + \frac{5}{12}$. $8 = 2^3$ og $12 = 2^2 \cdot 3$, så fellesnevneren er $2^3 \cdot 3 = 24$:

  $$\frac{3}{8} + \frac{5}{12} = \frac{9}{24} + \frac{10}{24} = \frac{19}{24}$$

  Vanlig feil: å ta med færrest mulig av hvert primtall, som for SFF. Da får du $2 \cdot 3 = 6$, men $12$ går ikke opp i $6$.

## Nøkkelpunkter
- Å gange nevnerne sammen gir alltid en fellesnevner, men ofte en unødvendig stor en: $12 \cdot 18 = 216$ mot $36$.

  Ganger du nevnerne sammen, får du alltid et tall som begge nevnerne går opp i. Men felles faktorer blir da tatt med to ganger. $12 \cdot 18 = 216$, mens den minste fellesnevneren er $36$. Store tall gir mer regning og flere steder å gjøre feil. Til slutt må du også forkorte mer.

  Eksempel: Regn ut $\frac{5}{12} + \frac{7}{18}$ med nevneren $216$:

  $$\frac{90}{216} + \frac{84}{216} = \frac{174}{216} = \frac{29}{36}$$

  Du må forkorte med $6$ til slutt. Med fellesnevneren $36$ får du $\frac{15}{36} + \frac{14}{36} = \frac{29}{36}$ med en gang.

  Når nevnerne ikke har noen felles primfaktor, er produktet den minste fellesnevneren. For $4$ og $9$ er $4 \cdot 9 = 36$ det beste valget.

  Tips: Se først etter felles faktorer i nevnerne. Finner du ingen, kan du trygt gange dem sammen.
- Forkort svaret til slutt ved å se etter felles primfaktorer.

  Når du har regnet ut et svar med brøk, skal svaret skrives så enkelt som mulig. Brøken kan ofte forkortes, selv om brøkene du startet med ikke kunne det.

  Gjør det i tre steg. Faktoriser telleren. Faktoriser nevneren. Stryk primtall som står begge steder.

  Eksempel: Regn ut $\frac{5}{12} + \frac{1}{4}$. Fellesnevneren er $12$:

  $$\frac{5}{12} + \frac{3}{12} = \frac{8}{12} = \frac{2^3}{2^2 \cdot 3} = \frac{2}{3}$$

  To $2$-ere står både over og under, og de strykes. Svaret er $\frac{2}{3}$.

  Tips: Er telleren et primtall som ikke går opp i nevneren, er brøken allerede forkortet. $\frac{29}{36}$ kan ikke forkortes, fordi $29$ er et primtall og $36 = 2^2 \cdot 3^2$.
- Vanlig feil: å forkorte ledd i stedet for faktorer. $\frac{3 + 5}{3}$ er ikke $5$, fordi 3 er et ledd og ikke en faktor i telleren.

  Du kan bare stryke noe som er en faktor, altså ganget med resten av telleren og nevneren. Et ledd er noe som er lagt til eller trukket fra. Det kan ikke strykes.

  Hvorfor? Å forkorte betyr å dele både teller og nevner på samme tall. Deler du $3 + 5$ på $3$, må du dele begge leddene: $\frac{3}{3} + \frac{5}{3}$. Det er ikke $1 + 5$.

  Gjør det slik. Regn ut telleren først, eller skriv den som et produkt. Stryk bare det som står med gangetegn.

  $$\frac{3 + 5}{3} = \frac{8}{3}$$

  Eksempel: I $\frac{3 \cdot 5}{3}$ er $3$ en faktor, og der er det riktig å stryke: svaret er $5$. I $\frac{2 + 6}{2}$ er $2$ et ledd. Regn ut telleren først: $\frac{8}{2} = 4$. Stryker du $2$-tallene, får du $6$, som er feil.
- Den største felles faktoren gir den raskeste forkortingen i ett steg.

  Den største felles faktoren (SFF) inneholder alle faktorene som teller og nevner har felles. Deler du på den, forsvinner alle de felles faktorene på én gang. Da er brøken ferdig forkortet i ett steg.

  Deler du på en mindre felles faktor, for eksempel $2$, må du gjenta flere ganger. Det tar lengre tid, og det er lett å stoppe for tidlig.

  Eksempel: Forkort $\frac{48}{72}$. SFF er $24$, fordi $48 = 24 \cdot 2$ og $72 = 24 \cdot 3$. Del begge på $24$:

  $$\frac{48}{72} = \frac{2}{3}$$

  Deler du på $2$ hver gang, får du $\frac{24}{36}$, $\frac{12}{18}$ og $\frac{6}{9}$. Så må du dele på $3$ for å få $\frac{2}{3}$. Det er fire steg i stedet for ett.

  Vanlig feil: å stoppe på $\frac{6}{9}$ og tro at brøken er ferdig. Sjekk alltid om teller og nevner har en felles faktor igjen.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Forkort brøkene
- nivå: middels
- regel: forkorte, storste-felles-faktor

#### a)
Forkort så mye som mulig: $\frac{48}{72}$ og $\frac{126}{210}$.

##### Hint
Primtallsfaktoriser teller og nevner, og stryk felles faktorer.

##### Løsning
$$\frac{48}{72} = \frac{2^4 \cdot 3}{2^3 \cdot 3^2} = \frac{2}{3}$$
$$\frac{126}{210} = \frac{2 \cdot 3^2 \cdot 7}{2 \cdot 3 \cdot 5 \cdot 7} = \frac{3}{5}$$

### oving-4: Fellesnevner med faktorisering
- nivå: vanskelig
- regel: minste-fellesnevner

#### a)
Regn ut $$\frac{5}{12} + \frac{7}{18}$$

##### Hint
$12 = 2^2 \cdot 3$ og $18 = 2 \cdot 3^2$. Hva er den minste fellesnevneren?

##### Løsning
Fellesnevneren er $2^2 \cdot 3^2 = 36$.
$$\frac{5}{12} + \frac{7}{18} = \frac{15}{36} + \frac{14}{36} = \frac{29}{36}$$

##### Svar
uttrykk: 29/36

#### b)
Regn ut $$\frac{7}{30} - \frac{2}{45}$$

##### Hint
$30 = 2 \cdot 3 \cdot 5$ og $45 = 3^2 \cdot 5$.

##### Løsning
Fellesnevneren er $2 \cdot 3^2 \cdot 5 = 90$.
$$\frac{7}{30} - \frac{2}{45} = \frac{21}{90} - \frac{4}{90} = \frac{17}{90}$$

##### Svar
uttrykk: 17/90

## Flervalg
### flervalg-1
- regel: forkorte

Forkort $\frac{36}{60}$ så mye som mulig.

- [x] $\frac{3}{5}$
  Riktig. $\frac{36}{60} = \frac{2^2 \cdot 3^2}{2^2 \cdot 3 \cdot 5} = \frac{3}{5}$. Det er ingen felles faktorer igjen.
- [ ] $\frac{6}{10}$
  Verdien er riktig, men du er ikke ferdig. $6$ og $10$ har fortsatt den felles faktoren $2$.
- [ ] $\frac{9}{15}$
  Verdien er riktig, men du er ikke ferdig. $9$ og $15$ har fortsatt den felles faktoren $3$.
- [ ] $\frac{12}{60}$
  Du har delt bare telleren på $3$. Du må dele teller og nevner på det samme tallet.

### flervalg-2
- regel: forkorte

Regn ut $\frac{2 + 6}{2}$.

- [x] $4$
  Riktig. Regn ut telleren først: $\frac{8}{2} = 4$.
- [ ] $6$
  Du har strøket $2$-tallene. $2$ er et ledd i telleren, ikke en faktor, så det kan ikke strykes.
- [ ] $7$
  Du har delt bare det første leddet på $2$ og fått $1 + 6$. Hele telleren skal deles: $\frac{8}{2} = 4$.
- [ ] $8$
  Du har glemt å dele på $2$. $2 + 6 = 8$ er bare telleren.

### flervalg-3
- regel: storste-felles-faktor

$60 = 2^2 \cdot 3 \cdot 5$ og $90 = 2 \cdot 3^2 \cdot 5$. Hva er den største felles faktoren (SFF)?

- [x] $30$
  Riktig. Ta med primtallene som finnes i begge, så mange ganger som i tallet som har færrest: $2 \cdot 3 \cdot 5 = 30$.
- [ ] $180$
  Du har tatt det største antallet av hvert primtall: $2^2 \cdot 3^2 \cdot 5$. $180$ er større enn begge tallene og kan ikke gå opp i dem.
- [ ] $10$
  Du har glemt $3$. $3$ finnes i begge tallene, så SFF er $2 \cdot 3 \cdot 5 = 30$.
- [ ] $5400$
  Du har ganget tallene: $60 \cdot 90$. SFF er det største tallet som går opp i begge, så den kan ikke være større enn $60$.

### flervalg-4
- regel: storste-felles-faktor, forkorte

Hvilket tall bør du dele teller og nevner på for å forkorte $\frac{84}{126}$ ferdig i ett steg?

- [x] $42$
  Riktig. $84 = 2^2 \cdot 3 \cdot 7$ og $126 = 2 \cdot 3^2 \cdot 7$, så SFF er $2 \cdot 3 \cdot 7 = 42$. Da får du $\frac{2}{3}$ med en gang.
- [ ] $2$
  $2$ går opp i begge, men det er ikke den største felles faktoren. Du får $\frac{42}{63}$ og må forkorte mer.
- [ ] $14$
  $14$ går opp i begge, men det er ikke den største felles faktoren. Du får $\frac{6}{9}$ og må dele på $3$ til.
- [ ] $252$
  $252$ er minste fellesnevner, ikke SFF. Du har tatt det største antallet av hvert primtall.

### flervalg-5
- regel: minste-fellesnevner

Hva er den minste fellesnevneren for $\frac{1}{6}$ og $\frac{3}{10}$?

- [x] $30$
  Riktig. $6 = 2 \cdot 3$ og $10 = 2 \cdot 5$. Ta med hvert primtall så mange ganger som det forekommer mest: $2 \cdot 3 \cdot 5 = 30$.
- [ ] $60$
  Du har ganget nevnerne: $6 \cdot 10$. Det er en fellesnevner, men ikke den minste, fordi $2$ er med to ganger.
- [ ] $2$
  Du har tatt bare det nevnerne har felles, som for SFF. $6$ og $10$ går ikke opp i $2$.
- [ ] $16$
  Du har lagt sammen nevnerne. Verken $6$ eller $10$ går opp i $16$.

### flervalg-6
- regel: minste-fellesnevner

Regn ut $\frac{1}{6} + \frac{3}{10}$, og forkort svaret.

- [x] $\frac{7}{15}$
  Riktig. $\frac{5}{30} + \frac{9}{30} = \frac{14}{30}$, og forkortet med $2$ blir det $\frac{7}{15}$.
- [ ] $\frac{4}{16}$
  Du har lagt sammen tellerne og nevnerne hver for seg. Gjør om til fellesnevneren $30$ først.
- [ ] $\frac{14}{30}$
  Verdien er riktig, men svaret er ikke forkortet. $14$ og $30$ har den felles faktoren $2$.
- [ ] $\frac{4}{30}$
  Du har byttet nevner uten å utvide tellerne. $\frac{1}{6} = \frac{5}{30}$ og $\frac{3}{10} = \frac{9}{30}$.

### flervalg-7
- regel: minste-fellesnevner

Regn ut $\frac{3}{4} + \frac{5}{6}$, og forkort svaret.

- [x] $\frac{19}{12}$
  Riktig. Fellesnevneren er $2^2 \cdot 3 = 12$: $\frac{9}{12} + \frac{10}{12} = \frac{19}{12}$.
- [ ] $\frac{8}{10}$
  Du har lagt sammen tellerne og nevnerne hver for seg. Gjør om til fellesnevneren $12$ først.
- [ ] $\frac{38}{24}$
  Verdien er riktig, men $24 = 4 \cdot 6$ er ikke den minste fellesnevneren, og svaret er ikke forkortet. Del på $2$: $\frac{19}{12}$.
- [ ] $\frac{19}{24}$
  Du har brukt nevneren $24$, men tellerne til nevneren $12$. Med nevner $24$ blir det $\frac{18}{24} + \frac{20}{24}$.

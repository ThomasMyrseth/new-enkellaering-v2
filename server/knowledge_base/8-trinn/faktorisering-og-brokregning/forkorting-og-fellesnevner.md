---
tittel: Forkorting og fellesnevner
rekkefølge: 2
---
Når teller og nevner er primtallsfaktorisert, ser vi med en gang hvilke faktorer som kan forkortes, og hva den minste fellesnevneren er.

## Regler
- **Forkorte** (stryk felles faktorer i teller og nevner): $$\frac{84}{180} = \frac{2^2 \cdot 3 \cdot 7}{2^2 \cdot 3^2 \cdot 5} = \frac{7}{15}$$
- **Største felles faktor** (ta med de primfaktorene som finnes i begge, så mange ganger som i det tallet som har færrest): $$\text{SFF}(84, 180) = 2^2 \cdot 3 = 12$$
- **Minste fellesnevner** (ta med hver primfaktor så mange ganger som den forekommer mest i én av nevnerne): $$12 = 2^2 \cdot 3,\quad 18 = 2 \cdot 3^2 \;\Rightarrow\; \text{fellesnevner } 2^2 \cdot 3^2 = 36$$

## Nøkkelpunkter
- Å gange nevnerne sammen gir alltid en fellesnevner, men ofte en unødvendig stor en: $12 \cdot 18 = 216$ mot $36$.
- Forkort svaret til slutt ved å se etter felles primfaktorer.
- Vanlig feil: å forkorte ledd i stedet for faktorer. $\frac{3 + 5}{3}$ er ikke $5$, fordi 3 er et ledd og ikke en faktor i telleren.
- Den største felles faktoren gir den raskeste forkortingen i ett steg.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Forkort brøkene
- nivå: middels

#### a)
Forkort så mye som mulig: $\frac{48}{72}$ og $\frac{126}{210}$.

##### Hint
Primtallsfaktoriser teller og nevner, og stryk felles faktorer.

##### Løsning
$$\frac{48}{72} = \frac{2^4 \cdot 3}{2^3 \cdot 3^2} = \frac{2}{3}$$
$$\frac{126}{210} = \frac{2 \cdot 3^2 \cdot 7}{2 \cdot 3 \cdot 5 \cdot 7} = \frac{3}{5}$$

### oving-4: Fellesnevner med faktorisering
- nivå: vanskelig

#### a)
Regn ut $$\frac{5}{12} + \frac{7}{18}$$

##### Hint
$12 = 2^2 \cdot 3$ og $18 = 2 \cdot 3^2$. Hva er den minste fellesnevneren?

##### Løsning
Fellesnevneren er $2^2 \cdot 3^2 = 36$.
$$\frac{5}{12} + \frac{7}{18} = \frac{15}{36} + \frac{14}{36} = \frac{29}{36}$$

#### b)
Regn ut $$\frac{7}{30} - \frac{2}{45}$$

##### Hint
$30 = 2 \cdot 3 \cdot 5$ og $45 = 3^2 \cdot 5$.

##### Løsning
Fellesnevneren er $2 \cdot 3^2 \cdot 5 = 90$.
$$\frac{7}{30} - \frac{2}{45} = \frac{21}{90} - \frac{4}{90} = \frac{17}{90}$$

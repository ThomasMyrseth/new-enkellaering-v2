---
tittel: Spredningsmål
rekkefølge: 2
---
Spredningsmålene variasjonsbredde, kvartilbredde og standardavvik sier hvor mye dataene varierer. To datasett kan ha samme gjennomsnitt, men svært ulik spredning.

## Regler
- **Variasjonsbredde**: $$\text{variasjonsbredde} = \text{største verdi} - \text{minste verdi}$$
- **Kvartilbredde** ($Q_1$ er medianen av den nedre halvdelen, $Q_3$ medianen av den øvre halvdelen): $$\text{kvartilbredde} = Q_3 - Q_1$$
- **Standardavvik** ($n$ observasjoner, gjennomsnitt $\bar{x}$): $$s = \sqrt{\frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \dots + (x_n - \bar{x})^2}{n}}$$

## Nøkkelpunkter
- Sentralmål sier hva som er typisk. Spredningsmål sier hvor mye verdiene varierer rundt det typiske.
- Variasjonsbredden påvirkes sterkt av én ekstrem verdi. Kvartilbredden gjør det ikke, fordi den bare ser på den midterste halvdelen.
- Standardavviket måler omtrent hvor langt verdiene i snitt ligger fra gjennomsnittet. Regn det ut i regneark (funksjonen STDAV.P) eller GeoGebra når datasettet er stort.
- Sammenlign to grupper med både et sentralmål og et spredningsmål, og skriv konklusjonen med ord.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Sammenlign to klasser
- nivå: middels

#### a)
Sju elever i 9A og sju elever i 9B har registrert hvor mange timer de trener i uka:

- 9A: 3, 4, 4, 5, 5, 6, 8
- 9B: 1, 2, 5, 5, 6, 7, 9

Finn gjennomsnitt, median, variasjonsbredde og kvartilbredde for begge klassene. Sammenlign klassene.

##### Hint
Med sju tall er medianen tall nummer 4. Den nedre halvdelen er de tre første tallene, og den øvre halvdelen er de tre siste.

##### Løsning
9A: $\bar{x} = \frac{35}{7} = 5$, median 5, variasjonsbredde $8 - 3 = 5$, $Q_1 = 4$, $Q_3 = 6$, kvartilbredde 2.

9B: $\bar{x} = \frac{35}{7} = 5$, median 5, variasjonsbredde $9 - 1 = 8$, $Q_1 = 2$, $Q_3 = 7$, kvartilbredde 5.

Klassene trener like mye i gjennomsnitt, og medianen er den samme. I 9B er spredningen mye større: noen trener svært lite og noen svært mye. I 9A trener elevene mer likt.

### oving-4: Standardavvik for hånd
- nivå: vanskelig

#### a)
Finn standardavviket til datasettet 2, 4, 4, 4, 5, 5, 7, 9.

##### Hint
Finn gjennomsnittet først. Regn så ut $(x - \bar{x})^2$ for hver verdi, finn gjennomsnittet av disse og ta kvadratroten.

##### Løsning
$$\bar{x} = \frac{40}{8} = 5$$
Kvadrerte avvik: $9, 1, 1, 1, 0, 0, 4, 16$. Summen er 32.
$$s = \sqrt{\frac{32}{8}} = \sqrt{4} = 2$$

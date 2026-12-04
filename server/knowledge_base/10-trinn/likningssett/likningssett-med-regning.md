---
tittel: Likningssett med innsetting og addisjon
rekkefølge: 2
---
Et likningssett er to likninger med to ukjente som skal gjelde samtidig. Vi løser det ved å fjerne den ene ukjente, enten ved innsetting eller ved å legge sammen eller trekke fra likningene.

## Regler
- **Likningssett med to ukjente**: $$\begin{cases} a_1 x + b_1 y = c_1 \\ a_2 x + b_2 y = c_2 \end{cases}$$
- **Innsettingsmetoden** (løs den ene likningen for $y$ og sett inn i den andre): $$x + y = c_1 \;\Rightarrow\; y = c_1 - x$$
- **Addisjonsmetoden** (samme koeffisient foran $y$ i begge likningene): $$(a_1 - a_2)x = c_1 - c_2$$

## Nøkkelpunkter
- Definer de ukjente med ord, for eksempel «$x$ er prisen for én toast i kroner».
- Når to handlekurver bare skiller seg i én vare, gir differansen i pris prisen på den varen. Det er addisjonsmetoden i praksis.
- Antall og pris: én likning for antallet varer og én for beløpet.
- Sett prøve i begge de opprinnelige likningene.
- På del 2 kan du løse likningssettet med CAS i GeoGebra, men du må vise hvilke likninger du har laget.

## Eksamensoppgaver
### eksamen-1: Finn prisen fra to dagers salg
- eksamen: 10. trinn vår 2025
- dato: 2025-05-20
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/ut_v25.pdf
- side: 5
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_25

#### a)
En kiosk selger toast og smoothies. På mandag selger kiosken 25 toast og 30 smoothies for til sammen 2 150 kroner. På tirsdag selger den 15 toast og 30 smoothies for til sammen 1 650 kroner. Prisene er de samme begge dagene.

Hvor mye koster én smoothie?

##### Hint
Antall smoothies er det samme begge dagene. Hva skyldes forskjellen i inntekt?

##### Løsning
La $x$ være prisen for én toast og $y$ prisen for én smoothie.
$$\begin{cases} 25x + 30y = 2150 \\ 15x + 30y = 1650 \end{cases}$$
Trekker vi den andre likningen fra den første, får vi
$$10x = 500 \quad\Rightarrow\quad x = 50$$
$$25 \cdot 50 + 30y = 2150 \quad\Rightarrow\quad 30y = 900 \quad\Rightarrow\quad y = 30$$
Én smoothie koster 30 kroner.

### eksamen-2: Lag et likningssett for salg på kafé
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 2
- oppgave: 4
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del2.pdf
- side: 6
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_26

#### a)
På en skolekafé solgte 10B til sammen 148 vafler og kopper kaffe for 3 040 kroner. En vaffel kostet 25 kroner og en kopp kaffe 15 kroner.

Lag et likningssett, og finn ut hvor mange vafler og hvor mange kopper kaffe klassen solgte.

##### Hint
La $x$ være antall vafler og $y$ antall kopper kaffe. Lag én likning for antallet og én for beløpet.

##### Løsning
$$\begin{cases} x + y = 148 \\ 25x + 15y = 3040 \end{cases}$$
Fra den første likningen er $y = 148 - x$. Innsatt i den andre:
$$25x + 15(148 - x) = 3040 \quad\Rightarrow\quad 10x + 2220 = 3040 \quad\Rightarrow\quad x = 82$$
$$y = 148 - 82 = 66$$
Klassen solgte 82 vafler og 66 kopper kaffe. Prøve: $82 \cdot 25 + 66 \cdot 15 = 2050 + 990 = 3040$.

## Øvingsoppgaver
### oving-3: Løs ved innsetting
- nivå: middels

#### a)
Løs likningssettet $$\begin{cases} y = 2x - 1 \\ 3x + 2y = 12 \end{cases}$$

##### Hint
Sett uttrykket for $y$ fra den første likningen inn i den andre.

##### Løsning
$$3x + 2(2x - 1) = 12 \quad\Rightarrow\quad 7x - 2 = 12 \quad\Rightarrow\quad x = 2$$
$$y = 2 \cdot 2 - 1 = 3$$
Løsningen er $x = 2$ og $y = 3$.

### oving-4: Kinobilletter
- nivå: vanskelig

#### a)
To voksne og tre barn betaler til sammen 590 kroner for kinobilletter. Tre voksne og ett barn betaler 570 kroner. Hva koster en voksenbillett og en barnebillett?

##### Hint
Her har ingen av de ukjente samme koeffisient i begge likningene. Løs den andre likningen for barneprisen og sett inn i den første.

##### Løsning
La $v$ være prisen for en voksenbillett og $b$ for en barnebillett.
$$\begin{cases} 2v + 3b = 590 \\ 3v + b = 570 \end{cases}$$
Fra den andre likningen er $b = 570 - 3v$. Innsatt i den første:
$$2v + 3(570 - 3v) = 590 \quad\Rightarrow\quad -7v + 1710 = 590 \quad\Rightarrow\quad v = 160$$
$$b = 570 - 3 \cdot 160 = 90$$
En voksenbillett koster 160 kroner og en barnebillett 90 kroner.

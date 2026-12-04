---
tittel: Likningssystemer
rekkefølge: 2
---
Et likningssystem er to likninger med to ukjente som skal stemme samtidig. Løsningen er et tallpar, og grafisk er det skjæringspunktet mellom to linjer.

## Regler
- **Innsettingsmetoden**: løs den ene likningen for én ukjent og sett uttrykket inn i den andre, for eksempel $$y = 7 - 2x \quad\Rightarrow\quad 3x - (7 - 2x) = 8$$
- **Addisjonsmetoden** (koeffisientene foran én ukjent er motsatte tall): $$\begin{aligned} 2x + y &= 7 \\ 3x - y &= 8 \end{aligned} \quad\Rightarrow\quad 5x = 15$$
- **Grafisk løsning**: skriv begge likningene på formen $y = ax + b$. Løsningen er skjæringspunktet $$(x, y)$$

## Nøkkelpunkter
- Sett prøve i begge likningene, ikke bare i den ene.
- I tekstoppgaver: la $x$ og $y$ stå for hver sin ukjente, og skriv det ned.
- «Store sekker veier 7 kg mer enn små» gir $y = x + 7$. Da kan du bruke innsetting med én gang.
- Grafisk løsning på del 1: finn to punkter på hver linje, for eksempel skjæringen med $y$-aksen og ett punkt til.
- På del 2 kan du bruke CAS eller verktøyet «Skjæring» i GeoGebra. Dokumenter hva du gjør.

## Eksamensoppgaver
### eksamen-2: Løs ved regning og grafisk
- eksamen: 2P vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 11
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V26_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/2P_2026_V%C3%A5r_L%C3%98SNING

#### a)
Løs likningssystemet ved regning.
$$\begin{aligned} 2x + y &= 7 \\ 3x - y &= 8 \end{aligned}$$

##### Hint
Legg sammen likningene. Da forsvinner $y$.

##### Løsning
$$5x = 15 \quad\Rightarrow\quad x = 3$$
Satt inn i den første: $2 \cdot 3 + y = 7$, så $y = 1$.

Løsningen er $x = 3$ og $y = 1$.

#### b)
Løs likningssystemet grafisk.

##### Hint
Skriv likningene som $y = -2x + 7$ og $y = 3x - 8$, og tegn begge linjene.

##### Løsning
Linjen $y = -2x + 7$ går gjennom $(0, 7)$ og $(3, 1)$. Linjen $y = 3x - 8$ går gjennom $(0, -8)$ og $(3, 1)$. Linjene skjærer hverandre i $(3, 1)$, så $x = 3$ og $y = 1$.

### eksamen-3: Små og store kasser
- eksamen: 2P vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 3
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/2P_2025_V%C3%A5r_L%C3%98SNING

#### a)
Emil har tre små og to store kasser. Til sammen veier de 41 kg. En stor kasse veier 8 kg mer enn en liten. Hvor mye veier en liten og en stor kasse?

##### Hint
La $x$ være vekten av en liten kasse. Da veier en stor kasse $x + 8$.

##### Løsning
$$3x + 2(x + 8) = 41 \quad\Rightarrow\quad 5x + 16 = 41 \quad\Rightarrow\quad x = 5$$
En liten kasse veier 5 kg, og en stor kasse veier 13 kg. Prøve: $3 \cdot 5 + 2 \cdot 13 = 41$.

### eksamen-4: Boller og kakao
- eksamen: 2P vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 4
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/2P_2024_V%C3%A5r_L%C3%98SNING

#### a)
En klasse kjøpte 20 boller og 20 kopper kakao. Til sammen betalte de 700 kroner. En kopp kakao kostet 5 kroner mer enn en bolle. Hva kostet en bolle, og hva kostet en kopp kakao?

##### Hint
La $x$ være prisen for en bolle. Skriv prisen for kakao med $x$.

##### Løsning
$$20x + 20(x + 5) = 700 \quad\Rightarrow\quad 40x + 100 = 700 \quad\Rightarrow\quad x = 15$$
En bolle kostet 15 kroner, og en kopp kakao kostet 20 kroner.

## Øvingsoppgaver
### oving-3: Kinobilletter
- nivå: middels

#### a)
Tre voksenbilletter og to barnebilletter koster 620 kroner. To voksenbilletter og fire barnebilletter koster 600 kroner. Hva koster hver billett?

##### Hint
La $v$ være prisen for en voksenbillett og $b$ prisen for en barnebillett. Gang den første likningen med 2, og trekk fra den andre.

##### Løsning
$$\begin{aligned} 3v + 2b &= 620 \\ 2v + 4b &= 600 \end{aligned}$$
Den første likningen ganget med 2 gir $6v + 4b = 1240$. Vi trekker fra den andre:
$$4v = 640 \quad\Rightarrow\quad v = 160$$
$$3 \cdot 160 + 2b = 620 \quad\Rightarrow\quad b = 70$$
En voksenbillett koster 160 kroner, og en barnebillett koster 70 kroner.

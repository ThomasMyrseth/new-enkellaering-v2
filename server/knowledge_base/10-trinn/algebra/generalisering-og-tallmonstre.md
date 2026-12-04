---
tittel: Generalisering og tallmønstre
rekkefølge: 3
---
Å generalisere er å finne en regel som gjelder for alle tall, og vise at den alltid stemmer. Vi bruker bokstaver for å beskrive figurmønstre, tallmønstre og påstander om hele tall.

## Regler
- **Partall og oddetall** ($n$ er et heltall): $$\text{partall: } 2n, \qquad \text{oddetall: } 2n + 1$$
- **Påfølgende heltall**: $$n,\ n + 1,\ n + 2$$
- **Lineært mønster** (første tall $a_1$, øker med $d$ hver gang): $$a_n = a_1 + (n - 1) \cdot d$$
- **Kvadrattall og rektangeltall**: $$K_n = n^2, \qquad R_n = n(n + 1)$$
- **Tosifret tall** (sifrene $a$ og $b$): $$10a + b$$

## Nøkkelpunkter
- Å prøve med noen tall er utforsking, ikke bevis. Et bevis bruker bokstaver og gjelder derfor for alle tall.
- Se på differansene i et tallmønster: konstant differanse gir et lineært mønster. Differanser som øker jevnt (for eksempel 5, 7, 9) tyder på et $n^2$-ledd.
- Sjekk alltid formelen mot tallene eller figurene du har fått.
- Figurmønstre: se hvordan figuren er bygd opp (midtdel, armer, ramme), og skriv hver del med $n$.

## Eksamensoppgaver
### eksamen-3: Formel for et tallmønster
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 1
- oppgave: 3
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del1.pdf
- side: 5
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_1_10kl_V%C3%A5r_26

#### a)
Et tallmønster starter slik: 3, 8, 15, 24. Skriv de to neste tallene i mønsteret.

##### Hint
Se på differansene mellom tallene som står ved siden av hverandre.

##### Løsning
Differansene er 5, 7 og 9. De neste differansene blir 11 og 13:
$$24 + 11 = 35, \qquad 35 + 13 = 48$$

#### b)
Lag en formel for tall nummer $n$ i mønsteret, og vis at formelen stemmer for tall nummer 4.

##### Hint
Sammenlign tallene med kvadrattallene 1, 4, 9, 16, eller prøv å skrive hvert tall som et produkt av to tall.

##### Løsning
$3 = 1 \cdot 3$, $8 = 2 \cdot 4$, $15 = 3 \cdot 5$, $24 = 4 \cdot 6$. Tall nummer $n$ er
$$T_n = n(n + 2) = n^2 + 2n$$
Kontroll: $T_4 = 4 \cdot 6 = 24$. Formelen stemmer.

### eksamen-4: Hvorfor blir svaret alltid 9?
- eksamen: 10. trinn vår 2026
- dato: 2026-05-26
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/10-kl/opgLK20/MAT0015_26_Del2.pdf
- side: 8
- løsningsforslag: https://matematikk.net/side/L%C3%B8sning_del_2_10kl_V%C3%A5r_26

#### a)
Lina gjør dette:

1. Hun velger to ulike sifre fra 1 til 9.
2. Hun lager et tosifret tall av sifrene, med det største sifferet først.
3. Hun bytter om sifrene og får et nytt tosifret tall.
4. Hun trekker det minste tallet fra det største.
5. Hun deler svaret på differansen mellom de to sifrene.

Prøv med to sifre du velger selv.

##### Hint
Prøv for eksempel med 7 og 2.

##### Løsning
Med 7 og 2: $72 - 27 = 45$ og $7 - 2 = 5$, så
$$\frac{45}{5} = 9$$

#### b)
Generaliser framgangsmåten, og vis at svaret alltid blir 9.

##### Hint
Kall det største sifferet $a$ og det minste $b$. Det tosifrede tallet er da $10a + b$.

##### Løsning
$$(10a + b) - (10b + a) = 9a - 9b = 9(a - b)$$
$$\frac{9(a - b)}{a - b} = 9$$
Vi kan dele på $a - b$ fordi sifrene er ulike. Svaret blir derfor 9 uansett hvilke sifre vi velger.

## Øvingsoppgaver
### oving-6: Fyrstikkmønster
- nivå: middels

#### a)
Med fyrstikker lager Ola en rekke av kvadrater. Ett kvadrat krever 4 fyrstikker, to kvadrater i rekke krever 7, og tre kvadrater krever 10. Lag en formel for antall fyrstikker $F_n$ i figur $n$, og finn $F_{20}$.

##### Hint
Det første kvadratet krever 4 fyrstikker. Hvor mange nye fyrstikker trengs for hvert nytt kvadrat?

##### Løsning
Hvert nye kvadrat krever 3 fyrstikker, fordi det deler én side med kvadratet før.
$$F_n = 4 + 3(n - 1) = 3n + 1, \qquad F_{20} = 3 \cdot 20 + 1 = 61$$

#### b)
Hvilken figur bruker 100 fyrstikker?

##### Hint
Løs likningen $3n + 1 = 100$.

##### Løsning
$$3n + 1 = 100 \quad\Rightarrow\quad 3n = 99 \quad\Rightarrow\quad n = 33$$
Figur 33 bruker 100 fyrstikker.

### oving-7: Bevis med bokstaver
- nivå: vanskelig

#### a)
Vis at summen av tre påfølgende heltall alltid er delelig med 3.

##### Hint
Kall det første tallet $n$. Skriv summen og faktoriser.

##### Løsning
$$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$$
Summen er 3 ganger et heltall, og derfor alltid delelig med 3.

#### b)
Vis at differansen mellom kvadratene av to påfølgende heltall er lik summen av de to tallene. For eksempel er $6^2 - 5^2 = 11 = 5 + 6$.

##### Hint
Kall tallene $n$ og $n + 1$, og regn ut $(n + 1)^2 - n^2$ med første kvadratsetning.

##### Løsning
$$(n + 1)^2 - n^2 = n^2 + 2n + 1 - n^2 = 2n + 1 = n + (n + 1)$$
Differansen er lik summen av tallene.

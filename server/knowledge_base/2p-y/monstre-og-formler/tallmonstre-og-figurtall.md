---
tittel: Tallmønstre og figurtall
rekkefølge: 1
---
Et figurmønster vokser etter en fast regel. Ved å telle i figur 1, 2 og 3 og se hvordan figuren er bygd opp, kan du lage en formel for figur $n$ og regne ut antallet i en figur du ikke har tegnet.

## Regler
- **Lineært mønster** (øker med $d$ hver gang, $a_1$ i figur 1): $$a_n = a_1 + (n - 1) \cdot d$$
- **Kvadrattall**: $$n^2 = 1, 4, 9, 16, \ldots$$
- **Rektangeltall**: $$n(n + 1) = 2, 6, 12, 20, \ldots$$
- **Trekanttall**: $$\frac{n(n + 1)}{2} = 1, 3, 6, 10, \ldots$$

## Nøkkelpunkter
- Se på hvordan figuren er bygd: et kvadrat, et rektangel, rader og søyler. Beskriv delene med $n$.
- Lik økning hver gang gir et lineært uttrykk. Økende økning tyder på et ledd med $n^2$.
- Kontroller formelen ved å sette inn $n = 1, 2, 3$ og sammenligne med figurene.
- Når noen ruter har en annen farge, finn ofte totalen først og trekk fra den andre fargen.
- Se figuren [Figurtall](kb:2p-y/monstre-og-formler/figur/figurtall) for et mønster du kan bla gjennom.

## Eksamensoppgaver
### eksamen-1: Kvadrat med en ekstra rad
- eksamen: 2P-Y vår 2024
- dato: 2024-05-24
- del: 1
- oppgave: 4
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v24-LK20.pdf
- side: 14
- løsningsforslag: https://matematikk.net/side/Eksamensoppgaver

#### a)
Figurene er laget av små sirkler. Figur $n$ består av et kvadrat med $n$ rader og $n$ sirkler i hver rad, og under kvadratet ligger én rad med $n + 2$ sirkler. Figur 1 har 4 sirkler, figur 2 har 8 og figur 3 har 14. Hvor mange sirkler er det i figur 4 og i figur 9?

##### Hint
Tell kvadratet og den nederste raden hver for seg.

##### Løsning
Figur 4: $4 \cdot 4 + (4 + 2) = 16 + 6 = 22$ sirkler.

Figur 9: $9 \cdot 9 + (9 + 2) = 81 + 11 = 92$ sirkler.

#### b)
Beskriv mønsteret, og finn et uttrykk for antall sirkler i figur $n$.

##### Hint
Kvadratet har $n^2$ sirkler. Hvor mange ligger i raden under?

##### Løsning
Kvadratet vokser med én rad og én søyle for hver figur, og den nederste raden får én sirkel mer for hver figur.
$$S(n) = n^2 + (n + 2) = n^2 + n + 2$$
Kontroll: $S(1) = 4$, $S(2) = 8$ og $S(3) = 14$.

### eksamen-2: Grønne og hvite kvadrater
- eksamen: 2P-Y vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 6
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/2PY/LK20/2py-v25-LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2PY_2025_v%C3%A5r_L%C3%98SNING

#### a)
Figur $n$ er et rektangel av små kvadrater. Det er $2n + 1$ kvadrater i bredden og $n + 2$ i høyden. I nest nederste rad er alle kvadratene unntatt de to ytterste hvite. Alle de andre kvadratene er grønne. Hvor mange grønne kvadrater er det i figur 5?

##### Hint
Finn antall kvadrater totalt og antall hvite i figur 5.

##### Løsning
Figur 5 er $11 \cdot 7 = 77$ kvadrater. Nest nederste rad har 11 kvadrater, og $11 - 2 = 9$ av dem er hvite.
$$77 - 9 = 68$$
Det er 68 grønne kvadrater i figur 5.

#### b)
Lag en formel for antall hvite kvadrater i figur $n$.

##### Hint
Raden har $2n + 1$ kvadrater, og to av dem er grønne.

##### Løsning
$$H(n) = (2n + 1) - 2 = 2n - 1$$

#### c)
Lag en formel for antall grønne kvadrater i figur $n$.

##### Hint
Totalt antall minus hvite.

##### Løsning
$$G(n) = (2n + 1)(n + 2) - (2n - 1) = 2n^2 + 5n + 2 - 2n + 1 = 2n^2 + 3n + 3$$
Kontroll: $G(1) = 8$, $G(2) = 17$ og $G(5) = 68$.

## Øvingsoppgaver
### oving-1: Fyrstikkmønster
- nivå: lett

#### a)
Et mønster av fyrstikker har 5, 9, 13 og 17 fyrstikker i figur 1 til 4. Finn en formel for figur $n$, og regn ut antallet i figur 20.

##### Hint
Hvor mange fyrstikker kommer til hver gang?

##### Løsning
Det kommer 4 fyrstikker til hver gang:
$$F(n) = 5 + (n - 1) \cdot 4 = 4n + 1$$
$$F(20) = 4 \cdot 20 + 1 = 81$$

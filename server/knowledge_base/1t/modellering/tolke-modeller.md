---
tittel: Tolke og vurdere modeller
rekkefølge: 3
---
En modell er bare nyttig når svarene tolkes i situasjonen. Her øver vi på å gi praktiske tolkninger av funksjonsverdier, stigningstall og momentan vekstfart, og på å vurdere gyldighetsområdet.

## Regler
- **Gjennomsnittlig vekstfart** (enhet for $y$ per enhet for $x$): $$\frac{f(b) - f(a)}{b - a}$$
- **Momentan vekstfart**: $$f'(a) \approx \text{endring i } f \text{ når } x \text{ øker med 1 fra } a$$
- **Gyldighetsområde**: $$D_f = \text{de } x\text{-verdiene der modellen gir mening}$$

## Nøkkelpunkter
- En tolkning svarer på «hva betyr tallet i virkeligheten?». Bruk ord fra oppgaven og riktige enheter.
- Negativ momentan vekstfart betyr at størrelsen avtar akkurat der, selv om den kan være stor.
- Gyldighetsområdet styres av fysiske grenser (lengder over 0, begrenset materiale) og av dataene modellen bygger på.
- Les teksten nøye: hvilke tall er data, og hvilke er antakelser? Vurder om antakelsene er rimelige.

## Eksamensoppgaver
### eksamen-5: Overskudd fra bollesalg
- eksamen: 1T vår 2024
- dato: 2024-05-23
- del: 2
- oppgave: 1
- poeng: 8
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V24_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/1T_2024_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Tabellen viser hvor mange boller en skolekantine solgte noen uker, og overskuddet salget ga.

| Solgte boller | 100 | 150 | 200 | 250 | 300 |
|---|---|---|---|---|---|
| Overskudd (kr) | 1420 | 2380 | 3010 | 3190 | 2990 |

Vis at $O(x) = -0{,}08x^2 + 40x - 1800$ er en god modell for overskuddet når kantinen selger $x$ boller i uken.

##### Hint
Regn ut $O(x)$ for tallene i tabellen, eller bruk andregradsregresjon.

##### Løsning
$$O(100) = 1400, \quad O(150) = 2400, \quad O(200) = 3000, \quad O(250) = 3200, \quad O(300) = 3000$$
Avvikene fra tabellen er under 30 kr, så modellen passer godt.

#### b)
Hvor mange boller må kantinen selge for at overskuddet skal bli størst mulig, og hvor stort blir det?

##### Hint
Finn toppunktet, for eksempel med $O'(x) = 0$.

##### Løsning
$$O'(x) = -0{,}16x + 40 = 0 \quad\Rightarrow\quad x = 250$$
$O(250) = 3200$. Kantinen bør selge 250 boller, og overskuddet blir 3200 kr.

#### c)
Bestem stigningstallet til linjen gjennom $(100, O(100))$ og $(200, O(200))$. Gi en praktisk tolkning.

##### Hint
Bruk verdiene fra a).

##### Løsning
$$\frac{3000 - 1400}{200 - 100} = 16$$
Når salget øker fra 100 til 200 boller, øker overskuddet i gjennomsnitt med 16 kr per ekstra bolle.

#### d)
Bestem den momentane vekstfarten når $x = 280$. Gi en praktisk tolkning.

##### Hint
Regn ut $O'(280)$.

##### Løsning
$$O'(280) = -0{,}16 \cdot 280 + 40 = -4{,}8$$
Når kantinen selger 280 boller, minker overskuddet med omtrent 4,80 kr for hver ekstra bolle de selger.

## Øvingsoppgaver
### oving-4: Gyldighetsområde og største areal
- nivå: vanskelig

#### a)
Kari har 60 m gjerde og vil lage to like store rektangulære innhegninger ved siden av hverandre, med felles skillevegg. Gjerdet består av to lengder $L$ og tre bredder $b$. Sett opp en modell $A(b)$ for det samlede arealet, og bestem gyldighetsområdet.

##### Hint
$2L + 3b = 60$. Løs for $L$ og sett inn i $A = L \cdot b$. Både $L$ og $b$ må være positive.

##### Løsning
$$L = \frac{60 - 3b}{2}, \qquad A(b) = b \cdot \frac{60 - 3b}{2} = 30b - 1{,}5b^2$$
$b > 0$ og $L > 0$ gir $0 < b < 20$.

#### b)
Hvilken bredde gir størst samlet areal, og hvor stort er det?

##### Hint
Finn toppunktet til $A(b)$.

##### Løsning
$$A'(b) = 30 - 3b = 0 \quad\Rightarrow\quad b = 10$$
$A(10) = 300 - 150 = 150$. Bredden 10 m og lengden $L = 15$ m gir størst areal, 150 m².

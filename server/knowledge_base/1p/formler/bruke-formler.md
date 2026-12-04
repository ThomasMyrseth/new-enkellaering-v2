---
tittel: Bruke og snu formler
rekkefølge: 1
---
En formel er en regel skrevet med bokstaver. Du setter inn kjente verdier for å finne en ukjent, og du kan snu formelen for å løse den med hensyn på en annen størrelse.

## Regler
- **Regnerekkefølge**: $$\text{parenteser} \;\to\; \text{potenser} \;\to\; \text{ganging og deling} \;\to\; \text{pluss og minus}$$
- **Snu en formel** (gjør det samme på begge sider): $$A = l \cdot b \quad\Rightarrow\quad b = \frac{A}{l}$$
- **Lineær formel**: $$y = a \cdot x + b$$

## Nøkkelpunkter
- Skriv formelen, sett inn tallene og regn ut. Da ser sensor hva du har gjort.
- Pass på enhetene i formelen. Står det at $t$ er i minutter, er svaret i minutter.
- Når du skal vise at en formel kan skrives på en annen måte, start med den gitte formelen og forenkle steg for steg til du kommer fram.
- En formel $y = ax + b$ med $b \neq 0$ gir ikke proporsjonale størrelser. Grafen går ikke gjennom origo.

## Eksamensoppgaver
### eksamen-1: Regn om en utenlandsk karakter
- eksamen: 1P høst 2026
- dato: 2026-11-27
- del: 1
- oppgave: 11
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/1P/eks/LK20/MAT1019%20Matematikk%201P%20H26%20pdfx.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/1P_2026_h%C3%B8st_LK20_L%C3%98SNING

#### a)
Lina har gått på skole i et land der karakterskalaen går fra 0 til 20. Den høyeste karakteren er 20, og den laveste ståkarakteren er 10. Hun kan regne om gjennomsnittskarakteren sin til en norsk gjennomsnittskarakter $Y$ med formelen
$$Y = 2 + \frac{4 \cdot (A - C)}{B - C}$$
der $A$ er den utenlandske gjennomsnittskarakteren, $B$ er den høyeste karakteren og $C$ er den laveste ståkarakteren.

Lina har gjennomsnittskarakteren 14. Bestem den norske gjennomsnittskarakteren hennes.

##### Hint
Sett inn $A = 14$, $B = 20$ og $C = 10$.

##### Løsning
$$Y = 2 + \frac{4 \cdot (14 - 10)}{20 - 10} = 2 + \frac{16}{10} = 2 + 1{,}6 = 3{,}6$$

#### b)
Vis at elever fra dette landet kan bruke formelen $Y = 0{,}4 \cdot A - 2$.

##### Hint
Sett inn $B = 20$ og $C = 10$, men la $A$ stå. Gang ut og trekk sammen.

##### Løsning
$$Y = 2 + \frac{4 \cdot (A - 10)}{20 - 10} = 2 + \frac{4A - 40}{10} = 2 + 0{,}4A - 4 = 0{,}4A - 2$$

#### c)
Er den norske og den utenlandske gjennomsnittskarakteren proporsjonale størrelser? Begrunn svaret.

##### Hint
Hvordan ser grafen til en proporsjonal sammenheng ut?

##### Løsning
Nei. Formelen $Y = 0{,}4A - 2$ har konstantledd $-2$, så grafen går ikke gjennom origo. For eksempel gir $A = 10$ at $Y = 2$, mens $A = 20$ gir $Y = 6$. Når $A$ dobles, tredobles $Y$.

### eksamen-2: Tidsforskjell på en kjøretur
- eksamen: 1P høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 4
- poeng: 3
- pdf: https://www.matematikk.net/res/eksamen/1P/eks/LK20/1P_H24_LK20.pdf
- side: 20
- løsningsforslag: https://matematikk.net/side/1P_2024_h%C3%B8st_LK20_L%C3%98SNING

#### a)
Når en strekning på $s$ kilometer kjøres to ganger, er tidsforskjellen $t$ minutter gitt ved
$$t = \left(\frac{1}{v_1} - \frac{1}{v_2}\right) \cdot s \cdot 60$$
der $v_1$ og $v_2$ er gjennomsnittsfarten i km/h første og andre gang.

Sindre kjører 24 km til jobb. En dag kjører han med gjennomsnittsfart 48 km/h, en annen dag med 60 km/h. Hvor mye lengre tid bruker han den første dagen?

##### Hint
Sett inn $s = 24$, $v_1 = 48$ og $v_2 = 60$.

##### Løsning
$$t = \left(\frac{1}{48} - \frac{1}{60}\right) \cdot 24 \cdot 60 = \frac{1}{240} \cdot 1440 = 6$$
Han bruker 6 minutter lengre tid den første dagen.

#### b)
To andre dager var gjennomsnittsfarten den ene dagen dobbelt så høy som den andre dagen. Tidsforskjellen var 15 minutter. Hvor lang tid brukte Sindre på hver av turene?

##### Hint
Kall den laveste farten $v$. Da er den høyeste $2v$. Løs likningen $t = 15$ med CAS.

##### Løsning
$$\left(\frac{1}{v} - \frac{1}{2v}\right) \cdot 24 \cdot 60 = 15 \quad\Rightarrow\quad \frac{720}{v} = 15 \quad\Rightarrow\quad v = 48$$
Farten var 48 km/h og 96 km/h.
$$\frac{24}{48} \text{ h} = 30 \text{ min} \qquad \frac{24}{96} \text{ h} = 15 \text{ min}$$
Turene tok 30 minutter og 15 minutter.

## Øvingsoppgaver
### oving-1: Kroppsmasseindeks
- nivå: lett

#### a)
Kroppsmasseindeksen er gitt ved $\text{KMI} = \frac{m}{h^2}$, der $m$ er massen i kg og $h$ er høyden i meter. Regn ut KMI for en person som veier 72 kg og er 1,80 m høy.

##### Hint
Regn ut $h^2$ først.

##### Løsning
$$\text{KMI} = \frac{72}{1{,}80^2} = \frac{72}{3{,}24} \approx 22{,}2$$

### oving-2: Fra fahrenheit til celsius
- nivå: middels

#### a)
Formelen $F = 1{,}8 \cdot C + 32$ gjør om fra grader celsius $C$ til grader fahrenheit $F$. Snu formelen slik at du får $C$ alene, og finn ut hvor mange grader celsius 95 °F er.

##### Hint
Trekk fra 32 på begge sider, og del så på $1{,}8$.

##### Løsning
$$F - 32 = 1{,}8 \cdot C \quad\Rightarrow\quad C = \frac{F - 32}{1{,}8}$$
$$C = \frac{95 - 32}{1{,}8} = \frac{63}{1{,}8} = 35$$
95 °F er 35 °C.

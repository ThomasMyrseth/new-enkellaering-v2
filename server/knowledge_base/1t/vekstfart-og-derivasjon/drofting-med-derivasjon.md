---
tittel: Topp- og bunnpunkter med derivasjon
rekkefølge: 3
---
Fortegnet til $f'$ forteller om $f$ vokser eller avtar. Der $f'$ skifter fortegn, har grafen et topp- eller bunnpunkt.

## Regler
- **Voksende og avtagende**: $$f'(x) > 0 \Rightarrow f \text{ vokser}, \qquad f'(x) < 0 \Rightarrow f \text{ avtar}$$
- **Toppunkt i $x = a$**: $$f'(a) = 0 \text{ og } f' \text{ skifter fra } + \text{ til } -$$
- **Bunnpunkt i $x = a$**: $$f'(a) = 0 \text{ og } f' \text{ skifter fra } - \text{ til } +$$
- **Terrassepunkt**: $$f'(a) = 0 \text{ uten fortegnsskifte}$$

## Nøkkelpunkter
- Lag alltid fortegnslinje for $f'$. Det er ikke nok at $f'(a) = 0$: $f(x) = x^3$ har $f'(0) = 0$, men ikke noe ekstremalpunkt.
- Oppgi punkter med begge koordinatene: $(a, f(a))$.
- Opplysninger om et polynom kan oversettes til likninger: «går gjennom $(1, 2)$» gir $f(1) = 2$, «toppunkt i $x = -1$» gir $f'(-1) = 0$, «tangent med stigningstall 9 i $x = 2$» gir $f'(2) = 9$.
- Fire ukjente koeffisienter i et tredjegradspolynom krever fire likninger. Løs dem med CAS på del 2.

## Eksamensoppgaver
### eksamen-3: Topp- og bunnpunkt og en elevs «regel»
- eksamen: 1T vår 2023
- dato: 2023-05-26
- del: 2
- oppgave: 6
- pdf: https://matematikk.net/res/eksamen/1T/oppgave/LK20/1T_V23_LK20.pdf
- side: 21
- løsningsforslag: https://matematikk.net/side/1T_2023_v%C3%A5r_LK20_L%C3%98SNING

#### a)
Funksjonen $f$ er gitt ved $f(x) = x^3 + 3x^2 - 4$. Bestem koordinatene til eventuelle topp- og bunnpunkter på grafen til $f$.

##### Hint
Deriver, faktoriser $f'(x)$ og lag fortegnslinje.

##### Løsning
$$f'(x) = 3x^2 + 6x = 3x(x + 2)$$
$f'$ er positiv for $x < -2$, negativ for $-2 < x < 0$ og positiv for $x > 0$.
$$f(-2) = -8 + 12 - 4 = 0, \qquad f(0) = -4$$
Toppunkt $(-2, 0)$ og bunnpunkt $(0, -4)$.

#### b)
Lina påstår: «Når en tredjegradsfunksjon ikke har noe førstegradsledd, har grafen alltid et topp- eller bunnpunkt på $y$-aksen.» Undersøk påstanden.

##### Hint
Skriv $f(x) = ax^3 + bx^2 + d$ og deriver. Hva skjer når også $b = 0$?

##### Løsning
Med $f(x) = ax^3 + bx^2 + d$ er
$$f'(x) = 3ax^2 + 2bx = x(3ax + 2b)$$
Da er $f'(0) = 0$, så tangenten i $x = 0$ er vannrett. Når $b \neq 0$, skifter $f'$ fortegn i $x = 0$, og grafen har et ekstremalpunkt på $y$-aksen. Når $b = 0$, er $f'(x) = 3ax^2$, som ikke skifter fortegn. Da er $(0, d)$ et terrassepunkt, for eksempel for $f(x) = x^3$. Regelen gjelder altså bare når funksjonen har et andregradsledd.

### eksamen-4: Bestem et tredjegradspolynom
- eksamen: 1T høst 2024
- dato: 2024-11-20
- del: 2
- oppgave: 5
- poeng: 3
- pdf: https://www.matematikk.net/res/eksamen/1T/oppgave/LK20/1T_H24_LK20.pdf
- side: 17
- løsningsforslag: https://matematikk.net/side/1T_2024_h%C3%B8st_L%C3%98SNING

#### a)
Funksjonen $f(x) = ax^3 + bx^2 + cx + d$ oppfyller dette:
- Grafen går gjennom $(1, 2)$.
- Punktet $(-1, 6)$ er et toppunkt.
- Tangenten i $x = 2$ har stigningstall 9.

Bestem $a$, $b$, $c$ og $d$.

##### Hint
Sett opp fire likninger: $f(1) = 2$, $f(-1) = 6$, $f'(-1) = 0$ og $f'(2) = 9$. Løs dem med CAS.

##### Løsning
Med $f'(x) = 3ax^2 + 2bx + c$:
$$a + b + c + d = 2, \qquad -a + b - c + d = 6$$
$$3a - 2b + c = 0, \qquad 12a + 4b + c = 9$$
CAS gir $a = 1$, $b = 0$, $c = -3$ og $d = 4$, altså $f(x) = x^3 - 3x + 4$.

Kontroll: $f'(x) = 3x^2 - 3 = 3(x + 1)(x - 1)$ skifter fra positiv til negativ i $x = -1$, så $(-1, 6)$ er virkelig et toppunkt.

## Øvingsoppgaver
### oving-4: Drøft en tredjegradsfunksjon
- nivå: middels

#### a)
Finn topp- og bunnpunktene til $f(x) = x^3 - 6x^2 + 9x + 1$, og avgjør hvor $f$ vokser.

##### Hint
Faktoriser $f'(x)$ etter at du har satt 3 utenfor.

##### Løsning
$$f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)$$
$f'$ er positiv for $x < 1$ og $x > 3$, og negativ mellom.
$$f(1) = 5, \qquad f(3) = 27 - 54 + 27 + 1 = 1$$
Toppunkt $(1, 5)$ og bunnpunkt $(3, 1)$. $f$ vokser for $x < 1$ og for $x > 3$.

### oving-5: Bestem en konstant ut fra et bunnpunkt
- nivå: vanskelig

#### a)
Funksjonen $f(x) = x^3 - kx$ har et bunnpunkt for $x = 2$. Bestem $k$ og koordinatene til bunnpunktet.

##### Hint
Et bunnpunkt i $x = 2$ gir $f'(2) = 0$. Sjekk fortegnsskiftet etterpå.

##### Løsning
$$f'(x) = 3x^2 - k, \qquad f'(2) = 12 - k = 0 \quad\Rightarrow\quad k = 12$$
$f'(x) = 3(x - 2)(x + 2)$ skifter fra negativ til positiv i $x = 2$, så det er et bunnpunkt.
$$f(2) = 8 - 24 = -16$$
Bunnpunktet er $(2, -16)$.

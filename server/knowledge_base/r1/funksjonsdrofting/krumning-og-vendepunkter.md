---
tittel: Krumning og vendepunkter
rekkefølge: 2
---
Den andrederiverte forteller hvordan grafen krummer. Et vendepunkt er der krumningen skifter, og der vokser eller avtar funksjonen raskest.

## Regler
- **Krumning**: $$f''(x) > 0 \Rightarrow \text{hul side opp} \qquad f''(x) < 0 \Rightarrow \text{hul side ned}$$
- **Vendepunkt** ($f''$ skifter fortegn i $a$): $$f''(a) = 0$$
- **Vendetangent**: $$y = f'(a)(x - a) + f(a)$$

## Nøkkelpunkter
- I et vendepunkt har $f'$ et ekstremalpunkt. Det er der veksten er størst eller minst, for eksempel i en logistisk modell.
- $f''(a) = 0$ er ikke nok: $f(x) = x^4$ har $f''(0) = 0$, men intet vendepunkt. Sjekk fortegnsskiftet.
- Oppgi vendepunktet som et punkt $(a, f(a))$.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-2: Full drøfting av et tredjegradspolynom
- nivå: middels

#### a)
Finn topp-, bunn- og vendepunktet til $f(x) = x^3 - 6x^2 + 9x + 1$.

##### Hint
Faktoriser $f'(x) = 3x^2 - 12x + 9$, og løs $f''(x) = 0$.

##### Løsning
$$f'(x) = 3(x - 1)(x - 3) \qquad f''(x) = 6x - 12$$
$f'$ skifter fra $+$ til $-$ i $x = 1$ og fra $-$ til $+$ i $x = 3$. $f''$ skifter fortegn i $x = 2$.
$$f(1) = 5 \qquad f(3) = 1 \qquad f(2) = 3$$
Toppunkt $(1, 5)$, bunnpunkt $(3, 1)$ og vendepunkt $(2, 3)$.

### oving-3: Vendetangent
- nivå: vanskelig

#### a)
Finn vendepunktet og likningen for vendetangenten til $f(x) = x e^{-x}$.

##### Hint
$f'(x) = (1 - x)e^{-x}$. Deriver én gang til med produktregelen.

##### Løsning
$$f''(x) = -e^{-x} - (1 - x)e^{-x} = (x - 2)e^{-x}$$
$f''$ skifter fortegn i $x = 2$, så vendepunktet er $\left(2, 2e^{-2}\right)$.
$$f'(2) = -e^{-2}$$
$$y = -e^{-2}(x - 2) + 2e^{-2} = -e^{-2}x + 4e^{-2}$$

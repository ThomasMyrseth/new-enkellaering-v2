---
tittel: Andregradsfunksjoner
rekkefølge: 2
---
En andregradsfunksjon har en parabel som graf. Parabelen har enten et bunnpunkt eller et toppunkt, og den er symmetrisk om en loddrett linje gjennom dette punktet.

## Regler
- **Andregradsfunksjon** ($a \neq 0$): $$f(x) = ax^2 + bx + c$$
- **Bunnpunkt eller toppunkt**: $$a > 0 \Rightarrow \text{bunnpunkt}, \qquad a < 0 \Rightarrow \text{toppunkt}$$
- **Symmetrilinjen**: $$x = -\frac{b}{2a}$$
- **Skjæring med $y$-aksen**: $$f(0) = c$$

## Nøkkelpunkter
- I GeoGebra finner du nullpunktene med Nullpunkt(f) og toppunkt eller bunnpunkt med Ekstremalpunkt(f).
- Nullpunktene ligger like langt fra symmetrilinjen på hver sin side.
- Andregradsfunksjoner beskriver for eksempel høyden til en ball over tid, eller arealet av et rektangel som funksjon av en sidelengde.
- Lag en verditabell med $x$-verdier på begge sider av symmetrilinjen når du tegner for hånd.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-3: Undersøk en parabel
- nivå: middels

#### a)
Funksjonen $f$ er gitt ved $f(x) = x^2 - 6x + 5$. Finn symmetrilinjen, bunnpunktet, nullpunktene og skjæringspunktet med $y$-aksen.

##### Hint
Symmetrilinjen er $x = -\frac{b}{2a}$. For nullpunktene: finn to tall med produkt 5 og sum $-6$.

##### Løsning
Symmetrilinjen: $x = -\frac{-6}{2 \cdot 1} = 3$. Bunnpunktet er $(3, f(3)) = (3, -4)$.
Nullpunkter: $x^2 - 6x + 5 = (x - 1)(x - 5) = 0$ gir $x = 1$ og $x = 5$.
Skjæring med $y$-aksen: $f(0) = 5$, altså punktet $(0, 5)$.

### oving-4: Ballkast
- nivå: vanskelig

#### a)
Høyden til en ball er $h(t) = -5t^2 + 20t + 1{,}5$ meter, der $t$ er antall sekunder etter kastet. Når er ballen høyest, og hvor høyt er den da?

##### Hint
Toppunktet ligger på symmetrilinjen $t = -\frac{b}{2a}$.

##### Løsning
$$t = -\frac{20}{2 \cdot (-5)} = 2$$
$$h(2) = -5 \cdot 4 + 20 \cdot 2 + 1{,}5 = 21{,}5$$
Ballen er høyest etter 2 sekunder, 21,5 m over bakken.

#### b)
Når er ballen tilbake i samme høyde som den ble kastet fra?

##### Hint
Ballen ble kastet fra høyden $h(0) = 1{,}5$. Løs $h(t) = 1{,}5$.

##### Løsning
$$-5t^2 + 20t + 1{,}5 = 1{,}5 \quad\Rightarrow\quad -5t(t - 4) = 0$$
$t = 0$ er kastøyeblikket, så ballen er tilbake i samme høyde etter 4 sekunder. Det stemmer med symmetrien: 2 sekunder opp og 2 sekunder ned.

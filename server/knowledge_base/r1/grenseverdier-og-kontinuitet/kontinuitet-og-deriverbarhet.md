---
tittel: Kontinuitet og deriverbarhet
rekkefølge: 2
---
En funksjon er kontinuerlig i $a$ når grafen henger sammen der. Den er deriverbar i $a$ når grafen i tillegg er glatt, uten knekk. For funksjoner med delt forskrift sjekker vi skjøtepunktene.

## Regler
- **Kontinuerlig i** $a$: $$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = f(a)$$

  Tre ting må stemme: $f(a)$ er definert, venstre og høyre grenseverdi er like, og de er lik $f(a)$. Da henger grafen sammen i $a$. Du kan tegne den gjennom punktet uten å løfte blyanten. Et punkt der $f$ er definert, men ikke kontinuerlig, kalles et bruddpunkt.

  Eksempel:

  $$f(x) = \begin{cases} x + 2 & x < 1 \\ 4 - x & x \geq 1 \end{cases}$$

  Fra venstre går $f(x) \to 1 + 2 = 3$, og fra høyre går $f(x) \to 4 - 1 = 3$. Videre er $f(1) = 3$. Altså er $f$ kontinuerlig i $x = 1$.

  Vanlig feil: å bare sammenligne venstre og høyre grenseverdi og glemme $f(a)$. Er funksjonen definert på en egen måte akkurat i $a$, kan den likevel ha et brudd.
- **Deriverbar i** $a$ (delt forskrift der hver del er deriverbar, og $f$ er kontinuerlig i $a$): $$\lim_{x \to a^-} f'(x) = \lim_{x \to a^+} f'(x)$$

  Når grafen henger sammen i skjøtepunktet, gjenstår det å sjekke at den ikke har en knekk. Det gjør den ikke når stigningstallet fra venstre er det samme som fra høyre. Deriver hver del for seg, og sett inn $x = a$ i begge.

  Eksempel:

  $$f(x) = \begin{cases} x^2 & x < 1 \\ 2x - 1 & x \geq 1 \end{cases}$$

  Kontinuitet: $1^2 = 1$ og $f(1) = 2 - 1 = 1$. Deriverte: $2x \to 2$ fra venstre og $2$ fra høyre. Altså er $f$ deriverbar i $x = 1$, med $f'(1) = 2$.

  Vanlig feil: å sammenligne de deriverte uten å sjekke kontinuitet først. $x^2$ for $x < 1$ og $2x$ for $x \geq 1$ har begge stigningstall 2 i $x = 1$, men grafen hopper fra 1 til 2. Den er ikke deriverbar der.
- **Deriverbar gir kontinuerlig**: $$f \text{ deriverbar i } a \;\Rightarrow\; f \text{ kontinuerlig i } a$$

  Er $f$ deriverbar i $a$, går brøken $\frac{f(a + h) - f(a)}{h}$ mot tallet $f'(a)$. Da går telleren mot $f'(a) \cdot 0 = 0$:

  $$f(a + h) - f(a) = \frac{f(a + h) - f(a)}{h} \cdot h \to f'(a) \cdot 0 = 0$$

  Altså går $f(a + h)$ mot $f(a)$, og $f$ er kontinuerlig i $a$.

  Bruk regelen baklengs: er $f$ ikke kontinuerlig i $a$, er den heller ikke deriverbar der. Da trenger du ikke regne på de deriverte.

  Vanlig feil: å snu pilen. Kontinuerlig gir ikke deriverbar. $f(x) = |x|$ er kontinuerlig i 0, men ikke deriverbar der.

## Nøkkelpunkter
- Hver del av en delt forskrift er som regel kontinuerlig. Sjekk bare skjøtepunktene.

  Delene er vanligvis polynomer, eksponentialfunksjoner eller andre funksjoner som er kontinuerlige der de gjelder. Et brudd kan da bare oppstå der forskriften skifter. Det er skjøtepunktene.

  Slik gjør du det: finn skjøtepunktene. Regn ut grensen fra venstre med den venstre delen og grensen fra høyre med den høyre delen. Finn $f(a)$ med den delen som har likhetstegnet, $\leq$ eller $\geq$.

  Eksempel:

  $$f(x) = \begin{cases} e^x & x < 0 \\ x + 1 & 0 \leq x < 2 \\ 5 - x & x \geq 2 \end{cases}$$

  I $x = 0$: $e^0 = 1$ og $0 + 1 = 1$. I $x = 2$: $2 + 1 = 3$ og $5 - 2 = 3$. Altså er $f$ kontinuerlig for alle $x$.

  Vanlig feil: å bruke feil del når du regner ut $f(a)$. Se etter likhetstegnet.
- En knekk, som $|x|$ i $x = 0$, gir en funksjon som er kontinuerlig, men ikke deriverbar.

  $|x|$ er $-x$ for $x < 0$ og $x$ for $x \geq 0$. Begge delene går mot 0, så grafen henger sammen. Men stigningstallet er $-1$ til venstre og $1$ til høyre. Grafen har form som en V, og det finnes ingen felles tangent i spissen.

  Eksempel: $f(x) = |x^2 - 1|$ i $x = 1$. Til venstre, nær 1, er $f(x) = 1 - x^2$ med $f'(x) = -2x \to -2$. Til høyre er $f(x) = x^2 - 1$ med $f'(x) = 2x \to 2$. Funksjonen er kontinuerlig i $x = 1$, men har en knekk der.

  Vanlig feil: å stole på en numerisk derivert. Den symmetriske differansen for $|x|$ i 0 er $\frac{|h| - |-h|}{2h} = 0$, selv om den deriverte ikke finnes.
- Ukjente konstanter: kontinuitet i et skjøtepunkt gir én likning, og deriverbarhet gir én til.

  Med to ukjente trenger du to likninger. Kontinuitet krever at de to delene har samme verdi i skjøtepunktet. Deriverbarhet krever at de deriverte er like der.

  Slik gjør du det: sett inn skjøtepunktet i begge delene og sett dem like. Deriver begge delene, sett inn skjøtepunktet og sett dem like. Løs likningssettet.

  Eksempel:

  $$f(x) = \begin{cases} ax^2 + b & x < 2 \\ 4x - 1 & x \geq 2 \end{cases}$$

  Kontinuitet: $4a + b = 7$. Deriverbarhet: $2a \cdot 2 = 4$, så $a = 1$ og $b = 3$.

  Vanlig feil: å sette inn $x = 2$ før du deriverer. Da deriverer du et tall og får 0.
- Kontinuitet handler om punkter i definisjonsmengden. Et punkt som ikke er med i definisjonsmengden, kan ikke være et bruddpunkt.

  Et bruddpunkt er et punkt der $f$ er definert, men ikke kontinuerlig. Er $a$ ikke med i $D_f$, gir det ingen mening å spørre om $f$ er kontinuerlig i $a$. Funksjonen kan likevel være kontinuerlig i hele definisjonsmengden, selv om grafen består av flere deler.

  Eksempel: $f(x) = \frac{1}{x}$ med $D_f = \mathbb{R} \setminus \{0\}$ er kontinuerlig. Grafen har to greiner fordi 0 er tatt ut, ikke fordi den har et brudd. Definerer du derimot $g(0) = 0$ og $g(x) = \frac{1}{x}$ ellers, er 0 med i $D_g$. Da har $g$ et bruddpunkt i 0.

  Vanlig feil: å si at $\frac{1}{x}$ ikke er kontinuerlig fordi grafen ikke henger sammen.
- Diskontinuerlige funksjoner i praksis: porto etter vekt, trinnvis skatt og strømstøtte med terskelverdier.

  Mange regler i dagliglivet endrer seg brått ved en terskelverdi. Da modellerer vi dem med delt forskrift, og funksjonen kan hoppe i terskelen.

  Eksempel: Tenk deg at et brev på til og med 50 g koster 25 kr, og et brev på over 50 g og opptil 350 g koster 40 kr. Prisen $P(x)$ har venstre grenseverdi 25 og høyre grenseverdi 40 i $x = 50$. Altså er $x = 50$ et bruddpunkt, med $P(50) = 25$.

  Ved trinnvis skatt er det skattesatsen som hopper ved hver terskel. Selve skattebeløpet vokser uten hopp, men får en knekk. På samme måte kan en støtte som starter over en terskel, være kontinuerlig med knekk eller ha et hopp. Det avhenger av hvordan regelen er laget.

  Sjekk derfor alltid venstre og høyre grenseverdi i terskelverdien.

## Eksamensoppgaver
### eksamen-3: Kontinuerlig og deriverbar i skjøtepunktet?
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 12
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: kontinuerlig-i, deriverbar-i

#### a)
Funksjonen $f$ er gitt ved
$$f(x) = \begin{cases} x^2 + 3x + 1, & x < 0 \\ e^{3x}, & x \geq 0 \end{cases}$$
Avgjør om $f$ er kontinuerlig i $x = 0$.

##### Hint
Sammenlign grenseverdien fra venstre med $f(0)$.

##### Løsning
$$\lim_{x \to 0^-} \left(x^2 + 3x + 1\right) = 1 \qquad f(0) = e^0 = 1$$
Grenseverdiene fra begge sider er lik $f(0) = 1$, så $f$ er kontinuerlig i $x = 0$.

#### b)
Avgjør om $f$ er deriverbar i $x = 0$.

##### Hint
Deriver hver del for seg, og sammenlign verdiene i $x = 0$.

##### Løsning
$$\lim_{x \to 0^-} (2x + 3) = 3 \qquad \lim_{x \to 0^+} 3e^{3x} = 3$$
$f$ er kontinuerlig, og den deriverte er 3 fra begge sider. Altså er $f$ deriverbar i $x = 0$.

### eksamen-4: Finn den midterste delen av en delt forskrift
- eksamen: R1 vår 2025
- dato: 2025-05-19
- del: 2
- oppgave: 3
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V25_LK20.pdf
- side: 15
- løsningsforslag: https://matematikk.net/side/R1_2025_V%C3%A5r_L%C3%98SNING
- regel: kontinuerlig-i, deriverbar-i

#### a)
En funksjon $f$ er kontinuerlig og deriverbar for alle $x \in \mathbb{R}$:
$$f(x) = \begin{cases} 4x + 6, & x \leq -1 \\ p(x), & -1 < x < 1 \\ x^2 - 2x, & x \geq 1 \end{cases}$$
Den midterste delen $p(x)$ er et tredjegradspolynom. Bestem $p(x)$.

##### Hint
Skriv $p(x) = ax^3 + bx^2 + cx + d$. Kontinuitet og deriverbarhet i $x = -1$ og $x = 1$ gir fire likninger.

##### Løsning
Kravene er
$$p(-1) = 4(-1) + 6 = 2 \qquad p'(-1) = 4 \qquad p(1) = 1 - 2 = -1 \qquad p'(1) = 2 \cdot 1 - 2 = 0$$
Med $p(x) = ax^3 + bx^2 + cx + d$ gir CAS
$$a = \frac{7}{4} \qquad b = -1 \qquad c = -\frac{13}{4} \qquad d = \frac{3}{2}$$
$$p(x) = \frac{7}{4}x^3 - x^2 - \frac{13}{4}x + \frac{3}{2}$$

##### Svar
uttrykk: (7/4)x^3 - x^2 - (13/4)x + 3/2

## Øvingsoppgaver
### oving-4: Absoluttverdi i et punkt
- nivå: lett
- regel: kontinuerlig-i, deriverbar-i, deriverbar-gir-kontinuerlig

#### a)
Er $f(x) = |x - 2|$ kontinuerlig i $x = 2$? Er den deriverbar der?

##### Hint
Skriv $f$ med delt forskrift: $2 - x$ for $x < 2$ og $x - 2$ for $x \geq 2$.

##### Løsning
Begge delene går mot $0 = f(2)$, så $f$ er kontinuerlig i $x = 2$. Den deriverte er $-1$ fra venstre og $1$ fra høyre. Grafen har en knekk, så $f$ er ikke deriverbar i $x = 2$.

### oving-5: Bestem konstantene
- nivå: middels
- regel: kontinuerlig-i, deriverbar-i

#### a)
Bestem $a$ og $b$ slik at $f$ blir deriverbar for alle $x$:
$$f(x) = \begin{cases} ax + b, & x < 1 \\ x^2 + 1, & x \geq 1 \end{cases}$$

##### Hint
Kontinuitet i $x = 1$ gir én likning, og like deriverte gir en til.

##### Løsning
$$\text{Kontinuitet: } a + b = 1^2 + 1 = 2 \qquad \text{Deriverbarhet: } a = 2 \cdot 1 = 2$$
$$a = 2, \quad b = 0$$

##### Svar
[a] tall: 2
[b] tall: 0

## Flervalg
### flervalg-1
- regel: kontinuerlig-i

For hvilken verdi av $k$ er $f$ kontinuerlig i $x = 2$?
$$f(x) = \begin{cases} kx + 1, & x < 2 \\ x^2 - 1, & x \geq 2 \end{cases}$$

- [x] $k = 1$
  Riktig. Venstre grenseverdi er $2k + 1$, og $f(2) = 4 - 1 = 3$. $2k + 1 = 3$ gir $k = 1$.
- [ ] $k = 4$
  Du har satt de deriverte like, $k = 2 \cdot 2$. Det er kravet for deriverbarhet. Kontinuitet krever at funksjonsverdiene møtes.
- [ ] $k = \frac{3}{2}$
  Du har glemt $+1$ i venstre del. Venstre grenseverdi er $2k + 1$, ikke $2k$.
- [ ] $f$ er kontinuerlig for alle $k$.
  Hver del er kontinuerlig, men i skjøtepunktet må delene møtes. Det skjer bare når $2k + 1 = 3$.

### flervalg-2
- regel: kontinuerlig-i

Funksjonen er $f(x) = \frac{x^2 - 1}{x - 1}$ for $x \neq 1$ og $f(1) = 3$. Er $f$ kontinuerlig i $x = 1$?

- [x] Nei, fordi $\lim\limits_{x \to 1} f(x) = 2 \neq f(1)$.
  Riktig. $\frac{(x - 1)(x + 1)}{x - 1} = x + 1 \to 2$ fra begge sider, men $f(1) = 3$. Grenseverdien må være lik funksjonsverdien.
- [ ] Ja, fordi venstre og høyre grenseverdi er like.
  Du har glemt å sammenligne med $f(1)$. Begge sider går mot 2, men $f(1) = 3$.
- [ ] Nei, fordi nevneren er 0 i $x = 1$.
  Brøken brukes bare for $x \neq 1$. I $x = 1$ er $f$ definert som 3, så $f(1)$ finnes.
- [ ] Ja, fordi $f(1)$ er definert.
  At $f(1)$ finnes, er ikke nok. Grenseverdien må også være lik $f(1)$, og her er den 2.

### flervalg-3
- regel: deriverbar-i

Er $f$ deriverbar i $x = 1$?
$$f(x) = \begin{cases} x^2, & x < 1 \\ 2x, & x \geq 1 \end{cases}$$

- [x] Nei, fordi $f$ ikke er kontinuerlig i $x = 1$.
  Riktig. Venstre grenseverdi er $1$, mens $f(1) = 2$. Grafen hopper, så $f$ kan ikke være deriverbar der.
- [ ] Ja, fordi den deriverte er 2 fra begge sider.
  Du har sammenlignet de deriverte uten å sjekke kontinuitet først. Delene møtes ikke: $1 \neq 2$.
- [ ] Nei, fordi den deriverte fra venstre er 1.
  $(x^2)' = 2x$, som er 2 i $x = 1$. De deriverte er like. Det er kontinuiteten som mangler.
- [ ] Ja, fordi hver del er deriverbar.
  Hver del er deriverbar, men i skjøtepunktet må $f$ også være kontinuerlig. Her hopper grafen fra 1 til 2.

### flervalg-4
- regel: deriverbar-i

Bestem $a$ og $b$ slik at $f$ blir deriverbar for alle $x$:
$$f(x) = \begin{cases} ax + b, & x < 2 \\ x^2, & x \geq 2 \end{cases}$$

- [x] $a = 4$ og $b = -4$
  Riktig. Like deriverte: $a = 2 \cdot 2 = 4$. Kontinuitet: $2a + b = 4$, så $b = 4 - 8 = -4$.
- [ ] $a = 0$ og $b = 4$
  Du har satt inn $x = 2$ før du deriverte, og derivert tallet 4. Deriver først: $(x^2)' = 2x$, så $a = 4$.
- [ ] $a = 4$ og $b = 12$
  Fortegnsfeil i kontinuitetslikningen. $8 + b = 4$ gir $b = -4$.
- [ ] $a = 2$ og $b = 0$
  Du har derivert $x^2$ til $x$. Den deriverte er $2x$, som er 4 i $x = 2$.

### flervalg-5
- regel: deriverbar-gir-kontinuerlig

Hvilket utsagn er riktig for alle funksjoner $f$ og alle $a$?

- [x] Er $f$ deriverbar i $a$, er $f$ kontinuerlig i $a$.
  Riktig. En funksjon med et brudd i $a$ har ingen tangent der. Deriverbar gir derfor kontinuerlig.
- [ ] Er $f$ kontinuerlig i $a$, er $f$ deriverbar i $a$.
  Du har snudd pilen. $|x|$ er kontinuerlig i 0, men har en knekk der og er ikke deriverbar.
- [ ] Er $f$ ikke deriverbar i $a$, er $f$ ikke kontinuerlig i $a$.
  Det er det samme som å snu pilen. $|x|$ er ikke deriverbar i 0, men den er kontinuerlig der.
- [ ] Er $f$ kontinuerlig i $a$, har grafen ingen knekk i $a$.
  En knekk er nettopp et punkt der $f$ er kontinuerlig, men ikke deriverbar. $|x|$ har en knekk i 0.

### flervalg-6
- regel: deriverbar-i, deriverbar-gir-kontinuerlig

Hva gjelder for $f(x) = |x + 3|$ i $x = -3$?

- [x] $f$ er kontinuerlig, men ikke deriverbar.
  Riktig. Begge sider går mot $0 = f(-3)$. Den deriverte er $-1$ fra venstre og $1$ fra høyre, så grafen har en knekk.
- [ ] $f$ er både kontinuerlig og deriverbar.
  De deriverte fra hver side er $-1$ og $1$, og de er ikke like. Den symmetriske differansen gir 0, men den skjuler knekken.
- [ ] $f$ er verken kontinuerlig eller deriverbar.
  Grafen henger sammen i $x = -3$. Begge sider går mot $0 = f(-3)$, så $f$ er kontinuerlig.
- [ ] $f$ er deriverbar, men ikke kontinuerlig.
  Det er umulig. En funksjon som er deriverbar i et punkt, er alltid kontinuerlig der.

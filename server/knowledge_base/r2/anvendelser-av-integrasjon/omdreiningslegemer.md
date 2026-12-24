---
tittel: Omdreiningslegemer
rekkefølge: 1
---
Når grafen til $f$ dreies $360^{\circ}$ om $x$-aksen, blir hvert tverrsnitt en sirkel med radius $f(x)$. Volumet er summen av tynne sylinderskiver, altså et integral.

## Regler
- **Volum av omdreiningslegeme** (dreiing om $x$-aksen): $$V = \pi\int_a^b \big(f(x)\big)^2\,dx$$

  Når grafen til $f$ dreies om $x$-aksen, blir tverrsnittet i hver $x$ en sirkel med radius $f(x)$. Arealet av sirkelen er $\pi\big(f(x)\big)^2$. Del legemet i tynne skiver med tykkelse $\Delta x$. Hver skive er nesten en sylinder, med volum $\pi\big(f(x)\big)^2 \cdot \Delta x$. Summen av skivene fra $a$ til $b$ går mot integralet når $\Delta x \to 0$.

  Bruk formelen når en graf dreies $360^{\circ}$ om $x$-aksen mellom $x = a$ og $x = b$.

  Eksempel: $f(x) = \sqrt{x}$ for $x \in [0, 4]$ gir

  $$V = \pi\int_0^4 x\,dx = \pi\Big[\frac{x^2}{2}\Big]_0^4 = 8\pi$$

  Vanlig feil: å integrere $f(x)$ først og kvadrere etterpå. Det er $\big(f(x)\big)^2$ som skal integreres, ikke $\left(\int_a^b f(x)\,dx\right)^2$.
- **Kontroll med kjente legemer**: $$V_{\text{kjegle}} = \frac{1}{3}\pi r^2 h \qquad V_{\text{kule}} = \frac{4}{3}\pi r^3$$

  Mange omdreiningslegemer er kjente figurer. Dreier du en rett linje $f(x) = kx$ fra $x = 0$ til $x = h$, får du en kjegle med høyde $h$ og radius $r = kh$. Dreier du halvsirkelen $f(x) = \sqrt{r^2 - x^2}$ for $x \in [-r, r]$, får du en kule med radius $r$. Integralformelen gir nøyaktig disse formlene. For kjeglen er

  $$\pi\int_0^h k^2x^2\,dx = \pi k^2 \cdot \frac{h^3}{3} = \frac{1}{3}\pi (kh)^2 h = \frac{1}{3}\pi r^2 h$$

  Eksempel: $f(x) = 3x$ for $x \in [0, 2]$ gir $V = \pi\int_0^2 9x^2\,dx = \pi\Big[3x^3\Big]_0^2 = 24\pi$. Dette er en kjegle med $h = 2$ og $r = f(2) = 6$. Kjegleformelen gir $\frac{1}{3}\pi \cdot 36 \cdot 2 = 24\pi$. Svarene stemmer.

  Vanlig feil: å bruke diameteren i stedet for radien. Radien er $f(x)$ i endepunktet, ikke $2f(x)$.
- **Hjelpeintegral over en hel periode** ($p = \frac{2\pi}{c}$): $$\int_0^{p} \sin^2(cx + \varphi)\,dx = \frac{p}{2}$$

  Over en hel periode er gjennomsnittet av $\sin^2$ lik $\frac{1}{2}$. Integralet blir derfor halve lengden av intervallet. Det følger av identiteten $\sin^2 u = \frac{1}{2} - \frac{1}{2}\cos 2u$. Integralet av cosinusleddet over en hel periode er $0$, så bare $\frac{1}{2} \cdot p$ er igjen.

  Bruk regelen når $f(x) = A\sin(cx + \varphi) + d$ dreies over en hel periode, som i vaseoppgaver. Da er $\big(f(x)\big)^2 = A^2\sin^2(cx + \varphi) + 2Ad\sin(cx + \varphi) + d^2$. Det midterste leddet gir $0$ over en hel periode, så

  $$V = \pi\left(A^2 \cdot \frac{p}{2} + d^2 \cdot p\right)$$

  Eksempel: $f(x) = \sin x + 2$ for $x \in [0, 2\pi]$. Her er $A = 1$, $d = 2$ og $p = 2\pi$. Da er $V = \pi\left(\pi + 4 \cdot 2\pi\right) = 9\pi^2$.

  Vanlig feil: å bruke regelen når intervallet ikke er en hel periode. Da faller kryssleddet $2Ad\sin(cx + \varphi)$ ikke bort, og du må regne ut integralet, for eksempel med CAS.

## Nøkkelpunkter
- Kvadrer $f(x)$ før du integrerer. En kvadratrot i $f$ forsvinner da, som i $\left(\sqrt{3x + 1}\right)^2 = 3x + 1$.

  Integranden i volumformelen er $\big(f(x)\big)^2$, ikke $f(x)$. Skriv derfor ut kvadratet som første steg. Ofte blir integralet mye enklere: en rotfunksjon blir et polynom.

  Slik gjør du det: skriv $\big(f(x)\big)^2$, forenkle, sett inn i formelen og integrer.

  Eksempel: $f(x) = \sqrt{2x + 1}$ for $x \in [0, 4]$ gir $\big(f(x)\big)^2 = 2x + 1$, og

  $$V = \pi\int_0^4 (2x + 1)\,dx = \pi\Big[x^2 + x\Big]_0^4 = 20\pi$$

  Vanlig feil: å kvadrere en sum ledd for ledd. For $f(x) = x + 1$ er $\big(f(x)\big)^2 = x^2 + 2x + 1$, ikke $x^2 + 1$. På $[0, 1]$ gir det $V = \pi\left(\frac{1}{3} + 1 + 1\right) = \frac{7\pi}{3}$.
- Glem ikke faktoren $\pi$.

  Hvert tverrsnitt er en sirkel, og arealet av en sirkel er $\pi r^2$. Faktoren $\pi$ kommer derfra. Uten $\pi$ har du regnet ut $\int_a^b \big(f(x)\big)^2\,dx$, som ikke er et volum.

  Skriv $\pi$ foran integraltegnet med en gang du setter opp formelen. Bruker du CAS i Del 2, må $\pi$ også være med i kommandoen.

  Eksempel: $f(x) = x$ for $x \in [0, 3]$. Integralet $\int_0^3 x^2\,dx = 9$, så $V = 9\pi \approx 28{,}3$. Svaret $9$ er altså omtrent en tredel av det riktige volumet. I Del 1 lar du svaret stå eksakt som $9\pi$.
- Kontroller svaret med en enkel figur du kjenner volumet av, for eksempel en kjegle.

  En rask kontroll avslører regnefeil, som en glemt $\pi$ eller feil kvadrering. Finn en sylinder eller kjegle som ligger utenfor eller innenfor legemet ditt. Volumet ditt må da ligge mellom volumene av de to.

  Eksempel: $f(x) = \sqrt{x}$ for $x \in [0, 4]$ gir $V = 8\pi$. Grafen ligger under linjen $y = 2$, så legemet ligger inni en sylinder med $r = 2$ og $h = 4$. Den har volum $\pi \cdot 4 \cdot 4 = 16\pi$. Grafen ligger over linjen $y = \frac{1}{2}x$, så en kjegle med $r = 2$ og $h = 4$ ligger inni legemet. Den har volum $\frac{1}{3}\pi \cdot 4 \cdot 4 = \frac{16\pi}{3}$. Siden $\frac{16\pi}{3} < 8\pi < 16\pi$, er svaret rimelig.

  Er grafen en rett linje gjennom origo, er legemet en kjegle, og svaret skal stemme nøyaktig med kjegleformelen.
- Liter og kubikkcentimeter: $1 \text{ L} = 1000 \text{ cm}^3$.

  Én liter er én kubikkdesimeter. En kube med side $1 \text{ dm} = 10 \text{ cm}$ har volum $10^3 \text{ cm}^3 = 1000 \text{ cm}^3$. Måler du $x$ og $f(x)$ i cm, kommer volumet ut i $\text{cm}^3$. Del på $1000$ for å få liter.

  Eksempel: et legeme har volum $400\pi \text{ cm}^3 \approx 1257 \text{ cm}^3$. Det er omtrent $1{,}26 \text{ L}$. Skal en vase romme $2 \text{ L}$, setter du volumet lik $2000 \text{ cm}^3$.

  Vanlig feil: å dele på $100$ i stedet for $1000$. Lengder går med faktor $10$ fra dm til cm, men volum går med $10^3$. Måler du i dm, kommer volumet direkte ut i liter.

## Eksamensoppgaver
### eksamen-1: Volum når en rotgraf dreies
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 1
- oppgave: 5
- poeng: 2
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 16
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING
- regel: volum-av-omdreiningslegeme

#### a)
Grafen til $f(x) = \sqrt{3x + 1}$ fra $x = 0$ til $x = 5$ dreies $360^{\circ}$ om $x$-aksen. Regn ut volumet av omdreiningslegemet.

##### Hint
$\big(f(x)\big)^2 = 3x + 1$.

##### Løsning
$$V = \pi\int_0^5 (3x + 1)\,dx = \pi\Big[\frac{3}{2}x^2 + x\Big]_0^5 = \pi\left(\frac{75}{2} + 5\right) = \frac{85\pi}{2}$$

##### Svar
uttrykk: 85pi/2

### eksamen-2: Lag en vase med en sinusfunksjon
- eksamen: R2 vår 2026
- dato: 2026-05-13
- del: 2
- oppgave: 4
- poeng: 3
- pdf: https://matematikk.net/res/eksamen/R2/LK20/R2_V26_LK20.pdf
- side: 23
- løsningsforslag: https://matematikk.net/side/R2_2026_v%C3%A5r_L%C3%98SNING
- regel: volum-av-omdreiningslegeme, hjelpeintegral-over-en-hel-periode

#### a)
Du skal lage en vase som er 25 cm høy og rommer omtrent 2 L. Vasen skal være smal nederst og øverst og bredest på midten. Lag en funksjon $f(x) = A\sin(cx + \varphi) + d$, $x \in [0, 25]$, som gir denne formen når grafen dreies om $x$-aksen. Begrunn valget av $A$, $c$, $\varphi$ og $d$.

##### Hint
Én hel periode over høyden gir smal-bred-smal. Velg $A$, og bestem så $d$ fra volumet med CAS.

##### Løsning
Ett mulig svar:
- Én periode på 25 cm: $c = \frac{2\pi}{25}$.
- Smalest i bunnen: $\varphi = -\frac{\pi}{2}$, så $\sin\left(-\frac{\pi}{2}\right) = -1$ for $x = 0$.
- Velg $A = 2$, så radien varierer med 4 cm mellom smalest og bredest.

Volumet skal være $2000 \text{ cm}^3$. Over en hel periode faller kryssleddet bort, og
$$V = \pi\int_0^{25} \left(2\sin\left(\frac{2\pi}{25}x - \frac{\pi}{2}\right) + d\right)^2 dx = \pi\left(25d^2 + 50\right)$$
$$\pi\left(25d^2 + 50\right) = 2000 \quad\Rightarrow\quad d \approx 4{,}84$$
$$f(x) = 2\sin\left(\frac{2\pi}{25}x - \frac{\pi}{2}\right) + 4{,}84$$
Radien går fra $2{,}84$ cm nederst og øverst til $6{,}84$ cm på midten, og CAS gir $V \approx 1997 \text{ cm}^3 \approx 2 \text{ L}$.

## Øvingsoppgaver
### oving-1: Kjegle som omdreiningslegeme
- nivå: lett
- regel: volum-av-omdreiningslegeme, kontroll-med-kjente-legemer

#### a)
Grafen til $f(x) = \frac{1}{2}x$ fra $x = 0$ til $x = 4$ dreies om $x$-aksen. Finn volumet, og kontroller med formelen for volumet av en kjegle.

##### Hint
$\big(f(x)\big)^2 = \frac{1}{4}x^2$. Kjeglen har høyde 4 og radius $f(4) = 2$.

##### Løsning
$$V = \pi\int_0^4 \frac{1}{4}x^2\,dx = \pi\Big[\frac{x^3}{12}\Big]_0^4 = \frac{64\pi}{12} = \frac{16\pi}{3}$$
Kjegleformelen gir $\frac{1}{3}\pi \cdot 2^2 \cdot 4 = \frac{16\pi}{3}$. Svarene stemmer.

##### Svar
uttrykk: 16pi/3

### oving-2: Volumet av en kule
- nivå: vanskelig
- regel: volum-av-omdreiningslegeme, kontroll-med-kjente-legemer

#### a)
Vis at volumet av en kule med radius $r$ er $\frac{4}{3}\pi r^3$ ved å dreie grafen til $f(x) = \sqrt{r^2 - x^2}$, $x \in [-r, r]$, om $x$-aksen.

##### Hint
Grafen er en halvsirkel. $\big(f(x)\big)^2 = r^2 - x^2$.

##### Løsning
$$V = \pi\int_{-r}^{r} \left(r^2 - x^2\right)dx = \pi\Big[r^2 x - \frac{x^3}{3}\Big]_{-r}^{r} = \pi\left(\frac{2r^3}{3} + \frac{2r^3}{3}\right) = \frac{4}{3}\pi r^3$$

## Flervalg
### flervalg-1
- regel: volum-av-omdreiningslegeme

Grafen til $f(x) = \sqrt{x}$ for $x \in [0, 2]$ dreies om $x$-aksen. Hva er volumet?

- [x] $2\pi$
  Riktig. $V = \pi\int_0^2 x\,dx = \pi\Big[\frac{x^2}{2}\Big]_0^2 = 2\pi$.
- [ ] $\frac{32\pi}{9}$
  Du har integrert $f(x)$ først og kvadrert etterpå. Det er $\big(f(x)\big)^2 = x$ som skal integreres.
- [ ] $\frac{4\sqrt{2}\,\pi}{3}$
  Du har glemt å kvadrere $f(x)$. Tverrsnittet er en sirkel med areal $\pi\big(f(x)\big)^2$.
- [ ] $2$
  Du har glemt faktoren $\pi$.

### flervalg-2
- regel: volum-av-omdreiningslegeme

Grafen til $f(x) = x + 1$ for $x \in [0, 1]$ dreies om $x$-aksen. Hva er volumet?

- [x] $\frac{7\pi}{3}$
  Riktig. $\big(f(x)\big)^2 = x^2 + 2x + 1$, så $V = \pi\left(\frac{1}{3} + 1 + 1\right) = \frac{7\pi}{3}$.
- [ ] $\frac{4\pi}{3}$
  Du har kvadrert ledd for ledd og fått $x^2 + 1$. Kvadratsetningen gir også leddet $2x$.
- [ ] $\frac{9\pi}{4}$
  Du har integrert $f(x)$ først og kvadrert etterpå: $\pi\left(\frac{3}{2}\right)^2$. Integrer $\big(f(x)\big)^2$.
- [ ] $\frac{7}{3}$
  Du har glemt faktoren $\pi$.

### flervalg-3
- regel: kontroll-med-kjente-legemer

Grafen til $f(x) = 2x$ for $x \in [0, 3]$ dreies om $x$-aksen. Legemet er en kjegle. Hva er volumet?

- [x] $36\pi$
  Riktig. Høyden er $h = 3$ og radien $r = f(3) = 6$, så $V = \frac{1}{3}\pi \cdot 36 \cdot 3 = 36\pi$. Integralet $\pi\int_0^3 4x^2\,dx$ gir det samme.
- [ ] $108\pi$
  Du har glemt $\frac{1}{3}$. $\pi r^2 h$ er volumet av en sylinder.
- [ ] $144\pi$
  Du har brukt diameteren $12$ som radius. Radien er $f(3) = 6$.
- [ ] $4\pi$
  Du har brukt stigningstallet $2$ som radius. Radien er funksjonsverdien i endepunktet, $f(3) = 6$.

### flervalg-4
- regel: kontroll-med-kjente-legemer

Grafen til $f(x) = \sqrt{9 - x^2}$ for $x \in [-3, 3]$ dreies om $x$-aksen. Hva er volumet?

- [x] $36\pi$
  Riktig. Legemet er en kule med radius $3$, så $V = \frac{4}{3}\pi \cdot 3^3 = 36\pi$.
- [ ] $972\pi$
  Du har brukt $r = 9$. Tallet under roten er $r^2 = 9$, så $r = 3$.
- [ ] $18\pi$
  Det er bare halve kulen, fra $0$ til $3$. Intervallet går fra $-3$ til $3$.
- [ ] $12\pi$
  Du har brukt $r^2$ i stedet for $r^3$ i kuleformelen: $\frac{4}{3}\pi \cdot 9$.

### flervalg-5
- regel: hjelpeintegral-over-en-hel-periode

Regn ut $\int_0^{\pi} \sin^2(2x)\,dx$.

- [x] $\frac{\pi}{2}$
  Riktig. Perioden er $p = \frac{2\pi}{2} = \pi$, så integralet over en hel periode er $\frac{p}{2} = \frac{\pi}{2}$.
- [ ] $\pi$
  Du har glemt å dele på 2. Gjennomsnittet av $\sin^2$ over en periode er $\frac{1}{2}$, ikke $1$.
- [ ] $0$
  Det gjelder $\int \sin(2x)\,dx$ over en hel periode. $\sin^2(2x) \geq 0$, så integralet er positivt.
- [ ] $\frac{1}{2}$
  Det er gjennomsnittsverdien. Gang med lengden av intervallet, $p = \pi$.

### flervalg-6
- regel: hjelpeintegral-over-en-hel-periode, volum-av-omdreiningslegeme

Grafen til $f(x) = \sin x + 3$ for $x \in [0, 2\pi]$ dreies om $x$-aksen. Hva er volumet?

- [x] $19\pi^2$
  Riktig. $A = 1$, $d = 3$ og $p = 2\pi$. Kryssleddet faller bort, så $V = \pi\left(1 \cdot \pi + 9 \cdot 2\pi\right) = 19\pi^2$.
- [ ] $20\pi^2$
  Du har brukt $\int_0^{2\pi} \sin^2 x\,dx = 2\pi$. Over en hel periode er integralet $\frac{p}{2} = \pi$.
- [ ] $\pi^2 + 9\pi$
  Du har glemt å gange $d^2$ med lengden $p = 2\pi$. $\int_0^{2\pi} 9\,dx = 18\pi$.
- [ ] $19\pi$
  Du har glemt faktoren $\pi$ foran integralet.

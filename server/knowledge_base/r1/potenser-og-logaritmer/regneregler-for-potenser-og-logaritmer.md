---
tittel: Regneregler for potenser og logaritmer
rekkefølge: 1
---
En logaritme svarer på spørsmålet «hvilken eksponent må grunntallet ha for å gi dette tallet?». $\lg x$ har grunntall 10, og $\ln x$ har grunntall $e$.

## Regler
- **Potensregler** ($a > 0$): $$a^m \cdot a^n = a^{m+n} \qquad \frac{a^m}{a^n} = a^{m-n} \qquad \left(a^m\right)^n = a^{m \cdot n}$$

  For hele tall er $a^m$ et produkt av $m$ like faktorer. Ganger du $m$ faktorer med $n$ faktorer, får du $m + n$ faktorer. Deler du, forkortes $n$ av faktorene bort. Og $\left(a^m\right)^n$ er $n$ grupper med $m$ faktorer i hver. Divisjonsregelen gir også $a^0 = 1$ og $a^{-n} = \frac{1}{a^n}$. Reglene gjelder for alle reelle eksponenter.

  Eksempel:

  $$2^3 \cdot 2^4 = 2^7 = 128 \qquad \frac{5^6}{5^4} = 5^2 = 25 \qquad \left(a^2\right)^3 \cdot a^{-4} = a^{6 - 4} = a^2$$

  Vanlig feil: å gange eksponentene når du ganger potenser, eller å legge dem sammen i $\left(a^m\right)^n$. Reglene gjelder bare for samme grunntall: $2^3 \cdot 3^2$ kan ikke slås sammen.
- **Rot som potens** ($a > 0$): $$\sqrt[n]{a^m} = a^{\frac{m}{n}}$$

  $a^{\frac{1}{n}}$ er den $n$-te roten av $a$, fordi $\left(a^{\frac{1}{n}}\right)^n = a^1 = a$. Da er $a^{\frac{m}{n}} = \left(a^{\frac{1}{n}}\right)^m$. Rotindeksen $n$ havner i nevneren og eksponenten $m$ i telleren. Skriv røtter som potenser når du skal forenkle eller derivere.

  Eksempel:

  $$\sqrt[3]{2^6} = 2^{\frac{6}{3}} = 2^2 = 4 \qquad 8^{\frac{2}{3}} = \left(\sqrt[3]{8}\right)^2 = 2^2 = 4 \qquad \sqrt{a} \cdot \sqrt[3]{a} = a^{\frac{1}{2} + \frac{1}{3}} = a^{\frac{5}{6}}$$

  Vanlig feil: å snu brøken. $\sqrt[3]{a^2}$ er $a^{\frac{2}{3}}$, ikke $a^{\frac{3}{2}}$.
- **Definisjonen av logaritmen** ($b > 0$): $$10^{\lg b} = b \qquad e^{\ln b} = b \qquad \lg 10^x = x \qquad \ln e^x = x$$

  $\lg b$ er eksponenten du må opphøye 10 i for å få $b$. Setter du den eksponenten på 10, får du derfor $b$ tilbake. Omvendt: eksponenten som gir $10^x$, er $x$. Det samme gjelder $\ln$ med grunntall $e$. Potens og logaritme opphever hverandre.

  Eksempel: $\lg 1000 = 3$, fordi $10^3 = 1000$. $\lg 0{,}01 = -2$, fordi $10^{-2} = 0{,}01$. Videre er $\ln\sqrt{e} = \ln e^{\frac{1}{2}} = \frac{1}{2}$ og $e^{\ln 7} = 7$.

  Vanlig feil: å svare $\lg 1000 = 100$. Logaritmen er eksponenten, ikke et av tallene.
- **Logaritmereglene** ($a, b > 0$): $$\ln(a \cdot b) = \ln a + \ln b \qquad \ln\frac{a}{b} = \ln a - \ln b \qquad \ln a^p = p\ln a$$

  Logaritmer er eksponenter, så reglene følger av potensreglene. Skriv $a = e^{\ln a}$ og $b = e^{\ln b}$. Da er $a \cdot b = e^{\ln a + \ln b}$, og eksponenten er $\ln(a \cdot b)$. Et produkt blir en sum, en brøk blir en differanse, og en eksponent flyttes ned som faktor.

  Bruk reglene til å forenkle uttrykk og til å få ned eksponenter når du løser likninger.

  Eksempel:

  $$\ln 8 = \ln 2^3 = 3\ln 2 \qquad \lg 20 + \lg 5 = \lg 100 = 2 \qquad \ln 12 - \ln 3 = \ln 4 = 2\ln 2$$

  Vanlig feil: å skrive $\ln(a \cdot b) = \ln a \cdot \ln b$. Produktet inni blir en sum utenfor.
- **Andre grunntall** ($a > 0$, $a \neq 1$, $b > 0$): $$\log_a b = \frac{\ln b}{\ln a}$$

  $\log_a b$ er eksponenten $x$ som gir $a^x = b$. Tar du $\ln$ på begge sider, får du $x\ln a = \ln b$, og dermed $x = \frac{\ln b}{\ln a}$. Bruk formelen når du skal regne ut en logaritme med et annet grunntall enn 10 og $e$.

  Eksempel: $\log_2 32 = 5$, fordi $2^5 = 32$. Formelen gir det samme:

  $$\frac{\ln 32}{\ln 2} = \frac{5\ln 2}{\ln 2} = 5$$

  Med kalkulator er $\log_3 10 = \frac{\ln 10}{\ln 3} \approx 2{,}096$.

  Vanlig feil: å snu brøken til $\frac{\ln a}{\ln b}$. Tallet du tar logaritmen av, står i telleren. Pass også på at $\frac{\ln b}{\ln a}$ ikke er det samme som $\ln\frac{b}{a}$.

## Nøkkelpunkter
- De samme reglene gjelder for $\lg$, $\ln$ og $\log_a$.

  Alle logaritmer er eksponenter, bare med ulikt grunntall. Potensreglene gjelder for alle grunntall. Derfor gjelder produktregelen, brøkregelen og eksponentregelen for logaritmer med hvilket som helst grunntall.

  Eksempel:

  $$\lg 4 + \lg 25 = \lg 100 = 2 \qquad \log_2 24 - \log_2 3 = \log_2 8 = 3 \qquad \lg x^3 = 3\lg x$$

  Vanlig feil: å blande grunntall i samme regel. $\ln a + \lg b$ kan ikke slås sammen til én logaritme uten å skifte grunntall først.
- Vanlige feil: $\ln(a + b)$ er **ikke** $\ln a + \ln b$, og $(\ln x)^2$ er **ikke** $2\ln x$.

  Logaritmereglene handler om produkt, brøk og potens inni logaritmen. Det finnes ingen regel for en sum inni. Et moteksempel: $\ln(1 + 1) = \ln 2 \approx 0{,}69$, men $\ln 1 + \ln 1 = 0$.

  Se nøye på hvor eksponenten står. $\ln x^2$ betyr $\ln\left(x^2\right)$, og den er $2\ln x$. $(\ln x)^2$ er logaritmen ganget med seg selv. Med $x = e$ er $(\ln e)^2 = 1$, mens $2\ln e = 2$.

  Eksempel: $(\ln x)^2 = 4$ løser du med $\ln x = 2$ eller $\ln x = -2$:

  $$x = e^2 \quad \text{eller} \quad x = e^{-2}$$

  Behandler du venstresiden som $2\ln x$, mister du den ene løsningen.
- $\lg 1 = \ln 1 = 0$, $\lg 10 = 1$ og $\ln e = 1$. Disse verdiene brukes hele tiden på del 1.

  Verdiene følger av definisjonen: $10^0 = 1$ og $e^0 = 1$, så logaritmen av 1 er 0. Og $10^1 = 10$ og $e^1 = e$, så $\lg 10 = \ln e = 1$. På del 1 er uttrykkene laget slik at disse verdiene dukker opp når du har brukt logaritmereglene.

  Eksempel:

  $$\lg 1 + \ln e^2 - \lg 0{,}1 = 0 + 2 - (-1) = 3$$

  Og $\lg\left(10\sqrt{10}\right) = \lg 10^{\frac{3}{2}} = \frac{3}{2}$.

  Vanlig feil: å skrive $\ln 1 = 1$ eller $\ln 0 = 0$. $\ln 1 = 0$, og $\ln 0$ er ikke definert.
- Sammenligne tall uten hjelpemidler: skriv dem med samme grunntall, eller plasser hvert tall mellom to hele tall.

  Uten kalkulator må du gjøre tallene sammenlignbare. Med samme grunntall, eller samme eksponent, kan du sammenligne direkte. Ellers kan du finne to hele tall som tallet ligger mellom.

  Eksempel: Hvilket er størst av $2^{30}$ og $3^{20}$? Skriv begge med eksponent 10:

  $$2^{30} = \left(2^3\right)^{10} = 8^{10} \qquad 3^{20} = \left(3^2\right)^{10} = 9^{10}$$

  Altså er $3^{20}$ størst. For $\log_2 10$: $2^3 = 8 < 10 < 16 = 2^4$, så $3 < \log_2 10 < 4$.

  Vanlig feil: å bare skrive rekkefølgen uten begrunnelse. Oppgaven sier ofte «husk å begrunne».
- Logaritmen er bare definert for positive tall. Sjekk det når du forenkler uttrykk med variabler.

  $10^x$ og $e^x$ er alltid positive. Derfor finnes ingen eksponent som gir et negativt tall eller 0. Logaritmereglene forutsetter at tallene inni er positive. Når du løser logaritmelikninger, må du sette prøve og forkaste løsninger som gir logaritmen av et tall som ikke er positivt.

  Eksempel: $\ln(x - 1) + \ln(x + 1) = \ln 3$ gir

  $$\ln\left(x^2 - 1\right) = \ln 3 \quad\Rightarrow\quad x^2 = 4 \quad\Rightarrow\quad x = 2 \;\text{ eller }\; x = -2$$

  $x = -2$ gir $\ln(-3)$, som ikke er definert. Bare $x = 2$ er en løsning.

  Vanlig feil: å skrive $\ln x^2 = 2\ln x$ uten å tenke. $\ln x^2$ er definert for alle $x \neq 0$, men $2\ln x$ bare for $x > 0$.

## Eksamensoppgaver
### eksamen-1: Sorter og forenkle logaritmeuttrykk
- eksamen: R1 vår 2026
- dato: 2026-05-21
- del: 1
- oppgave: 3
- poeng: 4
- pdf: https://matematikk.net/res/eksamen/R1/LK20/R1_V26_LK20.pdf
- side: 13
- løsningsforslag: https://matematikk.net/side/R1_2026_V%C3%A5r_L%C3%98SNING

#### a)
Sorter uttrykkene i stigende rekkefølge. Husk å begrunne svaret.
$$\log_3 27 \qquad e^{2\ln 1} \qquad \lg 5 \qquad \sqrt[3]{2^4}$$

##### Hint
Regn ut de uttrykkene som blir hele tall. Plasser de andre mellom to hele tall.

##### Løsning
- $\log_3 27 = 3$, fordi $3^3 = 27$.
- $e^{2\ln 1} = e^{2 \cdot 0} = e^0 = 1$.
- $0 < \lg 5 < 1$, fordi $10^0 < 5 < 10^1$.
- $\sqrt[3]{2^4} = \sqrt[3]{16}$. Siden $2^3 = 8 < 16 < 27 = 3^3$, er $2 < \sqrt[3]{16} < 3$.

$$\lg 5 < e^{2\ln 1} < \sqrt[3]{2^4} < \log_3 27$$

#### b)
Skriv så enkelt som mulig
$$\lg\left(a^2 b\right) - \lg\frac{a}{b^2} + \lg(10b)$$

##### Hint
Del opp hvert ledd med logaritmereglene før du samler like ledd. Husk at $\lg 10 = 1$.

##### Løsning
$$\lg\left(a^2 b\right) - \lg\frac{a}{b^2} + \lg(10b) = \left(2\lg a + \lg b\right) - \left(\lg a - 2\lg b\right) + \left(1 + \lg b\right)$$
$$= \lg a + 4\lg b + 1$$

## Øvingsoppgaver
### oving-1: Forenkle potenser og logaritmer
- nivå: lett

#### a)
Regn ut $$\ln e^3 + \ln\frac{1}{e}$$

##### Hint
Skriv $\frac{1}{e}$ som $e^{-1}$, og bruk $\ln e^x = x$.

##### Løsning
$$\ln e^3 + \ln e^{-1} = 3 + (-1) = 2$$

#### b)
Skriv som én potens av $a$ ($a > 0$): $$\frac{a^3 \cdot a^{-1}}{\sqrt{a}}$$

##### Hint
Skriv $\sqrt{a} = a^{\frac{1}{2}}$ og legg sammen eksponentene.

##### Løsning
$$\frac{a^3 \cdot a^{-1}}{a^{\frac{1}{2}}} = a^{3 - 1 - \frac{1}{2}} = a^{\frac{3}{2}}$$

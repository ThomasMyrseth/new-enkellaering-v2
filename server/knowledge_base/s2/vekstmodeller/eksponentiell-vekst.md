---
tittel: Eksponentiell vekst
rekkefølge: 1
---
Ved eksponentiell vekst øker størrelsen med den samme prosenten hver tidsenhet. Modellen kan skrives med vekstfaktor $b$ eller med tallet $e$, og vekstfarten er proporsjonal med størrelsen selv.

## Regler
- **Eksponentiell modell** (startverdi $a$, vekstfaktor $b$): $$f(t) = a \cdot b^t$$

  I en eksponentiell modell ganges størrelsen med den samme faktoren $b$ for hver tidsenhet. $a$ er startverdien $f(0)$, og $t$ er tiden siden start.

  Hvorfor: vokser noe med $p\,\%$ per tidsenhet, ganger du med $b = 1 + \frac{p}{100}$ hver gang. Etter $t$ tidsenheter har du ganget med $b$ i alt $t$ ganger.

  Bruk modellen når en størrelse endrer seg med en fast prosent, for eksempel folketall, priser, kapital eller bakterier.

  Eksempel: en kommune har $12\,000$ innbyggere i 2020, og folketallet øker med $1{,}5\,\%$ per år. Da er $f(t) = 12\,000 \cdot 1{,}015^t$, der $t$ er antall år etter 2020. I 2030 er $t = 10$, og

  $$f(10) = 12\,000 \cdot 1{,}015^{10} \approx 13\,926$$

  Vanlig feil: å sette inn årstallet $t = 2030$. Variabelen $t$ er antall år etter startåret.
- **Med tallet $e$** ($k = \ln b$): $$f(t) = a \cdot e^{kt}$$

  Den samme modellen kan skrives med grunntall $e$. Siden $b = e^{\ln b}$, er $b^t = e^{t \ln b}$. Med $k = \ln b$ blir modellen $a \cdot e^{kt}$. De to formene gir nøyaktig de samme verdiene.

  Bruk $e$-formen når du skal derivere eller integrere, fordi reglene for $e^{kt}$ er enkle. Bruk $b$-formen når du skal tolke vekstprosenten.

  Eksempel: $b = 1{,}015$ gir $k = \ln 1{,}015 \approx 0{,}01489$, så

  $$12\,000 \cdot 1{,}015^t = 12\,000 \cdot e^{0{,}01489t}$$

  Motsatt vei: $k = 0{,}05$ gir $b = e^{0{,}05} \approx 1{,}0513$, altså om lag $5{,}13\,\%$ vekst per tidsenhet.

  Vanlig feil: å tro at $k$ og vekstprosenten er det samme. $k = 0{,}05$ gir litt mer enn $5\,\%$ vekst, fordi veksten skjer kontinuerlig.
- **Vekstfart**: $$f'(t) = k \cdot f(t)$$

  Vekstfarten til en eksponentiell modell er proporsjonal med størrelsen selv. Er størrelsen dobbelt så stor, vokser den dobbelt så fort. Faktoren $k$ er den relative vekstfarten.

  Hvorfor: $\left(a\,e^{kt}\right)' = k \cdot a\,e^{kt} = k \cdot f(t)$. Med $b$-formen får du $\left(a \cdot b^t\right)' = a \cdot b^t \cdot \ln b$, og $\ln b = k$.

  Bruk regelen når oppgaven spør hvor fort størrelsen vokser i et bestemt tidspunkt.

  Eksempel: for $f(t) = 12\,000 \cdot 1{,}015^t$ er

  $$f'(0) = 12\,000 \cdot \ln 1{,}015 \approx 179$$

  I 2020 vokser folketallet med om lag 179 innbyggere per år. Når folketallet er $13\,926$, vokser det med om lag $0{,}01489 \cdot 13\,926 \approx 207$ per år.

  Vanlig feil: å bruke potensregelen og skrive $f'(t) = 12\,000 \cdot t \cdot 1{,}015^{t - 1}$. Her står $t$ i eksponenten, så potensregelen gjelder ikke.
- **Doblingstid**: $$T_2 = \frac{\ln 2}{\ln b}$$

  Doblingstiden er tiden det tar før størrelsen er dobbelt så stor. Den er bestemt av vekstfaktoren alene.

  Hvorfor: størrelsen er doblet når $b^{T_2} = 2$. Tar du $\ln$ på begge sider, får du $T_2 \ln b = \ln 2$. Med $e$-formen er $T_2 = \frac{\ln 2}{k}$.

  Eksempel: med $1{,}5\,\%$ vekst per år er

  $$T_2 = \frac{\ln 2}{\ln 1{,}015} \approx 46{,}6$$

  Folketallet dobles på om lag 47 år. En nyttig kontroll er at $T_2 \approx \frac{70}{p}$ når $p$ er vekstprosenten: $\frac{70}{1{,}5} \approx 46{,}7$.

  Ved nedgang bruker du halveringstid i stedet. Med $b = 0{,}9$ er $T_{\frac{1}{2}} = \frac{\ln 0{,}5}{\ln 0{,}9} \approx 6{,}6$ tidsenheter.

  Vanlig feil: å regne ut $\ln\left(\frac{2}{b}\right)$ eller $\frac{\ln 2}{b}$. Det skal være to logaritmer delt på hverandre.

## Nøkkelpunkter
- Vekstfaktoren $b = 1{,}06$ betyr 6 % vekst per tidsenhet. $b < 1$ gir eksponentiell nedgang.

  Vekstfaktoren forteller hva du ganger med for hver tidsenhet. Den delen som er over $1$, er veksten. Den delen som mangler opp til $1$, er nedgangen.

  Slik regner du om:

  - Fra prosent til faktor: $b = 1 + \frac{p}{100}$ ved vekst og $b = 1 - \frac{p}{100}$ ved nedgang.
  - Fra faktor til prosent: $(b - 1) \cdot 100$. Et negativt svar betyr nedgang.

  Eksempel: $b = 1{,}06$ gir $6\,\%$ vekst. $b = 0{,}88$ gir $(0{,}88 - 1) \cdot 100 = -12$, altså $12\,\%$ nedgang per tidsenhet. En bil til $400\,000$ kroner som taper $12\,\%$ i året, er verdt $400\,000 \cdot 0{,}88^t$ etter $t$ år.

  Vanlig feil: å lese $b = 0{,}88$ som $88\,\%$ nedgang. Det betyr at $88\,\%$ er igjen, og at $12\,\%$ forsvinner.
- Doblingstiden er den samme uansett hvor vi starter.

  I eksponentiell vekst er forholdet mellom $f(t + T)$ og $f(t)$ alltid $b^T$. Det avhenger ikke av $t$. Derfor tar det like lang tid å gå fra 100 til 200 som fra 1000 til 2000.

  Slik bruker du det: etter én doblingstid er størrelsen 2 ganger så stor. Etter to er den 4 ganger, og etter tre 8 ganger så stor. Etter $n$ doblingstider er den $2^n$ ganger så stor.

  Eksempel: folketallet $12\,000 \cdot 1{,}015^t$ har doblingstid om lag $46{,}6$ år. Det er $24\,000$ etter om lag $46{,}6$ år og $48\,000$ etter om lag $93{,}1$ år. Den andre doblingen tar like lang tid som den første.

  Ved lineær vekst er det ikke slik. Øker noe med 100 per år fra 100, tar den første doblingen 1 år. Å doble fra 200 til 400 tar 2 år.

  Vanlig feil: å tro at doblingstiden blir kortere når størrelsen er stor. Vekstfarten øker, men det gjør også mengden som skal til for å doble.
- Eksponentiell vekst kan ikke fortsette for alltid i virkeligheten. Diskuter alltid gyldighetsområdet.

  En eksponentiell modell vokser uten grense. I virkeligheten begrenses veksten av plass, mat, ressurser eller et marked som blir mettet. Modellen gjelder derfor bare for et begrenset tidsrom.

  Slik diskuterer du gyldighetsområdet:

  1. Si hvilket tidsrom dataene dekker.
  2. Si at modellen trolig passer der, men at den blir usikker utenfor.
  3. Pek på hva som vil bremse veksten i denne situasjonen.

  Eksempel: bakteriekulturen $N(t) = 500 \cdot 1{,}2^t$ har etter 100 timer om lag $4 \cdot 10^{10}$ bakterier. Etter én uke, 168 timer, gir modellen om lag $10^{16}$. Så mange bakterier får ikke plass eller næring i en kultur. Veksten vil flate ut, og en logistisk modell passer bedre på lang sikt.

  Vanlig feil: å bruke modellen langt utenfor dataene uten å kommentere det. En prognose for 50 år fram bygd på 5 års data er svært usikker.
- Integralet $\int_a^b f(t)\,dt$ av en rate (for eksempel tonn per år) gir samlet mengde i perioden.

  En rate er en størrelse per tidsenhet, for eksempel tonn per år eller liter per minutt. Integralet legger sammen bidragene fra hele perioden. Svaret er en samlet mengde, med enhet uten «per».

  Slik gjør du det: finn en antiderivert, gjerne med $e$-formen eller regelen $\int b^t\,dt = \frac{b^t}{\ln b}$, og sett inn grensene. På del 2 kan du bruke CAS.

  Eksempel: en fabrikk slipper ut $r(t) = 40 \cdot 1{,}03^t$ tonn per år, der $t$ er år fra nå. De neste 10 årene slipper den ut

  $$\int_0^{10} 40 \cdot 1{,}03^t\,dt = \frac{40\left(1{,}03^{10} - 1\right)}{\ln 1{,}03} \approx 465$$

  tonn.

  Vanlig feil: å regne $r(10) - r(0) \approx 13{,}8$. Det er hvor mye utslippsraten har økt, ikke hvor mye som er sluppet ut til sammen.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-1: Doblingstid for bakterier
- nivå: lett

#### a)
Antallet bakterier i en kultur er $N(t) = 500 \cdot 1{,}2^t$, der $t$ er antall timer. Hvor mange prosent vokser kulturen med per time, og hva er doblingstiden?

##### Hint
Vekstfaktoren er $1{,}2$. Løs $1{,}2^t = 2$ med logaritmer.

##### Løsning
Vekstfaktoren $1{,}2$ betyr at kulturen vokser med 20 % per time.
$$1{,}2^t = 2 \quad\Rightarrow\quad t = \frac{\ln 2}{\ln 1{,}2} \approx 3{,}8$$
Doblingstiden er omtrent 3,8 timer.

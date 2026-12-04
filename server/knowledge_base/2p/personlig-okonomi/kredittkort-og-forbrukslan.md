---
tittel: Kredittkort og forbrukslån
rekkefølge: 3
---
Kredittkort og forbrukslån er lån uten sikkerhet, og rentene er derfor høye. Ubetalt kredittkortgjeld vokser med renters rente hver måned. Effektiv rente viser hva lånet egentlig koster per år.

## Regler
- **Renters rente** ($r$ per termin, $n$ terminer): $$K_n = K_0 \cdot (1 + r)^n$$
- **Effektiv årlig rente** (fra månedlig rente $r_m$): $$r_{\text{eff}} = (1 + r_m)^{12} - 1$$
- **Restgjeld etter en måned** (terminbeløp $T$): $$\text{ny restgjeld} = \text{restgjeld} \cdot (1 + r_m) - T$$

## Nøkkelpunkter
- 1,9 % per måned høres lite ut, men gir over 25 % effektiv rente per år.
- Rentefri periode: betaler du hele kredittkortregningen innen forfall, betaler du ingen renter.
- Gebyrer og etableringskostnader er med i den effektive renten. Sammenlign lån ved å sammenligne effektiv rente.
- Et lite terminbeløp gir lang nedbetalingstid og mye renter. Er terminbeløpet mindre enn rentene, vokser gjelden.
- Et program med en `while`-løkke kan regne ut hvor mange måneder det tar å betale ned et lån.

## Eksamensoppgaver
### eksamen-4: Program for nedbetaling av et forbrukslån
- eksamen: 2P vår 2023
- dato: 2023-05-23
- del: 2
- oppgave: 7
- pdf: https://matematikk.net/res/eksamen/2P/L20/2P_V23_LK20.pdf
- side: 19
- løsningsforslag: https://matematikk.net/side/2P_2023_V%C3%A5r_L%C3%98SNING

#### a)
Jonas har tatt opp et forbrukslån på 50 000 kroner. Renten er 1,5 % per måned, og han betaler 2 500 kroner hver måned. Han har skrevet programmet nedenfor, men tallene i linje 7, 8 og 9 mangler.

```python
gjeld = 50000
rente = 1.5
termin = 2500
maaned = 0

while gjeld > 0:
    renter = 0
    avdrag = 0
    gjeld = 0
    maaned = maaned + 1
    print(maaned, round(renter), round(avdrag), round(gjeld))
```

Skriv riktige formler i linje 7, 8 og 9.

##### Hint
Rentene regnes av gjelden før betalingen. Avdraget er det som er igjen av terminbeløpet når rentene er trukket fra.

##### Løsning
```python
    renter = gjeld * rente / 100
    avdrag = termin - renter
    gjeld = gjeld - avdrag
```
Rentene er 1,5 % av gjelden, avdraget er terminbeløpet minus rentene, og den nye gjelden er den gamle minus avdraget.

#### b)
Hvor mange måneder tar det før lånet er betalt ned?

##### Hint
Kjør programmet og se på siste linje som skrives ut, eller løs det med regneark.

##### Løsning
Programmet skriver ut 24 linjer. Lånet er betalt ned etter 24 måneder. I den siste måneden blir gjelden litt negativ, så det siste terminbeløpet er i virkeligheten litt mindre enn 2 500 kroner.

## Øvingsoppgaver
### oving-4: Kredittkortgjeld som vokser
- nivå: middels

#### a)
Mia har 15 000 kroner i kredittkortgjeld. Renten er 1,9 % per måned. Hun betaler ingenting på et år. Hvor stor er gjelden etter 12 måneder, og hva er den effektive årlige renten?

##### Hint
Bruk renters rente med vekstfaktoren $1{,}019$.

##### Løsning
$$15\,000 \cdot 1{,}019^{12} \approx 18\,801$$
$$1{,}019^{12} - 1 \approx 0{,}253$$
Gjelden er omtrent 18 800 kroner, og den effektive renten er omtrent 25,3 % per år.

### oving-5: Lån eller spare?
- nivå: lett

#### a)
Kim vil kjøpe en PC til 12 000 kroner. Butikken tilbyr delbetaling med 12 terminer på 1 150 kroner. Hvor mye mer koster PC-en med delbetaling enn med kontant betaling? Gi ett råd til Kim.

##### Hint
Gang terminbeløpet med antall terminer.

##### Løsning
$$12 \cdot 1\,150 = 13\,800 \qquad 13\,800 - 12\,000 = 1\,800$$
Delbetaling koster 1 800 kroner mer. Et råd er å spare opp pengene først, eller å kjøpe en billigere PC.

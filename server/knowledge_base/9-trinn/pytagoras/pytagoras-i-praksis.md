---
tittel: Pytagoras i praksis
rekkefølge: 3
---
Mange praktiske problemer inneholder en skjult rettvinklet trekant: en stige mot en vegg, diagonalen i en skjerm, avstanden mellom to punkter eller den lengste stangen som får plass i en eske.

## Regler
- **Diagonal i et rektangel**: $$d = \sqrt{l^2 + b^2}$$
- **Romdiagonal i en eske** (rett firkantet prisme): $$d = \sqrt{l^2 + b^2 + h^2}$$
- **Avstand mellom to punkter i et koordinatsystem**: $$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$
- **Høyden i en likesidet trekant** (side $s$): $$h = \sqrt{s^2 - \left(\frac{s}{2}\right)^2}$$

## Nøkkelpunkter
- Lag en skisse og marker den rette vinkelen før du regner.
- Stige mot vegg: stigen er hypotenusen, veggen og bakken er katetene.
- Størrelsen på en skjerm i tommer er lengden av diagonalen.
- Romdiagonalen finnes med Pytagoras to ganger: først diagonalen i bunnen, så diagonalen opp til motsatt hjørne.
- Kombiner med formlikhet når to trekanter har like vinkler.

## Eksamensoppgaver

## Øvingsoppgaver
### oving-5: Stige mot vegg
- nivå: middels

#### a)
En stige er 5 m lang. Foten av stigen står 1,4 m fra veggen. Hvor høyt opp på veggen når stigen?

##### Hint
Stigen er hypotenusen. Finn kateten langs veggen.

##### Løsning
$$h = \sqrt{5^2 - 1{,}4^2} = \sqrt{25 - 1{,}96} = \sqrt{23{,}04} = 4{,}8$$
Stigen når 4,8 m opp på veggen.

### oving-6: Får stangen plass i esken?
- nivå: vanskelig

#### a)
En eske har målene 60 cm, 40 cm og 45 cm. Får en 85 cm lang stang plass flatt på bunnen av esken?

##### Hint
Den lengste linjen på bunnen er diagonalen i bunnrektangelet.

##### Løsning
$$d = \sqrt{60^2 + 40^2} = \sqrt{3600 + 1600} = \sqrt{5200} \approx 72{,}1$$
Diagonalen i bunnen er omtrent 72 cm, så stangen får ikke plass flatt på bunnen.

#### b)
Får stangen plass hvis den ligger på skrå fra et nedre hjørne til motsatt øvre hjørne?

##### Hint
Bruk romdiagonalen $\sqrt{l^2 + b^2 + h^2}$.

##### Løsning
$$d = \sqrt{60^2 + 40^2 + 45^2} = \sqrt{3600 + 1600 + 2025} = \sqrt{7225} = 85$$
Romdiagonalen er nøyaktig 85 cm. I teorien får stangen akkurat plass, men i praksis blir det for trangt hvis stangen har en viss tykkelse.

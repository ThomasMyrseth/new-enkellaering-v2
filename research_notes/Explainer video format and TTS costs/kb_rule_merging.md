# KB rule merging: which rules share a video, which get a short one, and how much shorter the total could be

Repo root: `/Users/thomasmyrseth1/Desktop/Enkel Laering/webutvikling/googleCloud`. All paths below are relative to it. Counts were made by loading the KB with the server's own parser (`FileKnowledgeBase` in `server/pensum/infrastructure/file_knowledge_base.py`, the same loader `video/catalog.py` uses), by parsing the narration out of the 46 scene files, and by reading render durations (ffprobe) and chapter times (`video/media/chapters/*-60fps.json`). The merged plan was computed by a script over all 980 rules: every rule is assigned exactly once, and the totals come from that script, not from guesses. The segment sizes in the plan (S/M/L chars) are my assumptions, calibrated on the measured scenes, and are labelled as such.

## 1. How many rules per subject and topic, and which topics have many small related rules that belong in one video?

### Takeaway
The KB has 13 subjects, 99 chapters, 267 topics and 980 rules, with 2–7 rules per topic (218 of 267 topics have 3 or 4). Almost every topic is a family of closely related rules. One video per topic, plus a shared video wherever several subjects repeat the same rules, turns 980 videos into about 256 (92 hand-built merge groups, 128 per-topic videos and 23 long single-rule videos).

### Cited Findings
- **Subject folders (13, all `publisert: ja`):** `7-trinn`, `8-trinn`, `9-trinn`, `10-trinn`, `1p`, `1p-y`, `1t`, `2p`, `2p-y`, `s1`, `r1`, `s2`, `r2`. The brief's list missed 7-trinn, 1P-Y and 2P-Y — [server/knowledge_base/*/_fag.md](server/knowledge_base/); [docs/pensum-kb-format.md](docs/pensum-kb-format.md) line 11
- **Rules / topics / chapters per subject** (server parser):

  | Subject | Rules | Topics | Chapters |
  |---|---|---|---|
  | 7-trinn | 59 | 19 | 8 |
  | 8-trinn | 65 | 20 | 8 |
  | 9-trinn | 75 | 19 | 6 |
  | 10-trinn | 78 | 20 | 7 |
  | 1p | 82 | 20 | 8 |
  | 1p-y | 83 | 23 | 8 |
  | 1t | 84 | 24 | 8 |
  | 2p | 79 | 21 | 7 |
  | 2p-y | 62 | 18 | 7 |
  | s1 | 75 | 19 | 7 |
  | r1 | 73 | 19 | 8 |
  | s2 | 98 | 26 | 9 |
  | r2 | 67 | 19 | 8 |
  | Total | 980 | 267 | 99 |

  Source: [server/pensum/infrastructure/file_knowledge_base.py](server/pensum/infrastructure/file_knowledge_base.py) (`parse_rules`: every top-level `- **Name**` bullet in `## Regler` is one rule)
- **Rules per topic:** 2 rules in 12 topics, 3 in 107, 4 in 111, 5 in 32, 6 in 4, 7 in 1 (`2p/geometri/areal-og-volum`). The mean is 3.7 — [server/knowledge_base/](server/knowledge_base/)
- **Rule explanation length:** median 119 words (min 55, max 205). 463 rules have 80–119 words and 484 have 120–179, so no rule in the KB is just a one-liner — [docs/pensum-kb-format.md](docs/pensum-kb-format.md) lines 73–79 (30-word minimum, usually 60–180)
- **Tracker state:** «980 rules. missing: 934 · scene: 0 · preview: 28 · final: 18 · published: 0» — [video/VIDEOS.md](video/VIDEOS.md) line 5. 16 videos are uploaded as private — [video/youtube.json](video/youtube.json). No topic file has a `video-` key yet — `grep video- server/knowledge_base`
- **The design is one rule per video:** «**One rule per video.**» — [docs/superpowers/specs/2026-12-15-pensum-videos-design.md](docs/superpowers/specs/2026-12-15-pensum-videos-design.md) line 11; [video/README.md](video/README.md) «Pick one rule»
- **Existing scenes already stretch past one rule.** `sinussetningen.py` covers «Sinussetningen» plus «To mulige vinkler med sinussetningen» from another topic (`sammensatte-problemer.md`). `omvendt_proporsjonale_storrelser.py` includes the rule «Graf». `gjennomsnittlig_vekstfart.py` includes the slope-through-two-points rule. `tangent_gjennom_et_gitt_punkt.py` includes «Tangenten i (t, f(t))». `faktorsetningen.py` uses «Restsetningen» as its reason, and `deriverbar_i.py` uses «Deriverbar gir kontinuerlig». In total, the 46 scenes cover 52 rules — the `Content:` docstring lines in [video/scenes/](video/scenes/)
- **What a video is made of** (chapter JSONs of the 30 final 1080p renders, mean length 6.9 min): intro and agenda 39 s (9.4 %); the rule and examples, 88 chapters of about 60 s each (42.5 % in total); «Vanlige feil» 67 s (16.2 %); «Ekte eksamensoppgave» 101 s (24.4 %); «Oppsummering» 31 s (7.5 %) — [video/media/chapters/](video/media/chapters/), e.g. `AbcFormelen-60fps.json`: Intro 0, «Hva er abc-formelen?» 33 s, «Et eksempel» 80 s, «Hvor mange løsninger?» 147 s, «Vanlige feil» 194 s, «Ekte eksamensoppgave» 245 s, «Oppsummering» 333 s, end 358 s
- **The four scenes the brief named** follow the same agenda: «Hva er …? / Et eksempel / … / Vanlige feil / Ekte eksamensoppgave / Oppsummering» — [video/scenes/1t/andregradslikninger/abc_formelen.py](video/scenes/1t/andregradslikninger/abc_formelen.py) (`AGENDA`, 3,685 narration chars, 5.97 min); [video/scenes/1t/sinus-cosinus-og-arealsetningen/sinussetningen.py](video/scenes/1t/sinus-cosinus-og-arealsetningen/sinussetningen.py) (5,972 chars, 7.53 min); [video/scenes/r1/derivasjonsregler/produktregelen.py](video/scenes/r1/derivasjonsregler/produktregelen.py) (4,586 chars, 6.10 min); [video/scenes/1p/potenser/null_og_negative_eksponenter.py](video/scenes/1p/potenser/null_og_negative_eksponenter.py) (5,013 chars, 6.72 min)

**Concrete merge groups for the families the brief named** (rule ids as `subject/topic/rule`):
- **«De tre kvadratsetningene»:** `10-trinn/kvadratsetningene/{forste-kvadratsetning, andre-kvadratsetning, tredje-kvadratsetning}` + `1t/kvadratsetningene/{forste-kvadratsetning, andre-kvadratsetning, konjugatsetningen-tredje-kvadratsetning}`. The formulas are identical in both subjects. That is 6 rules in one video of about 10 min (three M chapters). `1t/kvadratsetningene/fullstendig-kvadrat` keeps its own video (a scene exists). Note: `konjugatsetningen_tredje_kvadratsetning.py` already has a final render. Either merge it, or link the 10-trinn rule to it with a timestamp — [server/knowledge_base/10-trinn/algebra/kvadratsetningene.md](server/knowledge_base/10-trinn/algebra/kvadratsetningene.md); [server/knowledge_base/1t/algebra/kvadratsetningene.md](server/knowledge_base/1t/algebra/kvadratsetningene.md)
- **«Potensreglene»** (17 rules, 6 subjects): one product chapter serves `8-trinn/regneregler-for-potenser/produkt-med-samme-grunntall`, `1p/potenser/produkt-med-samme-grunntall`, `2p-y/potenser/produkt-med-lik-grunntall`, `s1/potensregler/produkt-med-samme-grunntall`, `10-trinn/regneregler-og-uttrykk/potensregler` and `r1/regneregler-for-potenser-og-logaritmer/potensregler`. Further chapters cover the quotient (`kvotient-med-samme-grunntall` / `brok-med-samme-grunntall` / `kvotient-med-lik-grunntall`), `potens-av-en-potens` (8-trinn, 1p, 2p-y, s1) and `potens-av-et-produkt` (1p, 2p-y, s1). The companion video **«Null, negative og brøk-eksponenter»** covers `1p/potenser/null-og-negative-eksponenter` (final render exists), `2p-y/potenser/null-og-negativ-eksponent`, `s1/potensregler/null-og-negativ-eksponent`, `8-trinn/potenser/eksponent-1-og-0`, `s1/potensregler/rasjonal-eksponent`, `r1/.../rot-som-potens` and `1p/rotuttrykk/rot-som-potens`
- **Logarithms (R1 + S1):** «Hva er en logaritme?» covers `r1/regneregler-for-potenser-og-logaritmer/definisjonen-av-logaritmen`, `s1/logaritmer/definisjon`, `r1/.../andre-grunntall` and `s1/logaritmer/logaritme-med-annet-grunntall`. «Logaritmereglene» covers `r1/.../logaritmereglene` (final render exists) and `s1/logaritmer/{produkt, brok, potens}`. The S1 KB splits into three rules what R1 states as one
- **Basic derivative rules:** «Derivasjon av potenser, konstanter og summer» covers `1t/den-deriverte/{potensregelen, konstant-og-sum}`, `r1/derivasjonsregler/potens`, `s1/derivasjonsregler/potens` and `s2/derivasjonsregler/potensregelen`. «Deriverte av eˣ, aˣ og ln x» covers `r1/.../eksponential-og-logaritme`, `s1/.../eksponential-og-logaritme`, `s2/.../eksponentialfunksjoner` and `s2/.../logaritmen`. Produktregelen, brøkregelen and kjerneregelen get one video each, shared by r1, s1 and s2 (R1 scenes exist for all three)
- **Sinus/cosinus/tangens:** «Sinus, cosinus og tangens i rettvinklet trekant» covers `1t/sinus-cosinus-og-tangens/rettvinklet-trekant` (scene exists), `1p-y/sinus-cosinus-og-tangens/{sinus, cosinus, tangens}` and `1p-y/beregne-sider-og-vinkler/{finn-en-side, finn-hypotenusen, finn-en-vinkel}`. «Enhetssirkelen og den trigonometriske identiteten» covers `1t/.../{enhetssirkelen, den-trigonometriske-identiteten, supplementvinkler}`, `r2/radianer-og-enhetssirkelen/{enhetssirkelen, den-trigonometriske-identiteten}` and `1p-y/sinus-cosinus-og-tangens/grafisk-tolkning`. «Eksakte verdier og radianer» covers `1t/.../eksakte-verdier`, `r2/.../eksakte-verdier` and `r2/.../radianer`
- **Unit conversions:** «Enhetsomregning: lengde, areal, volum, masse og tid» covers `1p/enhetsomregning/{lengde, areal, volum, masse, tid}`, `1p-y/enhetsomregning/{lengde, areal, volum, tid}`, `9-trinn/omgjoring-av-sammensatte-enheter/lengde`, `9-trinn/pris-per-enhet-og-tetthet/volumenheter`, `9-trinn/prisme-og-sylinder/volum-og-liter` and `9-trinn/fart-vei-og-tid/minutter-til-timer`. That is 13 rules, about 13 min, so it splits into 2 parts. «Fart, vei og tid» covers `1p/sammensatte-maleenheter/fart`, `1p-y/sammensatte-enheter/fart`, `9-trinn/fart-vei-og-tid/{fart, vei, tid, fra-km-h-til-m-s}` and `9-trinn/omgjoring-av-sammensatte-enheter/gjor-om-teller-og-nevner-hver-for-seg`
- **Area and volume formulas:** «Areal og omkrets av plane figurer» covers `9-trinn/todimensjonale-figurer/{rektangel, trekant, parallellogram, trapes, sirkel, vinkelsum-i-en-mangekant}`, `1p-y/omkrets-og-areal/{rektangel, trekant, trapes, sirkel}`, `1p-y/areal-av-trekanter/areal-med-grunnlinje-og-hoyde` and `2p/areal-og-volum/{trekant, parallellogram, trapes, sirkel}`: 15 rules, 6 S chapters, about 8.4 min. «Volum og overflate av prisme, eske og sylinder» covers `9-trinn/prisme-og-sylinder/{volum-av-prisme-og-sylinder, eske, sylinder}`, `1p-y/volum-og-overflate/{rett-prisme, rettvinklet-prisme-boks, sylinder}` and `2p/areal-og-volum/sylinder`. «Pyramide, kjegle og kule» covers `9-trinn/pyramide-kjegle-og-kule/{pyramide, kjegle, sideflaten-pa-en-kjegle, kule}`, `1p-y/volum-og-overflate/kjegle-og-pyramide` and `2p/areal-og-volum/kjegle`. «Pytagoras' setning» covers `9-trinn/pytagoras-setning/*`, `1p-y/pytagoras/*` and `2p/areal-og-volum/pytagoras` — formulas in [server/knowledge_base/9-trinn/formlikhet-og-kongruens/todimensjonale-figurer.md](server/knowledge_base/9-trinn/formlikhet-og-kongruens/todimensjonale-figurer.md), [server/knowledge_base/1p-y/geometri/omkrets-og-areal.md](server/knowledge_base/1p-y/geometri/omkrets-og-areal.md), [server/knowledge_base/2p/geometri/areal-og-volum.md](server/knowledge_base/2p/geometri/areal-og-volum.md)
- **Other big families:** «Sentralmål» covers 19 rules (`gjennomsnitt`, `median`, `typetall` and `variasjonsbredde` across 7-trinn, 9-trinn, 1p-y, 2p and 2p-y). «Prosentregning» covers 21 rules across 7 subjects (prosentdel, hvor mange prosent, det hele, prosentvis endring, mva). «Vekstfaktor ved økning og nedgang» covers 13 rules across 5 subjects (two 1P final renders exist). «Løs likninger med balansemetoden» covers 12 rules across 5 subjects. «Lineær funksjon: stigningstall og konstantledd» covers 13 rules across 4 subjects. «Lønn» covers 12 rules (1p, 1p-y, 2p), and «Serielån» covers 12 rules (10-trinn, 1p, 1p-y, 2p)

**All 92 hand-built merge videos** (title | rules served | subjects | chapter tiers | minutes at the measured pace / at 1,000 chars per min | ending). Every rule id is in the plan the script used:

Regnerekkefølge 6 | 7,10,1p | MSSS | 8.0/6.1 | exam · Distributiv lov, to parenteser og felles faktor 9 | 8,10 | MSSSM | 13.2/10.0 | exam ×2 · De tre kvadratsetningene 6 | 10,1t | MMM | 10.0/7.6 · Potensreglene 17 | 8,10,1p,2p-y,s1,r1 | MSSS | 8.0/6.1 · Null, negative og brøk-eksponenter 7 | 8,1p,2p-y,s1,r1 | MM | 7.6/5.8 · Hva er en potens? 3 | 8 | SSS | 4.9/3.7 | practice · Tall på standardform 12 | 8,9,1p,2p-y | MSMSS | 13.2/10.0 ×2 · Kvadratrøtter og rotuttrykk 11 | 8,1p,2p-y | MSSSS | 8.2/6.2 | practice · Hva er en logaritme? 4 | s1,r1 | MS | 6.1/4.7 · Logaritmereglene 4 | s1,r1 | MSS | 7.1/5.4 · Eksponentiallikninger 5 | s1,r1 | MS | 6.1/4.7 · Logaritmelikninger 2 | s1,r1 | M | 5.2/4.0 · Andregradslikning i forkledning 2 | s1,r1 | M | 5.2/4.0 · Derivasjon av potenser, konstanter og summer 5 | 1t,s1,r1,s2 | MS | 6.1/4.7 · Deriverte av eˣ, aˣ og ln x 4 | s1,r1,s2 | MS | 6.1/4.7 · Produktregelen 3 | s1,r1,s2 | M | 5.2/4.0 · Brøkregelen 3 | s1,r1,s2 | M · Kjerneregelen 3 | s1,r1,s2 | M · Definisjonen av den deriverte 3 | 1t,s1,r1 | M · Tangenten i (a, f(a)) 4 | 1t,s1,r1 | M · Gjennomsnittlig vekstfart 8 | 1p,1t,2p-y,s1,s2 | MS | 6.1/4.7 · Momentan vekstfart 4 | 1t,2p-y,s1,s2 | M · Voksende og avtagende 4 | 1t,s1,r1,s2 | M · Topp-, bunn- og terrassepunkt 6 | 1t,s1,r1,s2 | MS · Krumning og vendepunkt 5 | r1,s2 | MMS | 7.8/5.9 · Grenseverdier: sett inn og 0/0 5 | s1,r1 | SMS · Grenseverdier når x går mot uendelig 4 | s1,r1 | MM · Løs likninger med balansemetoden 12 | 7,8,10,1p-y,2p | MSSMS | ×2 · Likninger med parenteser og brøker 5 | 8,10,1p-y,2p | MM · Produktregelen for null 2 | 1t,2p | M · Innsettingsmetoden 4 | 10,1t,2p | MS · Addisjonsmetoden 3 | 10,1t,2p | M · Grafisk løsning av likningssett 7 | 8,10,1p-y,1t,2p | MSSS · Ulikheter 11 | 7,8,1t,2p | SSSMS | 8.9/6.8 · Lineær funksjon 13 | 8,10,1p,2p-y | MMSS | 9.4/7.2 · Funksjonstyper 10 | 10,1p,2p-y | SSSS | 6.5/5.0 · Proporsjonale størrelser 6 | 8,1p,2p-y | MSS · Omvendt proporsjonale størrelser 6 | 10,1p,2p-y | MSS · Vekstfaktor ved økning og nedgang 13 | 10,1p,1p-y,2p,2p-y | MMS | 8.5/6.5 · Flere endringer og verdien før endringen 9 | 10,1p,2p,2p-y | MSM · Prosentregning (prosentdel, det hele, prosentvis endring, mva) 21 | 7,9,10,1p,1p-y,2p,2p-y | MSSMS | ×2 · Prosentpoeng 5 | 9,1p,2p,2p-y | MS · Lønn 12 | 1p,1p-y,2p | SSSSSS | 8.4/6.4 · Serielån 12 | 10,1p,1p-y,2p | SMS · Annuitetslån og effektiv rente 4 | 1p,2p | MM · Kredittkortgjeld 5 | 10,1p,1p-y,2p | MS · Sparing med rente 7 | 10,1p,2p-y | SMMS · Budsjett og regnskap 8 | 7,10,1p,1p-y,2p | SSS · Pris per enhet, 3 for 2 og rabatt 9 | 7,9,10,1p,1p-y | SSS · Enhetsomregning 13 | 9,1p,1p-y | SMMSS | ×2 · Fart, vei og tid 7 | 9,1p,1p-y | MSSM · Massetetthet 3 | 9,1p | M · Forbruk, dosering og andre sammensatte enheter 5 | 9,1p,1p-y | SSSS · Areal og omkrets av plane figurer 15 | 9,1p-y,2p | SSSSSS · Volum og overflate av prisme, eske og sylinder 7 | 9,1p-y,2p | SSM · Pyramide, kjegle og kule 6 | 9,1p-y,2p | SSSS · Pytagoras' setning 7 | 9,1p-y,2p | MSS · Målestokk 7 | 9,1p-y,2p | MSM · Formlikhet 6 | 9,2p | SMMS · Sinus, cosinus og tangens i rettvinklet trekant 7 | 1p-y,1t | MSS · Enhetssirkelen og den trigonometriske identiteten 6 | 1p-y,1t,r2 | MMS · Eksakte verdier og radianer 3 | 1t,r2 | MM · Arealsetningen 3 | 1p-y,1t | MS · Sinussetningen 2 | 1t | LS · Sentralmål 19 | 7,9,1p-y,2p,2p-y | MMSS | 9.4/7.2 · Kvartilbredde og standardavvik 5 | 9,2p,2p-y | MM · Frekvenstabell og klassedelt materiale 6 | 9,1p-y,2p,2p-y | SSMM · Relativ og kumulativ frekvens 13 | 7,9,10,1p-y,2p,2p-y | SSSSM · Sektordiagram og andel 8 | 7,9,1p-y,2p,2p-y | SSSS · Lineære tallmønstre 5 | 8,10,1p,1t,2p-y | M · Figurtall 10 | 8,10,1p,1t,2p-y | SSS · Partall, oddetall og direkte bevis 8 | 10,1t,r2 | SSSMS · Lineære og eksponentielle modeller 7 | 10,1p,2p-y | MMS · Regresjon og modellvalg 9 | 1t,s1,r1 | MMSS · Eksponentiell vekst med e, vekstfart og doblingstid 10 | r1,s2,r2 | MMSS · Logistisk vekst 11 | r1,s2,r2 | MSMS · Eksponentielle modeller med halveringstid og dobling 7 | 10,2p,2p-y | MMSS · Areal under og mellom grafer 4 | s2,r2 | MM · Analysens fundamentalteorem 2 | s2,r2 | M · Ubestemt integral: grunnreglene 7 | s2,r2 | MSSSS · Strekning, akselerasjon og gjennomsnittsverdi 5 | s2,r2 | MSM · Aritmetiske rekker 4 | s2,r2 | SMS · Geometriske rekker 4 | s2,r2 | SMS · Uendelige geometriske rekker 4 | s2,r2 | MMM · Sparing og annuitetslån med rekker 6 | s2,r2 | MMS · Inntekt, kostnad og overskudd 9 | 10,s1,s2 | SSMM · Grenseinntekt, grensekostnad og størst overskudd 7 | s1,s2 | MMM · Sannsynlighetsregler 8 | 9,s1 | MSSM · Binomisk fordeling 5 | s1,s2 | SMMS · Hypergeometrisk fordeling 4 | s1,s2 | MSS · Fartsvektor, banefart og akselerasjon 6 | r1,r2 | MSSM · Løkker som summerer og teller 13 | 7,8,10,1t,2p,s2 | MSSSS.

(The subject numbers 7, 8, 9 and 10 mean 7.–10. trinn. A video's ending is «exam» unless it is marked «practice».)

### Inferences
- The topic is already the natural merge unit. Its 3–4 rules share one context, which the KB itself groups under one heading, and 218 of the 267 topics have 3 or 4 rules. The remaining 128 topics, which hold no cross-subject family, become one per-topic video each. Examples: `1t/polynomulikheter` (fortegnslinje, rasjonal-ulikhet, parameter-fra-faktorsetningen, about 10 min) and `s2/normalfordelingen` (sannsynlighet, komplement-og-symmetri, tommelfingerregler, about 10 min, with `standardisering` as its own long video).
- 23 rules are long multi-step methods and get a video of their own: `1t/andregradslikninger/abc-formelen`, `1t/polynomdivisjon/divisjon-med-rest`, `1t/optimering-med-modeller/ekstremalpunkt-med-derivasjon`, `1t/numeriske-metoder/halveringsmetoden`, `r1/optimering-og-tangenter/tangent-gjennom-et-gitt-punkt`, `r1/derivasjon-av-omvendt-funksjon/den-deriverte-til-den-omvendte-funksjonen`, `r1/parameterframstilling-av-linjer/naermeste-punkt`, `r2/trigonometriske-likninger/sum-av-sinus-og-cosinus`, `r2/trigonometriske-modeller/sinusmodell`, `r2/integral-som-grenseverdi/riemannsum`, `r2/integrasjonsmetoder/{substitusjon, delvis-integrasjon, delbrokoppspalting}`, `r2/omdreiningslegemer/volum-av-omdreiningslegeme`, `r2/induksjonsbevis/induksjonsprinsippet`, `r2/vektorregning-i-rommet/vektorprodukt`, `r2/plan-og-kuleflater/likning-for-plan`, `r2/fart-og-akselerasjon/kast-uten-luftmotstand`, `s1/sannsynlighetsregler/betinget-sannsynlighet-og-bayes-setning`, `s2/normalfordelingen/standardisering`, `s2/sentralgrensesetningen/sentralgrensesetningen`, `s2/hypotesetest-med-binomisk-fordeling/p-verdi` and `s2/hypotesetest-med-normalfordeling/test-av-forventning`. Sinussetningen, with its two-angle case, is a 24th.
- About 8 leftover per-topic videos hold a single short rule, each about 2.5 min. Examples: `8-trinn/kvadratrotter/siden-i-et-kvadrat-med-areal-a`, `8-trinn/forenkle-uttrykk/samle-like-ledd` and `8-trinn/tallmonstre/fast-faktor-k`. These could fold into the matching family video (Kvadratrøtter, Distributiv lov, Lineære tallmønstre) and save about 8 more videos.

### Gaps
- The merge groups are my editorial judgement from the rule names and formulas. A teacher has not reviewed them. Some groups mix levels (for example 7-trinn and 2P in «Ulikheter»), and a teacher may prefer to split those by level.
- I did not check whether each topic's exam task fits the merged rules. `TODO.md` line 57 already notes that many topics' exam tasks don't use all of their rules.

## 2. Which rules are trivial or definitional, and what length tier should each rule get?

### Takeaway
Very few rules need nothing at all (8 of 980). The rest split into 417 short chapters, 531 standard chapters and 24 long ones. In the merged model, a rule's tier sets the size of its chapter inside a video. Only the 24 long rules, and a handful of leftover grunnskole topics, become stand-alone videos. Most short-tier rules are grunnskole and 1P-Y definitions and lookups (7-trinn has 48 S of 59 rules, 1P-Y 50 of 83).

### Cited Findings
- A rule's whole explanation is already on the site behind «Vis forklaring». It must explain what the rule says, why it holds and when to use it, with «Eksempel:» and «Vanlig feil:» — [docs/pensum-kb-format.md](docs/pensum-kb-format.md) lines 73–79. The median explanation is 119 words (computed from the KB).
- Today, a rule's own content (rule, examples and mistakes) takes about 58.7 % of a 6.9-min video, about 4 min. The fixed parts are the intro, exam and summary (about 41 %) — [video/media/chapters/](video/media/chapters/) (30 final renders)
- The README guidance supports a short format: «Skip the derivation («Hvorfor») unless it helps students use the rule»; «Show an example early» — [video/README.md](video/README.md) «Writing the next video», step 3
- Examples of definitional rules from the KB: `8-trinn/uttrykk-med-variabler/skrivemate`, `7-trinn/tallinjen/motsatt-tall`, `9-trinn/sannsynlighet-i-spill-og-statistikk/sannsynligheten-ligger-mellom-0-og-1`, `s2/forventning-og-varians/summen-av-sannsynlighetene`, `1t/identitet-og-likning/algebraisk-uttrykk`, `10-trinn/lese-python-kode/tilordning`, `s2/rekursive-formler/nyttig-sum`, and `r1/derivasjon-av-omvendt-funksjon/eksempel` (a rule that is literally an example) — [video/VIDEOS.md](video/VIDEOS.md); the topic files under [server/knowledge_base/](server/knowledge_base/)
- Examples of lookup rules: the unit tables (`1p/enhetsomregning/{lengde, masse, tid}`: «1 km = 1000 m …», «1 h = 60 min = 3600 s»), the plane-figure formulas (`9-trinn/todimensjonale-figurer/rektangel`: «A = l · b, O = 2l + 2b») and the power-of-ten rule `8-trinn/potenser/tierpotenser` — [server/knowledge_base/1p/maleenheter/enhetsomregning.md](server/knowledge_base/1p/maleenheter/enhetsomregning.md); [server/knowledge_base/8-trinn/potenser-og-kvadratrotter/potenser.md](server/knowledge_base/8-trinn/potenser-og-kvadratrotter/potenser.md)

**Tier criteria I applied** (chars are narration characters; minutes are at the measured 758 chars per video minute):
- **none (N, 0 chars):** a notation, a naming convention or a range fact. It has no procedure, and the KB bullet states it completely. It gets mentioned in a sibling chapter, and it still gets that video's link. 8 rules: the eight listed above.
- **short chapter (S, about 700 chars, about 55 s):** one formula or table, used in one step, with no figure needed beyond the formula. This covers unit conversions, area formulas, definitions, sign rules for ulikheter, lønn items, and most of 7.–9. trinn. In a stand-alone video it comes to 1.6–2.5 min with a short intro and a practice ending. 417 rules.
- **standard chapter (M, about 1,800 chars, about 2.4 min):** a method of 2 or more steps, or a formula that needs a worked example plus a typical mistake, often with a graph or figure (likningssett, vekstfaktor, derivative rules, sentralmål with tables). The default for 10. trinn and VG. 531 rules.
- **long (L, own video, about 3,000 chars of core, about today's 6.8 min with an exam):** a multi-step procedure with a figure or graph, a high exam weight and several case distinctions. Examples: substitution, partial integration, hypothesis tests and the plane equation. 24 rules (listed in section 1).
- **Signals used:** the number of solution steps in the KB example, whether a graph or figure helps (asymptotes, the unit circle, areas under graphs), and whether the topic has a real exam task (`n_exam` from the KB, 282 exam tasks in total). Explanation word counts do not tell the rules apart: 947 of 980 rules fall between 80 and 179 words.

**Rule tiers per subject (N/S/M/L):** 7-trinn 1/48/10/0 · 8-trinn 1/39/25/0 · 9-trinn 1/44/30/0 · 10-trinn 1/40/37/0 · 1p 0/44/38/0 · 1p-y 0/50/33/0 · 1t 1/21/57/5 · 2p 0/36/43/0 · 2p-y 0/28/34/0 · s1 0/19/55/1 · r1 1/22/47/3 · s2 2/22/70/4 · r2 0/4/52/11.

**Video-level tiers in the merged plan (256 videos):** at the measured pace, 8 short (≤3 min), 59 standard (3–6 min) and 189 long (6–10 min). Videos over 10 min were split. At the brief's 1,000 chars per min, the same scripts would be 18 short, 169 standard and 69 long. Most merged videos end up 6–10 min. The saving comes from having far fewer videos, not from shorter ones.

### Inferences
- «No video» is rarely the right call, because the button is per rule. A trivial rule can still point at its family video, so the cost is a chapter of under a minute rather than nothing. True «none» (no link at all) makes sense only where a link would add nothing, as with the 8 rules listed.
- Grunnskole topics get many S chapters but no exam (see section 5). Their videos come out at 2.5–8.7 min with a practice ending, for example `7-trinn/regning-med-brok` [SMSS] about 7.2 min and `8-trinn/kommutativ-og-assosiativ` [SSS] about 4.9 min.
- Where a topic has several M rules, a merged video can pass 10 min and has to be split. 13 of the 256 were split in two: for example `r2/vektorregning-i-rommet` [MMMM], `s2/rekursive-modeller` [MMMM], `1p-y/maleusikkerhet` [SMMM] and «Tall på standardform».

### Gaps
- The S/M/L sizes (700/1,800/3,000 chars) are my assumptions. I based them on the measured segment shares, but no merged video exists yet to check them against. A sensitivity run with S 1,000, M 2,400 and L 3,500 is given in section 4.
- The tiers were set per topic family and by named exceptions, not by reading all 980 explanations.

## 3. Are rules duplicated across subjects, so that one video can serve several topic pages?

### Takeaway
Yes, heavily. 130 rule ids recur in more than one subject (380 rules), and 32 topic ids recur across subjects. Most of these are real duplicates with identical formulas, although some are false friends. Allowing a video to serve several subjects cuts the merged plan from 348 videos (2.00 M chars) to 256 videos (1.35 M chars).

### Cited Findings
- **Topic ids repeated across subjects:** `kvadratsetningene` (10-trinn, 1t); `derivasjonsregler` (r1, s1, s2); `potenser` (1p, 2p-y, 8-trinn); `enhetsomregning` and `bruke-formler` and `lan-og-kredittkort` (1p, 1p-y); `sinus-cosinus-og-tangens` (1p-y, 1t); `sentralmal` (2p, 7-trinn, 9-trinn); `bestemt-integral-og-areal` (r2, s2); `eksponential-og-logaritmelikninger` and `grenseverdier` (r1, s1); `eksponentiell-vekst` and `logistisk-vekst` (r1, s2); `ulikheter` (1t, 2p, 7-trinn, 8-trinn); `likninger` (10-trinn, 1p-y, 2p); `lineaere-funksjoner` (10-trinn, 1p, 8-trinn); `vekstfaktor` (1p, 2p, 2p-y); `standardform` (1p, 2p-y, 9-trinn); `formlikhet` (2p, 9-trinn); and 15 more — [server/knowledge_base/](server/knowledge_base/)
- **Identical formulas, checked in the files:**
  - The three kvadratsetninger are the same in 10-trinn and 1t — [server/knowledge_base/10-trinn/algebra/kvadratsetningene.md](server/knowledge_base/10-trinn/algebra/kvadratsetningene.md), [server/knowledge_base/1t/algebra/kvadratsetningene.md](server/knowledge_base/1t/algebra/kvadratsetningene.md)
  - `a^m · a^n = a^{m+n}`, the quotient rule and the power of a power appear in 8-trinn, 10-trinn, 1p, 2p-y, s1 and r1 — [server/knowledge_base/8-trinn/potenser-og-kvadratrotter/regneregler-for-potenser.md](server/knowledge_base/8-trinn/potenser-og-kvadratrotter/regneregler-for-potenser.md), [server/knowledge_base/1p/tall-og-potenser/potenser.md](server/knowledge_base/1p/tall-og-potenser/potenser.md), [server/knowledge_base/2p-y/tall-og-potenser/potenser.md](server/knowledge_base/2p-y/tall-og-potenser/potenser.md), [server/knowledge_base/s1/potenser-og-logaritmer/potensregler.md](server/knowledge_base/s1/potenser-og-logaritmer/potensregler.md), [server/knowledge_base/r1/potenser-og-logaritmer/regneregler-for-potenser-og-logaritmer.md](server/knowledge_base/r1/potenser-og-logaritmer/regneregler-for-potenser-og-logaritmer.md)
  - Produktregelen, brøkregelen and kjerneregelen are the same in r1, s1 and s2 — [server/knowledge_base/r1/derivasjon/derivasjonsregler.md](server/knowledge_base/r1/derivasjon/derivasjonsregler.md), [server/knowledge_base/s1/derivasjon/derivasjonsregler.md](server/knowledge_base/s1/derivasjon/derivasjonsregler.md), [server/knowledge_base/s2/derivasjon/derivasjonsregler.md](server/knowledge_base/s2/derivasjon/derivasjonsregler.md)
  - Areal under en graf, areal mellom to grafer and «telleren er den deriverte av nevneren» are the same in r2 and s2 — [server/knowledge_base/r2/integrasjon/bestemt-integral-og-areal.md](server/knowledge_base/r2/integrasjon/bestemt-integral-og-areal.md), [server/knowledge_base/s2/integrasjon/bestemt-integral-og-areal.md](server/knowledge_base/s2/integrasjon/bestemt-integral-og-areal.md), [server/knowledge_base/s2/integrasjon/ubestemt-integral.md](server/knowledge_base/s2/integrasjon/ubestemt-integral.md), [server/knowledge_base/r2/integrasjon/integrasjonsmetoder.md](server/knowledge_base/r2/integrasjon/integrasjonsmetoder.md)
  - Enhetssirkelen and the trigonometric identity are the same in 1t and r2. The exact values are in degrees in 1t and in radians in r2 — [server/knowledge_base/1t/trigonometri/sinus-cosinus-og-tangens.md](server/knowledge_base/1t/trigonometri/sinus-cosinus-og-tangens.md), [server/knowledge_base/r2/trigonometri/radianer-og-enhetssirkelen.md](server/knowledge_base/r2/trigonometri/radianer-og-enhetssirkelen.md)
  - The area formulas are the same in 9-trinn, 1p-y and 2p, and the unit tables are almost the same in 1p and 1p-y (sources in section 1)
- **Most repeated rule ids:** `eksponentiell-modell` (12 topics in 10 subjects), `prosentvis-endring` (7), `relativ-frekvens` (7), `lineaer-modell` (6), `gjennomsnittlig-vekstfart` (6), `gjennomsnitt`, `median` and `variasjonsbredde` (6 each), `lineaer-funksjon` and `pris-per-enhet` (5 each), and `terminbelop`, `budsjett`, `ny-verdi`, `potens-av-en-potens`, `kvadratrot`, `prosentdel`, `momentan-vekstfart`, `standardavvik` and `logistisk-modell` (4 each) — computed from [video/VIDEOS.md](video/VIDEOS.md) and the KB
- **False friends (same id, different content):**
  - `lengde`: 1p units vs r1 `vektorer-og-koordinater` / `skalarprodukt` vector length
  - `areal`, `volum`: 1p units vs `r2/vektorregning-i-rommet`
  - `sirkel`: plane figure vs `r2/kurver-i-rommet`
  - `potens`: `10-trinn/lese-python-kode` vs `r1`/`s1` derivation and `s1/logaritmer`
  - `standardform`: numbers vs `1t/andregradsfunksjoner`
  - `produktregelen`: `2p/likninger` (a·b = 0) vs the derivative rule
  - `produkt`: `1p-y/maleusikkerhet` vs `s1/logaritmer`
  - `definisjon`: `r1/omvendt-funksjon` vs `s1/logaritmer`
  - `addisjon`: `1p/standardform` vs `9-trinn/sammensatte-forsok`

  Source: formulas in the topic files above
- Same content under different ids: `2p/likninger/produktregelen` and `1t/andregradslikninger/produktregelen-for-null`; `s1/logaritmer/{produkt, brok, potens}` and `r1/.../logaritmereglene`; `10-trinn/kvadratsetningene/tredje-kvadratsetning` and `1t/.../konjugatsetningen-tredje-kvadratsetning` — the KB files
- **A shared video carries one subject's branding today.** The title is «Hva er <regel>? | <fag> matematikk», each video goes into its own subject's playlist, and the description has one «Øv mer på Pensumhjelp: <topic_url>» link and one exam credit. The outro shows the topic's URL — [video/upload.py](video/upload.py) `default_title`, `description`, `playlist`; [docs/pensum-kb-format.md](docs/pensum-kb-format.md) line 64
- Scene files, classes, renders, chapter times and the voice cache are keyed by file or class name alone. «two subjects with the same rule (e.g. potensregelen in 1T and R1) would overwrite each other. `upload.py` refuses such pairs» — [TODO.md](TODO.md) line 47

### Inferences
- In the merged plan, 90 of the 256 videos serve more than one subject, and 91 serve more than one topic page. Cross-subject reuse alone removes 92 videos and about 0.66 M chars compared with merging only within topics.
- A shared video should use subject-neutral branding (no «| 1T» in the title, all relevant Pensumhjelp links in the description, one playlist entry per subject). Its exam segment should come from the lowest level that uses it, or the video can show two short exam tasks. Otherwise an S2 student lands on «Eksamen R1 …», which is fine for the maths but odd for the brand.
- Level mismatch is the main risk. For example, `2p-y/stigningstall-og-vekstfart/momentan-vekstfart` is graphical with no derivative, while `s1/.../momentan-vekstfart` uses f′. A shared chapter has to be pitched at the lower level, with the higher-level extension as a later chapter that lower-level students can skip, using timestamps.

### Gaps
- I did not compare all 380 same-id rules explanation by explanation, only their formulas and topics. Some pairs may differ in examples or conditions in ways that matter to teachers.
- There may be more duplicates under different ids (the produktregelen pair shows they exist). I found those by reading, not by a systematic formula match.

## 4. How many videos and narration characters under (a) one rule per video and (b) a merged and tiered model?

### Takeaway
(a) Today's model: 980 videos, about 5.1–5.4 M narration chars, about 113 h of video at the real pace. (b) The merged and tiered model: about 256 videos, about 1.35 M chars (26 % of today), about 30 h. 245 of those videos and 1.27 M chars are still to make if the 46 existing scenes are kept. Depending on the assumptions, the saving is 48–80 %. Note: the real pace is about 758 chars per video minute, not 1,000, so the brief's conversion understates video minutes by about 24 %.

### Cited Findings
- **Measured narration and length of the 46 scenes:** mean 5,240 chars (median 5,421, min 3,685 for abc_formelen, max 6,040 for eksponentiallikning); mean length 6.91 min; overall 758 chars per video minute (range 602–821). Narration was parsed from the `self.voiceover(...)` texts, with the `<bookmark>` marks removed. Durations come from ffprobe on `media/videos/<scene>/1080p60/*.mp4` (or 480p15 when no final exists) — [video/scenes/](video/scenes/); [video/media/videos/](video/media/videos/)
- The README budget agrees: «Budget about 5 800 narration characters: at about 0,07 s per character that is a 7:00 draft» (0.07 s per char is 857 chars per draft minute), and «The voiced video runs 5–10 % longer than the silent draft» — [video/README.md](video/README.md), lessons list
- ElevenLabs spend is not tracked in the repo: «Track ElevenLabs spend per video (characters per render)» is an open item — [TODO.md](TODO.md) line 60. Editing one line also buys the next line again, because each clip is sent with `previous_text` — [video/README.md](video/README.md) «Render»
- Tracker status: 934 missing, 28 preview, 18 final — [video/VIDEOS.md](video/VIDEOS.md) line 5

**(a) One rule per video:**
- 980 × 5,240 = **5,135,200 chars** (measured mean), or 980 × 5,500 = 5,390,000 (the brief's figure)
- Still to make: 934 × 5,240 = 4,894,160 chars
- Video length: 5,135,200 / 758 = about **6,775 min (113 h)**. At the brief's 1,000 chars per min it would be 5,135 min (86 h)
- Credits at the brief's ratio of about 2,200 credits per 5,500-char video (0.4 credits per char): about 2.16 M credits. This ratio is from the brief and could not be checked in the repo

**(b) Merged and tiered** (script over all 980 rules; parameters: intro and summary 880 chars, or 500 when the chapters total under 1,400 chars; S 700, M 1,800, L 3,000; exam ending 1,280 chars, which is the measured 101 s exam chapter; practice ending 700 chars; split when a video passes 7,600 chars, about 10 min at the measured pace):

| Scenario | Videos | Narration chars | % of (a) | Hours at 758 c/min | Hours at 1,000 c/min |
|---|---|---|---|---|---|
| Merged + cross-subject reuse (base) | 256 | 1,346,560 | 26.2 % | 29.6 | 22.4 |
| Same, keeping the 46 existing scenes (still to make) | 245 | 1,269,220 | 24.7 % | 27.9 | 21.2 |
| Larger chapters (S 1,000 / M 2,400 / L 3,500) | 322 | 1,773,600 | 34.5 % | 39.0 | 29.6 |
| Merge within topics only, no cross-subject reuse | 348 | 2,004,920 | 39.0 % | 44.1 | 33.4 |
| Topic-only with larger chapters | 457 | 2,685,000 | 52.3 % | 59.0 | 44.8 |
| Base, but no exam or practice ending | 245 | 1,037,620 | 20.2 % | 22.8 | 17.3 |

- Base plan breakdown: 92 hand-built merge videos, 128 per-topic videos and 23 single-rule long videos (243 scripts, 256 videos after 13 splits). 207 videos end with an exam task and 49 with a practice task. The mean video is 5,260 chars, about 6.9 min — computed from the KB and the plan
- Credits at the brief's 0.4 per char: about 0.54 M (base), compared with 2.16 M for (a)

### Inferences
- **Answer to «how many videos are really needed»: about 250 (range 245–460)**, not 980. **Answer to «how much shorter»: total narration falls by about 74 % in the base plan** (from about 113 h to about 30 h of video), and by 48 % even in the most cautious variant (topic-only merging with larger chapters).
- Two levers do most of the work. Merging within topics cuts the total to 39 % (one intro, summary and exam per topic instead of per rule; these fixed parts are about 41 % of today's video). Cross-subject reuse then cuts the merged total by another third.
- A side effect: today's model needs a different real exam task for every video («An exam task is used by one video only, counted per oppgave» — [video/README.md](video/README.md)). That is about 698 exam tasks for the exam subjects, while the KB cites 282. The merged plan needs about 207, which fits what the KB already cites.
- The existing 46 scenes don't block the merged model. They cover 52 rules, and 11 of the 256 planned videos disappear because existing scenes already cover them. The rest link to existing videos with timestamps.

### Gaps
- The per-chapter sizes for merged videos are assumptions. No merged video exists yet to check them. Rendering one family video (for example «De tre kvadratsetningene» or «Areal og omkrets») would check them.
- The ElevenLabs credits-per-char ratio is not in the repo. Re-render costs (an edited line also re-buys the next line) are not modelled.
- I did not model the per-video cost of the exam segment for videos whose topic exam task doesn't fit the merged rules.

## 5. Which subjects have exam tasks, and which need a different final segment?

### Takeaway
9 subjects have real LK20 exam tasks in the KB, all citing matematikk.net PDFs: 10-trinn, 1P, 1T, 2P, 2P-Y, S1, S2, R1 and R2 (282 tasks). 7., 8. and 9. trinn and 1P-Y have none, so their videos (about 49 in the merged plan) need a different ending, such as a «Prøv selv» task from the KB's practice tasks.

### Cited Findings
- **Exam tasks per subject** (topics with exam tasks / total topics; total exam tasks):
  - 10-trinn 14/20, 22
  - 1p 17/20, 27
  - 1t 23/24, 42
  - 2p 20/21, 39
  - 2p-y 17/18, 29
  - s1 19/19, 39
  - r1 16/19, 27
  - r2 19/19, 26
  - s2 22/26, 31
  - 7-trinn, 8-trinn, 9-trinn, 1p-y: 0

  All `pdf:` hosts are `matematikk.net` or `www.matematikk.net` — [server/knowledge_base/](server/knowledge_base/) (`### eksamen-N` tasks; `pdf:` metadata, [docs/pensum-kb-format.md](docs/pensum-kb-format.md) lines 103–119)
- **Exams cited:**
  - 10. trinn: vår 2022, 2023, 2025 and 2026
  - 1P: vår 2025 and 2026, høst 2024, 2025 and 2026
  - 1T: vår 2023–2026 and høst 2024
  - 2P: vår 2023–2026
  - 2P-Y: vår 2023–2026
  - S1: vår 2023–2026 and høst 2024
  - S2: vår and høst 2023–2026
  - R1: vår 2023–2026
  - R2: vår 2023–2026

  Source: the KB's `eksamen:` fields
- **Exam codes:** 7.–9. trinn have an empty `eksamenskode`. 10-trinn has `MAT0015`. 1P-Y has «1P-Y (MAT1111–MAT1129, én kode per utdanningsprogram)» — [server/knowledge_base/7-trinn/_fag.md](server/knowledge_base/7-trinn/_fag.md), [server/knowledge_base/10-trinn/_fag.md](server/knowledge_base/10-trinn/_fag.md), [server/knowledge_base/1p-y/_fag.md](server/knowledge_base/1p-y/_fag.md)
- It is open whether 1P-Y has central written exams: «The claims do not establish whether the 1P-Y written codes have a centrally set exam» — [docs/research/2026-12-03-lk20-curriculum-exam-map.md](docs/research/2026-12-03-lk20-curriculum-exam-map.md) lines 85, 184
- The video must show the real exam task with credit, while the KB keeps rewritten tasks — [docs/superpowers/specs/2026-12-15-pensum-videos-design.md](docs/superpowers/specs/2026-12-15-pensum-videos-design.md) line 31; [video/README.md](video/README.md) step 2. The upload description requires the exam credit line — [video/README.md](video/README.md) «Description»; [video/upload.py](video/upload.py) `description`
- Every chapter has at least 3 practice tasks («lett», «middels», «vanskelig») — [docs/pensum-kb-format.md](docs/pensum-kb-format.md) line 127. These are available as a no-exam ending
- «Videos are marked not made for kids. Reconsider that for 7. trinn videos» — [video/README.md](video/README.md) «Publish on YouTube»

### Inferences
- For 7.–9. trinn and 1P-Y (282 rules), the ending could be a «Prøv selv» segment: show a KB practice task, pause or count down, then solve it (about 700 chars, about 55 s, against the 101 s exam chapter). This also makes those videos about 45 s shorter. `upload.py` currently requires an `Exam task:` line in the scene docstring, so it would need a no-exam path. Shared videos that include an exam subject (for example «Sentralmål», used by 2P) can still end with the 2P exam task.
- 10-trinn can use real exam tasks (MAT0015), but only 14 of its 20 topics have one in the KB.

### Gaps
- I did not open the exam PDFs to confirm that every cited exam task fits the rules of a merged video.
- Whether 1P-Y has centrally set exams that could be cited is unresolved in the repo.

## 6. What would change in the «Se video» button and VIDEOS.md if one video covers several rules?

### Takeaway
Several rules can already point to the same plain URL under the current parser. A timestamp is rejected, though: the regex `fullmatch` and a unit test both forbid `&t=`. The frontend uses the URL as given, so it would need no change. The pipeline would: `upload.py` and `catalog.py` assume one scene = one rule = one link, and `youtube.json` stores one rule per video.

### Cited Findings
- **Parser:** `_YOUTUBE = re.compile(r"https://(www\.youtube\.com/watch\?v=|youtu\.be/)[A-Za-z0-9_-]{11}")`, checked with `fullmatch`, and the error says «(remove ?si=… and &t=…)». `parse_videos` checks neither for duplicate URLs across keys nor for one video per rule. So `video-a: URL` and `video-b: URL` with the same URL both parse, but every rule opens at 0:00 — [server/pensum/infrastructure/file_knowledge_base.py](server/pensum/infrastructure/file_knowledge_base.py) lines 31, 180–195
- **Test:** the case `("t-suffix", "https://www.youtube.com/watch?v=AbC_-fGhIjK&t=42s")` must fail with that error — [server/pensum/tests/unit/test_kb_parser.py](server/pensum/tests/unit/test_kb_parser.py) lines 221–222, 301
- **Format doc:** «The URL must be `https://www.youtube.com/watch?v=<id>` or `https://youtu.be/<id>`, without `?si=…` or `&t=…`», and «Optional, one per rule» — [docs/pensum-kb-format.md](docs/pensum-kb-format.md) line 60
- **API and frontend:** the route returns `"rules": [{"id", "label", "video_url"}]`, and `ChapterOverview.tsx` renders `<a href={video} target="_blank">… Se video` straight from `video_url`, so a timestamped URL would work with no UI change — [server/server_routes/pensum.py](server/server_routes/pensum.py) line 85; [enkellaering_ui/components/pensum/ChapterOverview.tsx](enkellaering_ui/components/pensum/ChapterOverview.tsx) lines 49–55, 81; [enkellaering_ui/types/pensum.ts](enkellaering_ui/types/pensum.ts) lines 52–53
- **Upload pipeline:** `load_videos()` loops over rules and accepts a scene only at `catalog.scene_path(subject, topic, rule)`, building one `Video` with a single `rule_id`, `topic_file` and `topic_url`. `add_link()` writes one `video-<rule-id>` key. `problems()` refuses a second video for the same `(subject, rule)`. The `youtube.json` records hold one `"subject"`, `"rule"` and `"topic_file"` each — [video/upload.py](video/upload.py) lines 106–133, 152–166, 186–198, 324–335; [video/youtube.json](video/youtube.json)
- **Tracker:** `status()` marks a rule «published» only if it has its own `video_url`, and otherwise looks for `scenes/<fag>/<tema>/<regel_id>.py`. Rules covered by someone else's scene therefore show «missing», and the header counts rules, not videos — [video/catalog.py](video/catalog.py) lines 28–42, 46–75
- **Chapter times already exist per agenda chapter:** `media/chapters/<Class>-60fps.json` maps each AGENDA title to its start second, and is used for the YouTube description. YouTube chapters need 3 or more chapters, from 0:00, each 10 s or longer — [video/enkel/chapters.py](video/enkel/chapters.py) lines 14–28; [video/upload.py](video/upload.py) `description`, `load_chapters`
- The AI assistant reads `body_md`, not the frontmatter, so it doesn't know about the videos — [TODO.md](TODO.md) line 59

### Inferences
- **Smallest change for timestamps:**
  1. Allow an optional `&t=<n>s` on watch URLs (and `?t=<n>` on youtu.be) in `_YOUTUBE`.
  2. Flip the `t-suffix` test case to a valid case, and add a test that `&t=abc` still fails.
  3. Update `docs/pensum-kb-format.md` line 60 and README step 7.

  The frontend needs nothing. Optionally, the button could read «Se video (fra 3:12)».
- **Pipeline change:**
  1. Let a scene declare the rules it covers, for example `RULES = {"De tre kvadratsetningene": [("10-trinn", "kvadratsetningene", "forste-kvadratsetning"), ("1t", "kvadratsetningene", "forste-kvadratsetning")], …}`, keyed by AGENDA chapter title.
  2. `upload.py` reads the start second of each chapter from the chapters JSON, and writes `video-<rule-id>: <url>&t=<s>s` into every listed topic file. A chapter at 0:00 gets no `&t`.
  3. `youtube.json` stores a list of `{subject, topic_file, rule, t}`.
  4. The duplicate check becomes per `(subject, rule)` across all records.
  5. The description lists every Pensumhjelp topic URL, and the video goes into each subject's playlist.
  6. Titles for shared videos drop the subject suffix.
  7. Scene and class names must be unique across subjects (TODO line 47).

  In the base plan, 972 rules get a link pointing to 256 unique videos, and about 729 of those links need a non-zero timestamp.
- **VIDEOS.md:** keep one row per rule, but add «Video» (scene/class) and «Starts at» columns, and derive status from the scene's `RULES` list rather than from the file name. Show two header counts: rules covered and videos made. The «Exam tasks» column then matters per video, not per rule.
- **The rename guard needs extending.** «Never rename a topic file or a rule that has a video» now applies to every rule a shared video covers, and to every topic URL in its description and outro. A shared video's outro should show a neutral URL (the subject's or the site's page), not one topic's.

### Gaps
- I did not check the exact YouTube `t=` formats (`42`, `42s`, `1m2s`) against YouTube's documentation. This was local research only.
- I did not check whether Pensumhjelp's analytics or the lesson checklist rely on one URL per rule.

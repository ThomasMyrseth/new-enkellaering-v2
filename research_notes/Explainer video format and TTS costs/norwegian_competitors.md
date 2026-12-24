# Norwegian market for math explainer videos (grunnskole 8–10, 1P, 1T, 2P, S1, S2, R1, R2): competitors, formats, gaps

All data was collected on 2026-12-23. YouTube subscriber, view and duration figures come from scraping the YouTube search and channel pages (`hl=no&gl=NO`). Relative upload ages ("for 13 år siden") are as YouTube showed them on that date. Realfagsportalen durations come from its public course-structure API plus the Vimeo oEmbed `duration` field (n = 769 course-video slots, 515 unique videos). All Flipclass, KublaKan and EnkelEksamen prices are taken from their own pages on that date.

Methods note for the writer: Google Trends was not accessed. The search-demand signal below uses YouTube and Google autocomplete (`suggestqueries.google.com`, `hl=no`, `gl=no`). Autocomplete shows what is searched, but not how much.

---

## 1. Realfagsportalen (realfagsportalen.no): the closest paid competitor

### Takeaway
Realfagsportalen is a subscription video course for 1P, 1T, R1, R2, S1 and S2. It costs 299–449 kr/mnd or 2 490 kr for lifetime access. It holds about 770 lesson videos (515 unique), with a **median of about 7 minutes**. There is one short video per sub-topic, all by a single presenter, with animations, quizzes, an AI tutor ("Newton") and school (Feide) sales. Late in 2026 it started posting one-rule videos of 6–14 minutes on YouTube (ABC-formelen, sinussetningen and others). These target the same search terms as Enkel Læring's plan, but so far the channel has almost no audience (36 subscribers). It also sells private tutoring, so it competes with Enkel Læring's core business too.

### Cited Findings
- **Course page, 1T:** "176+ Videoer", "250+ Oppgaver", level "VG1", "Chat – Gratis hjelp", 7 chapters: Tall, Algebra, Likninger, Funksjoner, Likningssystemer og ulikheter, Modellering, Trigonometri. Topics include abc-formelen, Polynomdivisjon, Den deriverte, Sinussetningen and Cosinussetningen. "GeoGebra og Python er integrert gjennom hele kurset." Trial: "du kan bruke kurset gratis uten å måtte registrere deg. Du får tilgang til alt innhold – ingen tidsfrist, ingen låste kapitler" (video, quizzes, AI help). — [Realfagsportalen 1T](https://www.realfagsportalen.no/courses/matematikk-1t)
- **Prices on the 1T page:** "Abonnement uten binding kr 449/mnd". "Abonnement med binding fra kr 299/mnd, spar opptil kr 750". "Engangskjøp kr 2 490, permanent tilgang". The JS bundle maps the tiers as: no binding 449, 3-month binding 349, 5-month binding 299 kr/mnd. Payment by Vipps or Stripe. — [Realfagsportalen 1T](https://www.realfagsportalen.no/courses/matematikk-1t); site bundle `/assets/index-CXNoeguE.js` (fetched 2026-12-23)
- **Courses in the public course list:** 1T, R1, R2, 1P, S1 and S2 are published. 2P, "1P-Y EL" and "Matematikk for økonomer" exist but are unpublished. — [Realfagsportalen API courses.list](https://realfagsportalen-api-325428667892.europe-north1.run.app/trpc/courses.list?batch=1&input=%7B%7D)
- **Measured video lengths** (Vimeo oEmbed durations for every video in each course's structure):

  | Course | Videos | Median | Mean | p10 | p90 | Max | <5 min | 5–10 min | >10 min | Total hours |
  |---|---|---|---|---|---|---|---|---|---|---|
  | 1T | 170 | 7.1 min | 7.4 | 3.7 | 11.5 | 17.9 | 40 | 100 | 30 | 20.9 h |
  | R1 | 128 | 7.5 | 7.7 | 4.0 | 12.0 | 16.8 | 25 | 77 | 26 | 16.5 h |
  | R2 | 144 | 7.0 | 7.2 | 3.6 | 11.2 | 16.2 | 33 | 90 | 21 | 17.3 h |
  | 1P | 90 | 7.5 | 7.9 | 3.9 | 12.2 | 15.7 | 14 | 55 | 21 | 11.8 h |
  | S1 | 136 | 7.3 | 7.8 | 4.0 | 12.3 | 18.7 | 31 | 74 | 31 | 17.7 h |
  | S2 | 101 | 7.4 | 7.5 | 3.8 | 12.2 | 18.7 | 25 | 54 | 22 | 12.6 h |

  Every video's Vimeo `author_name` is "Torjus Bern Hansen", so a single presenter made all of them. — [Realfagsportalen API coursePlayers.fullStructure](https://realfagsportalen-api-325428667892.europe-north1.run.app/trpc/coursePlayers.fullStructure?batch=1&input=%7B%220%22%3A%7B%22courseId%22%3A4%7D%7D); [Vimeo oEmbed example](https://vimeo.com/api/oembed.json?url=https%3A%2F%2Fplayer.vimeo.com%2Fvideo%2F727173324) (needs Referer realfagsportalen.no)
- **Granularity, 1T sample:** one video per sub-concept, e.g. "Kvadrattall" 4.2 min, "Rektangeltall" 7.0, "Trekanttall" 5.6, "Pyramidetall" 13.8, "Potenser" 12.3, "Potenser – oppgave" 8.8, "Standardform" 8.5, "Direkte bevis" 8.6, "Indirekte bevis" 2.5, "Primtall og programmering" 15.7. Videos come in pairs of theory and "– oppgave" (worked task), mixed with Python videos. — same API plus Vimeo oEmbed
- **Course structure** is mapped to the Aschehoug textbook: every course player has `books: [{name: "Aschehoug"}]`. Activities are typed Video / Quiz / ProgrammingExercise / CodeExercise. Each video has a long LaTeX description, e.g. "Momentan vekstfart og den deriverte". — same API
- **Marketing claims in the site bundle:** "500+ videoer og animasjoner". "Kurset består av korte og effektive videoer på 5–10min". "Korte, effektive gjennomganger av hele pensum. 5 minutter hos oss tils[varer…]". Testimonials stress animations, e.g. "Vektorkapittelet ble mye enklere med animasjonene", "Spesielt animasjonene har hjulpet meg". AI tutor: "Hei! Jeg er Newton", with a free quota of AI questions and "Kjøp kurset for ubegrenset tilgang til Newton". Schools: "Elevene logger inn med skolens Feide-bruker", plus a teacher portal (laerer.realfagsportalen.no). The menu includes "Eksamener", "Få eksamen rettet" and "Privatundervisning". Tutor recruiting: "timelønn fra 200–310 kr/time". The company is REALFAGSPORTALEN AS, org. no. 829 470 292. — site bundle `index-CXNoeguE.js`; [course page footer](https://www.realfagsportalen.no/courses/matematikk-1t)
- **Ratings:** only curated testimonials on its own site (e.g. "gikk fra karakteren 3 til 5 på et halvt år", "Brukte Realfagsportalen som privatist og bestod på første forsøk"). — [Realfagsportalen 1T](https://www.realfagsportalen.no/courses/matematikk-1t)
- **YouTube** (@realfagsportalen-no): 36 subscribers, 10 videos. Seven one-topic videos went up about a month before 2026-12-23: "ABC-formelen – slik løser du andregradslikninger | Matematikk 1T" 10:22 (12 views), "Sinussetningen – utledning og når du bruker den" 6:29 (7), "Cosinussetningen – eksempel og utledning" 9:42 (7), "Polynomdivisjon for hånd og i CAS" 10:47 (66), "Faktorisering – grunnleggende prinsipper og oppgaver" 12:52 (6), "Logaritmer: Hva er en logaritme? | R1" 8:11 (3), "Enhetssirkelen – sinus, cosinus og eksakte verdier | R2" 14:11 (22). Three older integral videos run 4:38–12:57. — [YouTube @realfagsportalen-no](https://www.youtube.com/@realfagsportalen-no/videos); e.g. [ABC-formelen](https://www.youtube.com/watch?v=Ige32W1o9_0), [Sinussetningen](https://www.youtube.com/watch?v=rixPUii83Iw)

### Inferences
- Realfagsportalen's format is close to Enkel Læring's planned one: one concept per video, about 7 minutes, animated, theory + worked task. The differences are that it is paywalled (or a free trial), uses a human voice, and does not visibly include an Udir exam task in each rule video.
- Its new YouTube one-rule uploads look like an SEO/funnel move, the same one Enkel Læring is planning. Neither side has audience leverage yet, so the window is still open.
- Its median of about 7 minutes, with 80% of videos between 3.7 and 12 minutes, supports Enkel Læring's 5–7 minute target.

### Gaps
- I did not watch the videos. Visual style (3B1B-like vs. tablet handwriting) and whether the presenter appears on camera are unverified. The bundle contains react-three-fiber (3D), and testimonials mention "animasjoner", which hints at animation. The narrator appears to be a human, since the Vimeo uploader is a named person. Not confirmed by listening.
- No subscriber or user counts and no independent reviews (Trustpilot or app store) were found.
- The landing-page JSON field `hours: 176` is displayed as "176+ Videoer". The measured total for 1T is 20.9 hours, so "176" is a video count, not hours.

---

## 2. FlipClass (flipclass.no, Sin4U AS)

### Takeaway
FlipClass is an exam-focused nettskole for privatists and pupils. It sells very granular short videos (about 840 per course for R1), split into theory, task and exam-solution videos. Payment can be per video (15 kr), per topic, per chapter, per month (295 kr/30 days) or per half-year with a teacher (4 800 kr). Its YouTube presence is tiny. The only sampled theory video is about 4 minutes.

### Cited Findings
- **R1 page** (REA3056): "837 videoer", "14 kapitler", "Tilgjengelig 24/7", "Lånekassen-godkjent". "Videoene er korte, tydelige og knyttet til teori, oppgaver og eksamensløsninger". Chapters: Programmering i Python, Logaritme, Funksjoner, Derivasjon, Omvendte funksjoner, Vektorer, Modeller, Funksjoner generelt/bevis/utforsk, three "Relevante emner fra 1T" chapters (Algebra, Funksjoner, Trigonometri), Kapittelprøver, "Eksamensoppgaver – Vår 2022 til Vår 2026", and "Eksamensoppgaver gammel plan 2015 Vår – 2022 Vår". — [FlipClass R1](https://www.flipclass.no/kurs/107/matematikk-r1/)
- **Prices on the R1 page:** "Halvårskurs Matematikk R1 Vår 2027, 11. januar–1. juli 2027, undervisning med faglærer, kr 4 800 per halvår". "Videokurs – 30 dager om gangen … Ingen bindingstid, kr 295 per 30 dager". "Enkeltkapittel kr 100 per kapittel" (30 days). "Enkeltemne fra kr 35 per emne". "Enkeltvideo kr 15 per video" (30 days). It also sells a "Matematikk R1 – Light" course with "kun emnene som gir mest uttelling på eksamen". — [FlipClass R1](https://www.flipclass.no/kurs/107/matematikk-r1/)
- **Single-video list for R1:** "598 videoer" can be bought singly, out of "837 videoer i kurset". Each video is labelled "Teori" or "Oppgave". Videos per chapter: Python 25, Logaritme 39, Funksjoner 37, Derivasjon 57, Omvendte funksjoner 21, Vektorer 55, Modeller 25, 1T Algebra 63, 1T Funksjoner 41, 1T Trigonometri 9, Kapittelprøver 66, Eksamen 2022–2026: 106, old-plan exams 2015–2022: 135. — [FlipClass R1 enkeltvideoer](https://www.flipclass.no/kurs/107/matematikk-r1/videoer/)
- **Sample video length:** R1 theory video "Datasett og modellfunksjoner", 238 s (3:58), uploaded to Vimeo account "Flipclass" on 2023-03-08. — [Vimeo oEmbed 805870908](https://vimeo.com/api/oembed.json?url=https%3A%2F%2Fplayer.vimeo.com%2Fvideo%2F805870908) (with Referer flipclass.no)
- **Positioning:** "100 % digital eksamensrettet nettskole i matematikk og fysikk", "500+ videoer per kurs", "9 fag i VGS", "100% eksamensfokusert". "Hvert emne og kapittel er knyttet til tidligere eksamensoppgaver". "alle lærere er norske, erfarne faglærere". — [Om FlipClass](https://www.flipclass.no/om-flipclass/)
- **Coverage:** 1P, 2P, 1T, R1, R2, S1, S2, Fysikk 1–2, lab courses, forkurs (ingeniør, økonomi, lærerutdanning), and 40 separate "Eksamensløsning" courses (e.g. 1P MAT1019 Høst 2025). Free with an account: Matte 8 (152 videos), Matte 9 (117), Matte 10 (170), GeoGebra (63), and "Smakebiter" math (175 videos). "Alle gratisressurser krever konto". — [FlipClass gratis smakebiter](https://www.flipclass.no/gratis-smakebiter/)
- **YouTube** (@flipclassnettskole): 214 subscribers. The top videos are ads: "Klar for å lykkes med din neste matte- eller fysikkeksamen?" 0:36, 76 649 views; "Hvordan forbereder du deg best mulig til eksamen…" 2:20, 16 993 views. — [YouTube search "flipclass"](https://www.youtube.com/results?search_query=flipclass); [ad video](https://www.youtube.com/watch?v=5sV3n3Vkoag)

### Inferences
- FlipClass is the most granular player: one method or one example per video. About 29% of R1 videos (241 of 837) are exam-task solutions, which is the strongest exam focus of any competitor.
- Its micro-pricing (15 kr per video) shows that a demand exists for "just this one method" and so validates one-rule-per-video. FlipClass puts that unit behind a paywall, which leaves the free one-rule video open for Enkel Læring.

### Gaps
- Only one video duration was sampled. The free courses' videos load only after login, so the length distribution is unverified.
- The chapter counts on the single-video page add up to 579, while the page claims 837 (598 buyable). The site itself is inconsistent.
- Teacher on camera or not, and visual style, are unverified.
- No student ratings were found.

---

## 3. "Kublakan": KublaKan / KublaKan Utdanning (confirmed; not a misspelling)

### Takeaway
"Kublakan" is real and spelled correctly. KublaKan AS sells a video textbook for **norsk**. KublaKan Utdanning (started in 2023 by former Sonans Privatgymnas teachers) is an online privatist school, priced at 8 990 kr per math course. Its free YouTube channel (7.79k subscribers) posts **full exam walkthroughs of 37–103 minutes** for 10. trinn, 1P, 2P, 2P-Y, 1T, R1 and R2. It is the most-viewed source of new exam-solution videos, and students search for it by brand.

### Cited Findings
- **KublaKan** (kublakan.no) = "videolæreboken for norskfaget", KublaKan AS, org. no. 927 470 527. "mer enn 50 timer video og skrevne tekster". Price 690 kr/year individual; school licences 290 kr (>30 pupils) and 190 kr (>100 pupils). — [kublakan.no](https://kublakan.no/)
- **KublaKan Utdanning** (kublakanutdanning.no): "Hele pensum på video. Personlig oppfølging av erfarne lærere. 100% eksamensrettet." "Hele pensum i helt nye, grundige forelesningsvideoer, og live-økter med klassen som tas opp". Teachers "Lars, Nils, Jostein, Ola og Asbjørn". "Lars, Ola, Jostein og Asbjørn jobbet tidligere sammen som lærere ved Sonans Privatgymnas … I 2023 startet KublaKan Utdanning." It offers a karaktergaranti and Lånekassen support, and access runs to 14 July 2027. — [kublakanutdanning.no](https://kublakanutdanning.no/)
- **Math prices:** Matematikk 1P 8 990, 1T 8 990, 2P 6 490, 2P-Y 8 990, R1 8 990, R2 8 990, ungdomsskole from 6 490, "Oppfriskingskurs 1T" 1 590 kr. Multi-course discounts: 5% for 3 courses up to 20% for 6+. Ingeniørpakke from 24 990 kr. S1 and S2 were not listed. — [KublaKan Utdanning fag og priser](https://kublakanutdanning.no/fag-og-priser/)
- **YouTube** @kublakanutdanning: 7.79k subscribers, 124 videos. Math exam solutions (all "del 1"):
  - 1T V26: 1:00:52, 564 views
  - 2P-Y V26: 1:10:06, 1.6k
  - 2P V26: 1:05:23, 915
  - R1 V26: 50:29, 1k
  - R2 V25: 1:43:04, 215
  - 1P V26: 1:23:07, 2.5k
  - 2P-Y H25: 38:23, 7.4k
  - 1P H25: 53:46, 6.7k
  - 1P V25: 37:26, 5.8k
  - 10. klasse V25: 49:39, 1.4k
  - "Tips til eksamen matematikk R1": 31:00, 2.8k

  The channel also has science content, e.g. "Bølgefenomener – det du trenger å vite til naturfag" 35:52, 61k views. — [YouTube @kublakanutdanning](https://www.youtube.com/@kublakanutdanning/videos); e.g. [2P-Y H25](https://www.youtube.com/watch?v=XraTfAeZH00) (V26 shown), [1P V26](https://www.youtube.com/results?search_query=kublakan+1p+eksamen)
- **Brand search:** YouTube autocomplete for "1p eksamen" includes "kublakan 1p eksamen". — YouTube suggest API (hl=no, gl=no), 2026-12-23
- A second channel, **@kublakan7822** (561 subscribers), covers norsk, e.g. "KublaKan – videolæreboken for norskfaget!" 1:03, 80 571 views (ad). — [YouTube search "kublakan"](https://www.youtube.com/results?search_query=kublakan)

### Inferences
- KublaKan's free funnel is "whole exam, del 1, one long video" by a human teacher. It wins exam-week searches like "1P eksamen vår 2026". It does not serve "what is rule X" searches during the year, which is where Enkel Læring's per-rule format fits.
- Its prices (about 9 000 kr per course) set the ceiling for the paid privatist alternative to Enkel Læring's tutoring.

### Gaps
- The video format for KublaKan's paid lectures (camera or tablet) was not verified.
- Close names the brief suggested were checked: "Kul læring" and "Kunnskapsbanken" were not needed, because KublaKan matched exactly.

---

## 4. Other paid video platforms for vgs math (Mattevideo.no, EnkelEksamen, Sonans, ASK)

### Takeaway
Several older paid platforms exist. Mattevideo.no (1P–R2, whiteboard-style, videos from under 3 to over 45 minutes) and EnkelEksamen (58 000 users since 2012, AI tutor, 1 699–5 497 kr) are the main ones. Privatist schools (Sonans, ASK) keep small, mostly dormant YouTube channels with 1–13 minute topic clips.

### Cited Findings
- **Mattevideo.no:** "Lær VGS matten raskere! Med optimal videolæring, eksamenquiz og studieteknikk". "fullstendig dekning av kursene 1P, 1PY, 1T, 2P, S1, R1, S2 og R2". It separates theory videos from task videos, uses "10 sek quiz", and shows "Tellestreker og varighet". The chapter overview shows 50 videos for 1T, and listed durations run from under 3 minutes to over 45. Its chapters follow the Sinus textbook ("Kapittelinndeling: Sinus R2"). A pupil review calls it "tavleundervisning". The contact is Kjartan Sondresen. Prices are not shown without login. — [mattevideo.no](https://www.mattevideo.no/); [Mattevideo presentasjonsfilm, 4:08, 23 784 views](https://www.youtube.com/watch?v=-7uTVPK6xf4)
- **EnkelEksamen:** "Over 55.000 har brukt EnkelEksamen siden 2012" in the meta tag, "over 58.000" in the body. Videos are made "av toppstudenter", with an AI-veileder and AI oral-exam practice. VGS prices (to 30.06.2027): Sølv 1 699, Gull 1 998, Diamant 3 497 kr. Privatist: 3 699 / 3 998 / 5 497 kr. — [enkeleksamen.no](https://www.enkeleksamen.no/); [EnkelEksamen priser](https://www.enkeleksamen.no/priser)
- **EnkelEksamen YouTube** (@enkeleksamen): 2.03k subscribers. Math topic intros of 4–12 minutes: "Introduksjon til grunnleggende derivasjonsregler" 9:57, 7 133 views; "Logaritmer" 5:55, 6 954; "Introduksjon til integrasjon" 6:14, 4 145; "Introduksjon til andregradslikninger" 7:18, 1 826; "Definisjon av vektor" 7:48, 1 006. All about 2 years old. — [YouTube search "EnkelEksamen"](https://www.youtube.com/results?search_query=EnkelEksamen); e.g. [derivasjonsregler](https://www.youtube.com/watch?v=kJxLMAM8JfE)
- **Sonans:** Sonans Privatist has 2.26k subscribers. Its old Nettstudier videos are 4–15 minutes (e.g. "Matematikk 1T: Andregradslikninger" 13:31, 40 260 views, 13 years old). Sonans Utdanning has short tip videos: "Dette må du kunne før 1P matteeksamen" 1:11, 30 547 views; "5 typiske feil på matteeksamen" 1:19, 25 091; "Hva er egentlig derivasjon?" 4:00, 101 354 (13 years old). — [YouTube search "Sonans matematikk"](https://www.youtube.com/results?search_query=Sonans+matematikk); [Hva er egentlig derivasjon?](https://www.youtube.com/watch?v=_eFa73imdcA)
- **ASK Undervisning** (@ASK-Undervisning, 793 subscribers): one topic per video, 1:41–12:58 (e.g. "Matematikk R1: Grenseverdier" 10:07, 396 views; "Matematikk R1: Delt forskrift" 1:41, 244). All about 2 years old. — [YouTube search "ASK Undervisning matematikk"](https://www.youtube.com/results?search_query=ASK+Undervisning+matematikk)

### Inferences
- The paid market is crowded: Realfagsportalen, FlipClass, KublaKan, Mattevideo, EnkelEksamen, Sonans and ASK. Most of them treat YouTube as an afterthought. None is building a modern, consistent, free per-rule library on YouTube.

### Gaps
- Mattevideo prices could not be seen without login.
- No independent review scores were found.

---

## 5. Free public sources: NDLA, Matematikk.net, UDL.no, Udir, NRK Skole, Khan Academy Norsk

### Takeaway
The free canon is old. The highest-viewed Norwegian rule videos come from UDL (Aleksander L. Rasch), NRK Skole and Sonans, uploaded 10–15 years ago for the pre-LK20 curriculum. Matematikk.net is a free text, exam-task and forum hub that links to external, mostly old video playlists. NDLA has teacher-made videos under a CC licence, but its YouTube presence is weak.

### Cited Findings
- **UDL.no / Aleksander L. Rasch:** "UDL – Mattevideoer, helt gratis!", playlists sorted by subject, with paid custom videos offered ("Ønsker du spesifikke videoer, eller videoer kun for deg?"). — [udl.no](https://udl.no/)
- **UDL YouTube** @UDLno: 14.2k subscribers, 1.4k videos. Old rule videos of 2:44–14:59, about 13 years old:
  - "8.2 – Derivasjon, kjerneregel 1 – Eksempel (R1)" 5:15, 57 147 views
  - "Derivasjon 1 – Hva er derivasjon?" 6:52, 50 234
  - "4.9 – Rasjonale funksjoner og asymptoter (1T)" 8:28, 35 657
  - "2.1 – Introduksjon til logaritmer (R1)" 7:35, 30 497
  - "6.7 – Sinussetningen, eksempel (1T)" 6:01, 13 454

  Recent uploads are full exam solutions: "R1 Eksamen, Vår 2025, Løsningsforslag" 1:08:40, 13k; "R2 Eksamen, Vår 2025" 1:29:47, 9.3k; "R1 Eksamen, Vår 2026" 1:15:06, 4.9k; "Guide til R1-eksamen, vår 2026" 1:50:15, 2.6k. Also university courses (NTNU TMA4400) and YouTube members-only extras ("Ekstra videoer for medlemmer"). — [YouTube @UDLno](https://www.youtube.com/@UDLno/videos); [kjerneregel](https://www.youtube.com/watch?v=ifMp9DU-NoA); [R1 V26](https://www.youtube.com/watch?v=BqfE4aHmfjQ)
- **Matematikk.net:** a free site with per-course "Eksamensoppgaver" pages (1P, 1T, 2P, 2P-Y, 8–10, R1, R2, S1, S2), the forum "Matteprat", and a "Matematikkvideoer" page listing 29 external links: UDL.no, Matte Tor, Campus Inkrement, Elisabeth Engum, Anne Cathrine Gotaas, Tom Jarle Christiansen, Ørjan Bell, Bjørn Ove Thue ("anbefalt" for R2) and others. Written exam solutions are posted in the forum by users (e.g. a 1T V2021 PDF). — [matematikk.net](https://www.matematikk.net/); [Matematikkvideoer](https://www.matematikk.net/side/Matematikkvideoer); [forum file](https://www.matematikk.net/matteprat/download/file.php?id=3704)
- **NDLA:** has math videos inside its course pages, hosted at ndla.no/video, e.g. "Brøkregning 1" by Olav Kristensen, licensed CC BY-NC-SA 4.0, and statistics videos by Tom Jarle Christiansen in 1T-Y. — [NDLA video 5796368844001](https://ndla.no/video/5796368844001); [NDLA 1T](https://ndla.no/f/matematikk-1t/be2ae5a11bba)
- **NDLA on YouTube** ("Nasjonal digital læringsarena"): only a few math uploads, e.g. "Eksamen matematikk S2 – utregning av eksamensoppgaver CAS GeoGebra" 29:22, 13 123 views (10 years old), and "Matematikk 2PY Funksjoner Nullpunkt for lineære funksjoner" 7:05, 899 views. — [YouTube search "NDLA matematikk"](https://www.youtube.com/results?search_query=NDLA+matematikk)
- **NRK Skole** (@nrkskole, 14.9k subscribers): grunnskole clips of 1:17–3:55 with high views: "Addisjon av brøk" 2:38, 257 055; "Multiplikasjon av brøk" 2:09, 219 070; "Pytagoras ved 30, 60 og 90 graders trekanter" 3:29, 164 604; "Pytagoras' setning" 3:47, 156 728; "Ligninger med to ukjente: Innsettingsmetoden" 3:55, 148 166; "Lineære funksjoner" 2:08, 98 185. All 6–10 years old. — [YouTube search "NRK Skole matematikk"](https://www.youtube.com/results?search_query=NRK+Skole+matematikk); [Pytagoras' setning](https://www.youtube.com/watch?v=d0qvxsfvpmU)
- **KhanAcademyNorsk:** dormant, 15-year-old basic arithmetic videos (e.g. "Addisjon og Substraksjon av Negative Tall" 9:09, 3 162 views). — [YouTube search "khan academy norsk"](https://www.youtube.com/results?search_query=khan+academy+norsk)
- **Student forums:** ung.no answers recommend "videoer fra NDLA eller YouTube" for step-by-step working. One answer says Campus Inkrement on YouTube "er også mye brukt i Norge og forklarer T-matte og R1 på en rolig og forståelig måte". A 2012 diskusjon.no thread recommends a YouTube series following the Sinus textbook for R1. — [ung.no Q&A](https://www.ung.no/oss/qLnpYwtazmNmfxKhHRYLHi); [diskusjon.no](https://www.diskusjon.no/index.php?showtopic=1400768)

### Inferences
- The classic rule queries are served by 10–15-year-old videos that use old textbook numbering and the pre-LK20 curriculum. A modern LK20-aligned per-rule video with Python/CAS where relevant, and a recent Udir task, has a credible chance of outranking them over time.

### Gaps
- **Udir:** I did not find, and did not verify, any Udir explainer videos. Udir publishes exam sets, sensorveiledning and eksempeloppgaver as documents (assumed, not checked this session). Rasch has a video criticising a 2026 R2 exam ("R2-eksamen hadde oppgaver med 0-2% riktige svar") ([link](https://www.youtube.com/watch?v=r1-XHvvKIaw)).
- The total NDLA math video count and typical length were not measured.
- No Reddit r/norge threads were found by search.

---

## 6. Publishers, practice platforms, and names that did not resolve

### Takeaway
The publisher platforms (Aschehoug Aunivers/Lokus, Cappelen Damm Sinus, Gyldendal Smart Øving) and Kikora are school-licensed textbook and practice tools, not public YouTube explainers. Campus Inkrement, originally a flipped-classroom video platform, is now sold as "Norges mest brukte læreverk i matematikk" for 1–VGS. Several brand names from the brief do not exist as math video services.

### Cited Findings
- **Sinus (Cappelen Damm):** "komplett matematikkverk … Lærebøker og digitale ressurser er oppdatert til LK20. Gratis elevressurser til alle kurs og lærerressurser med halvårsprøver". The homepage HTML did not mention video. — [sinus.cdu.no](https://sinus.cdu.no/)
- **Lokus** now redirects to the Aunivers (Aschehoug) login, "Med læreren. For eleven." — [lokus.no](https://lokus.no/)
- **Smart Øving (Gyldendal):** "digitalt læremiddel for øving og mengdetrening, hvor eleven får oppgaver og utfordringer tilpasset sitt nivå" (adaptive practice for Multi/Maximum, i.e. grunnskole). — [smartoving.no](https://www.smartoving.no/)
- **Kikora:** "digital oppgavesamling i matematikk for 1.–10. trinn … mengdetrening". — [kikora.no](https://www.kikora.no/)
- **Campus Inkrement:** "Inkrement leverer Norges mest brukte læreverk i matematikk". Product lines: Campus Matte 1–4, 5–7, 8–10 and **Campus Matte VGS**. 30-day free trial for schools. Its YouTube clips found in search are teacher uploads of Campus tasks (2–15 min, under 15 views); the "Kursintro Campus Matte" clip is 1:03, 235 views. — [campus.inkrement.no](https://campus.inkrement.no/); [YouTube search](https://www.youtube.com/results?search_query=campus+inkrement+matematikk)
- **Names that did not resolve or are not math video services:**
  - viggo.no: "premium domain … for sale" ([viggo.no](https://www.viggo.no/))
  - studienett.no: behind a Cloudflare challenge, not verified
  - lærerik.no, eksamensguiden.no, matteboka.no: no DNS response from my client
  - mattemagi.no: redirects to "Mattemestring", in-person private tutoring at 800 kr/time and 600 kr/elev/time for duo sessions ([mattemagi.no](https://www.mattemagi.no/))
  - "Matematikk.no (Gyldendal Sigma)" and "NTNU matematikk for VG": not checked

### Inferences
- Publisher tools are B2B, behind school logins, and invisible in YouTube and Google search for rule names. They do not compete for organic search traffic.

### Gaps
- I could not see whether Aunivers or Sinus digital include explainer videos for pupils, because they require a school login.
- Gyldendal Sigma / matematikk.no and the NTNU or Campus Inland offer for vgs were not researched.

---

## 7. YouTube landscape: who ranks for typical student searches (sampled 2026-12-23)

### Takeaway
Search results split into two worlds. (a) **Old rule videos** of 3–15 minutes from 2011–2016 hold the view counts (10k–100k+). (b) **New uploads** from 2024–2026 are mostly exam-task solutions, either 2–20 minutes per task or 40–110 minutes per whole exam, with tens to a few thousand views. Very few new, polished, single-rule videos exist, and those that do get almost no views so far.

### Cited Findings
Top Norwegian results per query: title, channel, length, views, age. Source: YouTube search results pages ([example: "abc formelen"](https://www.youtube.com/results?search_query=abc+formelen)).
- **"abc formelen":**
  - "Løse andregradslikninger med abc-formelen" (Roar Edland-Hansen) 6:37, 20 491, 12 years ([link](https://www.youtube.com/watch?v=ZDInxuGF-JQ))
  - "ABC-formelen | Hva er den & hvordan brukes den?" (Hjalmar Karlsen) 12:43, 9 049, 4 years ([link](https://www.youtube.com/watch?v=zHQ2eauLwr4))
  - "Bruk av abc-formelen" (PGelisa) 4:26, 8 781, 15 years
  - Sonans "Matematikk 1T: Andregradslikninger" 13:31, 40 260, 13 years
  - "abc formelen" (Hjelp med matte) 18:52, 2 075
  - "ABC-formelen på 3 minutter" (Hjalmar Karlsen) 3:04, 245, 3 months
- **"sinussetningen":**
  - Rasch "6.7 – Sinussetningen, eksempel (1T)" 6:01, 13 454, 13 years
  - Sonans Privatist 10:01, 7 934
  - Håvard Tjøstheim Del 1 6:41, 7 268
  - Leksehjelperne 5:04, 525
  - Realfagsportalen 6:29, 7 views
- **"derivasjon" / "derivasjon R1":**
  - Sonans "Hva er egentlig derivasjon?" 4:00, 101 354
  - Rasch kjerneregel 5:15, 57 147
  - Rasch "Derivasjon 1" 6:52, 50 234
  - UiO "Derivasjon" 17:12, 23 648
  - Tjøstheim "Derivasjonsregler" 11:03, 11 504
  - EnkelEksamen 9:57, 7 133
  - Mattehelten 6:46, 4 053
  - "Hvordan tegne fortegnslinje til den deriverte" (Andreas T. Eggesvik) 5:33, 16 571
- **"pytagoras setning":** NRK Skole 3:47, 156 728 and 3:29, 164 604; ENT3R "Bevis av Pytagoras' setning" 3:43, 13 218.
- **"likninger 10 trinn":** MatematikkMedBirger "Likninger med parenteser" 4:47, 255 263 (14 years); NRK Skole innsettingsmetoden 3:55, 148 166; Lektor Botnen (new, nynorsk) 1:29–1:44, 29–68 views ([example](https://www.youtube.com/watch?v=hUeuavLBf8c)).
- **"integrasjon R2":** Rasch "7.5 – Delbrøkoppspalting 1" 11:47, 18 402; "7.2 – Integrasjon ved variabelskifte 2" 14:59, 15 377; KLN "Integrasjon ved substitusjon" 10:25, 13 455; Lektor Seland "R2: 2A Det bestemte integralet 1" 10:37, 5 832.
- **"logaritmer":** Rasch "2.1 – Introduksjon til logaritmer (R1)" 7:35, 30 497; EnkelEksamen 5:55, 6 954; Leksehjelperne 7:21, 4 723. Swedish (Vidma 20:57, 100k) and Danish videos also rank.
- **"funksjoner 1T":** Rasch "8 – Finne funksjon ut fra graf-tegning – 1T Eksamen Høst 2016" 5:50, 49 601; Leksehjelperne "Introduksjon til polynomfunksjoner" 12:48, 12 384; NRK Skole "Lineære funksjoner" 2:08, 98 185.
- **Exam searches ("R1 eksamen 2026", "1T eksamen våren 2026", "S1 matematikk eksamen"):**
  - Rasch R1 V26 1:15:06, 4 945
  - KublaKan R1 V26 50:29, 1 064
  - Hjelp med matte: per-task videos of 2:41–19:09, 15–1 205 views
  - MATTE NO: per-task videos of 2:07–11:36, 8–645 views, with titles like "1T Eksamen Vår 2026 – Oppgave 3 (Del 1) | Polynomdivisjon" ([link](https://www.youtube.com/watch?v=hTr3p4wKnF8))
  - @matematikk1t52: 1T exams split into 9–39 minute parts, 108–3.3k views
  - Lektor Lainz: whole exams 18–79 min (e.g. "Eksamen Matematikk 1P Vår 2020 Del 1" 48:06, 10 781)
  - Leksehjelperne "Alt du trenger til Matematikk R1 eksamen: Oppgave N" 4:47–51:53, 75–529

**Channel sizes on 2026-12-23** (from each channel's header):

| Channel | Subscribers | Videos | Format | Source |
|---|---|---|---|---|
| UDLno (Rasch) | 14.2k | 1.4k | old rule videos plus long exam solutions | [@UDLno](https://www.youtube.com/@UDLno/videos) |
| NRK Skole | 14.9k | — | 1–4 min grunnskole clips | [@nrkskole](https://www.youtube.com/@nrkskole) |
| KublaKan Utdanning | 7.79k | 124 | — | [@kublakanutdanning](https://www.youtube.com/@kublakanutdanning/videos) |
| Lektor Seland | 3.27k | 596 | textbook-numbered rule examples, e.g. "R2: 5H Kuleflater 5 … eksempel 39", 3:24–25:25, about 1–2k views each; top "1A n-terøtter og potenser 1" 6:09, 32 070 | [@lektorseland](https://www.youtube.com/@lektorseland/videos) |
| Lektor Lainz | 2.93k | 265 | whole exams, recent 0:30–1:06 clips, and English pop-math | [@lektorlainz](https://www.youtube.com/@lektorlainz/videos) |
| Sonans Privatist | 2.26k | — | — | — |
| EnkelEksamen | 2.03k | — | — | — |
| Matematikk 1T | 1.57k | 99 | — | [@matematikk1t52](https://www.youtube.com/@matematikk1t52/videos) |
| Leksehjelperne | 1.18k | 77 | topic videos 4–17 min plus some 1-min clips | [@leksehjelperne2196](https://www.youtube.com/@leksehjelperne2196/videos) |
| Hjelp med matte | 1.06k | 282 | — | [@hjelpmedmatte](https://www.youtube.com/@hjelpmedmatte/videos) |
| ASK Undervisning | 793 | — | — | — |
| Mattehelten | 440 | — | — | — |
| FlipClass | 214 | — | — | — |
| Hjalmar Karlsen | 55 | — | — | — |
| Realfagsportalen | 36 | 10 | — | — |

### Inferences
- Rule videos (3–15 min) gather views over years. Exam-solution videos spike in exam season and then fade. Enkel Læring's per-rule video with one embedded Udir task is evergreen and searchable by rule name, while still showing exam relevance.
- Recent new rule-style uploads (Realfagsportalen, Hjalmar Karlsen 2026, Lektor Botnen) get 3–250 views in their first 1–3 months. Expect a slow start, and rely on site linking and Google video results rather than YouTube browse traffic.
- Titles that rank combine the rule name with the course code ("Sinussetningen (1T)", "Logaritmer R1"), matching autocomplete (Section 9).

### Gaps
- YouTube search is personalised. Results came from a logged-out client on a Norwegian locale, which is a reasonable proxy but not exact.
- Visual style (handwriting, slides, camera) was inferred from titles only. Most of these appear to be teacher screen-recordings with handwriting or GeoGebra, but this is not verified by viewing.
- No sampled Norwegian competitor shows any sign of using an AI voice, but this is not verified by listening.

---

## 8. Short-form (YouTube Shorts / TikTok / Instagram) for the Norwegian curriculum

### Takeaway
Norwegian curriculum short-form math is thin. One tutor-creator (Mattehelten, 19.8k TikTok followers) mixes exam tips with promotion. A handful of channels post 1T/1P Shorts that get tens to about 2k views. No large Norwegian vgs-math short-form brand was found. As a benchmark, a Danish TikTok math creator reached 113k followers.

### Cited Findings
- **Mattehelten** (TikTok @mattehelten): followerCount 19 800, heartCount 328 300, videoCount 281 (from the profile page). Topics: muntlig eksamen tips, "Hvordan rette din egen eksamen…" for 1T/1P/R1/S1/R2/S2, 10. klasse tips. Individual posts reached 4 062 and 3 053 likes. The business is private tutoring at 600–1 000 kr/time ("Bestill 10 timer kr 800/time", "20 timer kr 700/time"). — [TikTok @mattehelten](https://www.tiktok.com/@mattehelten); [example post](https://www.tiktok.com/@mattehelten/video/7371807318322744609); [mattehelten.no](https://www.mattehelten.no/)
- **Shorts found for "matte 1t #shorts":**
  - "Løse andregradslikning i 1T-matte" 2.1k views, 2 years
  - "Løse likningen f(x)=0 grafisk i 1T-matte #shorts" 1.7k, 2 years
  - "1T Shorts – Ligningssett" 1.3k, 3 years
  - "1T Shorts – Gjennomsnittlig vekstfart" 621
  - "Lineære funksjoner på 60 sekunder | 1P og 1T" 268, 1 month
  - "Skriv tall på standardform | 1P og 1T" 200, 2 weeks
  - "Forkort brøken med 3. kvadratsetning | 1T og R1" 309, 1 month

  Shorts found for "eksamen matte shorts norsk": misconception-style Shorts from the past few days ("(2x)³ uten parentes – 2x³, 6x³ eller 8x³?" 21 views, "Deriver eˣ + e² – blir det eˣ + e², eˣ + 2e eller eˣ?" 11 views) and "Lønna steg 5 % til 25 200 kr – hva tjente hun før?" (MATTE NO, 1:44, 16 views). — [YouTube search "matte 1t #shorts"](https://www.youtube.com/results?search_query=matte+1t+%23shorts); [YouTube search "eksamen matte shorts norsk"](https://www.youtube.com/results?search_query=eksamen+matte+shorts+norsk)
- **Short tips work:** Sonans Utdanning's 1:11–1:24 tip videos have 17–30k views each ("Dette må du kunne før 1P matteeksamen" 30 547). Lektor Lainz posts 0:30–1:06 clips with 162–308 views ("2P KPI reallønn indeksregning" 1:06, 308). Leksehjelperne's 1-min clips ("Løs denne potensligningen med én enkel regel!" 1:03, 236). — [Sonans 1P](https://www.youtube.com/watch?v=5UGp9zezq7c); [@lektorlainz](https://www.youtube.com/@lektorlainz/videos); [@leksehjelperne2196](https://www.youtube.com/@leksehjelperne2196/videos)
- **Danish benchmark:** 21-year-old Viktor Lassen (@matmedlassen) teaches math on TikTok in one-minute videos with "mere end 113.000 følgere" (TV 2, January 2024). DR reports 30 000 new followers in two weeks of exam season. — [TV 2 (DK)](https://nyheder.tv2.dk/samfund/2024-01-24-21-aarigs-tiktok-videoer-laerer-unge-matematik-paa-et-minut); [DR](https://www.dr.dk/det-bedste-fra-dr/viktor-goer-matematik-nemt-forstaa-paa-tiktok-jeg-synes-gymnasierne-fejler)

### Inferences
- Short-form is an open lane in Norway. Cutting each 5–7 minute rule video into a 30–60 second Short (the "common mistake" or the "rule in one line" segment) costs little extra in a Manim + TTS pipeline, and nobody is doing this at scale for LK20 courses.
- The Danish case suggests exam-season spikes are large for a creator who posts one-minute rule videos consistently.

### Gaps
- TikTok and Instagram search is not accessible to scripts. Other Norwegian creators may exist. Only Mattehelten was verified.
- Instagram was not checked.

---

## 9. What Norwegian students search for and watch before exams

### Takeaway
Autocomplete is dominated by **"[course] eksamen [season year]"** and **"del 1 / del 2"**. Next come rule names paired with a course code ("derivasjon r1", "logaritmer r1", "integrasjon r2", "abc formelen 1t/2p") and specific sub-rules ("kjerneregel", "derivasjon av brøk", "integrasjon ved substitusjon"). One competitor brand appears in autocomplete (kublakan).

### Cited Findings
Source for all items: YouTube and Google autocomplete via `suggestqueries.google.com` (hl=no, gl=no), queried 2026-12-23.
- **YouTube autocomplete:**
  - "r1 eksamen": vår 2026; vår 2025; høst 2025; del 2; vår 2024; høst 2024; høst 2025 del 2; høst 2026; vår 2022
  - "r2 eksamen": vår 2026; vår 2025; høst 2025; høst 2023; …
  - "1p eksamen": del 2; høst 2025; vår 2026; vår 2025; 2026; del 1; høst 2026; geogebra 1p eksamen; **kublakan 1p eksamen**
  - "matte eksamen": 2p; 2p del 2; 2py; 1p; 1p del 2; 10 klasse; r1; muntlig; 1t
  - "derivasjon": r1; derivasjonsregler; kjerneregel; av omvendte funksjoner r1; derivasjonsregler r1; av logaritmer; 1t; av eksponentialfunksjoner; av trigonometriske funksjoner
  - "logaritmer": r1; og eksponentialfunksjoner; s1; regler; ln; r1 oppgaver; logaritmelikninger
  - "integrasjon": r2; ved substitusjon; s2; ved variabelskifte; integrasjonsmetoder; integrasjonsregler; og volum; av trigonometriske funksjoner
  - "abc formelen": 1t; 2p
  - "sinussetningen": 1t
- **Google autocomplete:**
  - "abc formelen": matte; abc formlene; eksempel; kalkulator; oppgaver; 2p; forklart; bevis
  - "r1 eksamen": eksamensoppgaver; høst 2026; vår 2027; 2026; privatist; oppgaver
  - "derivasjon": derivasjonsregler; av brøk; derivasjonsregler brøk; kjerneregel; definisjon; formel; av logaritmer

### Inferences
- Titles should follow "Regel – kort hva (kurs)", e.g. "Kjerneregelen – derivasjon av sammensatte funksjoner (R1)". Descriptions should name the exam task ("R1 eksamen vår 2025, del 1, oppgave 3") to catch exam-season searches.
- Google's "eksempel / oppgaver / forklart / kalkulator / bevis" suggestions for abc-formelen fit Enkel Læring's structure (worked example, exam task, why it works). The text Pensumhjelp page plus the embedded video can target these.

### Gaps
- Relative search volume (Google Trends) was not retrieved. Seasonality (peaks in May–June and November–December around exams) is expected but not measured here.
- No Reddit data was found.

---

## 10. Gaps in coverage and format implications

### Takeaway
Nobody offers a **free, modern (LK20), consistent, animated, one-rule-per-video library where each video includes a recent Udir exam task**. Paid players (Realfagsportalen, FlipClass) have per-rule granularity but keep it behind a paywall. Free YouTube is either old rule videos (pre-2016) or long or per-task exam solutions. Short-form, nynorsk, 2P/2P-Y and S1/S2 rule-level content, and grunnskole 8–10 at vgs-prep level are the thinnest areas.

### Cited Findings
- The top free rule videos are 10–15 years old: Rasch sinussetningen (13 years), Sonans derivasjon (13 years), Roar Edland-Hansen abc (12 years), MatematikkMedBirger likninger (14 years). — see Section 7 sources
- The newest content is exam-solution-centric. KublaKan posts whole del 1 sets of 37–103 min; Hjelp med matte (282 videos) and MATTE NO post per-task videos titled with the rule ("Tredjegradslikning og polynomdivisjon – 1T Eksamen våren 2026, Oppgave …" 14:03). — [Hjelp med matte](https://www.youtube.com/@hjelpmedmatte/videos); [MATTE NO example](https://www.youtube.com/watch?v=hTr3p4wKnF8)
- Explainer-style newcomers in 2026 have small reach: Hjalmar Karlsen ("Hva betyr det egentlig å derivere?" 6:35, 30 views; "Logaritmer forklart enkelt" 6:46, 47; "Se etter dette før du bruker ABC-formelen" 6:56, 47) and Realfagsportalen (3–66 views). — [YouTube search Hjalmar Karlsen](https://www.youtube.com/results?search_query=Hjalmar+Karlsen+ingeni%C3%B8rstudent); [@realfagsportalen-no](https://www.youtube.com/@realfagsportalen-no/videos)
- Little nynorsk content: Lektor Botnen ("Likningar 3: kvadratiske likningar – matematikk 10. trinn" 1:29, 29 views). Hjelp med matte uses "oppgåve" in some titles. — [Lektor Botnen example](https://www.youtube.com/watch?v=hUeuavLBf8c)
- Lengths by format in this market (from the measurements above):
  - Paid per-concept course videos: median about 7 min (Realfagsportalen), about 4 min (FlipClass sample)
  - Free rule videos: 3–15 min
  - Per-task exam videos: 2–20 min
  - Whole-exam videos: 40–110 min (KublaKan, Rasch, Lainz)
  - Grunnskole clips: 1–4 min (NRK Skole)
  - Tips and Shorts: 0:20–1:30

### Inferences
- **Format fit:** Enkel Læring's 5–7 min per-rule video sits in the middle of what works. It matches the paid market's median (about 7 min) and gives away free what FlipClass and Realfagsportalen charge for. The embedded Udir task is a differentiator: rule videos elsewhere rarely include a recent real exam task, while exam videos rarely teach the rule first.
- **Largest open gaps, in order:**
  1. Free LK20 rule videos for R1/R2 sub-rules that autocomplete shows demand for (kjerneregel, derivasjon av brøk, logaritmer, integrasjon ved substitusjon/delbrøk, vektorer)
  2. 2P/2P-Y and S1/S2 rule videos (mostly exam-task coverage today)
  3. Shorts cut from each video
  4. Nynorsk versions (AI voice makes these cheap)
  5. Python/CAS steps inside rule videos, where LK20 exams require them
- **Competitive risk:** Realfagsportalen began exactly this YouTube one-rule strategy in November–December 2026, and also sells tutoring. Speed and consistency of publishing matter.
- **AI voice:** no competitor sampled uses AI narration. That makes Enkel Læring distinctive in output speed, but it carries reception risk. Comments praising "engasjerte folk" (EnkelEksamen) and a named teacher ("med Lars som lærer", KublaKan) suggest students value a human persona. This is an inference, untested.

### Gaps
- I did not watch the videos, so visual style comparisons are inferred.
- Paid-platform user counts are unknown, except EnkelEksamen's self-reported 55–58k since 2012.
- No independent ratings (Trustpilot, App Store) were collected.

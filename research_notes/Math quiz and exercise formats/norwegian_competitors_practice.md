# Norwegian (and Norway-used) math practice platforms: quiz / exercise offerings, December 2026

Research date: 2026-12-23. Public pages only. No accounts created, no forms filled.

Method note on realfagsportalen.no: the site is a client-side React app. WebFetch returns only the page title. The findings below come from the public production JavaScript bundle `https://www.realfagsportalen.no/assets/index-CXNoeguE.js`, downloaded 2026-12-23. That bundle contains the site's UI text, FAQ and pricing tables. It shows what the shipped UI can render. It does not prove how much content uses each feature. Treat bundle findings as "the UI supports X", not "every course has X".

## 1. realfagsportalen.no: what a practice/quiz unit looks like

### Takeaway
Realfagsportalen is a video course with multiple-choice quizzes after the videos, an untimed "øvingsmodus" (mixed practice) per course, an exam-task archive, and an AI tutor «Newton» (Google Gemini) one click away from every task. Answers are chosen from options, not typed. Feedback is right/wrong plus a full «Løsningsforslag» that unlocks only after answering. Pricing: 449 kr/mnd with no binding, 349 or 299 kr/mnd with binding, or 2 490 kr one-off for permanent access. A free trial needs no registration. There is also a school product with Feide login and a teacher portal.

### Cited Findings
- Site positioning (meta description): «Lær matematikk med videokurs, quizoppgaver og personlig hjelp for elever og privatister.» — [realfagsportalen.no](https://www.realfagsportalen.no/)
- Courses listed: «Få videoleksjoner, quizoppgaver og hjelp fra Newton i 1P, 2P, 1T, R1, R2, S1 og S2.» A second string lists «1P, 1T, R1, R2, S1 og S2». — [realfagsportalen JS bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- Course pitch: courses «følger den nye læreplanen og har spesielt fokus på effektiv bruk av digitale hjelpemidler som GeoGebra og Python.» Course structure is chapters, then topics, with entries like «repetisjon», «blandede oppgaver» and «kapitteltest». — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- Learning loop marketing: «Korte, effektive gjennomganger av hele pensum. 5 minutter hos oss tilsvarer 45 minutter i klasserommet. Quizer underveis tester at du faktisk har lært.» Step 1 includes «Sett opp fremdriftsmål i planleggeren». — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Answer format is option selection.** The question data model has `options[]`, each option with `isCorrect`. The student's answer is stored as `selectedOptionIds` and recorded through `questionProgress.record({questionId, correctAnswer, selectedOptionIds, source:"QUIZ"})`. The renderer uses a radio group for single-answer questions. Keyboard shortcuts: keys 1–6 pick an option, arrow keys move, Enter submits or goes to the next question. No free-text, numeric-with-tolerance or math-expression input was found for math quizzes. The only free input is a code editor for Python programming tasks. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Quiz flow buttons:** «Sjekk svar», then «Neste spørsmål» or «Se resultat» on the last one, plus «Forrige». «Vis løsningsforslag» / «Skjul løsningsforslag» sits next to them. Tooltip: «Løsningsforslag er kun synlig etter at spørsmålet er besvart.» (A `solutionAlwaysAvailable` flag can override this.) — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Wrong-answer feedback (default text):** «Dette er dessverre feil svar. Sjekk løsningsforslaget eller spør AI-chatten om hjelp for å forstå hvordan oppgaven kan løses.» Correct and wrong options are colour-marked after submit. No auto-retry loop and no graded hint ladder exists in the quiz itself. Hints come from the AI chat. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Per-question metadata badges:** difficulty `EASY/MEDIUM/HARD`, shown as «Lett / Middels / Vanskelig», and `examPart` `PART_1/PART_2`, shown as «Del 1 / Del 2». Tasks are therefore tagged by exam part (uten/med hjelpemidler). — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Practice mode («Åpne øvingsmodus», route `/courses/:id/practice`):** «Du får oppgaver fra hele kurset i tilfeldig rekkefølge. Vil du heller spisse deg inn, velg et kapittel under.» The API call `questions.practice({courseId, chapterId, topicId, limit: 50, includeCorrectlyAnswered})` can skip questions already answered correctly. When none are left: «Du har svart riktig på alle oppgavene her. Velg et annet kapittel i menyen, eller kom tilbake når det er lagt inn nye oppgaver.» Randomisation is in question order. No sign of generated numbers. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Mastery metric («Ekstraoppgaver» panel, «Hvordan måles «Riktig»?»):** «Riktig»-prosenten for et emne viser hvor stor andel av de siste 15 svarene dine som var riktige. «For et helt kapittel regnes prosenten ut fra de siste 15 svarene i hvert av emnene i kapittelet.» A second string says wrong answers count even on tasks you later got right. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Video progress:** videos can be marked «Fullført» («Marker som fullført»). Video progress is saved server-side. Students can bookmark and rate content. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **AI tutor «Newton»:** context-aware quick prompts. On a video: «Forklar det jeg ser på nå», «Oppsummer hovedpoengene i videoen», «Lag noen øvingsspørsmål om dette». On a quiz: «Gi meg et hint til oppgaven», «Jeg forstår ikke hva oppgaven spør om», «Finnes det noe læringsmateriale for dette?». The privacy text says chats send the conversation history plus current course and task. Image upload is supported. The engine is «språkmodellen Google Gemini». Marketed as an «AI-lærer — bygget spesifikt for norsk matte, ikke en generell chatbot». A rate-limit message exists: «Newton har mange spørsmål akkurat nå.» — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Exam practice:** navigation «Eksamener», with «Eksamensoppgaver» (`/exam-sets`) and «Få eksamen rettet», an external paid human-grading service at realfagsportalen.no/eksamensretter. No timed mock-exam mode was found in the strings. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Gamification:** no streaks, XP, badges or leaderboards were found in the UI strings. There is a referral program («Inviter en venn») and a planner with progress goals. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Pricing (consumer FAQ):** «Uten binding 449 kr/mnd», «3 måneders binding 349 kr/mnd», «5 måneders binding 299 kr/mnd», «Enkeltkjøp (evig tilgang) 2 490 kr». The checkout UI shows «Spar opptil kr 750» for binding. Prices appear to be per course: «Kjøp kurset for full tilgang». — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Free tier:** «Er det virkelig gratis å starte? Ja — og det krever ikke engang at du registrerer deg … ingen låste kapitler, ingen tidsfrist. Du får med deg 45 minutter video, 5 quizer med løsningsforslag og 20 spørsmål til Newton.» After the trial: «Ingenting skjer automatisk — du blir ikke belastet». — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **School product («Realfagsportalen for skoler», skole.realfagsportalen.no):** «Videokurs, oppgaver og AI-læreren Newton for elevene, og en lærerportal for å følge fremdriften. Logg inn med Feide.» Teacher features: «Fremdrift og svar — Hvordan hver elev ligger an, og hva de har svart», «Periodeplan — AI-assistenten kobler hver uke til riktig tema i kurset», «Ukas arbeid — Forslag til videoer, oppgaver og en melding som læreren godtar», «Oppgavesett — Ferdige sett, eller egne sett laget med AI-assistenten», «Del video». The school site runs no ads, no analytics and no session recording. There are standard school terms and a data processing agreement. No school price was found. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Side business:** 1-to-1 tutoring packages. Enkeltøkter 749 kr/t, Intensivpakken 10 t at 699 kr/t, Eksamenspakken 20 t at 649 kr/t, Semesterpakken 40 t at 629 kr/t, Årspakken 60 t. This tutoring overlaps directly with Enkel Læring's business. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- **Testimonials shown on the site (self-published, unverified):** «Jeg gikk fra 3 til 5 i matte på bare 2 måneder!», «Første gang jeg faktisk har lyst til å gjøre mattelekser.» — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)

### Inferences
- The "realfagsportalen setup" the client wants to copy is technically simple: MCQ items with option-level correctness, a difficulty tag and a Del 1/Del 2 tag, a full worked solution revealed after answering, an AI-chat escape hatch for hints, a per-topic «% riktig av siste 15» mastery score, and a mixed practice mode that skips mastered items. All of this is buildable on Pensumhjelp's existing rule pages. The worked tasks become the «løsningsforslag», and the AI assistant becomes the «Newton» hint button.
- The one weakness to beat is MCQ-only answers. They allow guessing and cannot test Del 1 hand-algebra the way numeric or expression input with equivalence checking can.

### Gaps
- No rendered screenshots were taken, because the SPA could not be viewed without a browser. Question counts per course, the share of questions tagged Del 1/Del 2, and the content of solutions (text vs. video) were not verified.
- No school/licence price was found. The eksamensretter price was not checked.
- No independent reviews of realfagsportalen (Trustpilot, app stores, forums) were found.

## 2. Other competitors: how each lets students practise

### Takeaway
The Norwegian market splits into four groups. (a) Paid video-course sites (Flipclass, realfagsportalen) whose "practice" is mostly videos of worked tasks and exam solutions, plus simple quizzes. (b) School-licensed auto-checked practice engines (Kikora, Gyldendal Smart Øving, kunnskap.no, publisher platforms) with feedback, adaptivity and teacher dashboards, which are mostly barneskole and ungdomsskole. (c) Free public resources (NDLA H5P tasks and teacher-built quizzes, matematikk.net exam PDFs and forum, Udir exams). (d) A 2025–2026 wave of AI tutors (ASK's bot for all VGS students, Mattementoren, county pilots, Microsoft Mattefremdrift, ChatGPT study features). No competitor combines free, LK20-mapped, auto-checked numeric or expression tasks for every VGS course with worked solutions and an AI hint button. That gap is Pensumhjelp's opening.

### Cited Findings

**Flipclass (flipclass.no)**
- Matematikk R1: «837 videoer» in 14 chapters, «24/7». The half-year course is «Lånekassen-godkjent». The plan per chapter is theory, tasks and «PRØVE» (chapter test). Exam solutions are available from 2022V to 2026V, plus the old curriculum 2015–2022. The page shows «Progresjon per kapittel» for the video course. — [Flipclass R1](https://www.flipclass.no/kurs/107/matematikk-r1/)
- The course page does not describe answer input, auto-checking, hints or feedback on wrong answers. Practice is video-solution-based. No AI features are mentioned. — [Flipclass R1](https://www.flipclass.no/kurs/107/matematikk-r1/)
- The course page describes the exam format as «Del 1 uten hjelpemidler, 3 timer» and «Del 2 med hjelpemidler, 2 timer», with all aids allowed except internet, communication tools and AI. This conflicts with Udir's announced 2027 change (see section 3). — [Flipclass R1](https://www.flipclass.no/kurs/107/matematikk-r1/)
- Free content: «Gratis smakebiter» from all courses («Ingen betalingskort nødvendig»), free courses for Matte 8, 9, 10 and GeoGebra, and a free formula booklet and exam solutions with fasit under «Formler og tabeller». — [Flipclass R1](https://www.flipclass.no/kurs/107/matematikk-r1/)

**Matemania**
- matemania.no does not resolve (no DNS). matemania.com redirects to a HugeDomains for-sale page. — checked by HTTP request 2026-12-23. No search result described a current Norwegian Matemania product. See Gaps.

**Kikora (kikora.no)**
- The homepage now markets Kikora for «1.–10. trinn» with «mengdetrening», ongoing feedback, and the teacher choosing what the class practises. Teachers can adjust tasks for groups or individual students «uten merarbeid». A 30-day free trial with Feide is offered. Related products: Hoderegningsdagene (5.–10.) and MatteMaraton. — [kikora.no](https://www.kikora.no/)
- VGS: «Dekker fagene 1P, 1T og 1P-Y, og har oppgavesamlinger for R1, 2P og S1.» Other claims: «umiddelbare tilbakemeldinger underveis på alt arbeid», level-differentiated learning paths, «Kikora Rapporter» showing class and student gaps, «Problemløserskolen», an adaptive training tool, GeoGebra, and «Eksamenstrening». — [Kikora VGS](https://www.kikora.no/vgs)
- Answer checking (third-party listing, not official, undated): «Kikora's unique math engine provides students with on-going, line by line feedback throughout their calculations, regardless of the strategy used. Kikora identifies the error in their calculation at the point that it occurs.» It also claims 25 000+ tasks for grade 5 to VGS, and that teachers see time per task and the method used. — [EduAppCenter](https://eduappcenter.com/apps/414)

**NDLA (ndla.no)**
- Course articles embed H5P interactive tasks. NDLA's licence UI labels them «This interactive task (H5P) is licensed». 1T has topic quizzes named «Hva kan du om …?» / «Kva kan du om …?» (e.g. potensfunksjoner, modellering, faktorisering), tagged «Interaktive oppgaver». — [NDLA 1T page, embedded UI strings](https://ndla.no/en/e/mathematics-1t/bokstavregning-og-likninger/7e2c809cf0); listing via search: [NDLA «Kva kan du om modellering?»](https://ndla.no/r/matematikk-1t/kva-kan-du-om-modellering/c3a556780a) (this URL returned 404 when fetched 2026-12-23)
- Newer native «Mine quizer» in Min NDLA: «Here you can create your own quizzes and share them with your students.» Question types: «Single answer» and «Multiple choice». Settings: «Random order of answer alternatives?», «Random order», «Random selection» of questions. Students: «you cannot create your own quizzes, only teachers have access to that.» Quizzes can also be steps in a learning path («Læringssti»). — [NDLA page, embedded UI strings](https://ndla.no/en/e/mathematics-1t/bokstavregning-og-likninger/7e2c809cf0)
- NDLA's footer has «Spør NDLA» / «Ask NDLA». — [NDLA page](https://ndla.no/en/e/mathematics-1t/bokstavregning-og-likninger/7e2c809cf0)
- NDLA is free and run by all counties: «NDLA er et samarbeid mellom alle fylkeskommunene i Norge.» — [NDLA page](https://ndla.no/en/e/mathematics-1t/bokstavregning-og-likninger/7e2c809cf0)

**Publishers' platforms**
- Gyldendal Smart Øving (Multi math, Explore English; used via Skolestudio). It is an «intelligent digital oppgavebok» with «adaptiv læring» that «automatisk gir hver elev utfordringer på deres nivå». Tasks come as a «kortstokk» of cards, with 3 attempts per task. If all are solved correctly on the first try, the system gives harder tasks. The back of each card has explanations, examples and «hjelpemidler tilknyttet læringsmålet». Students can «lagre oppgaven til senere» or send it to the teacher with a question. Points reward «flere riktige svar på rad». The «Motivasjonsrommet» shows a planet that grows with points and time against the weekly work goal, and teachers can lock it. Teachers see each student's learning goals and results, plus group results. — [Gyldendal: Smart Øving info til foresatte](https://www.gyldendal.no/artikler/smart-oving-informasjon-til-foresatte)
- Maximum (ungdomstrinn) also has «Maximum Smart Øving» via Skolestudio, and the book package includes an adaptive practice tool (per search summary). Smart Øving 1–7 is sold as an add-on that requires a matching Skolestudio Medium/Large licence. — [Gyldendal Maximum 9](https://www.gyldendal.no/ungdomsskole/matematikk/maximum-9-2-utg-grunnbok-smart-bok-9788205552913); [Gyldendal Skolestudio 1–7 Ekstra](https://beta.gyldendal.no/gyldendal-skolestudio-1-7-ekstra-9788205608634)
- kunnskap.no (grunnskole): «Alle oppgavene på min.kunnskap.no er selvrettende, og elevene får dermed umiddelbar respons». «Alt arbeid elevene gjør i innholdet resulterer i en læringsrapport.» Adaptation is teacher-driven, with no automatic adaptivity described. Page published 25.03.2024, updated 04.10.2024 (older). — [Bærum kommune: kunnskap.no](https://www.baerum.kommune.no/tjenester/skole/digitale-laremidler/kunnskap.no)
- Aschehoug: a heldigital «Matematikk 1T» exists on Aunivers (per search summary). No public source confirmed auto-correction or task formats. — [Bærum: Aschehoug univers](https://www.baerum.kommune.no/tjenester/skole/digitale-laremidler/aschehoug-univers/)
- Cappelen Damm: sinus.cappelendamm.no («Sinus | Matematikk vg1, vg2, vg3») is a client-side app with no readable content. Bærum describes «Skolen» from Cappelen Damm as a place for planning and running teaching with tasks per subject and grade (search summary). — [sinus.cappelendamm.no](https://sinus.cappelendamm.no/); [Bærum: Skolen fra Cappelen Damm](https://www.baerum.kommune.no/tjenester/skole/digitale-laremidler/skolen-fra-cappelen-damm/)

**Khan Academy**
- Khan Academy announced Norwegian availability: «Khan Academy is now available in both Turkish and Norwegian». Undated blog post. — [Khan Academy blog](https://blog.khanacademy.org/turkce-norsk-start-learning-today/)
- NTNU wiki, 2019 (older): many videos on the Norwegian version were translated or subtitled, but many were still in English. Teachers can follow progress and set deadlines. — [NTNU DigiMat wiki](https://www.ntnu.no/wiki/display/digimat/Khan+Academy)

**matematikk.net**
- Free, volunteer-run («dugnad», with voluntary Vipps donations). It offers «Eksamensoppgaver» for 8.–10. trinn, 1T, 1P, 2P, 2P-Y, S1, S2, R1, R2, plus «Eldre eksamenssett» (before 2006) and «Eksamensoppgaver og løsninger». Other content: Hellerud's open textbook «Lærebok i 1P 2P og 2P-Y», «Matematikkvideoer», a 2P calculator, and the Matteprat forum with VGS and university sections. No interactive or auto-checked tasks and no AI features are listed. — [matematikk.net Forside](http://www.matematikk.net/side/Forside)

**Udir**
- Example tasks («eksempeloppgaver») are published for math and show what Del 2 can look like under the new 2027 arrangement. The 10. trinn curriculum was adjusted for 2026–27, and example tasks are published for it too. — [Udir: Slik endrer vi eksamen](https://www.udir.no/eksamen-og-prover/eksamen/slik-endrer-vi-eksamen/)

**AI tutors and new practice products, 2025–2026**
- ASK (Tromsø, «Norges største nettskole»): «Alle elever i videregående skole i Norge får tilgang på KI-boten». Headline: «Tilbyr en «lærer i lomma» 24/7: – En liten revolusjon». Published 26.03.2026. Details are behind a paywall. — [Nordlys/Nord24](https://www.nord24.no/tilbyr-en-larer-i-lomma-24-7-en-liten-revolusjon/s/5-32-243550)
- Mattementoren (mattehjelpen.io): «Bestå matten — uten stress». Only 2P is live (MAT05-04). 1P, 1T, R1, S1 and 2T are «Kommer snart». It offers interactive tasks with «umiddelbar respons», step-by-step worked solutions per task, theory and examples before tasks, and an AI mentor «24/7». Free to try, full price not stated. Footer: «Bygget for norske videregående-elever · 2026». — [Mattementoren](https://mattehjelpen.io/index.html)
- Vestfold fylkeskommune pilot (December 2025): 57 at-risk 1P/1P-Y students and 10 teachers over two days. They used a «faglig tilpasset KI-assistent, bygget spesielt for matematikkfaget» as support, «ikke som fasitsvar». Teachers: «Elevene tok mer eierskap til læringsprosessen og spurte ofte assistenten før de spurte oss.» No measured outcomes. — [Vestfold fylkeskommune](https://vestfoldfylke.no/no/aktuelt/mer-motivasjon-i-matte-med-ki/)
- Microsoft Mattefremdrift (Math Progress, in Teams for Education, nb-NO docs): «Microsofts AI vil gi eksempler på problemer av ulik kompleksitet basert på kategorien og emnet som er valgt.» Multiple choice is the default. Teachers can switch any question to short answer with a virtual keyboard, and a calculator is available. Teachers can require photo or OneNote upload of the student's working. «De fleste Mattefremdrift-oppgaver karaktersettes automatisk», and some are flagged «Må gjennomgås». After grading, «AI vil også vise deg de riktige trinnene». Students can rate each question easy, just right or difficult. Teachers see the «most common misconceptions». — [Microsoft Support nb-NO](https://support.microsoft.com/nb-no/education/learning-accelerators/getting-started-with-math-progress)
- «Vitnemål Eksamensforberedelse»: an iPad quiz app for VGS exams, with hundreds of questions per subject «inspired by real exams», listed at USD 9.99 (per search summary, not fetched). — [App Store](https://apps.apple.com/us/app/-/id6753728548)
- Government context: a January 2026 report says AI tools are used in over 90% of VGS schools (per search summary). — [Regjeringen](https://www.regjeringen.no/no/aktuelt/bruk-av-ki-oker-i-skolen-kunnskapsministeren-varsler-grep/id3146819/)

### Inferences
- Only Kikora (step-by-step, line-by-line checking) and Microsoft Mattefremdrift (short answer) go beyond multiple choice at VGS level, and both are school-licensed. Every consumer competitor uses MCQ (realfagsportalen) or only videos and PDFs (Flipclass, matematikk.net).
- Free auto-checked VGS practice exists mainly as scattered NDLA H5P «Hva kan du om …?» sets and teacher-built MCQ quizzes. A free, structured, per-rule practice layer would be differentiated.
- Gyldendal Smart Øving is the best Norwegian model for adaptivity and gamification UX: card deck, 3 attempts, flip the card for an explanation, «lagre til senere», points for streaks, and a progress «planet». It is limited to grunnskole and school licences.

### Gaps
- Matemania: no live Norwegian product was found. The domain is dead or parked, so it may be defunct or renamed. Unverified.
- Publisher VGS platforms (Aschehoug Aunivers «Matematikk 1T», Cappelen Damm Sinus/Skolen, Gyldendal VGS titles) are behind login. Task formats, auto-checking and AI features could not be verified from public pages.
- ASK's KI-bot: math features, funding, and whether it gives practice tasks are behind a paywall and not verified.
- Khan Academy: current (2026) Norwegian coverage of exercises and whether they map to LK20 were not verified.
- The «Spør NDLA» function and the NDLA chatbot details were not verified (an unsourced search summary said it uses Microsoft language models).
- Smartøving (Multi) task input formats are not described publicly.

## 3. Answer entry and checking, wrong-answer handling, Del 1/Del 2 modes, random numbers, LK20 mapping

### Takeaway
Answer entry ranges from MCQ only (realfagsportalen, NDLA teacher quizzes) to short answer (Microsoft) to line-by-line algebra checking (Kikora). On a wrong answer, platforms either reveal a full solution (realfagsportalen), give retries with a flip-side explanation (Smart Øving, 3 attempts), or point to an AI chat. Realfagsportalen tags tasks «Del 1/Del 2», but no one offers a timed mock-exam mode in public material. **Critical 2027 change: Udir removes the computer from Del 2 in VGS math from spring 2027.** Del 2 will be answered by hand with a simple scientific calculator. Competitors' GeoGebra/CAS-centred «Del 2» practice is therefore becoming outdated. Random-number task generation was not found anywhere except Microsoft's AI-generated items.

### Cited Findings
- Realfagsportalen: option selection (`selectedOptionIds`), «Sjekk svar», wrong-answer text that points to the «løsningsforslag» and AI chat, a solution locked until answered, «Del 1 / Del 2» and «Lett / Middels / Vanskelig» badges, and practice in random order that can skip correctly answered items. — [realfagsportalen bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- Kikora: line-by-line feedback «regardless of the strategy used», which identifies the error «at the point that it occurs» (third-party listing). — [EduAppCenter](https://eduappcenter.com/apps/414)
- Smart Øving: 3 attempts, then a new task. The card flips to explanations and examples. First-try success raises the difficulty. — [Gyldendal](https://www.gyldendal.no/artikler/smart-oving-informasjon-til-foresatte)
- Microsoft Mattefremdrift: MCQ default, optional short answer with a virtual math keyboard, auto-grading with a «Må gjennomgås» fallback, AI-shown correct steps after grading, AI-generated items by topic and complexity. — [Microsoft Support nb-NO](https://support.microsoft.com/nb-no/education/learning-accelerators/getting-started-with-math-progress)
- NDLA teacher quizzes: single answer or multiple choice, random order and random subset of questions. — [NDLA embedded UI strings](https://ndla.no/en/e/mathematics-1t/bokstavregning-og-likninger/7e2c809cf0)
- **Udir exam changes (authoritative):** «Eksamen i matematikk, biologi 2, kjemi 2 og fysikk 2 vil fremdeles være todelt.» From spring 2027: «På del 2 fjernes datamaskin som et tillatt hjelpemiddel». Del 2 is answered by hand with own paper notes, printed aids and a simple scientific calculator. «Kalkulatoren bør kunne regne med kvadratrøtter, logaritmer, sinus, cosinus og tangens, og regne ut standardavvik.» Graphing calculators are banned, as are calculators that «kan løse likninger, er programmerbare eller kan kommunisere med andre enheter». Reason: «Endringen i hjelpemiddelordningen gjøres for å redusere risikoen for bruk av KI.» Also «fra våren 2027, innføres at det kan spørres etter å skrive programmer i R1 og S1.» — [Udir: Slik endrer vi eksamen](https://www.udir.no/eksamen-og-prover/eksamen/slik-endrer-vi-eksamen/)
- From spring 2026, passer and vinkelmåler are no longer allowed on Del 1 in all VGS math subjects. For 10. trinn: 5 hours total, Del 1 handed in within 2 hours (per search summary of a Statsforvalteren Agder presentation). — [Statsforvalteren Agder](https://www.statsforvalteren.no/siteassets/fm-agder/dokument-agder/barnehage-og-opplaring/presentasjon-eksamen---uten-videoinnspilling.pdf)
- Conflict: Flipclass R1 still describes Del 2 as «Alle hjelpemidler er tillatt, unntatt internett, kommunikasjonsverktøy og kunstig intelligens». That matches the current/2026 rules but contradicts Udir's 2027 rules. — [Flipclass R1](https://www.flipclass.no/kurs/107/matematikk-r1/) vs [Udir](https://www.udir.no/eksamen-og-prover/eksamen/slik-endrer-vi-eksamen/)
- Realfagsportalen still markets «spesielt fokus på effektiv bruk av digitale hjelpemidler som GeoGebra og Python». — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- LK20 mapping: Mattementoren cites the curriculum code «MAT05-04» for 2P. Realfagsportalen says courses «følger den nye læreplanen», but no per-kompetansemål tagging string was found in its bundle. Smart Øving ties tasks and reports to «læringsmålet» / learning goals. — [Mattementoren](https://mattehjelpen.io/index.html); [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js); [Gyldendal](https://www.gyldendal.no/artikler/smart-oving-informasjon-til-foresatte)

### Inferences
- From 2027, «Del 2» practice should mean hand calculation with a scientific calculator, not GeoGebra/CAS. A Pensumhjelp quiz with numeric answers that hide the calculator steps, and a Del 1 mode with no calculator at all, fits the new exam better than competitors' GeoGebra-heavy material. The «Python» angle stays relevant only for R1 and S1 programming questions.
- Numeric input with tolerance plus expression input with equivalence checking (e.g. via a CAS library) would beat realfagsportalen's MCQ-only format on fidelity to Del 1. Few consumer products offer it. Kikora does, but only through school licences.
- Parameterised tasks (random numbers per attempt) appear to be an open gap among Norwegian consumer platforms. They would also let the «siste 15 svar» mastery approach work without students memorising options.

### Gaps
- Whether NDLA's H5P math tasks use numeric input or only MCQ/drag-drop: the individual H5P pages could not be fetched (404).
- No public evidence that any competitor offers a timed mock-exam simulator for Del 1 + Del 2.
- Whether Kikora's VGS «Eksamenstrening» uses the step-by-step engine or plain tasks.
- The exact 2027 exam timing split for VGS math (hours per part) was not confirmed on Udir's page.

## 4. Pricing and business models

### Takeaway
Consumer pricing for Norwegian VGS math video and quiz courses runs from 295 kr per 30 days (Flipclass) to 299–449 kr/mnd (realfagsportalen), with 2 490 kr one-off (realfagsportalen) and 4 800 kr per half-year with a teacher (Flipclass, Lånekassen-approved). Both use free tasters. School engines charge per student per year (Kikora 120–150 kr/elev/år, minimum 7 500 kr per agreement) or sell inside publisher licence bundles. NDLA, matematikk.net and Udir are free. New AI tutors are free to try or free to all VGS students (ASK).

### Cited Findings
- Realfagsportalen: 449 kr/mnd with no binding, 349 kr/mnd with 3 months binding, 299 kr/mnd with 5 months binding, 2 490 kr «Enkeltkjøp (evig tilgang)». Free: 45 min video, 5 quizzes, 20 Newton questions, no registration. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)
- Flipclass R1: half-year course with a subject teacher for spring 2027 (11 Jan–1 Jul 2027) at kr 4 800. Video course kr 295 per 30 days with no binding. Single chapter kr 100 per 30 days, single topic from kr 35, single video kr 15. Free tasters with no card needed, and free Matte 8–10 and GeoGebra courses. — [Flipclass R1](https://www.flipclass.no/kurs/107/matematikk-r1/)
- Kikora: «Alle avtaler har en minstepris på 7 500,- ekskludert mva.» The Enkeltskole listings show 120 kr and 150 kr per student (the difference is not explained on the page). Municipality and county prices are by quote, with «Kurs og opplæring» included and «Rabatt på listeprisene» for counties. The licence covers Kikora, MatteMaraton and Hoderegningsdagene. — [Kikora lisens](https://www.kikora.no/lisens)
- Gyldendal Smart Øving 1–7 is an add-on that requires a matching Skolestudio Medium/Large licence. Not sold to parents according to the public pages. — [Gyldendal Skolestudio Ekstra](https://beta.gyldendal.no/gyldendal-skolestudio-1-7-ekstra-9788205608634); [Gyldendal foresatte](https://www.gyldendal.no/artikler/smart-oving-informasjon-til-foresatte)
- NDLA: free, owned by the counties. — [NDLA](https://ndla.no/en/e/mathematics-1t/bokstavregning-og-likninger/7e2c809cf0)
- matematikk.net: free, volunteer-run, with voluntary Vipps donations. — [matematikk.net](http://www.matematikk.net/side/Forside)
- Mattementoren: «koster ingenting å prøve». Full price not stated. — [Mattementoren](https://mattehjelpen.io/index.html)
- ASK KI-bot: access for all VGS students in Norway. Funding not visible. — [Nord24](https://www.nord24.no/tilbyr-en-larer-i-lomma-24-7-en-liten-revolusjon/s/5-32-243550)

### Inferences
- A free quiz layer on Pensumhjelp undercuts every paid consumer competitor on price. Monetisation can stay with Enkel Læring's tutoring, for example an upsell from a wrong-answer streak to «book a tutor». Realfagsportalen already does the reverse: a course site that upsells tutoring at 629–749 kr/t.
- Realfagsportalen's free tier is generous but capped (5 quizzes, 20 AI questions). An uncapped free practice layer is a clear marketing differentiator.

### Gaps
- Realfagsportalen school price, Kikora VGS-specific or home pricing, publisher licence prices, and Mattementoren's paid tier were not public or not found.

## 5. What students and teachers say

### Takeaway
Independent review evidence is thin and mostly old. Kikora has one negative student review (2022) and a UiO/Udir case study showing better learning than DragonBox but less engagement. County pilots report AI tutors raise motivation and ownership but need training so students learn rather than copy answers. No independent reviews of realfagsportalen, Flipclass or Mattementoren were found.

### Cited Findings
- Kikora: a single EdTech Impact student review rated 2/5 (January 2022), citing many technical issues. Per search summary. — [EdTech Impact: Kikora](https://edtechimpact.com/products/kikora/)
- UiO case study for Udir (ARK&APP), older: in an 8th-grade algebra class, 37 students used Kikora and 38 used DragonBox. Pre/post tests suggested Kikora students learned considerably more, but teacher and students found DragonBox far more engaging. Per search summary, PDF not fetched. — [UiO/Udir casestudie](https://integration.udir.no/globalassets/filer/tall-og-forskning/forskningsrapporter/casestudie-fra-uio-om-laremidler-og-arbeidsformer-i-matematikk.pdf)
- Vestfold AI pilot: student quote «jeg får mer motivasjon fordi jeg klarer mer». Teachers: students «spurte ofte assistenten før de spurte oss», but many students are used to getting answers, so good AI use needs training. — [Vestfold fylkeskommune](https://vestfoldfylke.no/no/aktuelt/mer-motivasjon-i-matte-med-ki/)
- Realfagsportalen self-published testimonials: «Jeg gikk fra 3 til 5 i matte på bare 2 måneder! Animasjonene gjorde alt så mye lettere å forstå.», «Veldig læringsrike videoer!». Not independent. — [bundle](https://www.realfagsportalen.no/assets/index-CXNoeguE.js)

### Inferences
- The Kikora vs DragonBox finding suggests that rigorous auto-checked step work raises learning but needs motivational wrapping, such as Smart Øving-style points and progress, to keep students engaged.
- Teacher feedback on AI tutors supports a «hint, not answer» design for Pensumhjelp's AI button in quiz mode.

### Gaps
- No App Store or Google Play ratings were retrieved for Kikora, Flipclass, realfagsportalen or Smart Øving. No Trustpilot or Reddit/Matteprat threads about these products were found within the tool budget.

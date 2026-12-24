# Learning-science evidence for online math practice (quizzes, exercises, exam training) for school and upper-secondary students

Scope note: researched 2026-12-23. I prefer meta-analyses and RCTs. Effect sizes are standardized mean differences (Hedges g or Cohen d) unless stated otherwise. "Secondary" means I could not open the primary paper and the number comes from a citing source or an abstract. Some primary PDFs (Adesope 2017, the Roschelle 2016 full text, VoxDev) returned HTTP 403, so those numbers come from secondary sources and are marked.

## 1. Retrieval practice / testing effect: effect sizes, math problem solving, multiple choice vs short answer

### Takeaway
Classroom quizzing improves learning by about half a standard deviation (g ≈ 0.50). The effect holds for mathematics and for problem-solving outcomes, though it is somewhat smaller there (g ≈ 0.43–0.45), and it is largest in middle and high school (g ≈ 0.60–0.66). Quiz format matters less than repeating the quiz, giving corrective feedback, and matching the quiz format to the exam format.

### Cited Findings
- Yang, Luo, Vadillo, Yu & Shanks (2021, Psychological Bulletin 147(4)) meta-analysed 222 independent classroom studies with 48,478 students. They found an overall classroom testing effect of g = 0.499 — [PubMed](https://www.pubmed.gov/33683913/); [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Heterogeneity is high (I² = 88%), so the average hides large variation between implementations — [PMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10950551)
- Yang 2021 by comparison condition: vs no/filler activity g = 0.610; vs fewer test questions g = 0.465; vs restudying g = 0.330; vs other elaborative strategies g = 0.095 (not significant, p = .062). Quizzing clearly beats rereading but is about equal to other active strategies — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 by subject: Mathematics/statistics g = 0.433, k = 27, 95% CI [0.193, 0.674]. Subject was not a significant moderator overall (QB = 13.6, p = .692) — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 by exam content type: Fact g = 0.524 (k = 337); Concept g = 0.644 (k = 91); Problem-solving g = 0.453 (k = 59, CI [0.309, 0.596]); Mixed g = 0.424 (k = 62). Testing therefore also helps knowledge application in problem solving — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 by school level: elementary g = 0.328 (k = 43); middle school g = 0.597 (k = 140); high school g = 0.655 (k = 49, CI [0.496, 0.815]); university g = 0.486 (k = 335). Level was not a significant moderator (p = .144) — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 by quiz format: Matching g = 0.913; Fill-in-the-blank g = 0.773; Short answer g = 0.638; Multiple choice g = 0.567; Cued recall g = 0.316; Free recall g = 0.238; mixed formats g = 0.336. The authors conclude that format does not significantly modulate the benefit — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 format matching: when the quiz format matches the final exam format, g = 0.531. When the formats are mismatched, g = 0.399. Both effects are significant, so the benefit transfers across formats, but matching is better — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 transfer: testing helps untested related material too (g = 0.321), but less than tested material (g = 0.512) — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 corrective feedback: quizzes with feedback g = 0.537 (k = 335), without feedback g = 0.374 (k = 142). The difference is significant (p = .004) — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 repetitions: one quiz occasion g = 0.444; two g = 0.601; three or more g = 0.642; unlimited g = 0.762. Each additional repetition adds about g = 0.083 in the meta-regression — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Yang 2021 found little risk of publication bias: the p-curve shows strong evidential value — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Adesope, Trevisan & Sundararajan (2017, Review of Educational Research 87(3)) pooled 118 articles, 272 effect sizes and 15,472 participants. Practice tests beat restudying and every other comparison condition — [WSU repository](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Rethinking-the-Use-of-Tests-A/99900601154801842)
- Adesope 2017, as quoted in Yang 2021 (secondary): practice testing vs restudying g = 0.51; multiple-choice practice tests g = 0.70; one test g = 0.70 vs more than one test g = 0.51. That last finding conflicts with Yang's classroom result that more repetitions help — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Rowland (2014), as quoted in Yang 2021 (secondary): testing with feedback g = 0.73 vs without g = 0.39. Recall tests (cued g = 0.72, free g = 0.82) beat recognition tests such as multiple choice (g = 0.36) in mostly laboratory studies. Adesope 2017 found the opposite for MC (g = 0.70), so the MC-vs-recall question is contested — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)

### Inferences
- For a Norwegian upper-secondary (VG1–VG3) audience, the high-school estimate (g ≈ 0.65) and the math estimate (g ≈ 0.43) are the most relevant anchors. A realistic planning figure for "quiz vs reread the rule page" is roughly 0.3–0.5 SD, before implementation losses.
- Open-response answers (numeric or expression input, short answer) match what students meet on the exam. Format matching gave about +0.13 g in Yang. So exam-style training should mainly use typed answers, with MC as a supporting format, not the main one.
- Repeated retrieval of the same rule across sessions is a cheap lever: about +0.2 g from one to three or more occasions. A quiz feature should resurface each rule several times, not test it once.
- Always show corrective feedback after an attempt (+0.16 g in Yang).

### Gaps
- I could not verify Adesope 2017's overall pooled g or its education-level breakdown, because the PDF was blocked (403). A commonly cited overall figure (g ≈ 0.61) is unverified here.
- Yang 2021 does not cross math with school level, so there is no direct estimate for "upper-secondary math quizzing".
- Few studies isolate retrieval practice for multi-step procedural math (for example solving quadratics) from interleaving and feedback.

## 2. Spacing and interleaving in math: effect sizes, scheduling, mixed exam-style sets

### Takeaway
Interleaving different problem types is one of the best-supported practice designs for school math. Classroom RCTs in grade 7 show d ≈ 0.8–1.05 on delayed, unannounced tests. The meta-analytic average for math is smaller (g = 0.34). Spacing practice over time also helps, and the best gap grows with how long the knowledge must be retained. Massed extra practice (overlearning) in one session adds nothing to long-term retention.

### Cited Findings
- Rohrer, Dedrick, Hartwig & Cheung (2020, J. Educational Psychology): cluster RCT in 54 grade-7 math classes (787 students, 5 schools, one Florida district). Students did interleaved or blocked assignments over 4 months. On an unannounced test at least one month later, scores were 61% vs 38%, d = 0.83, 95% CI [0.68, 0.97] — [IES grant summary](https://ies.ed.gov/funding/grantsearch/details.asp?ID=1790); [Rohrer et al. PDF](https://Www.Gwern.net/doc/psychology/spaced-repetition/2019-rohrer.pdf); [WWC review](https://ies.ed.gov/ncee/wwc/Study/88770)
- The WWC review of the Rohrer 2020 trial found it meets standards. It lists an improvement-index comparison of 62.17 vs 37.60 — [WWC review](https://ies.ed.gov/ncee/wwc/Study/88770)
- Teachers in Rohrer 2020 reported that interleaved assignments took longer than blocked ones, so the per-minute benefit may be smaller than d = 0.83 suggests (secondary) — [Matuschak notes](https://notes.andymatuschak.org/zRY97sYVywAXpocmqGiv6aL6TM7aA6ZK49Y2)
- Rohrer, Dedrick & Burgess (2014, Psychonomic Bulletin & Review): grade-7 classroom, n = 140, 9 weeks of practice, unannounced test 2 weeks later. Interleaved 72% vs blocked 38%, d = 1.05. The benefit held even when problem types were not superficially similar — [Springer](https://link.springer.com/article/10.3758/s13423-014-0588-3)
- Rohrer, Dedrick & Stershic (2015, J. Educational Psychology): 126 grade-7 students over 3 months in Tampa. Interleaved beat blocked practice on the immediate test (d = 0.42) and more on the delayed test (d = 0.79) — [IES/WWC listing](https://ies.ed.gov/ncee/WWC/Study/80702); [IES grant](https://ies.ed.gov/use-work/awards/interleaved-mathematics-practice)
- Brunmair & Richter (2019, Psychological Bulletin 145(11)) pooled 59 studies (238 effect sizes, 158 samples). Overall interleaving effect g = 0.42; for mathematical tasks g = 0.34 (small, significant). Interleaving helps most when the categories are hard to tell apart; for words, blocking was better (g = −0.39) — [PubMed](https://pubmed.ncbi.nlm.nih.gov/31556629/)
- Rohrer & Taylor (2007, Instructional Science 35): practice problems spread across sessions ("shuffled" format) gave much better performance one week later than the same problems massed in one session. Experiment 2 showed that mixing problem types beat blocking — [Springer DOI](https://doi.org/10.1007/S11251-007-9015-8)
- Rohrer & Taylor (2006, Applied Cognitive Psychology 20): six extra problems in the same session (overlearning) had no effect on test scores 1 or 4 weeks later, but distributed practice improved long-term retention — [USF repository](https://digitalcommons.usf.edu/psy_facpub/1770/)
- Cepeda, Vul, Rohrer, Wixted & Pashler (2008, Psychological Science), n > 1,350: the best gap between study sessions is about 20–40% of the retention interval for a 1-week test, falling to about 5–10% for a 1-year test. Gaps that are too long also hurt (the relation is non-monotonic) — [PubMed](https://pubmed.ncbi.nlm.nih.gov/19076480/)
- Interleaving helps partly because students must choose the strategy, not only run it. In blocked sets the problem type is given away by the chapter heading. The 2014 finding that the benefit holds for dissimilar problem types supports this account — [Springer](https://link.springer.com/article/10.3758/s13423-014-0588-3)

### Inferences
- The knowledge base is organized by rule (980 rules), which invites blocked practice ("10 tasks on rule X"). The evidence says the main practice and exam-training mode should be mixed sets drawn from several rules or topics, so the student must work out which rule applies. Exam tasks (eksamensoppgaver) are already interleaved by nature.
- Use blocked practice only for first exposure right after a worked example. Then move to mixed review.
- Scheduling rule of thumb from Cepeda, for students preparing for an exam weeks or months away: revisit a rule after a few days, then after one to three weeks. Do not stack many repetitions in one sitting.
- Warn students that interleaved practice feels harder and scores lower during practice. The gain shows up on the delayed test.

### Gaps
- The classroom interleaving RCTs are almost all grade 7 in the US (Rohrer's group). I found no RCT on upper-secondary or Norwegian students.
- I found no study that compares spacing schedules (for example SM-2 or FSRS-type algorithms) for procedural math problems, as opposed to facts.
- I could not retrieve the exact percentages in Rohrer & Taylor 2007.
- The IES practice guide «Organizing Instruction and Study to Improve Student Learning» (Pashler et al. 2007) was not fetched, so its recommendation levels are not cited here.

## 3. Worked examples, faded examples, expertise reversal, example–problem pairs

### Takeaway
Worked examples improve math performance by about g = 0.48 on average (Barbieri et al. 2023). Gradually removing solution steps (fading) helps novices move to independent problem solving. The benefit reverses as learners gain expertise: more knowledgeable students learn more from plain problem solving. Unexpectedly, adding self-explanation prompts to examples reduced the effect in the 2023 meta-analysis.

### Cited Findings
- Barbieri, Miller-Cotto, Clerjuste & Chawla (2023, Educational Psychology Review 35, art. 11): meta-analysis of experimental studies on worked examples and math performance. Average effect g = 0.48 (robust variance estimation). The effect was medium whether examples were used for initial skill acquisition or for practice — [Springer PDF](https://link.springer.com/content/pdf/10.1007/s10648-023-09745-1.pdf); [Kent State summary](https://oaks.kent.edu/hcri/meta-analysis-worked-examples-effect-mathematics-performance)
- Barbieri 2023 moderators: self-explanation prompts gave a negative moderating effect compared with worked examples without prompts. Correct examples alone gave larger effects than incorrect examples alone or mixed correct and incorrect examples — [Springer PDF](https://link.springer.com/content/pdf/10.1007/s10648-023-09745-1.pdf)
- A 2022 conference poster from the same team reported g = 0.43 (95% CI 0.31–0.55), probably an earlier analysis. Sources also disagree on the number of studies (55 vs 43) — [UD poster](https://www.cehd.udel.edu/wp-content/uploads/2022/02/Worked-Examples-Meta-Poster_022722_SC.pdf); [Learning and the Brain blog](https://learningandthebrain.com/blog/?p=7218)
- Backward fading: start with a full worked example, then remove the last step, then the last two, and so on. Studies in probability and statistics found positive effects (Atkinson, Renkl & Merrill 2003; Renkl et al. 2002, 2004) — [ASU paper](https://faculty.engineering.asu.edu/mre/wp-content/uploads/sites/31/2020/02/Exp_Rev_LI06.pdf)
- Expertise reversal (Kalyuga, Ayres, Chandler & Sweller 2003): guidance that helps novices adds needless load for more knowledgeable learners. Once learners have a reasonable amount of domain knowledge, problem solving tends to beat studying examples — [ASU paper](https://faculty.engineering.asu.edu/mre/wp-content/uploads/sites/31/2020/02/Exp_Rev_LI06.pdf); [Wikipedia](https://en.wikipedia.org/wiki/Expertise_reversal_effect)
- Salden, Aleven, Schwonke & Renkl (2010, Instructional Science) tested fading inside a Cognitive Tutor: adaptive fading, based on the student's own performance, was compared with fixed fading in tutored problem solving — [Heriot-Watt portal](https://researchportal.hw.ac.uk/en/publications/the-expertise-reversal-effect-and-worked-examples-in-tutored-prob/)
- A 2025 meta-analysis of K-12 intelligent tutoring systems found that worked-out examples were among the most important moderators of ITS effectiveness (MetaForest analysis) — [Leite et al. 2025, arXiv](https://arxiv.org/abs/2511.04997)

### Inferences
- Pensumhjelp already has worked examples for each rule. The cheapest high-value practice format is the example–problem pair: show the worked example, then give an isomorphic task with new numbers right after it.
- Make fading adaptive: a student who solves the paired task correctly gets fewer pre-filled steps next time, and a student who is already strong skips straight to full problems and exam tasks. This respects expertise reversal.
- Do not bolt generic "explain why" prompts onto every example. In Barbieri 2023 they reduced the worked-example benefit. If used, prompts should be short and targeted (see section 6).

### Gaps
- I could not open the full Barbieri 2023 paper to extract moderator effect sizes (for example the size of the self-explanation penalty, grade-level splits, or delayed vs immediate tests).
- I found no meta-analytic effect size specifically for faded vs full examples in school math. The fading evidence is a set of individual experiments, many with university students.
- Sweller's original worked-example studies and the example–problem-pair studies (for example Sweller & Cooper 1985) were not retrieved.

## 4. Feedback: immediate vs delayed, elaborated vs correctness-only, hints, «show solution», hint abuse and bottom-out hints

### Takeaway
Feedback has a medium average effect (d = 0.48), but the variation is huge and depends on how much information the feedback carries. In computer-based settings, elaborated feedback (explanations) beats correct-answer feedback, and that beats right/wrong only (g ≈ 0.49 vs 0.32 vs 0.05; secondary source). Hints help, but "gaming" (clicking through hints to the bottom-out answer) and asking for help before trying are reliably linked to poorer learning.

### Cited Findings
- Wisniewski, Zierer & Hattie (2020, Frontiers in Psychology): 435 studies, k = 994 effect sizes, N > 61,000. Random-effects average d = 0.48. Heterogeneity is significant, so feedback "cannot be understood as a single consistent form of treatment". Effects are larger the more information the feedback carries, and larger for cognitive and motor outcomes than for motivational and behavioral ones. Praise, punishment and rewards had low effects — [Frontiers](https://www.frontiersin.org/articles/10.3389/fpsyg.2019.03087/full)
- Van der Kleij, Feskens & Eggen (2015, Review of Educational Research 85(4)) meta-analysed item-based feedback in computer-based environments (40 studies, 70 effect sizes, range −0.78 to 2.29). Elaborated feedback (EF) was more effective than knowledge of results (KR) and knowledge of correct response (KCR), especially for higher-order outcomes. Effects were larger in mathematics than in social sciences, science and languages — [ACER record](https://people.acer.org/en/publications/effects-of-feedback-in-a-computer-based-learning-environment-on-s/)
- Van der Kleij 2015 pooled effects (secondary): EF 0.49, KCR 0.32, KR (correct/incorrect only) 0.05 — [Feedback research summary](https://djplaner.github.io/memex/sense/Learning/learning-research/research-feedback/)
- Van der Kleij 2015 timing (secondary): delayed feedback and primary/high-school samples were associated with smaller effects. Immediate feedback tended to be better for lower-order outcomes and delayed feedback for higher-order outcomes, but that interaction was not significant — [ACER record](https://people.acer.org/en/publications/effects-of-feedback-in-a-computer-based-learning-environment-on-s/)
- Classroom quizzing with corrective feedback g = 0.537 vs without g = 0.374 (Yang 2021) — [Yang et al. 2021 PDF](https://gwern.net/docs/spacedrepetition/2021-yang.pdf)
- Swart, Nielen & Sikkema-de Jong (2019), for learning from text: 104 contrasts, g+ = 0.35. Elaborated and KCR feedback beat KR when given right after the task. Computer-delivered feedback beat non-computer feedback — [Leiden repository](https://scholarlypublications.universiteitleiden.nl/access/item%3A2983255/view)
- Baker et al. (2004) defined "gaming the system" (for example, repeatedly asking for help until the tutor reveals the answer). In their classroom studies, no other off-task behavior was as strongly tied to reduced learning — [Baker et al. 2004](https://www.cs.cmu.edu/~rsbaker/BCK2004MLFinal.pdf); [Baker gaming research page](https://www.cs.cmu.edu/~rsbaker/gaming.html)
- Aleven & Koedinger linked help abuse to poorer learning in 2000. Seeking help before attempting a step is negatively correlated with learning. Interventions that add delays before hints can also hinder legitimate help-seeking — [Baker retrospective](https://learninganalytics.upenn.edu/ryanbaker/PSCS-gaming-v6.pdf)
- Bottom-out hints: one account says students partly learn from bottom-out hints as worked examples. A knowledge-tracing study with 50 algebra students found that hint type (high-level vs bottom-out) did not appear to change learning — [Baker retrospective](https://learninganalytics.upenn.edu/ryanbaker/PSCS-gaming-v6.pdf)
- An, Mehrvarz, Stamper & McLaren (LAK 2026): premature hint requests and superficial hint reading are consistently linked with poorer learning after controls. Cross-system comparisons depend on how hints are delivered — [LAK 2026 paper](https://www.cs.cmu.edu/afs/cs.cmu.edu/Web/People/bmclaren/pubs/AnEtAl-RevisitingTheHintButton-LAK2026.pdf)

### Inferences
- Right/wrong-only checking (KR) is close to useless as feedback (about 0.05). Each practice item needs at least the correct answer, and ideally a short explanation that links to the rule's worked example. Pensumhjelp's existing rule pages and worked examples are ready-made elaborated feedback.
- A «Vis løsning» (show solution) button should come after a real attempt, not before it. Asking for help before trying is the pattern most linked to poor learning.
- Use graded hints (strategy hint, then the next step, then the full solution). Treat the bottom-out step as a worked example: then serve a fresh isomorphic item, so the student must still solve one task unaided before the system counts the rule as practiced.
- Do not add hard hint delays. Detect rapid hint cascades instead (for example, several hints within a few seconds) and respond softly, such as "try the next step first".

### Gaps
- I did not retrieve Shute (2008, «Focus on Formative Feedback») directly, so its guidelines are not cited here.
- The Van der Kleij EF/KCR/KR numbers come from a secondary source. The full text was not accessible.
- I found no RCT that isolates the effect of a «show solution» button in school math.

## 5. Mastery learning and adaptive practice: ASSISTments, Cognitive Tutor/MATHia, ITS meta-analyses, mastery thresholds

### Takeaway
Online math homework with immediate feedback and hints (ASSISTments) raised grade-7 achievement by 0.18 SD in a large RCT, with the biggest gains for low achievers. Step-based tutors are about as effective as human tutors (d ≈ 0.76 vs 0.79), while answer-only systems give about 0.31. Recent K-12 estimates against standardized tests are more modest (g ≈ 0.27). The common "3 correct in a row" mastery rule is a crude heuristic.

### Cited Findings
- Roschelle, Feng, Murphy & Mason (2016, AERA Open): randomized field trial with 2,850 grade-7 students in 43 Maine schools, where every student has a laptop. ASSISTments gave timely feedback and hints on homework, plus reports to teachers. Teachers got 3 days of PD and 6 hours of coaching. Students with low prior achievement benefited most — [DOAJ/AERA Open](https://doaj.org/article/dc037532ddfe4002a568a5f14411e4f1)
- The ASSISTments effect was 0.18 ± 0.12 SD on the TerraNova math test after the second year (p < 0.01), about the 50th to the 58th percentile — [Evidence-Based Programs summary](https://evidencebasedprograms.org/document/assistments-evidence-summary-july-2024); [PR Newswire](https://prnewswire.com/news-releases/rigorous-sri-study-shows-online-mathematics-homework-program-developed-at-worcester-polytechnic-institute-increases-student-achievement-300349922.html)
- The WWC rated the ASSISTments trial "meets standards without reservations" (RCT with low attrition). Sources disagree on school counts: 43, 45 or 46 — [WWC](https://ies.ed.gov/ncee/wwc/Study/86375)
- VanLehn (2011, Educational Psychologist), effects vs no tutoring: answer-based computer tutoring d = 0.31 (165 comparisons); step-based ITS d = 0.76 (28 comparisons); human tutoring d = 0.79 (10 studies), not the commonly assumed 2.0. This is the "interaction plateau": finer-grained interaction helps up to the step level, then levels off — [ERIC](https://eric.ed.gov/?id=EJ946764); [VanLehn slides](https://quality.mit.edu/files/2012/01/Quality-Symposium-Kurt-VanLehn.pdf)
- Kulik & Fletcher (2016, Review of Educational Research 86(1)) analysed 50 controlled evaluations. The median ITS effect was 0.66 SD (50th to 75th percentile). Effects were small on standardized tests and depended on the control treatment and the quality of implementation — [SAGE abstract](https://journals.sagepub.com/doi/abs/10.3102/0034654315581420)
- Leite et al. (2025, arXiv preprint, not peer-reviewed): 18 studies, 77 effect sizes, 11 ITS, US K-12. Pooled g = 0.271. Effects were similar across elementary and middle school and for low achievers, and lower in rural schools. Key moderators were worked-out examples, intervention duration, control condition, outcome type and immediate measurement — [arXiv](https://arxiv.org/abs/2511.04997)
- Pane, Griffin, McCaffrey & Karam (2014, EEPA 36(2)) ran a large RCT of Cognitive Tutor Algebra I across 7 states. High schools showed a significant positive effect in the second year of implementation, compared with schools that kept textbook curricula — [RAND brief](https://www.rand.org/pubs/research_briefs/RB9746.html); [RAND publication](https://www.rand.org/pubs/external_publications/EP50410.html)
- ASSISTments Skill Builders define mastery as 3 consecutive correct answers. A daily limit message appears if a student does not reach 3 in a row within 10 problems — [ASSISTments Skill Builders](https://www.assistments.org/individual-resource/skillbuilders)
- One ASSISTments dataset: students needed 3–40 problems to master a Skill Builder, 8 on average — [PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC6310403)
- Niu, Bradley, Waltman & Ma (AIME-Con 2026) evaluated the consistency and robustness of the 3-in-a-row criterion against an adaptive model built from ASSISTments data. Its robustness is being questioned — [ACL Anthology](https://aclanthology.org/2026.aimecon-main.76/)
- Khan Academy's internal study (~350,000 students, grades 3–8, 2022–23): 30+ minutes a week is associated with about 20% greater-than-expected MAP Growth gains (reported effect .36). This is correlational, vendor-run, and ESSA Tier 3 evidence ("promising"). It is weak evidence — [Khan Academy annual report](https://2023-2024.annualreport.khanacademy.org/efficacy-results)
- Khan Academy cites an external RCT by Oreopoulos et al. (2024) with gains of .12–.22 SD for a year-long mastery intervention (secondary; I did not check the primary paper) — [Khan Academy blog](https://blog.khanacademy.org/multiple-studies-show-khan-academy-drives-learning-gains-evidence-for-our-platforms-effectiveness)

### Inferences
- The robust, realistic benchmark for a well-built practice tool used as homework is about +0.1 to +0.25 SD on standardized tests. Researcher-made tests show larger numbers (0.3–0.7).
- Effects concentrate in low achievers (ASSISTments), so feedback, hints and worked examples matter more than leaderboards for the students who need help most.
- A mastery signal per rule is reasonable, but "3 in a row" should be a starting heuristic, not a hard gate. Add spaced re-checks (section 2), because mastery measured within one session does not show retention.
- Teacher-facing reporting was part of the ASSISTments package. Pensumhjelp mainly serves students directly, so effects may be smaller without a teacher in the loop.

### Gaps
- I could not verify the size of the Cognitive Tutor high-school year-2 effect (often quoted as about 0.20 SD), nor recent MATHia RCT numbers.
- I could not extract the ASSISTments low-achiever subgroup effect size or the follow-up results from Murphy et al. (2020).
- I found no evidence comparing Bayesian knowledge tracing with N-consecutive-correct thresholds on long-term learning outcomes (as opposed to prediction accuracy).

## 6. Step-based vs answer-based checking, self-explanation prompts, error-based learning, confidence ratings

### Takeaway
Checking each step gives more than twice the effect of checking only the final answer (d 0.76 vs 0.31 in VanLehn's review). Self-explanation prompts help in general (64 studies, small to moderate effect), but they reduced the effect when added to math worked examples. "Find the error" tasks (erroneous examples) show delayed-test gains in middle-school math (d ≈ 0.33–0.62). Correct examples should still come first.

### Cited Findings
- Step-based tutoring d = 0.76 vs answer-based d = 0.31, both measured against no tutoring — [ERIC](https://eric.ed.gov/?id=EJ946764); [VanLehn slides](https://quality.mit.edu/files/2012/01/Quality-Symposium-Kurt-VanLehn.pdf)
- Bisra et al. (2018, Educational Psychology Review 30(3)): 64 studies, about 6,000 participants. Prompting self-explanation had a small to moderate effect on learning, with benefits across most school subjects — [BPS Research Digest](https://www.bps.org.uk/research-digest/self-explanation-powerful-learning-technique-according-meta-analysis-64-studies)
- Bisra 2018 by prompt type: interrogative prompts g = 0.56 (36 studies); imperative prompts g = 0.40 (12); pre-directed prompts g = 0.70 (8) — [TUM Clearing House table](https://www.clearinghouse.edu.tum.de/wp-content/uploads/2023/09/KR_25_ENG_Table.pdf)
- When self-explanation prompts were combined with worked examples in math, they had a negative moderating effect (Barbieri 2023) — [Springer PDF](https://link.springer.com/content/pdf/10.1007/s10648-023-09745-1.pdf)
- Erroneous examples for decimals in middle school (Adams, McLaren et al.): no difference from problem solving on the immediate posttest, but higher scores on a test one week later (d = .62) — [DFKI listing](https://dfki.de/web/forschung/projekte-publikationen/publikation/8598)
- Larger replication with 390 students: the delayed-test advantage held but was smaller (d = .33 on gain scores). Students were also better at judging whether their own answers were correct (d = .49). The problem-solving group liked its materials more, so satisfaction did not track learning — [McLaren AdaptErrEx literature](https://www.cs.cmu.edu/~bmclaren/projects/AdaptErrEx/literature.html); [IES AdaptErrEx award](https://ies.ed.gov/use-work/awards/adapterrex-exploring-learning-benefits-erroneous-examples-and-their-dynamic-adaptations-within)
- Booth, Lange, Koedinger & Newton (2013, Learning and Instruction 25) compared correct and incorrect example problems in algebra. Erroneous examples are defined as worked examples with at least one incorrect step. I did not verify the specific findings — [AdaptErrEx literature](https://www.cs.cmu.edu/~bmclaren/projects/AdaptErrEx/literature.html)
- Barbieri 2023: correct examples alone gave larger effects than incorrect examples alone or mixed sets — [Springer PDF](https://link.springer.com/content/pdf/10.1007/s10648-023-09745-1.pdf)
- Students who practiced with unrestricted GPT-4 were "overly optimistic about their learning capabilities" (Bastani et al.). This is relevant to calibration and confidence — [Knowledge at Wharton](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/)

### Inferences
- For multi-step algebra or calculus tasks, accept and check intermediate steps (or at least key checkpoints) where feasible. An answer-only box leaves most of the tutoring benefit unused. An LLM or CAS check of the student's written steps is one route to step-level feedback.
- «Finn feilen» (find the mistake) tasks fit well as a later-stage format, after a student has seen correct examples. They give delayed-retention and self-assessment gains but feel less satisfying. Introducing them too early or as the default may backfire.
- If self-explanation is used, use short, targeted prompts (for example "which rule did you use in step 2?" as a menu choice), not open "explain your reasoning" boxes after every example.

### Gaps
- I found no meta-analysis of confidence ratings or hypercorrection (for example Butterfield & Metcalfe) for school math practice. This remains unsourced here.
- I found no direct RCT comparing step-level and answer-level checking in the same modern web tool for upper-secondary math.
- I could not retrieve a meta-analytic effect size for erroneous examples in math.

## 7. AI tutors for practice (2023–2026): RCT evidence and design implications

### Takeaway
LLM tutors can help a lot when designed as guided tutors: Harvard physics 0.63 SD (up to 0.73–1.3 SD with quantile regression); Nigeria 0.31 SD overall. Unrestricted answer-giving chat harmed later exam performance by 17% in a ~1,000-student high-school math RCT (Bastani et al., PNAS 2025). The hint-first "GPT Tutor" design removed most of that harm but did not improve exam scores over the control group.

### Cited Findings
- Bastani et al. (2025, PNAS 122(26), e2422633122), "Generative AI without guardrails can harm learning": field experiment with nearly 1,000 high-school math students in Turkey. Arms: GPT Base (ChatGPT-4-like interface), GPT Tutor (hint-oriented, with teacher input, designed to guide with hints rather than give answers) and a control using textbook and notes — [IDEAS/RePEc](https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html); [Knowledge at Wharton](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/)
- Bastani 2025 results: during AI-assisted practice, GPT Base students did 48% better and GPT Tutor students 127% better than the control. On the exam without AI, GPT Base did 17% worse than the control and GPT Tutor did about the same as the control. Most GPT Base students asked for the correct answer — [Knowledge at Wharton](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/); [PsyPost](https://www.psypost.org/unrestricted-generative-ai-harms-high-school-math-learning-by-acting-as-a-crutch/)
- Kestin et al. (2025, Scientific Reports): crossover RCT in Harvard's introductory physics course (PS2, fall 2023), 194 analysed students. AI tutor at home vs in-class active learning. Median post-test 4.5 vs 3.5 (pre-test median 2.75). Regression effect 0.63 SD, an underestimate because of a ceiling effect; quantile regression gave 0.73–1.3 SD. Median time 49 minutes vs about 60 minutes in class, and time on task did not correlate with scores — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/)
- Kestin design: the system prompt encoded active-learning, cognitive-load and growth-mindset guidelines. The platform walked students step by step through each part of each problem, because the prompt alone could not reliably enforce this. Prompts contained step-by-step solutions written in advance by the instructor, to improve accuracy. Feedback was on demand and self-paced. The paper names "when to give answers vs prompt reflection" as an open question — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/)
- Kestin limitations: one institution, two instructors, two topics, Bloom levels understand to analyze — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/)
- De Simone et al. (2025, World Bank Policy Research WP 11125), "From Chalkboards to Chatbots": RCT in 9 public secondary schools in Edo State, Nigeria. A 6-week after-school program in which students worked in pairs with Microsoft Copilot (GPT-4), supervised by teachers, about 13 hours in total. Effect 0.31 SD on a combined test (English, AI knowledge, digital skills), 0.23 SD on English, and 0.21 SD intention-to-treat on the end-of-term exam. Equivalent to 1.5–2 years of business-as-usual schooling; it outperformed 80% of RCT-evaluated interventions in developing countries — [World Bank OKR](https://openknowledge.worldbank.org/entities/publication/15e1ff08-15ae-4f7a-b2a8-d146e6c113ee/full); [World Bank blog](https://blogs.worldbank.org/en/education/From-chalkboards-to-chatbots-Transforming-learning-in-Nigeria)
- The Nigeria authors say they cannot isolate the chatbot's effect from the package (structured prompts, curriculum alignment, teacher support, peer learning). The subject was English, not math — [World Bank OKR](https://openknowledge.worldbank.org/entities/publication/15e1ff08-15ae-4f7a-b2a8-d146e6c113ee/full)

### Inferences
- The one high-school math RCT (Bastani) says an AI assistant attached to practice must not hand out final answers on request. The effective pattern in all three studies is structured: pre-written correct solutions in the prompt (Kestin), step-by-step progression enforced by the platform rather than the prompt, and hint-first responses (Bastani's GPT Tutor).
- Pensumhjelp already has verified worked solutions for each rule and exam task. These can be injected into the AI prompt as ground truth, as Kestin did, to reduce hallucinated solutions.
- Expect practice-time scores to overstate learning when AI is available (Bastani: +48% or +127% in practice vs 0 or −17% on the exam). Measure mastery on attempts made without AI help.
- Even a guard-railed tutor only matched the control on exam scores in Bastani. Students also become overconfident, so independent retrieval without AI must still be part of the loop.

### Gaps
- I found no published RCT of an LLM tutor in Norwegian or Scandinavian schools.
- Bastani's number of sessions and its exact GPT Tutor prompt were not retrieved.
- No 2025–2026 meta-analysis of LLM tutors with RCT-only inclusion was found in this search.

## 8. Gamification (streaks, points, leaderboards): evidence and pitfalls for teenagers

### Takeaway
Gamification has small positive average effects on learning (g = 0.49 cognitive, 0.36 motivational, 0.25 behavioral; Sailer & Homner 2020). Only the cognitive effect was stable in high-rigor studies. A notable classroom experiment found that badges plus leaderboards lowered intrinsic motivation and final exam scores. Evidence on streaks specifically is thin.

### Cited Findings
- Sailer & Homner (2020, Educational Psychology Review 32(1)): cognitive outcomes g = .49, 95% CI [0.30, 0.69], k = 19, N = 1,686; motivational g = .36 [0.18, 0.54], k = 16, N = 2,246; behavioral g = .25 [0.04, 0.46], k = 9, N = 951 — [Springer](https://link.springer.com/article/10.1007/s10648-019-09498-w)
- Sailer & Homner 2020: the cognitive effect held in high-rigor studies, while motivational and behavioral effects were less stable. Game fiction and social interaction moderated behavioral effects. Combining competition with collaboration stood out for behavioral outcomes — [Springer](https://link.springer.com/article/10.1007/s10648-019-09498-w)
- Hanus & Fox (2015, Computers & Education 80, 152–161): semester-long classroom study with badges, a leaderboard and coins. Gamified students reported less intrinsic motivation, satisfaction and empowerment, and had lower final exam scores. The exam effect was mediated by lower intrinsic motivation — [Computers & Education DOI](https://doi.org/10.1016/j.compedu.2014.08.019)
- Mekler et al. (2015): points and leaderboards raised performance quantity but did not significantly change competence or intrinsic motivation, so the findings are mixed (secondary) — [Hanus & Fox catalog record and citing works](https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c408t-d82df39d2133f93d47d3d98f9c9aadee3039f9f89021367e6820fad79509cf9e3/Details?lng=en)
- Feedback meta-analysis: rewards and praise had low effects compared with informational feedback — [Wisniewski et al. 2020](https://www.frontiersin.org/articles/10.3389/fpsyg.2019.03087/full)
- In a small Norwegian case study, students found the game-like DragonBox far more engaging, but the less game-like Kikora gave a steeper learning curve and mathematical language (see section 9) — [Udir/UiO case study](https://integration.udir.no/globalassets/filer/tall-og-forskning/forskningsrapporter/casestudie-fra-uio-om-laremidler-og-arbeidsformer-i-matematikk.pdf)

### Inferences
- If gamification is added, keep it light and tied to learning behaviors that matter (spaced returns, mastery of rules), not raw volume. Points for volume reward easy blocked practice and hint-clicking.
- Public leaderboards are the riskiest element for teenagers (social comparison, lower intrinsic motivation per Hanus & Fox). Private progress (rules mastered, personal streak of study days) is the safer default.
- Gamification should come after the core practice loop (retrieval, interleaving, feedback, hints). Its average added value (~0.25–0.5 g, with unstable motivational effects) is no better than those core features.

### Gaps
- I found no rigorous study of streak mechanics (Duolingo-style) on learning outcomes for adolescents.
- Sailer & Homner do not report results for teenagers or for math as separate groups.

## 9. Norwegian context: Kikora, Udir/NIFU, PISA/TIMSS

### Takeaway
I found no large Norwegian effect study of digital math practice tools. The only Kikora evidence found is a small Udir-published UiO case study (75 students in grade 8, one school). In it, Kikora gave better algebra learning than DragonBox but was experienced as less engaging. Norway's TIMSS 2023 grade-9 math results were stable at a medium-high level.

### Cited Findings
- Udir-published UiO case study (ARK&APP project): 75 grade-8 students in algebra, 9 lessons. 37 used Kikora on computers and 38 used DragonBox on iPad. Pre/post tests showed a steeper learning curve for Kikora. Teacher and students found DragonBox much more engaging. Kikora gave students mathematical language; DragonBox did not give a standard problem-solving language. It is a small case study with one teacher at one school — [Udir/UiO case study](https://integration.udir.no/globalassets/filer/tall-og-forskning/forskningsrapporter/casestudie-fra-uio-om-laremidler-og-arbeidsformer-i-matematikk.pdf)
- TIMSS 2023 Norway: grade-9 math and science showed no significant change from 2019 to 2023 and no significant gender differences. The grade-9 level is medium-high and closer to the international average than grade 5 is. Sample: 6,324 students from 157 schools — [UiO TIMSS 2023 short report](https://udir.no/contentassets/7883a1137b2f41468e8cbe7a56cb3b3c/uio_2024_timss-2023-kortrapport.pdf)
- Statistics Norway (SSB, report 2020/07) ran a randomized trial of targeted math teaching for low-achieving students in Oslo. It is not a digital-tool study, but it is one of the few Norwegian RCTs in math — [SSB](https://www.ssb.no/utdanning/artikler-og-publikasjoner/malrettet-og-tilrettelagt-matematikkundervisning-for-elever-som-presterer-svakt-i-matematikk)

### Inferences
- With no Norwegian effect data, the design must rest on the international evidence above. The Kikora/DragonBox contrast matches the international pattern: tools that feel most engaging are not necessarily the ones that teach best, much like the erroneous-examples satisfaction result.
- Norwegian students are used to step-by-step answer entry in tools like Kikora. A practice feature that accepts intermediate steps fits that expectation.

### Gaps
- I found no NIFU or Udir evaluation of digital practice tools' effect on math achievement in VG1–VG3.
- I did not retrieve PISA or TIMSS questionnaire data on Norwegian students' homework habits, practice time or digital-tool use. The national TIMSS site (timss.no) and the PISA 2022 Norwegian report would be the places to look.
- The SSB Oslo RCT's effect sizes and design details were not extracted.

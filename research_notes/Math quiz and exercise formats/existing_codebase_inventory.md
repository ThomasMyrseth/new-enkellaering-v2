# Existing codebase inventory for a Pensumhjelp quiz / exercise feature

Scope: what the Enkel Læring repo already has that a quiz or exercise feature could build on. Read-only inventory, made on 2026-12-23 on branch `feature/pensum-videos` (it has uncommitted video changes; KB files had no uncommitted diff). All sources are repo paths, relative to the repo root `/Users/thomasmyrseth1/Desktop/Enkel Laering/webutvikling/googleCloud`. Counts come from running the project's own parser (`FileKnowledgeBase` in `server/pensum/infrastructure/file_knowledge_base.py`) over `server/knowledge_base/` with a read-only script.

## KB task content: how tasks are stored, and how many are machine-checkable

### Takeaway
The KB has 749 tasks (282 exam-style, 467 practice) with 1117 parts. Every part has a prompt, a hint and a worked solution, all as free Markdown+LaTeX. There is **no structured answer field**: the final answer sits inside the prose solution. A heuristic count puts about 73 % of parts (814 of 1117) as numeric, exact-expression or equation-solution answers, which could be machine-checked once someone extracts the answer. About 15 % are proof or explanation parts.

### Cited Findings
**Storage format (the contract)**
- KB layout is `server/knowledge_base/<fag>/<kapittel>/<tema>.md`. It has 13 subjects: 7-trinn, 8-trinn, 9-trinn, 10-trinn, 1p, 1p-y, 1t, 2p, 2p-y, s1, r1, s2, r2. — [docs/pensum-kb-format.md:9-17](docs/pensum-kb-format.md)
- A topic file must have exactly four sections in this order: `Regler`, `Nøkkelpunkter`, `Eksamensoppgaver`, `Øvingsoppgaver`. — [file_knowledge_base.py:24](server/pensum/infrastructure/file_knowledge_base.py), [:202-203](server/pensum/infrastructure/file_knowledge_base.py)
- Task format: a `### <id>: <tittel>` heading, then `- key: value` metadata, then parts `#### a)`, `#### b)` … Each part has prompt text, then `##### Hint`, then `##### Løsning`. Both are required and must not be empty. — [docs/pensum-kb-format.md:95-101](docs/pensum-kb-format.md); enforced at [file_knowledge_base.py:102-126](server/pensum/infrastructure/file_knowledge_base.py), especially lines 122-125.
- Task ids are `eksamen-N` / `oving-N`, unique within a chapter. — [docs/pensum-kb-format.md:98](docs/pensum-kb-format.md); dupes rejected at [file_knowledge_base.py:238-241](server/pensum/infrastructure/file_knowledge_base.py)
- Exam-task metadata, all required except `poeng`: `eksamen`, `dato`, `del` (1 or 2), `oppgave`, `poeng`, `pdf`, `side`, `løsningsforslag`. — [docs/pensum-kb-format.md:103-114](docs/pensum-kb-format.md); [file_knowledge_base.py:25](server/pensum/infrastructure/file_knowledge_base.py), [:130-145](server/pensum/infrastructure/file_knowledge_base.py)
- Exam tasks are rewritten with new numbers, never copied: «Rewrite, never copy. Change the numbers and functions, and keep the type of problem and the difficulty.» — [docs/pensum-kb-format.md:118](docs/pensum-kb-format.md)
- The only practice-task metadata is `nivå`: `lett`, `middels` or `vanskelig`. Every chapter needs ≥3 practice tasks and at least one of each level. — [docs/pensum-kb-format.md:121-127](docs/pensum-kb-format.md); [model.py:11](server/pensum/curriculum/model.py); [file_knowledge_base.py:147-149](server/pensum/infrastructure/file_knowledge_base.py)
- Domain value objects: `TaskPart(label, prompt_md, hint_md, solution_md)` and `Task(id, title, kind, level, source, parts)`. `ExamSource(exam, date, part, task, points, pdf_url, pdf_page, solution_url)`. None of them has an answer, answer-type or rule field. — [model.py:14-43](server/pensum/curriculum/model.py)
- Tasks belong to a **topic**, not to a rule. Rules are `RuleItem(id, label_md, video_url)`, parsed from the `- **Name**` bullets in `## Regler`. Nothing links a task to a rule id. — [model.py:46-65](server/pensum/curriculum/model.py); [file_knowledge_base.py:153-177](server/pensum/infrastructure/file_knowledge_base.py)
- Authors must check every final answer with sympy before committing, but only by hand. The answer is not stored in a form that sympy could re-check. — [docs/pensum-kb-format.md:129-137](docs/pensum-kb-format.md). `sympy` is not in `server/requirements.txt` (grep found no match).
- All math is LaTeX, with `\frac{}` (slash division is rejected) and decimal comma `0{,}8`. — [docs/pensum-kb-format.md:139-144](docs/pensum-kb-format.md)
- Golden example of the format: `server/knowledge_base/s2/integrasjon/`. — [docs/pensum-kb-format.md:5](docs/pensum-kb-format.md)

**Counts (parser run over the live KB, all 13 subjects `publisert: ja`)**

| | Total |
|---|---|
| Subjects / chapters / topics | 13 / 99 / 267 |
| Rules (`## Regler` bullets) | 980 |
| Interactive figures (`figurer/*.html`) | 26 |
| Exam-style tasks («Eksamensoppgaver») | 282 (Del 1: 154, Del 2: 128; 214 state `poeng`) |
| Practice tasks («Øvingsoppgaver») | 467 (lett 142, middels 200, vanskelig 125) |
| Task parts | 1117 |
| Multi-part tasks (≥2 parts) | 270 of 749 |
| Parts with a hint / with a solution | 1117 / 1117 (the parser requires both) |
| Parts whose solution has ≥2 display equations or ≥3 lines (heuristic for "step by step") | 479 |

Per subject (exam / practice / parts / rules): 7-trinn 0/43/54/59 · 8-trinn 0/47/76/65 · 9-trinn 0/39/54/75 · 10-trinn 22/41/90/78 · 1p 27/32/93/82 · 1p-y 0/39/45/83 · 1t 42/39/116/84 · 2p 39/33/102/79 · 2p-y 29/23/79/62 · s1 39/32/111/75 · r1 27/32/88/73 · r2 26/33/95/67 · s2 31/34/114/98. — counted with the parser above ([file_knowledge_base.py:293-315](server/pensum/infrastructure/file_knowledge_base.py))

**Heuristic answer-type classification of all 1117 parts.** It uses regexes on the prompt verbs and on the last math expression in the solution. It is rough, so treat it as an estimate:
- numeric (the last math ends in `= <number>` or `≈ <number>`, units allowed): 479 (43 %)
- exact expression (ends in `= <expression>` with letters, `\frac`, `\sqrt`, `\ln` …): 288 (26 %)
- proof or explanation (the prompt has «vis at», «forklar», «begrunn», «bevis», «drøft», «vurder», «hvorfor», «tolk» …): 173 (15 %)
- other or unclassified: 87 (8 %)
- equation solutions (`\vee`, `x_1`/`x_2`, «løs …»): 47 (4 %)
- digital tool named in the prompt (GeoGebra, CAS, regneark, Python, «digitalt verktøy»): 35 (3 %)
- draw or sketch: 8 (<1 %)

**Hand classification of 11 seeded-random tasks (17 parts), one per subject**
1. [7-trinn/regnerekkefolge/reglene-for-regnerekkefolge.md:130](server/knowledge_base/7-trinn/regnerekkefolge/reglene-for-regnerekkefolge.md), oving middels, «Finn feilen». Find the error and compute the right answer. Mixed: an explanation plus a numeric answer (12).
2. [9-trinn/formlikhet-og-kongruens/todimensjonale-figurer.md:146](server/knowledge_base/9-trinn/formlikhet-og-kongruens/todimensjonale-figurer.md), oving lett, area of a trapezium. Numeric with a unit (50 cm²).
3. [10-trinn/funksjoner/brokfunksjoner.md:101](server/knowledge_base/10-trinn/funksjoner/brokfunksjoner.md), oving lett, 2 parts. a) expression $f(x)=\frac{12000}{x}$ plus a numeric value 3000; b) numeric 8.
4. [1p/funksjoner/funksjoner-med-digitale-verktoy.md:117](server/knowledge_base/1p/funksjoner/funksjoner-med-digitale-verktoy.md), eksamen Del 2, 1P vår 2026, 3 parts. a) numeric 161,6; b) a minimum read from a graph or digital tool, ≈74 km/h and ≈158 g, so numeric with rounding tolerance; c) numeric ≈3168 g.
5. [1p-y/personlig-okonomi/lonn-og-trekk.md:115](server/knowledge_base/1p-y/personlig-okonomi/lonn-og-trekk.md), oving middels, payslip. Numeric 17 592 kr.
6. [1t/algebra/bevis.md:138](server/knowledge_base/1t/algebra/bevis.md), oving lett, «Finn et moteksempel». Proof or explanation; many answers are correct (any $0<x<1$).
7. [2p/geometri/areal-og-volum.md:197](server/knowledge_base/2p/geometri/areal-og-volum.md), eksamen Del 1, 2P vår 2025. A comparison («which has the larger area / perimeter»), so a choice between two options with numeric working.
8. [s1/grenseverdier-og-kontinuitet/grenseverdier.md:157](server/knowledge_base/s1/grenseverdier-og-kontinuitet/grenseverdier.md), eksamen Del 1, S1 vår 2023. A limit with exact value $\frac{9}{2}$.
9. [r1/grenseverdier-og-kontinuitet/kontinuitet-og-deriverbarhet.md:152](server/knowledge_base/r1/grenseverdier-og-kontinuitet/kontinuitet-og-deriverbarhet.md), oving lett. Is $|x-2|$ continuous / differentiable at 2? Two yes/no answers plus a reason.
10. [r2/bevis/direkte-bevis-og-moteksempel.md:101](server/knowledge_base/r2/bevis/direkte-bevis-og-moteksempel.md), eksamen Del 1, R2 vår 2026, 2 parts. a) explain why a student's argument is invalid; b) a vector proof. Both are proof or explanation.
11. [s2/rekker/sparing-og-lan.md:173](server/knowledge_base/s2/rekker/sparing-og-lan.md), eksamen Del 2, S2 høst 2023, 3 parts. a) «Vis at … ≈ 500 590» (show a given value); b) numeric 35 000; c) numeric via CAS, $h\approx 791{,}5$.

Sample tally over the 17 parts: numeric only 8; numeric with an expression 1; exact value 1; explanation plus numeric 1; yes/no or choice 2; proof or explanation 4.

### Inferences
- A numeric or exact-answer check could cover most parts in grunnskole, 1P, 1P-Y and 2P, where the heuristic numeric share is highest (for example 1p 53 of 93 parts, 1p-y 33 of 45). R1, R2 and S2 have more exact-expression and proof parts.
- Machine checking needs a new structured field per part (for example `##### Svar` or a `- svar:` line, an answer type, and a tolerance or unit). The parser and validator would have to accept it ([file_knowledge_base.py:122](server/pensum/infrastructure/file_knowledge_base.py) requires exactly Hint then Løsning today), and `docs/pensum-kb-format.md` would need updating. The answers could be extracted semi-automatically from the last line of each solution and then verified with sympy, which the authoring rules already require.
- Del 2 tasks often expect GeoGebra or CAS answers with rounding (sample tasks 4 and 11), so a checker needs tolerances. Del 1 tasks are better for exact answers.
- The 173 proof or explanation parts and the 2 «finn feilen» or comparison-style parts are candidates for AI-graded free text, or for self-assessment («Jeg fikk det til / ikke») against the existing solution.
- Hints are already there for every part, so hint-first flows cost no new content.
- Because tasks are not linked to rules, a per-rule quiz (or «se video for denne regelen» after a wrong answer) needs a task→rule mapping, or must work at topic level.

### Gaps
- No exact count of machine-checkable answers is possible without an answer field. The 814 figure is a regex heuristic, and only 17 parts were checked by hand.
- I did not count how many prompts already list answer options (multiple choice). None of the 17 sampled parts did.
- The "step by step" count (479) is a crude line or equation heuristic. By the format rules, every part has a worked solution.

## Existing task UI

### Takeaway
The task page shows each part with «Vis hint» / «Vis løsning» collapsibles, rendered with react-markdown, remark-math and rehype-katex. The app has **no answer input and no answer checking anywhere**. Chapter and topic overviews show task cards with an inline «Vis løsning» (practice tasks only) and a «Send til chat» button for logged-in users.

### Cited Findings
- Route: `app/pensum/[fag]/[kapittel]/[tema]/oppgave/[id]/page.tsx` is a server component. It fetches the task, sets SEO metadata («Oppgave med hint og løsning …»), renders `<TaskView>` and lists the chapter's other exam tasks. — [page.tsx:11-66](enkellaering_ui/app/pensum/[fag]/[kapittel]/[tema]/oppgave/[id]/page.tsx)
- `TaskView` renders a Del or level badge, the points, the title, a `SourceBox` for exam tasks, one `PartView` per part, and two buttons: «Del oppgave» (copy link) and «Spør i chatten om denne». The chat button is a plain link to the chapter page; it does not pass the task to the chat. — [TaskView.tsx:11-44](enkellaering_ui/components/pensum/TaskView.tsx), especially lines 37-40.
- `PartView` shows the prompt via `<Markdown>`, then a `Reveal` collapsible for the hint and one for the solution (local `useState`, shadcn `Collapsible`). — [TaskBits.tsx:79-116](enkellaering_ui/components/pensum/TaskBits.tsx)
- `PartBadge` labels exam tasks «Del 1 · uten hjelpemidler» or «Del 2 · med hjelpemidler». `LevelBadge` uses green, amber or rose for lett, middels or vanskelig. — [TaskBits.tsx:15-41](enkellaering_ui/components/pensum/TaskBits.tsx)
- `SourceBox` says the task is rewritten and links the original PDF and the løsningsforslag. — [TaskBits.tsx:56-77](enkellaering_ui/components/pensum/TaskBits.tsx)
- `TaskCard` (used in chapter and topic overviews) lazy-loads the parts with `pensumApi.task(ref)` and offers «Vis løsning» only for `kind === "oving"`. «Send til chat» shows only when the parent passes `onSendToChat`. — [TaskBits.tsx:118-196](enkellaering_ui/components/pensum/TaskBits.tsx), lines 170-174 and 178-182.
- On the public chapter page, «Send til chat» is wired only when logged in. It pre-fills the chat with «Hjelp meg med oppgaven «<title>».». — [PublicChapterView.tsx:18-32](enkellaering_ui/components/pensum/PublicChapterView.tsx)
- KaTeX: `Markdown.tsx` imports `react-markdown`, `remark-gfm`, `remark-math`, `rehype-katex` and `katex/dist/katex.min.css`. `normalizeMath` converts `\(…\)` / `\[…\]` to `$`/`$$` and puts `$$` fences on their own lines. Display math scrolls sideways (`overflow-x-auto`). It also renders `kb:` links as internal Next links. — [Markdown.tsx:1-90](enkellaering_ui/components/pensum/Markdown.tsx)
- Frontend math dependencies are `katex ^0.16.47`, `react-markdown ^10.1.0`, `rehype-katex ^7`, `remark-math ^6` and `next ^16.0.7`. There is no math-input or CAS library (grep for mathlive, mathjs, nerdamer, compute-engine found none). — [enkellaering_ui/package.json](enkellaering_ui/package.json)
- A grep for `check_answer|checkAnswer|is_correct|answer_check` in `server/pensum`, `server/server_routes`, `enkellaering_ui/components` and `enkellaering_ui/app` found no answer-checking code.
- The public task API returns every part **including `hint_md` and `solution_md`** to anonymous clients, with a public Cache-Control header. — [server_routes/pensum.py:186-204](server/server_routes/pensum.py), [:102-106](server/server_routes/pensum.py). Chapter and topic payloads carry only `preview_md` (the first part's prompt) and `part_count`. — [server_routes/pensum.py:64-75](server/server_routes/pensum.py)

### Inferences
- A quiz can reuse `PartView`, `Markdown`, the badges and `SourceBox` as they are, and add an answer box between the prompt and the hint.
- If the answer key goes into the KB, the public task endpoint would ship it to the client next to the solution. That is fine for practice, since the solution is public anyway. A graded or recorded quiz should check answers server-side, or at least keep the key out of a separate quiz payload.
- Answer entry for exact expressions needs either a typed LaTeX or ASCII input with server-side sympy parsing, or a new math-input dependency. Neither exists today.

### Gaps
- I did not run the UI, so the rendering and mobile behaviour were not seen live.

## The existing `/quiz` page and Quiz model

### Takeaway
`/quiz` is the **teacher qualification test**: timed multiple-choice questions that admins create, client-side grading, and results stored per teacher. Its schema (one correct option per question, `quiz_results.user_id` with a foreign key to `teachers`) and its trust model (the client reports its own score) do not fit student pensum quizzes. At most the timed MC UI pattern could be borrowed.

### Cited Findings
- Models: `Quiz(quiz_id, title, image_url, pass_threshold, created_at, number_of_questions, content)`; `Question(question_id, quiz_id, question, answer_options [text, "JSON or delimited string"], correct_option int, image_url, time_limit)`; `QuizResult(attempt_id, user_id, quiz_id, passed, number_of_corrects, number_of_questions, created_at)`. `QuizResult.user_id` has a foreign key to `teachers.user_id`, with the table comment «Quiz attempt results for teachers (qualifications)». — [server/db/models/quiz.py:20-80](server/db/models/quiz.py), lines 63 and 68.
- Purpose: teacher onboarding emails say «bestå quizzene i dine fag» and «Thomas og Karoline bruker quizresultatene dine til å vurdere hvilke elever som skal få deg som lærer». — [server/server_routes/email.py:213](server/server_routes/email.py), [:763-766](server/server_routes/email.py)
- The UI says «Velg hvilken test du skal ta … Hvert spørsmål er tidsbegrenset.» — [app/quiz/quizPageComponent.tsx:46-59](enkellaering_ui/app/quiz/quizPageComponent.tsx)
- Grading is client-side: `onSubmitAnswer(selectedOption === correctOption)`. Then `POST /submit-quiz` sends `number_of_corrects` and `passed_quiz`. — [app/quiz/quiz.tsx:36](enkellaering_ui/app/quiz/quiz.tsx), [:159-168](enkellaering_ui/app/quiz/quiz.tsx). The question type sent to the client includes `correct_option`. — [app/quiz/types.tsx:2-10](enkellaering_ui/app/quiz/types.tsx)
- `/get-quiz` has no authentication and returns the whole quiz with the correct options. `/submit-quiz` (token required) stores whatever score the client sends. Create and delete are admin-only. — [server/server_routes/quiz.py:61-97](server/server_routes/quiz.py), [:111-115](server/server_routes/quiz.py), [:186-190](server/server_routes/quiz.py); `insert_quiz_result` at [server/db/inserts.py:173-187](server/db/inserts.py)
- An admin builder exists: `app/admin/quiz/makeQuiz.tsx`, `app/admin/quiz/deleteQuizzes.tsx`, and `app/quiz/make-quiz/[quiz_id]/newQuestionForm.tsx`, which uploads question images. — file listing of `enkellaering_ui/app/quiz/` and grep of `enkellaering_ui/app/admin/quiz/`

### Inferences
- The teacher quiz shouldn't be reused for students. The FK, the cheatable client-side scoring, the plain-text-only MC (no KaTeX in `quiz.tsx`) and the admin-authored content all point to a separate model built on KB task refs.
- The pattern worth borrowing is a timed one-question-at-a-time MC flow. A KB-backed student quiz would take its content from the KB, not from admin forms.

### Gaps
- I did not check whether `quiz.tsx` renders question text through `Markdown` or KaTeX. The grep showed plain props and an `Image`.

## The AI assistant pipeline (PensumAssistant, PensumAiButton, ContinueSharedChat, LessonPensumPicker, server routes)

### Takeaway
Pensumhjelp chat is a hexagonal `ChatService` that calls PydanticAI on the OpenAI Responses API. The model is `gpt-6.2-sol` by default, with medium reasoning effort. The model has three KB tools (search, read, list). Only active teachers or students can chat. Cost is bounded by per-user hourly and site-wide daily caps plus per-answer token limits. The student prompt already says to give hints before full solutions. Nothing yet grades an answer. A "check my answer" or "give me a hint" feature fits as a new use case behind the same `AssistantModel` port and quota.

### Cited Findings
- Routes (blueprint prefix `/pensum`). Public: `GET /catalog`, `/kb/<s>/<c>`, `/kb/<s>/<c>/<t>`, `/kb/<s>/<c>/<t>/tasks/<id>`, `/figures/…html`, `/shared/<token>`. Token required: `GET|POST /chats`, `GET|DELETE /chats/<id>`, `POST /chats/<id>/messages`, `POST|DELETE /chats/<id>/share`, `POST /shared/<token>/copy`. — [server/server_routes/pensum.py:124-348](server/server_routes/pensum.py); blueprint registered at [server/app.py:73,90](server/app.py)
- Composition root: `PydanticAIAssistant(model_name=os.getenv("OPENAI_MODEL", "gpt-6.2-sol"), reasoning_effort=os.getenv("OPENAI_REASONING_EFFORT", "medium"))`; `ChatQuotaPolicy(hourly_per_user=PENSUM_CHAT_HOURLY_CAP default 30, daily_total=PENSUM_CHAT_DAILY_CAP default 2000)`. — [server/pensum/container.py:29-50](server/pensum/container.py)
- Per-answer cap: `UsageLimits(request_limit=6, total_tokens_limit=60_000)`. `openai_store=False` («don't keep students' chats at OpenAI»). — [server/pensum/infrastructure/pydantic_ai_assistant.py:18](server/pensum/infrastructure/pydantic_ai_assistant.py), [:70-73](server/pensum/infrastructure/pydantic_ai_assistant.py)
- Message rules: at most 2000 characters, 20-message history window; the quota is checked before the model call. — [server/pensum/tutoring/domain/policies.py:9-33](server/pensum/tutoring/domain/policies.py); [use_cases.py:108-159](server/pensum/tutoring/application/use_cases.py), quota at lines 114-117. A failed model run still records a 0-token usage row. — [use_cases.py:140-143](server/pensum/tutoring/application/use_cases.py)
- Ports: `AssistantModel.answer(AssistantRequest, KnowledgeTools) -> AssistantReply`; `AssistantRequest(role, subject_name, stage, chapter_context_md, history, question)`; `UsageLedger` (append-only, «deleting a chat can't reset the quota»); `UserDirectory.role_of`. — [server/pensum/tutoring/application/ports.py:15-53](server/pensum/tutoring/application/ports.py)
- Tools exposed to the model: `search_kb`, `read_doc` («a task or figure ref returns its topic or chapter», so the model sees the full topic with solutions) and `list_curriculum`. kb: links in answers become attachment cards, at most 6. — [server/pensum/tutoring/application/knowledge_tools.py:14-50](server/pensum/tutoring/application/knowledge_tools.py); tool wrappers at [pydantic_ai_assistant.py:35-52](server/pensum/infrastructure/pydantic_ai_assistant.py)
- Prompt (bokmål): KB is the source of truth for pensum; all math in LaTeX with `\frac` and decimal comma; «Vis utregningen steg for steg. Kontroller svaret før du gir det.»; «Be aldri om, og gjenta aldri, navn eller andre personopplysninger.». Student role line: «Gi hint før du gir hele løsningen når eleven jobber med en oppgave.». Teacher role line: lesson planning. — [server/pensum/tutoring/application/prompts.py:8-26](server/pensum/tutoring/application/prompts.py)
- Every request carries the chapter context (aims, rules, key points, task list) as `chapter_context_md`. — [use_cases.py:119-124](server/pensum/tutoring/application/use_cases.py); [ports.py:38](server/pensum/tutoring/application/ports.py)
- Chats belong to a subject and chapter (`start_chat(user_id, subject_id, chapter_id)`), and the chapter must exist. — [use_cases.py:88-94](server/pensum/tutoring/application/use_cases.py)
- Frontend entry points:
  - `PensumAssistant` is on student Min side AI (`app/min-side/ai/page.tsx`). It has a chapter picker, `ChapterOverview` with «Send til chat», and `ChatPanel`. It also finishes a pending «Fortsett i egen chat» copy after login. — [components/pensum/PensumAssistant.tsx:58-64,94,142](enkellaering_ui/components/pensum/PensumAssistant.tsx)
  - `PensumAiButton` is imported on `app/min-side/page.tsx:14` and `app/min-side-laerer/page.tsx:29`.
  - `ContinueSharedChat` is on `app/pensum/delt/[token]/page.tsx:5`.
  - `LessonPensumPicker` is on `app/min-side-laerer/addNewClass.tsx:24`. Teachers tick rules for a lesson there.
  - The public chapter page shows `ChatPanel` only when logged in, and otherwise links «Logg inn som elev» / «Logg inn som lærer». — [PublicChapterView.tsx:18-56](enkellaering_ui/components/pensum/PublicChapterView.tsx)
- Client API: `pensumApi` in `enkellaering_ui/lib/pensum.ts` sends `Authorization: Bearer <localStorage token>`. — [lib/pensum.ts:49-71](enkellaering_ui/lib/pensum.ts)
- Related TODOs: no SSE streaming yet (TODO.md:26). The quota is check-then-act, so parallel sends can pass the cap (TODO.md:29). There is no cap on creating or copying chats (TODO.md:30). The assistant reads `body_md`, not the frontmatter, so it doesn't know about rule videos (TODO.md:60). — [TODO.md:26-30,60](TODO.md)

### Inferences
- AI answer checking (for proof or explanation parts and free-text answers) would mean a new use case, for example `CheckAnswer(task_ref, part_label, student_answer)`. It would send the part's prompt, solution and the student's answer to the same `AssistantModel` port (or a sibling port with structured output), and count against `UsageLedger` and `ChatQuotaPolicy`. Each check would cost about one chat answer, so with the default caps a student gets at most 30 AI checks per hour across chat and quiz combined.
- Hints need no AI: every part already has `hint_md`. AI could add a "second hint" or explain why a specific wrong answer is wrong.
- The deterministic numeric and exact checks (about 73 % of parts by heuristic) cost nothing per attempt. The AI path is mainly worth it for the about 15 % proof or explanation parts.

### Gaps
- I did not read `ChatPanel.tsx`, `PensumAiButton.tsx` or `LessonPensumPicker.tsx` in full, only their imports and call sites.
- No figures on OpenAI cost per answer were found in the repo. Tokens are stored per message (`pensum_chat_messages.input_tokens` / `output_tokens`) and per usage row.

## Auth and accounts

### Takeaway
Login goes through a Firebase ID token, which the backend exchanges for its own 1-hour HS256 JWT stored in `localStorage`. The role is not in the token: it is looked up per request (an active teacher wins over an active student). A "student" row is a **tutoring customer** registered with parent details. There is no free self-serve student account type and no paywall or subscription code. Anonymous users can read all KB pages, hints and solutions, but cannot chat.

### Cited Findings
- JWT: `generate_token` sets `exp` to now + 1 h, HS256. `token_required` reads `Authorization: Bearer …`. The full token is written to the logs, which is an open TODO. — [server/server_routes/config.py:13-57](server/server_routes/config.py); [TODO.md:10](TODO.md)
- `/signup`, `/signup-teacher`, `/login` and `/login-teacher` verify a Firebase ID token (`auth.verify_id_token`). `/signup` inserts a `Student`. — [server/server_routes/authentication.py:24-60](server/server_routes/authentication.py), [:150-178](server/server_routes/authentication.py)
- `Student` columns: parent first and last name, email and phone; student first and last name and phone; address and postal code; main subjects; physical tutoring; est. hours per week; status (`'active'`, `'inactive'`, `'frozen'`; default `'active'`); notes; discount. — [server/db/models/student.py:9-39](server/db/models/student.py). The signup form collects the parent fields (`firstname_parent` at [app/signup/…:118](enkellaering_ui/app/signup)).
- Role resolution: an active teacher, else an active student, else `None`, which means no chat (`NotAllowed`). — [server/pensum/infrastructure/user_directory.py:14-29](server/pensum/infrastructure/user_directory.py); [use_cases.py:73-77](server/pensum/tutoring/application/use_cases.py)
- Free help without an account: `/gratis-hjelp` uses an anonymous `HelpQueue` (student_name, subject, student_email, student_phone, description) and `HelpSession` (teacher, zoom_link, times). The queue id is kept in `localStorage`. — [server/db/models/help.py:21-94](server/db/models/help.py); [app/gratis-hjelp/page.tsx:18-96](enkellaering_ui/app/gratis-hjelp/page.tsx)
- Shared chats: anyone with the link can read a chat if its owner is still an active **teacher**. Reading never shows the owner's id or name. — [use_cases.py:29-37,173-182](server/pensum/tutoring/application/use_cases.py)
- Privacy page, section 5 «Pensumhjelp (KI-assistent)»: questions and answers are stored against the account until the chat is deleted; the question count is stored; question, recent messages and KB content go to OpenAI, without name or email; «Ikke skriv navn eller andre personopplysninger i chatten». Data is stored at Supabase in London. — [app/privacy/page.tsx:60,71-84](enkellaering_ui/app/privacy/page.tsx)
- The OpenAI DPA is not signed yet («before launch»). — [TODO.md:38](TODO.md)
- Owners who are no longer active can still list, delete and unshare their chats (privacy page section 5). — [use_cases.py:96-106](server/pensum/tutoring/application/use_cases.py)
- No Stripe, subscription, «abonnement», paywall or Vipps code was found in `server/server_routes`. The UI hits for the same grep (which also matched «betal») are in admin, revenue, bestill and terms pages, which I did not inspect.

### Inferences
- A quiz open to anonymous users fits the current public-KB, SEO-first model ([TODO.md:28](TODO.md) accepts public KB pages for SEO). Progress could stay in `localStorage` for anonymous users. Saving progress server-side needs an account. Today only paying tutoring families and teachers have one, so a free student tier would need a new signup path and role, plus a GDPR review for minors.
- Any server-stored quiz attempts are personal data about (often minor) students. They would need a privacy-page section like section 5, owner deletion, and no free-text personal data sent to OpenAI.

### Gaps
- I found no age gate or parental-consent wording on the privacy page. A grep for «13 år», «samtykke», «foresatt», «barn» found nothing relevant. I did not check the terms page or the signup flow for age handling.
- I did not check whether one Firebase account can be a parent with several children. The `Student` row is one row per `user_id` with one student name.

## Data storage options and existing progress tracking

### Takeaway
New pensum tables should follow the `pensum_*` pattern: SQLAlchemy over `POSTGRES_URL`, an Alembic migration with an explicit `service_role` grant (CLAUDE.md), and hexagonal repository ports. The only "progress" data today is the teacher's per-lesson rule checklist (`classes.pensum` JSONB). It is keyed by `subject_id/chapter_id/topic_id/rule_id` and already shown to students, parents and teachers. That gives a ready key and display pattern for quiz mastery.

### Cited Findings
- CLAUDE.md rule: since 2026-10-30, new `public` tables get no Data API grant automatically. Migrations that create a table must run `grant select, insert, update, delete on public.<table> to service_role`, and never grant to `anon` or `authenticated`. Most server code uses SQLAlchemy over `POSTGRES_URL` (`server/db/session.py`); supabase-py calls fail on ungranted tables. — [CLAUDE.md](CLAUDE.md)
- supabase-py is still used in `server/server_routes/waitlist.py`, `server/server_routes/help.py`, `server/db/inserts.py`, `server/db/deletes.py` and `server/db/buckets/uploads.py` (grep for `supabase_client|supabase.table`). The pensum code uses SQLAlchemy only (`server/pensum/infrastructure/sql_chat_repository.py`, `user_directory.py` via `db.session.session_scope`).
- Precedent migration: `b7c1d2e3f4a5_add_pensum_chat_tables.py` creates `pensum_chats`, `pensum_chat_messages` and `pensum_usage`, with the grant loop and the sequence grant. — [server/alembic/versions/b7c1d2e3f4a5_add_pensum_chat_tables.py:81-87](server/alembic/versions/b7c1d2e3f4a5_add_pensum_chat_tables.py)
- Tables: `PensumChat(id, owner_user_id, owner_role, subject_id, chapter_id, title, share_token, shared_at, copied_from_chat_id, created_at, updated_at)`; `PensumChatMessage(…, content_md, attachments JSONB, input_tokens, output_tokens)`; `PensumUsage(id serial, user_id, input_tokens, output_tokens, created_at)`. — [server/db/models/pensum.py:13-62](server/db/models/pensum.py)
- Lesson checklist: migration `c4d5e6f7a8b9` adds `classes.pensum JSONB`, «Rules the teacher ticked for this lesson: [{subject_id, chapter_id, topic_id, rule_id, subject, chapter, topic, rule}]». It is nullable with no backfill. — [server/alembic/versions/c4d5e6f7a8b9_add_pensum_to_classes.py](server/alembic/versions/c4d5e6f7a8b9_add_pensum_to_classes.py); model at [server/db/models/classes.py:54](server/db/models/classes.py)
- `PensumProgressOverview` groups every ticked rule into chapter › topic › rule with lesson dates. It is shown on student Min side (`app/min-side/pensumProgress.tsx:4`) and on the teacher's students view (`app/min-side-laerer/yourStudents.tsx:153`). — [components/pensum/PensumProgressOverview.tsx:1-40](enkellaering_ui/components/pensum/PensumProgressOverview.tsx); type `LessonRule` at [types/pensum.ts:59](enkellaering_ui/types/pensum.ts)
- The rule names in the KB bullet lines are the checklist ids saved on lessons: «Never change the bullet line itself». — [docs/pensum-kb-format.md:79](docs/pensum-kb-format.md)
- Integration tests run against local Supabase: `server/pensum/tests/integration/test_sql_chat_repository.py`, `test_classes_pensum.py`. There are architecture tests in `server/pensum/tests/architecture`.

### Inferences
- A quiz-attempt table (for example `pensum_attempts(user_id, task_ref, part_label, correct, answer, created_at)`) would follow the `pensum_*` precedent exactly: a SQLAlchemy model, an Alembic migration with a `service_role` grant, and a repository port plus SQL adapter in `server/pensum/`.
- Mastery per rule could merge into `PensumProgressOverview` («gjennomgått i time» plus «øvd: 3/4 riktig»), but only after tasks get a rule link. Today attempts could only roll up to the topic.
- The supabase-py client isn't needed for this. SQLAlchemy avoids the grant pitfall for reads and writes, though the migration still needs the grant by project rule.

### Gaps
- I did not read `sql_chat_repository.py` or `server/db/session.py` line by line.

## Videos: coverage, «Se video» button, linking from a quiz

### Takeaway
Of 980 rules, 46 have a rendered video (18 final, 28 preview), all in 1P, 1T and R1. 16 are uploaded to YouTube as **private**, and **0** are linked in KB frontmatter, so no «Se video» button shows yet. The button is driven per rule by `video-<regel-id>` frontmatter and exposed as `rules[].video_url` in the topic API. A quiz can link to a video only at rule level, which needs a task→rule mapping.

### Cited Findings
- VIDEOS.md header: «**980 rules.** missing: 934 · scene: 0 · preview: 28 · final: 18 · published: 0». — [video/VIDEOS.md:5](video/VIDEOS.md)
- Per subject (from VIDEOS.md tables): 1P 4 final and 3 preview; 1T 13 final and 10 preview; R1 1 final and 15 preview. — [video/VIDEOS.md](video/VIDEOS.md)
- `video/youtube.json` has 16 uploads, all `"status": "private"` (1T 11, 1P 4, R1 1). There are playlists for 1p, 1t and r1. — [video/youtube.json](video/youtube.json)
- A grep for `^video-` under `server/knowledge_base` found no files, and the parser count found 0 rules with `video_url`.
- Frontmatter contract: `video-<regel-id>: https://www.youtube.com/watch?v=<id>` (or `youtu.be`), with no `?si=` or `&t=`. Unknown keys are an error. The rule id is the slugified bold name. — [docs/pensum-kb-format.md:60-64](docs/pensum-kb-format.md); [file_knowledge_base.py:30-31,180-195](server/pensum/infrastructure/file_knowledge_base.py)
- API: the topic payload has `"rules": [{"id", "label", "video_url"}]`. — [server/server_routes/pensum.py:77-88](server/server_routes/pensum.py). UI: `ChapterOverview` renders an outline «Se video» button (YouTube, new tab) beside «Vis forklaring». — [components/pensum/ChapterOverview.tsx:40-55,81](enkellaering_ui/components/pensum/ChapterOverview.tsx); type at [types/pensum.ts:52-53](enkellaering_ui/types/pensum.ts)
- Video tasks: each video uses a real exam task, and several KB topics have exam tasks that don't use the rule their topic teaches. — [TODO.md:55-58](TODO.md). Chapter timestamps (`&t=`) are rejected today; a TODO proposes allowing them for topic-family videos. — [TODO.md:43](TODO.md)

### Inferences
- «Feil svar → se video om regelen» is feasible for at most 46 rules soon, and 0 today. A quiz shouldn't depend on videos for coverage.
- Tasks need a `regel` (rule id) link, a new metadata key, to connect quiz items, videos and the lesson checklist. That one addition would join all three per-rule systems: checklist, videos and mastery.

### Gaps
- The publish date for the private videos is not in the repo. TODO.md:47 blocks publishing until the ElevenLabs commercial-use check is done.

## TODO.md items related to tasks, answers, quizzes or progress

### Takeaway
TODO.md lists no quiz or answer-checking item. Several open items touch task content quality, chat cost and abuse, privacy and video linking, and a quiz feature would inherit them.

### Cited Findings
- KB content errors affecting tasks: the 1T «Summen av partall» exam credit is wrong (TODO.md:44); GeoGebra command names in 1P rules may mislead (TODO.md:32); fact errors in bullet lines (TODO.md:33-37); topics whose exam tasks don't use the rule they teach (TODO.md:55-56,58). — [TODO.md](TODO.md)
- Chat cost and abuse: quota race (TODO.md:29), no chat-creation cap (TODO.md:30), no streaming (TODO.md:26). — [TODO.md](TODO.md)
- Privacy: the OpenAI DPA is unsigned (TODO.md:38). JWTs are logged (TODO.md:10). — [TODO.md](TODO.md)
- Authoring: there is no admin KB editor, so every change is a git edit (TODO.md:27). The public KB is accepted for SEO (TODO.md:28). — [TODO.md](TODO.md)
- UI: yellow Pensumhjelp buttons turn grey in dark mode in 10 places in `components/pensum/` (TODO.md:39). Long display equations scroll sideways on phones (TODO.md:31). — [TODO.md](TODO.md)
- The assistant doesn't know about rule videos (TODO.md:60). — [TODO.md](TODO.md)

### Inferences
- Adding answer keys to 1117 parts is a large git-only authoring job (TODO.md:27). Semi-automatic extraction from existing solutions, verified with sympy, is the cheap path. It also surfaces content errors like TODO.md:44.
- Any AI-graded format should first fix the quota race (TODO.md:29), because quiz clicks are faster and more parallel than chat messages.

### Gaps
- None beyond those noted above.

# Enkel Læring Kurs: free course product (videos + multiple choice + long-form tasks) behind a student account

## Context

Enkel Læring wants a **free competitor to realfagsportalen.no** (299–449 kr/mnd, multiple choice only). Students get courses with explainer videos, multiple-choice checks and long-form tasks, and their progress is saved. They must create an account, which also gives Enkel Læring the student's and parent's contact details for tutoring leads. **Pensumhjelp stays as it is**, as a parallel product mainly for teachers.

Research behind this: `reports/Math quiz and exercise formats.md`. The main points:
- Typed answers in exam format, with feedback that explains, beat multiple choice alone.
- Mixed practice sets and practice spread out over time help.
- AI that hands out answers harms learning.
- From spring 2027, Del 2 is done by hand, without a PC.

What exists today (from `research_notes/Math quiz and exercise formats/existing_codebase_inventory.md`):
- **Tasks:** 749 KB tasks with 1 117 parts. Each part has «Hint» and «Løsning», but there is no answer field, so nothing is auto-checked. Tasks belong to a topic, not a rule.
- **Accounts:** Firebase email/password, then a server JWT (`server/server_routes/config.py` `generate_token`, `token_required`). The only student accounts are paying tutoring families (`server/db/models/student.py`).
- **Videos:** 47 scenes (`video/`); 16 are uploaded as private and none is linked yet.

## Decisions (user, 2026-12-23)

- **Mix of formats:** videos, multiple choice, and long-form questions.
- **Account required to use the course**, so progress is saved and Enkel Læring gets contact details.
- **Subjects:** all 13 (7.–10. trinn, 1P, 1P-Y, 1T, 2P, 2P-Y, S1, S2, R1, R2). Under-13s need parental consent (personopplysningsloven § 5).
- **Signup asks for the student and a parent:** student name, email, phone, birth year, school year and subjects, plus parent name, email and phone.
- **Login:** email and password only (Firebase, as today).
- **Login model: one login, linked through the parent.**
  - There is one «Logg inn» page and one Firebase account per person.
  - The student owns the course account, with their own email. The parent owns the tutoring account, as today (`/signup` uses the parent's email; `get_student_by_email` matches `students.email_parent`).
  - When the parent email given at course signup matches a tutoring parent, the two accounts are linked once the parent confirms by email.
  - The link lets the parent's Min side and the tutor's student view show the child's course progress.
  - A logged-in tutoring parent can also start a course account for their child.
- **Long-form tasks:** the student types the final answer and the server checks it with sympy. The student then compares their working with the worked solution and rates it «fikk det til / delvis / ikke». The checking itself uses no AI.
- **AI help in lessons:** keep the Pensumhjelp sidebar AI (`ChatPanel` / `PensumAssistant`) in the course, for learners too.
- **Contact consent is required:** a student can't use the course without ticking it (see Risks: legal warning).
- **Self-managed students:** some put themselves as both parent and student. Production `students` (read-only count, 2026-12-23): 96 rows; 2 have the same parent and student name; 7 have the same parent and student phone; 9 have no student phone. Course signup must support this.
- **Working mode:**
  - Build autonomously, with agents in parallel.
  - Ask the user only for guidance, choices and examples.
  - Always ask before touching a live database (production migrations or writes) or deploying.
- **Videos:** keep the 1 s pause after each spoken block. Don't delete videos already on YouTube; only new uploads get the logo.

## My calls (correct if wrong)

- **Name and place:** «Enkel Læring Kurs», at `/kurs` on enkellaering.no. It shares login, styling and SEO with the main site.
- **Course structure** mirrors the KB: subject → chapter → topic (one lesson). Each lesson has four tabs:
  1. **Video:** one per rule with a `video-*` link; hidden when there is none.
  2. **Regler:** the KB rules, reusing the Pensumhjelp components.
  3. **Flervalg:** 5–8 questions.
  4. **Oppgaver:** the KB practice tasks, with an answer box.
- **Each subject also gets «Eksamenstrening»:** Del 1 and Del 2 sets built from the KB exam tasks, with an optional timer.
- **All content is free.** No paywall code in v1.
- **Separate account type:** a free course account is a new `learners` table, not a row in `students` (tutoring customers). It is linked to a tutoring family by the column `learners.linked_student_user_id`, which points at `students.user_id`. The Pensumhjelp chat stays for tutoring parents/students and teachers only.
- **Multiple-choice content is written by agents in batches, like the videos:**
  - The questions are new KB content, generated per topic from the rules.
  - Wrong options are built from the topic's «Vanlig feil».
  - sympy checks every option; a teacher reviews a sample of each batch.
- **Progress is computed from an append-only attempts table**, not stored as separate counters.
  - Topic mastery is the share correct of the last 10 checked answers.
  - «Repeter» suggests topics the student hasn't practised for a while. Spaced-repetition scheduling (FSRS) is a later step.
- **Contact consent:** a checkbox, unticked by default, that the student must tick to create the account. It reads: «Enkel Læring kan kontakte meg og foresatte om leksehjelp og privatundervisning». The time it was ticked is stored.
- **Self-managed accounts:**
  - Signup has a choice: «Jeg er foresatt selv / styrer kontoen selv». Picking it copies the student's details into the parent fields, and no parent email is sent.
  - It is offered only to students aged 18 or older (user decision). Under-18s must give a parent's details.
  - If the course email equals an existing `students.email_parent`, it is the same Firebase account. The course profile is then linked straight away, with no confirmation email.

## Approach

### 1. Accounts (backend + frontend)

- **New model and migration.** `server/db/models/learner.py` holds `Learner`:
  - identity: `user_id` (Firebase uid, primary key), `created_at`
  - student: first name, last name, email, phone, birth year, school year, subjects (text[])
  - parent: first name, last name, email, phone
  - consent: `marketing_consent` + `marketing_consent_at`, `parent_consent_token`, `parent_consent_at`
  - `status`: `active` | `pending_parent`

  The Alembic migration in `server/alembic/versions/` creates `learners`, `kurs_attempts` and `kurs_self_ratings`, and runs `grant select, insert, update, delete on public.<t> to service_role` for each (CLAUDE.md).
- **Routes** in a new blueprint `server/server_routes/kurs.py`, registered in `server/app.py` like `pensum`:
  - `POST /kurs/signup` verifies the Firebase id token, the same way `/signup` does in `server/server_routes/authentication.py`.
    - A student who turns 13 or older this year becomes `active`.
    - A student under 13 becomes `pending_parent`: the parent gets a consent email through Resend (the client already set up in `server/server_routes/email.py`) with a one-time link to `GET /kurs/consent/<token>`.
  - **One login entry point.** `POST /login` (in `server/server_routes/authentication.py`) returns the account kinds the Firebase uid has: `learner`, `student_parent`, `teacher`, or several. `/login` today returns 401 when there is no `students` row; it changes to look up all three.
    - The UI then routes: a learner goes to `/kurs`, a parent to `/min-side` (which gets a «Kurs» card per linked child), and a teacher keeps `/login-laerer`.
    - A `pending_parent` learner gets the message «Venter på samtykke fra foresatt».
    - The token is issued with `generate_token`, as today.
  - **Linking:**
    - At course signup, if `parent_email` matches `students.email_parent`, a link request is stored and the parent gets an email with a confirmation link.
    - `GET /kurs/link/<token>` sets `linked_student_user_id`. For under-13s, the same email also counts as the parental consent.
    - `POST /kurs/children` lets a logged-in tutoring parent create a course account for their child. The child gets an email to set their own password (a Firebase password-reset link), and the account is linked from the start.
  - **Visibility:** a linked parent, and the child's tutors (`teacher_student`), can read the learner's progress through `GET /kurs/progress/<learner_id>`, which checks the link or the tutor relation.
  - `GET` / `PATCH` / `DELETE /kurs/me`: show, edit and delete the profile. Delete removes all attempts too (GDPR).
- **Frontend pages:**
  - `enkellaering_ui/app/kurs/registrer/page.tsx` copies the Firebase signup flow from `app/signup/page.tsx`. Use shadcn `Form`/`Input`/`Checkbox` from `components/ui/`.
  - Login stays at the one shared page, `app/login/page.tsx`, which routes on the account kinds returned. `/kurs/logg-inn` redirects there.
  - A parent with more than one account kind (parent and learner) gets a short account chooser.
  - `app/min-side` gets a «Kurs» card per linked child, with progress and a «Lag kurskonto til barnet» button.
  - A `kursApi` in `enkellaering_ui/lib/kurs.ts`, modelled on `pensumApi` in `lib/pensum.ts`.
  - A new section on `app/privacy` (like section 5) covering: what is stored, why, how long, the parent's consent, and deletion.

### 2. Content: answer fields and multiple choice (KB format + parser)

- **Answer field.** Each task part gets an optional `##### Svar` block after «Løsning». It is one line per expected answer:
  - `tall: 2,5 ± 0,01`
  - `uttrykk: 2x(x-3)` with an optional `form: faktorisert`
  - `løsninger: -2; 4`
  - `tekst` for parts with no machine-checkable answer, which then use self-check only.
- **Rule key.** Each task gets a `regel: <regel-id>` line, so mastery and video links can work per rule.
- **Multiple choice.** A new `## Flervalg` section in each topic file. Each question has an id, `regel`, the stem, 4 options with exactly one marked correct, and a short explanation per wrong option.
- **Parser and docs:**
  - Extend `server/pensum/infrastructure/file_knowledge_base.py` (`parse_topic`, the part parser that today requires exactly Hint and Løsning) and the models in `server/pensum/curriculum/model.py` (`TaskPart`, `Task`, `Topic`). Add `answers`, `rule_id`, and a new `McQuestion`.
  - Document the format in `docs/pensum-kb-format.md`.
  - The public Pensumhjelp endpoints in `server/server_routes/pensum.py` stay unchanged and never return `Flervalg`.
- **Filling the content:**
  - An extraction script proposes `Svar` lines from the last line of each solution. sympy checks them, and an agent reviews them, one subject per batch.
  - Agents write the `Flervalg` questions, 5–8 per topic, with sympy checks. A teacher spot-checks each batch.
  - `server/pensum/tests/test_knowledge_base_content.py` gains checks:
    - every `Svar` parses;
    - every multiple-choice question has exactly one correct option;
    - every `regel` exists.
- **Order:** 1T first as the pilot, then the other 12 subjects in batches.

### 3. Practice backend (new bounded context)

- `server/pensum/practice/`, following the hexagonal layout of `server/pensum/tutoring/`:
  - `domain/`: the answer checker and mastery policy, pure functions.
  - `application/`: use cases `GetLesson`, `CheckAnswer`, `RateSelf`, `GetProgress`, `BuildExamSet`.
  - ports: attempt repository, learner directory.
  - infrastructure: a SQL repository and the KB adapter. Reuse the existing `KnowledgeBase` port and `server/pensum/container.py` wiring.
- **The answer checker**, at `server/pensum/practice/domain/answer_check.py`:
  - Norwegian number parsing: `2,5`, `250 000`, `−`, `·`, fractions `3/4`.
  - Numbers within a tolerance.
  - Solution sets, compared as sets.
  - Expressions: a whitelist parser (digits, x/y/n/a/b, + − · / ^, parentheses, sqrt, ln, lg, sin/cos/tan, π, e) that builds the sympy expression itself, then compares with `simplify(a − b) == 0`, with random-point sampling as a fallback.
  - The "form" check, for example «faktorisert».

  **Security:** student input never reaches `sympify`/`parse_expr`. The 2026 CVEs were remote code execution through that path. Checking runs in a subprocess with a 2 s timeout, exponents are capped, and an unknown result is marked «kunne ikke sjekkes» rather than wrong. Add `sympy` to `server/requirements.txt`.
- **API routes, all behind `learner_required` (learner tokens get 403 from `token_required`) and an active learner:**

  | Route | Returns or does |
  |---|---|
  | `GET /kurs/catalog` | subjects, with the learner's progress |
  | `GET /kurs/<fag>` | chapters and topics with mastery |
  | `GET /kurs/<fag>/<kap>/<tema>` | the lesson: rules, video URLs, multiple-choice questions without the correct marks, tasks without `Svar` |
  | `POST /kurs/answer` | `{ref, part, kind: mc\|svar, answer}` gives `{correct, feedback, solution_md}`. The solution and the explanation for a wrong option are sent only after an attempt |
  | `POST /kurs/self-rating` | saves the student's own rating |
  | `GET /kurs/progress` | the learner's progress |
  | `GET /kurs/<fag>/eksamen?del=1\|2` | an exam set |

- **Abuse limit:** at most 120 checks per learner per minute.

### 4. Course frontend (`enkellaering_ui/app/kurs/`)

- **`/kurs`:** a landing page that explains the product, with the subject grid and signup.
- **`/kurs/[fag]`:** chapters, with a progress bar per topic and an «Eksamenstrening» card.
- **`/kurs/[fag]/[kapittel]/[tema]`:** the lesson page, with tabs Video / Regler / Flervalg / Oppgaver.
  - Reuse `components/pensum/Markdown.tsx` (KaTeX), `TaskBits.tsx` (hint and solution panels) and the shadcn `Tabs`, `Card`, `Button`, `Progress` and `RadioGroup` components.
  - The answer box is a plain input with `inputmode="decimal"`. MathLive comes later.
  - Feedback is shown inline. After a correct answer, or after two tries, the worked solution and the self-rating buttons appear.
- **`/kurs/[fag]/eksamen`:** Del 1 or Del 2 set, with an optional timer and a summary at the end.
- **`/kurs/min-side`:** progress per subject, «Repeter» suggestions, profile, and account deletion.
- **Navigation and SEO:**
  - Add «Kurs» to the site header.
  - Signed-out users see the course and lesson outlines with titles and the first video, plus a «Lag gratis konto» prompt. The practice itself needs login.
  - Lesson pages have `generateMetadata`, like `app/pensum/[fag]/[kapittel]/[tema]/page.tsx`.

### 4b. AI sidebar in lessons (reuse Pensumhjelp chat)

- **Lesson pages:** show `ChatPanel` (`enkellaering_ui/components/pensum/`) as a right sidebar on desktop and a bottom sheet (shadcn `Drawer`) on phones.
  - It opens with the lesson's chapter as context. The «Send til chat» button on each task reuses `PensumAiButton`.
- **Backend:**
  - `server/pensum/infrastructure/user_directory.py` `role_of` gets a third role, `learner`. It uses the student prompt (hint before solution) in `server/pensum/tutoring/application/prompts.py`, plus one extra line: never give the final answer to a task the student hasn't answered yet.
  - Learners get their own lower quota policy: 15 answers per hour and 40 per day. Raise the site-wide daily cap in `server/pensum/tutoring/domain/policies.py` (`ChatQuotaPolicy`) to match.
- **Before launch:** fix the quota race (TODO.md) and sign the OpenAI data processing agreement (TODO.md). Free users are often minors, and their questions go to OpenAI.

### 5. Videos in the course

- **Multi-rule scenes:** `video/upload.py`, `video/catalog.py` and `youtube.json` learn to handle a scene with a `RULES` dict, as in Potensreglene. Chapter starts come from `media/chapters/*.json`.
- **Chapter links:** the KB parser accepts `&t=<n>s` on `video-*` links (`_YOUTUBE` in `file_knowledge_base.py`, plus its test). This was already in TODO.md.
- **Lessons** embed the rule's video with `youtube-nocookie.com`, starting at the chapter.
- **Publishing:**
  - The private videos stay private until the user approves them one by one.
  - Publishing is `upload.py --publish`, which also writes the `video-*` link.
  - New uploads with the logo go up through the existing private-upload pipeline. The 16 old uploads are not deleted.

### 6. Ongoing video work (kept running)

- **Re-render:** the 1080p re-render with logo and pauses of all 47 scenes is running in the background (`scratchpad/finals3`).
- **Upload:** afterwards, restart the private uploader. It uploads only scenes that are not in `youtube.json`, so the 16 old uploads stay as they are.

## UX sketch (clickable artifact prototypes come first, see Build order step 0)

```
/kurs/1t/likninger-og-ulikheter/andregradslikninger          [Fremgang 62 %]  [AI ▸]
┌───────────────────────────────────────────────────────────┬──────────────────┐
│ Andregradslikninger                    ● ● ● ○ ○ mestring │ AI-hjelp         │
│ [ Video ] [ Regler ] [ Flervalg 3/6 ] [ Oppgaver 2/8 ]    │ «Gi meg et hint» │
│ ───────────────────────────────────────────────────────── │                  │
│ Oppgave 3  ·  Middels  ·  regel: abc-formelen             │ (Pensumhjelp     │
│ Løs x² − 2x − 8 = 0                                       │  chat, hint-     │
│ Svar:  x = [ 4 ]  og  x = [ -2 ]      [ Sjekk svar ]      │  først)          │
│ ✓ Riktig! → [Vis løsningsforslag]                          │                  │
│ Hvordan gikk det?  (Fikk det til) (Delvis) (Ikke)         │                  │
│ [ Vis hint ]   [ Se video: abc-formelen 1:19 ]            │                  │
└───────────────────────────────────────────────────────────┴──────────────────┘
```

Other screens:
- **`/kurs`:** subject grid with progress rings; «Lag gratis konto».
- **`/kurs/1t`:** chapters as an accordion, a mastery bar per topic, and an «Eksamenstrening Del 1 / Del 2» card.
- **Multiple choice:** one question at a time with 4 options (KaTeX). After an answer: green or red, plus the explanation for the option picked, then «Neste».
- **Signup:** 3 steps:
  1. the student (name, email, password, birth year, school year, subjects);
  2. the parent, or «Jeg styrer kontoen selv»;
  3. consent, then «Opprett konto».

## Build order

0. **UX prototypes:** clickable, private claude.ai artifacts of the course page, a lesson page (all 4 tabs and the AI sidebar), a multiple-choice question, signup and Min side. The user reviews them before any UI code.
1. Accounts (§1), plus the privacy page.
2. Answer fields and the multiple-choice format, plus parser and content tests (§2), with the 1T content pilot.
3. Practice backend and the answer checker (§3).
4. Course frontend (§4), with 1T live first.
5. Videos in the course (§5).
6. Content batches for the other 12 subjects.

Run the CLAUDE.md agent pipeline:
- **critic-engineer** reviews this plan first;
- **testing-engineer** after each backend or frontend step;
- **frontend-designer** after each UI step.

Update `TODO.md` as items finish or come up.

## Verification

- **Backend:**
  - `pytest server/pensum/tests`, with new unit tests for the answer checker: commas, spaces, fractions, equivalent and non-equivalent expressions, the "form" check, and a timeout on a huge exponent. A test feeds code like `__import__('os')` and expects a rejection.
  - Integration tests against the local Supabase for signup, login, under-13 consent, the answer and progress routes, and profile deletion.
  - An architecture test checking that the domain layer has no framework imports.
- **KB:** `test_knowledge_base_content.py` passes for all 13 subjects. Every `Svar` re-checks against its solution with sympy.
- **Frontend:** `npx tsc --noEmit` and `npm run build`. The frontend-designer runs Chrome DevTools at 390, 768 and 1280 px, light and dark, through this flow:
  1. sign up as a 16-year-old, then as a 12-year-old (the consent email in the dev log);
  2. log in;
  3. open a 1T lesson;
  4. answer multiple-choice questions right and wrong;
  5. type a correct answer with a comma («2,5»);
  6. rate yourself;
  7. check that progress shows on `/kurs/min-side`;
  8. delete the account.

  Then the linked flow:
  1. a tutoring parent's email is given at course signup;
  2. the parent clicks the link email;
  3. the parent's Min side shows the child's progress;
  4. the tutor's student view shows the same.

  Then the reverse: a parent creates the child's course account from Min side.
- **Live:** after the user OKs the deploy, the same flow on enkellaering.no/kurs with one test account, deleted afterwards.

## Risks and open points

- **Content volume:** about 1 500–2 000 new multiple-choice questions and about 1 100 answer fields. Each batch needs agent time plus a teacher's spot-check.
- **Consent:** the under-13 parental consent by email is a reasonable effort but isn't verified identity. The rule (13, or 15 if the 2025 proposal passed) must be checked on Lovdata before launch.
- **Data agreement:** the OpenAI data processing agreement is still unsigned (TODO.md). v1 sends nothing to OpenAI.
- **Login change:** the shared `/login` changes behaviour for existing tutoring parents, who must still land on `/min-side` exactly as today. This needs a regression test.
- **Legal warning, required contact consent:**
  - GDPR art. 7(4) says consent is not freely given when a service is made conditional on consent the service doesn't need.
  - Markedsføringsloven § 15 requires prior consent for marketing by email and SMS.
  - Making the tick required for a free account therefore risks the consent being invalid. Have a lawyer check the wording and legal basis before launch, for example presenting it as part of the service agreement, or as a customer relationship that allows contact about similar services.
- **Privacy text:** the privacy section must be live before launch.
- **Self-managed accounts for under-18s:** these exist in tutoring today, but are not allowed for the course. A student under 18 who already manages their own tutoring account (same Firebase login) is still asked for a parent at course signup.
- **Parallel builds:** steps 1–3 can run as parallel agent streams (accounts, KB format and content, checker), each with its own tests. The UI streams start after the user approves the prototypes.

## Revisions after critic review (2026-12-23)

These override the sections above where they conflict.

### User decisions
- **No AI chat for learners in v1.** §4b moves to v2, gated on the signed OpenAI DPA and the quota-race fix. v1 sends nothing a learner types to OpenAI. No `owner_role` migration in v1.
- **Tutors see a linked child's progress automatically** once the parent confirms the link. Visibility is per learner: the tutor must have an accepted, non-hidden `teacher_student` row to the parent account *and* the learner must be linked to that parent. Siblings: each learner row carries its own link; a tutor only sees learners whose `tutored_child` matches (see "Sibling rule").
- **Contact consent stays required.** The user confirmed with a lawyer on 2026-12-23 that the consent wording is fine; no longer a launch gate.
- **Tests use the Firebase Auth emulator.** No production Firebase users are created by agents.

### Security (critic BLOCKER 1)
- `/get-student-without-teacher` now checks `is_admin` (done in code 2026-12-23; needs deploy).
- Step A, before any learner can log in: audit every `token_required` route for a role or ownership check. Learner JWTs carry `kind: "learner"`; the default `token_required` rejects that kind, and `/kurs` routes use an opt-in `learner_required` decorator.
- `/upload-review` requires an accepted `teacher_student` link.

### KB format (MAJOR 3, 4)
- `## Flervalg` is optional and comes after «Øvingsoppgaver». `- regel: <id>[, <id>]` is optional and must match `topic.rules` ids. `##### Svar` is optional and only after «Løsning». Parser tests cover each absent/present case.
- Public Pensumhjelp routes use an explicit part serializer (no `asdict`), so `answers` never goes public. `## Flervalg` and `##### Svar` are stripped from `body_md` before `read_doc` and the search index.
- Hiding the solution until an attempt is UX only: «Løsning» is already public on Pensumhjelp.
- `eksamen` is added to `RESERVED_SLUGS`.

### Checker (MAJOR 5)
- No sympy at runtime and no subprocess. An in-process whitelist tokenizer builds a small AST; equivalence is numeric at random points with `math`/`cmath`, an exponent cap and an operation budget. `form: faktorisert` is checked structurally (top-level product). sympy is a dev dependency for content tests and batch scripts only.
- Limit: 20 checks per learner per minute, counted from `kurs_attempts`.

### Accounts (MAJOR 6–12, 16)
- `/login` keeps the parent lookup by email and adds learner (by uid) and teacher lookups; it returns `kinds[]`. A parent with no learner row gets exactly today's response (regression test). Routing uses fixed priority (teacher > parent > learner) plus a «Kurs» link on Min side; no account chooser.
- Email links render a confirm page on GET; only a POST acts. Tokens are stored hashed with `purpose`, `expires_at`, `used_at` in one `kurs_tokens` table.
- Signup gives an identical response whether or not the parent email matches a tutoring account. Per-IP and site-wide hourly caps on signup emails, reusing the `NEW_STUDENT_HOURLY_CAP` pattern.
- Every given parent gets one information email with their own marketing opt-in and a «ikke meg / slett» link.
- Self-consent age: `birth_year <= now.year - 14` (so nobody under 13 consents). `PATCH /kurs/me` cannot change birth year. `pending_parent` rows are deleted after 14 days without consent. Phones are optional.
- Sibling rule: a learner is linked to a parent account and stores which child (first name) it is; tutor visibility needs the tutor's `teacher_student` row to that parent. `GET /kurs/children` for parents and a per-student endpoint for teachers; 404 for both "not found" and "not yours". All `/kurs` responses send `Cache-Control: no-store`.
- `DELETE /kurs/me` removes attempts, tokens and the learner row; deletes the Firebase user only if the uid has no `students` or `teachers` row. `linked_student_user_id` is `ON DELETE SET NULL`.
- On a 401, `kursApi` refreshes the Firebase id token, posts `/login` again and retries once.
- Self-ratings are `kurs_attempts` rows with `kind='self'` (no separate table). No `BuildExamSet` route: the client groups exam tasks by `source.part`. `POST /kurs/children` moves to v2.
- New models are imported in `server/db/models/__init__.py`.
- Del 2 sets exclude parts that need CAS/GeoGebra (2027 format).

### Build order (revised)
A. Security pre-work (route audit, learner token kind). B. Accounts (needs A). C. KB format + parser + 1T content pilot. D. Checker. E. Practice API (needs B, C, D). F. UI after prototype approval. G. Launch gates: lawyer review, privacy page, deploy approval.

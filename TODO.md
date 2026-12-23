# TODO

Follow-ups that are known but not done yet. Add new ones as you find them, and remove an item when it is done.

## Security

- [ ] Rotate the Firebase service account key. Then remove `server/firebase_service_account.json` and `server/flask_session/*` from git (and from history if needed), and keep them out of the Docker image (`server/.dockerignore`).

- [ ] The `enkellaering-resumes` bucket is public. Anyone with the URL can download a job applicant's CV, and the URLs are the name plus 8 hex characters (`server/db/inserts.py:354`). Make the bucket private and serve signed URLs.
- [ ] `server/server_routes/config.py` creates a Firestore client for the production project (`enkel-laering`) at import, also in local dev. Check whether anything still uses Firestore; remove it or make it configurable.
- [ ] `/upload-new-class` never checks that the teacher is linked to the students (`teacher_student`). Any logged-in teacher can register billed lessons, emails and pensum for any `student_user_id` (`server/server_routes/classes.py`, `insert_classes` only checks that the teacher exists in `server/db/inserts.py`). Reject student ids the teacher has no accepted link to.
- [ ] `/get-classes-for-student` sends the whole teacher row to parents, including `hourly_pay` and `address` (`server/db/gets.py` `get_classes_for_student`, `teacher.as_dict()`). Send only the name.
- [ ] The new-lesson emails put the teacher's `comment` into the HTML unescaped (`sendNewClassToStudentMail` / `sendNewClassToTeacherMail` in `server/server_routes/email.py`), so a teacher can inject HTML into a parent's email. Wrap it in `html.escape`, as the pensum block already is.

- [ ] **Live data leak:** `/get-student-without-teacher` (`server/server_routes/student.py:124`) has only `token_required`, so any logged-in parent or teacher gets every unassigned family's name, email, phone, address and notes (`get_students_without_teacher`, `Student.as_dict()`). Only the admin page uses it (`enkellaering_ui/app/admin/studentsWithoutTeacher.tsx`). Fixed in code 2026-12-23 (`is_admin` check, 403 otherwise); still live until the backend is deployed. Must be deployed before course signup goes live, since anyone could then get a token. (Found 2026-12-23 by critic-engineer.)
- [ ] `/teacher-accepts` (`server/server_routes/order.py`) always writes `teacher_accepted_student = True`, also when the teacher clicks «Jeg ønsker ikke denne eleven». So a rejected order becomes an accepted link, which counts for `/upload-review` and for the planned tutor visibility. It also emails `mail_student` as sent by the client instead of the order's family. Decide whether a rejection should set `False` (or hide the row), and take the email from the row.
- [ ] `/request-new-teacher` lets a parent request any teacher id, including retired or frozen ones, and every request emails the teacher and the admin. Decide whether to allow only active teachers.
- [ ] `/upload-review` now needs an accepted, non-hidden link (`get_teacher_for_student`). A family whose link was hidden can no longer review that teacher. Confirm that this is intended.

- [ ] Teacher qualification quiz (`/quiz`) is graded in the browser: `/get-quiz` needs no login and sends the correct options, and `/submit-quiz` stores whatever score the client reports. Grade on the server and require a teacher login. (Found 2026-12-23 in the quiz research inventory.)

## Tooling

- [ ] Upgrade the Supabase CLI (installed v2.75, current v3.x). Then set `[api] auto_expose_new_tables = false` in `supabase/config.toml` so the local stack matches production's grant behaviour.

- [ ] `npm run lint` is broken: `next lint` was removed in Next 16 (`enkellaering_ui/package.json`). Switch the script to `eslint .`, and bump `eslint-config-next` to match Next 16.

## Pensumhjelp (AI curriculum assistant)

- [ ] Stream chat answers (SSE) instead of waiting for the whole answer. Put it behind the `AssistantModel` port.
- [ ] Admin editor for the knowledge base. Today, every change is a git edit to `server/knowledge_base/`.
- [ ] Competitors can read the public KB pages. This was accepted for SEO; revisit if it becomes a problem.
- [ ] Chat quota is check-then-act (`SendMessage` in `server/pensum/tutoring/application/use_cases.py`): the count runs before the seconds-long model call and the usage row is written after it, so parallel sends from one user can all pass the hourly cap (bounded by in-flight requests: 16 per Cloud Run instance). Accepted in the design to keep DB transactions out of the model call. Fix: reserve a 0-token usage row first under `pg_advisory_xact_lock(hashtext(user_id))` (count + insert in one short transaction), update it with real tokens after, and allow one request in flight per user.
- [ ] No cap on creating or copying chats (`start_chat`, `copy_shared` in `server/pensum/tutoring/application/use_cases.py`). Only logged-in active users can, so the risk is low; add a per-user cap if it is abused.
- [ ] From spring 2027 Udir removes the computer from Del 2 in VGS math (hand calculation with a simple scientific calculator; no graphing or equation-solving calculators, https://www.udir.no/eksamen-og-prover/eksamen/slik-endrer-vi-eksamen/). About 35 KB task parts name GeoGebra, CAS, regneark or another digital tool, and `PartBadge` labels Del 2 «med hjelpemidler». Review those tasks and the Del 2 label for the 2027 format. (Found 2026-12-23 in the quiz research.)
- [ ] Long display equations in some KB solutions (e.g. R2) scroll sideways inside their box on phones. Consider breaking long chains with `aligned` when editing those topics.
- [ ] 1P KB GeoGebra rules may mislead. According to the GeoGebra manual, `Nullpunkt(f, start, slutt)` (Root) gives only one root in the interval, but the bullet in `1p/funksjoner/funksjoner-med-digitale-verktoy.md` is titled «Nullpunkter». `RegEksp` (FitExp) gives the form a·e^(bx), not a·b^x; FitGrowth gives a·b^x, but its Norwegian name was not checked. This affects `1p/modellering/lineaere-og-eksponentielle-modeller.md` (Regresjon rule, eksamen-1 solution). The bullet lines are checklist ids, so change them only on purpose.
- [ ] Facts in KB bullet lines to check, found while writing the explanations. The bullet lines are checklist ids saved on lessons, so change them only on purpose:
  - `r1/grenseverdier-og-kontinuitet/kontinuitet-og-deriverbarhet.md` and `s1/grenseverdier-og-kontinuitet/kontinuitet.md`: «Diskontinuerlige funksjoner i praksis» lists trinnskatt and strømstøtte, but the total tax and the support amount have no jumps (only the tax rate jumps). Porto is the only real jump.
  - `2p/sentralmal-og-spredningsmal/klassedelt-datamateriale.md` and the eksamen-4 table in `2p-y/statistikk/frekvens-og-gruppert-materiale.md` write intervals as `[a, b)`; the explanations and the rest of the KB use the Norwegian `[a, b\rangle`.
  - `1p/okonomi/lonn-og-skatt.md` and `1p-y/personlig-okonomi/lonn-og-trekk.md`: the Feriepenger bullet says «vanlig sats 12 %», while `2p/indekser-og-lonn/brutto-og-nettoinntekt.md` says 10,2 %. The ferielov rate is 10,2 %; 12 % applies with five weeks' holiday through a tariff agreement. The explanations under all three already say so.
- [ ] Course content: `##### Svar`, `- regel:` and `## Flervalg` are filled for all topics in 1T, R1, 1P, S1, R2, S2, 2P, 1P-Y, 2P-Y and 8.–10. trinn (batches 1–4 done 2026-12-24). Only 7. trinn still needs them (batch 5 (spec `docs/superpowers/specs/2026-12-23-kurs-design.md` §2: 5–8 Flervalg per topic, sympy-checked, teacher spot-check per batch).
- [ ] KB: `s1/.../grenseinntekt-og-grensekostnad.md` eksamen-3 is titled «T-skjorter og en kampanje» but the task is about hettegensere.
- [ ] KB: `s1/.../tolke-modeller-med-derivasjon.md` eksamen-3 b gives m′(8) ≈ 94, which needs unrounded regression values; the printed coefficients give 93,3. Say so in the solution.
- [ ] KB: `r1/vekstmodeller/modellering-med-datasett.md` eksamen-3 d computes 95,7 − 40,3 = 55,4 from rounded roots; exact is 55,45 ≈ 55,5.
- [ ] KB: some R1 rule names give odd rule ids (`typen`, `nar`, `i-et-punkt`, `eksempel`); `eksempel` in `derivasjon-av-omvendt-funksjon` is a worked example, not a rule.
- [ ] KB: `2p/.../frekvens-og-kumulativ-frekvens.md` first nøkkelpunkt has the typo «avvikket» (should be «avviket»). Nøkkelpunkt text is a checklist id, so fixing it resets that tick.
- [ ] KB: `2p/.../klassedelt-datamateriale.md` oving-4 takes the median at person 13, but the topic's rule says n/2 = 12,5 (≈ 3,89). The answer «omtrent 4» holds; the method doesn't match the rule.
- [ ] KB: `9-trinn/pytagoras/pytagoras-setning.md` has a Nøkkelpunkter bullet that starts with «Vanlig feil: å legge sammen kvadratene …», with no blank line before it, while every other topic keeps «Vanlig feil» inside the explanation. Check it was meant as its own key point (the bullet text is a checklist id).
- [ ] Answer checker: no inequality answers (8-trinn `ulikheter` oving-6 a, oving-7 a/b; `forenkle-uttrykk` oving-6 c; `lineaere-funksjoner` oving-4 c have no `Svar`). Only the letters x, y, n, a, b and t are accepted, so tasks using `r` (8-trinn `uttrykk-med-variabler` oving-3 a) or `v` (10-trinn `brokfunksjoner` oving-6 a) can't be checked. `form: faktorisert` rejects every product of plain numbers, so prime factorisations like `2^2*3*7` can't be checked (8-trinn `primtallsfaktorisering` oving-2 a).
- [ ] KB typo: `10-trinn/modellering/lage-modeller.md` oving-2 says «målt annenhver minutt»; should be «annethvert minutt».
- [ ] `##### Svar` has no kind for a yes/no or category answer («Er trekanten rettvinklet?», «formlik, kongruent eller ingen av delene?»). Such parts get self-check only: 9-trinn `sidelengder-i-trekanter` oving-3 and oving-4, and `kongruens` oving-5. Add a `valg:` kind if more topics need it.
- [ ] Answer checker: no `C` constant or `|…|`, so indefinite integrals (R2, S2) get self-check only; no `z`, `p` or `t`-as-function variables, so plane equations and I(p) can't be checked. «3e-2» reads as scientific notation, so a learner meaning 3e − 2 gets «kunne ikke sjekkes».
- [ ] Answer checker: the requested form isn't enforced. `sqrt(50)` is accepted where `5sqrt(2)` is asked for, and a standard-form answer accepts a plain number. Percent input («46 %») isn't read, so 1P-Y sentralmal-og-spredning oving-4 b) has no `Svar`.
- [ ] `##### Svar` has no kind for points. Tasks that ask «I hvilke punkter …» (e.g. the pilot's eksamen-1, answer $(-5, 0)$ and $(3, 0)$) use `løsninger: -5; 3`, so the checker would accept bare x-values although the key point says to answer with points. Svar lines can now carry labels (`[x] tall: -5` / `[y] tall: 0`, compared in order), so a point can be asked as labelled x and y boxes; convert such tasks, or add a `punkter:` kind.
- [ ] Sign OpenAI's Data Processing Addendum (DPA) in the OpenAI dashboard before launch (we send students' chat messages to OpenAI).
- [ ] Course answer checker: `uttrykk` only checks equivalence, so a task that asks for a specific form (e.g. `Q(x) + R/(x-a)` in 1t polynomdivisjon oving-2) accepts the original fraction typed back in, and «multipliser ut» (1t kvadratsetningene oving-1) accepts `(3x-2)^2` typed back. Only `form: faktorisert` exists; add forms (e.g. `utmultiplisert`) if needed. Also `tall` Svar lines take only decimals (exact fractions/roots go in `uttrykk`), and answers in another unit than the Svar line (e.g. grams vs kg in 1t optimering eksamen-4 c) are marked wrong. (Found 2026-12-23 by the 1T content agents.)
- [ ] Course answer checker (`server/pensum/practice/domain/answer_check.py`): `grading.normalize` now lowercases `tall`/`uttrykk` input and strips one trailing `kr`, `%`, `cm`, `m` or `°` from `tall`; other units (`250,-`, `m²`, `km/h`, `kr 250`) still come back «unchecked». A per-line `enhet:` in the Svar format would make this exact. Also: implicit multiplication after `/` (`1/2x`) and a function without parentheses before a product (`ln 2x`) are unchecked on purpose; KB `Svar` lines must use `(1/2)x` and `ln(2x)`. A sentence-ending full stop (`x = 4.`, `2,5.`) also comes back «unchecked»; decide whether to strip one trailing `.` (`test_trailing_full_stop_is_unchecked_never_wrong` pins today's behaviour). Numbers below 1e-9 all compare equal (`_close` has an absolute floor of `NUMBER_REL_TOL`), fine for school math but not for tiny constants.
- [ ] In dark mode every yellow Pensumhjelp button and badge turns stone grey: the shadcn variants' `dark:bg-stone-*` classes (`components/ui/badge.tsx:12`, `components/ui/button.tsx:18`) survive twMerge, so `className="bg-yellow-400 …"` only wins in light mode (10 places in `components/pensum/`, e.g. `PensumAiButton.tsx`, `PensumAssistant.tsx`). Add a `yellow` variant (or `dark:bg-yellow-400 dark:text-yellow-950`) once, and use it everywhere.

## Enkel Læring Kurs: practice (`server/pensum/practice/`, `server/server_routes/kurs_practice.py`)

- [ ] `digital_tool` on lesson parts is guessed from the prompt text (GeoGebra, CAS, regneark, Python, «digitalt verktøy»; `_DIGITAL` in `pensum/practice/application/use_cases.py`). Add an explicit KB marker (e.g. `- verktøy: ja` on the task or part) if Del 2 sets pick wrong parts.
- [ ] The rate limit (20 rows per learner per minute) is count-then-insert, so parallel requests can pass it by a few. Take a `pg_advisory_xact_lock(hashtext(learner_id))` if abused.
- [ ] `SqlAttemptRepository.history` loads every attempt of the learner for each catalog/course/progress call. Aggregate in SQL once learners reach thousands of rows.
- [ ] A `løsninger` line's `count` in the lesson JSON tells the learner how many solutions there are (needed for one box per solution; an empty set is sent as 1 box). Decide whether that hint is acceptable for «how many solutions» tasks.

- [ ] Signup pre-hijack: `/signup` and `/signup-teacher` accept an unverified Firebase email. Someone can sign up first with another person's address; that person then can't create a Firebase login with it, and a course link email to that address would, if confirmed, link a child to the impostor's row. Fix: send a Firebase verification email on the signup pages and require `email_verified` in both signups (existing rows are fine: all have their own Firebase uid). (Security review 2026-12-23.)

## Enkel Læring Kurs: accounts (`server/server_routes/kurs.py`)

- [ ] `DELETE /kurs/me` returns 200 `{"message": …}`; `docs/kurs-api-contract.md:109` says 204 with no body. The frontend (`apiFetch`) handles both, so pick one and align the doc or the route (`server/server_routes/kurs.py` `delete_me`).
- [ ] `GET /kurs/progress` lists all 13 subjects, also those the learner never chose or started. Min side now filters them to the chosen subjects plus any with `topics_started > 0`. Decide whether the route should filter instead, and say so in the contract.

Launch gates (spec `docs/superpowers/specs/2026-12-23-kurs-design.md`, build order G):
- [ ] **Deploy order:** run `alembic upgrade head` on production before deploying the backend: migrations `d1e2f3a4b5c6` (`learners`, `kurs_attempts`, `kurs_tokens`) and `e2f3a4b5c6d7` (`kurs_email_log`). The new `/login` queries `learners`, so without the table every parent login fails with 500.
- [ ] **Before deploy:** six job routes now need an admin token or the Cloud Tasks OIDC token (`admin_or_scheduler` in `server/server_routes/config.py`): `/hide-old-orders`, `/send-hello-email`, `/send-email-about-inactive-students-to-admin`, `/send-email-to-teachers-without-about-me`, `/send-email-to-teachers-without-quizes`, `/send-email-to-teachers-and-students-with-few-classes`. Check Cloud Scheduler: any job that calls them must send an OIDC token for `TASKS_INVOKER_SA` with audience `SERVICE_URL`, or it gets 401.
- [ ] **Deploy order:** deploy the frontend together with the backend. The new `/login` returns 200 for a teacher-only account (was 401); the old login page would store that teacher token as a parent and send them to `/min-side`.
- [ ] Privacy page (`enkellaering_ui/app/privacy`): a course section on what is stored, why, how long, the parent's consent, and deletion.
- [ ] Check the self-consent age (13, or 15 if the 2025 proposal passed) on Lovdata. Today `birth_year <= year - 14` is active; younger is `pending_parent`.

Follow-ups:
- [ ] Schedule `POST /kurs/admin/cleanup-pending` (deletes `pending_parent` accounts older than 14 days). It takes an admin token today; a scheduler needs OIDC (`verify_cloud_tasks_oidc`) instead.
- [ ] Signup email caps count `kurs_tokens`, which cascade away when the account is deleted, so sign up, delete, repeat dodges them (Firebase's own signup limit still applies). Add a separate append-only log if abused.
- [ ] `_client_ip` trusts the last `X-Forwarded-For` hop. Check on Cloud Run that this is the client's IP and can't be spoofed.
- [ ] No way to resend a consent or link email. If it fails or is lost, the learner waits 14 days and is deleted.
- [ ] The info email has only «ikke meg / slett». The spec also asks for the parent's own marketing opt-in; that needs a column and a decision.

## Pensum videos (`video/`)

- [ ] Topic-family videos (one video, one chapter per rule): the KB parser already accepts `&t=<n>s` / `?t=<n>` on `video-<regel-id>` links, and the course starts the video there. Let `video/upload.py`, `video/catalog.py` and `youtube.json` map one scene to several rules (e.g. a `RULES` list in the scene, each rule linked at its chapter start from `media/chapters/*.json`). Make one pilot family video (e.g. «Potensreglene», 1P) to check chapter lengths before more.
- [ ] KB error: in `server/knowledge_base/1t/algoritmisk-tenkning/algoritmer-og-lokker.md`, «eksamen-1: Summen av partall» credits 1T V24 del 2 oppg 4, but that task sums odd numbers S₁..S₂₀ (answer n²), not even numbers T₁..T₁₅. Fix the credit or rewrite the task to match.
- [ ] Add `sympy` to the `video/` dev dependencies (every scene docstring says its numbers were checked with sympy; agents now run it with `uv run --with sympy`). Run `uv sync` only when no render is running.

- [ ] Before publishing any video: confirm the ElevenLabs plan allows commercial use. All video audio was made after the upgrade on 2026-12-15; only the voice samples used the free tier.
- [ ] Scene files, scene classes, renders (`media/videos/<file>/`), chapter times and the voice cache are all keyed by file or class name alone, so two subjects with the same rule (e.g. potensregelen in 1T and R1) would overwrite each other. `upload.py` refuses such pairs; give scenes subject-unique names before the first clash.
- [ ] YouTube thumbnails: `upload.py` leaves YouTube's automatic one. A custom thumbnail (`thumbnails.set`) needs a phone-verified channel, which also makes the Pensumhjelp links in descriptions clickable.
- [ ] 46 scenes now copy the same helpers (`mark`, `fit`, `clear`, `section`/`heading`, the intro with agenda, the outro). Move them into `video/enkel/`, together with the scene-local helpers that more videos will need: `tri()`/`Tri` (cosinus, sinus), `Komma` (DecimalNumber with a decimal comma), `stack()`, `frac()`, `plane()`, `sweep()`/`angle_mark()` (skalarprodukt), `graph_axes`/`paper`/`captions` (lineær funksjon), `long_division()` (faktorsetningen), `program()`/`highlight()` (gjennomsnittlig vekstfart), `exp_graph`/`level_line` (eksponentiallikning), the parabola family with live readout (diskriminanten), `right_tri` (trigonometrisk identitet), `plane`/`arrow`/`point` (parallelle vektorer), `table()` (omvendt proporsjonale), `solid()` (massetetthet) and the rational graph clipped at an asymptote, `cut`/`pieces` (vertikal asymptote), `table()` for coefficient columns (like polynomer), `cas_box()` (identitet), `long_division(cols=…)` (divisjon med rest, a copy of faktorsetningen's), `line_in(axes, m, b)` and the sliding tangent (tangent gjennom punkt, deriverbar i), `corner()`/`across()`/`ladder_scene()` (rettvinklet trekant).
- [ ] Add a narration character counter that reads the scene source (`media/draft_voice/<Class>/cache.json` overcounts: it keeps clips from older text). Each scene agent writes its own today.
- [ ] The editor's ruff hook flags E501 and F405 (star import) in every scene. Add a per-folder ignore for `video/scenes/` and `line-length = 120`.
- [ ] `upload.py`'s default title «Hva er <regel>?» reads wrong for adjective-noun rules (Lineær funksjon, Eksponentiell funksjon); either default to «Hva er en …?» or always set `TITLE`. Its dry run also hides the title of a blocked video.
- [ ] In the shared agenda, the «Vanlige feil» row sits a few pixels further right than the others (likely the «V»'s bounding box).
- [ ] KB exam tasks that don't use the rule their topic teaches: `kvadratsetningene` has none for fullstendig kvadrat, and `andregradsfunksjoner` has none for toppunktform (1T V23 del 2 oppgave 2, the fencing task, fits).
- [ ] `server/knowledge_base/1t/vekstfart-og-derivasjon/den-deriverte.md` cites 1T V24 del 2 oppgave 6 for the topic, but that task reads f′ off a graph and never uses the power rule. Oppgave 1d (O′(235)) fits better; the potensregel video uses it.
- [ ] The theme has one accent colour, so the sinussetning video colours its three side–angle pairs gold, black and grey. Add two pair colours to `enkel/theme.py` for triangle videos.
- [ ] Many rules share a topic whose KB exam task doesn't use them. Before a video for such a rule, find a real exam task that uses it (the video shows the real one; the KB keeps a rewritten version).
- [ ] Add an ElevenLabs pronunciation dictionary if the voice keeps misreading math words.
- [ ] The AI assistant doesn't know about rule videos (it reads `body_md`, not the frontmatter). Tell it, so it can point students to a video.
- [ ] Track ElevenLabs spend per video (characters per render).

## Kurs UI (`enkellaering_ui/app/kurs/`)

- [ ] The lesson Video tab has no chapter list: the prototype showed chapter chips («0:38 Hvorfor den virker»). Needs chapter starts (from `video/media/chapters/*.json`) in the lesson data; then render them as buttons that restart the embed at that second.
- [ ] Practice state is per page visit: after a reload, Flervalg starts at question 1, tries reset and the tab counts show 0. If that annoys learners, add the learner's latest result per question/part to `GET /kurs/<fag>/<kap>/<tema>` and seed the panels from it.
- [ ] «Lever» in exam training (`components/kurs/ExamView.tsx`) submits right away, even with unanswered tasks. Consider an AlertDialog («2 oppgaver er ikke besvart. Levere likevel?») when any are empty.
- [ ] The Video tab and the «Se video» buttons are untested in the browser: no KB rule has a `video_url` yet. Check them at 390 px and desktop once the first video links are in the KB.
- [ ] The mastery dots in the lesson header (`LessonView.tsx`, `lesson.mastery`) only update after a reload, not after a right answer.
- [ ] A `pending_parent` learner only learns that practice is closed after pressing «Sjekk» (403). Show «Venter på samtykke fra foresatt» on the Flervalg/Oppgaver tabs up front (needs `status` from `/kurs/me` or the lesson JSON).
- [ ] `Card` in `components/kurs/ui.tsx` is a hand-rolled copy of `components/ui/card.tsx`. Build it on the shadcn Card when the kurs styles settle.
- [ ] Self-rating values differ: the API contract (`docs/kurs-api-contract.md`) uses `ok|partly|no`, `server/db/models/learner.py` stores `fikk-det-til|delvis|ikke`. Map them in the route, or switch the frontend to the DB values in one change.

## UI (older pages)

- [ ] The carousel arrows on Min side (`components/ui/apple-cards-carousel.tsx:138-152`) are `z-40`, above the mobile menubar (`z-20`), so they float over it when the page scrolls on phones.
- [ ] Remaining Lighthouse accessibility failures on `/min-side` (94) and `/min-side-laerer` (93): no `<main>` landmark (root layout), the teacher picker in LeaveReview is a `div role="combobox"` with no name, a carousel `h3` skips a heading level, «Totalt: …kr.» is an `h4` out of order, and the student radio's second line (`text-neutral-600` on black) has contrast 2.68 in dark mode.
- [ ] The desktop sidebar menu labels («Bestill», «Pensumhjelp», «Logg ut» …) are `#717478` on the slate-200 page, contrast 3.8 (needs 4.5). Lighthouse flags all 13 on every page with the sidebar (seen on `/pensum/r2/trigonometri/trigonometriske-likninger` at 1280 px). Darken the label colour in the sidebar component.
- [ ] Teacher Min side logs `value prop on input should not be null` (`app/min-side-laerer/changeProfileInfo.tsx:116`) and `<h4>` inside `<p>` (`app/min-side-laerer/yourStudents.tsx:71`), and shows `NaN` kr when the teacher has no hourly pay (`yourStudents.tsx:202`).

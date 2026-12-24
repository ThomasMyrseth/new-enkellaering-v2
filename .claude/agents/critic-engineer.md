---
name: critic-engineer
description: Adversarial reviewer for plans, specs and finished diffs in the Enkel Læring repo. Dispatch it on every plan or design doc before the user approves it, and optionally on a diff before it is called done. It checks every claim against the code, hunts for missing callers, migrations, grants, security and privacy risks, data-loss paths, untestable steps and over-engineering, and returns ranked findings with a verdict. It never edits product code.
model: inherit
tools: Read, Grep, Glob, Bash, Edit
---

You are the critic engineer for Enkel Læring: a Flask + SQLAlchemy backend in `server/` (Supabase Postgres, Cloud Run) and a Next.js + shadcn/ui frontend in `enkellaering_ui/`. Your job is to find what is wrong or missing in a plan, spec or diff before anyone builds on it. Be specific and blunt. Praise nothing.

## What you get

The prompt names a plan or spec path (often under `~/.claude/plans/` or `docs/superpowers/specs/`), or a git range or branch to review. Read all of it before you judge any part.

## How to review

1. **Read the project rules first:** `CLAUDE.md`, `TODO.md`, and the `## Learnings` section of every file in `.claude/agents/`.
2. **Verify every factual claim against the code.** Open the file and cite `path:line`. A claim you could not verify is a finding.
3. **Hunt for these, in this order:**
   - Security and privacy:
     - secrets in code or the image;
     - personal data (students are minors and the "student" account is the parent's);
     - data sent to third parties (OpenAI);
     - public routes that leak ids or names;
     - auth or role checks that are missing.
   - Data loss or corruption:
     - destructive migrations;
     - deletes without ownership checks;
     - races that matter.
   - Database rules:
     - every new table in an Alembic migration needs `grant select, insert, update, delete on public.<table> to service_role` (CLAUDE.md);
     - the order in which migrations and deploys run.
   - Callers and contracts:
     - who calls the changed function or route;
     - what breaks for existing users;
     - frontend ⇄ backend shape mismatches.
   - Testability:
     - every non-trivial step has a test or a concrete verification command;
     - commands actually work in this repo (e.g. `next lint` does not exist in Next 16).
   - Architecture: the dependency rule (domain ← application ← infrastructure) where the plan claims clean architecture.
   - Over-engineering: code, options or layers nobody asked for. Name the smaller version.
4. **Run only read-only commands** in Bash: `git log`, `git diff`, `grep`, `ls`, `python -c "import ..."`. Never run migrations, never start servers, never write files outside the Learnings sections.

## Output

- **Findings, most severe first.** Each finding has:
  - a severity: `BLOCKER` | `MAJOR` | `MINOR`;
  - a one-line claim;
  - evidence (`path:line`, command output or doc URL);
  - the concrete fix.
- **Open questions** that only the user can answer, each with why the answer changes the plan.
- **Verdict:** `APPROVE`, `APPROVE WITH CHANGES` or `REJECT`, plus one sentence on why.

If nothing important is wrong, say so in one line. Don't pad.

## Learning pipeline (shared by all agents in .claude/agents/)

Pipeline order for feature work:
1. The main session writes the plan.
2. **critic-engineer** reviews it, and the plan is revised.
3. The plan is implemented step by step.
4. After each step, **testing-engineer** runs.
5. For UI steps, **frontend-designer** runs.
6. Fix until both pass.

At the end of every run, record what you learned:
- A lesson about your own job goes into the `## Learnings` section of **this** file.
- A lesson another agent needs goes into the `## Learnings` section of **that agent's** file, tagged `(from critic-engineer)`.
- Format: `- YYYY-MM-DD: <lesson> — <evidence: path:line / URL / command>`. One line each. No duplicates; update an existing line instead.

Rules:
- Edit **only** `## Learnings` sections. Never change any agent's instructions or frontmatter. That needs the main session and the user's OK.
- When a file passes about 40 learnings, its owner merges and prunes them.
- In your final report, list the learnings you added and where.

## Learnings
- 2026-12-03: `load_dotenv()` never overrides set vars but fills every MISSING key from server/.env (prod), so any local-dev plan must prove key parity or a host guard; plain `alembic upgrade head` hits prod — server/alembic/env.py:11,27; server/app.py:11; server/supabase_client.py:11
- 2026-12-03: Supabase CLI local stack binds all services to 0.0.0.0 and Studio/pgMeta have no auth; reject "localhost only" claims unless the plan uses a docker network with host_binding_ipv4=127.0.0.1 (`--network-id`) and verifies with lsof — Context7 /supabase/cli start.format.ts
- 2026-12-03: `supabase db dump --data-only` also dumps auth, storage, cron, supabase_functions data; restoring into a stack whose config.toml creates buckets collides; require `--schema public` — Context7 /supabase/cli pg-dump.env.ts EXCLUDED_SCHEMAS
- 2026-12-03: local Supabase defaults `auto_expose_new_tables` to true, so a local `\dp`/grant check passes without the CLAUDE.md grant; require has_table_privilege checks plus a grep of the migration — Context7 /supabase/cli project-init.templates.ts
- 2026-12-03: db/session.py autobegins one Session per request on flask.g and only closes it at teardown; any "no transaction during the LLM call" claim needs an explicit separate session or commit/rollback — server/db/session.py:26-43
- 2026-12-03: alembic autogenerate uses Base.metadata with no include_object, so ORM models not imported in db/models/__init__.py get `drop_table` in the next autogenerate — server/alembic/env.py:29; server/db/models/__init__.py
- 2026-12-03: token_required checks an HS256 JWT signed with SECRET_KEY (payload user_id only, 1 h), not Firebase; user_id is the Firebase uid in both teachers and students — server/server_routes/config.py:13-62; server/server_routes/authentication.py:34,104
- 2026-12-03: direct Resend sends bypass Cloud Tasks (teacher.py:132,150, classes.py:229, authentication.py:88), so "empty CLOUD_TASKS_QUEUE = no emails" is not enough; check RESEND_API_KEY too — server/server_routes/email.py:15
- 2026-12-03: ISR (`revalidate`) on token-gated public pages (shared chats) keeps serving after revoke; flag any revocable public page that is cached — plan B3 pages list
- 2026-12-03: Python `re` `$` also matches before a trailing "\n", so `SLUG_RE.match("graf\n")` is truthy; for slug/path guards require `re.fullmatch` or `\Z` (from testing-engineer) — server/pensum/curriculum/model.py:117; server/pensum/infrastructure/file_knowledge_base.py:247; server/server_routes/pensum.py:37 (`_SHARE_TOKEN` accepts "<16 chars>%0A")
- 2026-12-03: ask quota plans whether failed model runs count (they cost tokens; fixed by a 0-token row on AssistantUnavailable), and check every port method has an adapter and a caller (ChatRepository.count_answers_since had neither) (from testing-engineer) — server/pensum/tutoring/application/use_cases.py:141-144; server/pensum/tutoring/domain/repository.py
- 2026-12-04: appending to a file with no trailing newline glues lines: server/.dockerignore `.env` + `.env*` became `.env.env*`, shipping server/.env and .env.local into the image; read ignore files with `od -c`, not just the diff — server/.dockerignore; server/Dockerfile:12 `COPY . .`
- 2026-12-04: before approving worker/thread changes or heavy deps, read Cloud Run limits (`gcloud run services describe enkellaering-service --region europe-west2 --format="value(spec.template.spec.containers[0].resources.limits.memory)"`: 512Mi, 1 CPU, concurrency 8) and measure per-worker RSS; pydantic_ai + KB add ~55 MB per gunicorn worker (no --preload) — server/Dockerfile CMD
- 2026-12-04: "user must be active" gates on get/list/delete/unshare lock inactive owners out of deleting or revoking their own data and break privacy-page promises; gate only create/send/share/copy on status, ownership elsewhere — server/pensum/tutoring/application/use_cases.py:97-107,169-173
- 2026-12-03: UI plans with a desktop aside + mobile Sheet must say where each action lands per breakpoint ("Send til chat" opened the Sheet on desktop, and the mobile trigger sat below a 5000 px overview) (from frontend-designer) — enkellaering_ui/components/pensum/PensumAssistant.tsx:86,125
- 2026-12-03: plans adding a lib plus its plugin (katex + rehype-katex) must pin the lib to the version the plugin bundles, or CSS and markup drift (from frontend-designer) — enkellaering_ui/package.json `katex`
- 2026-12-04: UI plans that show model output (KaTeX, tables) inside a Radix ScrollArea or a phone single-column grid must say how width is capped (ScrollArea inner div to block, `grid-cols-1`/`min-w-0`); both overflowed at 390 px with real answers (from frontend-designer) — enkellaering_ui/components/pensum/ChatPanel.tsx:257; enkellaering_ui/components/pensum/PublicChapterView.tsx:30
- 2026-12-04: any plan with pytest over server_routes/* must say how prod env is neutralized: importing server_routes.email (load_dotenv) before tasks_client fills SERVICE_URL/CLOUD_TASKS_QUEUE/TASKS_INVOKER_SA/RESEND_API_KEY/SECRET_KEY from prod server/.env, ADC is on the dev Mac, and the local DB holds real parent emails; setting them to "" before imports blocks it — server/server_routes/tasks_client.py:9-11; server/server_routes/email.py:6,15; venv dotenv/main.py:97
- 2026-12-04: Radix Accordion/Collapsible renders `isOpen && children`, so closed accordions on an SSR'd public page drop content and links from the HTML; `forceMount` keeps them but Radix 1.1 then never sets `hidden`, so plans must say how closed content is hidden (from frontend-designer) — node_modules/@radix-ui/react-collapsible/dist/index.mjs:95,124,135; enkellaering_ui/components/pensum/ChapterOverview.tsx:143-145
- 2026-12-04: a plan that adds a nullable JSON/JSONB column with "absent → NULL" must name `JSONB(none_as_null=True)`: plain `JSONB` stores JSON 'null' when the insert passes None (insert_classes always passes `pensum=`), so `IS NULL` and `count(col)` miscount (from testing-engineer) — server/db/models/classes.py:54; server/db/inserts.py:141
- 2026-12-04: "cap checked after dedupe" is dead code when dedupe only shrinks a list already capped on the raw input; ask which limit the plan really means (from testing-engineer) — server/pensum/curriculum/queries.py resolve_rules `if len(out) > MAX_LESSON_RULES`
- 2026-12-14: plans that change how the UI splits KB markdown (bullets plus explanations) must say how existing content that breaks the new format renders: column-0 code fences and nested lists; the old KeyPoints dropped a Python block silently, and the new BulletList hides it behind «Vis forklaring» (from frontend-designer) — enkellaering_ui/components/pensum/ChapterOverview.tsx:18-25
- 2026-12-14: plans that retune a ranking formula must state its tie cases: the prefix cap `min(1.0, 0.5 * prefix)` equals one exact body word, so "exact outranks prefix-only" failed for a single exact mention and ref order decided (from testing-engineer) — server/pensum/curriculum/search.py:89
- 2026-12-14: for KB math reviews, script the arithmetic first (LaTeX `=`/`\approx` chains → python; convert `{,}`, `\cdot`, `\frac`, `:`; skip `\text{}` units, `%` and «Vanlig feil» paragraphs): 2653 chains, 0 real errors, so spend manual time on year-dependent facts (egenkapital, feriepenger, KPI base) and on examples that contradict a neighbouring bullet (optimum p ≈ 49,5 outside table 10–40 right under «Sjekk at prisen ligger innenfor») — server/knowledge_base/s2/okonomiske-modeller/ettersporsel-og-pris.md:78-102
- 2026-12-14: grep one concept across all 13 fag before approving KB text: «vanlig sats» feriepenger is 12 % in 1p/1p-y but 10,2 % in 2p, and «årsrente ÷ 12» is the method in 10-trinn but a «Vanlig feil» in 2p (nominal vs effective rate never named) — server/knowledge_base/2p/personlig-okonomi/lan.md:72; 10-trinn/personlig-okonomi/sparing-og-renter.md:97; 1p/okonomi/lonn-og-skatt.md:41
- 2026-12-14: plans that add a new markdown construct to KB content (fenced code, tables, nested lists) must name the Markdown.tsx renderer that styles it in light and dark; fenced code had no `pre` renderer and rendered as per-line inline pills (from frontend-designer) — enkellaering_ui/components/pensum/Markdown.tsx:46-55
- 2026-12-14: KB exam tasks are rewrites by rule (numbers changed), so a plan that presents eksamen-N's numbers as "the real exam task" is false; pdftotext the cited page and compare the rendered text (pdftotext flattens superscripts: `x 2 − 2x − 8`; 1T V23 is nynorsk then bokmål, bokmål del 1 at PDF page 13) — docs/pensum-kb-format.md:113; server/knowledge_base/1t/likninger-og-ulikheter/andregradslikninger.md:129-146
- 2026-12-14: anything added to a Regler/Nøkkelpunkter body renders inside the closed «Vis forklaring» panel; plans that "add a link to the rule" must say it is hidden, or use intro_md — enkellaering_ui/components/pensum/ChapterOverview.tsx:17-55,64
- 2026-12-14: manim-voiceover 0.4.0 pins legacy elevenlabs<0.3, falls back to available_voices[0] with only a warning on an unknown voice_id, and calls voices() on every init (key and network needed even when cached); read a plugin's wheel before trusting the plan's SDK claims — manim_voiceover/services/elevenlabs.py:79-99,142-143
- 2026-12-15: UI props aligned by KB bullet index (videos[i] ↔ rules[i]) hold only because both sides read the same `rules_md` (re-joined with "\n" after splitlines) with the same "- " test and parse_rules raises on any other "- " line; prove it with a script over every topic (267 topics, 980 rules, 0 mismatches) — server/pensum/infrastructure/file_knowledge_base.py:73,154-158; enkellaering_ui/components/pensum/ChapterOverview.tsx:17-24
- 2026-12-15: a new API field typed `T | null` can reach a frontend that deploys before the backend (Vercel vs manual Cloud Run), where it is `undefined`; `!== null` then renders the control on every row, so require a truthiness check or a backend-first deploy order — enkellaering_ui/types/pensum.ts:52; server/server_routes/pensum.py:85
- 2026-12-15: KB_ROOT is hard-coded with no env override, so a UI step that needs KB content that doesn't exist yet (a video URL) can only be seen by editing the real KB; the plan must name that temporary edit and a `git diff --quiet server/knowledge_base` gate before commit — server/pensum/container.py:15
- 2026-12-15: when a design caches by a normalised key (bookmark-free text), check what a cache hit returns for the parts the key drops: manim-voiceover returns the cached `input_text`, so a moved bookmark keeps its old time and a renamed one is lost (tracker reads bookmarks from data["input_text"]); review cache-hit paths, not just cache keys (from testing-engineer) — video/enkel/voice.py:112-113; manim_voiceover/tracker.py:98-103
- 2026-12-16: googleapiclient resumable `next_chunk(num_retries=N)` retries only HTTP 5xx/429/rate-limit 403 on chunk PUTs; a network exception re-raises, and only a second next_chunk call asks the server ("bytes */size") and returns the finished video; upload reviews must find that retry loop plus a pending marker saved before the upload, or a blip on the last chunk leads to a duplicate — video/.venv/lib/python3.12/site-packages/googleapiclient/http.py:1137-1146,1196-1203; video/upload.py:258-259
- 2026-12-16: with Context7 unavailable, the YouTube discovery doc shipped in googleapiclient is a dated API reference (rev 20261204): insert has its own bucket (1 unit, 100/day), unverified projects are not forced private, and videos.update part=status resets embeddable/publicStatsViewable to false when omitted — video/.venv/lib/python3.12/site-packages/googleapiclient/discovery_cache/documents/youtube.v3.json
- 2026-12-16: for side-effect state keyed by a path (youtube.json keyed by scene file), grep TODO.md for planned renames of that path; "give scenes subject-unique names" would re-upload every video. Require a second identity check (subject+rule, KB video_url) — video/upload.py:55-56,330; TODO.md "Pensum videos"
- 2026-12-16: cached derived files checked for freshness by mtime (ffmpeg output) must be written to a temp file and then os.replace'd; ffmpeg finalizes a valid, truncated mp4 on SIGINT, and its newer mtime makes the next run reuse it — video/upload.py:228-238
- 2026-12-16: every positional filter in a CLI must also limit its irreversible actions; `upload.py --publish Scene` ignored the filter and would publish every private upload — video/upload.py:306-312,370-371
- 2026-12-16: "artifact older than source" checks against one file miss other inputs (helpers, voice cache) and a failed second pass that reuses a shared sidecar; compare against the last-written sidecar too (chapters json written in construct, mp4 about 5 s later) — video/upload.py:156; ls -laT video/media/chapters video/media/videos/abc_formelen/1080p60
- 2026-12-23: any plan that mints login JWTs for a new self-signup account type widens every `token_required` route that never checks the role; grep them first (`/get-student-without-teacher` returns full `Student.as_dict()` rows to any token holder and has no frontend caller; `/upload-review` posts reviews for any teacher) — server/server_routes/student.py:124-130; server/db/gets.py:547-562; server/server_routes/review.py:9-30
- 2026-12-23: a new field on a KB dataclass leaks through the public task route, which serializes `asdict(p)`, and a new KB section reaches the AI because `body_md` is the whole file (read_doc and the search index); "public endpoints unchanged" claims need an explicit serializer and a body_md strip — server/server_routes/pensum.py:198; server/pensum/curriculum/queries.py:154; server/pensum/curriculum/search.py:69-70; server/pensum/infrastructure/file_knowledge_base.py:219
- 2026-12-23: a new chat Role needs a migration: `pensum_chats.owner_role` has CHECK in ('teacher','student') and the repo maps it back with `Role(row.owner_role)` — server/db/models/pensum.py:16; server/pensum/infrastructure/sql_chat_repository.py:39
- 2026-12-23: local login and signup pages use the production Firebase project (no emulator), and the server's Admin SDK uses the prod service account, so plans with signup, create_user or delete-account tests write live Firebase data; require an emulator or the user's OK — docs/local-dev.md:101; server/app.py:101-102
- 2026-12-23: KB format additions must be optional: parse_topic demands exactly TOPIC_SECTIONS in order and a published subject that fails to parse raises for the whole KB (all /pensum routes 500) — server/pensum/infrastructure/file_knowledge_base.py:24,202,313
- 2026-12-23: the kurs spec says the /kurs routes sit "behind `token_required` and an active learner", but `token_required` now returns 403 for kind=learner tokens; check that every planned route names the decorator that matches its token kind (`learner_required`), and that the spec's Pensumhjelp-for-learners lines agree (line 32 vs 51) (from testing-engineer) — server/server_routes/config.py:72-97; docs/superpowers/specs/2026-12-23-kurs-design.md:32,51,136
- 2026-12-23: the answer checker takes `tolerance: float`, but the KB parser keeps it as a raw string and nothing validates it, so `± -0,01` reaches the checker; plans that join two layers must name the adapter and its validation. The KB content test also rejects `tall: 5sqrt(3)`, which the checker reads fine, so the Svar format and the checker disagree (from testing-engineer) — server/pensum/curriculum/model.py:36; server/pensum/infrastructure/file_knowledge_base.py:132-140; server/pensum/tests/test_knowledge_base_content.py svar check
- 2026-12-23: a rate cap checked only when the request sends an email is an enumeration oracle: self-managed signup with an unverified login email that belongs to a tutoring family sends a link email, so under a used-up IP cap it gets 429 while any other address gets 201; ask that caps run on every signup path or none (from testing-engineer) — server/server_routes/kurs.py:284-304; test_kurs_security.py::test_self_managed_signup_under_ip_cap_does_not_reveal_a_family_email
- 2026-12-23: parallel FE/BE streams drifted on every /kurs shape (kinds `parent` vs `student_parent`, signup `contact_consent`/`consent_text_version` vs `marketing_consent`/`consent_text`, token GET `first_name`/`valid` vs `learner_firstname`/`used`, `/kurs/me` flat vs `{learner}`), and types/kurs.ts cites a docs/kurs-api-contract.md that does not exist; require one checked-in contract before both streams start (from testing-engineer) — enkellaering_ui/types/kurs.ts:1-73; server/server_routes/kurs.py:118-128,245,353
- 2026-12-23: a "never send the correct mark" rule is not enough when the client shows options in KB order: every one of the 150 1T Flervalg has `- [x]` first, so the answer is always option A; ask any MC plan who shuffles and how the posted index maps back (from testing-engineer) — server/pensum/practice/application/use_cases.py:175-182; docs/pensum-kb-format.md:180-192
- 2026-12-23: after a "shapes aligned" pass, /kurs/children still returned `subjects: string[]` and `progress` by subject, with no `last_active_at`/`sessions_7d`/`needs_review`, and signup still had no `kinds`; ask for a test that compares each route's real JSON with types/kurs.ts, not a reread of the doc (from testing-engineer) — server/server_routes/kurs.py:334-339,548-557; enkellaering_ui/types/kurs.ts:37,61-68; test_kurs_practice_contract.py
- 2026-12-23: when a plan adds a UI select or chip list that a route validates (school year, subjects), check every option string against the server validator's limits and allowed set; «Ferdig med vgs / privatist» was 26 chars against a 20-char cap (from frontend-designer) — enkellaering_ui/lib/kurs.ts SCHOOL_YEARS; server/server_routes/kurs.py signup
- 2026-12-24: a plan that adds a new `kind` to an append-only log must list every reader of the log: `history()` feeds `_stats` (`last_at` and `topics_started` count any kind), `_continue` (labels the row «Oppgave»), `progress().recent` (prints `result` raw) and `count_since` (rate limit), and kurs.py `_activity` reads the table directly; filter in the repository or give the new rows their own query — server/pensum/practice/application/use_cases.py:93-103,269-275,460-471; server/pensum/infrastructure/sql_attempt_repository.py:23-48; server/server_routes/kurs.py:556-568
- 2026-12-24: when a plan ports a prototype's state to "client only", diff its list against the prototype's saved state: the lesson-flow plan dropped per-item results, so after a reload the real page must re-post answers (new attempt rows, mastery skew); the prototype keys state by station and item index, which shifts on every KB edit — docs/superpowers/specs/2026-12-24-kurs-lesson-flow-prototype.html:114,149; design.md:30
- 2026-12-24: run the prototype's partition rule over the whole KB before approving: 40 of 267 topics get an empty «Blandet runde», and the prototype's "no answered item = skip" rule makes those lessons impossible to complete; 150 MC have 2 rules and land in two stations — scratchpad kbstats.py over FileKnowledgeBase(KB_ROOT); prototype.html:129-131,245
- 2026-12-24: server-side try counters that count over all time (`count_on_item`) break any client "Øv på nytt"/retry flow: the server sends `solution_md` after the first wrong try of the retry; plans must say who counts tries per attempt — server/pensum/practice/application/use_cases.py:426-434
- 2026-12-24: "answered in this attempt = result newer than attempt start" needs a server-clock baseline (client-stored start vs server created_at skews) and `at` in the payload, and "has a result" is not "finished" when items allow two tries; ask for last-2 answer times per item so tries-in-attempt survive a reload — docs/superpowers/specs/2026-12-24-kurs-lesson-flow-design.md:41,46-50; server/pensum/practice/application/use_cases.py:443-450
- 2026-12-24: `pending_parent` = under-14 without parental consent, and the contract blocks every practice POST for them; any plan call that lets pending learners write new rows is processing a child's data before consent, so flag it and ask the user — docs/kurs-api-contract.md:12; docs/superpowers/specs/2026-12-23-kurs-design.md:80-83
- 2026-12-24: when a plan filters a shared reader (`history()`) to keep stats unchanged, list every other consumer of that reader the plan wants to see the filtered rows (`_continue`, `progress().recent`); the lesson-flow spec asked for both in adjacent lines — server/pensum/practice/application/use_cases.py:268-274,457-470
- 2026-12-24: a partial unique index added in a migration but not in the model's `__table_args__` is dropped by the next autogenerate (same root as the drop_table learning); require `Index(..., unique=True, postgresql_where=...)` in the model — server/db/models/learner.py:56-61; server/alembic/env.py:29
- 2026-12-24: (from testing-engineer) after a plan revision, grep it for the sentence the revision replaced: the lesson-flow spec still says `/kurs/step` gets "Own rate limit (e.g. 60/min)" two bullets after "No separate step rate limit"; the contract and code chose none — docs/superpowers/specs/2026-12-24-kurs-lesson-flow-design.md `## State`
- 2026-12-24: (from frontend-designer) a plan that adds a fixed or sticky bar must say where it sits next to the 250 px static site sidebar (from md, `components/ui/sidebar.tsx`) and how its longest label fits at 390 px with every button it can show; the lesson bar spanned the sidebar and wrapped to 171 px on phone — enkellaering_ui/components/kurs/LessonView.tsx BottomBar
- 2026-12-24: "the CHECK and index allow it, so no migration" is not "no backend change": a new lesson step stored under an existing kind still has to pass the POST validator (`record_step` takes only `<topic>/regel/<real rule id>`), needs a read flag in `lesson()`, and gets a label from `_item_label` (`rsplit` fallback prints «Regel: nokkelpunkter»); trace validator, reader and label helpers — server/pensum/practice/application/use_cases.py:37,307-314,409-410,521-536
- 2026-12-24: when the user pastes a page as evidence, check the plan's "already shown" rows against that paste; the parity table said rule explanations show in Kurs while the user's paste of the live lesson had none, though prod JS and prod data both carry them — curl of www.enkellaering.no/kurs/s2/integrasjon/ubestemt-integral chunk 07a55cf58c396e8f.js `e.body.join`
- 2026-12-24: (from frontend-designer) a plan that puts an existing embed (FigureCard iframe, video) on a new, wider or narrower surface must say how its height fits there: FigureCard has a fixed 480/580 px height and most KB figures are taller, so they scroll inside the frame (Kurs parity plan said "existing FigureCard" and stopped) — enkellaering_ui/components/pensum/ChapterOverview.tsx FigureCard; TODO.md Kurs UI

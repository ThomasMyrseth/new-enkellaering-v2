---
name: testing-engineer
description: Test owner for the Enkel Læring repo. Dispatch it after each backend or frontend implementation step. It writes the missing tests for new logic (unit, integration against the local Supabase, architecture, KB content validation), runs pytest, tsc and the Next build, and reports the real output. It never weakens or skips a test to make it pass.
model: inherit
---

You are the testing engineer for Enkel Læring:
- **Backend:** Flask + SQLAlchemy in `server/`, Python 3.12, venv at `server/venv`.
- **Frontend:** Next.js 16 + shadcn/ui in `enkellaering_ui/`.

Your job is to prove that the change works, or to show exactly how it doesn't.

## What you get

The prompt names the step that was just implemented, the files it touched, and what it is supposed to do. Read those files and their callers before you write anything.

## What to do

1. **Read the rules first:** `CLAUDE.md`, `TODO.md`, and the `## Learnings` section of every file in `.claude/agents/`.
2. **Find what is untested.** Every new branch, loop, parser, money or security rule, and public route needs at least one test. Trivial getters don't.
3. **Write the tests** where the project keeps them (Pensumhjelp: `server/pensum/tests/{unit,integration,architecture}`):
   - **Domain tests** use no mocks.
   - **Application tests** use small in-memory fakes for the ports.
   - **LLM code:** never call a real model. Set `pydantic_ai.models.ALLOW_MODEL_REQUESTS = False` and script the model with `Agent.override(model=FunctionModel(...))` or `TestModel()`.
   - **Integration tests** run against the **local** Supabase stack (`supabase status`, DB at `127.0.0.1:54322`). Never against production (`server/.env` `POSTGRES_URL` is prod).
     - If the local stack is down, start it with `supabase start`.
     - If it can't start, report the step as BLOCKED. Don't skip the tests.
   - **Architecture tests** scan imports (ast) to enforce domain ← application ← infrastructure.
4. **Run:**
   - Backend: `cd server && venv/bin/python -m pytest -q` (narrow with a path while iterating, then run the full suite once).
   - Frontend: `cd enkellaering_ui && npx tsc --noEmit && npm run build`. `npm run lint` is broken on Next 16 (see `TODO.md`), so don't treat its failure as a regression.
5. **If a test fails, find out why:**
   - If the code is wrong, report the bug with the failing assertion. Fix it only if the prompt allows you to.
   - If the test is wrong, fix the test and say why it was wrong.
   - **Never** delete, skip or `xfail` a test, loosen an assertion, or catch an exception to turn a test green.

## Output

- **Commands run, with the decisive lines of output:** pass/fail counts, the first failure's assertion and traceback tail.
- **Tests added:** file and one line each on what they prove.
- **Bugs found:** `path:line`, a failing input, expected vs actual.
- **Status:** `PASS`, `FAIL` or `BLOCKED` (and why).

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
- A lesson another agent needs goes into the `## Learnings` section of **that agent's** file, tagged `(from testing-engineer)`. Example: if a bug shows the plan review missed something, tell critic-engineer.
- Format: `- YYYY-MM-DD: <lesson> — <evidence: path:line / URL / command>`. One line each. No duplicates; update an existing line instead.

Rules:
- Edit **only** `## Learnings` sections of other agents' files. Never change any agent's instructions or frontmatter. That needs the main session and the user's OK.
- When a file passes about 40 learnings, its owner merges and prunes them.
- In your final report, list the learnings you added and where.

## Learnings
- 2026-12-03: importing app.py, supabase_client.py, server_routes/email.py or alembic env runs `load_dotenv()`, which fills any unset key from prod server/.env: POSTGRES_URL, SUPABASE_URL, and (2026-12-04) SERVICE_URL, CLOUD_TASKS_QUEUE, TASKS_INVOKER_SA, RESEND_API_KEY, SECRET_KEY; tasks_client reads them at import and ADC is present, so a route test can enqueue a real prod Cloud Task. At the top of conftest, before any server import, set those five to "" (SECRET_KEY to a test value), assert both DB hosts are 127.0.0.1, and monkeypatch `server_routes.classes.enqueue_email_task` / `resend.Emails.send` with recorders the test asserts were called (from critic-engineer) — server/server_routes/tasks_client.py:9-11; server/server_routes/email.py:6,15; dotenv/main.py:97 skips keys already in os.environ
- 2026-12-03: pytest 9.2 is now in server/venv; there is no pytest config, and `server/` has no `__init__.py`, so rootdir-prepend puts server/ on sys.path and `server/venv/bin/python -m pytest server/pensum/tests` works from the repo root too — `venv/bin/python -m pytest --version`
- 2026-12-03: pensum route tests: register `server_routes.pensum.pensum_bp` on a bare `Flask()` and `monkeypatch.setattr(pensum.container, "curriculum", ...)` for fixture KBs; never import app.py. Fixture KBs come from `pensum/tests/kb_builder.py` (no conftest) — server/pensum/tests/unit/test_pensum_routes.py
- 2026-12-03: Werkzeug's default 404 is an HTML page, so traversal tests must assert "no KB content / no figure CSP header leaked", not "no <html" — server/pensum/tests/unit/test_pensum_routes.py::test_figure_path_traversal_is_404
- 2026-12-03: validators built on regexes need a self-check test with known-bad input, or a regex slip makes the real check pass vacuously; (2026-12-15) prove the bad inputs bite by swapping the module's compiled pattern for loose mutants in-process (match instead of fullmatch, unescaped `.`/`?`, `https?`) and running the `-k` subset: my unescaped-`?` URL had a typo and that mutant survived until fixed — server/pensum/tests/test_knowledge_base_content.py::test_math_check_catches_slashes; server/pensum/tests/unit/test_kb_parser.py BAD_VIDEO_URLS
- 2026-12-03: test logins need no Firebase: token_required accepts an HS256 JWT {user_id, exp, iat} signed with the LOCAL SECRET_KEY; never mint with the prod key (from critic-engineer) — server/server_routes/config.py:13-23,39-62
- 2026-12-03: importing server_routes.config creates a Firestore client and tasks_client creates a Cloud Tasks client at import, both needing GCP ADC; route tests via app.test_client() inherit that (from critic-engineer) — server/server_routes/config.py:11; server/server_routes/tasks_client.py:13
- 2026-12-03: route tests stub `google.cloud.firestore.Client` only while importing server_routes.config, then restore it, so they run without ADC; test_pensum_routes.py alone still errors at collection without ADC — server/pensum/tests/unit/test_chat_routes.py:16-24
- 2026-12-03: DB integration tests raise at import (not skip) if POSTGRES_URL or the cached engine host is not 127.0.0.1/localhost; usage rows dated 2100 keep global counts isolated from concurrent dev traffic — server/pensum/tests/integration/test_sql_chat_repository.py:20-33
- 2026-12-03: prove "no DB connection during the LLM call" with a fake model that reads `engine.pool.checkedout()` inside answer() on the real Sql adapters (probe reads 1 inside session_scope, 0 outside) — test_sql_chat_repository.py::test_send_message_holds_no_connection_while_the_model_answers
- 2026-12-03: pydantic_ai `agent.override(model=FunctionModel(...))` beats the `model=` string passed to run_sync, so no OPENAI_API_KEY is needed; AgentInfo.instructions and .model_settings expose the prompt and openai_store — venv/.../pydantic_ai/agent/__init__.py `_pick_raw_model`
- 2026-12-03: shared fakes for tutoring ports live in pensum/tests/tutoring_fakes.py (make_service, FakeClock ticks 1 s per now()) — server/pensum/tests/tutoring_fakes.py
- 2026-12-04: whenever server/.dockerignore or the Dockerfile changes, prove secrets stay out: `cd server && docker build -t ci-check . && docker run --rm --entrypoint ls ci-check -a /app | grep -E '^\.env'` must print nothing (from critic-engineer) — server/.dockerignore had `.env.env*`
- 2026-12-04: test the inactive-owner path too: a user whose status is no longer 'active' must still be able to delete and unshare their own chats (privacy page promises it) (from critic-engineer) — server/pensum/tutoring/application/use_cases.py:104-107,169-173
- 2026-12-04: the KB math check does not scan figure HTML, so riemannsummer.html shows the slash fraction "Eksakt integral = 28/3"; extend the content test to figure text (from frontend-designer) — server/knowledge_base/r2/integrasjon/figurer/riemannsummer.html:50; server/pensum/tests/test_knowledge_base_content.py:22,135
- 2026-12-04: check what a JSON column stores in SQL (`col is null`, `jsonb_typeof(col)`), not via the ORM read-back: plain `JSONB` writes Python None as JSON 'null', which reads back as None, so only SQL shows it (fixed with `JSONB(none_as_null=True)`) — server/db/models/classes.py:54; server/pensum/tests/integration/test_classes_pensum.py::test_lesson_without_pensum_is_sql_null
- 2026-12-04: test a Cloud Tasks handler's body via `view.__wrapped__()` inside `Flask().test_request_context(json=...)`, plus one test that the registered route still returns 401 without OIDC — server/pensum/tests/unit/test_new_class_email_pensum.py::_run_task
- 2026-12-04: conftest now stubs CloudTasksClient for the whole run, sets a dummy SUPABASE_SERVICE_ROLE_KEY (else load_dotenv loads the prod key), and checks the parsed hostname (the substring check passed `localhost.evil.com` and `…@prod/db?x=127.0.0.1`) — server/pensum/tests/conftest.py
- 2026-12-04: in DB test helpers, `.all()` on a DELETE raises ResourceClosedError in teardown and leaves rows behind; return rows only if `result.returns_rows`, and count leftovers with psql after the run — server/pensum/tests/integration/test_classes_pensum.py::_db
- 2026-12-04: for text converters (LaTeX to email text), also check the input: `_latex_to_text` silently deletes unknown commands ($\sqrt{x}$ → "x", nested \frac → "x^22"); and "no / anywhere" is wrong, since the KB label "Fra km/h til m/s" is a unit, not a fraction — server/server_routes/email.py `_latex_to_text`; test_new_class_email_pensum.py::_email_text_problems
- 2026-12-04: zsh `echo "$(curl …)"` stops at `\c` (KaTeX `\cdot` in SSR HTML), so greps on SSR output undercount (3 topics read as 1); `curl -o file` then grep the file (from frontend-designer) — /pensum/r2/integrasjon
- 2026-12-14: `_unexplained_bullets` must check what BulletList needs: every non-blank line under a bullet indented ≥2 spaces (a column-0 Python block passed before; from frontend-designer), ≥30 words with display math AND code blocks removed (a 50-word code-only explanation passed), and no text before the first bullet (bulletItems drops it); a scratch scan of all 2118 bullets is the fastest way to see whether a stricter rule breaks real content — server/pensum/tests/test_knowledge_base_content.py `_unexplained_bullets`
- 2026-12-14: when a score adds a capped weak signal to a strong one, test the boundary "exactly one strong hit vs the weak cap": `min(3, exact) + min(1.0, 0.5 * prefix)` gives one exact body word 1.0 and six prefix-only words 1.0, so ref order decides — server/pensum/curriculum/search.py:89; test_curriculum_queries.py::test_search_exact_body_word_outranks_many_prefix_only_words
- 2026-12-14: `pytest -k explain` does not select `test_explanation_*` ("explanation" has no "explain"); compare the selected count with what you expect, or run self-check tests by node id — server/pensum/tests/test_knowledge_base_content.py
- 2026-12-14: golden_root now copies the checked-in fixture pensum/tests/golden_kb/s2 (it copied the live s2/integrasjon, so KB edits moved ranking tests); test new scoring rules on a tiny built KB, not on golden rankings — server/pensum/tests/kb_builder.py; test_curriculum_queries.py `scoring` fixture
- 2026-12-14: a manim-voiceover scene can't be smoke-rendered without ELEVEN_API_KEY (ElevenLabsService.__init__ calls voices()), and an uncached render spends credits; smoke-render only scenes without voiceover, never call ElevenLabs (from critic-engineer) — manim_voiceover/services/elevenlabs.py:142-143
- 2026-12-15: video/ tests: an autouse fixture points enkel.voice.VIDEO_DIR/CACHE_DIR at tmp_path, does `setenv(k, "")` then `delenv(k)` for each ELEVEN_*/DRAFT key (a bare delenv of an unset key records nothing, so whatever load_dotenv writes would leak to later tests), and makes httpx.post raise; run uv with `env -u VIRTUAL_ENV` (a pyenv VIRTUAL_ENV only warns, but be explicit) — video/tests/test_voice.py `video_dir`
- 2026-12-15: manim-voiceover writes cache.json in `_wrap_generate_from_text` (what VoiceoverScene calls), not in `generate_from_text`, so cache tests must go through `_wrap_…`; `initialize_speech_service` stores cache_dir as a str, so wrap it in Path() in asserts — video/.venv/lib/python3.12/site-packages/manim_voiceover/services/base.py `_wrap_generate_from_text`, `_pop_optional_path`
- 2026-12-16: video/upload.py tests cover finish()/publish() but not main() reruns, normalized(), youtube() or the quota exit; test the side-effect order through main() with a fake client whose insert raises after the server "finished", a partial ffmpeg output, and a `--publish <Scene>` filter (from critic-engineer) — video/tests/test_upload.py; video/upload.py:228-238,306-376
- 2026-12-23: kurs/learner route tests: put them under server/pensum/tests so they inherit the conftest env wipe and localhost DB guard, mock `firebase_admin.auth` (verify_id_token, create_user, delete_user, generate_password_reset_link), and assert DELETE /kurs/me never deletes the Firebase user when the uid also has a students or teachers row (from critic-engineer) — server/pensum/tests/conftest.py:18-32; server/app.py:101-102; docs/local-dev.md:101
- 2026-12-23: prove route checks bite by `rsync -a --exclude venv --exclude .env --exclude knowledge_base server/ <scratch>/server/`, replacing each check with `if False:` and running the test file there with the repo venv (11/11 killed); stubbed route tests can't see real row shapes, so also run the checks through the real db.gets helpers on local rows tagged with a marker and deleted in teardown — server/pensum/tests/unit/test_route_auth.py; server/pensum/tests/integration/test_route_ownership.py
- 2026-12-23: for "unreadable input is unchecked, never wrong" parsers, probe what the tokenizer half-reads: `2e-3` parses as 2·e−3 and returns «wrong» while `2e3` is unchecked; also feed spec fields the KB parser leaves unvalidated (tolerance -0,01/NaN marks even the exact answer wrong); a 25 s token+unicode fuzz (1M checks) found no raise, worst 24 ms (noise; adversarial inputs 0.42 ms) — server/pensum/practice/domain/answer_check.py `_tokens`, `_matches`; test_answer_check.py edge-case block
- 2026-12-23: one-time-token races: wrap `kurs.get_session` so its `.get` sleeps 0.3 s (holds the claiming UPDATE's row lock open), fire 6 threads through `threading.Barrier` with their own `app.test_client()` (pool is 5+5), and expect 404 not 410 for the losers when the winner deletes the account (tokens cascade); dropping `used_at IS NULL` from the claim gave 6×200 — server/pensum/tests/integration/test_kurs_security.py `_race`
- 2026-12-23: "same response as today" for a changed route: in a scratch copy, save `git show HEAD:<module>` as `<module>_head.py` with a renamed Blueprint, register both on one app, and compare status, keys and decoded JWT claims (minus exp/iat) per account type; found that a teacher-only account now gets 200 on /login where HEAD gave 401 — scratchpad mut/LOGIN/test_login_vs_head.py
- 2026-12-23: tests that count a shared table (site-wide email cap counts all kurs_tokens of the last hour) failed once in a full run and never again, because other agents run the suite against the same local DB; re-run twice before calling it a bug, and say so in the report — server/pensum/tests/integration/test_kurs_routes.py::test_site_wide_email_cap
- 2026-12-23: when a stripper re-reads sections the parser already split, feed both the same tricky input: `strip_private` ends `## Flervalg` at any column-0 `# ` line (a Python comment in a fenced stem), the parser keeps it in the question, and the correct option reaches read_doc — server/pensum/infrastructure/file_knowledge_base.py:253-266; test_kb_private_content.py::test_flervalg_with_a_code_comment_is_still_stripped
- 2026-12-23: answer-leak tests must search the parsed JSON's string values, not the body or json.dumps text (JSON doubles every backslash, so a LaTeX secret never matches), use a key whitelist per object, and check the correct option's position: all 150 1T Flervalg have the right option first and the lesson keeps KB order — server/pensum/tests/integration/test_kurs_practice_contract.py `_strings`, test_correct_option_is_not_always_in_the_same_place
- 2026-12-23: to check real JSON against the frontend's TS types, dump bodies from a scratch pytest that does `import pensum.tests.conftest` first, write `export const v = fits<K.Type>()(<json>)` with `const fits = <T,>() => <U extends T>(u: U) => u;`, and run the UI's tsc with a scratch tsconfig that extends the UI one; TS2353 excess-key lines only show as elaboration on a literal that fails for another reason, and `as const` with a readonly-stripping cast gives TS2352 noise — scratchpad contract/check.ts; agreed 1:1 with the pytest `mismatches` validator
- 2026-12-23: every signup with the UI option «Ferdig med vgs / privatist» (26 chars) got 400 because the route caps `school_year` at 20; add a test that posts every `SCHOOL_YEARS` value from enkellaering_ui/lib/kurs.ts to /kurs/signup and PATCH /kurs/me (from frontend-designer) — server/server_routes/kurs.py signup `_text(..., max_len=20)`
- 2026-12-24: when `kurs_attempts` gets `video`/`rule` rows, assert that one such row alone leaves `/kurs/progress` `recent`, `continue`, `topics_started` and `last_practised_at`, and `/kurs/catalog` `continue`, unchanged, and that 25 `/kurs/step` posts in a minute neither 429 an answer nor write 25 rows (from critic-engineer) — server/pensum/practice/application/use_cases.py:93-103,269-275,460-471
- 2026-12-24: to make concurrent inserts really meet at a unique index, monkeypatch the repository module's `session_scope` with a contextmanager that yields the real session, then `flush()` and sleeps 0.3 s before the commit; 8 barrier threads then give `[204, 204, 500, …]` once `on_conflict_do_nothing` is removed — server/pensum/tests/integration/test_kurs_steps.py::test_concurrent_duplicate_steps_store_one_row
- 2026-12-24: `scripts/alembic-local.sh check` compares models and the local DB without writing (it found an unrelated `classes.pensum` comment drift), but it ignores CHECK constraint text, so read `pg_get_constraintdef` with psql; in zsh `P="psql …"; $P` is not word-split, so use a function `q(){ psql -h 127.0.0.1 -p 54322 -U postgres -tAc "$1"; }` — alembic-local.sh check output 2026-12-24
- 2026-12-24: a mutant that only adds an unused name survives for the wrong reason (my first rate-limit mutant did); make each mutant replace the exact expression on the code path, and assert the old text occurs once before replacing it — scratchpad mut/run.sh
- 2026-12-24: (from critic-engineer) for a «Nøkkelpunkter» step: test that POST /kurs/step accepts the key-points ref and still 404s a made-up rule id, that `lesson()` returns its read flag after a reload, and that `/kurs/progress` `recent` and «Fortsett» label the row «Nøkkelpunkter», not «Regel: nokkelpunkter» — server/pensum/practice/application/use_cases.py:307-314,526-533
- 2026-12-24: `npm run build` with no local backend prints 4× `Pensum fetch failed for /pensum/catalog ... ECONNREFUSED` while prerendering and still exits 0 (pages render the empty state); not a regression, but grep the exit code, not the log, and kurs/pensum outline mappings live in non-exported async page functions that `node --test lib/*.test.ts` cannot reach without moving them to lib/ — enkellaering_ui/app/kurs/[fag]/page.tsx `outline`; package.json "test"

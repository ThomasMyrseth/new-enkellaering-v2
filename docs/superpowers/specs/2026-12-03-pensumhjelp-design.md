# Pensumhjelp: design

Status: built on branch `feature/pensumhjelp` (2026-12-03/04). This document describes what was built and why, for engineers who maintain it. The original plan, with the alternatives considered, lives in the session plan; the decisions below are the ones that stuck.

## What it is

Pensumhjelp shows teachers and students what is pensum for a math chapter, from 7. trinn to VG3 (13 subjects: 7.–10. trinn, 1P, 1P-Y, 1T, 2P, 2P-Y, S1, R1, S2, R2). For every chapter it shows:
- the competence aims (LK20);
- the rules to learn and the key points to go through;
- exam tasks, each rewritten from a real LK20 exam task and citing its source (exam, date, Del, oppgave, PDF page);
- practice tasks with hints and step-by-step solutions;
- interactive figures.

An AI chat answers follow-up questions from the same knowledge base. It also answers other math questions, but says when something is outside pensum for the chosen subject.

## Decisions

| Decision | Why |
|---|---|
| **The knowledge base is static markdown in git** (`server/knowledge_base/`), not generated per request | Instant and free to serve, the same answer for everyone, reviewable in pull requests. |
| **Folders are the catalog**: `<fag>/<kapittel>/<tema>.md` | Logical to browse and edit; no separate index file to keep in sync. |
| **Exam tasks are rewrites, never copies** | Copyright. Each one links to the original PDF and løsningsforslag, so teachers find the source. |
| **All math is LaTeX**, rendered with KaTeX; slash fractions are rejected by the validator | Readability. |
| **PydanticAI + OpenAI Responses API**, `openai_store=False` | Model-agnostic agent code with typed tools; students' chats aren't kept at OpenAI. |
| **The chat searches the knowledge base with tools** (`search_kb`, `read_doc`, `list_curriculum`); no vector database | About 270 topic files is small; keyword search in memory is enough and easy to debug. |
| **Clean architecture** with two bounded contexts (below) | Keeps the LLM, the database and Flask replaceable; the domain is testable without any of them. |
| **Chats are saved; only teachers can share; students can continue a shared chat as their own copy** | Teachers share explanations with a student; a child can't publish a chat with personal details. |
| **The knowledge base is public** (own URL per chapter, topic, task and figure) | Teachers can link a single exercise; search engines can index it. |

## Architecture

```
server/pensum/
  curriculum/            read-only context: model.py (value objects), ports.py (KnowledgeBase),
                         search.py (keyword ranking), queries.py (the context's public API; published subjects only)
  tutoring/
    domain/              Chat aggregate (ownership, share/unshare, copy_for), policies (quota, message rules), repository port
    application/         ChatService use cases, ports (AssistantModel, UserDirectory, UsageLedger, Clock),
                         knowledge_tools (the AI's tools, built on curriculum.queries), prompts (Norwegian instructions)
  infrastructure/        file_knowledge_base (parser), sql_chat_repository (+ usage ledger), user_directory, pydantic_ai_assistant
  container.py           composition root
server/server_routes/pensum.py    Flask adapter: routes, JSON mapping, domain errors → HTTP
```

- **Dependency rule:** domain ← application ← infrastructure. `pensum/tests/architecture/test_dependencies.py` enforces it by scanning imports.
- **Tutoring talks to curriculum only through `CurriculumQueries`**, never through files or the parser.
- **No DB transaction is open during the model call.** Each repository method uses its own short `session_scope()` (`server/db/session.py`). An integration test asserts the pool has no checked-out connection while the model runs.

## Data

One Alembic migration, `b7c1d2e3f4a5`:

| Table | Purpose |
|---|---|
| `pensum_chats` | One row per chat: owner id and role, subject, chapter, title, share token, `copied_from_chat_id`. |
| `pensum_chat_messages` | Append-only messages with attachments (`kb:` refs as JSON) and token counts; cascade-deleted with the chat. |
| `pensum_usage` | Append-only, one row per model attempt (including failed ones, with 0 tokens). Not linked to chats, so deleting chats can't reset the quota. |

All 3 tables:
- grant `select, insert, update, delete` to `service_role` only (CLAUDE.md);
- revoke everything from `anon` and `authenticated`;
- have row-level security enabled.

## Rules

| Rule | Where |
|---|---|
| Only the owner can read, write or delete a chat. Anyone else gets 404, so ids can't be probed. | `Chat.ensure_owner`, `_ERRORS` in the routes |
| Only an active teacher can share. The role is looked up again at share time. | `Chat.share(sharer_role)` |
| The role comes from the DB: an active teacher wins over an active student. Anyone else gets 403. | `SqlUserDirectory` |
| A shared view never contains the owner's id or name, and is served with `no-store` + `noindex`. | `ChatService.get_shared`, `/pensum/shared/<token>` |
| Quota: `PENSUM_CHAT_HOURLY_CAP` per user and `PENSUM_CHAT_DAILY_CAP` for the whole site, counted in `pensum_usage`. | `ChatQuotaPolicy` |
| The model gets the last 20 messages; a message is at most 2,000 characters. | `policies.py` |
| Model failures (provider errors, `UsageLimits` of 6 requests / 60k tokens) become 503 and still count as an attempt. | `PydanticAIAssistant`, `ChatService.send_message` |
| `kb:` links in answers become attachment cards only if they resolve. Unknown ids are dropped. | `KnowledgeTools.extract_attachments` |
| A draft subject (`publisert: nei`) that doesn't parse is skipped with a warning. A broken published subject fails loudly. | `FileKnowledgeBase.subjects` |

## Routes

Public:
- `GET /pensum/catalog`
- `GET /pensum/kb/<fag>/<kapittel>[/<tema>[/tasks/<id>]]`
- `GET /pensum/figures/<fag>/<kapittel>/<figur>.html` (CSP: no external requests, `sandbox allow-scripts`, `frame-ancestors` limited to our own origins)
- `GET /pensum/shared/<token>`

Login required:
- `GET/POST /pensum/chats`
- `GET/DELETE /pensum/chats/<uuid>`
- `POST /pensum/chats/<uuid>/messages`
- `POST/DELETE /pensum/chats/<uuid>/share`
- `POST /pensum/shared/<token>/copy`

## Frontend

- **Shared components** live in `enkellaering_ui/components/pensum/` and are built from shadcn/ui primitives:
  - `Markdown` (KaTeX, `kb:` links)
  - `ChapterOverview` / `TopicSection` / `TaskCard`
  - `TaskView`
  - `ChatPanel`
  - `PensumAssistant` (the Min side card)
  - `PublicChapterView`
- **Min side** (both roles) mounts `PensumAssistant`. From `lg` up the chat sits sticky on the right; below that it opens in a bottom Sheet. The open chat survives closing the Sheet.
- **Public pages** under `app/pensum/` are server components with `generateMetadata`. Knowledge-base fetches use `revalidate: 3600`. The shared-chat page is `force-dynamic` with `noindex`.
- **KaTeX is pinned to the 0.16 line** to match what `rehype-katex` bundles; a CSS/JS mismatch breaks rendering silently.

## Knowledge base

- **Format contract:** `docs/pensum-kb-format.md`.
- **Validator:** `server/pensum/tests/test_knowledge_base_content.py`. It checks the structure, sections, exam source fields, at least 3 practice tasks per chapter, LaTeX without slash division, self-contained figures, and that `kb:` links resolve.
- **Curriculum sources:** `docs/research/2026-12-03-lk20-curriculum-exam-map.md`. Grunnskole teaching follows MAT01-06 and 1T follows MAT09-02. Exam citations up to vår 2026 come from the earlier curricula.
- **First build:** 7 writer agents and 2 checker agents. Every exam citation was checked against its PDF page and every answer with sympy. 282 exam tasks and 467 practice tasks.

## Local development and tests

- **Local stack:** see `docs/local-dev.md`, a local Supabase stack with a copy of production, bound to 127.0.0.1, behind guards that stop any local run from reaching production.
- **Tests:** `cd server && venv/bin/python -m pytest -q pensum/tests` runs unit, architecture, knowledge-base and integration tests. The integration tests refuse to run against a non-local DB.

## Deploying

1. Migrate production on purpose: `ALEMBIC_ALLOW_REMOTE=1 venv/bin/alembic upgrade head`.
2. Set these Cloud Run env vars:
   - `OPENAI_API_KEY`
   - optional `OPENAI_MODEL`, `OPENAI_REASONING_EFFORT`, `PENSUM_CHAT_HOURLY_CAP`, `PENSUM_CHAT_DAILY_CAP`
3. Deploy the backend (gunicorn with `gthread` workers).
4. Deploy the frontend. The `/pensum` page fetches the catalog at build time and renders a notice if the backend is unreachable.

**Before launch:** sign OpenAI's DPA and have the privacy section (section 5) reviewed. See `TODO.md`.

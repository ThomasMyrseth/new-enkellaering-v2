# Kurs lesson page: guided flow (video → rule → practice, per rule)

Approved by the user 2026-12-24 after ten ux-flow-tester passes on the clickable prototype
`docs/superpowers/specs/2026-12-24-kurs-lesson-flow-prototype.html` (open it in a browser; its script is the behaviour spec).

## Why

The current lesson page (`enkellaering_ui/components/kurs/LessonView.tsx`) has four tabs (Video, Regler, Flervalg, Oppgaver).
The user found the path from video to rules to tasks unclear, disliked «Én video per regel», and wanted:
watch a video and have it marked done, be prompted on to the next step, a clear «Neste» after every task,
long-answer tasks called «Langsvaroppgave» with links to the real exam PDF, and the rule's «Jeg har lest regelen» inside the page.

## What the page becomes

- **Stations:** one per rule in topic order, then «Blandet runde» last. A station's steps: «Se video» (only when the rule has a `video_url`), «Les regelen», «Øv».
- **Practice per station:** the topic's Flervalg with `regel` = that rule, and tasks whose `rule_ids` is exactly that rule. Tasks with several rules, and no rule, go to «Blandet runde».
- **Rail:** left on desktop (stations and step chips, «N av 11 steg fullført»), segmented strip on phone («Steg X av 11 · Øv · N fullført · M hoppet over»).
- **Bottom bar:** sticky, for videos and practice. It always names the next step («Neste oppgave», «Se resultatet», «Du mangler 2 steg», «Tilbake til … · 3 av 5»). Skipping is a small link. Hidden on rule steps.
- **Rule step:** the rule text, then a yellow «Jeg har lest regelen» (during a peek «Jeg har lest regelen, tilbake»; when already read «Fortsett») with the next step named under it.
- **Video step:** YouTube embed (`embedUrl` from `lib/kurs.ts`, youtube-nocookie, chapter start). Marked seen when the player reports `ENDED` (YouTube IFrame API), or by «Marker videoen som sett». Then an end card: «Neste: …», auto-advance after 5 s, «Gå videre nå» / «Bli her».
- **Items:** Flervalg numbered through the lesson, long-answer tasks «Langsvaroppgave 1, 2, 3a, 3b …» in the order the student meets them. Exam tasks get «Bygget på {exam}, del N, oppgave M ↗» linking to `pdf_url#page=pdf_page`, `target=_blank`, `rel="noopener noreferrer"`, sr-only «(åpnes i ny fane)».
- **Answering:** reuse the existing answer and self-rating API (`kursApi.answer`, `kursApi.selfRating`). Two tries; an unchanged answer doesn't use a try; after a right answer or two tries show the solution, then the rating. Parts with no machine check: «Vis løsningsforslag», then a required rating that completes the item (not mastery). Wrong MC feedback includes «Riktig svar: …».
- **Result card per practice:** «N av M riktig(e)», missed items listed, one primary action that agrees with the bar, «Øv på nytt».
- **Completion:** a step is done, skipped, or open. «Leksjonen er fullført» only when every step is done. The prototype's rules for skipped steps, «Gå til steget», restart-from-result, resume-after-peek and the peek return (`S.from`) are the spec; copy that logic, don't re-derive it.

## Partition (checked over the whole KB)

- A station's practice: Flervalg whose `regel` is exactly that rule, and tasks whose `rule_ids` is exactly that rule.
- «Blandet runde»: Flervalg with 2+ rules (147 with 2 and 3 with 3, user decision 2026-12-24), tasks with 2+ rules, and tasks with no rule (11). The prototype dropped rule-less tasks; the plan doesn't.
- **A practice with 0 items is not a step.** A station with no items has only video/rule steps; a «Blandet runde» with 0 items is left out. Otherwise 40 of 267 topics could never be finished.
- Rule bodies come from `bulletItems(rules_md)` as today, not the prototype's split.
- Self-check parts are the ones where `checkable(part)` (`TaskPanel.tsx`) is false, not only `tekst` parts.
- MC option order stays the server's fixed order per question; «Øv på nytt» shows the same order (no reshuffle).

## State

**Server, follows the account (user decision 2026-12-24):**
- Video seen and rule read: new `kind in ('video', 'rule')`, `result = 'done'` rows in `kurs_attempts`, `ref = "<fag>/<kap>/<tema>/regel/<rule-id>"` (so `topic_ref()` still groups them). Idempotent: partial unique index `(learner_id, kind, ref) where kind in ('video','rule')` and `ON CONFLICT DO NOTHING`.
- **Readers of `kurs_attempts` must keep their meaning.** `history()` (`sql_attempt_repository.py`) filters to `kind in ('mc','svar','self')`, so mastery, `_stats`, `topics_started`, `needs_repeat`/«Repeter» and `count_on_item` are unchanged by step rows. A new port method `steps(learner_id) -> list[Attempt]` (`kind in ('video','rule')`, in `ports.py` and the SQL repository) feeds the three places that need step rows: `_continue` and `progress().recent` merge both lists by `created_at`, and `lesson()` reads `video_seen`/`rule_read` from it. `count_since` (answer rate limit) filters to `kind in ('mc','svar','self')` (not the existing `ANSWER_KINDS`, which lacks `self`). No separate step rate limit: repeat posts write nothing and first rows are capped by the unique index.
- **Steps count as activity (user decision 2026-12-24):** `_activity` in `kurs.py` (parent/tutor «sist aktiv», «økter siste 7 dager») includes them. «Fortsett» may point at a step row; `_item_label` gets «Video: <rule>» / «Regel: <rule>» for them. `recent` shows them as «Så videoen» / «Leste regelen», chosen by `kind` (not via `RESULT_WORDS`, which maps by `result`); add the kinds to `Activity.kind` in `types/kurs.ts`. `_activity` needs no change: it has no kind filter.
- Lesson endpoint adds a server `now` (ISO time), per rule `video_seen` and `rule_read`, and per MC question and task part `answers: [{status, at, picked?}]` (the newest 2 answer rows, newest first) and `rating: {value, at} | null`. For an MC question with an `mc` row it also returns `correct_option` and the picked option's explanation, as `/kurs/answer` does; with no `mc` row neither key is present (test this). For a task part it returns `solution_md` when `/kurs/answer` would. Update the module docstring in `use_cases.py` and `docs/kurs-api-contract.md` («never in the lesson») to match. Accepted limit: a stored `picked` is a shown position, so editing an option's text in the KB can make an old pick point at another option.
- New `POST /kurs/step` with `{kind: "video"|"rule", ref}`. `ref` validated with a `\Z`-anchored regex like `_MC_REF`; the rule must exist in the topic, and for `video` it must have a parseable `video_url`; else 404. Returns 204. No separate rate limit: writes are idempotent (one row per step), and the route needs an active learner.
- **Pending learners** (`pending_parent`, under 14 awaiting parental consent) do not write anything: `/kurs/step` keeps `_require(active=True)` like every practice POST. Their video/rule state lives in localStorage only. Practice steps show «Venter på samtykke fra foresatt» up front instead of a locked answer box.
- **Signed-out visitors:** video and rule steps from the public `topic` data, then one Gate card at the end; no practice steps and no step count (the public routes don't send MC, so the rail can't know them). No server state, nothing in localStorage.

**Client (localStorage, key `kurs-lesson:<learner user_id from the JWT>:<topic ref>`):** current step, skipped steps, the peek return, and per station the attempt number and attempt start (the lesson's server `now` at the time «Øv på nytt» was pressed, never `Date.now()`). Keyed by rule id and item `ref`+part, never by index, so KB edits don't move state. Losing it only loses position.

**Tries per attempt come from the server rows.** The server's try counter is all-time (`count_on_item`), so the client counts the `answers` rows newer than the attempt start and holds back `solution_md` until the second one. This survives a reload.

**An item is finished in the current attempt** when, after the attempt start, it has a correct or unchecked answer, or 2 answer rows, or (for a part where `checkable(part)` is false) a rating. With no attempt start on this device, "after" means "ever", so finished items follow the account. **«Øv» is done** when every item of the station is finished.

## API contract first

Before frontend and backend start, add `/kurs/step` and the new lesson fields to `docs/kurs-api-contract.md` (request, response, status codes, ref format). Also fix the stale line there that says options keep KB order: the server orders them by `_shown_order`.

## Migration

- One Alembic revision: replace `ck_kurs_attempts_kind_result` to allow `video`/`rule` with `result = 'done'`, add the partial unique index. No new table, so no grant.
- Downgrade: `DELETE FROM kurs_attempts WHERE kind in ('video','rule')` first, then restore the old constraint and drop the index. The downgrade loses step data; say so in the docstring.
- Update the `CheckConstraint` in `server/db/models/learner.py`, add the partial unique index there too (`Index("uq_kurs_attempts_step", "learner_id", "kind", "ref", unique=True, postgresql_where=text("kind in ('video','rule')"))`) so autogenerate doesn't drop it, and update the `Attempt` docstring in `ports.py`.
- Run with `scripts/alembic-local.sh upgrade head` / `downgrade -1`; plain `alembic` reads the production `server/.env`.
- Add the revision to the deploy-order line in `TODO.md`. Deploy the backend before the frontend; the frontend also treats missing `video_seen`/`rule_read`/result fields as empty and ignores a failed step post (so a frontend-first deploy doesn't break lessons).

## Frontend structure

- Pure step machine in `enkellaering_ui/lib/kursFlow.ts` (stations, steps, next step, peek return, done/skip/started, «Du mangler N steg»), ported from the prototype and unit-testable without React.
- `LessonView.tsx` renders it; `McPanel`/`TaskPanel` keep answering and grading UI.
- YouTube: `embedUrl` adds `enablejsapi=1&origin=<location.origin>`; the player is created with `host: "https://www.youtube-nocookie.com"`; `https://www.youtube.com/iframe_api` loads only when a video step mounts. «Marker videoen som sett» stays as the fallback. Add a line about the embedded YouTube player to the privacy page TODO.
- Wording: long-answer tasks are «Langsvaroppgave N» in meeting order on the page; `_item_label` keeps «Oppgave N» for Min side (fine, different screen). Remove «Dette teller med i mestringen din» for self-ratings: they count for step completion only, not mastery.

## TODO.md items this closes or changes

Video-tab chapters, practice state per visit, Video tab untested, mastery dots after reload, pending up front: remove or rewrite each in the same change.

## Not in scope

The exam mode, Min side, Pensumhjelp pages, AI chat. The MathLive input. Sideways scroll of long maths on phone (known).

## Verify

testing-engineer: migration up/down on local Supabase; `/kurs/step` auth (active ok, pending 403, signed-out 401), validation (bad ref, unknown rule, no video), idempotency; the lesson's `answers`/`rating`/`now` and that an MC question with no `mc` row has no `correct_option`/explanation; a lone video/rule row leaves catalog, course, progress, Repeter and mastery unchanged but moves parent/tutor activity; the answer rate limit ignores steps; the lesson's per-item results never include an unearned correct mark or solution; unit tests for `lib/kursFlow.ts` replaying the prototype's ten tester walks (empty «Blandet runde», 2-rule MC, skip/return, peek/return, forward one and two hops, retry); `npx tsc --noEmit` and `npm run build` (not `npm run lint`).
frontend-designer: the lesson page at 390/768/1280, light and dark.
ux-flow-tester: the real page, same walk as the prototype passes, against the local backend and Auth emulator.
Nothing runs against production. The migration reaches production only when the user deploys.

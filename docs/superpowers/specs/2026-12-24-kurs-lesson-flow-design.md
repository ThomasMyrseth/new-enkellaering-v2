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
- **Answering:** reuse the existing answer and self-rating API (`kursApi.answer`, `kursApi.selfRating`). Two tries; an unchanged answer doesn't use a try; after a right answer or two tries show the solution, then the rating. `tekst` parts: «Vis løsningsforslag», then a required rating that counts. Wrong MC feedback includes «Riktig svar: …».
- **Result card per practice:** «N av M riktig(e)», missed items listed, one primary action that agrees with the bar, «Øv på nytt».
- **Completion:** a step is done, skipped, or open. «Leksjonen er fullført» only when every step is done. The prototype's rules for skipped steps, «Gå til steget», restart-from-result, resume-after-peek and the peek return (`S.from`) are the spec; copy that logic, don't re-derive it.

## State

- **Server (per learner, cross-device):** video seen and rule read. Add `kind in ('video', 'rule')` with `result = 'done'` to the append-only `kurs_attempts` (`ref` = topic ref + rule id). One Alembic migration that changes the `kind_result` check constraint; no new table, so no new grant. The lesson endpoint returns, per rule, `video_seen` and `rule_read`; a new `POST /kurs/step` records them (same auth, rate limit and ref validation as `/kurs/answer`).
- **Practice progress:** from the existing attempts, as today.
- **Client only (localStorage per learner + topic):** current step, skipped steps, position in each practice, attempt number, the peek return. Losing it only loses position, never answers.

## Not in scope

The exam mode, Min side, Pensumhjelp pages, AI chat. The MathLive input. Sideways scroll of long maths on phone (known).

## Verify

testing-engineer: migration up/down on local Supabase, `/kurs/step` auth and validation tests, lesson response fields, `tsc`, build.
frontend-designer: the lesson page at 390/768/1280, light and dark.
ux-flow-tester: the real page, same walk as the prototype passes, against the local backend and Auth emulator.
Nothing runs against production. The migration reaches production only when the user deploys.

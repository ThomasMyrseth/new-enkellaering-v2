# Enkel Læring Kurs: API contract (frontend ↔ backend)

The course frontend (`enkellaering_ui/app/kurs/`, `lib/kurs.ts`, types in `types/kurs.ts`) is written against this contract. The backend (`server/server_routes/kurs.py`) should match it; if a shape has to change, change `types/kurs.ts` in the same change.

Spec: `docs/superpowers/specs/2026-12-23-kurs-design.md` (the "Revisions after critic review" section wins).

## General

- JSON in and out. Errors are `{"error": "<message>"}` with a 4xx/5xx status. The frontend shows `error` to the user for 4xx on signup and the email-link page, so write it in bokmål there.
- All `/kurs` responses send `Cache-Control: no-store`.
- **Learner routes** use `learner_required`: `Authorization: Bearer <learner token>` (JWT with `kind: "learner"`). Any other token gets 403.
- A `pending_parent` learner gets **403 `{"error": "pending_parent", "code": "pending_parent"}`** from the practice POSTs (`/kurs/answer`, `/kurs/self-rating`, `/kurs/step`). The frontend shows «Venter på samtykke fra foresatt» for exactly that error string. The practice GETs (`/kurs/catalog`, `/kurs/<fag>…`, `/kurs/progress`) and `GET/PATCH/DELETE /kurs/me` work for pending learners: they may read lessons but not answer.
- On a 401, the frontend refreshes the Firebase id token, posts `/login` again, and retries the request once.
- 404 on a practice route is shown as «Denne delen av kurset er ikke åpnet ennå». 429 as «Du har sjekket mange svar på kort tid».
- Refs: a **topic ref** is `<fag>/<kapittel>/<tema>`; a **task ref** is `<fag>/<kapittel>/<tema>/oppgave/<task-id>` (same as Pensumhjelp); a **question ref** is `<fag>/<kapittel>/<tema>/flervalg/<question-id>`; a **rule ref** is `<fag>/<kapittel>/<tema>/regel/<rule-id>` (the rule id is `rules[].id` of the lesson).
- Percentages are integers 0–100. Timestamps are ISO 8601 with time zone.

## Accounts (stream B)

### `POST /login` (changed)

Request: `{ "id_token": "<Firebase id token>" }` (unchanged).

Response 200:

```json
{
  "message": "Login successful",
  "user_id": "<uid>",
  "token": "<JWT>",
  "kinds": ["student_parent", "learner"],
  "kurs_token": "<JWT with kind=learner>"
}
```

- `kinds`: every account kind the uid has: `"student_parent"` (a `students` row, matched by email as today), `"learner"` (a `learners` row, by uid), `"teacher"`.
- `token`: as today for a parent. For a **learner-only** uid, `token` is the learner token.
- `kurs_token`: only when the uid is a learner **and** something else; then `token` stays the parent token and `kurs_token` is the learner token. The frontend stores it as `localStorage.kurs_token` and uses it for all learner routes.
- A parent with no learner row must get exactly today's response plus `kinds: ["student_parent"]` (regression test).
- Teacher-only uid: either 401 as today, or 200 with `kinds: ["teacher"]` and no token. The frontend tells them to use `/login-laerer` in the second case.

Frontend routing (`landingFor` in `lib/kurs.ts`): `student_parent` (or no `kinds` at all, an old backend) → `/min-side`; else `learner` → `/kurs`.

### `POST /kurs/signup` (no auth header; the Firebase id token is in the body)

Request:

```json
{
  "id_token": "<Firebase id token of the student's account>",
  "firstname_student": "Ola",
  "lastname_student": "Berg",
  "phone_student": "41234567",
  "birth_year": 2010,
  "school_year": "Vg1",
  "subjects": ["1t", "s1"],
  "self_managed": false,
  "firstname_parent": "Kari",
  "lastname_parent": "Nordmann",
  "email_parent": "kari@example.no",
  "phone_parent": null,
  "contact_consent": true,
  "consent_text_version": "2026-12-23"
}
```

- The student's email comes from the id token, not the body.
- Phones are optional: `null`, or 8 digits with spaces and `+47` removed.
- `school_year` is one of `7. trinn`, `8. trinn`, `9. trinn`, `10. trinn`, `Vg1`, `Vg2`, `Vg3`, `Ferdig med vgs / privatist`.
- `subjects`: KB subject ids, at least one.
- `self_managed: true` is only valid when `birth_year <= now.year - 18`; then the parent fields repeat the student's own details and no parent email is sent. Reject it otherwise (400).
- `birth_year > now.year - 14` → `status: "pending_parent"` and a consent email to the parent. Otherwise `active`.
- The parent email must differ from the student email unless `self_managed` (400).
- `contact_consent` must be `true` (400 with `field: "contact_consent"` otherwise). `consent_text_version` (max 40 chars) is stored with `marketing_consent_at`.
- The response is the same whether or not `email_parent` matches a tutoring parent.
- If the Firebase email is already a tutoring parent (same Firebase account), the frontend signs in with the given password instead of creating a user and sends that id token.

Response 201: `{ "user_id": "<uid>", "token": "<learner JWT>", "status": "active" | "pending_parent", "kinds": [...] }`.

After signup the frontend calls `POST /login` with the same id token to get the right `token`/`kurs_token` pair (so a tutoring parent keeps their parent token). 409 if a learner row already exists for the uid.

### `GET /kurs/me` (learner)

Response: `LearnerProfile` (flat, no wrapper)

```json
{
  "user_id": "<uid>",
  "created_at": "2026-12-23T14:20:00+01:00",
  "firstname_student": "Ola", "lastname_student": "Berg",
  "email_student": "ola@example.no", "phone_student": null,
  "birth_year": 2010, "school_year": "Vg1", "subjects": ["1t"],
  "self_managed": false,
  "firstname_parent": "Kari", "lastname_parent": "Nordmann", "email_parent": "kari@example.no", "phone_parent": null,
  "status": "active",
  "linked": true,
  "marketing_consent_at": "2026-12-23T14:20:00+01:00"
}
```

`linked`: `linked_student_user_id` is set and confirmed. Parent fields are null after the parent declined.

### `PATCH /kurs/me` (learner)

Request: any of `firstname_student`, `lastname_student`, `phone_student`, `school_year`, `subjects`. `birth_year` is not editable (400 if sent). Response: `LearnerProfile` (flat).

### `DELETE /kurs/me` (learner)

Deletes attempts, tokens and the learner row; deletes the Firebase user only if the uid has no `students` or `teachers` row. Response **204** (no body). The frontend then signs out of Firebase and clears its storage.

### `GET /kurs/children` (parent: `token_required`, parent token)

Response:

```json
{
  "children": [
    {
      "learner_id": "<uid>",
      "firstname_student": "Ola",
      "last_active_at": "2026-12-23T14:20:00+01:00",
      "sessions_7d": 3,
      "subjects": [{ "id": "1t", "progress": 18 }],
      "needs_review": [RepeatItem]
    }
  ]
}
```

Only learners linked to this parent account (link confirmed). An empty list when none. The frontend shows nothing on `/min-side` when the list is empty or the call fails.

### `GET /kurs/token/<token>` (no auth)

Shows what the link will do; never acts. Response: `{ "purpose": "parent_consent" | "parent_link" | "parent_info", "first_name": "Ola" | null, "valid": true | false }`. `first_name` is null when `valid` is false (used or expired). 404 `{ "valid": false }` for unknown tokens.

### `POST /kurs/token/<token>` (no auth)

Request (the body is required; a bare POST returns 400 and changes nothing):

```json
{ "action": "confirm" | "decline", "tutored_child_name": "Ola" }
```

`tutored_child_name` is optional and only read on `confirm` for `parent_link` (sibling rule: which child of the tutoring account this learner is). The confirm page shows an optional field for it.

Response 200: `{ "done": true, "purpose": "parent_consent" | "parent_link" | "parent_info", "result": "confirmed" | "declined" | "deleted" }`. 404 unknown/expired, 409 already used.

| purpose | confirm | decline |
|---|---|---|
| `parent_consent` (under 14) | learner becomes `active` (and linked if the parent email matches a tutoring parent) | the pending account is deleted (`deleted`) |
| `parent_link` | sets `linked_student_user_id` (and `tutored_child_name`) | no link; the parent's details are cleared |
| `parent_info` | acknowledges | the parent's details are cleared, or a pending account is deleted (`deleted`) |

The page has two buttons, «Bekreft» (confirm) and «Ikke meg / slett» (decline), and shows one message per `result` (and per `purpose` for `confirmed`).

The email link points at the frontend page `https://enkellaering.no/kurs/bekreft/<token>`, which does the GET and shows a button that POSTs.

## Practice (stream E)

All learner routes, in `server/server_routes/kurs_practice.py` (blueprint `kurs_practice`, also under `/kurs`; static routes such as `/kurs/me` win over `/kurs/<fag>`). Logic: `server/pensum/practice/` (domain `grading.py` + `answer_check.py`, application `use_cases.py`, SQL adapter `pensum/infrastructure/sql_attempt_repository.py`). Fields beyond the ones below may appear; the frontend ignores them. Errors may carry a `code` (`pending_parent`, `rate_limited`, `answer_count`).

Signed-out visitors get no practice route: the frontend uses the public `/pensum` routes for rules, videos and outlines.

### `GET /kurs/catalog`

```json
{
  "subjects": [{ "id": "1t", "progress": 18, "topics_started": 4, "topics_total": 24 }],
  "continue": ContinueRef | null
}
```

Every published subject is listed, also with no attempts. Each also has `name`, `stage`, `attempts`, `correct_share` (0–1 over all checked answers, or null) and `last_practised_at`. Names and structure also come from the public `GET /pensum/catalog`.

`ContinueRef`: `{ "ref": "<topic ref>", "title": "Andregradslikninger", "item_label": "Oppgave 2a" | "Oppgave 2" | "Flervalg" | "Video: abc-formelen" | "Regel: abc-formelen" }`, the topic of the learner's latest attempt or step (`/kurs/step`; the text after «Video: »/«Regel: » is the rule's `label`). The task number is the task's position in the lesson's `tasks` (1-based); the letter is added only for tasks with several parts.

### `GET /kurs/<fag>`

```json
{
  "subject_id": "1t",
  "progress": 18,
  "continue": ContinueRef | null,
  "topics": { "1t/likninger-og-ulikheter/andregradslikninger": { "mastery": 60, "last_practised_at": "..." } },
  "repeat": [RepeatItem]
}
```

- `mastery`: share correct of the last 10 checked answers (`mc` + `svar`, not `unchecked`) in the topic; `null` or missing key = not started.
- `progress`: the subject's progress (suggested: mean mastery over all topics, unstarted = 0).
- `RepeatItem`: `{ "ref": "<topic ref>", "subject_id": "1t", "title": "...", "mastery": 40, "last_practised_at": "...", "correct_last": 4, "checked_last": 10 }`. «Repeter» = practised topics last practised more than 7 days ago, or with mastery under 60 %; lowest mastery first. The frontend shows «4 av 10 riktige sist» when mastery < 50, else «Sist øvd for 12 dager siden».
- The response also has the summary fields of `/kurs/catalog` and `chapters: [{ id, title, topics: [{ id, ref, title, mastery, attempts, correct_share, last_practised_at, video_count, mc_count, task_count }] }]`.
- `last_practised_at` counts self-ratings too; `mastery` and `attempts` count only `mc` and `svar`.
- Step rows (`/kurs/step`) count for nothing here: not `mastery`, `attempts`, `correct_share`, `last_practised_at`, `progress`, `topics_started` or `repeat`. Only `continue` sees them.

### `GET /kurs/<fag>/<kap>/<tema>`

```json
{
  "topic_ref": "1t/likninger-og-ulikheter/andregradslikninger",
  "mastery": 60,
  "now": "2026-12-24T10:15:00.123456+00:00",
  "rules": [{ "id": "abc-formelen", "label": "abc-formelen", "video_seen": true, "rule_read": false }],
  "videos": [{ "rule_id": "abc-formelen", "label": "abc-formelen", "youtube_id": "AbCdEfGhIjK", "start_s": 79 }],
  "mc": [
    {
      "id": "flervalg-1",
      "ref": "1t/likninger-og-ulikheter/andregradslikninger/flervalg/flervalg-1",
      "rule_ids": ["abc-formelen"],
      "stem_md": "Løs likningen $x^2 - 6x + 7 = 0$.",
      "options": [{ "text_md": "$x = 3 \\pm \\sqrt{2}$" }, { "text_md": "..." }, { "text_md": "..." }, { "text_md": "..." }],
      "answers": [{ "status": "wrong", "at": "2026-12-24T10:12:00+00:00", "picked": 2 }],
      "correct_option": 0,
      "explanation_md": "…"
    }
  ],
  "tasks": [
    {
      "id": "oving-2",
      "ref": "1t/likninger-og-ulikheter/andregradslikninger/oppgave/oving-2",
      "title": "abc-formelen og diskriminanten",
      "kind": "oving",
      "level": "middels",
      "source": null,
      "rule_ids": ["abc-formelen", "diskriminanten"],
      "parts": [
        {
          "label": "a)",
          "prompt_md": "Løs likningen $2x^2 + 3x - 2 = 0$.",
          "hint_md": "Bruk abc-formelen …",
          "answers": [{ "kind": "løsninger", "count": 2 }],
          "digital_tool": false,
          "results": [{ "status": "correct", "at": "2026-12-24T10:14:00+00:00", "answer": ["4"] }, { "status": "wrong", "at": "2026-12-24T10:13:00+00:00", "answer": ["-4"] }],
          "rating": { "value": "delvis", "at": "2026-12-24T10:14:30+00:00" },
          "solution_md": "…"
        }
      ]
    }
  ]
}
```

- **Never send** the correct marks of options (`correct`), `##### Svar` values or tolerances here. `correct_option`, `explanation_md` and `solution_md` appear only when the learner has earned them (see «The learner's own results» below), never on a fresh lesson.
- Options come in the server's fixed shown order (`_shown_order` in `use_cases.py`: a hash per option, not KB order), the same order on every load. The frontend answers with the shown position (0-based).
- `answers`: one entry per `##### Svar` line, without the value: `kind` (`tall` | `uttrykk` | `løsninger` | `tekst`), `count` (number of solutions, `løsninger` only; the UI shows that many boxes; at least 1, so an empty solution set is not given away), `form` (`"faktorisert"`, `uttrykk` only). `label` (only when the KB line has one, `[x] tall: -2`): the UI then labels that line's input «x =»; without it, «Svar» / «Løsning 1». Keys that don't apply are left out. A part can have several lines. A part with no `Svar` sends `[]`, a self-check part `[{ "kind": "tekst" }]`; the UI then offers self-check only.
- Each part also has `checkable` (some line is not `tekst`), `answer_kind` (the first non-`tekst` kind, else `tekst`) and `answer_count` (number of lines).
- `digital_tool`: true when the prompt names GeoGebra, CAS, regneark, Python or a digital tool («digitalt verktøy», «digitale hjelpemidler»). The KB has no marker for it, so this is read from the prompt text; the client leaves those parts out of Del 2 sets.
- `rules[]` also carry `video_url`, `youtube_id`, `start_s`; `videos[]` also carry `url`. The lesson also has `title`, `subject_name`, `chapter_title`, `intro_md`, `rules_md`, `key_points_md`, `last_practised_at`.
- `pending_parent` learners get the lesson too.
- `source` is the `ExamSource` of `/pensum` (`part` is `"1"` or `"2"`). Exam sets are built client-side: the exam page fetches the lessons of up to 8 started topics and picks up to 6 exam parts with `source.part` equal to the chosen Del.
- `results[].answer`: the learner's own typed lines for that row (one per answer field), or `null` if unreadable. Only the learner's own input, never the KB value; the UI prefills the newest one after a reload.
- `now`: the server's time (ISO 8601) when the lesson was built. The client stores it as the start of a practice attempt («Øv på nytt»), never `Date.now()`, and compares it with the `at` of results.

The learner's own results (always sent, also to `pending_parent` learners, who simply have no rows):
- `rules[].video_seen` / `rules[].rule_read` (boolean): the learner has posted `/kurs/step` with `kind` `video` / `rule` for that rule.
- `mc[].answers`: the learner's newest 2 `mc` rows on the question, newest first, `[]` when none. Each row `{ "status": "correct" | "wrong", "at": "<ISO>", "picked": <shown position, number> }`.
- `mc[].correct_option` (shown position of the right option) and `mc[].explanation_md` (the explanation of the option picked in `answers[0]`): **only** when `answers` is not empty, as `/kurs/answer` returns them. With no `mc` row neither key is present. `explanation_md` is also left out if `answers[0].picked` no longer exists (the KB lost an option).
- `tasks[].parts[].results`: the learner's newest 2 `svar` rows on the part, newest first, `[]` when none. Each row `{ "status": "correct" | "wrong" | "unchecked", "at": "<ISO>" }`. Named `results`, not `answers`: a part's `answers` is its list of Svar lines (above).
- `tasks[].parts[].rating`: the newest self-rating on the part, `{ "value": "fikk-det-til" | "delvis" | "ikke", "at": "<ISO>" }` (the DB values, not `ok|partly|no`), or `null`. MC questions have no `rating`.
- `tasks[].parts[].solution_md`: **only** when `/kurs/answer` would return it now: the part has a `svar` row that is not `wrong`, or at least 2 `svar` rows (all-time, `unchecked` included). Otherwise the key is missing.
- A stored `picked` is a shown position, so editing an option's text in the KB can make an old pick point at another option (accepted).
- `rules` and `videos` are optional for the current UI: it reads rules and video links from the public `GET /pensum/kb/<fag>/<kap>/<tema>` (server-rendered, for SEO), and takes the start second from `&t=<n>s` on the `video-*` link.

### `POST /kurs/answer`

Request, multiple choice: `{ "ref": "<question ref>", "part": null, "kind": "mc", "answer": "2" }` (option index as a string).

Also accepted for mc: `{ "ref": "<topic ref>", "part": "<question id>", … }`, and `answer` as a number.

Request, typed answer: `{ "ref": "<task ref>", "part": "a)", "kind": "svar", "answer": ["1/2; -2"] }`: one string per `answers` entry of the part, in order; the boxes of a `løsninger` line are joined with `"; "`; a `tekst` entry is `""`. A plain string is accepted for a one-line part. A wrong number of entries is 400 (`code: "answer_count"`); each entry at most 500 characters.

Response:

```json
{
  "status": "correct" | "wrong" | "unchecked",
  "feedback": "",
  "explanation_md": "…",
  "correct_option": 0,
  "solution_md": "…"
}
```

- `feedback`: optional short markdown (may be `""`); the UI falls back to its own texts.
- mc: `explanation_md` is the explanation of the option picked; `correct_option` the index of the right option. Both are sent after every answer; the lesson repeats them only once the learner has an `mc` row on the question. `feedback` is «Riktig!» or «Ikke riktig.».
- svar: `solution_md` is sent only when `status` is `correct` or `unchecked`, or from the learner's 2nd attempt on that part (counted server-side from `kurs_attempts`, `unchecked` tries included). After one wrong try it is missing; if the UI wants it earlier it fetches it from the public `/pensum` task route (the solution is public there anyway).
- svar also returns `lines: [{ "status", "feedback" }]`, one per checked line in the order the learner typed, and `attempts` (tries on this item so far, this one included; mc too).
- svar `feedback`: one line's checker text; for several lines «1 av 2 svar er riktige. <first problem>».
- `unchecked` («kunne ikke sjekkes») does not count as a try in the UI.
- Every call appends a `kurs_attempts` row: mc with `ref` = question ref, `part` = null, `answer` = option index; svar with `ref` = task ref, `part` = part label, `answer` = the JSON list. Limit 20 rows (answers and self-ratings together) per learner per rolling minute → 429 `{"error": "Du har sjekket mange svar på kort tid. Vent et minutt og prøv igjen.", "code": "rate_limited"}`. The refused call writes nothing.

How a typed answer is checked (`server/pensum/practice/domain/grading.py`, then `answer_check.py`):
- `tall` and `uttrykk` input is lowercased (phone keyboards write «X^2»). `løsninger` is left as typed (its reader already ignores case).
- `tall`: one trailing unit is stripped: `kr`, `%`, `cm`, `m` or `°` («250 kr», «12 %», «55°»). The KB has no unit field; other units (m², km/h) come back `unchecked`.
- `uttrykk` whose expected value is a constant (`5sqrt(3)`): a decimal within 0,5 % (8,66) is `correct` with «Riktig! Det eksakte svaret står i løsningen.», unless the prompt contains «eksakt»; then it is `wrong` with «Riktig, men oppgaven ber om eksakt svar.».
- Several lines: if any line has a label, the lines are compared in order. Without labels, 2–6 lines of one kind are matched in whichever order gives the most correct lines (two legs of a triangle). Mixed kinds are compared in order.
- Part status: `correct` if every checked line is correct, `wrong` if any is wrong, else `unchecked`. A part with only `tekst` (or no Svar) is `unchecked`.

### `POST /kurs/self-rating`

Request: `{ "ref": "<task ref>", "part": "a)", "rating": "ok" | "partly" | "no" }`. Response **204**, no body. The DB values `fikk-det-til` | `delvis` | `ikke` are accepted too.

Stored as a `kurs_attempts` row with `kind='self'`, `answer` null and `result` the DB value (`server/db/models/learner.py` `SELF_RATINGS`): `ok` → `fikk-det-til`, `partly` → `delvis`, `no` → `ikke`. 404 for an unknown task or part; it counts toward the rate limit.

### `POST /kurs/step`

Marks a lesson step done: a rule's video seen, or a rule read. Same auth as `/kurs/answer` (`learner_required`, active learners only).

Request: `{ "kind": "video" | "rule", "ref": "<fag>/<kapittel>/<tema>/regel/<rule-id>" }`.

Response **204**, no body. Idempotent: a repeat post for the same `kind` and `ref` writes nothing and is also 204.

- 400 `{"error": …}`: the body is not an object, `kind` is not `video` or `rule`, or `ref` is not a string in the rule-ref format (checked whole, no trailing text).
- 401: no token, or an invalid or expired one. 403 `{"error": "Forbidden"}`: a token that is not a learner token.
- 403 `{"error": "pending_parent", "code": "pending_parent"}`: a `pending_parent` learner. Nothing is written; the client keeps their video/rule state in localStorage.
- 404 `{"error": …}`: no course account, an unknown topic, a rule that is not in the topic, or `kind: "video"` for a rule without a playable `video_url`.
- No rate limit of its own and not counted in the 20-per-minute answer limit: it writes at most one row per learner, rule and kind.

Stored as a `kurs_attempts` row with `kind` `video` or `rule`, `ref` the rule ref, `part` and `answer` null, `result` `done` (a partial unique index on `(learner_id, kind, ref)` for these kinds, insert `ON CONFLICT DO NOTHING`). Step rows never count toward mastery, attempts, `correct_share`, `last_practised_at`, `topics_started`, `progress` or Repeter. They do count for «Fortsett» (`continue`), `recent` in `/kurs/progress`, and the parent/tutor `last_active_at` and `sessions_7d`.

### `GET /kurs/progress`

```json
{
  "subjects": [{ "id": "1t", "progress": 18, "topics_started": 4, "topics_total": 24 }],
  "repeat": [RepeatItem],
  "recent": [
    { "at": "...", "kind": "svar", "ref": "<task ref>", "title": "Andregradslikninger", "label": "Oppgave 1a", "result": "Riktig · Fikk det til" }
  ],
  "continue": ContinueRef | null
}
```

`recent`: the latest 10 attempts and steps, newest first, already worded for the table (`label` = «Flervalg» / «Oppgave 1a» / «Video: <rule label>» / «Regel: <rule label>»; `result` = «Riktig», «Feil», «Kunne ikke sjekkes», «Fikk det til», «Delvis», «Ikke», and for steps «Så videoen» / «Leste regelen»; one row per attempt, so a self-rating is its own row). `kind` is `mc` | `svar` | `self` | `video` | `rule`. Rows also carry `topic_ref`.

Each `subjects[]` entry also has the catalog summary fields and `topics: [{ id, ref, title, mastery, attempts, correct_share, last_practised_at, video_count, mc_count, task_count }]` for the practised topics.

# `token_required` route audit (2026-12-23)

Course plan, stream A (`docs/superpowers/specs/2026-12-23-kurs-design.md`, "Revisions after critic review" → "Security").
Before self-signup learners can get a login token, every route behind `token_required` must check the caller's role or that the caller owns the data.

**Scope:** all 81 `@token_required` routes in `server/app.py` and `server/server_routes/*.py`. Line numbers are those of the `@…route` line after this change.

**Learner tokens:** `generate_token(user_id, kind="learner")` adds a `kind` claim, and `token_required` answers 403 to such a token. So a learner token cannot call any route below. The table is about the other risk: a parent or teacher (any valid non-learner token) calling a route meant for someone else. Only `@learner_required` routes (`GET/PATCH/DELETE /kurs/me`, stream B) accept learner tokens.

**"Check" column:**
- **admin**: `is_admin` in the route or in the `db/` function it calls.
- **self**: the route reads or writes only rows keyed by the caller's own `user_id`.
- **FK**: no check in code, but a foreign key to `teachers` makes the write fail for a non-teacher.
- **fixed**: the check was added in this change.
- **no**: missing.

An admin check inside a `db/` function raises `ValueError`, so the route returns 500 instead of 403. The data is still safe.

## Table

| Route | File:line | Intended caller | Check | Risk if any token holder calls it |
|---|---|---|---|---|
| GET /get-user-id | app.py:111 | any | self | None (echoes own id). |
| GET /is-admin | admin.py:10 | any | self | None. |
| POST /update-travel-pay | admin.py:20 | admin | admin | — |
| GET /analytics-dashboard | admin.py:58 | admin | admin | — |
| POST /update-student-discount | admin.py:73 | admin | admin (db) | — |
| GET /get-classes-for-student | classes.py:31 | parent | self | Own lessons only. Already in TODO: the response includes the teacher's full row (`hourly_pay`, `address`). |
| GET /get-classes-for-teacher | classes.py:40 | teacher | self | — |
| GET /get-all-classes | classes.py:49 | admin | admin (db) | — |
| POST /set-classes-to-invoiced | classes.py:59 | admin | admin (db) | — |
| POST /set-classes-to-paid | classes.py:72 | admin | admin (db) | — |
| GET /fetch-classes-for-teacher | classes.py:85 | teacher | self | — |
| POST /upload-new-class | classes.py:95 | teacher | partial | Checks only that the caller is a teacher. **Gap, already in TODO:** no `teacher_student` link check, so any teacher can bill any student. |
| POST /delete-class | classes.py:227 | teacher/admin | self or admin | — |
| GET /teacher/help-config | help.py:108 | teacher | self | — |
| PUT /teacher/help-config | help.py:120 | teacher | self + FK | A non-teacher gets a 500. |
| GET /teacher/my-sessions | help.py:137 | teacher | self | — |
| POST /teacher/my-sessions | help.py:149 | teacher | self + FK | The FK on `help_sessions.teacher_user_id` stops a non-teacher from publishing a Zoom link. |
| GET /teacher/queue | help.py:187 | teacher | self | — |
| POST /teacher/queue/&lt;id&gt;/admit | help.py:246 | teacher | **fixed** (session owner) | Before: anyone could change any queue entry. |
| POST /teacher/queue/&lt;id&gt;/complete | help.py:270 | teacher | **fixed** (session owner) | Before: anyone could complete any entry and send the completion email. |
| POST /teacher/queue/&lt;id&gt;/no-show | help.py:344 | teacher | **fixed** (session owner) | Before: anyone could mark any entry as no-show and send the email. |
| DELETE /teacher/my-sessions/&lt;id&gt; | help.py:407 | teacher/admin | owner or admin (db) | — |
| GET /admin/help-sessions | help.py:424 | admin | admin | — |
| DELETE /admin/help-sessions/&lt;id&gt; | help.py:450 | admin | admin | — |
| POST /admin/teacher/&lt;id&gt;/toggle-availability | help.py:465 | admin | admin | — |
| GET /admin/teachers/availability | help.py:487 | admin | admin | — |
| GET /get-new-students | order.py:45 | admin | admin (db) | — |
| GET /get-new-students-with-preferred-teacher | order.py:58 | admin | admin (db) | — |
| GET /get-new-students-for-teacher | order.py:69 | teacher | self | — |
| POST /update-new-student | order.py:84 | admin (`app/admin/newStudentsWorkflow.tsx`) | **fixed** (admin) | Before: `alter_new_student` only checked that the caller is a teacher, so any teacher could edit any lead. |
| POST /hide-new-student | order.py:202 | admin | admin (db) | — |
| POST /hide-new-student-from-new-students-table | order.py:216 | admin | admin (db) | — |
| POST /submit-new-student-manual | order.py:302 | admin (`app/admin/manualSubmitForm.tsx`) | **fixed** (admin) | Before: anyone could insert leads into the admin list. |
| POST /request-new-teacher | order.py:401 | parent | self (caller must be a student row) | **Ambiguous:** a parent can request any teacher, including retired or frozen ones, and that sends emails to the teacher and the admin. |
| GET /get-new-orders | order.py:470 | parent | self | — |
| POST /cansel-order | order.py:490 | parent (`app/min-side/newStudents/orderCard.tsx`) | **fixed** (own open order) | Before: anyone could hide any `teacher_student` row by `row_id`, which ends a live tutoring link. |
| POST /update-order | order.py:509 | parent (`orderCard.tsx`) | **fixed** (own open order) | Before: anyone could edit any order's location and comments. |
| POST /teacher-accepts | order.py:532 | teacher (`app/min-side-laerer/newStudents.tsx`) | **fixed** (own open order) | Before: anyone could accept any order (and so create an accepted link) and send email to any address. **Still open, see TODO:** the email address comes from the client, and a rejection still sets `teacher_accepted_student = True`. |
| POST /remove-teacher-from-student | order.py:584 | admin | admin (db) | — |
| POST /assign-teacher-for-student | order.py:624 | admin | admin (db) | — |
| POST /submit-new-teacher-referal | order.py:644 | teacher | teacher lookup | — |
| GET /pensum/chats | pensum.py:275 | parent/teacher | self (domain) | — |
| POST /pensum/chats | pensum.py:282 | active parent/teacher | role (domain `NotAllowed`) | — |
| GET /pensum/chats/&lt;id&gt; | pensum.py:293 | owner | owner (domain) | — |
| DELETE /pensum/chats/&lt;id&gt; | pensum.py:299 | owner | owner (domain) | — |
| POST /pensum/chats/&lt;id&gt;/messages | pensum.py:306 | owner | owner + role (domain) | — |
| POST /pensum/chats/&lt;id&gt;/share | pensum.py:314 | owner (teacher) | owner + role (domain) | — |
| DELETE /pensum/chats/&lt;id&gt;/share | pensum.py:321 | owner | owner (domain) | — |
| POST /pensum/shared/&lt;token&gt;/copy | pensum.py:351 | active parent/teacher | role (domain) | — |
| POST /submit-quiz | quiz.py:74 | teacher | self + FK | **Gap, already in TODO:** the client reports its own score. |
| GET /get-quiz-status | quiz.py:100 | teacher | self | — |
| POST /upload-quiz | quiz.py:111 | admin | admin | — |
| POST /upload-questions | quiz.py:141 | admin | admin | — |
| POST /delete-quiz | quiz.py:186 | admin | admin | — |
| POST /upload-review | review.py:9 | parent | **fixed** (accepted, non-hidden link) | Before: any parent could review any teacher. (The FK on `reviews.student_user_id` already blocked non-students.) |
| GET /get-students | student.py:22 | teacher | self | — |
| GET /get-student | student.py:33 | parent | self | — |
| GET /get-all-students | student.py:45 | admin | admin (db) | — |
| POST /set-student-to-inactive | student.py:58 | admin | admin (db) | — |
| POST /set-student-to-active | student.py:71 | admin | admin (db) | — |
| POST /freeze-student | student.py:84 | admin | admin (db) | — |
| POST /unfreeze-student | student.py:97 | admin | admin (db) | — |
| POST /upload-notes-about-student | student.py:110 | admin | admin (db) | — |
| GET /get-student-without-teacher | student.py:125 | admin | admin (fixed earlier on 2026-12-23) | Not deployed yet; see TODO. |
| GET /task/teacher-tasks/all | task.py:61 | admin | admin | — |
| GET /task/all | task.py:75 | admin | admin | — |
| PUT /task/&lt;id&gt;/status | task.py:89 | admin | admin | — |
| PUT /task/&lt;id&gt;/notes | task.py:111 | admin | admin | — |
| POST /task/&lt;id&gt;/complete | task.py:130 | admin | admin | — |
| GET /get-teacher | teacher.py:22 | teacher | self | — |
| GET /get-teacher-for-student | teacher.py:36 | parent | self | Own teachers only. Returns the full teacher row (`hourly_pay`, `address`, `notes`); see TODO. |
| POST /toggle-wants-more-students | teacher.py:70 | teacher | self | Updates no row for a non-teacher. |
| POST /update-teacher-profile | teacher.py:88 | teacher | self | Updates no row for a non-teacher. |
| POST /upload-notes-about-teacher | teacher.py:115 | admin | admin (db) | — |
| POST /retire-teacher | teacher.py:168 | admin | admin (db) | — |
| POST /reactivate-teacher | teacher.py:189 | admin | admin (db) | — |
| POST /freeze-teacher | teacher.py:208 | admin | admin (db) | — |
| POST /unfreeze-teacher | teacher.py:226 | admin | admin (db) | — |
| GET /get-available-subjects | teacher.py:253 | teacher | self | — |
| POST /update-available-subjects | teacher.py:263 | teacher | self + FK | — |
| POST /upload-teacher-image | teacher_images_and_about_me.py:13 | teacher (`min-side-laerer`) | **fixed** (teacher lookup) | Before: a non-teacher could upload a file to the public image bucket. The FK only failed afterwards, on the about-me upsert. |
| GET /kurs/children | kurs.py:516 | parent | self | Only learners linked to the caller's own `students.user_id` after the parent confirmed the link. |
| GET /kurs/learner/&lt;id&gt;/progress | kurs.py:530 | tutor | accepted, non-hidden `teacher_student` row to the learner's linked family | 404 for both not found and not yours. |
| POST /kurs/admin/cleanup-pending | kurs.py:567 | admin | admin | — |

## Ambiguous routes (left unchanged, listed in TODO.md)

- `/request-new-teacher`: should parents be able to request retired or frozen teachers? Every request emails the teacher and the admin.
- `/teacher-accepts`: the email recipient (`mail_student`) and name come from the client, not from the order row. A rejection also sets `teacher_accepted_student = True` (`update_new_order(row_id, True, …)`), so a rejected order becomes an accepted link. That link counts for `/upload-review` and for the planned tutor visibility. Is that intended?
- `/upload-review`: the check uses an accepted, **non-hidden** link (`get_teacher_for_student`, the same list the review form shows). A family whose link was hidden can no longer review that teacher. Is that intended?

## Other findings outside `token_required`

These are unauthenticated routes, so they are outside this audit's scope, but they matter more than anything above. All of them are added to TODO.md.

- **GET `/get-teacher-student`** (`order.py`, no login) returns every active link with the full teacher row (`hourly_pay`, `address`, `phone`, admin `notes`) and the full family row. Callers: the admin pages and `app/min-side-laerer/page.tsx`, via `hooks/use-teacher-student.tsx` with `auth: false`.
- **GET `/get-all-teachers-join-students`** (`teacher.py`, no login) returns every family row joined with its teacher. No frontend caller.
- **GET `/get-all-teachers`** (`teacher.py`, no login) returns full teacher rows (`hourly_pay`, `address`, `phone`, admin `notes`). Caller: `hooks/use-teachers.tsx`.
- Unauthenticated GETs that send email or change data: `/send-email-to-teachers-without-about-me`, `/send-email-to-teachers-without-quizes` (`teacher.py`), `/send-email-to-teachers-and-students-with-few-classes` (`classes.py`), `/hide-old-orders` (`order.py`).

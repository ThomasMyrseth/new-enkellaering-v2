# TODO

Follow-ups that are known but not done yet. Add new ones as you find them, and remove an item when it is done.

## Security

- [ ] Rotate the Firebase service account key. Then remove `server/firebase_service_account.json` and `server/flask_session/*` from git (and from history if needed), and keep them out of the Docker image (`server/.dockerignore`).

- [ ] Two unauthenticated GET routes send emails in production: `/send-hello-email` (`server/server_routes/email.py:22`) and `/send-email-about-inactive-students-to-admin` (`email.py:505`). Protect them (Cloud Tasks OIDC or admin token) or remove them.
- [ ] Login tokens are written to the logs: `generate_token`/`decode_token` log the full JWT (`server/server_routes/config.py:20,29`). Log the user id only.
- [ ] The `enkellaering-resumes` bucket is public. Anyone with the URL can download a job applicant's CV, and the URLs are the name plus 8 hex characters (`server/db/inserts.py:354`). Make the bucket private and serve signed URLs.
- [ ] `server/server_routes/config.py` creates a Firestore client for the production project (`enkel-laering`) at import, also in local dev. Check whether anything still uses Firestore; remove it or make it configurable.
- [ ] `/upload-new-class` never checks that the teacher is linked to the students (`teacher_student`). Any logged-in teacher can register billed lessons, emails and pensum for any `student_user_id` (`server/server_routes/classes.py`, `insert_classes` only checks that the teacher exists in `server/db/inserts.py`). Reject student ids the teacher has no accepted link to.
- [ ] `/get-classes-for-student` sends the whole teacher row to parents, including `hourly_pay` and `address` (`server/db/gets.py` `get_classes_for_student`, `teacher.as_dict()`). Send only the name.
- [ ] The new-lesson emails put the teacher's `comment` into the HTML unescaped (`sendNewClassToStudentMail` / `sendNewClassToTeacherMail` in `server/server_routes/email.py`), so a teacher can inject HTML into a parent's email. Wrap it in `html.escape`, as the pensum block already is.

## Tooling

- [ ] Upgrade the Supabase CLI (installed v2.75, current v3.x). Then set `[api] auto_expose_new_tables = false` in `supabase/config.toml` so the local stack matches production's grant behaviour.

- [ ] `npm run lint` is broken: `next lint` was removed in Next 16 (`enkellaering_ui/package.json`). Switch the script to `eslint .`, and bump `eslint-config-next` to match Next 16.
- [ ] `npm run build` logs `ReferenceError: location is not defined` while prerendering `/logout`: `enkellaering_ui/app/logout/page.tsx` calls `router.push('/')` during render as well as in `useEffect`. Drop the render-time call.

## Pensumhjelp (AI curriculum assistant)

- [ ] Stream chat answers (SSE) instead of waiting for the whole answer. Put it behind the `AssistantModel` port.
- [ ] Admin editor for the knowledge base. Today, every change is a git edit to `server/knowledge_base/`.
- [ ] Competitors can read the public KB pages. This was accepted for SEO; revisit if it becomes a problem.
- [ ] Chat quota is check-then-act (`SendMessage` in `server/pensum/tutoring/application/use_cases.py`): the count runs before the seconds-long model call and the usage row is written after it, so parallel sends from one user can all pass the hourly cap (bounded by in-flight requests: 16 per Cloud Run instance). Accepted in the design to keep DB transactions out of the model call. Fix: reserve a 0-token usage row first under `pg_advisory_xact_lock(hashtext(user_id))` (count + insert in one short transaction), update it with real tokens after, and allow one request in flight per user.
- [ ] No cap on creating or copying chats (`start_chat`, `copy_shared` in `server/pensum/tutoring/application/use_cases.py`). Only logged-in active users can, so the risk is low; add a per-user cap if it is abused.
- [ ] Long display equations in some KB solutions (e.g. R2) scroll sideways inside their box on phones. Consider breaking long chains with `aligned` when editing those topics.
- [ ] Sign OpenAI's Data Processing Addendum (DPA) in the OpenAI dashboard before launch (we send students' chat messages to OpenAI).

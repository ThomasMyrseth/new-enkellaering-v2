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
- [ ] 1P KB GeoGebra rules may mislead. According to the GeoGebra manual, `Nullpunkt(f, start, slutt)` (Root) gives only one root in the interval, but the bullet in `1p/funksjoner/funksjoner-med-digitale-verktoy.md` is titled «Nullpunkter». `RegEksp` (FitExp) gives the form a·e^(bx), not a·b^x; FitGrowth gives a·b^x, but its Norwegian name was not checked. This affects `1p/modellering/lineaere-og-eksponentielle-modeller.md` (Regresjon rule, eksamen-1 solution). The bullet lines are checklist ids, so change them only on purpose.
- [ ] Facts in KB bullet lines to check, found while writing the explanations. The bullet lines are checklist ids saved on lessons, so change them only on purpose:
  - `r1/grenseverdier-og-kontinuitet/kontinuitet-og-deriverbarhet.md` and `s1/grenseverdier-og-kontinuitet/kontinuitet.md`: «Diskontinuerlige funksjoner i praksis» lists trinnskatt and strømstøtte, but the total tax and the support amount have no jumps (only the tax rate jumps). Porto is the only real jump.
  - `2p/personlig-okonomi/lan.md`: «Boliglån krever minst 15 % egenkapital». The requirement is 10 % from 1 January 2025 (utlånsforskriften, regjeringen.no press release 4 December 2024). The explanation under it already says so; the bullet line still says 15 %.
  - `2p/sentralmal-og-spredningsmal/klassedelt-datamateriale.md` and the eksamen-4 table in `2p-y/statistikk/frekvens-og-gruppert-materiale.md` write intervals as `[a, b)`; the explanations and the rest of the KB use the Norwegian `[a, b\rangle`.
  - `1p/okonomi/lonn-og-skatt.md` and `1p-y/personlig-okonomi/lonn-og-trekk.md`: the Feriepenger bullet says «vanlig sats 12 %», while `2p/indekser-og-lonn/brutto-og-nettoinntekt.md` says 10,2 %. The ferielov rate is 10,2 %; 12 % applies with five weeks' holiday through a tariff agreement. The explanations under all three already say so.
- [ ] Sign OpenAI's Data Processing Addendum (DPA) in the OpenAI dashboard before launch (we send students' chat messages to OpenAI).
- [ ] In dark mode every yellow Pensumhjelp button and badge turns stone grey: the shadcn variants' `dark:bg-stone-*` classes (`components/ui/badge.tsx:12`, `components/ui/button.tsx:18`) survive twMerge, so `className="bg-yellow-400 …"` only wins in light mode (10 places in `components/pensum/`, e.g. `PensumAiButton.tsx`, `PensumAssistant.tsx`). Add a `yellow` variant (or `dark:bg-yellow-400 dark:text-yellow-950`) once, and use it everywhere.

## Pensum videos (`video/`)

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

## UI (older pages)

- [ ] The carousel arrows on Min side (`components/ui/apple-cards-carousel.tsx:138-152`) are `z-40`, above the mobile menubar (`z-20`), so they float over it when the page scrolls on phones.
- [ ] Remaining Lighthouse accessibility failures on `/min-side` (94) and `/min-side-laerer` (93): no `<main>` landmark (root layout), the teacher picker in LeaveReview is a `div role="combobox"` with no name, a carousel `h3` skips a heading level, «Totalt: …kr.» is an `h4` out of order, and the student radio's second line (`text-neutral-600` on black) has contrast 2.68 in dark mode.
- [ ] The desktop sidebar menu labels («Bestill», «Pensumhjelp», «Logg ut» …) are `#717478` on the slate-200 page, contrast 3.8 (needs 4.5). Lighthouse flags all 13 on every page with the sidebar (seen on `/pensum/r2/trigonometri/trigonometriske-likninger` at 1280 px). Darken the label colour in the sidebar component.
- [ ] Teacher Min side logs `value prop on input should not be null` (`app/min-side-laerer/changeProfileInfo.tsx:116`) and `<h4>` inside `<p>` (`app/min-side-laerer/yourStudents.tsx:71`), and shows `NaN` kr when the teacher has no hourly pay (`yourStudents.tsx:202`).

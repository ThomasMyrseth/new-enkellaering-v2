# Kurs: show everything Pensumhjelp shows

Date: 2026-12-24. Status: approved with the user's choices (read-only key points, all chapter figures).

## Why

A student in Kurs sees less than a teacher in Pensumhjelp. The user asked that "figures and all other relevant contents from pensumhjelp should be in kurs".

## Pensumhjelp versus Kurs

Pensumhjelp topic content, and whether the Kurs lesson shows it today:

| Pensumhjelp content | Kurs today | Source |
|---|---|---|
| Rule statement and «Vis forklaring» text | Yes, in the rule step | `Topic.rules_md` |
| Topic intro (what the topic is) | No | `Topic.intro_md` |
| «Nøkkelpunkter» with their explanations | No | `Topic.key_points_md` |
| Interactive figures (26, one per chapter at most) | No | `Chapter.figures`, `server/knowledge_base/<fag>/<kap>/figurer/*.html` |
| Chapter intro and «Kompetansemål» | No | `Chapter.intro_md`, `Chapter.aims` |
| Exam tasks with source and PDF link | Yes, as long-answer tasks | `Task.source` |
| Practice tasks with hint and solution | Yes, with answer check | `Task.parts` |
| Videos | Yes | `RuleItem.video_url` |
| AI chat («Send til chat») | No, deferred to v2 by earlier decision | — |

The public topic endpoint (`GET /pensum/<fag>/<kap>/<tema>`, `server/server_routes/pensum.py` `_topic` plus `chapter`) already returns `intro_md`, `key_points_md`, `chapter.aims` and `chapter.figures` with `html_path`. The Kurs lesson page already calls it (`fetchTopic` in `app/kurs/[fag]/[kapittel]/[tema]/page.tsx`) and drops those fields. Most of this is frontend work.

## Design (revised after critic review; user decisions 2026-12-24)

The critic rejected the first draft:
- A required «Nøkkelpunkter» step needed backend changes (`POST /kurs/step` only accepts `<topic>/regel/<rule-id>`), and it would reopen all 267 finished lessons.
- Placing each figure in one topic would drop figures that Pensumhjelp shows.

The user chose the smaller options. All of this is frontend-only.

1. **Topic intro:** `intro_md` under the lesson title. The «N regler. For hver regel …» line stays.
2. **Nøkkelpunkter:** a read-only block under the lesson path. It reuses the exported `BulletList` from `components/pensum/ChapterOverview.tsx`, with «Vis forklaring». It is not a step and nothing is saved, so finished lessons stay finished.
3. **Figures:** every lesson shows all of its chapter's figures under the path, with the existing `FigureCard`, as the Pensumhjelp topic page does. There are no meta tags, no parser change and no content pass.
4. **Chapter intro and Kompetansemål** go on `/kurs/<fag>`, at the top of each chapter's accordion content. `app/kurs/[fag]/page.tsx` already loads every chapter with `fetchChapter`. The aims stay in the server HTML (`forceMount`).

### Not in this plan

- AI chat in Kurs: still v2. It needs the OpenAI data agreement first.
- Rewriting KB content: Kurs shows the same text as Pensumhjelp.

## Order and checks

1. Frontend: the four changes above. Then testing-engineer (`npm test`, `npx tsc --noEmit`, `npm run build`), frontend-designer (390/768/1280 px, light and dark, figure iframe height inside the lesson), and ux-flow-tester (the extras must not compete with the step's one next action, and the bottom bar must not cover them).
2. Commit to `feature/kurs-pensum-parity` and open a PR into `main`. Do not merge.

No backend change, no database migration, no new env vars. The frontend deploy is enough.

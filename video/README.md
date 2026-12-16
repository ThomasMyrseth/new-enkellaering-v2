# Pensum explainer videos

Narrated Manim videos that explain one Pensumhjelp rule each. They are published on YouTube, and Pensumhjelp links to them with a «Se video» button. Design: `docs/superpowers/specs/2026-12-15-pensum-videos-design.md`.

## Setup

Needs LaTeX, ffmpeg, cairo and pango (`brew install --cask mactex` and `brew install ffmpeg cairo pango`), plus uv.

```sh
cd video
uv sync
```

Create `video/.env` (git ignores it):

```
ELEVEN_API_KEY=...
ELEVEN_VOICE_ID=...        # the chosen voice; the render fails without it, it never falls back
ELEVEN_MODEL_ID=eleven_v4  # optional
```

## Render

Always run from `video/`.

| What | Command |
|---|---|
| Silent draft (free, for layout and timing) | `DRAFT=1 uv run manim -ql scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen` |
| Preview with voice | `uv run manim -ql scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen` |
| Final, 1080p | `uv run manim -qh scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen` |
| One frame | add `-s` (last frame) or `-n <start>,<end>` (animation range) |
| Tests | `uv run pytest` |

Videos end up in `media/videos/…`. **Render twice:** the agenda in the intro shows chapter times from the previous render (`enkel/chapters.py`), and the second render is free because the audio is cached. The render log warns while the times are not final, and ends with the chapter list to paste into the YouTube description.

Each voice clip is sent with the line before it (`previous_text`), so the voice flows between clips. Editing one line therefore also buys the next line again.

Paid ElevenLabs audio is cached in `voice_cache/<SceneClass>/`, one folder per video so several videos can render at once: an unchanged sentence is never paid for twice. Don't delete `voice_cache/` unless you mean to regenerate the voice. For example, after upgrading to a commercial plan before publishing, the audio must be regenerated.

## Which videos exist

`VIDEOS.md` lists every KB rule with its video status (missing, scene, preview, final, published). It is generated; after adding a scene, rendering or publishing, run from the repo root:

```sh
server/venv/bin/python video/catalog.py
```

## Writing the next video

1. **Pick one rule** from a topic file in `server/knowledge_base/`. Take the content from the rule's explanation: what it is, «Hvorfor», «Eksempel», «Vanlig feil».
2. **Find a real exam task** that uses the rule. The KB's exam tasks are rewritten with new numbers (`docs/pensum-kb-format.md`, "Rewrite, never copy"), so open the PDF at the `pdf:`/`side:` the task cites and copy the original text. Credit it on screen as «Eksamen <fag> <vår/høst> <år> · Del <n> · Oppgave <n>» and «Kilde: Utdanningsdirektoratet». Write the solution yourself. Never use matematikk.net's solution text.
3. **Copy the pilot's structure:** `scenes/<fag>/<tema>/<regel>.py`. The video covers what the rule is, what it is used for, the rule, a worked example, common mistakes and a real exam task, but that list is a guideline, not an order:
   - **Show an example early.** Students need to see the rule work before details make sense.
   - **Skip the derivation** («Hvorfor») unless it helps students use the rule.
   - **Clean numbers:** pick examples whose answers are whole numbers (abc: x² − 4x + 3 = 0 gives 1 and 3), and reuse them in the mistakes.
   - **The first frame is never blank:** add the opening picture with `self.add(...)` before the first animation, then animate on top of it.
   - **Agenda with times** right after the hook, from `AGENDA` (see Render).
4. **Narration** is Norwegian bokmål, with the math spoken out ("x i andre", "kvadratroten av", "delt på to a", "pluss minus"). Write it the way a teacher talks: address the student as «du», vary sentence length, and don't read out every symbol of a long line the student can see. Prefer a few longer voiceover blocks with bookmarks over many short ones: each block break is a pause. Write «a-b-c» for letters that must be read one by one. Use `<bookmark mark='…'/>` + `self.wait_until_bookmark(…)` to time each step.
5. **Check the math:** every equation step against the previous one with sympy, and every number on screen.
6. **Draft first** (`DRAFT=1`), check layout, then render with voice and have a teacher review it.
7. **Publish:** upload to YouTube, then add `video-<regel-id>: https://www.youtube.com/watch?v=<id>` to the topic file's frontmatter. Remove `?si=…` / `&t=…` from share links.

**Never rename a KB topic file or a rule that has a video.** The outro shows the topic URL, and the frontmatter key uses the rule id.

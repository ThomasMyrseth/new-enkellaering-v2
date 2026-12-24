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
ELEVEN_MODEL_ID=...        # optional override
```

New scenes are voiced with `eleven_v4_turbo` (half the credits of `eleven_v4`; chosen 2026-12-23 after a listening test). A scene that already has cached audio keeps the model it was made with, so a video never mixes two models and re-renders of the first 40 scenes (`eleven_v4`) still hit their cache.

## Render

Always run from `video/`.

| What | Command |
|---|---|
| Silent draft (free, for layout and timing) | `DRAFT=1 uv run manim -ql scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen` |
| Preview with voice | `uv run manim -ql scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen` |
| Preview with voice, rendered twice | `./render.sh scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen` |
| Final, 1080p60, rendered twice (for YouTube) | `./render.sh scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen final` |
| One frame | add `-s` (last frame) or `-n <start>,<end>` (animation range) |
| Tests | `uv run pytest` |

`render.sh` gives each scene its own LaTeX folder (`media/Tex/<SceneClass>/`), so several videos can render at once, and turns off Manim's cache: a cached animation adds its exact length to the clock and a rendered one whole frames, so a mix moves the chapter times between the two passes.

Videos end up in `media/videos/…`. **Render twice:** the agenda in the intro shows chapter times from the previous render (`enkel/chapters.py`), and the second render is free because the audio is cached. The render log warns while the times are not final, and ends with the chapter list to paste into the YouTube description.

Each voice clip is sent with the line before it (`previous_text`), so the voice flows between clips. Editing one line therefore also buys the next line again.

Paid ElevenLabs audio is cached in `voice_cache/<SceneClass>/`, one folder per video so several videos can render at once: an unchanged sentence is never paid for twice. Don't delete `voice_cache/` unless you mean to regenerate the voice. For example, after upgrading to a commercial plan before publishing, the audio must be regenerated.

## Publish on YouTube

`upload.py` uploads every scene that has a final render, puts each video in its subject's playlist («Matematikk 1T»), and adds the `video-<regel-id>` link that shows «Se video» on Pensumhjelp. `youtube.json` (committed) records each upload, so a rerun never uploads a video twice and finishes what a failed run left.

One-time setup, in the Google Cloud console:

1. Pick a project and enable **YouTube Data API v3**.
2. **OAuth consent screen**: user type External, publishing status Testing, and add the Google account that owns the YouTube channel as a test user.
3. **Credentials → Create OAuth client ID → Desktop app**. Download the JSON and save it as `video/youtube_client_secret.json` (git ignores it).

The first run with `--upload` or `--publish` opens a browser to sign in. Choose the channel's account (or its brand account). The script then saves the channel in `youtube.json` and stops, so you can check it's the right one; every later run refuses any other channel. The token is saved in `video/youtube_token.json` (git ignored). In Testing mode Google expires it after 7 days, and the script then asks you to sign in again.

Before the first public video, phone-verify the channel (links in descriptions are only clickable on a verified channel), and choose in YouTube Studio whether comments are on, held for review or off: the viewers are teenagers, and the API can't set this.

From `video/`:

```sh
./render.sh <scene.py> <SceneClass> final   # each new video
uv run python upload.py                     # dry run: titles, descriptions, what's blocked and why
uv run python upload.py --upload            # upload as private; then commit youtube.json and check them in YouTube Studio
uv run python upload.py --publish           # make them public and add the «Se video» links
uv run python upload.py --publish Kjerneregelen   # every mode takes scene classes, to handle only those
```

Commit `video/youtube.json` right after `--upload`: it is the only record of what was uploaded, and without it the next run uploads everything again. After `--publish`, from the repo root: `server/venv/bin/python video/catalog.py`, run the KB tests, commit `video/youtube.json` and the changed topic files, and deploy the backend (the KB ships in its image).

- **Reject a video after review:** delete it in YouTube Studio. The next `--publish` marks it deleted in `youtube.json`, and after you fix it and render it again, `--upload` uploads the new version.
- **Interrupted upload:** a video can be left «pending» in `youtube.json` when the connection died for good. Look for it in Studio: if it's there, put its id in the entry and set status to private; if not, delete the entry.
- **Renamed scene or rule:** the script refuses a rule that already has a video in `youtube.json` or a link in the KB, so a rename never uploads it twice.

- **Title:** «Hva er <regel>? | <fag> matematikk». Set `TITLE = "…"` in the scene when that reads wrong.
- **Description:** the chapter list from the render, the Pensumhjelp link, the exam credit from the scene docstring's `Exam task: Eksamen …, Utdanningsdirektoratet` line (required), and «Stemmen i videoen er AI-generert.»
- **Linking:** a video is linked only once YouTube has finished processing it, and the topic file is parsed again after each link; a link that would break the KB is undone.
- **Sound:** the upload gets a loudness-normalized copy (-14 LUFS, in `media/upload/`); the narration renders quiet.
- **Quota:** YouTube allows 100 uploads a day, and adding to a playlist or publishing costs 50 of 10 000 daily units (about 200 videos a day). When it runs out, the script stops and says so; run the same command again after midnight Pacific time.
- Videos are marked not made for kids. Reconsider that for 7. trinn videos.

## Which videos exist

`VIDEOS.md` lists every KB rule with its video status (missing, scene, preview, final, published). It is generated; after adding a scene, rendering or publishing, run from the repo root:

```sh
server/venv/bin/python video/catalog.py
```

## Writing the next video

1. **Pick the video's rules** from a topic file in `server/knowledge_base/`. Take the content from each rule's explanation: what it is, «Hvorfor», «Eksempel», «Vanlig feil». Two kinds of video (decided 2026-12-23, see `reports/Explainer video format and TTS costs.md`):
   - **Own video** for a rule students search for by name (abc-formelen, sinussetningen, kjerneregelen, a named method). This is the format of the first 46 scenes.
   - **Topic-family video** for small related rules (the power rules, the kvadratsetninger, unit conversion, area formulas): one chapter per rule, in one video, with one hook, agenda, exam task and summary.
2. **Find a real exam task** that uses the rule. The KB's exam tasks are rewritten with new numbers (`docs/pensum-kb-format.md`, "Rewrite, never copy"), so open the PDF at the `pdf:`/`side:` the task cites and copy the original text. Credit it on screen as «Eksamen <fag> <vår/høst> <år> · Del <n> · Oppgave <n>» and «Kilde: Utdanningsdirektoratet». Write the solution yourself. Never use matematikk.net's solution text.
3. **Copy the pilot's structure:** `scenes/<fag>/<tema>/<regel>.py`. The video covers what the rule is, what it is used for, the rule, a worked example, common mistakes and a real exam task, but that list is a guideline, not an order:
   - **Show an example early.** Students need to see the rule work before details make sense.
   - **Skip the derivation** («Hvorfor») unless it helps students use the rule.
   - **Clean numbers:** pick examples whose answers are whole numbers (abc: x² − 4x + 3 = 0 gives 1 and 3), and reuse them in the mistakes.
   - **The first frame is never blank:** add the opening picture with `self.add(...)` before the first animation, then animate on top of it.
   - **Short hook** (about 20–30 s): one picture and one question, then straight to the agenda.
   - **Agenda with times** right after the hook, from `AGENDA` (see Render). Keep it narrated, with each item highlighted as it is read: it tells the student what is coming.
   - **Short summary** (about 20–30 s): the rule card and one line per point, not a replay of the video.
4. **Narration** is Norwegian bokmål, with the math spoken out ("x i andre", "kvadratroten av", "delt på to a", "pluss minus"). Write it the way a teacher talks: address the student as «du», vary sentence length, and don't read out every symbol of a long line the student can see. Prefer a few longer voiceover blocks with bookmarks over many short ones: each block break is a pause. Write «a-b-c» for letters that must be read one by one. Use `<bookmark mark='…'/>` + `self.wait_until_bookmark(…)` to time each step.
5. **Check the math:** every equation step against the previous one with sympy, and every number on screen.
6. **Draft first** (`DRAFT=1`), check layout, then render with voice and have a teacher review it.
7. **Publish:** upload to YouTube, then add `video-<regel-id>: https://www.youtube.com/watch?v=<id>` to the topic file's frontmatter. Remove `?si=…` / `&t=…` from share links.

**Lessons from the first 26 videos:**
- The voiced video runs 5–10 % longer than the silent draft. For a video under 8 minutes, keep the draft under about 7:15.
- An exam task is used by one video only, counted per oppgave, not per PDF page. Check with `grep -h "^Exam task:" scenes/*/*/*.py`.
- Bookmarks work only inside f-strings: `f"… {mark('x')} …"`. In a joined string, a part without `f` is read aloud.
- Leave off axis numbers that a curve or a level line passes through, and place them beside the crossing instead.
- After `LaggedStart(GrowFromCenter(d) for d in group)`, remove the dots with `self.remove(*group)`; `self.remove(group)` leaves them on screen.
- Clear the updaters of an `always_redraw` object before fading it out, or the updater resets its opacity and the fade never shows.
- Arial `Text` has no superscripts: put powers in `MathTex`.
- Contact sheets at `fps=1/10,tile=6x8` cover 8 minutes in one image.
- sympy is not in the video venv: run the checks with `uv run --offline --no-project --with sympy python checks.py`. sympy's `limit()` can be wrong at the break point of a `Piecewise`, so take one-sided limits piece by piece.
- Any group whose parts were animated one by one (`Create(g[0])`, `FadeIn(g[1])`) is in the scene as loose parts: remove it with `self.remove(*g)` before swapping in an `always_redraw` copy.
- Create a `SurroundingRectangle` after the last `fit()`, `arrange()` or `move_to()` of its target; one made earlier stays where the target was. Likewise `fit()` each line before `arrange()`.
- `axes.plot(f, x_range=[a, b])` samples at the axes' tick step: pass a step (`[a, b, 0.01]`) for steep branches near an asymptote.
- Start a chapter's picture at the start of its voiceover block, not at the first bookmark, or the frame sits empty under the heading for seconds.
- Never start a second render of the same scene while one runs (`pgrep -fl "[b]in/manim .*<Class>"`): they share `media/Tex/<Class>` and break each other. A plain `pgrep -f "manim .*<Class>"` also matches its own shell, so a wait loop on it never ends.
- Don't edit a scene while `render.sh` runs: pass 2 reads the file again, so its agenda times won't match pass 1.
- `pdftotext` flattens superscripts (e^{−x+1} came out as «e − x +1»). Render the PDF page (`pdftoppm -png -r 150`) and read it before you copy a formula.
- Say products in full in the narration («a ganger b»): the voice reads «a b» as two letters.
- Call `fit()` before `next_to()`, `set_x()` or `arrange()`: it shrinks around the centre. A long exam text also needs its height capped, or it runs off the bottom.
- An updater added with `add_updater` doesn't run before the first frame: pass `call_updater=True`, or the label sits at the origin in frame 0.
- `to_edge(UP)` only moves vertically: `move_to(ORIGIN)` a hand-placed group built from x = 0 first.
- The "no empty frame" rule applies to every screen, not only a chapter's first: show the first element at the start of the voiceover block, before `wait_until_bookmark`.
- RED is for «Vanlig feil» only. A correct «finnes ikke» or «ingen løsning» stays in the normal colours.
- Graphs mostly below the x-axis: `x_axis_config={"label_direction": UP}` puts the numbers where the curve isn't. Drop one number on one screen with `axes.x_axis.numbers.remove(axes.x_axis.numbers[i])`.
- sympy: `Float(4.0) == 4` is False (use `Rational`), `is_strictly_increasing` on a closed interval fails when f′ = 0 at an end (check the open interval), and it can't simplify atan(3/4) + atan(4/3) − π/2 (check sums like that numerically). Never name a scratch file after a stdlib module (`copy.py`): sympy then fails with a misleading mpmath ImportError.
- Budget about 5 800 narration characters: at about 0,07 s per character that is a 7:00 draft.
- 2026-12-23: In a multi-part `MathTex("2^3", "=", "2^{3+2}")`, the glyphs of part k are `m[k][i]`. `m[k][0][1:]` is an empty group, so a colour set on it silently does nothing (single-string `MathTex`: `m[0][i]`).
- 2026-12-23: TeX puts no space between «=» and a bare `?` (a closing symbol): write `"{?}"`.
- 2026-12-23: When a block ends on the answer, add `self.wait(1.5)` before `clear()`, or the answer box finishes drawing just as the screen fades.
- 2026-12-23: Narrated agenda with highlight: copy it from the topic-family pilot `scenes/1p/potenser/potensreglene.py` (all rows at once, dimmed; a FILL `RoundedRectangle(...).set_z_index(-1)` moves to each row at its bookmark).
- 2026-12-23: Topic-family pilot, measured: a rule chapter (card, example, factor-by-factor «why», one application) is 750–900 narration characters and 52–65 s of draft. Four rules plus hook, agenda, mistakes, exam and summary came to 6 000 characters and a 7:23 draft.

**Shared by every scene (2026-12-23):**
- Import `VoiceoverScene` from `enkel.voice`, not from `manim_voiceover`: it adds a 1 s pause after every voiceover block (`BLOCK_PAUSE`), so the video breathes between steps. Put a new concept in a new block to give it that pause.
- The hook screen shows the logo bottom-right (`brand = logo(1.1).to_corner(DR, buff=0.3)`, from `enkel.theme`). It is an `ImageMobject`: fade it out in a `Group`, never a `VGroup`.
- End `construct()` with `end_card(self)` before `self.chapters.save()`: a 3 s logo card after the last chapter.

**Never rename a KB topic file or a rule that has a video.** The outro shows the topic URL, and the frontmatter key uses the rule id.

# Pensum explainer videos (Manim + ElevenLabs): pilot "abc-formelen"

## Context

Students search YouTube for things like "hva er abc-formelen". Enkel Læring wants detailed, AI-narrated explainer videos (about 5–10 min) for single rules from the Pensumhjelp knowledge base (KB). The videos go on YouTube, and each Pensumhjelp topic page gets a visible "Se video" button next to the rule. The KB already has the material: `server/knowledge_base/` holds 267 topic files with 980 named rules, and rich rules such as abc-formelen carry an explanation, a "Hvorfor" outline, an example and a "Vanlig feil".

The pilot is **one video** of abc-formelen (1T, `server/knowledge_base/1t/likninger-og-ulikheter/andregradslikninger.md`). It is for judging voice, look, length and workflow before making more.

## Decisions (made by the user)

- **One rule per video.** Sections (a guideline, not a fixed order; after the pilot review the user asked for the example early, no derivation for abc, clean numbers, a lively first frame and an agenda with timestamps; see `video/README.md`):
  1. What it is
  2. What it is used for
  3. The rule
  4. Why it works (derivation; optional)
  5. A worked example
  6. A common mistake
  7. A real exam task, solved step by step
- **Engine:** Manim Community Edition (3Blue1Brown's engine).
- **Look:** the light figure palette, taken from the CSS in `server/knowledge_base/r2/trigonometri/figurer/enhetssirkelen.html`:
  - background `#ffffff`
  - text `#0c0a09`
  - muted text `#57534e`
  - axes `#78716c`
  - fill `#fde68a`
  - accent `#ca8a04`
  - font Arial
- **Voice:** ElevenLabs, Norwegian bokmål.
- **Licence:** use the free tier for the pilot only. Before anything is published, upgrade to a plan that includes commercial use, then regenerate the audio.
- **Hosting:** YouTube, 16:9. Upload by hand.
- **Exam task:** show the **real** exam task, credited to Udir. This applies to videos only: the KB keeps its rewritten tasks (`docs/pensum-kb-format.md:113`, "Rewrite, never copy").
- **Link:** a visible video button next to the rule name on the topic page. It is backed by a new KB field.

## Approach

### A. Video tooling: `video/` at the repo root

Use a separate uv project pinned to Python 3.12. Manim needs cairo, pango and LaTeX, which don't belong in the server image (the Docker context is `server/`). LaTeX, ffmpeg, cairo, pango and uv are already installed on this Mac.

```
video/
  pyproject.toml        # python 3.12; manim, manim-voiceover (no extras), httpx
  README.md             # render commands + checklist for writing the next video
  enkel/theme.py        # palette, background, Tex/Text defaults
  enkel/voice.py        # ElevenLabs speech service on /with-timestamps (~40 lines)
  tests/test_voice.py   # character timings -> word boundaries (no network)
  scenes/1t/andregradslikninger/abc_formelen.py
  .gitignore            # media/, voice_cache/
```

**One Manim scene file per video.** Each is a `VoiceoverScene` with the narration inline (`with self.voiceover(text=...) as tracker:`). Bookmarks (`<bookmark mark='A'/>` plus `self.wait_until_bookmark("A")`) time each equation step to the words. Claude writes the scene from the KB rule, and a person reviews it. Only `theme.py` and `voice.py` are shared for now. The scene pieces (title card, equation steps, mistake card, exam header, outro) move into `enkel/` when video 2 needs them.

**Our own speech service (`enkel/voice.py`), not the plugin's ElevenLabs service.** The plugin's service has three problems:
- It pins the legacy `elevenlabs<0.3` SDK.
- It silently falls back to `available_voices[0]` when the voice id is unknown (`manim_voiceover/services/elevenlabs.py:79-99`).
- It needs Whisper and torch for word timing.

So `voice.py` subclasses manim-voiceover's `SpeechService` instead. It:
- calls `POST /v1/text-to-speech/{voice_id}/with-timestamps` with httpx, sending `model_id`, `language_code: "no"` and the text without bookmarks;
- writes `audio_base64` to an mp3 in the cache;
- turns `alignment.character_start_times_seconds` into the plugin's word boundaries (text offset, audio offset in units of 1e-7 s);
- fails if `ELEVEN_API_KEY` or the voice id is missing.

Read the installed plugin's `SpeechService` / `generate_from_text` contract before writing it. The timing mapping is a pure function with a unit test.

**Model.** Step 1 confirms that `GET /v1/models` lists `eleven_v4` with `can_do_text_to_speech`. If it doesn't, use `eleven_flash_v2_5`, which also lists Norwegian.

**Cache.** Audio is stored under `video/voice_cache/` (gitignored), not under `media/`, so cleaning renders never deletes paid audio. Always run from `video/`.

**Key.** `ELEVEN_API_KEY` goes in `video/.env`, which root `.gitignore:11` already covers. The user creates the account and the key.

**Narration.** Norwegian, with the math spoken out ("x er lik minus b, pluss minus kvadratroten av b i andre minus fire a c, delt på to a"). The spoken text is kept separate from the LaTeX on screen. Numbers use a decimal comma.

### B. Pilot content (abc-formelen)

The KB rule gives the outline. Sections 4 and 7 contain new content that must be checked.

1. **What it is:** it solves $ax^2 + bx + c = 0$ straight from the coefficients.
2. **Used for:** draw $y = x^2 - 4x + 1$ in the figure style. The solutions are where the graph crosses the x-axis. Use it when an equation is hard to factor.
3. **The rule:** $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$, with the $\pm$ explained.
4. **Why:** complete the square in full steps with `TransformMatchingTex`. Check each pair of neighbouring steps with sympy (`simplify(lhs - rhs) == 0`).
5. **Example:** $x^2 - 4x + 1 = 0$ gives $2 \pm \sqrt{3}$.
6. **Common mistake:** $(-4)^2 = 16$, not $-16$; and dividing only the root by $2a$.
7. **Real exam task:** "Eksamen 1T vår 2023 (LK20), del 1, oppgave 2 · Utdanningsdirektoratet". The critic read it as $f(x) = x^2 - 2x - 8$, "I hvilke punkter skjærer grafen til funksjonen x-aksen?".
   - Checked text (page 13, MAT1021, 26.05.2023): «Funksjonen $f$ er gitt ved $f(x) = x^2 - 2x - 8$. I hvilke punkter skjærer grafen til funksjonen $x$-aksen?»
   - Solve it ourselves: $a = 1$, $b = -2$, $c = -8$, so $D = 4 + 32 = 36$ and $x = \frac{2 \pm 6}{2}$, which gives $4$ or $-2$.
   - **Answer with the points $(4, 0)$ and $(-2, 0)$.**
   - Note that this one also factors, $(x - 4)(x + 2)$, and abc always works.
   - Never use matematikk.net's solution text.
8. **Outro:** "Øv mer på enkellaering.no/pensum/1t/likninger-og-ulikheter/andregradslikninger".

### C. Video button on Pensumhjelp

- **KB format.** Add an optional topic frontmatter key per rule: `video-<regel-id>: https://www.youtube.com/watch?v=<id>`.
  - The frontmatter is flat `key: value`, and `split_frontmatter` partitions on the first `:` (`file_knowledge_base.py:50`), so URLs parse.
  - The bullet line and the explanation stay untouched (`docs/pensum-kb-format.md`: "Never change the bullet line").
- **Parser** (`server/pensum/infrastructure/file_knowledge_base.py` `parse_topic`, lines 171–194):
  - Collect the `video-*` keys.
  - Raise `KnowledgeBaseError` if the rule id isn't in `parse_rules` output.
  - Raise if the URL doesn't `re.fullmatch` `https://(www\.youtube\.com/watch\?v=|youtu\.be/)[A-Za-z0-9_-]{11}`. The error says to remove `?si=…` / `&t=…`.
  - Raise on any frontmatter key that is not `tittel`, not `rekkefølge` and does not start with `video-`, so a typo fails loudly.
  - `RuleItem` is frozen: pass the videos into `parse_rules(path, md, videos)`, build `RuleItem(..., video_url=videos.pop(rule_id, None))`, and raise if any are left over (unknown rule ids).
- **Model:** `RuleItem.video_url: str | None = None` (`server/pensum/curriculum/model.py:47`).
- **API:** add `"video_url": r.video_url` to `_topic` (`server/server_routes/pensum.py:85`).
- **Types:** `RuleItem = { id; label; video_url: string | null }` (`enkellaering_ui/types/pensum.ts:52`).
- **UI** (`enkellaering_ui/components/pensum/ChapterOverview.tsx`):
  - `BulletList` gets an optional `videos?: (string | null)[]` prop, aligned by index. `bulletItems` and `parse_rules` both split on top-level `"- "` lines, so the indexes match.
  - `TopicSection` passes `topic.rules.map(r => r.video_url)` for Regler only.
  - The button sits in a `flex flex-wrap items-center gap-2` row inside the `Collapsible` root and outside `CollapsibleContent`, together with the «Vis forklaring» trigger. It is the house `Button` (`variant="outline" size="sm"`, `max-lg:h-10`) with `asChild`, wrapping `<a target="_blank" rel="noopener noreferrer">`, with a lucide play icon, the text «Se video» and `<span className="sr-only"> (YouTube, åpnes i ny fane)</span>`.
  - Render the button only when the value is a non-empty string, so an older backend (no field) shows nothing.
  - `TopicSection` renders on three surfaces: the topic page, the public chapter accordion (`PublicChapterView.tsx`) and the dashboard assistant (`PensumAssistant.tsx`). The button shows on all three.
- **Docs:** add the key to the `<tema>.md` frontmatter table in `docs/pensum-kb-format.md`, with a note: never rename a topic file or rule that has a video (the URL is burned into the video).
- **Tests:**
  - Parser: a valid key, an unknown rule id, and a bad URL.
  - The route includes `video_url`.
  - The existing KB content tests still pass.

## Steps

0. Make a branch, `feature/pensum-videos`. Save this design as `docs/superpowers/specs/2026-12-15-pensum-videos-design.md`. Append the critic's "Learnings to record" to the three agent files (held back during planning).
1. **Voice spike** (throwaway; needs the user's free-tier key).
   - Check `GET /v1/models` for `eleven_v4`.
   - Render the same 30 s of Norwegian abc narration with 3–4 voices.
   - The user picks a voice. Note any mispronounced math words.
2. **Scaffold `video/`**: `pyproject`, `theme.py`, `voice.py` plus its unit test, `.gitignore`, `README.md`, and a 5 s theme test scene without voiceover. Dispatch **testing-engineer**.
3. **Write `abc_formelen.py`.** The user renders a low-quality preview (`uv run manim -ql …`) and reviews math, narration and timing. Iterate.
4. **Video button** (section C). Unit tests use a tmp_path KB (the `_replace(TOPIC, …)` table in `test_kb_parser.py`) and `fixture_client`; never edit `golden_kb`. `KB_ROOT` is hard-coded, so the UI check needs a temporary key in the real KB, in this order:
   1. Add a temporary `video-abc-formelen:` placeholder to `andregradslikninger.md`.
   2. Run `scripts/dev-backend.sh`.
   3. **frontend-designer** checks the button on all three surfaces at 390 px and desktop, light and dark.
   4. Revert the placeholder.
   5. **testing-engineer** runs `git diff --quiet server/knowledge_base` (must pass) and the suites.
5. **Publish gate (the user does these):**
   - Upgrade ElevenLabs to a plan with commercial use.
   - Clear `voice_cache/`.
   - Final render at `-qh` 1080p.
   - Upload to YouTube with the title "Hva er abc-formelen? | 1T matematikk". The description holds the Pensumhjelp link, the Udir exam credit, and an AI-voice note if wanted (the user decides then).
6. **Add the link:** put `video-abc-formelen: <url>` in the `andregradslikninger.md` frontmatter and run the KB tests. Deploy the backend first (Cloud Run; the KB ships in the image), then the frontend, after the user confirms. Check the live page; public pages are cached for 1 hour (`enkellaering_ui/lib/pensum.ts:19`).
7. **Update `TODO.md`:**
   - uploading to YouTube through the API
   - moving the scene pieces into `enkel/` at video 2
   - finding real exam tasks for rules whose topic has none (the video shows the real task; the KB keeps a rewritten version)
   - an ElevenLabs pronunciation dictionary, if needed
   - telling the AI assistant about rule videos (today it doesn't see the frontmatter)
   - tracking ElevenLabs costs

The `video/README.md` checklist also says: never rename a KB file or rule that has a video. The outro burns the URL into the video, and the rule id is in the frontmatter key.

## Agent pipeline (CLAUDE.md)

- **critic-engineer** has reviewed v1 (REJECT; all its BLOCKER and MAJOR findings are fixed above). It re-reviewed B.7 and C: APPROVE WITH CHANGES, folded in above.
- **testing-engineer**, after steps 2, 4 and 6:
  - `uv run pytest` in `video/`
  - smoke-render the theme scene only: it never calls ElevenLabs and never renders voiceover scenes
  - `pytest server/pensum/tests`
  - `tsc` and the Next build
- **frontend-designer**, after step 4: the button on the topic page at phone and desktop widths, in light and dark mode. It must be visible without opening «Vis forklaring», and must have `target=_blank` and `rel=noopener noreferrer`.
- Check that each agent recorded its learnings.

## Verification

- `cd video && uv run pytest` passes (the timing mapping).
- `uv run manim -ql scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen` renders an MP4 with the chosen voice. Watch it:
  - Each step appears as it is spoken.
  - No text is clipped.
  - The colours are the figure palette.
- Math:
  - each derivation step passes the sympy check
  - $x^2 - 4x + 1 = 0 \Rightarrow 2 \pm \sqrt{3}$
  - the exam task gives $D = 36$, the points $(4, 0)$ and $(-2, 0)$, and the factor form $(x - 4)(x + 2)$
  - the exam text matches page 13 of the PDF word for word
- Backend: `pytest server/pensum/tests` passes, including the new parser and route tests.
- Frontend: `npx tsc --noEmit` and `npm run build` pass.
- Live page (step 6): `/pensum/1t/likninger-og-ulikheter/andregradslikninger` shows «Se video» next to abc-formelen only, and it opens YouTube in a new tab.

## Not checked / risks

- ElevenLabs free-tier terms and quota. A 7-minute script is about 6–7k characters, so iterations may hit the cap; the cache limits re-spending.
- Whether `eleven_v4` is offered on the TTS endpoint (step 1 checks this).
- How well Norwegian math terms are pronounced (step 1).
- Whether manim-voiceover's `SpeechService` contract still matches the docs (read the installed source first).
- Copyright for showing Udir exam text in a commercial video. The user chose to show it with credit, and it hasn't been checked further.

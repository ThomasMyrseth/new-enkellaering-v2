# Pensumhjelp knowledge base: format guide

The Pensumhjelp knowledge base (KB) lives in `server/knowledge_base/`. The backend reads it at startup and serves it as public pages and as tools for the AI chat. This guide is the contract between the people (or agents) who write the KB and the parser that reads it. The validator test fails the build if a file breaks it.

The golden example is `server/knowledge_base/s2/integrasjon/`. Copy its shape.

## Folders

```
server/knowledge_base/
  <fag>/                      # subject: 7-trinn, 8-trinn, 9-trinn, 10-trinn, 1p, 1p-y, 1t, 2p, 2p-y, s1, r1, s2, r2
    _fag.md                   # subject metadata
    <kapittel>/               # chapter, e.g. integrasjon
      _kapittel.md            # chapter metadata + competence aims
      <tema>.md               # one file per topic, e.g. ubestemt-integral.md
      figurer/<figur>.html    # optional interactive figures
```

- **Folder and file names** are lowercase slugs: `a-z`, `0-9` and `-`. Write æ as `ae`, ø as `o` and å as `a` (e.g. `sannsynlighet`, `okonomi`).
- **The folders are the catalog.** A chapter exists when its folder has a `_kapittel.md`, and a topic exists when its `.md` file does.

## Frontmatter

Every `.md` file starts with flat `key: value` frontmatter between `---` lines. Use no nesting, lists or quotes.

### `_fag.md`

| Key | Example | Notes |
|---|---|---|
| `navn` | `Matematikk S2` | Shown in the UI. |
| `trinn` | `VG3` | One of `7. trinn`, `8. trinn`, `9. trinn`, `10. trinn`, `VG1`, `VG2`, `VG3`. Groups subjects in the picker. |
| `læreplan` | `MAT04-02` | The LK20 curriculum code from udir.no. |
| `eksamenskode` | `REA3062` | Empty when the subject has no central exam. |
| `rekkefølge` | `13` | Sort order in the picker. |
| `publisert` | `ja` / `nei` | Only `ja` subjects are visible. |

The body is one or two sentences describing the subject.

### `_kapittel.md`

| Key | Example |
|---|---|
| `tittel` | `Integrasjon` |
| `rekkefølge` | `3` |

The body is a short intro, then a `## Kompetansemål` section with a bullet list of the **exact** competence aims this chapter covers, quoted verbatim in **bokmål**.

**Where the aims come from.** See `docs/research/2026-12-03-lk20-curriculum-exam-map.md` for the codes and sources.
- **The current curriculum wins for teaching.** Grunnskole math is **MAT01-06** from 2026-08-01, replacing MAT01-05. 1T is **MAT09-02**, replacing MAT09-01.
- **Old curricula still matter for exam citations.** Exams up to vår 2026 were written for MAT01-05 / MAT09-01.
- **Get the aim text** from the Grep API: `https://data.udir.no/kl06/v201906/kompetansemaalsett-lk20/<KV-code>` (e.g. KV1026–KV1029 for 7.–10. trinn under MAT01-06).
- Alternatively, use the udir.no page **with `?lang=nob`**. Without it, udir.no serves nynorsk.

### `<tema>.md`

| Key | Example | Notes |
|---|---|---|
| `tittel` | `Bestemt integral og areal` | |
| `rekkefølge` | `2` | |
| `video-<regel-id>` | `video-abc-formelen: https://www.youtube.com/watch?v=AbCdEfGhIjK` | Optional, one per rule. Shows a «Se video» button next to the rule. `<regel-id>` is the rule's slug (the bold name, lowercased, æøå as ae/o/a, other characters as `-`). The URL must be `https://www.youtube.com/watch?v=<id>` or `https://youtu.be/<id>`, without `?si=…` or `&t=…`. |

Any other key is an error, so a typo can't hide a video.

**Never rename a topic file or a rule that has a video.** The video's outro shows the topic's URL, and the key uses the rule id. A renamed rule fails the build; a renamed file silently breaks the link in the video.

## Topic file sections

After the frontmatter come a one-to-three-sentence intro and then these `##` sections, in this order. Every section is required; leave `## Eksamensoppgaver` empty when no real exam task fits.

1. `## Regler`: a bullet list. Each bullet is `**Name**` (with conditions in parentheses), then a display formula `$$…$$`.
2. `## Nøkkelpunkter`: a bullet list of what a teacher should go through: common mistakes, how to check answers, what exams ask for.

Every bullet in these two sections has an explanation under it, shown on the site behind «Vis forklaring»:
- Leave a blank line after the bullet, then indent every explanation line exactly two spaces. Separate paragraphs with a blank line.
- Explain what the rule or point says in words, why it holds (at the level of the subject), and when to use it. Then give `Eksempel:` with a short worked example, and `Vanlig feil:` where there is a typical mistake.
- At least 30 words (display math and code blocks not counted); usually 60–180.
- Start the section with its first bullet: the site drops text above it.
- Put display math `$$…$$` on its own indented line, with a blank line before and after.
- Never change the bullet line itself: a rule's name is the id of the checklist item saved on lessons.

```markdown
- **Tangenslikning**: $$\tan u = a \;\Rightarrow\; u = u_0 + n \cdot \pi$$

  Tangens har periode $\pi$, så vi trenger bare én grunnløsning, $u_0 = \tan^{-1} a$, og legger til $n \cdot \pi$.

  Eksempel: $\tan x = \sqrt{3}$ gir

  $$x = \frac{\pi}{3} + n \cdot \pi$$

  Vanlig feil: å legge til $n \cdot 2\pi$. Da mister du halvparten av løsningene.
```
3. `## Eksamensoppgaver`: tasks built on real LK20 exam tasks (below).
4. `## Øvingsoppgaver`: original practice tasks (below).

## Tasks

A task starts with `### <id>: <tittel>`.
- The `<id>` is a slug that is unique within the chapter: `eksamen-1`, `eksamen-2` … and `oving-1`, `oving-2` … numbered across the whole chapter.
- Right under the heading comes a bullet list of metadata.
- Then one or more parts, `#### a)`, `#### b)` … Even a single-part task has `#### a)`; the UI hides the label when there is only one part.
- Each part has the task text, then `##### Hint`, then `##### Løsning`. Both are required.

### Exam-task metadata

| Key | Example | Required |
|---|---|---|
| `eksamen` | `S2 vår 2025` | yes |
| `dato` | `2025-05-14` | yes |
| `del` | `1` or `2` | yes |
| `oppgave` | `1`, `1c` | yes |
| `poeng` | `4` | when the exam states points for that task |
| `pdf` | `https://matematikk.net/res/eksamen/S2/LK20/S2_V25_LK20.pdf` | yes, https |
| `side` | `3` | yes: the PDF page of the original task (the bokmål version when both are in the PDF) |
| `løsningsforslag` | `https://matematikk.net/side/Eksamensoppgaver` | yes, https |

Rules for exam tasks:
- **Only LK20 exams** (spring 2023 onwards for most VG subjects; check what matematikk.net lists under LK20).
- **Rewrite, never copy.** Change the numbers and functions, and keep the type of problem and the difficulty. The original text must not appear.
- **Check the citation.** Open the PDF and make sure that `del`, `oppgave` and `side` point at the original task.

### Practice-task metadata

| Key | Values |
|---|---|
| `nivå` | `lett`, `middels`, `vanskelig` |

Every chapter has **at least 3 practice tasks**, and at least one each of `lett`, `middels` and `vanskelig` across its topics.

### Checking solutions

Check every final answer with sympy before you commit it, for example:

```python
import sympy as sp
x = sp.symbols("x")
assert sp.integrate(2*x - x**2, (x, 0, 2)) == sp.Rational(4, 3)
```

## Math

- **All math is LaTeX:** inline `$…$` and display `$$…$$`. The UI renders it with KaTeX.
- **Fractions use `\frac{a}{b}`.** Never write `a/b`, `⁄` or `÷` inside math. The validator rejects slash division in math.
- **Decimal commas** are written `0{,}8` so KaTeX doesn't add a space.
- Use `\,dx` before the differential, `\ln`, `\left( … \right)` for tall brackets, and `\Big[F(x)\Big]_a^b` for evaluated antiderivatives.

## Links

Link to other KB items with `kb:` links. The UI turns them into cards, and the chat may use them in answers:

| Target | Link |
|---|---|
| Topic | `[Bestemt integral og areal](kb:s2/integrasjon/bestemt-integral-og-areal)` |
| Task | `[Finn f ut fra f′ og et areal](kb:s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-2)` |
| Figure | `[Areal under grafen](kb:s2/integrasjon/figur/areal-under-graf)` |

## Figures (`figurer/<figur>.html`)

- **One self-contained HTML file:** inline `<style>` and `<script>`, no external scripts, stylesheets, fonts, images or `fetch` calls. The page is served with a CSP that blocks them anyway.
- **A `<title>`** that names the figure (it becomes the card title), and `lang="nb"`.
- **Phone-friendly:** a fluid width, controls at least 32 px tall, and an `aria-label` on the SVG.
- **The same look as the site:** Arial, stone greys, yellow fill `#fde68a` and accent `#ca8a04`.
- **No KaTeX inside figures.** Draw fractions with stacked HTML, as `areal-under-graf.html` does.

## Checklist before a subject is `publisert: ja`

- [ ] `_fag.md` has a correct `læreplan` (and `eksamenskode` when there is a central exam).
- [ ] Every chapter has verbatim competence aims, and every competence aim of the subject is covered by some chapter.
- [ ] Every topic has all four sections, and every task part has a Hint and a Løsning.
- [ ] Every exam task cites a real LK20 task that you checked against the PDF.
- [ ] Every chapter has at least 3 practice tasks (lett, middels and vanskelig).
- [ ] Every answer has been checked with sympy.
- [ ] `server/venv/bin/python -m pytest server/pensum/tests -k knowledge_base` passes.

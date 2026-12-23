"""Reads the knowledge base from `server/knowledge_base/<fag>/<kapittel>/<tema>.md` (see docs/pensum-kb-format.md)."""

from __future__ import annotations

import dataclasses
import logging
import re
from pathlib import Path

from pensum.curriculum.model import (
    ANSWER_FORMS,
    LEVELS,
    SLUG_RE,
    STAGES,
    Answer,
    Chapter,
    ExamSource,
    Figure,
    McOption,
    McQuestion,
    RuleItem,
    Subject,
    Task,
    TaskPart,
    Topic,
    slugify,
)

TOPIC_SECTIONS = ("Regler", "Nøkkelpunkter", "Eksamensoppgaver", "Øvingsoppgaver")
MC_SECTION = "Flervalg"  # optional, after Øvingsoppgaver
EXAM_KEYS = ("eksamen", "dato", "del", "oppgave", "pdf", "side", "løsningsforslag")
RESERVED_SLUGS = ("figur", "figurer", "oppgave", "delt", "kb", "eksamen")
PART_SECTIONS = ("Hint", "Løsning")
ANSWER_SECTION = "Svar"  # optional, after Løsning
MC_OPTIONS = 4
_MC_OPTION = re.compile(r"^- \[([ x])\](.*)$")
_SVAR_HELP = (
    "'[etikett] ' (optional) then 'tall: <tall>[ ± <toleranse>]', 'uttrykk: <uttrykk>' (optionally then "
    "'form: faktorisert') or 'løsninger: <a>; <b>'; or 'tekst' alone"
)
_SVAR_LABEL = re.compile(r"^\[([^\[\]]*)\]\s*(.*)\Z")  # `[x] tall: -2`: names the answer box, keeps order
_TITLE = re.compile(r"<title>(.*?)</title>", re.IGNORECASE | re.DOTALL)
_RULE_LABEL = re.compile(r"^- \*\*(.+?)\*\*")
TOPIC_KEYS = ("tittel", "rekkefølge")
VIDEO_PREFIX = "video-"  # `video-<regel-id>: <YouTube URL>` in a topic's frontmatter
# optional start second: `&t=42s` after watch?v=<id>, `?t=42` after youtu.be/<id>
_YOUTUBE = re.compile(r"https://(?:www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}(?:&t=\d{1,5}s?)?|youtu\.be/[A-Za-z0-9_-]{11}(?:\?t=\d{1,5}s?)?)")


class KnowledgeBaseError(ValueError):
    def __init__(self, path: Path, message: str):
        super().__init__(f"{path}: {message}")
        self.path = path


# --- small markdown helpers ------------------------------------------------------------


def split_frontmatter(path: Path, text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise KnowledgeBaseError(path, "missing frontmatter (file must start with ---)")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise KnowledgeBaseError(path, "frontmatter is not closed with ---")
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise KnowledgeBaseError(path, f"bad frontmatter line: {line!r}")
        meta[key.strip()] = value.strip()
    return meta, text[end + 5 :]


def _heading_level(line: str) -> int:
    m = re.match(r"^(#{1,6}) ", line)
    return len(m[1]) if m else 0


def split_by_heading(text: str, level: int) -> tuple[str, list[tuple[str, str]]]:
    """Split on headings of exactly `level`. Returns (text before the first one, [(heading, body), ...])."""
    head: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    for line in text.splitlines():
        if _heading_level(line) == level:
            sections.append((line[level + 1 :].strip(), []))
        elif sections:
            sections[-1][1].append(line)
        else:
            head.append(line)
    return "\n".join(head).strip(), [(h, "\n".join(b).strip()) for h, b in sections]


def _required(path: Path, meta: dict[str, str], key: str) -> str:
    value = meta.get(key, "").strip()
    if not value:
        raise KnowledgeBaseError(path, f"missing '{key}'")
    return value


def _int(path: Path, value: str, key: str) -> int:
    try:
        return int(value)
    except ValueError as e:
        raise KnowledgeBaseError(path, f"'{key}' must be a whole number, got {value!r}") from e


def _slug(path: Path, value: str, what: str) -> str:
    if not SLUG_RE.match(value) or value in RESERVED_SLUGS:
        raise KnowledgeBaseError(path, f"{what} {value!r} is not a valid slug (a-z, 0-9, -; not {RESERVED_SLUGS})")
    return value


# --- parsing -------------------------------------------------------------------------


def parse_answers(path: Path, where: str, text: str) -> tuple[Answer, ...]:
    """The lines of a `##### Svar` block. Values stay raw strings; checking them is the practice checker's job."""
    answers: list[Answer] = []
    for line in (l.strip() for l in text.splitlines()):
        if not line:
            continue
        if line == "tekst":
            answers.append(Answer("tekst", ""))
            continue
        label, rest = None, line
        if m := _SVAR_LABEL.match(line):
            label, rest = m[1].strip(), m[2]
            if not label or len(label) > 40:
                raise KnowledgeBaseError(path, f"{where}: empty or too long label in Svar line {line!r}")
        kind, sep, value = (x.strip() for x in rest.partition(":"))
        if label is not None and (rest == "tekst" or kind == "form"):
            raise KnowledgeBaseError(path, f"{where}: a [label] goes only before a tall:, uttrykk: or løsninger: line")
        if kind == "form" and sep:
            if not answers or answers[-1].kind != "uttrykk" or answers[-1].form:
                raise KnowledgeBaseError(path, f"{where}: 'form:' must come right after an 'uttrykk:' line")
            if value not in ANSWER_FORMS:
                raise KnowledgeBaseError(path, f"{where}: 'form' must be one of {ANSWER_FORMS}, got {value!r}")
            answers[-1] = dataclasses.replace(answers[-1], form=value)
            continue
        if not sep or kind not in ("tall", "uttrykk", "løsninger") or not value:
            raise KnowledgeBaseError(path, f"{where}: bad Svar line {line!r}; write {_SVAR_HELP}")
        tolerance = None
        if kind == "tall":
            value, pm, tolerance = (x.strip() for x in value.partition("±"))
            if not value or (pm and not tolerance):
                raise KnowledgeBaseError(path, f"{where}: bad Svar line {line!r}; write {_SVAR_HELP}")
            tolerance = tolerance or None
        if kind == "løsninger" and not all(x.strip() for x in value.split(";")):
            raise KnowledgeBaseError(path, f"{where}: empty solution in {line!r}; separate solutions with ';'")
        answers.append(Answer(kind, value, tolerance, label=label))
    if not answers:
        raise KnowledgeBaseError(path, f"{where}: '##### Svar' is empty; write {_SVAR_HELP}")
    if len(answers) > 1 and any(a.kind == "tekst" for a in answers):
        raise KnowledgeBaseError(path, f"{where}: 'tekst' must be the only line in '##### Svar'")
    return tuple(answers)


def parse_rule_ids(path: Path, where: str, value: str, rules: tuple[RuleItem, ...]) -> tuple[str, ...]:
    """`- regel: <id>[, <id>]`: every id must be one of the topic's rules."""
    ids = tuple(x.strip() for x in value.split(","))
    known = [r.id for r in rules]
    unknown = [i for i in ids if i not in known]
    if unknown:
        raise KnowledgeBaseError(path, f"{where}: unknown regel id(s) {unknown}; rule ids: {known}")
    return ids


def parse_task(path: Path, heading: str, body: str, kind: str, rules: tuple[RuleItem, ...] = ()) -> Task:
    task_id, sep, title = heading.partition(":")
    if not sep or not title.strip():
        raise KnowledgeBaseError(path, f"task heading must be '### <id>: <tittel>', got {heading!r}")
    task_id = _slug(path, task_id.strip(), "task id")
    meta_text, part_sections = split_by_heading(body, 4)
    meta: dict[str, str] = {}
    for line in meta_text.splitlines():
        m = re.match(r"^\s*-\s*([^:]+):\s*(.*)$", line)
        if m:
            meta[m[1].strip()] = m[2].strip()
        elif line.strip():
            raise KnowledgeBaseError(path, f"{task_id}: only '- key: value' lines are allowed before the first '#### a)'")
    if not part_sections:
        raise KnowledgeBaseError(path, f"{task_id}: needs at least one '#### a)' part")

    parts = []
    for label, part_body in part_sections:
        prompt, subs = split_by_heading(part_body, 5)
        found = dict(subs)
        if [h for h, _ in subs] not in (list(PART_SECTIONS), [*PART_SECTIONS, ANSWER_SECTION]):
            raise KnowledgeBaseError(
                path, f"{task_id} {label}: needs '##### Hint' then '##### Løsning' (then optionally '##### Svar')"
            )
        if not prompt or not found["Hint"] or not found["Løsning"]:
            raise KnowledgeBaseError(path, f"{task_id} {label}: task text, hint and solution must not be empty")
        answers = parse_answers(path, f"{task_id} {label}", found[ANSWER_SECTION]) if ANSWER_SECTION in found else ()
        parts.append(
            TaskPart(label=label, prompt_md=prompt, hint_md=found["Hint"], solution_md=found["Løsning"], answers=answers)
        )

    source = None
    level = None
    if kind == "eksamen":
        for key in EXAM_KEYS:
            _required(path, meta, key)
        for key in ("pdf", "løsningsforslag"):
            if not meta[key].startswith("https://"):
                raise KnowledgeBaseError(path, f"{task_id}: '{key}' must be an https URL")
        source = ExamSource(
            exam=meta["eksamen"],
            date=meta["dato"],
            part=meta["del"],
            task=meta["oppgave"],
            points=meta.get("poeng") or None,
            pdf_url=meta["pdf"],
            pdf_page=_int(path, meta["side"], "side"),
            solution_url=meta["løsningsforslag"],
        )
    else:
        level = _required(path, meta, "nivå")
        if level not in LEVELS:
            raise KnowledgeBaseError(path, f"{task_id}: 'nivå' must be one of {LEVELS}")
    rule_ids = parse_rule_ids(path, task_id, meta["regel"], rules) if "regel" in meta else ()
    return Task(
        id=task_id, title=title.strip(), kind=kind, level=level, source=source, parts=tuple(parts), rule_ids=rule_ids
    )


def parse_mc_question(path: Path, heading: str, body: str, rules: tuple[RuleItem, ...]) -> McQuestion:
    """`### <id>`, then `- regel: <id>`, the question text, and 4 options `- [ ] …` / `- [x] …`, each with an
    explanation indented two spaces under it."""
    qid = _slug(path, heading.strip(), "flervalg id")
    lines = body.splitlines()
    m = re.match(r"^- regel:(.*)$", lines[0]) if lines else None
    if not m:
        raise KnowledgeBaseError(path, f"{qid}: the first line must be '- regel: <id>'")
    rule_ids = parse_rule_ids(path, qid, m[1], rules)
    stem: list[str] = []
    options: list[tuple[bool, str, list[str]]] = []
    for line in lines[1:]:
        o = _MC_OPTION.match(line)
        if o:
            options.append((o[1] == "x", o[2].strip(), []))
        elif options:
            if line.strip() and not line.startswith("  "):
                raise KnowledgeBaseError(path, f"{qid}: text under an option must be its explanation, indented two spaces: {line[:60]!r}")
            options[-1][2].append(line[2:])
        else:
            stem.append(line)
    stem_md = "\n".join(stem).strip()
    if not stem_md:
        raise KnowledgeBaseError(path, f"{qid}: needs a question text between '- regel:' and the options")
    if len(options) != MC_OPTIONS:
        raise KnowledgeBaseError(path, f"{qid}: needs exactly {MC_OPTIONS} options ('- [ ] …' or '- [x] …'), got {len(options)}")
    correct = sum(c for c, _, _ in options)
    if correct != 1:
        raise KnowledgeBaseError(path, f"{qid}: exactly one option must be marked '- [x]', got {correct}")
    built = tuple(McOption(text_md=t, correct=c, explanation_md="\n".join(e).strip()) for c, t, e in options)
    if not all(o.text_md and o.explanation_md for o in built):
        raise KnowledgeBaseError(path, f"{qid}: every option needs text and an explanation indented two spaces under it")
    return McQuestion(id=qid, rule_ids=rule_ids, stem_md=stem_md, options=built)


def strip_private(body: str) -> str:
    """The topic body without `##### Svar` blocks and the `## Flervalg` section, so answers and multiple-choice
    keys never reach read_doc or the search index."""
    out: list[str] = []
    skip_to = 0  # while > 0, drop lines until a heading of this level or higher
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        # A `# comment` inside a code block is not a heading; ending the skip there would leak the answers after it.
        level = 0 if in_fence else _heading_level(line)
        if skip_to and level and level <= skip_to:
            skip_to = 0
        title = line[level + 1 :].strip() if level else ""
        if (level, title) in ((5, ANSWER_SECTION), (2, MC_SECTION)):
            skip_to = level
        if not skip_to:
            out.append(line)
    return "\n".join(out).strip()


def parse_rules(path: Path, rules_md: str, videos: dict[str, str] | None = None) -> tuple[RuleItem, ...]:
    """Each top-level `- **Name**: …` bullet is one rule; the bold name is what teachers tick for a lesson.

    `videos` maps rule id -> YouTube URL (from the topic's `video-<regel-id>` frontmatter keys).
    """
    videos = dict(videos or {})
    rules = []
    for line in rules_md.splitlines():
        if not line.startswith("- "):
            continue  # continuation lines of a multi-line bullet
        m = _RULE_LABEL.match(line)
        if not m or not m[1].strip():
            raise KnowledgeBaseError(path, f"rule must start with '- **Navn**', got {line[:60]!r}")
        label = m[1].strip()
        rule_id = slugify(label)
        if not rule_id:
            raise KnowledgeBaseError(path, f"rule name {label!r} gives an empty id")
        if any(r.id == rule_id for r in rules):
            raise KnowledgeBaseError(path, f"two rules share the id {rule_id!r}; give them different names")
        rules.append(RuleItem(id=rule_id, label_md=label, video_url=videos.pop(rule_id, None)))
    if not rules:
        raise KnowledgeBaseError(path, "'## Regler' needs at least one '- **Navn**: …' bullet")
    if videos:
        raise KnowledgeBaseError(path, f"video for unknown rule id(s) {sorted(videos)}; rule ids: {[r.id for r in rules]}")
    return tuple(rules)


def parse_videos(path: Path, meta: dict[str, str]) -> dict[str, str]:
    """Collect `video-<regel-id>: <url>` keys. Any other unknown key is an error, so a typo can't hide a video."""
    videos = {}
    for key, value in meta.items():
        if key in TOPIC_KEYS:
            continue
        if not key.startswith(VIDEO_PREFIX):
            raise KnowledgeBaseError(path, f"unknown frontmatter key {key!r}; allowed: {list(TOPIC_KEYS)} and 'video-<regel-id>'")
        if not _YOUTUBE.fullmatch(value):
            raise KnowledgeBaseError(
                path,
                f"{key}: must be https://www.youtube.com/watch?v=<id> or https://youtu.be/<id> "
                f"(optionally &t=<n>s or ?t=<n>; remove ?si=…), got {value!r}",
            )
        videos[key.removeprefix(VIDEO_PREFIX)] = value
    return videos


def parse_topic(path: Path) -> Topic:
    meta, body = split_frontmatter(path, path.read_text(encoding="utf-8"))
    intro, sections = split_by_heading(body, 2)
    names = [h for h, _ in sections]
    if names not in (list(TOPIC_SECTIONS), [*TOPIC_SECTIONS, MC_SECTION]):
        raise KnowledgeBaseError(
            path, f"sections must be exactly {list(TOPIC_SECTIONS)} in that order (then optionally '{MC_SECTION}'), got {names}"
        )
    by_name = dict(sections)
    rules = parse_rules(path, by_name["Regler"], parse_videos(path, meta))
    tasks: list[Task] = []
    for section, kind in (("Eksamensoppgaver", "eksamen"), ("Øvingsoppgaver", "oving")):
        stray, task_sections = split_by_heading(by_name[section], 3)
        if stray:
            raise KnowledgeBaseError(path, f"'## {section}' may only contain '### <id>: <tittel>' tasks")
        tasks += [parse_task(path, h, b, kind, rules) for h, b in task_sections]
    mc: list[McQuestion] = []
    if MC_SECTION in by_name:
        stray, mc_sections = split_by_heading(by_name[MC_SECTION], 3)
        if stray or not mc_sections:
            raise KnowledgeBaseError(path, f"'## {MC_SECTION}' may only contain '### <id>' questions, at least one")
        mc = [parse_mc_question(path, h, b, rules) for h, b in mc_sections]
        ids = [q.id for q in mc]
        if len(set(ids)) != len(ids):
            raise KnowledgeBaseError(path, f"flervalg ids must be unique within the topic: {sorted({i for i in ids if ids.count(i) > 1})}")
    return Topic(
        id=_slug(path, path.stem, "topic"),
        title=_required(path, meta, "tittel"),
        order=_int(path, _required(path, meta, "rekkefølge"), "rekkefølge"),
        intro_md=intro,
        rules_md=by_name["Regler"],
        key_points_md=by_name["Nøkkelpunkter"],
        tasks=tuple(tasks),
        body_md=strip_private(body),
        rules=rules,
        mc_questions=tuple(mc),
    )


def parse_chapter(directory: Path) -> Chapter:
    path = directory / "_kapittel.md"
    meta, body = split_frontmatter(path, path.read_text(encoding="utf-8"))
    intro, sections = split_by_heading(body, 2)
    aims_md = dict(sections).get("Kompetansemål", "")
    aims = tuple(l.strip()[2:].strip() for l in aims_md.splitlines() if l.strip().startswith("- "))
    if not aims:
        raise KnowledgeBaseError(path, "needs a '## Kompetansemål' bullet list")
    topics = sorted(
        (parse_topic(p) for p in directory.glob("*.md") if not p.name.startswith("_")),
        key=lambda t: (t.order, t.id),
    )
    if not topics:
        raise KnowledgeBaseError(path, "chapter has no topic files")
    task_ids = [k.id for t in topics for k in t.tasks]
    dupes = {i for i in task_ids if task_ids.count(i) > 1}
    if dupes:
        raise KnowledgeBaseError(path, f"task ids must be unique within the chapter: {sorted(dupes)}")
    figures = []
    for fig in sorted((directory / "figurer").glob("*.html")):
        m = _TITLE.search(fig.read_text(encoding="utf-8"))
        if not m or not m[1].strip():
            raise KnowledgeBaseError(fig, "figure needs a <title>")
        figures.append(Figure(id=_slug(fig, fig.stem, "figure"), title=m[1].strip()))
    return Chapter(
        id=_slug(path, directory.name, "chapter"),
        title=_required(path, meta, "tittel"),
        order=_int(path, _required(path, meta, "rekkefølge"), "rekkefølge"),
        intro_md=intro,
        aims=aims,
        topics=tuple(topics),
        figures=tuple(figures),
    )


def parse_subject(directory: Path) -> Subject:
    path = directory / "_fag.md"
    meta, body = split_frontmatter(path, path.read_text(encoding="utf-8"))
    stage = _required(path, meta, "trinn")
    if stage not in STAGES:
        raise KnowledgeBaseError(path, f"'trinn' must be one of {STAGES}")
    published = _required(path, meta, "publisert")
    if published not in ("ja", "nei"):
        raise KnowledgeBaseError(path, "'publisert' must be 'ja' or 'nei'")
    chapters = sorted(
        (parse_chapter(d) for d in directory.iterdir() if d.is_dir() and (d / "_kapittel.md").exists()),
        key=lambda c: (c.order, c.id),
    )
    return Subject(
        id=_slug(path, directory.name, "subject"),
        name=_required(path, meta, "navn"),
        stage=stage,
        curriculum_code=_required(path, meta, "læreplan"),
        exam_code=meta.get("eksamenskode", "").strip(),
        order=_int(path, _required(path, meta, "rekkefølge"), "rekkefølge"),
        published=published == "ja",
        description_md=body.strip(),
        chapters=tuple(chapters),
    )


def _is_draft(directory: Path) -> bool:
    try:
        meta, _ = split_frontmatter(directory / "_fag.md", (directory / "_fag.md").read_text(encoding="utf-8"))
    except (KnowledgeBaseError, OSError):
        return False
    return meta.get("publisert", "").strip() == "nei"


class FileKnowledgeBase:
    """Implements `pensum.curriculum.ports.KnowledgeBase`. Parses everything once, on first use."""

    def __init__(self, root: Path):
        self._root = root
        self._subjects: tuple[Subject, ...] | None = None

    def subjects(self) -> tuple[Subject, ...]:
        if self._subjects is None:
            dirs = sorted(d for d in self._root.iterdir() if d.is_dir() and (d / "_fag.md").exists())
            parsed = []
            for d in dirs:
                try:
                    parsed.append(parse_subject(d))
                except KnowledgeBaseError:
                    # A broken draft (publisert: nei) must not take down the published subjects; a broken
                    # published subject is a real error. The content test suite fails on both.
                    if _is_draft(d):
                        logging.warning("Skipping draft subject %s: it does not parse", d.name, exc_info=True)
                        continue
                    raise
            self._subjects = tuple(parsed)
        return self._subjects

    def figure_html(self, subject_id: str, chapter_id: str, figure_id: str) -> str | None:
        # ids are checked as slugs by KbRef / the routes, but never trust them as path parts here either
        if not all(SLUG_RE.match(x) for x in (subject_id, chapter_id, figure_id)):
            return None
        path = self._root / subject_id / chapter_id / "figurer" / f"{figure_id}.html"
        return path.read_text(encoding="utf-8") if path.is_file() else None

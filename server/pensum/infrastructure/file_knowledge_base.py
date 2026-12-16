"""Reads the knowledge base from `server/knowledge_base/<fag>/<kapittel>/<tema>.md` (see docs/pensum-kb-format.md)."""

from __future__ import annotations

import logging
import re
from pathlib import Path

from pensum.curriculum.model import (
    LEVELS,
    SLUG_RE,
    STAGES,
    Chapter,
    ExamSource,
    Figure,
    RuleItem,
    Subject,
    Task,
    TaskPart,
    Topic,
    slugify,
)

TOPIC_SECTIONS = ("Regler", "Nøkkelpunkter", "Eksamensoppgaver", "Øvingsoppgaver")
EXAM_KEYS = ("eksamen", "dato", "del", "oppgave", "pdf", "side", "løsningsforslag")
RESERVED_SLUGS = ("figur", "figurer", "oppgave", "delt", "kb")
_TITLE = re.compile(r"<title>(.*?)</title>", re.IGNORECASE | re.DOTALL)
_RULE_LABEL = re.compile(r"^- \*\*(.+?)\*\*")
TOPIC_KEYS = ("tittel", "rekkefølge")
VIDEO_PREFIX = "video-"  # `video-<regel-id>: <YouTube URL>` in a topic's frontmatter
_YOUTUBE = re.compile(r"https://(www\.youtube\.com/watch\?v=|youtu\.be/)[A-Za-z0-9_-]{11}")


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


def parse_task(path: Path, heading: str, body: str, kind: str) -> Task:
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
        if set(found) != {"Hint", "Løsning"} or [h for h, _ in subs] != ["Hint", "Løsning"]:
            raise KnowledgeBaseError(path, f"{task_id} {label}: needs '##### Hint' then '##### Løsning'")
        if not prompt or not found["Hint"] or not found["Løsning"]:
            raise KnowledgeBaseError(path, f"{task_id} {label}: task text, hint and solution must not be empty")
        parts.append(TaskPart(label=label, prompt_md=prompt, hint_md=found["Hint"], solution_md=found["Løsning"]))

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
    return Task(id=task_id, title=title.strip(), kind=kind, level=level, source=source, parts=tuple(parts))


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
                f"(remove ?si=… and &t=…), got {value!r}",
            )
        videos[key.removeprefix(VIDEO_PREFIX)] = value
    return videos


def parse_topic(path: Path) -> Topic:
    meta, body = split_frontmatter(path, path.read_text(encoding="utf-8"))
    intro, sections = split_by_heading(body, 2)
    names = [h for h, _ in sections]
    if names != list(TOPIC_SECTIONS):
        raise KnowledgeBaseError(path, f"sections must be exactly {list(TOPIC_SECTIONS)} in that order, got {names}")
    by_name = dict(sections)
    tasks: list[Task] = []
    for section, kind in (("Eksamensoppgaver", "eksamen"), ("Øvingsoppgaver", "oving")):
        stray, task_sections = split_by_heading(by_name[section], 3)
        if stray:
            raise KnowledgeBaseError(path, f"'## {section}' may only contain '### <id>: <tittel>' tasks")
        tasks += [parse_task(path, h, b, kind) for h, b in task_sections]
    return Topic(
        id=_slug(path, path.stem, "topic"),
        title=_required(path, meta, "tittel"),
        order=_int(path, _required(path, meta, "rekkefølge"), "rekkefølge"),
        intro_md=intro,
        rules_md=by_name["Regler"],
        key_points_md=by_name["Nøkkelpunkter"],
        tasks=tuple(tasks),
        body_md=body.strip(),
        rules=parse_rules(path, by_name["Regler"], parse_videos(path, meta)),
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

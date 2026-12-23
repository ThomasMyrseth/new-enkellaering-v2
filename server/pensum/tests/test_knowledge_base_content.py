"""Content validator for the real server/knowledge_base (rules from docs/pensum-kb-format.md).

Run before publishing content: `server/venv/bin/python -m pytest server/pensum/tests -k knowledge_base`.
Every failure names the file and the offending text.
"""

from __future__ import annotations

import dataclasses
import re
from pathlib import Path

import pytest

from pensum.container import KB_ROOT
from pensum.curriculum.model import LEVELS, slugify
from pensum.curriculum.queries import CurriculumQueries
from pensum.infrastructure.file_knowledge_base import (
    FileKnowledgeBase,
    parse_subject,
    parse_topic,
    split_by_heading,
    split_frontmatter,
)

SUBJECT_DIRS = sorted(d for d in KB_ROOT.iterdir() if d.is_dir() and (d / "_fag.md").exists())
MARKDOWN = sorted(KB_ROOT.rglob("*.md"))
FIGURES = sorted(KB_ROOT.rglob("figurer/*.html"))
TOPICS = [p for p in MARKDOWN if not p.name.startswith("_")]


def _rel(path: Path) -> str:
    return str(path.relative_to(KB_ROOT.parent))


def _line(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


@pytest.fixture(scope="module")
def subjects():
    return FileKnowledgeBase(KB_ROOT).subjects()


def test_knowledge_base_is_not_empty():
    assert SUBJECT_DIRS, f"no subject folders with _fag.md in {KB_ROOT}"


@pytest.mark.parametrize("directory", SUBJECT_DIRS, ids=lambda d: d.name)
def test_subject_parses(directory):
    parse_subject(directory)  # raises KnowledgeBaseError("<file>: <what is wrong>")


def test_no_folder_is_silently_ignored():
    # The parser skips folders without _fag.md / _kapittel.md, so a typo hides content without an error.
    problems = []
    for d in sorted(p for p in KB_ROOT.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
        if not (d / "_fag.md").exists():
            problems.append(f"{_rel(d)}/: subject folder without _fag.md")
            continue
        for c in sorted(p for p in d.iterdir() if p.is_dir()):
            if not (c / "_kapittel.md").exists():
                problems.append(f"{_rel(c)}/: chapter folder without _kapittel.md")
                continue
            problems += [f"{_rel(x)}/: only figurer/ is allowed in a chapter" for x in c.iterdir() if x.is_dir() and x.name != "figurer"]
    assert not problems, "\n".join(problems)


def test_every_chapter_has_practice_tasks_at_every_level(subjects):
    problems = []
    for s in subjects:
        for c in s.chapters:
            where = f"{s.id}/{c.id} ({_rel(KB_ROOT / s.id / c.id / '_kapittel.md')})"
            practice = [k for t in c.topics for k in t.tasks if k.kind == "oving"]
            if len(practice) < 3:
                problems.append(f"{where}: {len(practice)} practice tasks, needs at least 3")
            missing = [lvl for lvl in LEVELS if lvl not in {k.level for k in practice}]
            if missing:
                problems.append(f"{where}: no practice task with nivå {missing}")
    assert not problems, "\n".join(problems)


def test_every_exam_task_has_full_source(subjects):
    problems = []
    for s in subjects:
        for c in s.chapters:
            for t in c.topics:
                for k in t.tasks:
                    if k.kind != "eksamen":
                        continue
                    where = f"{_rel(KB_ROOT / s.id / c.id / f'{t.id}.md')} {k.id}"
                    src = k.source
                    if src is None:
                        problems.append(f"{where}: exam task without source")
                        continue
                    for field in ("exam", "date", "part", "task", "pdf_url", "solution_url"):
                        if not getattr(src, field).strip():
                            problems.append(f"{where}: empty {field}")
                    for field in ("pdf_url", "solution_url"):
                        if not re.match(r"^https://[^\s/]+\.[^\s/]+/\S*$", getattr(src, field)):
                            problems.append(f"{where}: {field} is not an https URL: {getattr(src, field)!r}")
                    if not re.match(r"^\d{4}-\d{2}-\d{2}$", src.date):
                        problems.append(f"{where}: dato must be YYYY-MM-DD, got {src.date!r}")
                    if src.part not in ("1", "2"):
                        problems.append(f"{where}: del must be 1 or 2, got {src.part!r}")
                    if src.pdf_page < 1:
                        problems.append(f"{where}: side must be ≥ 1, got {src.pdf_page}")
    assert not problems, "\n".join(problems)


# --- math: no slash division -------------------------------------------------------------------

_DISPLAY = re.compile(r"\$\$(.+?)\$\$", re.S)
_INLINE = re.compile(r"\$(.+?)\$", re.S)
_LATEX_COMMAND = re.compile(r"\\(?:[A-Za-z]+|.)")  # \frac, \int, \, \{ …


def _math_spans(text: str) -> tuple[list[tuple[int, str]], int]:
    """(position, math) for every $$…$$ and $…$ span, plus the number of unpaired $ left over."""
    text = text.replace(r"\$", "  ")  # an escaped dollar is not a delimiter
    spans = [(m.start(), m[1]) for m in _DISPLAY.finditer(text)]
    rest = _DISPLAY.sub(lambda m: " " * len(m[0]), text)  # keep positions for line numbers
    spans += [(m.start(), m[1]) for m in _INLINE.finditer(rest)]
    unpaired = rest.count("$") % 2
    return spans, unpaired


@pytest.mark.parametrize("path", MARKDOWN, ids=_rel)
def test_knowledge_base_math_has_no_slash_division(path):
    text = path.read_text(encoding="utf-8")
    spans, unpaired = _math_spans(text)
    assert not unpaired, f"{_rel(path)}: odd number of $ delimiters, so the math spans below are unreliable"
    problems = []
    for pos, math in spans:
        bare = _LATEX_COMMAND.sub(" ", math)
        for ch in ("/", "⁄", "÷"):
            if ch in bare:
                problems.append(f"{_rel(path)}:{_line(text, pos)}: {ch!r} in math ${math.strip()}$ (use \\frac{{a}}{{b}})")
    assert not problems, "\n".join(problems)


def test_math_check_catches_slashes():
    # guards the checker itself, so a regex change can't make the real check pass vacuously
    spans, unpaired = _math_spans(r"Se $\frac{1}{2}$ og $a/b$ og $$x ÷ 2$$ og \$5/2 og $3 ⁄ 4$.")
    bad = [m for _, m in spans if any(c in _LATEX_COMMAND.sub(" ", m) for c in "/⁄÷")]
    assert sorted(bad) == sorted(["a/b", "x ÷ 2", "3 ⁄ 4"]) and not unpaired


# --- figures: self-contained -------------------------------------------------------------------

_EXTERNAL = [
    re.compile(r"""\b(?:src|href)\s*=\s*["']?\s*(?:https?:)?//""", re.I),
    re.compile(r"""url\(\s*["']?\s*(?:https?:)?//""", re.I),
    re.compile(r"\bfetch\s*\(", re.I),
    re.compile(r"<script\b[^>]*\bsrc\s*=", re.I),
    re.compile(r"<link\b", re.I),
    re.compile(r"@import\b", re.I),
]


@pytest.mark.parametrize("path", FIGURES, ids=_rel)
def test_knowledge_base_figure_is_self_contained(path):
    html = path.read_text(encoding="utf-8")
    problems = [
        f"{_rel(path)}:{_line(html, m.start())}: external reference {html[m.start():m.end() + 40].splitlines()[0]!r}"
        for pattern in _EXTERNAL
        for m in pattern.finditer(html)
    ]
    assert not problems, "\n".join(problems)


_FIGURE_CODE = re.compile(r"<(script|style)\b.*?</\1>|<!--.*?-->", re.S | re.I)
_TAG = re.compile(r"<[^>]+>")
_SLASH_FRACTION = re.compile(r"\d\s*/\s*\d")


def _figure_text_slashes(html: str) -> list[str]:
    """Visible text of a figure (no code, comments or tags) must not show fractions as a/b."""
    text = _TAG.sub(" ", _FIGURE_CODE.sub(" ", html))
    return [text[max(0, m.start() - 30) : m.end() + 10].strip() for m in _SLASH_FRACTION.finditer(text)]


@pytest.mark.parametrize("path", FIGURES, ids=_rel)
def test_knowledge_base_figure_text_has_no_slash_fractions(path):
    hits = _figure_text_slashes(path.read_text(encoding="utf-8"))
    assert not hits, f"{_rel(path)}: slash fraction in visible text (draw it stacked): {hits}"


def test_figure_text_check_ignores_code_and_catches_text():
    assert _figure_text_slashes("<p>Eksakt integral = 28/3</p>") == ["Eksakt integral = 28/3"]
    assert _figure_text_slashes("<script>const x = 1/2;</script><style>a{width:1/2}</style><!-- 3/4 -->") == []


def test_figure_check_catches_external_refs():
    bad = '<script src="x.js"></script><link rel=stylesheet href="https://f.io/a.css"><img src=//cdn/x.png>' \
          "<style>@import 'a.css'; b{background:url('http://x/y.png')}</style><script>fetch('/api')</script>"
    hits = {p.pattern for p in _EXTERNAL if p.search(bad)}
    assert hits == {p.pattern for p in _EXTERNAL}


# --- kb: links resolve -------------------------------------------------------------------------

_KB_LINK = re.compile(r"\bkb:([^\s)\]>\"'`]*)")


class _AllPublished:
    """The real KB with every subject treated as published, so links into drafts are checked too."""

    def __init__(self, kb: FileKnowledgeBase):
        self._kb = kb

    def subjects(self):
        return tuple(dataclasses.replace(s, published=True) for s in self._kb.subjects())

    def figure_html(self, subject_id, chapter_id, figure_id):
        return self._kb.figure_html(subject_id, chapter_id, figure_id)


@pytest.fixture(scope="module")
def all_subjects_queries():
    return CurriculumQueries(_AllPublished(FileKnowledgeBase(KB_ROOT)))


@pytest.mark.parametrize("path", MARKDOWN, ids=_rel)
def test_knowledge_base_kb_links_resolve(path, all_subjects_queries):
    text = path.read_text(encoding="utf-8")
    problems = [
        f"{_rel(path)}:{_line(text, m.start())}: kb:{m[1]} does not resolve"
        for m in _KB_LINK.finditer(text)
        if all_subjects_queries.resolve(m[1]) is None
    ]
    assert not problems, "\n".join(problems)


# --- rules: every ## Regler bullet is a checklist item with a bold name --------------------------

# A list item Markdown renders at the top level: "- ", "* ", "+ ", "1. ", "1) ", up to one space of indent, or a
# bullet glued to its text ("-**X**"). The parser only reads lines that start exactly with "- ", so any other form
# would show on the page but silently never become a tickable item.
_TOP_LEVEL_ITEM = re.compile(r"^ ?(?:[-*+]|\d+[.)])(?=\s|\*|$)")
_RULE_BULLET = re.compile(r"^- \*\*(.+?)\*\*")


def _rule_bullet_problems(regler_md: str) -> tuple[list[str], int]:
    """(problems, number of top-level items) for the text of one '## Regler' section."""
    problems, ids, items = [], {}, 0
    for line in regler_md.splitlines():
        if not _TOP_LEVEL_ITEM.match(line):
            continue
        items += 1
        m = _RULE_BULLET.match(line)
        label = m[1].strip() if m else ""
        rule_id = slugify(label)
        if not label:
            problems.append(f"bullet without a bold name (write '- **Navn**: …'): {line[:70]!r}")
        elif not rule_id:
            problems.append(f"name {label!r} gives an empty id")
        elif rule_id in ids:
            problems.append(f"{label!r} and {ids[rule_id]!r} share the id {rule_id!r}")
        else:
            ids[rule_id] = label
    return problems, items


@pytest.mark.parametrize("path", TOPICS, ids=_rel)
def test_knowledge_base_rules_are_named_and_unique(path):
    _, body = split_frontmatter(path, path.read_text(encoding="utf-8"))
    regler = dict(split_by_heading(body, 2)[1]).get("Regler", "")
    problems, items = _rule_bullet_problems(regler)
    assert not problems, "\n".join(f"{_rel(path)} ## Regler: {p}" for p in problems)
    # every bullet a reader sees is also an item a teacher can tick
    assert len(parse_topic(path).rules) == items, f"{_rel(path)}: parser found a different number of rules than bullets"


def test_rule_check_catches_bad_bullets():
    # guards the checker itself, so a regex change can't make the real check pass vacuously
    md = "\n".join([
        "- **Delvis integrasjon**: ok",
        "  Fortsettelse.",
        "  - innrykket underpunkt: ok",
        "- Uten fet skrift",
        "* **Stjerne**: feil punkttegn",
        "-**Limt**: mangler mellomrom",
        " - **Ett mellomrom**: vises som toppnivå",
        "1. **Nummerert**: feil punkttegn",
        "- ** **: tomt navn",
        "- **???**: tom id",
        "- **Delvis-integrasjon!**: samme id",
    ])
    problems, items = _rule_bullet_problems(md)
    assert items == 9
    assert len(problems) == 8, problems
    assert "share the id 'delvis-integrasjon'" in problems[-1] and "empty id" in problems[-2]


# --- explanations: every Regler and Nøkkelpunkter bullet has an explanation under it -------------

_MIN_EXPLANATION_WORDS = 30
_CODE_BLOCK = re.compile(r"```.*?```", re.S)


def _unexplained_bullets(section_md: str) -> list[str]:
    """Top-level '- ' bullets whose explanation (the indented text under them) is missing, too short, or has a
    line that isn't indented: the site would show that line as part of the explanation, but it wouldn't belong to it.
    Display math and code blocks don't count as words. Text before the first bullet is returned too: the site drops it."""
    items: list[tuple[str, list[str]]] = []
    stray: list[str] = []
    for line in section_md.splitlines():
        if line.startswith("- "):
            items.append((line, []))
        elif items:
            items[-1][1].append(line)
        elif line.strip():
            stray.append(line)
    return stray + [
        head
        for head, body in items
        if len(_DISPLAY.sub(" ", _CODE_BLOCK.sub(" ", "\n".join(body))).split()) < _MIN_EXPLANATION_WORDS
        or any(l.strip() and not l.startswith("  ") for l in body)
    ]


@pytest.mark.parametrize("path", TOPICS, ids=_rel)
def test_knowledge_base_bullets_are_explained(path):
    _, body = split_frontmatter(path, path.read_text(encoding="utf-8"))
    sections = dict(split_by_heading(body, 2)[1])
    missing = [f"## {name}: {head[:70]!r}" for name in ("Regler", "Nøkkelpunkter") for head in _unexplained_bullets(sections.get(name, ""))]
    assert not missing, (
        f"{_rel(path)}: bullets without an explanation (indent it two spaces under the bullet), or text before the first bullet:\n"
        + "\n".join(missing)
    )


def test_explanation_check_catches_missing_and_short():
    # guards the checker itself, so a change can't make the real check pass vacuously
    long_enough = "  " + "ord " * _MIN_EXPLANATION_WORDS
    md = "\n".join([
        "- **A**: x", "", long_enough,
        "- **B**: y",
        "- **C**: z", "", "  for kort", "  $$" + "x " * 40 + "$$",
        "- **D**: kode uten innrykk", "", long_enough, "```python", "print(1)", "```",
        "- **E**: bare kode", "", "  ```python", *["  print(1, 2, 3, 4, 5)"] * 10, "  ```",
        "- **F**: kode og nok tekst", "", long_enough, "", "  ```python", "  for i in range(5):", "      print(i)", "  ```",
    ])
    assert _unexplained_bullets(md) == ["- **B**: y", "- **C**: z", "- **D**: kode uten innrykk", "- **E**: bare kode"]
    assert _unexplained_bullets("Tekst før første punkt\n\n" + md)[0] == "Tekst før første punkt"


# --- answers (##### Svar) and multiple choice (## Flervalg) ---------------------------------------
# Read from the raw text, not the parser, so these guard the parser too.

_NUMBER = r"-?\d+(?:,\d+)?"  # decimal comma, as the learner types it
_SVAR_LINE = re.compile(
    rf"^(?:(?:\[[^\[\]\s][^\[\]]{{0,39}}\] )?(?:tall: {_NUMBER}(?: ± \d+(?:,\d+)?)?|uttrykk: \S.*|løsninger: [^;]*[^;\s][^;]*(?:;[^;]*[^;\s][^;]*)*)"
    r"|form: faktorisert|tekst)$"
)


def _svar_lines(body: str) -> list[str]:
    """Every non-blank line inside a '##### Svar' block (up to the next heading)."""
    lines, inside = [], False
    for line in body.splitlines():
        if line.startswith("#"):
            inside = line.strip() == "##### Svar"
        elif inside and line.strip():
            lines.append(line)
    return lines


def _svar_problems(body: str) -> list[str]:
    problems = []
    for line in _svar_lines(body):
        if not _SVAR_LINE.match(line):
            problems.append(f"Svar line {line!r} is not 'tall: 2,5 [± 0,01]', 'uttrykk: …', 'form: faktorisert', 'løsninger: a; b' or 'tekst'")
        elif "$" in line or "\\" in line:
            problems.append(f"Svar line {line!r}: write plain text (2x(x-3), sqrt(3), 1/2), not LaTeX")
    return problems


@pytest.mark.parametrize("path", TOPICS, ids=_rel)
def test_knowledge_base_svar_lines_are_valid(path):
    _, body = split_frontmatter(path, path.read_text(encoding="utf-8"))
    problems = _svar_problems(body)
    assert not problems, "\n".join(f"{_rel(path)}: {p}" for p in problems)


def test_svar_check_catches_bad_lines():
    good = ["[x] tall: -2", "[B (spiss)] tall: 55,0 ± 0,1", "tall: 2,5 ± 0,01", "tall: -3", "uttrykk: 2x(x-3)", "form: faktorisert", "løsninger: -2; 4", "løsninger: 1/2", "tekst"]
    bad = ["tall: 2.5", "tall: 2,5 ±", "tall: x", "form: utvidet", "løsninger: -2; ", "tekst: se over", "svar: 2", "uttrykk: $2x$", "uttrykk: \\frac{1}{2}", "[x] tekst", "[] tall: 2", "[x] form: faktorisert"]
    body = "##### Svar\n" + "\n".join(good + bad) + "\n\n#### b)\ntall: 2.5 utenfor Svar\n"
    problems = _svar_problems(body)
    assert len(problems) == len(bad) and all(repr(b) in p for b, p in zip(bad, problems)), problems


_MC_OPTION_LINE = re.compile(r"^- \[([ x])\]")


@pytest.mark.parametrize("path", TOPICS, ids=_rel)
def test_knowledge_base_flervalg_has_four_options_one_correct(path):
    _, body = split_frontmatter(path, path.read_text(encoding="utf-8"))
    flervalg = dict(split_by_heading(body, 2)[1]).get("Flervalg")
    if flervalg is None:
        return
    problems = []
    for heading, question in split_by_heading(flervalg, 3)[1]:
        marks = [m[1] for m in map(_MC_OPTION_LINE.match, question.splitlines()) if m]
        if len(marks) != 4 or marks.count("x") != 1:
            problems.append(f"{heading}: {len(marks)} options and {marks.count('x')} marked [x]; needs 4 and exactly 1")
    assert not problems, "\n".join(f"{_rel(path)} ## Flervalg {p}" for p in problems)


def test_every_regel_exists_in_its_topic(subjects):
    # the parser rejects unknown ids; this keeps the rule explicit if parsing ever gets lenient
    problems = []
    for s in subjects:
        for c in s.chapters:
            for t in c.topics:
                known = {r.id for r in t.rules}
                for item_id, ids in [(k.id, k.rule_ids) for k in t.tasks] + [(q.id, q.rule_ids) for q in t.mc_questions]:
                    problems += [f"{s.id}/{c.id}/{t.id} {item_id}: unknown regel {i!r}" for i in ids if i not in known]
    assert not problems, "\n".join(problems)

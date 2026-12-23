"""FileKnowledgeBase / parse_* on small fixture KBs written to tmp_path."""

from __future__ import annotations

import re

import pytest

from pensum.curriculum.model import SLUG_RE, Answer, ExamSource, Figure, McOption, McQuestion, RuleItem, slugify
from pensum.infrastructure.file_knowledge_base import EXAM_KEYS, FileKnowledgeBase, KnowledgeBaseError, parse_rules
from pensum.tests.kb_builder import FIGURE, KAPITTEL, practice_task, topic, valid_files, write

FAG = "fag/_fag.md"
KAP = "fag/integrasjon/_kapittel.md"
TOPIC = "fag/integrasjon/bestemt-integral.md"  # has eksamen-1 (2 parts) and oving-1
TOPIC_B = "fag/integrasjon/areal.md"  # has oving-2 and oving-3


# --- valid KB ----------------------------------------------------------------------------


@pytest.fixture
def subject(tmp_path):
    (s,) = FileKnowledgeBase(write(tmp_path, valid_files())).subjects()
    return s


def test_subject_frontmatter(subject):
    assert (subject.id, subject.name, subject.stage) == ("fag", "Matematikk T", "VG3")
    assert (subject.curriculum_code, subject.exam_code, subject.order) == ("MAT04-02", "REA3062", 1)
    assert subject.published is True
    assert subject.description_md == "Et testfag om Matematikk T."


def test_chapter_metadata_and_aims(subject):
    (c,) = subject.chapters
    assert (c.id, c.title, c.order) == ("integrasjon", "Integrasjon", 1)
    assert c.intro_md == "Intro til kapittelet."
    assert c.aims == (
        "forstå definisjonen av det bestemte integralet",
        "gjøre rede for analysens fundamentalteorem",
    )


def test_topics_sorted_by_rekkefolge_not_name(subject):
    assert [t.id for t in subject.chapters[0].topics] == ["bestemt-integral", "areal"]


def test_topic_sections(subject):
    t = subject.chapters[0].topic("bestemt-integral")
    assert t.title == "Bestemt integral" and t.order == 1
    assert t.intro_md == "Intro om Bestemt integral."
    assert t.rules_md.startswith("- **Regel**: $$")
    assert t.key_points_md == "- Husk konstanten."
    assert "## Regler" in t.body_md and "## Øvingsoppgaver" in t.body_md
    assert [k.id for k in t.tasks] == ["eksamen-1", "oving-1"]


def test_exam_task_metadata_and_parts(subject):
    k = subject.chapters[0].topic("bestemt-integral").task("eksamen-1")
    assert (k.title, k.kind, k.level) == ("Regn ut integralet", "eksamen", None)
    assert k.source == ExamSource(
        exam="S2 vår 2025",
        date="2025-05-14",
        part="1",
        task="1c",
        points="4",
        pdf_url="https://example.no/s2.pdf",
        pdf_page=12,
        solution_url="https://example.no/losning",
    )
    assert [p.label for p in k.parts] == ["a)", "b)"]
    a, b = k.parts
    assert a.prompt_md == r"Regn ut $\int_0^1 x\,dx$."
    assert a.hint_md == "Bruk potensregelen."
    assert a.solution_md == r"$\frac{1}{2}$"
    assert (b.prompt_md, b.hint_md, b.solution_md) == ("Tolk svaret.", "Tenk areal.", "Arealet under grafen.")


def test_exam_points_are_optional(tmp_path):
    files = valid_files()
    files[TOPIC] = _sub(files[TOPIC], "- poeng: 4\n", "")
    (s,) = FileKnowledgeBase(write(tmp_path, files)).subjects()
    assert s.chapters[0].topic("bestemt-integral").task("eksamen-1").source.points is None


def test_practice_levels(subject):
    levels = {k.id: (k.kind, k.level, k.source) for t in subject.chapters[0].topics for k in t.tasks}
    assert levels["oving-1"] == ("oving", "lett", None)
    assert levels["oving-2"] == ("oving", "middels", None)
    assert levels["oving-3"] == ("oving", "vanskelig", None)


def test_figures_use_html_title(subject):
    assert subject.chapters[0].figures == (Figure(id="graf", title="En graf"),)


def test_ignores_folders_without_metadata_and_underscore_files(tmp_path):
    files = valid_files()
    files["notater/les-meg.md"] = "ikke et fag"  # no _fag.md: not a subject
    files["fag/utkast/tema.md"] = "ikke et kapittel"  # no _kapittel.md: not a chapter
    files["fag/integrasjon/_notat.md"] = "ikke et tema"  # _-prefixed: not a topic
    subjects = FileKnowledgeBase(write(tmp_path, files)).subjects()
    assert [s.id for s in subjects] == ["fag"]
    assert [c.id for c in subjects[0].chapters] == ["integrasjon"]
    assert [t.id for t in subjects[0].chapters[0].topics] == ["bestemt-integral", "areal"]


def test_figure_html_reads_only_slug_figures(tmp_path):
    files = valid_files()
    files["fag/integrasjon/hemmelig.html"] = "<title>utenfor figurer</title>"
    kb = FileKnowledgeBase(write(tmp_path, files))
    assert kb.figure_html("fag", "integrasjon", "graf") == FIGURE
    assert kb.figure_html("fag", "integrasjon", "finnes-ikke") is None
    for bad in ("../hemmelig", "..", "Graf", "graf.html", "", "graf/../graf"):
        assert kb.figure_html("fag", "integrasjon", bad) is None, bad
    assert kb.figure_html("..", "fag", "graf") is None
    assert kb.figure_html("fag", "../fag/integrasjon", "graf") is None


# --- rules: the checklist items teachers tick for a lesson ------------------------------------


def test_topic_carries_its_rules(subject):
    t = subject.chapters[0].topic("bestemt-integral")
    assert t.rules == (RuleItem("regel", "Regel"),)
    assert t.rule("regel") == RuleItem("regel", "Regel") and t.rule("nope") is None


RULES_MD = r"""- **Delbrøkoppspalting**: $$\frac{1}{x(x+1)} = \frac{1}{x} - \frac{1}{x+1}$$
  Fortsettelse av forklaringen, ikke en egen regel.
  - **Underpunkt**: innrykket, hører til regelen over
- **$x$ på begge sider**: trekk fra $x$ på begge sider
- **Bare én lengde ganges med $k$**: arealet ganges med $k$
- **Ærlig, åpen, Øst**: æøå blir ae, o, a
"""


def test_rules_are_bold_labels_with_ascii_slugs(tmp_path):
    assert parse_rules(tmp_path / "t.md", RULES_MD) == (
        RuleItem("delbrokoppspalting", "Delbrøkoppspalting"),
        RuleItem("x-pa-begge-sider", "$x$ på begge sider"),
        RuleItem("bare-en-lengde-ganges-med-k", "Bare én lengde ganges med $k$"),
        RuleItem("aerlig-apen-ost", "Ærlig, åpen, Øst"),
    )


@pytest.mark.parametrize(
    "label, slug",
    [
        ("Delbrøkoppspalting", "delbrokoppspalting"),
        ("Tilfellet $n = -1$", "tilfellet-n-1"),
        (r"Typen $\frac{0}{0}$", "typen-frac-0-0"),
        (r"Når $x \to \infty$", "nar-x-to-infty"),
        ("Æ Ø Å æ ø å", "ae-o-a-ae-o-a"),
        ("Bare én", "bare-en"),
        ("  --Hei,  verden!--  ", "hei-verden"),
        ("???", ""),
    ],
)
def test_slugify(label, slug):
    assert slugify(label) == slug
    assert slug == "" or SLUG_RE.fullmatch(slug)  # a rule id is always a clean slug, never a path part


@pytest.mark.parametrize(
    "md, message",
    [
        ("- Regel uten fet skrift: $x$", "rule must start with '- **Navn**'"),
        ("- **Regel**: a\n- ingen navn", "rule must start with '- **Navn**'"),
        ("- ** **: tomt navn", "rule must start with '- **Navn**'"),
        ("- ****: tomt navn", "rule must start with '- **Navn**'"),
        ("- **???**: bare tegn", "rule name '???' gives an empty id"),
        ("- **Delvis integrasjon**: a\n- **Delvis-integrasjon!**: b", "two rules share the id 'delvis-integrasjon'"),
        ("- **Ære**: a\n- **aere**: b", "two rules share the id 'aere'"),
        ("Bare tekst, ingen punkter.\n  - **Innrykket**: teller ikke", "needs at least one '- **Navn**: …' bullet"),
        ("", "needs at least one"),
    ],
)
def test_bad_rules_raise_naming_the_file(tmp_path, md, message):
    with pytest.raises(KnowledgeBaseError) as e:
        parse_rules(tmp_path / "t.md", md)
    assert message in str(e.value) and e.value.path == tmp_path / "t.md"


# --- rule videos: `video-<regel-id>: <YouTube URL>` in a topic's frontmatter -------------------

VIDEO = "https://www.youtube.com/watch?v=AbC_-fGhIjK"


def _topic_meta(key: str, url: str):
    return _replace(TOPIC, "rekkefølge: 1\n", f"rekkefølge: 1\n{key}: {url}\n")


@pytest.mark.parametrize(
    "url",
    [
        VIDEO,
        "https://youtu.be/AbC_-fGhIjK",
        "https://www.youtube.com/watch?v=AbC_-fGhIjK&t=42s",  # chapter start in a topic-family video
        "https://www.youtube.com/watch?v=AbC_-fGhIjK&t=42",
        "https://youtu.be/AbC_-fGhIjK?t=79",
    ],
)
def test_video_key_lands_on_its_rule_only(tmp_path, url):
    files = valid_files()
    _topic_meta("video-regel", url)(files)
    files[TOPIC] = _sub(files[TOPIC], "F(a)$$\n\n## Nøkkelpunkter", "F(a)$$\n- **Annen regel**: uten video\n\n## Nøkkelpunkter")
    (s,) = FileKnowledgeBase(write(tmp_path, files)).subjects()
    assert s.chapters[0].topic("bestemt-integral").rules == (
        RuleItem("regel", "Regel", video_url=url),
        RuleItem("annen-regel", "Annen regel", video_url=None),
    )
    assert all(r.video_url is None for r in s.chapters[0].topic("areal").rules)  # a key is per topic


def test_parse_rules_matches_videos_by_rule_id(tmp_path):
    videos = {"x-pa-begge-sider": VIDEO}
    rules = parse_rules(tmp_path / "t.md", RULES_MD, videos)
    assert [(r.id, r.video_url) for r in rules] == [
        ("delbrokoppspalting", None),
        ("x-pa-begge-sider", VIDEO),
        ("bare-en-lengde-ganges-med-k", None),
        ("aerlig-apen-ost", None),
    ]
    assert videos == {"x-pa-begge-sider": VIDEO}  # the caller's dict is not consumed


BAD_VIDEO_URLS = [
    ("si-suffix", "https://youtu.be/AbC_-fGhIjK?si=Xy12abCDef"),
    ("t-wrong-separator-watch", "https://www.youtube.com/watch?v=AbC_-fGhIjK?t=42s"),
    ("t-wrong-separator-short", "https://youtu.be/AbC_-fGhIjK&t=42"),
    ("t-not-seconds", "https://www.youtube.com/watch?v=AbC_-fGhIjK&t=1m2s"),
    ("t-then-more", "https://youtu.be/AbC_-fGhIjK?t=42&si=Xy12"),
    ("http", "http://www.youtube.com/watch?v=AbC_-fGhIjK"),
    ("id-10-chars", "https://www.youtube.com/watch?v=AbC_-fGhIj"),
    ("id-12-chars", "https://youtu.be/AbC_-fGhIjKL"),
    ("id-bad-char", "https://youtu.be/AbC_-fGh.jK"),
    ("javascript", "javascript:alert(1)//https://youtu.be/AbC_-fGhIjK"),
    ("no-www", "https://youtube.com/watch?v=AbC_-fGhIjK"),
    ("m-subdomain", "https://m.youtube.com/watch?v=AbC_-fGhIjK"),
    ("shorts", "https://www.youtube.com/shorts/AbC_-fGhIjK"),
    ("embed", "https://www.youtube.com/embed/AbC_-fGhIjK"),
    ("other-host", "https://evil.example/watch?v=AbC_-fGhIjK"),
    ("prefix-host", "https://www.youtube.com.evil.example/watch?v=AbC_-fGhIjK"),
    # self-checks for the regex's escapes: an unescaped `.` or `?` would let these through
    ("dot-not-escaped", "https://wwwXyoutube.com/watch?v=AbC_-fGhIjK"),
    ("dot-not-escaped-short", "https://youtuXbe/AbC_-fGhIjK"),
    ("question-not-escaped", "https://www.youtube.com/watchXv=AbC_-fGhIjK"),
    ("empty", ""),
]


# --- optional blocks: `##### Svar`, `- regel:`, `## Flervalg` ----------------------------------

SVAR_A = "##### Løsning\n$\\frac{1}{2}$\n"  # eksamen-1 a)
SVAR_OVING = "##### Løsning\n$x^2 + C$\n"  # oving-1 a)
TWO_RULES = ("F(a)$$\n\n## Nøkkelpunkter", "F(a)$$\n- **Annen regel**: $$x$$\n\n## Nøkkelpunkter")


def mc(qid: str = "flervalg-1", regel: str = "regel", marks: str = "x   ") -> str:
    """One `## Flervalg` question; `marks` has one character per option, 'x' for correct."""
    options = "".join(f"- [{m}] Svar {i}\n  Forklaring {i}.\n" for i, m in enumerate(marks, 1))
    return f"### {qid}\n- regel: {regel}\n\nHva er $\\int_0^1 x\\,dx$?\n\n{options}\n"


def _with_flervalg(*questions: str):
    def edit(files):
        files[TOPIC] += "\n## Flervalg\n" + "".join(questions)

    return edit


def _parse_topic(tmp_path, *edits):
    files = valid_files()
    for edit in edits:
        edit(files)
    (s,) = FileKnowledgeBase(write(tmp_path, files)).subjects()
    return s.chapters[0].topic("bestemt-integral")


def test_optional_blocks_absent_give_empty_defaults(subject):
    t = subject.chapters[0].topic("bestemt-integral")
    assert t.mc_questions == ()
    assert all(k.rule_ids == () and all(p.answers == () for p in k.parts) for k in t.tasks)


def test_svar_lines_of_every_kind(tmp_path):
    svar = "tall: 2,5 ± 0,01\ntall: -3\nuttrykk: 2x(x-3)\nform: faktorisert\nuttrykk: x^2 + C\nløsninger: -2; 4\n"
    t = _parse_topic(
        tmp_path,
        _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\n" + svar),
        _replace(TOPIC, SVAR_A, SVAR_A + "\n##### Svar\ntekst\n"),
    )
    assert t.task("oving-1").parts[0].answers == (
        Answer("tall", "2,5", tolerance="0,01"),
        Answer("tall", "-3"),
        Answer("uttrykk", "2x(x-3)", form="faktorisert"),
        Answer("uttrykk", "x^2 + C"),
        Answer("løsninger", "-2; 4"),
    )
    a, b = t.task("eksamen-1").parts
    assert a.answers == (Answer("tekst", ""),) and b.answers == ()  # per part
    assert a.solution_md == r"$\frac{1}{2}$"  # Svar does not leak into the solution


def test_svar_lines_may_carry_a_label(tmp_path):
    svar = "[x] tall: -2\n[y] tall: -9\n[B (spiss)] tall: 55,0 ± 0,1\nuttrykk: 2x\n[f] uttrykk: (x-1)^2\nform: faktorisert\n"
    t = _parse_topic(tmp_path, _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\n" + svar))
    part = t.task("oving-1").parts[0]
    assert part.answers == (
        Answer("tall", "-2", label="x"),
        Answer("tall", "-9", label="y"),
        Answer("tall", "55,0", tolerance="0,1", label="B (spiss)"),
        Answer("uttrykk", "2x"),
        Answer("uttrykk", "(x-1)^2", form="faktorisert", label="f"),
    )


def test_task_regel_ids(tmp_path):
    t = _parse_topic(tmp_path, _replace(TOPIC, *TWO_RULES), _replace(TOPIC, "- nivå: lett\n", "- nivå: lett\n- regel: regel, annen-regel\n"))
    assert t.task("oving-1").rule_ids == ("regel", "annen-regel")
    assert t.task("eksamen-1").rule_ids == ()


def test_flervalg_questions(tmp_path):
    t = _parse_topic(tmp_path, _replace(TOPIC, *TWO_RULES), _with_flervalg(mc(), mc("flervalg-2", "regel, annen-regel", "  x ")))
    q1, q2 = t.mc_questions
    assert q1 == McQuestion(
        id="flervalg-1",
        rule_ids=("regel",),
        stem_md=r"Hva er $\int_0^1 x\,dx$?",
        options=tuple(McOption(f"Svar {i}", i == 1, f"Forklaring {i}.") for i in range(1, 5)),
    )
    assert q2.rule_ids == ("regel", "annen-regel") and [o.correct for o in q2.options] == [False, False, True, False]


def test_flervalg_explanation_keeps_math_and_paragraphs(tmp_path):
    q = mc().replace("  Forklaring 1.\n", "  Riktig:\n\n  $$x = 1$$\n\n  Slutt.\n")
    (q1,) = _parse_topic(tmp_path, _with_flervalg(q)).mc_questions
    assert q1.options[0].explanation_md == "Riktig:\n\n$$x = 1$$\n\nSlutt."


def test_body_md_drops_svar_and_flervalg(tmp_path, subject):
    plain = subject.chapters[0].topic("bestemt-integral").body_md
    t = _parse_topic(
        tmp_path,
        _replace(TOPIC, SVAR_A, SVAR_A + "\n##### Svar\ntall: 0,5 ± 0,001\n"),
        _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\nuttrykk: x^2 + C\n"),
        _with_flervalg(mc()),
    )
    assert t.body_md == plain  # the same text as without the blocks: nothing else is lost
    for secret in ("Svar", "0,001", "Flervalg", "Forklaring", "[x]"):
        assert secret not in t.body_md


# --- malformed KB: every case raises KnowledgeBaseError naming the file ---------------------


def _sub(text: str, old: str, new: str, count: int = 1) -> str:
    assert text.count(old) >= count, f"fixture edit did not apply: {old!r}"
    return text.replace(old, new, count)


def _replace(rel: str, old: str, new: str):
    def edit(files):
        files[rel] = _sub(files[rel], old, new)

    return edit


def _set(rel: str, text: str):
    return lambda files: files.update({rel: text})


def _rename(old_rel: str, new_rel: str):
    return lambda files: files.update({new_rel: files.pop(old_rel)})


def _drop_meta(rel: str, key: str):
    def edit(files):
        files[rel], n = re.subn(rf"^- {key}:.*\n", "", files[rel], flags=re.M)
        assert n == 1, key

    return edit


def _rename_chapter(new: str):
    def edit(files):
        for rel in [r for r in files if r.startswith("fag/integrasjon/")]:
            files[rel.replace("fag/integrasjon/", f"fag/{new}/")] = files.pop(rel)

    return edit


def _rename_subject(new: str):
    def edit(files):
        for rel in list(files):
            files[rel.replace("fag/", f"{new}/", 1)] = files.pop(rel)

    return edit


MALFORMED = [
    # frontmatter
    ("no-frontmatter", _set(TOPIC, "Bare tekst\n"), TOPIC, "missing frontmatter"),
    ("unclosed-frontmatter", _set(TOPIC, "---\ntittel: X\nrekkefølge: 1\n"), TOPIC, "not closed"),
    ("frontmatter-line-without-colon", _replace(TOPIC, "rekkefølge: 1", "rekkefølge 1"), TOPIC, "bad frontmatter line"),
    ("topic-missing-tittel", _replace(TOPIC, "tittel: Bestemt integral\n", ""), TOPIC, "missing 'tittel'"),
    ("topic-order-not-int", _replace(TOPIC, "rekkefølge: 1", "rekkefølge: først"), TOPIC, "'rekkefølge' must be a whole number"),
    # rule videos
    ("video-unknown-rule-id", _topic_meta("video-regle", VIDEO), TOPIC, "video for unknown rule id(s) ['regle']; rule ids: ['regel']"),
    ("video-key-typo", _topic_meta("vidoe-regel", VIDEO), TOPIC, "unknown frontmatter key 'vidoe-regel'"),
    ("topic-unknown-key", _topic_meta("Tittel", "Store bokstaver"), TOPIC, "unknown frontmatter key 'Tittel'"),
    *[
        (f"video-bad-url-{name}", _topic_meta("video-regel", url), TOPIC, f"video-regel: must be https://www.youtube.com/watch?v=<id> or https://youtu.be/<id> (optionally &t=<n>s or ?t=<n>; remove ?si=…), got {url!r}")
        for name, url in BAD_VIDEO_URLS
    ],
    ("chapter-missing-tittel", _replace(KAP, "tittel: Integrasjon\n", ""), KAP, "missing 'tittel'"),
    ("fag-missing-navn", _replace(FAG, "navn: Matematikk T\n", ""), FAG, "missing 'navn'"),
    ("fag-missing-laereplan", _replace(FAG, "læreplan: MAT04-02\n", ""), FAG, "missing 'læreplan'"),
    ("fag-bad-trinn", _replace(FAG, "trinn: VG3", "trinn: VG4"), FAG, "'trinn' must be one of"),
    ("fag-bad-publisert", _replace(FAG, "publisert: ja", "publisert: kanskje"), FAG, "'publisert' must be 'ja' or 'nei'"),
    # topic sections
    (
        "sections-out-of-order",
        _replace(TOPIC, "## Regler\n- **Regel**: $$\\int_a^b f(x)\\,dx = F(b) - F(a)$$\n\n## Nøkkelpunkter\n- Husk konstanten.",
                 "## Nøkkelpunkter\n- Husk konstanten.\n\n## Regler\n- **Regel**: $$x$$"),
        TOPIC,
        "sections must be exactly",
    ),
    ("section-missing", _replace(TOPIC, "## Eksamensoppgaver\n", ""), TOPIC, "sections must be exactly"),
    ("extra-section", _replace(TOPIC, "## Øvingsoppgaver", "## Ekstra\nx\n\n## Øvingsoppgaver"), TOPIC, "sections must be exactly"),
    ("stray-text-in-task-section", _replace(TOPIC, "## Øvingsoppgaver\n", "## Øvingsoppgaver\nLøs disse.\n"), TOPIC, "may only contain"),
    # task heading and metadata
    ("task-heading-without-colon", _replace(TOPIC, "### oving-1: Øving oving-1", "### oving-1 Øving"), TOPIC, "task heading must be"),
    ("task-heading-without-title", _replace(TOPIC, "### oving-1: Øving oving-1", "### oving-1:"), TOPIC, "task heading must be"),
    ("task-id-not-slug", _replace(TOPIC, "### oving-1:", "### Oving_1:"), TOPIC, "task id 'Oving_1' is not a valid slug"),
    ("task-id-reserved", _replace(TOPIC, "### oving-1:", "### oppgave:"), TOPIC, "task id 'oppgave' is not a valid slug"),
    ("text-before-first-part", _replace(TOPIC, "- nivå: lett\n", "- nivå: lett\nLøs oppgaven.\n"), TOPIC, "only '- key: value' lines"),
    ("task-without-parts", _set(TOPIC, topic("Bestemt integral", 1, practice="### oving-1: Tom\n- nivå: lett\n")), TOPIC, "needs at least one '#### a)' part"),
    # parts with Hint / Løsning
    ("part-missing-hint", _replace(TOPIC, "##### Hint\nTenk areal.\n\n", ""), TOPIC, "eksamen-1 b): needs '##### Hint' then '##### Løsning'"),
    ("part-missing-solution", _replace(TOPIC, "\n##### Løsning\nArealet under grafen.\n", ""), TOPIC, "eksamen-1 b): needs '##### Hint' then"),
    (
        "solution-before-hint",
        _replace(TOPIC, "##### Hint\nPotensregelen.\n\n##### Løsning\n$x^2 + C$", "##### Løsning\n$x^2 + C$\n\n##### Hint\nPotensregelen."),
        TOPIC,
        "oving-1 a): needs '##### Hint' then '##### Løsning'",
    ),
    ("extra-subsection", _replace(TOPIC, "##### Løsning\n$x^2 + C$", "##### Løsning\n$x^2 + C$\n\n##### Ekstra\n2"), TOPIC, "needs '##### Hint' then"),
    ("empty-hint", _replace(TOPIC, "##### Hint\nPotensregelen.\n", "##### Hint\n"), TOPIC, "oving-1 a): task text, hint and solution must not be empty"),
    ("empty-solution", _replace(TOPIC, "##### Løsning\n$x^2 + C$\n", "##### Løsning\n"), TOPIC, "must not be empty"),
    ("empty-prompt", _replace(TOPIC, "#### a)\nFinn $\\int 2x\\,dx$.\n", "#### a)\n"), TOPIC, "must not be empty"),
    # ##### Svar (optional, after Løsning)
    (
        "svar-before-losning",
        _replace(TOPIC, "##### Løsning\n$x^2 + C$", "##### Svar\ntall: 2\n\n##### Løsning\n$x^2 + C$"),
        TOPIC,
        "oving-1 a): needs '##### Hint' then '##### Løsning' (then optionally '##### Svar')",
    ),
    ("svar-before-hint", _replace(TOPIC, "##### Hint\nPotensregelen.", "##### Svar\ntall: 2\n\n##### Hint\nPotensregelen."), TOPIC, "then optionally '##### Svar'"),
    ("svar-twice", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\ntall: 2\n\n##### Svar\ntall: 3\n"), TOPIC, "then optionally '##### Svar'"),
    ("svar-empty", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\n"), TOPIC, "oving-1 a): '##### Svar' is empty"),
    *[
        (f"svar-bad-line-{name}", _replace(TOPIC, SVAR_OVING, SVAR_OVING + f"\n##### Svar\n{line}\n"), TOPIC, f"oving-1 a): bad Svar line {line!r}")
        for name, line in [
            ("no-kind", "2,5"),
            ("unknown-kind", "tal: 2,5"),
            ("empty-value", "tall:"),
            ("tekst-with-value", "tekst: se løsningen"),
            ("tolerance-empty", "tall: 2,5 ±"),
            ("tolerance-without-value", "tall: ± 0,1"),
            ("label-only", "[x]"),
            ("label-unknown-kind", "[x] tal: 2"),
        ]
    ],
    ("svar-empty-solution", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\nløsninger: -2; \n"), TOPIC, "empty solution in 'løsninger: -2;'"),
    ("svar-form-without-uttrykk", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\ntall: 2\nform: faktorisert\n"), TOPIC, "'form:' must come right after an 'uttrykk:' line"),
    ("svar-form-twice", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\nuttrykk: x\nform: faktorisert\nform: faktorisert\n"), TOPIC, "'form:' must come right after"),
    ("svar-form-unknown", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\nuttrykk: x\nform: utvidet\n"), TOPIC, "'form' must be one of ('faktorisert',), got 'utvidet'"),
    ("svar-label-empty", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\n[ ] tall: 2\n"), TOPIC, "empty or too long label"),
    ("svar-label-too-long", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\n[" + "a" * 41 + "] tall: 2\n"), TOPIC, "empty or too long label"),
    ("svar-label-on-tekst", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\n[x] tekst\n"), TOPIC, "a [label] goes only before"),
    ("svar-label-on-form", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\nuttrykk: x\n[x] form: faktorisert\n"), TOPIC, "a [label] goes only before"),
    ("svar-tekst-not-alone", _replace(TOPIC, SVAR_OVING, SVAR_OVING + "\n##### Svar\ntekst\ntall: 2\n"), TOPIC, "'tekst' must be the only line"),
    # - regel: on tasks
    ("task-regel-unknown", _replace(TOPIC, "- nivå: lett\n", "- nivå: lett\n- regel: regle\n"), TOPIC, "oving-1: unknown regel id(s) ['regle']; rule ids: ['regel']"),
    ("task-regel-one-unknown", _replace(TOPIC, "- nivå: lett\n", "- nivå: lett\n- regel: regel, annen\n"), TOPIC, "oving-1: unknown regel id(s) ['annen']"),
    ("task-regel-empty", _replace(TOPIC, "- nivå: lett\n", "- nivå: lett\n- regel:\n"), TOPIC, "oving-1: unknown regel id(s) ['']"),
    # ## Flervalg
    ("flervalg-zero-correct", _with_flervalg(mc(marks="    ")), TOPIC, "flervalg-1: exactly one option must be marked '- [x]', got 0"),
    ("flervalg-two-correct", _with_flervalg(mc(marks="x x ")), TOPIC, "flervalg-1: exactly one option must be marked '- [x]', got 2"),
    ("flervalg-three-options", _with_flervalg(mc(marks="x  ")), TOPIC, "flervalg-1: needs exactly 4 options ('- [ ] …' or '- [x] …'), got 3"),
    ("flervalg-five-options", _with_flervalg(mc(marks="x    ")), TOPIC, "needs exactly 4 options"),
    ("flervalg-regel-unknown", _with_flervalg(mc(regel="regle")), TOPIC, "flervalg-1: unknown regel id(s) ['regle']"),
    ("flervalg-without-regel", _with_flervalg(mc().replace("- regel: regel\n", "")), TOPIC, "flervalg-1: the first line must be '- regel: <id>'"),
    ("flervalg-without-stem", _with_flervalg(mc().replace("Hva er $\\int_0^1 x\\,dx$?\n", "")), TOPIC, "flervalg-1: needs a question text"),
    ("flervalg-missing-explanation", _with_flervalg(mc().replace("  Forklaring 2.\n", "")), TOPIC, "flervalg-1: every option needs text and an explanation"),
    ("flervalg-empty-option", _with_flervalg(mc().replace("- [ ] Svar 3", "- [ ]")), TOPIC, "every option needs text"),
    ("flervalg-unindented-explanation", _with_flervalg(mc().replace("  Forklaring 2.", "Forklaring 2.")), TOPIC, "text under an option must be its explanation, indented two spaces"),
    ("flervalg-id-not-slug", _with_flervalg(mc(qid="flervalg-1: Tittel")), TOPIC, "flervalg id 'flervalg-1: Tittel' is not a valid slug"),
    ("flervalg-id-duplicate", _with_flervalg(mc(), mc()), TOPIC, "flervalg ids must be unique within the topic: ['flervalg-1']"),
    ("flervalg-empty-section", _with_flervalg(), TOPIC, "'## Flervalg' may only contain '### <id>' questions, at least one"),
    ("flervalg-stray-text", _with_flervalg("Velg ett svar.\n\n" + mc()), TOPIC, "'## Flervalg' may only contain"),
    (
        "flervalg-before-ovingsoppgaver",
        _replace(TOPIC, "## Øvingsoppgaver\n", "## Flervalg\n" + mc() + "## Øvingsoppgaver\n"),
        TOPIC,
        "sections must be exactly",
    ),
    ("topic-file-eksamen-reserved", _rename(TOPIC, "fag/integrasjon/eksamen.md"), "fag/integrasjon/eksamen.md", "topic 'eksamen' is not a valid slug"),
    # exam source
    *[(f"exam-missing-{key}", _drop_meta(TOPIC, key), TOPIC, f"missing '{key}'") for key in EXAM_KEYS],
    ("exam-pdf-http", _replace(TOPIC, "pdf: https://", "pdf: http://"), TOPIC, "eksamen-1: 'pdf' must be an https URL"),
    ("exam-solution-http", _replace(TOPIC, "løsningsforslag: https://", "løsningsforslag: http://"), TOPIC, "'løsningsforslag' must be an https URL"),
    ("exam-side-not-int", _replace(TOPIC, "side: 12", "side: tolv"), TOPIC, "'side' must be a whole number, got 'tolv'"),
    # practice level
    ("practice-missing-niva", _drop_meta(TOPIC, "nivå"), TOPIC, "missing 'nivå'"),
    ("practice-bad-niva", _replace(TOPIC, "nivå: lett", "nivå: enkel"), TOPIC, "oving-1: 'nivå' must be one of"),
    # ## Regler bullets (the lesson checklist items)
    ("rule-without-bold-name", _replace(TOPIC, "- **Regel**: $$", "- Regel: $$"), TOPIC, "rule must start with '- **Navn**'"),
    ("rule-duplicate-id", _replace(TOPIC, "- **Regel**: $$", "- **Regel**: a\n- **REGEL**: $$"), TOPIC, "two rules share the id 'regel'"),
    ("rule-empty-id", _replace(TOPIC, "- **Regel**: $$", "- **…**: $$"), TOPIC, "gives an empty id"),
    ("rules-without-bullets", _replace(TOPIC, "- **Regel**: $$", "Regel: $$"), TOPIC, "'## Regler' needs at least one"),
    # chapter-level rules
    ("duplicate-task-id", _replace(TOPIC_B, "### oving-2:", "### oving-1:"), KAP, "task ids must be unique within the chapter: ['oving-1']"),
    ("missing-aims-section", _set(KAP, KAPITTEL.split("## Kompetansemål")[0]), KAP, "needs a '## Kompetansemål' bullet list"),
    ("aims-section-without-bullets", _set(KAP, KAPITTEL.replace("- ", "")), KAP, "needs a '## Kompetansemål' bullet list"),
    (
        "chapter-without-topics",
        lambda f: [f.pop(r) for r in (TOPIC, TOPIC_B)],
        KAP,
        "chapter has no topic files",
    ),
    ("figure-without-title", _set("fag/integrasjon/figurer/graf.html", "<html><body>x</body></html>"), "fag/integrasjon/figurer/graf.html", "figure needs a <title>"),
    # slugs: invalid and reserved
    ("topic-file-uppercase", _rename(TOPIC, "fag/integrasjon/Tema.md"), "fag/integrasjon/Tema.md", "topic 'Tema' is not a valid slug"),
    ("topic-file-reserved", _rename(TOPIC, "fag/integrasjon/oppgave.md"), "fag/integrasjon/oppgave.md", "topic 'oppgave' is not a valid slug"),
    ("figure-reserved", _rename("fag/integrasjon/figurer/graf.html", "fag/integrasjon/figurer/figur.html"), "fag/integrasjon/figurer/figur.html", "figure 'figur' is not a valid slug"),
    ("chapter-reserved", _rename_chapter("figur"), "fag/figur/_kapittel.md", "chapter 'figur' is not a valid slug"),
    ("chapter-with-ae", _rename_chapter("økonomi"), "fag/økonomi/_kapittel.md", "chapter 'økonomi' is not a valid slug"),
    ("subject-reserved", _rename_subject("oppgave"), "oppgave/_fag.md", "subject 'oppgave' is not a valid slug"),
]


@pytest.mark.parametrize("edit, rel, message", [m[1:] for m in MALFORMED], ids=[m[0] for m in MALFORMED])
def test_malformed_kb_raises_helpful_error(tmp_path, edit, rel, message):
    files = valid_files()
    edit(files)
    write(tmp_path, files)
    with pytest.raises(KnowledgeBaseError) as e:
        FileKnowledgeBase(tmp_path).subjects()
    assert message in str(e.value)
    assert str(e.value).startswith(f"{tmp_path / rel}: "), str(e.value)
    assert e.value.path == tmp_path / rel

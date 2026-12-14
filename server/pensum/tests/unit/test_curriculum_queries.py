"""CurriculumQueries and KbRef: published-only reads, ref parsing, resolve, read, search, figure_html."""

from __future__ import annotations

import pytest

from pensum.curriculum.model import KbRef
from pensum.curriculum.queries import MAX_LESSON_RULES, CurriculumQueries, InvalidRulePick
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase
from pensum.tests.kb_builder import golden_root, FIGURE, fag, valid_files, write


@pytest.fixture(scope="module")
def golden():
    return CurriculumQueries(FileKnowledgeBase(golden_root()))


@pytest.fixture
def mixed(tmp_path):
    """Two published subjects (order 2 and 1) and one unpublished, all with the same chapter content."""
    files = {
        **valid_files("aaa", navn="Fag A", order=2),
        **valid_files("bbb", navn="Fag B", order=1),
        **valid_files("skjult", navn="Skjult fag", order=0, publisert="nei"),
    }
    return CurriculumQueries(FileKnowledgeBase(write(tmp_path, files)))


# --- published-only ------------------------------------------------------------------------


def test_catalog_has_only_published_sorted_by_rekkefolge(mixed):
    assert [s.id for s in mixed.catalog()] == ["bbb", "aaa"]


def test_unpublished_subject_is_invisible(mixed):
    assert mixed.subject("skjult") is None
    assert mixed.chapter("skjult", "integrasjon") is None
    assert mixed.topic("skjult", "integrasjon", "areal") is None
    assert mixed.task("skjult", "integrasjon", "bestemt-integral", "eksamen-1") is None
    assert mixed.figure("skjult", "integrasjon", "graf") is None
    assert mixed.figure_html("skjult", "integrasjon", "graf") is None
    for ref in (
        "skjult",
        "skjult/integrasjon",
        "skjult/integrasjon/areal",
        "skjult/integrasjon/bestemt-integral/oppgave/eksamen-1",
        "skjult/integrasjon/figur/graf",
    ):
        assert mixed.resolve(ref) is None, ref
        assert mixed.read(ref) is None, ref
    assert mixed.search("integral areal grafer", subject_id="skjult") == []
    assert not [h for h in mixed.search("integral areal grafer", limit=50) if h.ref.startswith("skjult")]


def test_published_counterpart_is_visible(mixed):
    # same content as "skjult", so the invisibility above is about publisert, not the files
    assert mixed.resolve("aaa/integrasjon/areal")[1] == "Areal mellom grafer"
    assert mixed.figure_html("aaa", "integrasjon", "graf") == FIGURE


# --- KbRef.parse ------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "ref, expected",
    [
        ("s2", KbRef("subject", "s2")),
        ("kb:s2", KbRef("subject", "s2")),
        ("s2/integrasjon", KbRef("chapter", "s2", "integrasjon")),
        ("kb:s2/integrasjon/ubestemt-integral", KbRef("topic", "s2", "integrasjon", topic_id="ubestemt-integral")),
        (
            "s2/integrasjon/ubestemt-integral/oppgave/eksamen-1",
            KbRef("task", "s2", "integrasjon", topic_id="ubestemt-integral", task_id="eksamen-1"),
        ),
        ("kb:s2/integrasjon/figur/areal-under-graf", KbRef("figure", "s2", "integrasjon", figure_id="areal-under-graf")),
        (" kb:s2/integrasjon/ ", KbRef("chapter", "s2", "integrasjon")),
    ],
)
def test_kbref_parse_valid(ref, expected):
    assert KbRef.parse(ref) == expected
    assert str(expected) == ref.strip().removeprefix("kb:").strip("/")


@pytest.mark.parametrize(
    "ref",
    [
        "",
        "kb:",
        "/",
        "../s2",
        "s2/../integrasjon",
        "s2/integrasjon/../../etc/passwd",
        "..",
        "S2",
        "s2/Integrasjon",
        "kb:S2/integrasjon/ubestemt-integral",
        "s2//integrasjon",
        "s2/integrasjon/a/b",
        "s2/integrasjon/tema/oppgave/",
        "s2/integrasjon/tema/oppgave/a/b",
        "s 2",
        "-s2",
        "s2-",
        "s2--x",
        "økonomi",
        "s2/integrasjon.md",
        "kb:kb:s2",
    ],
)
def test_kbref_parse_rejects(ref):
    assert KbRef.parse(ref) is None


# --- resolve / read on the golden KB ----------------------------------------------------------


@pytest.mark.parametrize(
    "ref, kind, title",
    [
        ("s2", "subject", "Matematikk S2"),
        ("kb:s2/integrasjon", "chapter", "Matematikk S2: Integrasjon"),
        ("s2/integrasjon/bestemt-integral-og-areal", "topic", "Bestemt integral og areal"),
        ("s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-2", "task", "Finn f ut fra f′ og et areal"),
        ("kb:s2/integrasjon/figur/areal-under-graf", "figure", "Areal under grafen"),
    ],
)
def test_resolve_each_kind(golden, ref, kind, title):
    r, display = golden.resolve(ref)
    assert (r.kind, display) == (kind, title)


@pytest.mark.parametrize(
    "ref",
    [
        "finnes-ikke",
        "s2/finnes-ikke",
        "s2/integrasjon/finnes-ikke",
        "s2/integrasjon/bestemt-integral-og-areal/oppgave/finnes-ikke",
        "s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-1",  # eksamen-1 lives in another topic
        "s2/integrasjon/figur/finnes-ikke",
        "s2/integrasjon/figur",  # parses as a topic named "figur", which is a reserved slug
        "../s2",
    ],
)
def test_resolve_missing_is_none(golden, ref):
    assert golden.resolve(ref) is None


def test_read_topic_contains_body(golden):
    md = golden.read("kb:s2/integrasjon/bestemt-integral-og-areal")
    assert md.startswith("# Matematikk S2 – Integrasjon – Bestemt integral og areal (kb:s2/integrasjon/bestemt-integral-og-areal)")
    assert "## Regler" in md and "## Øvingsoppgaver" in md
    assert "### oving-4: Areal mellom to grafer" in md
    assert golden.read("s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-2") == md


def test_read_chapter_lists_aims_topics_tasks_and_figures(golden):
    md = golden.read("s2/integrasjon")
    assert "## Kompetansemål" in md
    assert "- analysere og tolke ulike funksjoner ved å bruke derivasjon og integrasjon" in md
    assert "## Tema: Integralet i praksis (kb:s2/integrasjon/integral-i-praksis)" in md
    assert "bygger på S2 vår 2025, del 2, oppgave 1c (kb:s2/integrasjon/integral-i-praksis/oppgave/eksamen-3)" in md
    assert "- Figur: Areal under grafen (kb:s2/integrasjon/figur/areal-under-graf)" in md


def test_read_subject_lists_chapters(golden):
    md = golden.read("s2")
    assert md.startswith("# Matematikk S2 (VG3, læreplan MAT04-02)")
    assert "- Integrasjon (kb:s2/integrasjon)" in md


@pytest.mark.parametrize("ref", ["", "../s2", "finnes-ikke", "s2/finnes-ikke", "s2/integrasjon/finnes-ikke"])
def test_read_missing_is_none(golden, ref):
    assert golden.read(ref) is None


# --- search ------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "query, best",
    [
        ("areal mellom grafer", "s2/integrasjon/bestemt-integral-og-areal"),
        ("grensekostnad", "s2/integrasjon/integral-i-praksis"),
        ("antiderivert", "s2/integrasjon/ubestemt-integral"),
        ("ubestemt integral", "s2/integrasjon/ubestemt-integral"),
        ("vekstfart bestand", "s2/integrasjon/integral-i-praksis"),
    ],
)
def test_search_ranks_right_topic_first(golden, query, best):
    hits = golden.search(query)
    assert hits, query
    assert hits[0].ref == best, [(h.ref, h.score) for h in hits]
    assert len(hits) == 1 or hits[0].score > hits[1].score
    assert hits[0].snippet


def test_search_respects_subject_filter_and_limit(golden, mixed):
    assert golden.search("integral", subject_id="finnes-ikke") == []
    assert all(h.ref.startswith("s2/") for h in golden.search("integral", subject_id="s2"))
    assert {h.ref.split("/")[0] for h in mixed.search("integral", limit=50)} == {"aaa", "bbb"}
    assert {h.ref.split("/")[0] for h in mixed.search("integral", subject_id="bbb", limit=50)} == {"bbb"}
    assert len(golden.search("integral", limit=2)) == 2


@pytest.mark.parametrize("query", ["", "   ", "og i er", "?!"])
def test_search_without_meaningful_tokens_is_empty(golden, query):
    assert golden.search(query) == []


def _plain_topic(title: str, intro: str) -> str:
    return (
        f"---\ntittel: {title}\nrekkefølge: 1\n---\n{intro}\n\n"
        "## Regler\n- **Regel**: $$x$$\n\n## Nøkkelpunkter\n- Husk.\n\n## Eksamensoppgaver\n\n## Øvingsoppgaver\n"
    )


@pytest.fixture
def scoring(tmp_path):
    """Titles and chapter share no 5-letter prefix with the queries, so only body words score."""
    c = "fag/okonomi"
    prefix_only = "Grensene, grenseverdien, grenseverdier, grensen, grensetilfeller, grenser."
    return CurriculumQueries(FileKnowledgeBase(write(tmp_path, {
        "fag/_fag.md": fag("Matematikk T", 1, "ja"),
        f"{c}/_kapittel.md": "---\ntittel: Økonomi\nrekkefølge: 1\n---\nKapittel.\n\n## Kompetansemål\n- regne\n",
        f"{c}/kostnad.md": _plain_topic("Kostnader", "Grensekostnad er hvor mye én enhet til koster."),
        # six words that only share the prefix "grens"; "grenser" sorts before "kostnad", so a tie loses
        f"{c}/grenser.md": _plain_topic("Kontinuitet", prefix_only),
        f"{c}/areal.md": _plain_topic("Areal", "Integrasjon gir arealet under en graf."),
    })))


def test_search_exact_body_word_outranks_many_prefix_only_words(scoring):
    hits = [(h.ref, h.score) for h in scoring.search("grensekostnad")]
    assert [r for r, _ in hits] == ["fag/okonomi/kostnad", "fag/okonomi/grenser"], hits
    assert hits[0][1] > hits[1][1], hits


def test_search_prefix_only_body_word_still_finds_the_topic(scoring):
    hits = scoring.search("integral")
    assert [h.ref for h in hits] == ["fag/okonomi/areal"]
    assert hits[0].score > 0 and "Integrasjon" in hits[0].snippet


# --- figure_html ---------------------------------------------------------------------------------


def test_figure_html_returns_known_figure(golden):
    html = golden.figure_html("s2", "integrasjon", "areal-under-graf")
    assert "<title>Areal under grafen</title>" in html


@pytest.mark.parametrize(
    "ids",
    [
        ("s2", "integrasjon", "../_kapittel"),
        ("s2", "integrasjon", "../../_fag"),
        ("s2", "integrasjon", ".."),
        ("s2", "integrasjon", "Areal-under-graf"),
        ("s2", "integrasjon", "areal-under-graf.html"),
        ("s2", "integrasjon", "finnes-ikke"),
        ("s2", "..", "areal-under-graf"),
        ("..", "s2", "areal-under-graf"),
        ("s2", "integrasjon/figurer", "areal-under-graf"),
    ],
)
def test_figure_html_refuses_non_slug_or_unknown_ids(golden, ids):
    assert golden.figure_html(*ids) is None


# --- resolve_rules: what a teacher ticked for a lesson -----------------------------------------


def _pick(subject="s2", chapter="integrasjon", topic="ubestemt-integral", rule="tilfellet-n-1", **extra):
    return {"subject_id": subject, "chapter_id": chapter, "topic_id": topic, "rule_id": rule, **extra}


def test_resolve_rules_snapshots_names_from_the_kb(golden):
    assert golden.resolve_rules([_pick(), _pick(topic="bestemt-integral-og-areal", rule="areal-mellom-to-grafer")]) == [
        {
            "subject_id": "s2", "chapter_id": "integrasjon", "topic_id": "ubestemt-integral", "rule_id": "tilfellet-n-1",
            "subject": "Matematikk S2", "chapter": "Integrasjon", "topic": "Antiderivert og ubestemt integral",
            "rule": "Tilfellet $n = -1$",
        },
        {
            "subject_id": "s2", "chapter_id": "integrasjon", "topic_id": "bestemt-integral-og-areal",
            "rule_id": "areal-mellom-to-grafer",
            "subject": "Matematikk S2", "chapter": "Integrasjon", "topic": "Bestemt integral og areal",
            "rule": "Areal mellom to grafer",
        },
    ]


def test_resolve_rules_ignores_names_sent_by_the_client(golden):
    (item,) = golden.resolve_rules([_pick(rule="potensregelen", rule_name="x", subject="s2", topic_title="<b>x</b>")])
    assert set(item) == {"subject_id", "chapter_id", "topic_id", "rule_id", "subject", "chapter", "topic", "rule"}
    (item,) = golden.resolve_rules([{**_pick(rule="potensregelen"), "rule": "<script>", "subject": "Hack"}])
    assert (item["rule"], item["subject"]) == ("Potensregelen", "Matematikk S2")


def test_resolve_rules_drops_duplicates_and_keeps_order(golden):
    a, b = _pick(rule="potensregelen"), _pick(rule="eksponentialfunksjoner")
    assert [r["rule_id"] for r in golden.resolve_rules([a, b, dict(a), b, a])] == ["potensregelen", "eksponentialfunksjoner"]


def test_resolve_rules_empty_list_is_empty(golden):
    assert golden.resolve_rules([]) == []


@pytest.mark.parametrize(
    "pick",
    [
        _pick(subject="s9"),
        _pick(chapter="derivasjon"),
        _pick(topic="finnes-ikke"),
        _pick(rule="finnes-ikke"),
        _pick(rule="Tilfellet $n = -1$"),  # the label, not the id
        _pick(topic="ubestemt-integral", rule="areal-mellom-to-grafer"),  # a real rule, but in another topic
        _pick(subject="../s2"),
    ],
)
def test_resolve_rules_unknown_pick_is_an_error(golden, pick):
    with pytest.raises(InvalidRulePick, match="finner ikke pensumvalget"):
        golden.resolve_rules([_pick(rule="potensregelen"), pick])


def test_resolve_rules_unpublished_subject_is_an_error(mixed):
    assert mixed.resolve_rules([_pick("aaa", "integrasjon", "areal", "regel")])[0]["subject"] == "Fag A"
    with pytest.raises(InvalidRulePick, match="finner ikke pensumvalget skjult/integrasjon/areal/regel"):
        mixed.resolve_rules([_pick("skjult", "integrasjon", "areal", "regel")])


@pytest.mark.parametrize("picks", [None, "s2/integrasjon", {"0": _pick()}, 7, (_pick(),)])
def test_resolve_rules_needs_a_list(golden, picks):
    with pytest.raises(InvalidRulePick, match="må være en liste"):
        golden.resolve_rules(picks)


@pytest.mark.parametrize(
    "bad",
    [
        "s2/integrasjon/ubestemt-integral/potensregelen",
        None,
        ["s2", "integrasjon", "ubestemt-integral", "potensregelen"],
        {k: v for k, v in _pick().items() if k != "rule_id"},
        _pick(rule=None),
        _pick(rule=1),
        _pick(topic=["ubestemt-integral"]),
    ],
)
def test_resolve_rules_bad_item_shape_is_an_error(golden, bad):
    with pytest.raises(InvalidRulePick, match="trenger subject_id, chapter_id, topic_id og rule_id"):
        golden.resolve_rules([_pick(), bad])


class _ExplodingKb:
    """A knowledge base that fails if it is read at all."""

    def subjects(self):
        raise AssertionError("the KB was read")

    def figure_html(self, *ids):
        raise AssertionError("the KB was read")


def test_resolve_rules_cap_is_checked_on_the_raw_list_before_any_work():
    q = CurriculumQueries(_ExplodingKb())
    for picks in ([_pick()] * (MAX_LESSON_RULES + 1), [object()] * (MAX_LESSON_RULES + 1)):
        with pytest.raises(InvalidRulePick, match=f"maks {MAX_LESSON_RULES} pensumvalg"):
            q.resolve_rules(picks)


def test_resolve_rules_cap_boundary(golden):
    assert MAX_LESSON_RULES == 50
    assert len(golden.resolve_rules([_pick()] * 50)) == 1  # 50 raw picks are fine, and dedupe to one
    with pytest.raises(InvalidRulePick, match="maks 50"):
        golden.resolve_rules([_pick()] * 51)  # 51 raw picks are rejected even though they are all the same

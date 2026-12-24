"""Public KB routes on a bare Flask app with only pensum_bp (app.py would start Firebase, Supabase and the prod DB)."""

from __future__ import annotations

import pytest
from flask import Flask

from pensum import container
from pensum.curriculum.queries import CurriculumQueries
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase
from pensum.tests.kb_builder import golden_root, valid_files, write
from server_routes.pensum import pensum_bp

BRIEF_KEYS = {"id", "name", "stage", "curriculum_code", "exam_code"}
TASK_SUMMARY_KEYS = {"id", "ref", "title", "kind", "level", "source", "preview_md", "part_count"}
TOPIC_KEYS = {"id", "ref", "title", "intro_md", "rules_md", "key_points_md", "rules", "tasks"}
SOURCE_KEYS = {"exam", "date", "part", "task", "points", "pdf_url", "pdf_page", "solution_url"}


def _client():
    app = Flask(__name__)
    app.register_blueprint(pensum_bp)
    return app.test_client()


@pytest.fixture
def client(monkeypatch):
    # the golden chapter only, so exact catalog/route assertions don't change as the real KB grows
    q = CurriculumQueries(FileKnowledgeBase(golden_root()))
    monkeypatch.setattr(container, "curriculum", lambda: q)
    return _client()


@pytest.fixture
def fixture_client(tmp_path, monkeypatch):
    files = {**valid_files("synlig", navn="Synlig fag"), **valid_files("skjult", navn="Skjult fag", publisert="nei")}
    q = CurriculumQueries(FileKnowledgeBase(write(tmp_path, files)))
    monkeypatch.setattr(container, "curriculum", lambda: q)
    return _client()


def _ok(resp):
    assert resp.status_code == 200, resp.get_data(as_text=True)[:300]
    assert resp.headers["Cache-Control"] == "public, max-age=300"
    return resp.get_json()


def test_catalog(client):
    body = _ok(client.get("/pensum/catalog"))
    assert set(body) == {"stages"}
    (vg3,) = [g for g in body["stages"] if g["stage"] == "VG3"]
    s2 = next(s for s in vg3["subjects"] if s["id"] == "s2")
    assert set(s2) == BRIEF_KEYS | {"chapters"}
    (chapter,) = s2["chapters"]
    assert set(chapter) == {"id", "title", "topics"}
    assert [t["id"] for t in chapter["topics"]] == ["ubestemt-integral", "bestemt-integral-og-areal", "integral-i-praksis"]
    assert all(set(t) == {"id", "title"} for t in chapter["topics"])


def test_catalog_hides_unpublished_and_empty_stages(fixture_client):
    body = _ok(fixture_client.get("/pensum/catalog"))
    assert [g["stage"] for g in body["stages"]] == ["VG3"]
    assert [s["id"] for s in body["stages"][0]["subjects"]] == ["synlig"]


def test_chapter(client):
    body = _ok(client.get("/pensum/kb/s2/integrasjon"))
    assert set(body) == {"subject", "chapter"}
    assert set(body["subject"]) == BRIEF_KEYS
    ch = body["chapter"]
    assert set(ch) == {"id", "ref", "title", "intro_md", "aims", "topics", "figures"}
    assert ch["ref"] == "s2/integrasjon" and len(ch["aims"]) == 3
    assert all(set(t) == TOPIC_KEYS for t in ch["topics"])
    tasks = [k for t in ch["topics"] for k in t["tasks"]]
    assert all(set(k) == TASK_SUMMARY_KEYS for k in tasks)
    exam = next(k for k in tasks if k["id"] == "eksamen-3")
    assert set(exam["source"]) == SOURCE_KEYS and exam["level"] is None and exam["part_count"] == 2
    practice = next(k for k in tasks if k["id"] == "oving-4")
    assert (practice["source"], practice["level"]) == (None, "vanskelig")
    assert ch["figures"] == [
        {
            "id": "areal-under-graf",
            "ref": "s2/integrasjon/figur/areal-under-graf",
            "title": "Areal under grafen",
            "html_path": "/pensum/figures/s2/integrasjon/areal-under-graf.html",
        }
    ]


def test_topic(client):
    body = _ok(client.get("/pensum/kb/s2/integrasjon/ubestemt-integral"))
    assert set(body) == {"subject", "chapter", "topic"}
    assert set(body["chapter"]) == {"id", "title", "aims", "figures"}
    assert set(body["topic"]) == TOPIC_KEYS
    assert body["topic"]["ref"] == "s2/integrasjon/ubestemt-integral"
    assert [k["id"] for k in body["topic"]["tasks"]] == ["eksamen-1", "oving-1", "oving-2"]


def test_topic_rules_carry_video_url(fixture_client, tmp_path):
    url = "https://youtu.be/AbC_-fGhIjK"
    path = tmp_path / "synlig/integrasjon/bestemt-integral.md"  # fixture_client's KB, parsed on the first request
    path.write_text(path.read_text().replace("rekkefølge: 1\n", f"rekkefølge: 1\nvideo-regel: {url}\n", 1))

    topic = _ok(fixture_client.get("/pensum/kb/synlig/integrasjon/bestemt-integral"))["topic"]
    assert topic["rules"] == [{"id": "regel", "label": "Regel", "video_url": url}]
    other = _ok(fixture_client.get("/pensum/kb/synlig/integrasjon/areal"))["topic"]
    assert other["rules"] == [{"id": "regel", "label": "Regel", "video_url": None}]  # sent as null, not left out
    # the chapter page (public accordion) builds its topics the same way
    chapter = _ok(fixture_client.get("/pensum/kb/synlig/integrasjon"))["chapter"]
    assert {t["id"]: t["rules"][0]["video_url"] for t in chapter["topics"]} == {"bestemt-integral": url, "areal": None}


def test_task(client):
    body = _ok(client.get("/pensum/kb/s2/integrasjon/ubestemt-integral/tasks/eksamen-1"))
    assert set(body) == {"subject", "chapter", "topic", "task"}
    assert set(body["chapter"]) == {"id", "title"} and set(body["topic"]) == {"id", "title"}
    task = body["task"]
    assert set(task) == TASK_SUMMARY_KEYS | {"parts", "siblings"}
    assert task["ref"] == "s2/integrasjon/ubestemt-integral/oppgave/eksamen-1"
    assert task["source"]["pdf_page"] == 12 and task["source"]["points"] == "4"
    assert [p["label"] for p in task["parts"]] == ["a)", "b)"]
    assert all(set(p) == {"label", "prompt_md", "hint_md", "solution_md"} for p in task["parts"])
    siblings = [k["id"] for k in task["siblings"]]
    assert "eksamen-1" not in siblings
    assert {"eksamen-2", "eksamen-3", "oving-1", "oving-5"} <= set(siblings)  # whole chapter, not just the topic


@pytest.mark.parametrize(
    "url",
    [
        "/pensum/kb/finnes-ikke/integrasjon",
        "/pensum/kb/s2/finnes-ikke",
        "/pensum/kb/s2/integrasjon/finnes-ikke",
        "/pensum/kb/s2/integrasjon/ubestemt-integral/tasks/finnes-ikke",
        "/pensum/kb/s2/integrasjon/bestemt-integral-og-areal/tasks/eksamen-1",  # task of another topic
        "/pensum/figures/s2/integrasjon/finnes-ikke.html",
    ],
)
def test_missing_items_are_json_404(client, url):
    resp = client.get(url)
    assert resp.status_code == 404
    assert "finnes ikke" in resp.get_json()["error"]


@pytest.mark.parametrize(
    "url",
    [
        "/pensum/kb/skjult/integrasjon",
        "/pensum/kb/skjult/integrasjon/areal",
        "/pensum/kb/skjult/integrasjon/bestemt-integral/tasks/eksamen-1",
        "/pensum/figures/skjult/integrasjon/graf.html",
    ],
)
def test_unpublished_subject_is_404(fixture_client, url):
    assert fixture_client.get(url).status_code == 404
    assert fixture_client.get(url.replace("skjult", "synlig")).status_code == 200


def test_figure_is_html_with_strict_csp(client):
    resp = client.get("/pensum/figures/s2/integrasjon/areal-under-graf.html")
    assert resp.status_code == 200
    assert resp.mimetype == "text/html"
    assert "<title>Areal under grafen</title>" in resp.get_data(as_text=True)
    csp = resp.headers["Content-Security-Policy"]
    directives = dict(d.strip().split(" ", 1) for d in csp.split(";"))
    assert directives["default-src"] == "'none'"
    assert directives["script-src"] == "'unsafe-inline'"
    assert directives["style-src"] == "'unsafe-inline'"
    assert directives["img-src"] == "data:"
    assert "connect-src" not in directives  # falls back to default-src 'none'
    # No external *sources*; only frame-ancestors may name origins (our own sites, which embed the figure).
    assert not any("http" in v for k, v in directives.items() if k != "frame-ancestors")
    assert directives["sandbox"] == "allow-scripts"
    assert set(directives["frame-ancestors"].split()) == {
        "https://enkellaering.no",
        "https://www.enkellaering.no",
        "https://new-enkellaering-v2.vercel.app",
        "http://localhost:3000",
    }
    assert resp.headers["Cache-Control"] == "public, max-age=300"


@pytest.mark.parametrize(
    "url",
    [
        "/pensum/figures/s2/integrasjon/...html",
        "/pensum/figures/s2/integrasjon/..%2F_kapittel.html",
        "/pensum/figures/s2/integrasjon/..%2F..%2F_fag.html",
        "/pensum/figures/s2/integrasjon/%2E%2E%2Ffigurer%2Fareal-under-graf.html",
        "/pensum/figures/s2/integrasjon/figurer/areal-under-graf.html",
        "/pensum/figures/s2/..%2Fs2/areal-under-graf.html",
        "/pensum/figures/..%2Fknowledge_base/integrasjon/areal-under-graf.html",
        "/pensum/figures/s2/integrasjon/%2Fetc%2Fpasswd.html",
    ],
)
def test_figure_path_traversal_is_404(client, url):
    resp = client.get(url)
    assert resp.status_code == 404
    body = resp.get_data(as_text=True)
    # nothing from the KB leaks: no figure, no frontmatter, no system file
    for leak in ("Areal under grafen", "tittel:", "navn:", "root:"):
        assert leak not in body
    assert "Content-Security-Policy" not in resp.headers


# --- answers and multiple choice never go public -------------------------------------------------

_SECRETS = ("hemmeligsvar", "0,0042", "flervalgstamme", "flervalgforklaring", "feilalternativ")
_PRIVATE_BLOCKS = {
    "##### Løsning\n$x^2 + C$\n": "##### Løsning\n$x^2 + C$\n\n##### Svar\nuttrykk: hemmeligsvar\nform: faktorisert\n",
    "##### Løsning\n$\\frac{1}{2}$\n": "##### Løsning\n$\\frac{1}{2}$\n\n##### Svar\ntall: 0,5 ± 0,0042\n",
    "- nivå: lett\n": "- nivå: lett\n- regel: regel\n",
}
_FLERVALG = "\n## Flervalg\n### flervalg-1\n- regel: regel\n\nflervalgstamme $x$?\n\n" + "".join(
    f"- [{'x' if i == 0 else ' '}] feilalternativ {i}\n  flervalgforklaring {i}.\n" for i in range(4)
)


@pytest.fixture
def private_kb(tmp_path, monkeypatch):
    files = valid_files("synlig", navn="Synlig fag")
    rel = "synlig/integrasjon/bestemt-integral.md"
    for old, new in _PRIVATE_BLOCKS.items():
        assert old in files[rel]
        files[rel] = files[rel].replace(old, new)
    files[rel] += _FLERVALG
    q = CurriculumQueries(FileKnowledgeBase(write(tmp_path, files)))
    t = q.topic("synlig", "integrasjon", "bestemt-integral")[2]
    assert t.mc_questions and t.task("oving-1").parts[0].answers and t.task("oving-1").rule_ids  # the blocks parsed
    monkeypatch.setattr(container, "curriculum", lambda: q)
    return q


def test_public_routes_never_send_answers_or_multiple_choice(private_kb):
    client = _client()
    for url in ("/pensum/catalog", "/pensum/kb/synlig/integrasjon", "/pensum/kb/synlig/integrasjon/bestemt-integral"):
        text = client.get(url).get_data(as_text=True)
        assert not [s for s in _SECRETS if s in text], url
    for task_id in ("eksamen-1", "oving-1"):
        resp = client.get(f"/pensum/kb/synlig/integrasjon/bestemt-integral/tasks/{task_id}")
        assert not [s for s in _SECRETS if s in resp.get_data(as_text=True)], task_id
        task = _ok(resp)["task"]
        # exactly today's JSON: no answers, rule_ids or anything added to the model later
        assert set(task) == TASK_SUMMARY_KEYS | {"parts", "siblings"}
        assert all(set(p) == {"label", "prompt_md", "hint_md", "solution_md"} for p in task["parts"])
        assert all(set(k) == TASK_SUMMARY_KEYS for k in task["siblings"])
    topic = _ok(client.get("/pensum/kb/synlig/integrasjon/bestemt-integral"))["topic"]
    assert set(topic) == TOPIC_KEYS


def test_read_doc_and_search_never_see_answers_or_multiple_choice(private_kb):
    doc = private_kb.read("synlig/integrasjon/bestemt-integral")
    assert "## Øvingsoppgaver" in doc and "$x^2 + C$" in doc  # the solution itself stays
    assert not [s for s in (*_SECRETS, "Svar", "Flervalg") if s in doc]
    for secret in _SECRETS:
        assert private_kb.search(secret) == [], secret

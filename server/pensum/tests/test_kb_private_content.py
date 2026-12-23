"""`##### Svar` and `## Flervalg` never reach the public Pensumhjelp routes, read_doc or search, for every topic.

The secrets are read from the raw markdown (not from the parser), so a parser or stripper slip shows up here.
"""

from __future__ import annotations

import pytest
from flask import Flask

from pensum import container
from pensum.container import KB_ROOT
from pensum.curriculum.queries import CurriculumQueries
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase, split_by_heading, split_frontmatter
from pensum.tests.kb_builder import valid_files, write
from server_routes.pensum import pensum_bp

TOPIC_KEYS = {"id", "ref", "title", "intro_md", "rules_md", "key_points_md", "rules", "tasks"}
TASK_SUMMARY_KEYS = {"id", "ref", "title", "kind", "level", "source", "preview_md", "part_count"}
PART_KEYS = {"label", "prompt_md", "hint_md", "solution_md"}
MARKERS = ("##### Svar", "## Flervalg")


def _private_lines(raw: str) -> set[str]:
    """Lines only a Svar block or the Flervalg section holds: Svar lines, option lines, explanations, question ids."""
    _, body = split_frontmatter(KB_ROOT, raw)
    out: set[str] = set()
    inside = False
    for line in body.splitlines():
        if line.startswith("#"):
            inside = line.strip() == "##### Svar"
        elif inside and line.strip() and line.strip() != "tekst":  # "tekst" alone is too common to be a secret
            out.add(line.strip())
    flervalg = dict(split_by_heading(body, 2)[1]).get("Flervalg")
    if flervalg:
        for heading, question in split_by_heading(flervalg, 3)[1]:
            out.add(f"### {heading}")
            for line in question.splitlines():
                s = line.strip()
                if s.startswith(("- [x]", "- [ ]")) or (line.startswith("  ") and len(s) >= 25):
                    out.add(s)
    return out


def _strings(value) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in _strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in _strings(v)]
    return []


def _leaks(texts: list[str], secrets: set[str]) -> list[str]:
    lines = {line.strip() for t in texts for line in t.splitlines()}
    return sorted(secrets & lines) + [m for m in MARKERS if m in lines]


@pytest.fixture(scope="module")
def real():
    q = CurriculumQueries(FileKnowledgeBase(KB_ROOT))
    secrets = {}
    for s in q.catalog():
        for c in s.chapters:
            for t in c.topics:
                path = KB_ROOT / s.id / c.id / f"{t.id}.md"
                secrets[(s.id, c.id, t.id)] = _private_lines(path.read_text(encoding="utf-8"))
    # not vacuous: the content pilot (and the 1T batches) have Svar and Flervalg
    assert sum(bool(v) for v in secrets.values()) >= 1
    return q, secrets


def _client(monkeypatch, q):
    monkeypatch.setattr(container, "curriculum", lambda: q)
    app = Flask(__name__)
    app.register_blueprint(pensum_bp)
    return app.test_client()


def _get(client, url):
    resp = client.get(url)
    assert resp.status_code == 200, url
    return resp.get_json()


def test_public_routes_never_send_svar_or_flervalg_for_any_topic(real, monkeypatch):
    q, secrets = real
    client = _client(monkeypatch, q)
    every_secret = set().union(*secrets.values())
    problems = _leaks(_strings(_get(client, "/pensum/catalog")), every_secret)
    tasks_seen = 0
    for (s, c, t), private in secrets.items():
        chapter_secrets = set().union(*(v for (s2, c2, _), v in secrets.items() if (s2, c2) == (s, c)))
        problems += [f"{s}/{c}: {x}" for x in _leaks(_strings(_get(client, f"/pensum/kb/{s}/{c}")), chapter_secrets)]
        topic = _get(client, f"/pensum/kb/{s}/{c}/{t}")["topic"]
        if set(topic) != TOPIC_KEYS:
            problems.append(f"{s}/{c}/{t}: topic keys {sorted(set(topic) ^ TOPIC_KEYS)}")
        problems += [f"{s}/{c}/{t}: {x}" for x in _leaks(_strings(topic), private)]
        for summary in topic["tasks"]:
            task = _get(client, f"/pensum/kb/{s}/{c}/{t}/tasks/{summary['id']}")["task"]
            tasks_seen += 1
            if set(task) != TASK_SUMMARY_KEYS | {"parts", "siblings"} or any(set(p) != PART_KEYS for p in task["parts"]):
                problems.append(f"{s}/{c}/{t}/{summary['id']}: extra fields in the public task JSON")
            problems += [f"{s}/{c}/{t}/{summary['id']}: {x}" for x in _leaks(_strings(task), chapter_secrets)]
    expected = sum(len(q.topic(*key)[2].tasks) for key in secrets)
    assert tasks_seen == expected > 0  # every task of every published topic was fetched
    assert not problems, "\n".join(problems[:40])


def test_read_doc_and_search_never_see_svar_or_flervalg_for_any_topic(real):
    q, secrets = real
    problems = []
    for (s, c, t), private in secrets.items():
        for ref in (f"{s}/{c}/{t}", f"{s}/{c}"):
            problems += [f"read {ref}: {x}" for x in _leaks([q.read(ref)], private)]
        for line in sorted(private)[:5]:  # search for the secret itself; a hit must not quote it
            problems += [f"search {line!r} -> {h.ref}" for h in q.search(line, limit=10) if h.snippet.strip() in private]
    for key in (k for k, v in secrets.items() if v):
        problems += [f"body_md {key}: {m}" for m in MARKERS if m in q.topic(*key)[2].body_md]
    assert not problems, "\n".join(problems[:40])


# --- the stripper must agree with the parser on what the Flervalg section is ------------------------------------


FENCED_FLERVALG = (
    "\n## Flervalg\n### flervalg-1\n- regel: regel\n\nHva skriver programmet?\n\n```python\n# kommentar\nprint(2)\n```\n\n"
    "- [x] HEMMELIG-RIKTIG\n  Forklaring som ikke skal til AI-en.\n"
    "- [ ] to\n  Forklaring to.\n- [ ] tre\n  Forklaring tre.\n- [ ] fire\n  Forklaring fire.\n"
)


def test_flervalg_with_a_code_comment_is_still_stripped(tmp_path):
    """A Python comment at column 0 in a fenced block is not a heading for the parser, so it must not end the
    stripped Flervalg section either (it did: the correct option and its explanation reached read_doc)."""
    files = valid_files()
    files["fag/integrasjon/bestemt-integral.md"] += FENCED_FLERVALG
    q = CurriculumQueries(FileKnowledgeBase(write(tmp_path, files)))
    t = q.topic("fag", "integrasjon", "bestemt-integral")[2]
    assert "# kommentar" in t.mc_questions[0].stem_md  # the parser keeps the comment inside the question
    doc = q.read("fag/integrasjon/bestemt-integral")
    assert "HEMMELIG-RIKTIG" not in doc and "Forklaring som ikke skal til AI-en." not in doc
    assert q.search("HEMMELIG-RIKTIG") == []

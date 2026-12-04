"""The new-lesson emails list what the lesson covered (`pensum`). resend.Emails.send is a recorder: nothing is sent.

conftest blanks RESEND_API_KEY before server_routes.email is imported, so even a missed stub could not send.
"""

from __future__ import annotations

import re

import pytest
import resend
from flask import Flask

from pensum.container import KB_ROOT
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase
from server_routes import email as mail

HEADING = "Dette jobbet dere med i timen:"


def _item(rule, topic="Integrasjonsmetoder", chapter="Integrasjon"):
    return {"subject_id": "r2", "chapter_id": "integrasjon", "topic_id": "t", "rule_id": "r",
            "subject": "Matematikk R2", "chapter": chapter, "topic": topic, "rule": rule}


ITEMS = [
    _item("Delvis integrasjon"),
    _item("Substitusjon"),
    _item(r"Typen $\frac{0}{0}$", topic="Grenseverdier", chapter="Grenser"),
    _item("<script>alert(1)</script>", topic="<b>Tema</b>", chapter="A & B"),
]


@pytest.fixture
def sent(monkeypatch):
    out: list[dict] = []
    monkeypatch.setattr(resend.Emails, "send", lambda params: out.append(params) or {"id": "test"})
    return out


CLASS = {"class_id": "c1", "started_at": "2026-12-03T15:00:00Z", "ended_at": "2026-12-03T16:30:00Z", "comment": "Bra"}
STUDENT = {"firstname_student": "Ola", "lastname_student": "Elev", "firstname_parent": "Kari",
           "email_parent": "parent@example.invalid"}
TEACHER = {"firstname": "Tina", "lastname": "Lærer", "email": "teacher@example.invalid"}


def _send(pensum):
    mail.send_email_for_new_class(classes=[CLASS], students=[STUDENT], teacher=TEACHER, groupclass=False,
                                  number_of_students=1, pensum=pensum)


def _by_recipient(sent):
    return {p["to"]: p["html"] for p in sent}


# --- the block ---------------------------------------------------------------------------------


def test_block_groups_rules_by_chapter_and_topic():
    html = mail._pensum_email_html(ITEMS[:3])
    assert html.count("<li>") == 2
    assert "<li><strong>Integrasjon › Integrasjonsmetoder:</strong> Delvis integrasjon, Substitusjon</li>" in html
    assert "<li><strong>Grenser › Grenseverdier:</strong> Typen 0 delt på 0</li>" in html
    assert HEADING in html


def test_block_escapes_every_value():
    html = mail._pensum_email_html(ITEMS[3:])
    assert "<script>" not in html and "<b>Tema" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    assert "A &amp; B › &lt;b&gt;Tema&lt;/b&gt;:" in html


@pytest.mark.parametrize("items", [None, [], [{}], [{"chapter": "X", "topic": "Y"}], ["Delvis integrasjon"], [None]])
def test_block_is_empty_when_nothing_usable_was_ticked(items):
    assert mail._pensum_email_html(items) == ""


# --- both mails ------------------------------------------------------------------------------------


def test_parent_and_teacher_mails_list_the_items_escaped(sent):
    _send(ITEMS)
    html = _by_recipient(sent)
    assert set(html) == {"parent@example.invalid", "teacher@example.invalid"}
    for to, body in html.items():
        assert HEADING in body, to
        assert "Integrasjon › Integrasjonsmetoder:</strong> Delvis integrasjon, Substitusjon" in body, to
        assert "Typen 0 delt på 0" in body and "frac" not in body, to
        assert "&lt;script&gt;" in body and "<script>" not in body, to


@pytest.mark.parametrize("pensum", [None, []], ids=["none", "empty"])
def test_no_items_no_block(sent, pensum):
    _send(pensum)
    html = _by_recipient(sent)
    assert len(html) == 2
    assert not any(HEADING in body for body in html.values())


# --- the Cloud Tasks handler ------------------------------------------------------------------


def _run_task(payload):
    # call the handler under its OIDC check: the check itself is not what this tests
    app = Flask(__name__)
    with app.test_request_context("/tasks/send-class-email", method="POST", json=payload):
        return mail.send_class_email_task.__wrapped__()


OLD_PAYLOAD = {"classes": [CLASS], "students": [STUDENT], "teacher": TEACHER, "groupclass": False, "number_of_students": 1}


def test_task_queued_before_pensum_existed_still_sends(sent):
    assert _run_task(OLD_PAYLOAD) == ("OK", 200)
    html = _by_recipient(sent)
    assert len(html) == 2 and not any(HEADING in body for body in html.values())


def test_task_with_null_pensum_still_sends(sent):
    assert _run_task({**OLD_PAYLOAD, "pensum": None}) == ("OK", 200)
    assert len(sent) == 2


def test_task_with_pensum_lists_it_in_both_mails(sent):
    assert _run_task({**OLD_PAYLOAD, "pensum": ITEMS[:2]}) == ("OK", 200)
    html = _by_recipient(sent)
    assert len(html) == 2
    assert all("Delvis integrasjon, Substitusjon" in body for body in html.values())


def test_task_handler_is_still_behind_the_oidc_check():
    app = Flask(__name__)
    app.register_blueprint(mail.mail_bp)
    assert app.test_client().post("/tasks/send-class-email", json=OLD_PAYLOAD).status_code == 401


# --- math in rule names -------------------------------------------------------------------------


@pytest.mark.parametrize(
    "label, text",
    [
        ("Delvis integrasjon", "Delvis integrasjon"),
        ("Tilfellet $n = -1$", "Tilfellet n = -1"),
        (r"Typen $\frac{0}{0}$", "Typen 0 delt på 0"),
        (r"Horisontal asymptote for $\frac{ax + b}{cx + d}$", "Horisontal asymptote for (ax + b) delt på (cx + d)"),
        (r"Når $x \to \infty$", "Når x → ∞"),
        ("Tangenten i $(a, f(a))$", "Tangenten i (a, f(a))"),
        (r"$x \geq 0$ og $y \neq 2$", "x ≥ 0 og y ≠ 2"),
        ("Målestokk 1 : $k$", "Målestokk 1 : k"),
    ],
)
def test_latex_to_text(label, text):
    assert mail._latex_to_text(label) == text


def _kb_rule_labels():
    return sorted({r.label_md for s in FileKnowledgeBase(KB_ROOT).subjects()
                   for c in s.chapters for t in c.topics for r in t.rules})


def _email_text_problems(label: str) -> list[str]:
    text = mail._latex_to_text(label)
    problems = []
    # Math must never turn into a slash or show raw LaTeX. A unit in plain text ("Fra km/h til m/s") is not a
    # fraction and stays as written.
    plain_slashes = re.sub(r"\$[^$]+\$", "", label).count("/")
    if re.search(r"[$\\{}^_⁄÷]|\d\s*/\s*\d", text) or text.count("/") != plain_slashes:
        problems.append(f"{label!r} -> {text!r}")
    # _latex_to_text only handles \frac{a}{b} without nested braces; anything else would come out garbled
    if label.count(r"\frac") != len(mail._FRAC.findall(label)):
        problems.append(f"{label!r}: \\frac the email can't write as 'a delt på b'")
    # it deletes commands it doesn't know, so $\sqrt{x}$ would read "x" in the email
    unknown = set(re.findall(r"\\[A-Za-z]+", label)) - {r"\frac", *mail._LATEX_SYMBOLS}
    if unknown:
        problems.append(f"{label!r}: the email can't write {sorted(unknown)}")
    return problems


def test_email_text_check_catches_bad_labels():
    # guards the checker itself, so a regex change can't make the real check pass vacuously
    assert _email_text_problems("Fra km/h til m/s") == []
    assert _email_text_problems(r"Typen $\frac{0}{0}$") == []
    for bad in ("$a/b$", r"$\frac{x^{2}}{2}$", "$a_n$", "$x^2$", r"$\sqrt{x}$", "1/2-regelen"):
        assert _email_text_problems(bad), bad


def test_every_real_rule_name_becomes_clean_email_text():
    problems = [p for label in _kb_rule_labels() for p in _email_text_problems(label)]
    assert not problems, "\n".join(problems)

"""HTTP adapter for Pensumhjelp. Thin: parse the request, call the pensum package, map results to JSON."""

from __future__ import annotations

import logging
import re
from dataclasses import asdict

from flask import Blueprint, Response, jsonify, request

from pensum import container
from pensum.curriculum.model import STAGES, Chapter, Subject, Task, TaskPart, Topic
from pensum.tutoring.domain.chat import (
    AssistantUnavailable,
    Chat,
    ChatNotFound,
    ChatSummary,
    InvalidMessage,
    Message,
    NotAllowed,
    NotChatOwner,
    QuotaExceeded,
    SharingNotAllowed,
    TutoringError,
)
from server_routes.config import token_required

pensum_bp = Blueprint("pensum", __name__, url_prefix="/pensum")

_PUBLIC_CACHE = "public, max-age=300"
_FRAME_ORIGINS = "https://enkellaering.no https://www.enkellaering.no https://new-enkellaering-v2.vercel.app http://localhost:3000"
# Figures are self-contained HTML shown in an iframe on our own pages; block every external request.
_FIGURE_CSP = (
    "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; "
    f"sandbox allow-scripts; frame-ancestors {_FRAME_ORIGINS}"
)
_SHARE_TOKEN = re.compile(r"^[A-Za-z0-9_-]{16,64}\Z")

# Domain errors → HTTP. A chat that isn't yours is reported as missing, so ids can't be probed.
_ERRORS: dict[type, tuple[int, str]] = {
    NotAllowed: (403, "Pensumhjelp er bare for aktive lærere og elever."),
    ChatNotFound: (404, "Chatten finnes ikke."),
    NotChatOwner: (404, "Chatten finnes ikke."),
    SharingNotAllowed: (403, "Bare lærere kan dele chatter."),
    InvalidMessage: (400, "Ugyldig melding."),
    QuotaExceeded: (429, "Du har nådd grensen for antall spørsmål."),
    AssistantUnavailable: (503, "Pensumhjelp kunne ikke svare akkurat nå. Prøv igjen om litt."),
}


# --- serializers -----------------------------------------------------------------------


def _subject_brief(s: Subject) -> dict:
    return {
        "id": s.id,
        "name": s.name,
        "stage": s.stage,
        "curriculum_code": s.curriculum_code,
        "exam_code": s.exam_code,
    }


def _task_summary(s: Subject, c: Chapter, t: Topic, k: Task) -> dict:
    return {
        "id": k.id,
        "ref": f"{s.id}/{c.id}/{t.id}/oppgave/{k.id}",
        "title": k.title,
        "kind": k.kind,
        "level": k.level,
        "source": asdict(k.source) if k.source else None,
        "preview_md": k.parts[0].prompt_md,
        "part_count": len(k.parts),
    }


def _part(p: TaskPart) -> dict:
    # explicit fields, not asdict: `answers` (and anything added to TaskPart later) must not go public
    return {"label": p.label, "prompt_md": p.prompt_md, "hint_md": p.hint_md, "solution_md": p.solution_md}


def _topic(s: Subject, c: Chapter, t: Topic) -> dict:
    return {
        "id": t.id,
        "ref": f"{s.id}/{c.id}/{t.id}",
        "title": t.title,
        "intro_md": t.intro_md,
        "rules_md": t.rules_md,
        "key_points_md": t.key_points_md,
        "rules": [{"id": r.id, "label": r.label_md, "video_url": r.video_url} for r in t.rules],
        "tasks": [_task_summary(s, c, t, k) for k in t.tasks],
    }


def _figures(s: Subject, c: Chapter) -> list[dict]:
    return [
        {
            "id": f.id,
            "ref": f"{s.id}/{c.id}/figur/{f.id}",
            "title": f.title,
            "html_path": f"/pensum/figures/{s.id}/{c.id}/{f.id}.html",
        }
        for f in c.figures
    ]


def _public(payload: dict, status: int = 200):
    resp = jsonify(payload)
    resp.status_code = status
    resp.headers["Cache-Control"] = _PUBLIC_CACHE
    return resp


def _not_found(what: str):
    return jsonify({"error": f"{what} finnes ikke"}), 404


def _queries():
    try:
        return container.curriculum()
    except Exception:  # a broken KB file must not take down other routes
        logging.exception("Pensum knowledge base failed to load")
        raise


# --- public knowledge base routes ---------------------------------------------------------


@pensum_bp.route("/catalog", methods=["GET"])
def catalog():
    subjects = _queries().catalog()
    stages = []
    for stage in STAGES:
        group = [s for s in subjects if s.stage == stage]
        if group:
            stages.append(
                {
                    "stage": stage,
                    "subjects": [
                        {
                            **_subject_brief(s),
                            "chapters": [
                                {"id": c.id, "title": c.title, "topics": [{"id": t.id, "title": t.title} for t in c.topics]}
                                for c in s.chapters
                            ],
                        }
                        for s in group
                    ],
                }
            )
    return _public({"stages": stages})


@pensum_bp.route("/kb/<subject_id>/<chapter_id>", methods=["GET"])
def chapter(subject_id: str, chapter_id: str):
    found = _queries().chapter(subject_id, chapter_id)
    if not found:
        return _not_found("Kapittelet")
    s, c = found
    return _public(
        {
            "subject": _subject_brief(s),
            "chapter": {
                "id": c.id,
                "ref": f"{s.id}/{c.id}",
                "title": c.title,
                "intro_md": c.intro_md,
                "aims": list(c.aims),
                "topics": [_topic(s, c, t) for t in c.topics],
                "figures": _figures(s, c),
            },
        }
    )


@pensum_bp.route("/kb/<subject_id>/<chapter_id>/<topic_id>", methods=["GET"])
def topic(subject_id: str, chapter_id: str, topic_id: str):
    found = _queries().topic(subject_id, chapter_id, topic_id)
    if not found:
        return _not_found("Temaet")
    s, c, t = found
    return _public(
        {
            "subject": _subject_brief(s),
            "chapter": {"id": c.id, "title": c.title, "aims": list(c.aims), "figures": _figures(s, c)},
            "topic": _topic(s, c, t),
        }
    )


@pensum_bp.route("/kb/<subject_id>/<chapter_id>/<topic_id>/tasks/<task_id>", methods=["GET"])
def task(subject_id: str, chapter_id: str, topic_id: str, task_id: str):
    found = _queries().task(subject_id, chapter_id, topic_id, task_id)
    if not found:
        return _not_found("Oppgaven")
    s, c, t, k = found
    return _public(
        {
            "subject": _subject_brief(s),
            "chapter": {"id": c.id, "title": c.title},
            "topic": {"id": t.id, "title": t.title},
            "task": {
                **_task_summary(s, c, t, k),
                "parts": [_part(p) for p in k.parts],
                "siblings": [_task_summary(s, c, t2, k2) for t2 in c.topics for k2 in t2.tasks if k2.id != k.id],
            },
        }
    )


@pensum_bp.route("/figures/<subject_id>/<chapter_id>/<figure_id>.html", methods=["GET"])
def figure_html(subject_id: str, chapter_id: str, figure_id: str):
    html = _queries().figure_html(subject_id, chapter_id, figure_id)
    if html is None:
        return _not_found("Figuren")
    resp = Response(html, mimetype="text/html")
    resp.headers["Content-Security-Policy"] = _FIGURE_CSP
    resp.headers["Cache-Control"] = _PUBLIC_CACHE
    return resp


# --- chats (login required) --------------------------------------------------------------


@pensum_bp.errorhandler(TutoringError)
def _tutoring_error(e: TutoringError):
    status, default = _ERRORS.get(type(e), (400, "Noe gikk galt."))
    message = str(e) if isinstance(e, (InvalidMessage, QuotaExceeded, AssistantUnavailable)) and str(e) else default
    return jsonify({"error": message}), status


def _message(m: Message) -> dict:
    return {
        "id": m.id,
        "role": m.role.value,
        "content_md": m.content_md,
        "created_at": m.created_at.isoformat(),
        "attachments": [asdict(a) for a in m.attachments],
    }


def _summary(c: ChatSummary) -> dict:
    return {
        "id": c.id,
        "title": c.title,
        "subject_id": c.subject_id,
        "chapter_id": c.chapter_id,
        "updated_at": c.updated_at.isoformat(),
        "shared": c.shared,
    }


def _chat(c: Chat) -> dict:
    return {
        **_summary(c.summary()),
        "created_at": c.created_at.isoformat(),
        "copied_from_chat_id": c.copied_from_chat_id,
        "share_path": f"/pensum/delt/{c.share_token}" if c.share_token else None,
        "messages": [_message(m) for m in c.messages],
    }


def _body() -> dict:
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


def _private(payload, status: int = 200):
    resp = jsonify(payload)
    resp.status_code = status
    resp.headers["Cache-Control"] = "no-store"
    return resp


@pensum_bp.route("/chats", methods=["GET"])
@token_required
def list_chats(user_id):
    summaries = container.chats().list_chats(user_id, request.args.get("subject"), request.args.get("chapter"))
    return _private({"chats": [_summary(c) for c in summaries]})


@pensum_bp.route("/chats", methods=["POST"])
@token_required
def start_chat(user_id):
    body = _body()
    subject_id, chapter_id = str(body.get("subject_id", "")), str(body.get("chapter_id", ""))
    if not subject_id or not chapter_id:
        return jsonify({"error": "subject_id og chapter_id må fylles ut."}), 400
    chat = container.chats().start_chat(user_id, subject_id, chapter_id)
    return _private({"chat": _chat(chat)}, 201)


@pensum_bp.route("/chats/<uuid:chat_id>", methods=["GET"])
@token_required
def get_chat(user_id, chat_id):
    return _private({"chat": _chat(container.chats().get_chat(user_id, str(chat_id)))})


@pensum_bp.route("/chats/<uuid:chat_id>", methods=["DELETE"])
@token_required
def delete_chat(user_id, chat_id):
    container.chats().delete_chat(user_id, str(chat_id))
    return "", 204


@pensum_bp.route("/chats/<uuid:chat_id>/messages", methods=["POST"])
@token_required
def send_message(user_id, chat_id):
    content = _body().get("content", "")
    answer = container.chats().send_message(user_id, str(chat_id), content if isinstance(content, str) else "")
    return _private({"message": _message(answer)}, 201)


@pensum_bp.route("/chats/<uuid:chat_id>/share", methods=["POST"])
@token_required
def share_chat(user_id, chat_id):
    token = container.chats().share_chat(user_id, str(chat_id))
    return _private({"share_path": f"/pensum/delt/{token}"})


@pensum_bp.route("/chats/<uuid:chat_id>/share", methods=["DELETE"])
@token_required
def unshare_chat(user_id, chat_id):
    container.chats().unshare_chat(user_id, str(chat_id))
    return "", 204


# --- shared chats (public, but never cached or indexed: the owner can revoke the link) --------


@pensum_bp.route("/shared/<token>", methods=["GET"])
def shared_chat(token: str):
    if not _SHARE_TOKEN.match(token):
        raise ChatNotFound()
    view = container.chats().get_shared(token)
    resp = _private(
        {
            "chat": {
                "title": view.title,
                "subject_id": view.subject_id,
                "chapter_id": view.chapter_id,
                "shared_by_role": view.shared_by_role.value,
                "messages": [_message(m) for m in view.messages],
            }
        }
    )
    resp.headers["X-Robots-Tag"] = "noindex"
    return resp


@pensum_bp.route("/shared/<token>/copy", methods=["POST"])
@token_required
def copy_shared_chat(user_id, token: str):
    if not _SHARE_TOKEN.match(token):
        raise ChatNotFound()
    chat = container.chats().copy_shared(user_id, token)
    return _private({"chat": _chat(chat)}, 201)

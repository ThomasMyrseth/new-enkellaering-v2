"""Enkel Læring Kurs practice routes: catalog, course, lesson, answers, self-ratings, lesson steps and progress.

Thin HTTP adapter over pensum/practice (container.practice()). Every route needs a learner token
(@learner_required) and sends Cache-Control: no-store. pending_parent learners may read but not answer.
Contract: docs/kurs-api-contract.md. Signed-out visitors use the public /pensum routes instead.
"""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from pensum import container
from pensum.practice.application.use_cases import PracticeError
from server_routes.config import learner_required

kurs_practice_bp = Blueprint("kurs_practice", __name__, url_prefix="/kurs")


@kurs_practice_bp.after_request
def _no_store(response):
    response.headers["Cache-Control"] = "no-store"
    return response


@kurs_practice_bp.errorhandler(PracticeError)
def _practice_error(e: PracticeError):
    body = {"error": e.message}
    if e.code:
        body["code"] = e.code
    return jsonify(body), e.status


@kurs_practice_bp.get("/catalog")
@learner_required
def catalog(user_id):
    return jsonify(container.practice().catalog(user_id))


@kurs_practice_bp.get("/progress")
@learner_required
def progress(user_id):
    return jsonify(container.practice().progress(user_id))


@kurs_practice_bp.post("/answer")
@learner_required
def answer(user_id):
    return jsonify(container.practice().answer(user_id, request.get_json(silent=True)))


@kurs_practice_bp.post("/self-rating")
@learner_required
def self_rating(user_id):
    container.practice().rate_self(user_id, request.get_json(silent=True))
    return "", 204


@kurs_practice_bp.post("/step")
@learner_required
def step(user_id):
    container.practice().record_step(user_id, request.get_json(silent=True))
    return "", 204


# Static routes above and in kurs.py (/kurs/me, /kurs/children, …) win over these converters in Werkzeug.
@kurs_practice_bp.get("/<subject_id>")
@learner_required
def course(user_id, subject_id):
    return jsonify(container.practice().course(user_id, subject_id))


@kurs_practice_bp.get("/<subject_id>/<chapter_id>/<topic_id>")
@learner_required
def lesson(user_id, subject_id, chapter_id, topic_id):
    return jsonify(container.practice().lesson(user_id, subject_id, chapter_id, topic_id))

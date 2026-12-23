"""Enkel Læring Kurs accounts: signup, parent email links, profile, and progress for parents and tutors.

Spec: docs/superpowers/specs/2026-12-23-kurs-design.md (§1 Accounts, as revised after the critic review).
Learner tokens carry kind="learner" and only work on @learner_required routes; parents and tutors use @token_required.
"""

from __future__ import annotations

import hashlib
import hmac
import html
import logging
import re
import secrets
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from firebase_admin import auth
from flask import Blueprint, jsonify, request
from sqlalchemy import bindparam, exists, func, or_, select, update
from sqlalchemy.exc import IntegrityError

from db.gets import is_admin
from db.models import KursAttempt, KursEmailLog, KursToken, Learner, Student, Teacher, TeacherStudent
from db.session import get_session
from pensum import container
from server_routes import config
from server_routes.config import LEARNER_KIND, generate_token, learner_required, token_required
from server_routes.email import send_kurs_email

kurs_bp = Blueprint("kurs", __name__, url_prefix="/kurs")

SELF_CONSENT_AGE = 14  # birth_year <= year - 14: nobody under 13 consents for themselves
SELF_MANAGED_AGE = 18
PENDING_DAYS = 14  # pending_parent accounts are deleted after this
TOKEN_DAYS = {"parent_consent": 14, "parent_link": 14, "parent_info": 30}
# Every signup with a parent sends exactly one email, so these cap emails. Counted from kurs_email_log (no FK, so
# deleting the account doesn't reset them), so the caps hold across Cloud Run instances.
SIGNUP_EMAILS_PER_IP_HOURLY = 5
SIGNUP_EMAILS_HOURLY_CAP = 100
SIGNUP_EMAILS_PER_RECIPIENT_DAILY = 3
SITE_URL = "https://enkellaering.no"

_TOKEN_RE = re.compile(r"^[A-Za-z0-9_-]{20,100}\Z")
# A bare address only: no display names, <>, commas or quotes, so what we hash and cap is what Resend sends to.
_EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+'-]{1,64}@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\Z")
KURS_EMAIL_LOCK = 0x6B757273  # pg advisory lock key («kurs») that serialises the email-cap check and insert
_SUBJECT_RE = re.compile(r"^[a-z0-9-]{1,20}\Z")
PATCHABLE = {"firstname_student", "lastname_student", "phone_student", "school_year", "subjects", "phone_parent"}


@kurs_bp.after_request
def _no_store(response):
    response.headers["Cache-Control"] = "no-store"
    return response


class _Invalid(ValueError):
    pass


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _this_year() -> int:
    return datetime.now(ZoneInfo("Europe/Oslo")).year


def _hash(raw: str) -> str:
    return hashlib.sha256(raw.encode()).hexdigest()


def _client_ip() -> str:
    # shortcut: trusts the last X-Forwarded-For hop (the one Cloud Run's front end adds); revisit behind another proxy.
    forwarded = request.headers.get("X-Forwarded-For", "")
    return forwarded.split(",")[-1].strip() if forwarded else (request.remote_addr or "")


def _recipient_hash(email: str) -> str:
    """One inbox, one hash: lowercase, `name+tag@` counts as `name@`, and Gmail ignores dots and googlemail.com.
    Only for counting; the email still goes to the address as typed."""
    local, _, domain = email.strip().lower().rpartition("@")
    local = local.split("+", 1)[0]
    if domain in ("gmail.com", "googlemail.com"):
        local, domain = local.replace(".", ""), "gmail.com"
    return hmac.new(config.SECRET_KEY.encode(), f"{local}@{domain}".encode(), hashlib.sha256).hexdigest()


def _ip_hash() -> str:
    return hmac.new(config.SECRET_KEY.encode(), _client_ip().encode(), hashlib.sha256).hexdigest()


def _text(data: dict, key: str, *, required: bool = True, max_len: int = 100) -> str | None:
    value = data.get(key)
    if value is None or (isinstance(value, str) and not value.strip()):
        if required:
            raise _Invalid(key)
        return None
    if not isinstance(value, str) or len(value.strip()) > max_len:
        raise _Invalid(key)
    return value.strip()


def _subjects(value) -> list[str]:
    if not isinstance(value, list) or not 1 <= len(value) <= 13:
        raise _Invalid("subjects")
    if not all(isinstance(s, str) and _SUBJECT_RE.match(s) for s in value):
        raise _Invalid("subjects")
    return list(dict.fromkeys(value))


def _invalid(field: str):
    return jsonify({"error": "Ugyldig eller manglende felt.", "field": field}), 400


def _verify_firebase(data: dict) -> dict | None:
    try:
        return auth.verify_id_token(data.get("id_token"))
    except (ValueError, auth.InvalidIdTokenError):
        return None


def _family_by_email(session, email: str | None) -> Student | None:
    if not email:
        return None
    return session.scalars(
        select(Student).where(func.lower(Student.email_parent) == email.lower()).order_by(Student.created_at).limit(1)
    ).first()


def account_kinds(email: str | None, uid: str, is_parent: bool) -> list[str]:
    """Account kinds for /login, in routing priority: teacher > parent > learner."""
    session = get_session()
    kinds = []
    if email and session.scalar(select(exists().where(Teacher.email == email))):
        kinds.append("teacher")
    if is_parent:
        kinds.append("student_parent")  # the name in docs/kurs-api-contract.md and the frontend
    if session.get(Learner, uid) is not None:
        kinds.append(LEARNER_KIND)
    return kinds


# --- email ---------------------------------------------------------------------------------------------------------


def _new_token(
    learner_id: str, purpose: str, ip_hash: str | None, family_id: str | None = None
) -> tuple[str, KursToken]:
    raw = secrets.token_urlsafe(32)
    row = KursToken(
        learner_id=learner_id,
        purpose=purpose,
        token_hash=_hash(raw),
        expires_at=_now() + timedelta(days=TOKEN_DAYS[purpose]),
        requester_ip_hash=ip_hash,
        link_student_user_id=family_id,
    )
    return raw, row


def _button(link: str, label: str) -> str:
    return (
        f'<a href="{html.escape(link)}" style="display:inline-block; margin-top: 15px; background-color:#6366F1; '
        f'color:white; padding:10px 16px; border-radius:5px; text-decoration:none;">{label}</a>'
    )


def _parent_email(learner: Learner, purpose: str, raw: str, own: bool = False) -> tuple[str, str, str]:
    """(subject, html, link) in Bokmål. Names are escaped: they come from the signup form.

    own=True: the link email to the learner's own (unverified) login address, which is also a tutoring family's."""
    link = f"{SITE_URL}/kurs/bekreft/{raw}"
    child = html.escape(learner.firstname_student)
    if own:
        body = (
            f"<p>Hei {child}!</p><p>Du har laget en kurskonto på Enkel Læring Kurs med samme e-postadresse som "
            "kontoen din hos Enkel Læring. Bekrefter du, kobles de to kontoene sammen.</p>"
            + _button(link, "Bekreft kobling")
            + "<p>Lenken virker i 14 dager. Kjenner du ikke igjen dette, kan du se bort fra e-posten.</p>"
        )
        return "Bekreft kobling av kurskontoen din", f"<html><body>{body}<p>Hilsen Enkel Læring</p></body></html>", link
    full = html.escape(f"{learner.firstname_student} {learner.lastname_student}")
    parent = html.escape(learner.firstname_parent or "")
    intro = (
        f"<p>Hei {parent}!</p><p>{full} har laget en gratis konto på Enkel Læring Kurs og oppgitt deg som foresatt.</p>"
    )
    young = learner.status == "pending_parent"
    if purpose == "parent_link":
        subject = f"Bekreft kobling til kurskontoen til {learner.firstname_student}"
        body = (
            "<p>Du har allerede en konto hos Enkel Læring. Bekrefter du, kobles kurskontoen til kontoen din. "
            f"Da ser du fremgangen til {child} på Min side, og lærerne deres ser den også.</p>"
            + (f"<p>Siden {child} er 13 år eller yngre, gir du også samtykke til kurskontoen når du bekrefter. "
               "Uten samtykke slettes kontoen etter 14 dager.</p>" if young else "")
            + _button(link, "Bekreft kobling")
            + "<p>Lenken virker i 14 dager. Kjenner du ikke igjen dette, kan du se bort fra e-posten.</p>"
        )
    elif purpose == "parent_consent":
        subject = f"Samtykke til kurskontoen til {learner.firstname_student}"
        body = (
            f"<p>Siden {child} er 13 år eller yngre, trenger vi samtykke fra deg før kontoen kan brukes.</p>"
            + _button(link, "Gi samtykke")
            + "<p>Lenken virker i 14 dager. Gir du ikke samtykke, slettes kontoen etter 14 dager. "
            "Kjenner du ikke igjen dette, kan du se bort fra e-posten.</p>"
        )
    else:
        subject = f"{learner.firstname_student} har laget en konto på Enkel Læring Kurs"
        body = (
            "<p>Vi har lagret navnet, e-postadressen og telefonnummeret ditt. "
            f"{child} har samtykket til at Enkel Læring kan kontakte dere om leksehjelp og privatundervisning.</p>"
            "<p>Er dette ikke deg, eller vil du ikke at vi lagrer opplysningene dine?</p>"
            + _button(link, "Ikke meg / slett opplysningene mine")
        )
    return subject, f"<html><body>{intro}{body}<p>Hilsen Enkel Læring</p></body></html>", link


# --- signup --------------------------------------------------------------------------------------------------------


@kurs_bp.post("/signup")
def signup():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Ingen data."}), 400
    decoded = _verify_firebase(data)
    if not decoded:
        return jsonify({"error": "Ugyldig innlogging."}), 401
    uid = decoded["uid"]
    email = (decoded.get("email") or "").strip().lower()  # the verified Firebase email, never one the client sends
    if not email:
        return jsonify({"error": "Kontoen mangler e-postadresse."}), 400

    year = _this_year()
    try:
        first = _text(data, "firstname_student")
        last = _text(data, "lastname_student")
        phone = _text(data, "phone_student", required=False, max_len=30)
        birth_year = data.get("birth_year")
        if type(birth_year) is not int or not year - 100 <= birth_year <= year - 6:
            raise _Invalid("birth_year")
        school_year = _text(data, "school_year", max_len=40)  # "Ferdig med vgs / privatist" is 26
        subjects = _subjects(data.get("subjects"))
        consent_version = _text(data, "consent_text_version", max_len=40)
        self_managed = data.get("self_managed") is True
        if self_managed:
            parent_first, parent_last, parent_email, parent_phone = first, last, email, phone
        else:
            parent_first = _text(data, "firstname_parent")
            parent_last = _text(data, "lastname_parent")
            parent_email = (_text(data, "email_parent", max_len=200) or "").lower()
            if not _EMAIL_RE.match(parent_email):
                raise _Invalid("email_parent")
            parent_phone = _text(data, "phone_parent", required=False, max_len=30)
    except _Invalid as e:
        return _invalid(str(e))

    if data.get("contact_consent") is not True:
        return jsonify({"error": "Du må samtykke til at vi kan kontakte deg og foresatte.", "field": "contact_consent"}), 400
    if self_managed and birth_year > year - SELF_MANAGED_AGE:
        return jsonify({"error": "Du må være 18 år for å styre kontoen selv.", "field": "self_managed"}), 400
    if not self_managed and parent_email == email:
        return jsonify({"error": "Foresatt må ha en annen e-postadresse enn deg.", "field": "email_parent"}), 400

    session = get_session()
    if session.get(Learner, uid) is not None:
        return jsonify({"error": "Du har allerede en kurskonto."}), 409

    now = _now()
    status = "active" if birth_year <= year - SELF_CONSENT_AGE else "pending_parent"
    learner = Learner(
        user_id=uid,
        firstname_student=first,
        lastname_student=last,
        email_student=email,
        phone_student=phone,
        birth_year=birth_year,
        school_year=school_year,
        subjects=subjects,
        firstname_parent=parent_first,
        lastname_parent=parent_last,
        email_parent=parent_email,
        phone_parent=parent_phone,
        marketing_consent=True,
        marketing_consent_at=now,
        consent_text_version=consent_version,
        status=status,
    )
    # Same login email as a tutoring family (a self-managed parent). Link straight away only if Firebase has verified
    # the address; otherwise anyone could create a Firebase user with a family's email and read its progress links.
    login_family = _family_by_email(session, email)
    if login_family and decoded.get("email_verified") is True:
        learner.linked_student_user_id = login_family.user_id
        learner.link_confirmed_at = now
        learner.tutored_child_name = first

    emails: list[tuple[str, str, str | None, bool]] = []  # (purpose, to, family to link, own address)
    if login_family and learner.link_confirmed_at is None:
        emails.append(("parent_link", login_family.email_parent, login_family.user_id, True))
    if not self_managed:
        parent_family = None if login_family else _family_by_email(session, parent_email)
        if parent_family:
            emails.append(("parent_link", parent_email, parent_family.user_id, False))
        else:
            emails.append(("parent_consent" if status == "pending_parent" else "parent_info", parent_email, None, False))
    ip_hash = None
    if emails:
        ip_hash = _ip_hash()
        since = now - timedelta(hours=1)
        # Without this, parallel signups could all pass the counts before any of them inserts its log row.
        session.execute(select(func.pg_advisory_xact_lock(KURS_EMAIL_LOCK)))
        # Only emails sent whatever the family match counts (own-address link tokens are stored without an IP hash),
        # so neither the status code nor a later signup's quota can reveal that an address belongs to a family.
        recent = select(func.count()).select_from(KursEmailLog).where(
            KursEmailLog.created_at >= since, KursEmailLog.ip_hash.is_not(None))
        per_recipient = select(func.count()).select_from(KursEmailLog).where(
            KursEmailLog.created_at >= now - timedelta(days=1),
            KursEmailLog.ip_hash.is_not(None),
            KursEmailLog.recipient_hash.in_([_recipient_hash(to) for _, to, _, own in emails if not own] or [""]),
        )
        if (
            session.scalar(recent) >= SIGNUP_EMAILS_HOURLY_CAP
            or session.scalar(recent.where(KursEmailLog.ip_hash == ip_hash)) >= SIGNUP_EMAILS_PER_IP_HOURLY
            or session.scalar(per_recipient) >= SIGNUP_EMAILS_PER_RECIPIENT_DAILY
        ):
            logging.warning("kurs signup email cap hit")
            if any(not own for *_, own in emails):
                return jsonify({"error": "For mange registreringer akkurat nå. Prøv igjen om en time."}), 429
            emails = []  # self-managed: drop the own-address link email silently; same 201 with or without a match
        # Own-address emails (only sent when the login email is a family's) are capped per inbox too, silently, so a
        # throwaway Firebase account with someone else's address can't be used to flood that family.
        own_count = select(func.count()).select_from(KursEmailLog).where(
            KursEmailLog.created_at >= now - timedelta(days=1), KursEmailLog.recipient_hash == bindparam("h"))
        emails = [
            e for e in emails
            if not e[3] or session.scalar(own_count, {"h": _recipient_hash(e[1])}) < SIGNUP_EMAILS_PER_RECIPIENT_DAILY
        ]

    session.add(learner)
    outbox = []
    if emails:
        session.flush()  # the token's FK needs the learner row first
        for purpose, to, family_id, own in emails:
            raw, token_row = _new_token(uid, purpose, None if own else ip_hash, family_id)
            session.add(token_row)
            session.add(KursEmailLog(ip_hash=None if own else ip_hash, recipient_hash=_recipient_hash(to)))
            outbox.append((purpose, to, raw, own))
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        return jsonify({"error": "Du har allerede en kurskonto."}), 409

    for purpose, to, raw, own in outbox:
        try:  # best effort: the account exists; a failed email must not fail signup
            send_kurs_email(to, *_parent_email(learner, purpose, raw, own))
        except Exception as e:
            logging.error(f"Failed to send kurs {purpose} email: {type(e).__name__}")  # the message can hold the address

    logging.info(f"Kurs learner {uid} signed up ({status}).")
    # Identical for every parent email and for a verified or unverified login email, so the response can't reveal
    # whether an address belongs to a tutoring family.
    return jsonify({
        "message": "Kontoen er opprettet.",
        "user_id": uid,
        "token": generate_token(uid, kind=LEARNER_KIND),
        "status": status,
        # Always just the learner kind: the parent/teacher kinds come from POST /login, which the UI calls next.
        "kinds": [LEARNER_KIND],
    }), 201


# --- email links ---------------------------------------------------------------------------------------------------


@kurs_bp.get("/token/<token>")
def token_info(token):
    """For the confirm page. Changes nothing: only the POST acts."""
    if not _TOKEN_RE.match(token):
        return jsonify({"valid": False}), 404
    row = get_session().execute(
        select(KursToken.purpose, KursToken.used_at, KursToken.expires_at, Learner.firstname_student)
        .join(Learner, Learner.user_id == KursToken.learner_id)
        .where(KursToken.token_hash == _hash(token))
    ).first()
    if not row:
        return jsonify({"valid": False}), 404
    valid = row.used_at is None and row.expires_at > _now()
    return jsonify({"purpose": row.purpose, "first_name": row.firstname_student if valid else None, "valid": valid})


@kurs_bp.post("/token/<token>")
def token_act(token):
    if not _TOKEN_RE.match(token):
        return jsonify({"valid": False}), 404
    body = request.get_json(silent=True)
    body = body if isinstance(body, dict) else {}
    action = body.get("action")
    if action not in ("confirm", "decline"):  # explicit choice: a bare POST must never consent or link
        return _invalid("action")
    session = get_session()
    now = _now()
    token_hash = _hash(token)
    # One UPDATE claims the token, so two clicks at once can't both act.
    claimed = session.execute(
        update(KursToken)
        .where(KursToken.token_hash == token_hash, KursToken.used_at.is_(None), KursToken.expires_at > now)
        .values(used_at=now)
        .returning(KursToken.learner_id, KursToken.purpose, KursToken.link_student_user_id)
    ).first()
    if not claimed:
        session.rollback()
        known = session.scalar(select(exists().where(KursToken.token_hash == token_hash)))
        return jsonify({"valid": False}), 410 if known else 404

    learner = session.get(Learner, claimed.learner_id)
    if action == "decline":
        # «Ikke meg / slett»: a pending account is deleted; otherwise the parent's data is cleared and nothing is linked.
        if claimed.purpose == "parent_consent" or learner.status == "pending_parent":
            _delete_learner(session, learner)
            return jsonify({"done": True, "purpose": claimed.purpose, "result": "deleted"})
        if claimed.purpose == "parent_info":
            learner.firstname_parent = learner.lastname_parent = learner.email_parent = learner.phone_parent = None
        session.commit()
        return jsonify({"done": True, "purpose": claimed.purpose, "result": "declined"})

    if claimed.purpose == "parent_info":  # confirm on an info email: the parent has seen it, nothing changes
        session.commit()
        return jsonify({"done": True, "purpose": claimed.purpose, "result": "confirmed"})
    if claimed.purpose == "parent_consent":
        learner.status = "active"
    else:  # parent_link
        family = session.get(Student, claimed.link_student_user_id) if claimed.link_student_user_id else None
        if family:
            try:
                child = _text(request.get_json(silent=True) or {}, "tutored_child_name", required=False)
            except _Invalid:
                session.rollback()
                return _invalid("tutored_child_name")
            learner.linked_student_user_id = family.user_id
            learner.link_confirmed_at = now
            learner.tutored_child_name = child or learner.firstname_student
            # A link confirmed from the parent's address also counts as the parent's consent. One sent to the
            # learner's own login address does not. (Family deleted meanwhile: no consent; the account expires.)
            if (family.email_parent or "").lower() == (learner.email_parent or "").lower():
                learner.status = "active"
    session.commit()
    return jsonify({"done": True, "purpose": claimed.purpose, "result": "confirmed"})


# --- the learner's own profile -------------------------------------------------------------------------------------


def _iso(value: datetime | None) -> str | None:
    return value.isoformat() if value else None


def _profile(learner: Learner) -> dict:
    return {
        "user_id": learner.user_id,
        "created_at": _iso(learner.created_at),
        "firstname_student": learner.firstname_student,
        "lastname_student": learner.lastname_student,
        "email_student": learner.email_student,
        "phone_student": learner.phone_student,
        "birth_year": learner.birth_year,
        "school_year": learner.school_year,
        "subjects": learner.subjects,
        "firstname_parent": learner.firstname_parent,
        "lastname_parent": learner.lastname_parent,
        "email_parent": learner.email_parent,
        # Self-managed signups copy the student into the parent fields (18+ only); no column stores it.
        "self_managed": bool(learner.email_parent) and learner.email_parent == learner.email_student,
        "phone_parent": learner.phone_parent,
        "marketing_consent": learner.marketing_consent,
        "marketing_consent_at": _iso(learner.marketing_consent_at),
        "status": learner.status,
        "linked": learner.link_confirmed_at is not None,
    }


@kurs_bp.get("/me")
@learner_required
def get_me(user_id):
    learner = get_session().get(Learner, user_id)
    if learner is None:
        return jsonify({"error": "Fant ikke kurskontoen."}), 404
    return jsonify(_profile(learner))


@kurs_bp.patch("/me")
@learner_required
def patch_me(user_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Ingen data."}), 400
    locked = sorted(set(data) - PATCHABLE)  # birth_year, status, emails, consent: never through PATCH
    if locked:
        return jsonify({"error": "Disse feltene kan ikke endres.", "fields": locked}), 400
    session = get_session()
    learner = session.get(Learner, user_id)
    if learner is None:
        return jsonify({"error": "Fant ikke kurskontoen."}), 404
    try:
        for key in data:
            if key == "subjects":
                learner.subjects = _subjects(data[key])
            elif key in ("phone_student", "phone_parent"):
                setattr(learner, key, _text(data, key, required=False, max_len=30))
            else:
                setattr(learner, key, _text(data, key, max_len=40 if key == "school_year" else 100))
    except _Invalid as e:
        session.rollback()
        return _invalid(str(e))
    session.commit()
    return jsonify(_profile(learner))


def _delete_learner(session, learner: Learner) -> None:
    """Deletes the learner (attempts and tokens cascade), then the Firebase user if no tutoring or teacher account uses it."""
    uid, email = learner.user_id, learner.email_student.lower()
    keep_login = session.scalar(
        select(
            exists().where(or_(Student.user_id == uid, func.lower(Student.email_parent) == email))
            | exists().where(or_(Teacher.user_id == uid, func.lower(Teacher.email) == email))
        )
    )
    session.delete(learner)
    session.commit()
    if keep_login:
        return
    try:
        auth.delete_user(uid)
    except auth.UserNotFoundError:
        pass
    except Exception as e:  # the data is gone; a leftover login without rows can't see anything
        logging.error(f"Could not delete Firebase user for deleted learner {uid}: {type(e).__name__}")


@kurs_bp.delete("/me")
@learner_required
def delete_me(user_id):
    session = get_session()
    learner = session.get(Learner, user_id)
    if learner is None:
        return jsonify({"error": "Fant ikke kurskontoen."}), 404
    _delete_learner(session, learner)
    return jsonify({"message": "Kontoen er slettet."})


# --- progress for parents and tutors -------------------------------------------------------------------------------


def _activity(session, learner_ids: list[str]) -> dict[str, tuple]:
    """Per learner: the latest attempt, and on how many days (Oslo time) they practised in the last 7 days."""
    if not learner_ids:
        return {}
    day = func.date(func.timezone("Europe/Oslo", KursAttempt.created_at))
    rows = session.execute(
        select(
            KursAttempt.learner_id,
            func.max(KursAttempt.created_at),
            func.count(func.distinct(day)).filter(KursAttempt.created_at >= _now() - timedelta(days=7)),
        )
        .where(KursAttempt.learner_id.in_(learner_ids))
        .group_by(KursAttempt.learner_id)
    ).all()
    return {lid: (last, days) for lid, last, days in rows}


def _child(learner: Learner, activity: dict[str, tuple]) -> dict:
    """ChildProgress (types/kurs.ts): what a linked parent or the child's tutor sees."""
    progress = container.practice().progress(learner.user_id)
    last, days = activity.get(learner.user_id, (None, 0))
    chosen = set(learner.subjects or [])
    return {
        "learner_id": learner.user_id,
        "firstname_student": learner.firstname_student,
        "lastname_student": learner.lastname_student,
        "school_year": learner.school_year,
        "status": learner.status,
        "last_active_at": _iso(last),
        "sessions_7d": days,
        "subjects": [
            {"id": sub["id"], "progress": sub["progress"]}
            for sub in progress["subjects"]
            if sub["id"] in chosen or sub["attempts"]
        ],
        "needs_review": progress["repeat"],
    }


@kurs_bp.get("/children")
@token_required
def children(user_id):
    """A tutoring parent's linked course accounts."""
    session = get_session()
    learners = session.scalars(
        select(Learner)
        .where(Learner.linked_student_user_id == user_id, Learner.link_confirmed_at.isnot(None))
        .order_by(Learner.created_at)
    ).all()
    activity = _activity(session, [lr.user_id for lr in learners])
    return jsonify({"children": [_child(lr, activity) for lr in learners]})


@kurs_bp.get("/learner/<learner_id>/progress")
@token_required
def learner_progress(user_id, learner_id):
    """For a tutor: only with an accepted, non-hidden teacher_student row to the learner's linked family, and only
    if the learner is the child that family row is about (sibling rule): `tutored_child_name` equals the row's
    `firstname_student`, trimmed and case-insensitive. An empty `tutored_child_name` never matches."""
    session = get_session()
    child = func.lower(func.trim(Learner.tutored_child_name))
    learner = session.scalars(
        select(Learner).where(
            Learner.user_id == learner_id,
            Learner.link_confirmed_at.isnot(None),
            child != "",
            exists().where(
                TeacherStudent.student_user_id == Learner.linked_student_user_id,
                TeacherStudent.teacher_user_id == user_id,
                TeacherStudent.teacher_accepted_student.is_(True),
                or_(TeacherStudent.hidden.is_(None), TeacherStudent.hidden.isnot(True)),
            ),
            exists().where(
                Student.user_id == Learner.linked_student_user_id,
                func.lower(func.trim(Student.firstname_student)) == child,
            ),
        )
    ).first()
    if learner is None:  # same answer for "no such learner" and "not your student", so ids can't be probed
        return jsonify({"error": "Fant ikke eleven."}), 404
    return jsonify(_child(learner, _activity(session, [learner.user_id])))


# --- cleanup -------------------------------------------------------------------------------------------------------


def delete_stale_pending_learners(now: datetime | None = None) -> int:
    """Deletes pending_parent learners older than PENDING_DAYS (no parental consent). Returns how many."""
    session = get_session()
    cutoff = (now or _now()) - timedelta(days=PENDING_DAYS)
    stale = session.scalars(
        select(Learner).where(Learner.status == "pending_parent", Learner.created_at < cutoff)
    ).all()
    for learner in stale:
        _delete_learner(session, learner)
    return len(stale)


@kurs_bp.post("/admin/cleanup-pending")
@token_required
def cleanup_pending(user_id):
    """Admin only, like the other admin routes. Not scheduled anywhere yet."""
    if not is_admin(user_id):
        return jsonify({"error": "Forbidden"}), 403
    return jsonify({"deleted": delete_stale_pending_learners()})

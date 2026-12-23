from flask import Blueprint, request, jsonify
from datetime import datetime
import logging

from .config import LEARNER_KIND, generate_token
from .kurs import account_kinds
from db.gets import (
    get_student_by_email,
    get_new_student_by_phone,
    get_teacher_by_email,
)

from db.sql_types import Students, Teacher
from db.inserts import (
    insert_student,
    insert_teacher,
    insert_new_student_order
)

from firebase_admin import auth

auth_bp = Blueprint('auth', __name__)

from .email import welcomeNewStudentEmailToStudent
@auth_bp.route('/signup', methods=['POST'])
def register():
    data = request.json

    if (not data or data is None):
        return jsonify({"error": "No data provided"}), 400
    
    try:
        id_token = data.get('id_token')
        decoded = auth.verify_id_token(id_token)
        user_id = decoded.get('uid')

        firstname_parent = data.get("firstname_parent")
        lastname_parent = data.get("lastname_parent")
        email_parent = decoded.get("email")  # the login's own address, not the body's: login matches rows by it
        phone_parent = data.get("phone_parent")
        firstname_student = data.get("firstname_student")
        lastname_student = data.get("lastname_student")
        created_at = datetime.now().isoformat()
        main_subjects = data.get("main_subjects") or ""
        additional_comments = data.get("additional_comments") or ""
        address = data.get("address")
        postal_code = data.get("postal_code")
        est_hours_per_week = float(data.get("hours_per_week") or 2)
        has_physical_tutoring = data.get("has_physical_tutoring", True)

        if not all([firstname_parent, lastname_parent, email_parent, phone_parent, firstname_student, lastname_student]):
            return jsonify({"error": "All required fields must be filled."}), 400

        existing = get_student_by_email(email_parent)
        if existing:
            return jsonify({"error": "User with this email already exists."}), 400

        new_student = Students(
            user_id=user_id,
            firstname_parent=firstname_parent,
            lastname_parent=lastname_parent,
            email_parent=email_parent,
            phone_parent=phone_parent,
            firstname_student=firstname_student,
            lastname_student=lastname_student,
            phone_student=data.get("phone_student"),
            created_at=created_at,
            main_subjects=main_subjects,
            additional_comments=additional_comments,
            address=address,
            postal_code=postal_code,
            est_hours_per_week=est_hours_per_week,
            has_physical_tutoring=has_physical_tutoring,
        )
        insert_student(new_student)

        token = generate_token(user_id)
        logging.info(f"Student {user_id} registered.")

    except auth.InvalidIdTokenError:
        logging.error("Invalid Firebase ID token.")
        return jsonify({"error": "Invalid token"}), 401
    except Exception as e:
        logging.error(f"Error saving user: {e}")
        return jsonify({"error": str(e)}), 500
    
    #send email (best effort: user is already created, a failed email must not fail signup)
    try:
        welcomeNewStudentEmailToStudent(email_parent, firstname_parent)
    except Exception as e:
        logging.error(f"Error sending welcome email: {e}")

    return jsonify({"message": "User registered successfully.", "user_id": user_id, "token": token}), 200
    


@auth_bp.route('/signup-teacher', methods=['POST'])
def register_teacher():
    data = request.json

    if (not data or data is None):
        return jsonify({"error": "No data provided"}), 400
    try:
        decoded = auth.verify_id_token(data.get('id_token'))
        user_id = decoded.get('uid')
        firstname = data.get("firstname")
        lastname = data.get("lastname")
        email = decoded.get("email")  # the login's own address, not the body's: login matches rows by it
        phone = data.get("phone")
        address = data.get("address") or "N/A"
        postal_code = data.get("postal_code") or "0000"
        hourly_pay = data.get("hourly_pay") or "250"
        created_at = datetime.now().isoformat()
        additional_comments = data.get("additional_comments") or ""
        location = data.get('location')
        physical = data.get('physical_tutouring')
        digital = data.get('digital_tutouring')

        if not all([firstname, lastname, email, phone]):
            return jsonify({"error": "All required fields must be filled."}), 400

        new_teacher = Teacher(
            user_id=user_id,
            firstname=firstname,
            lastname=lastname,
            email=email,
            phone=phone,
            address=address,
            postal_code=postal_code,
            hourly_pay=hourly_pay,
            created_at=created_at,
            admin=False,
            additional_comments=additional_comments,
            location=location,
            physical_tutouring=physical,
            digital_tutouring=digital
        )
        insert_teacher(new_teacher)

        token = generate_token(user_id)
        logging.info(f"Teacher {user_id} registered.")
        return jsonify({"message": "User registered successfully.", "user_id": user_id, "token": token}), 200

    except auth.InvalidIdTokenError:
        logging.error("Invalid Firebase ID token.")
        return jsonify({"error": "Invalid token"}), 401
    except Exception as e:
        logging.error(f"Error saving teacher: {e}")
        return jsonify({"error": str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():

    data = request.json
    if (not data or data is None):
        return jsonify({"error": "No data provided"}), 400
    
    try:
        id_token = data.get('id_token')
        decoded = auth.verify_id_token(id_token)
        email = decoded.get('email')
        if not email:
            return jsonify({"error": "Invalid token"}), 401

        uid = decoded.get('uid')
        users = _owned(get_student_by_email(email), decoded)
        teachers = _owned(get_teacher_by_email(email), decoded)
        # kinds is in routing priority: teacher > parent > learner. The UI routes on it.
        kinds = account_kinds(email if teachers else None, uid, bool(users))

        # A parent or teacher who also has a course account opens /kurs with as="learner" (the «Kurs» link).
        if data.get('as') == LEARNER_KIND:
            if LEARNER_KIND not in kinds:
                return jsonify({"error": "User not found"}), 401
            token = generate_token(uid, kind=LEARNER_KIND)
            return jsonify({"message": "Login successful", "user_id": uid, "token": token, "kinds": kinds}), 200

        # Token: a parent gets exactly today's token (first students row by email), else a teacher a normal token,
        # else a learner a kind="learner" token. A learner token is issued only when the uid is nothing else.
        # A uid that is a learner AND a parent or teacher also gets the learner token as kurs_token.
        kurs_token = {"kurs_token": generate_token(uid, kind=LEARNER_KIND)} if LEARNER_KIND in kinds else {}
        if users:
            user = users[0]
            token = generate_token(user['user_id'])
            return jsonify({"message": "Login successful", "user_id": user['user_id'], "token": token, "kinds": kinds, **kurs_token}), 200
        if teachers:
            teacher = teachers[0]
            token = generate_token(teacher['user_id'])
            return jsonify({"message": "Login successful", "user_id": teacher['user_id'], "token": token, "kinds": kinds, **kurs_token}), 200
        if LEARNER_KIND in kinds:
            token = generate_token(uid, kind=LEARNER_KIND)
            return jsonify({"message": "Login successful", "user_id": uid, "token": token, "kinds": kinds}), 200
        return jsonify({"error": "User not found"}), 401

    except auth.InvalidIdTokenError:
        return jsonify({"error": "Invalid ID token"}), 401
    except Exception as e:
        logging.error(f"Login error: {e}")
        return jsonify({"error": "Authentication failed", "details": str(e)}), 500

def _owned(rows: list[dict] | None, decoded: dict) -> list[dict]:
    """The family/teacher rows this Firebase login may act as. Rows with its own uid come first. A row found only by
    email needs a verified email, else anyone who registers that address in Firebase first would get the account."""
    rows, uid = rows or [], decoded.get('uid')
    own = [r for r in rows if r.get('user_id') == uid]
    return own + ([r for r in rows if r.get('user_id') != uid] if decoded.get('email_verified') is True else [])


@auth_bp.route('/login-teacher', methods=['POST'])
def login_teacher():
    data = request.json
    if (not data or data is None):
        return jsonify({"error": "No data provided"}), 400
    try:
        id_token = data.get('id_token')
        decoded = auth.verify_id_token(id_token)
        email = decoded.get('email')
        if not email:
            return jsonify({"error": "Invalid token"}), 401

        teachers = _owned(get_teacher_by_email(email), decoded)
        if not teachers:
            return jsonify({"error": "User not found"}), 401

        user = teachers[0]
        token = generate_token(user['user_id'])
        return jsonify({"message": "Login successful", "user_id": user['user_id'], "token": token}), 200

    except auth.InvalidIdTokenError:
        return jsonify({"error": "Invalid ID token"}), 401
    except Exception as e:
        logging.error(f"Login error: {e}")
        return jsonify({"error": "Authentication failed", "details": str(e)}), 500

@auth_bp.route('/logout', methods=['POST'])
def logout():
    response = jsonify({"message": "Logout successful"})
    response.set_cookie('token', '', expires=0, httponly=True, secure=True, samesite='None')
    return response, 200

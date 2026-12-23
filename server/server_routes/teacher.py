from flask import Blueprint, request, jsonify
import logging

from .config import token_required, optional_user_id, admin_or_scheduler
from db.gets import (
    is_admin,
    get_available_subjects,
    get_teacher_by_user_id,
    get_teacher_for_student,
    get_all_teachers,
    get_all_teachers_join_students,
    get_all_available_subjects,
    get_available_subjects
)
from db.alters import (
    toggle_want_more_students,
    update_teacher_profile,
    update_available_subject
)

teacher_bp = Blueprint('teacher', __name__)

@teacher_bp.route('/get-teacher', methods=['GET'])
@token_required
def get_current_teacher(user_id):
    logging.info(f"Fetching teacher data for user_id: {user_id}")
    if not user_id:
        return jsonify({"error": "User id not found"}), 401

    teacher_data = get_teacher_by_user_id(user_id)
    if not teacher_data:
        return jsonify({"error": "Teacher not found."}), 404

    return jsonify({"teacher": teacher_data[0]}), 200


@teacher_bp.route('/get-teacher-for-student', methods=["GET"])
@token_required
def get_teacher_for_student_route(user_id):
    try:
        teachers = get_teacher_for_student(user_id)
        return jsonify({"teachers": teachers}), 200
    except Exception as e:
        logging.exception("Failed to fetch teacher for student")
        return jsonify({"message": str(e)}), 500


from db.gets import get_all_teachers_inc_resigned

@teacher_bp.route('/get-all-teachers', methods=["GET"])
def get_all_teachers_route():
    try:
        user_id = optional_user_id()
        if user_id and is_admin(user_id):
            resigned = request.args.get('resigned', 'false').lower() == 'true'
            teachers = get_all_teachers_inc_resigned() if resigned else get_all_teachers()
            return jsonify({"teachers": teachers}), 200
        # Public (the teacher cards): no contact details, pay, address or admin notes.
        public = ("user_id", "firstname", "lastname", "location", "digital_tutouring", "physical_tutouring", "status")
        teachers = [{k: t.get(k) for k in public} for t in get_all_teachers()]
        return jsonify({"teachers": teachers}), 200
    except Exception as e:
        logging.exception("Failed to fetch all teachers")
        return jsonify({"message": str(e)}), 500

@teacher_bp.route('/get-all-teachers-join-students', methods=["GET"])
@token_required
def get_all_teachers_join_students_route(user_id):
    if not is_admin(user_id):
        return jsonify({"message": "Forbidden"}), 403
    try:
        data = get_all_teachers_join_students()
        return jsonify({"teachersJoinStudents": data}), 200
    except Exception as e:
        logging.exception("Failed to fetch teachers with students")
        return jsonify({"message": str(e)}), 500



@teacher_bp.route('/toggle-wants-more-students', methods=["POST"])
@token_required
def toggle_want_more_students_route(user_id):
    data = request.get_json() or {}
    physical = data.get('physical')
    digital = data.get('digital')
    if physical is None or digital is None:
        print("Missing physical or digital flags")
        print("Received data:", data)
        return jsonify({"message": "Missing physical or digital flags"}), 400
    try:
        toggle_want_more_students( physical, digital, user_id)
        return jsonify({"message": "Settings updated"}), 200
    except Exception as e:
        logging.exception("Failed to toggle wants-more-students")
        return jsonify({"message": str(e)}), 500


@teacher_bp.route('/update-teacher-profile', methods=["POST"])
@token_required
def update_teacher_profile_route(user_id):
    data = request.get_json() or {}
    required = ['firstname','lastname','phone','address','postal_code']
    if not all(data.get(f) for f in required):
        return jsonify({"message": "Missing required fields"}), 400
    try:
        update_teacher_profile(
            teacher_user_id=user_id,
            firstname=data['firstname'],
            lastname=data['lastname'],
            phone=data['phone'],
            address=data['address'],
            postal_code=data['postal_code'],
            additional_comments=data.get('additional_comments'),
            location=data.get('location'),
            physical=data.get('physical_tutouring'),
            digital=data.get('digital_tutouring')
        )
        return jsonify({"message": "Profile updated"}), 200
    except Exception as e:
        logging.exception("Failed to update teacher profile")
        return jsonify({"message": str(e)}), 500


from db.alters import update_teacher_notes
@teacher_bp.route('/upload-notes-about-teacher', methods=["POST"])
@token_required
def upload_notes_about_teacher_route(user_id):
    data = request.json or {}
    teacher_user_id = data.get('teacher_user_id')
    notes = data.get('notes', '')
    if not teacher_user_id:
        return jsonify({"message": "Missing teacher_user_id"}), 400
    try:
        update_teacher_notes(user_id, teacher_user_id, notes)
        return jsonify({"message": "Notes updated"}), 200
    except Exception as e:
        logging.exception(f"Failed to upload notes about teacher {teacher_user_id}: {e}")
        return jsonify({"message": str(e)}), 500
    

from db.gets import get_teachers_without_about_me
from server_routes.email import sendEmailsToAddAboutMeText
@teacher_bp.route('/send-email-to-teachers-without-about-me', methods=["GET"])
@admin_or_scheduler
def send_email_to_teachers_without_about_me_route():
    try:
        teachers = get_teachers_without_about_me()
    except Exception as e:
        logging.exception("Failed to fetch teachers without 'about me'")
        return jsonify({"message": str(e)}), 500
    
    try:
        sendEmailsToAddAboutMeText(teachers)
        return jsonify({"message": "Emails sent successfully"}), 200
    except Exception as e:
        logging.exception("Failed to send emails to teachers without 'about me'")
        return jsonify({"message": str(e)}), 500
    

from db.gets import get_teachers_without_quizes
from server_routes.email import sendEmailsToTeacherAboutTakingQuiz
@teacher_bp.route('/send-email-to-teachers-without-quizes', methods=["GET"])
@admin_or_scheduler
def send_email_to_teachers_without_quizes_route():
    try:
        teachers = get_teachers_without_quizes()
    except Exception as e:
        logging.exception("Failed to fetch teachers without quizzes")
        return jsonify({"message": str(e)}), 500
    
    try:
        sendEmailsToTeacherAboutTakingQuiz(teachers)
        return jsonify({"message": "Emails sent successfully"}), 200
    except Exception as e:
        logging.exception("Failed to send emails to teachers about quizzes")
        return jsonify({"message": str(e)}), 500
    

from db.alters import retireTeacher
@teacher_bp.route('/retire-teacher', methods=["POST"])
@token_required
def retire_teacher_route(user_id):
    data = request.get_json() or {}
    teacher_user_id = data.get('teacher_user_id')
    admin_user_id = user_id

    if not teacher_user_id:
        return jsonify({"message": "Missing teacher_user_id"}), 400
    if not admin_user_id:
        return jsonify({"message": "Missing admin_user_id"}), 400

    try:
        retireTeacher(teacher_user_id, admin_user_id)
        return jsonify({"message": "Teacher retired successfully"}), 200
    except Exception as e:
        logging.exception(f"Failed to retire teacher {teacher_user_id}: {e}")
        return jsonify({"message": str(e)}), 500
    

from db.alters import reactivateTeacher
@teacher_bp.route('/reactivate-teacher', methods=["POST"])
@token_required
def reactivate_teacher_route(user_id):
    data = request.get_json() or {}
    teacher_user_id = data.get('teacher_user_id')
    admin_user_id = user_id

    if not teacher_user_id:
        return jsonify({"message": "Missing teacher_user_id"}), 400

    try:
        reactivateTeacher(teacher_user_id, admin_user_id)
        return jsonify({"message": "Teacher reactivated successfully"}), 200
    except Exception as e:
        logging.exception(f"Failed to reactivate teacher {teacher_user_id}: {e}")
        return jsonify({"message": str(e)}), 500


from db.alters import freeze_teacher, unfreeze_teacher
@teacher_bp.route('/freeze-teacher', methods=["POST"])
@token_required
def freeze_teacher_route(user_id):
    data = request.get_json() or {}
    teacher_user_id = data.get('teacher_user_id')
    admin_user_id = user_id

    if not teacher_user_id:
        return jsonify({"message": "Missing teacher_user_id"}), 400

    try:
        freeze_teacher(teacher_user_id, admin_user_id)
        return jsonify({"message": "Teacher frozen successfully"}), 200
    except Exception as e:
        logging.exception(f"Failed to freeze teacher {teacher_user_id}: {e}")
        return jsonify({"message": str(e)}), 500


@teacher_bp.route('/unfreeze-teacher', methods=["POST"])
@token_required
def unfreeze_teacher_route(user_id):
    data = request.get_json() or {}
    teacher_user_id = data.get('teacher_user_id')
    admin_user_id = user_id

    if not teacher_user_id:
        return jsonify({"message": "Missing teacher_user_id"}), 400

    try:
        unfreeze_teacher(teacher_user_id, admin_user_id)
        return jsonify({"message": "Teacher unfrozen successfully"}), 200
    except Exception as e:
        logging.exception(f"Failed to unfreeze teacher {teacher_user_id}: {e}")
        return jsonify({"message": str(e)}), 500


@teacher_bp.route('/get-all-available-subjects', methods=["GET"])
def get_available_subjects_route():
    try:
        q = get_all_available_subjects()
        return jsonify(q), 200
    except Exception as e:
        logging.error(f"Error retrieving available subjects: {e}")
        return jsonify({"message": str(e)}), 500
    
@teacher_bp.route('/get-available-subjects', methods=["GET"])
@token_required
def get_available_subjects_for_teacher_route(user_id):
    try:
        subjects = get_available_subjects(user_id)
        return jsonify({"available_subjects": subjects}), 200
    except Exception as e:
        logging.exception("Failed to fetch available subjects for teacher")
        return jsonify({"message": str(e)}), 500
    
@teacher_bp.route('/update-available-subjects', methods=["POST"])
@token_required
def update_available_subjects_route(user_id):
    data = request.get_json() or {}
    subject = data.get('subject')
    availability = data.get('availability')
    if subject is None or availability is None:
        return jsonify({"message": "Missing required fields"}), 400
    try:
        update_available_subject(user_id, availability, subject )
        return jsonify({"message": "Available subjects updated"}), 200
    except Exception as e:
        logging.exception("Failed to update available subjects")
        return jsonify({"message": str(e)}), 500
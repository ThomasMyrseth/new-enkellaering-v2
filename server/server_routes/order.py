import re
import json
import os
from flask import Blueprint, request, jsonify
from datetime import datetime, timedelta, timezone
import logging

from .config import token_required, admin_or_scheduler
from .tasks_client import enqueue_email_task
from db.gets import (
    get_all_new_students,
    get_all_students_without_teacher,
    get_new_orders_for_teacher,
    get_teacher_by_user_id,
    get_student_by_user_id,
    get_new_orders,
    get_teacher_student,
    count_new_students_since,
    is_admin
)
from db.inserts import (
    insert_new_student,
    insert_new_student_order,
    add_teacher_to_new_student
)
from db.alters import (
    alter_new_student,
    cancel_new_order,
    update_new_order as cloud_update_new_order,
)
from db.deletes import (
    hide_new_student,
    hide_new_order_from_new_students_table,
    remove_teacher_from_student as cloud_remove_teacher_from_student,
    hide_old_orders
)


order_bp = Blueprint('order', __name__)

# Busiest real hour so far had 6 leads; the 2026-11-16 bot sent ~3000 in 10 minutes.
NEW_STUDENT_HOURLY_CAP = 20


@order_bp.route('/get-new-students', methods=["GET"])
@token_required
def get_new_students_route(user_id):
    try:
        students = get_all_new_students(user_id)
        return jsonify({"new_students": students}), 200
    except Exception as e:
        logging.error(f"Error fetching new students: {e}")
        return jsonify({"message": str(e)}), 500




@order_bp.route('/get-new-students-with-preferred-teacher', methods=["GET"])
@token_required
def get_new_students_with_preferred_teacher_route(user_id):
    try:
        students = get_all_students_without_teacher(user_id)
        return jsonify({"students_without_teacher": students}), 200
    except Exception as e:
        logging.error(f"Error fetching students without teacher: {e}")
        return jsonify({"message": str(e)}), 500


@order_bp.route('/get-new-students-for-teacher', methods=["GET"])
@token_required
def get_new_orders_for_teacher_route(user_id):
    try:
        orders = get_new_orders_for_teacher(user_id)
        return jsonify({"new_orders": orders}), 200
    except Exception as e:
        logging.error(f"Error fetching new orders: {e}")
        return jsonify({"message": str(e)}), 500






@order_bp.route('/update-new-student', methods=["POST"])
@token_required
def update_new_student_workflow(user_id):
    if not is_admin(user_id):  # admin lead workflow only (alter_new_student only checks that a teacher exists)
        return jsonify({"message": "Forbidden"}), 403
    data = request.get_json()

    logging.info(f"data from update new student: {data}")

    # Validate incoming data
    is_valid, error_message = validate_new_student_data(data)
    if not is_valid:
        logging.info("Validation error:", error_message)
        return jsonify({"message": f"Validation error: {error_message}"}), 400

    # Extract fields
    new_student_id = data.get("new_student_id")
    phone = data.get("phone")

    # Build the updates dictionary
    updates = {
        "has_called": data.get("has_called"),
        "called_at": data.get("called_at"),
        "has_answered": data.get("has_answered"),
        "answered_at": data.get("answered_at"),
        "from_referal": data.get("from_referal"),
        "referee_phone": data.get("referee_phone"),
        "has_finished_onboarding": data.get("has_finished_onboarding"),
        "finished_onboarding_at": data.get("finished_onboarding_at"),
        "comments": data.get("comments"),
        "paid_referee": data.get("paid_referee"),
        "paid_referee_at": data.get("paid_referee_at"),
        "meta": data.get("meta"),
    }

    # Clean the updates dictionary
    updates = clean_updates(updates)

    try:
        alter_new_student(new_student_id, user_id, updates)
    except Exception as e:
        logging.error(f"Error updating new student: {e}")
        return jsonify({"message": str(e)}), 500

    return jsonify({"message": "Updated new student successfully"}), 200

def clean_updates(updates: dict):
    """Ensure all fields have valid default values."""
    boolean_fields = [
        "has_called", "has_answered", "from_referal",
        "has_finished_onboarding", "paid_referee"
    ]
    
    timestamp_fields = [
        "called_at", "answered_at"
        "finished_onboarding_at", "paid_referee_at"
    ]
    
    string_fields = [
        "referee_phone", "comments"
    ]
    
    # Set default values for missing or `None` fields
    for field in boolean_fields:
        updates[field] = updates.get(field, False)
    
    for field in timestamp_fields:
        updates[field] = updates.get(field) or None  # Keep as `None` if not provided
    
    for field in string_fields:
        updates[field] = updates.get(field) or ""  # Default to ''
    
    return updates

def validate_new_student_data(data: dict) -> tuple[bool, str]:
    """
    Validate the incoming data for updating a new student.

    :param data: Dictionary containing new student data.
    :return: Tuple (is_valid, error_message). If valid, error_message is None.
    """
    required_fields = {
        "new_student_id": str,
        "has_called": bool,
        "has_answered": bool,
        "from_referal": bool,
    }

    optional_fields = {
        "called_at": str,
        "answered_at": str,
        "referee_phone": str,
        "has_finished_onboarding": bool,
        "finished_onboarding_at": str,
        "comments": str,
        "paid_referee": bool,
        "paid_referee_at": str,
        "meta": dict,
    }

    # Check required fields
    for field, field_type in required_fields.items():
        if field not in data:
            return False, f"Missing required field: {field}"
        if not isinstance(data[field], field_type):
            return False, f"Invalid type for field '{field}': Expected {field_type}, got {type(data[field])}"

    # Check optional fields (if provided)
    for field, field_type in optional_fields.items():
        if field in data and data[field] is not None:
            if not isinstance(data[field], field_type):
                return False, f"Invalid type for field '{field}': Expected {field_type}, got {type(data[field])}"

    return True, "valid"




@order_bp.route('/hide-new-student', methods=["POST"])
@token_required
def delete_new_student(user_id):
    data = request.get_json()
    row_id = data.get("row_id")
    try:
        hide_new_student(row_id, user_id)
    except Exception as e:
        logging.error(f"Error hiding new student: {e}")
        return jsonify({"message": str(e)}), 500
    return jsonify({"message": "New student deleted successfully"}), 200



@order_bp.route('/hide-new-student-from-new-students-table', methods=["POST"])
@token_required
def delete_new_student_from_new_students_table_route(user_id):
    data = request.get_json()
    new_student_id = data.get("new_student_id")
    try:
        hide_new_order_from_new_students_table(new_student_id, user_id)
    except Exception as e:
        logging.error(f"Error hiding new student from table: {e}")
        return jsonify({"message": str(e)}), 500
    return jsonify({"message": "New student deleted successfully"}), 200




import uuid
import pytz


def classify_lead_source(data: dict) -> str:
    """Bucket a lead's raw click-id/UTM fields into a coarse attribution source."""
    fbclid = data.get("fbclid")
    gclid = data.get("gclid")
    utm_source = (data.get("utm_source") or "").lower()
    utm_medium = (data.get("utm_medium") or "").lower()

    if fbclid or utm_source in ("facebook", "fb", "instagram", "ig"):
        return "meta"
    if gclid or (utm_source == "google" and utm_medium in ("cpc", "ppc")):
        return "google"
    return "organic"


@order_bp.route('/submit-new-student', methods = ["POST"])
def submit_new_student_route():
    data = request.get_json()
    phone = data.get("phone")
    norway_tz = pytz.timezone("Europe/Oslo")

    if not phone:
        return jsonify({"message": "Missing phone number"}), 400

    # shortcut: one global cap shared by all instances via the DB; during an attack real leads also get 429. Upgrade to a captcha (e.g. Turnstile) if attacks repeat.
    if count_new_students_since(datetime.now(timezone.utc) - timedelta(hours=1)) >= NEW_STUDENT_HOURLY_CAP:
        logging.warning("submit-new-student global rate limit hit")
        return jsonify({"message": "Too many requests, try again later"}), 429

    try:
        ns = {
            "new_student_id": str(uuid.uuid4()),
            "phone": phone,
            "preffered_teacher": '',
            "created_at": datetime.now(norway_tz).isoformat(),
            "has_called": False,
            "called_at": None,
            "has_answered": False,
            "answered_at": None,
            "from_referal": False,
            "referee_phone": None,
            "referee_name": None,
            "referee_account_number": None,
            "has_finished_onboarding": False,
            "finished_onboarding_at": None,
            "comments": None,
            "paid_referee": False,
            "paid_referee_at": None,
            "meta": {"source": classify_lead_source(data)},
        }
        insert_new_student(ns)
    except Exception as e:
        logging.error(f"Error inserting new student: {e}")
        return jsonify({"message": str(e)}), 500

    # Enqueue email job via Cloud Tasks
    try:
        logging.info("Enqueuing new student admin email job")
        message = {"phone": str(phone)}
        enqueue_email_task("/tasks/send-new-student-admin-email", message)
        logging.info(f"New student admin email job enqueued successfully: {message}")
    except Exception as e:
        # Student is already inserted - don't fail the request
        logging.error(f"Failed to enqueue email job: {e}, but student already inserted")

    return jsonify({"message": "New student successfully inserted"}), 200


@order_bp.route('/submit-new-student-manual', methods=["POST"])
@token_required
def submit_new_student_manual_route(user_id):
    """Admin-entered lead: source is picked manually rather than inferred from click-ids/UTMs."""
    if not is_admin(user_id):
        return jsonify({"message": "Forbidden"}), 403
    data = request.get_json()
    phone = data.get("phone")
    source = data.get("source")
    comments = data.get("comments")
    norway_tz = pytz.timezone("Europe/Oslo")

    if not phone:
        return jsonify({"message": "Missing phone number"}), 400
    if not source:
        return jsonify({"message": "Missing source"}), 400

    try:
        ns = {
            "new_student_id": str(uuid.uuid4()),
            "phone": phone,
            "preffered_teacher": '',
            "created_at": datetime.now(norway_tz).isoformat(),
            "has_called": False,
            "called_at": None,
            "has_answered": False,
            "answered_at": None,
            "from_referal": False,
            "referee_phone": None,
            "referee_name": None,
            "referee_account_number": None,
            "has_finished_onboarding": False,
            "finished_onboarding_at": None,
            "comments": comments,
            "paid_referee": False,
            "paid_referee_at": None,
            "meta": {"source": source},
        }
        insert_new_student(ns)
    except Exception as e:
        logging.error(f"Error inserting manual new student: {e}")
        return jsonify({"message": str(e)}), 500

    return jsonify({"message": "New student successfully inserted"}), 200



@order_bp.route('/submit-new-referal', methods = ["POST"])
def submit_new_referal_route():
    data = request.get_json()
    referal_phone= data.get("referal_phone")
    referee_phone = data.get("referee_phone")
    referee_name = data.get("referee_name")
    account_number = data.get("account_number")
    norway_tz = pytz.timezone("Europe/Oslo")
    if not (referal_phone and referee_phone and referee_name and account_number):
        return jsonify({"message": "Missing fields for adding new referal"}), 400
    ns = {
        "new_student_id": str(uuid.uuid4()),
        "phone": referal_phone,
        "created_at": datetime.now(norway_tz).isoformat(),
        "has_called": False,
        "called_at": None,
        "has_answered": False,
        "answered_at": None,
        "from_referal": True,
        "referee_phone": referee_phone,
        "referee_name": referee_name,
        "has_finished_onboarding": False,
        "finished_onboarding_at": None,
        "comments": None,
        "paid_referee": False,
        "paid_referee_at": None,
        "referee_account_number": account_number,
        "preffered_teacher": None,
        "meta": {"source": "organic"},
    }

    try:
        insert_new_student(ns)
    except Exception as e:
        return jsonify({"message": str(e)}), 500

    # Enqueue email job via Cloud Tasks
    try:
        logging.info("Enqueuing new referral student admin email job")
        message = {"phone": str(referal_phone)}
        enqueue_email_task("/tasks/send-new-student-admin-email", message)
        logging.info(f"New referral student admin email job enqueued successfully: {message}")
    except Exception as e:
        # Student is already inserted - don't fail the request
        logging.error(f"Failed to enqueue email job: {e}, but student already inserted")

    return jsonify({"message": "New student successfully inserted"}), 200





@order_bp.route('/request-new-teacher', methods=["POST"])
@token_required
def request_new_teacher_route(user_id):
    data = request.get_json()
    teacher_user_id = data.get('teacher_user_id')
    physical_or_digital = data.get('physical_or_digital') or False
    location = data.get('location') or ''
    comments = data.get('comments') or ''
    if not user_id or not teacher_user_id or physical_or_digital is None:
        return jsonify({"message": "Missing required fields"}), 400

    # Get teacher and student info
    try:
        teacher_list = get_teacher_by_user_id(teacher_user_id)
        teacher = teacher_list[0] if teacher_list else None
    except Exception as e:
        logging.error(f"Error fetching teacher: {e}")
        return jsonify({"message": f"Error fetching teacher: {e}"}), 500

    try:
        student_list = get_student_by_user_id(user_id)
        student_row = student_list[0] if student_list else None
        if not student_row:
            return jsonify({"message": "Student not found"}), 404
    except Exception as e:
        logging.error(f"Error fetching student: {e}")
        return jsonify({"message": f"Error fetching student: {e}"}), 500

    # Insert the order
    try:
        insert_new_student_order(user_id, teacher_user_id, accept=None, physical_or_digital=physical_or_digital, location=location, comments=comments)
    except Exception as e:
        logging.error(f"Error inserting new student order: {e}")
        return jsonify({"message": f"Error inserting new student order {e}"}), 500

    # Enqueue email to teacher (async)
    if teacher:
        try:
            logging.info("Enqueuing new student to teacher email job")
            name = str(teacher.get('firstname', '')) + " " + str(teacher.get('lastname', ''))
            message = {
                "email_type": "new_student_to_teacher",
                "teacher_email": str(teacher.get('email', '')),
                "teacher_name": str(name)
            }
            enqueue_email_task("/tasks/send-student-teacher-notification-email", message)
            logging.info(f"New student to teacher email job enqueued successfully: {message}")
        except Exception as e:
            logging.error(f"Failed to enqueue teacher email job: {e}, but order already inserted")

    # Enqueue email to admin (async)
    try:
        logging.info("Enqueuing new order admin email job")
        message = {
            "firstname_parent": str(student_row.get('firstname_parent', '')),
            "lastname_parent": str(student_row.get('lastname_parent', '')),
            "phone_parent": str(student_row.get('phone_parent', '')),
            "teacher_firstname": str(teacher.get('firstname', '')) if teacher else '',
            "teacher_lastname": str(teacher.get('lastname', '')) if teacher else '',
            "teacher_phone": str(teacher.get('phone', '')) if teacher else ''
        }
        enqueue_email_task("/tasks/send-new-order-admin-email", message)
        logging.info(f"New order admin email job enqueued successfully: {message}")
    except Exception as e:
        # Order is already inserted - don't fail the request
        logging.error(f"Failed to enqueue admin email job: {e}, but order already inserted")

    return jsonify({"message": "inserted new student order"}), 200

@order_bp.route('/get-new-orders', methods=['GET'])
@token_required
def get_new_teachers_route(user_id):
    student_user_id = user_id
    if not student_user_id:
        print("Unauthorized to get-new-orders")
        return jsonify({"message": "Unauthorized"}), 401
    try:
        teachers = get_new_orders(student_user_id)
        return {"teachers": teachers}, 200
    except Exception as e:
        print(f"Error getting new orders for student: {e}")
        return jsonify({"message": f"Error getting new teachers {e}"}), 500
    

def _is_pending_order_of_student(row_id, student_user_id):
    """The parent's own open orders, as listed on Min side (get_new_orders)."""
    return str(row_id) in {str(o["order"]["row_id"]) for o in get_new_orders(student_user_id)}


@order_bp.route('/cansel-order', methods=["POST"])
@token_required
def cansel_new_order_route(user_id):
    student_user_id = user_id
    if not student_user_id:
        return jsonify({"message": "Unauthorized"}), 401
    data = request.get_json()
    row_id = data.get('row_id')
    if not row_id:
        return jsonify({"message": "Missing row id"}), 400
    if not _is_pending_order_of_student(row_id, student_user_id):
        return jsonify({"message": "Forbidden"}), 403
    try:
        cancel_new_order(row_id)
        return jsonify({"message": "Succesfully hid a row"}), 200
    except Exception as e:
        return jsonify({"message": f"Error hiding a row {e}"}), 500


@order_bp.route('/update-order', methods=["POST"])
@token_required
def update_order_data_route(user_id):
    student_user_id = user_id
    if not student_user_id:
        return jsonify({"message": "Unauthorized"}), 401
    data = request.get_json()
    row_id = data.get('row_id')
    physical_or_digital = data.get('physical_or_digital')
    meeting_location = data.get('meeting_location')
    comments = data.get('comments')
    if not row_id:
        return jsonify({"message": "Missing row id"}), 400
    if not _is_pending_order_of_student(row_id, student_user_id):
        return jsonify({"message": "Forbidden"}), 403
    try:
        cloud_update_new_order(row_id, None, physical_or_digital, meeting_location, comments)
        return jsonify({"message": "Updated new order"}), 200
    except Exception as e:
        print(f"Error updating new order: {e}")
        return jsonify({"message": f"Error updating new order {e}"}), 500


@order_bp.route('/teacher-accepts', methods=["POST"])
@token_required
def teacher_accepts_route(user_id):
    teacher_user_id = user_id
    if not teacher_user_id:
        return jsonify({"message": "Unauthorized"}), 401
    data = request.get_json()
    row_id = data.get('row_id')
    accept = data.get('accept')
    if not row_id:
        return jsonify({"message": "Missing fields"}), 400
    order = next((o for o in get_new_orders_for_teacher(teacher_user_id) if str(o["teacher_student"]["row_id"]) == str(row_id)), None)
    if order is None:
        return jsonify({"message": "Forbidden"}), 403
    # Name and recipient come from the order, never from the request body, so the email can't go to any address.
    firstname = order["student"].get("firstname_student") or ""
    mail = order["student"].get("email_parent")
    if not mail:
        return jsonify({"message": "The family has no email address"}), 400

    # Get teacher info
    try:
        teacher = get_teacher_by_user_id(teacher_user_id)[0]
        teacher_firstname = teacher.get('firstname', '')
        teacher_lastname = teacher.get('lastname', '')
        name = teacher_firstname + " " + teacher_lastname
    except Exception as e:
        logging.error(f"Error fetching teacher: {e}")
        return jsonify({"message": f"Error fetching teacher {e}"}), 500

    # Update the order first
    try:
        cloud_update_new_order(row_id, True, None, None, None)
    except Exception as e:
        logging.error(f"Error updating new order: {e}")
        return jsonify({"message": f"Error updating new order {e}"}), 500

    # Enqueue email job via Cloud Tasks (async)
    try:
        logging.info("Enqueuing accept/reject student email job")
        message = {
            "email_type": "accept_reject_to_student",
            "student_name": str(firstname),
            "teacher_name": str(name),
            "accept_or_reject": bool(accept),
            "student_email": str(mail)
        }
        enqueue_email_task("/tasks/send-student-teacher-notification-email", message)
        logging.info(f"Accept/reject student email job enqueued successfully: {message}")
    except Exception as e:
        # Order is already updated - don't fail the request
        logging.error(f"Failed to enqueue email job: {e}, but order already updated")

    return jsonify({"message": "Updated new order"}), 200

@order_bp.route('/remove-teacher-from-student', methods=["POST"])
@token_required
def remove_teacher_from_student_route(user_id):
    data = request.get_json()
    student_user_id = data.get('student_user_id')
    teacher_user_id = data.get('teacher_user_id')
    admin_user_id = user_id
    if not student_user_id or not teacher_user_id:
        return jsonify({"message": "Missing fields"}), 402
    try:
        cloud_remove_teacher_from_student(teacher_user_id, student_user_id, admin_user_id)
        return jsonify({"message": "removed teacher from student"}), 200
    except Exception as e:
        return jsonify({"message": f"Error removing teacher from student {e}"}), 500





@order_bp.route('/hide-old-orders', methods=['GET'])
@admin_or_scheduler
def hide_old_orders_route():
    days = 7
    try:
        hide_old_orders(days)
        return jsonify({"message": "Hid old orders!"}), 200
    except Exception as e:
        return jsonify({"message": f"Error hiding old orders! {e}"}), 500




@order_bp.route('/get-teacher-student', methods=['GET'])
@token_required
def get_teacher_student_route(user_id):
    try:
        ts = get_teacher_student()
        if not is_admin(user_id):
            # A teacher sees only their own families, without the admin's notes. Anyone else gets an empty list.
            ts = [
                {
                    "relation": row["relation"],
                    "teacher": {k: v for k, v in (row["teacher"] or {}).items() if k != "notes"},
                    "student": {k: v for k, v in (row["student"] or {}).items() if k != "notes"} if row["student"] else None,
                }
                for row in ts
                if row["relation"].get("teacher_user_id") == user_id
            ]
        return {"teacher_student": ts}, 200
    except Exception as e:
        return jsonify({"message": f"Error getting new teachers {e}"}), 500


@order_bp.route("/assign-teacher-for-student", methods=["POST"])
@token_required
def assign_teacher_for_student(user_id):
    data = request.get_json()
    teacher_user_id = data.get('teacher_user_id')
    student_user_id = data.get('student_user_id')
    if not user_id:
        return jsonify({"message": "Unautrhorizes"}), 402
    if not student_user_id or not teacher_user_id:
        return jsonify({"message": "Missing required fields"}), 400
    try:
        add_teacher_to_new_student(student_user_id, teacher_user_id, user_id)
        return jsonify({"message": "Teacher assigned successfully"}), 200
    except Exception as e:
        return jsonify({"message": f"An error occured {e}"}), 500



from db.inserts import insertNewTeacherReferal

@order_bp.route('/submit-new-teacher-referal', methods=["POST"])
@token_required
def submit_new_teacher_referal_route(user_id):
    data = request.get_json()
    referal_phone = data.get('referal_phone')
    referal_email = data.get('referal_email', '')
    referal_name = data.get('referal_name')

    if not referal_phone or not referal_name:
        return jsonify({"message": "Missing required fields"}), 400
    if not user_id:
        logging.error("Unauthorized access attempt")
        return jsonify({"message": "Unauthorized"}), 402

    # Get teacher info for the email
    try:
        teacher_list = get_teacher_by_user_id(user_id)
        teacher = teacher_list[0] if teacher_list else None
        if not teacher:
            logging.error(f"Teacher not found for user_id: {user_id}")
            return jsonify({"message": "Teacher not found"}), 404
        teacher_name = f"{teacher.get('firstname', '')} {teacher.get('lastname', '')}"
    except Exception as e:
        logging.error(f"Error fetching teacher: {e}")
        return jsonify({"message": f"Error fetching teacher: {e}"}), 500

    try:
        insertNewTeacherReferal(user_id, referal_phone, referal_name, referal_email)
    except Exception as e:
        logging.error(f"Error inserting new teacher referal: {e}")
        return jsonify({"message": f"An error occured {e}"}), 500

    # Enqueue email job via Cloud Tasks
    try:
        logging.info("Enqueuing teacher referral admin email job")
        message = {
            "referal_name": str(referal_name),
            "referal_email": str(referal_email) if referal_email else "",
            "referal_phone": str(referal_phone),
            "teacher_name": str(teacher_name)
        }
        enqueue_email_task("/tasks/send-teacher-referal-admin-email", message)
        logging.info(f"Teacher referral admin email job enqueued successfully: {message}")
    except Exception as e:
        # Referral is already inserted - don't fail the request
        logging.error(f"Failed to enqueue email job: {e}, but referral already inserted")

    return jsonify({"message": "New teacher referal submitted successfully"}), 200

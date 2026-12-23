from flask import Blueprint, request, jsonify
from datetime import datetime
import logging
import json
import os

from db.gets import get_student_by_user_id, get_teacher_by_user_id

from .config import token_required, admin_or_scheduler
from .tasks_client import enqueue_email_task
from db.gets import (
    get_classes_for_student,
    get_classes_for_teacher,
    get_all_classes
)
from db.alters import (
    set_classes_to_invoiced,
    set_classes_to_paid
)
from db.gets import get_classes_by_teacher as fetch_classes_for_teacher_fn
from db.inserts import insert_classes
from db.deletes import delete_class

classes_bp = Blueprint('classes', __name__)

from db.sql_types import Classes
from pensum import container as pensum_container
from pensum.curriculum.queries import InvalidRulePick
import uuid

@classes_bp.route('/get-classes-for-student', methods=["GET"])
@token_required
def get_classes_for_student_route(user_id):
    try:
        classes = get_classes_for_student(user_id)
        return jsonify({"classes": classes}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@classes_bp.route('/get-classes-for-teacher', methods=["GET"])
@token_required
def get_classes_for_teacher_route(user_id):
    try:
        classes = get_classes_for_teacher(user_id)
        return jsonify({"classes": classes}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@classes_bp.route('/get-all-classes', methods=["GET"])
@token_required
def get_all_classes_route(user_id):
    try:
        classes = get_all_classes(user_id)
        return jsonify({"classes": classes}), 200
    except Exception as e:
        print("error getting all classes:", e)
        return jsonify({"message": str(e)}), 500

@classes_bp.route('/set-classes-to-invoiced', methods=["POST"])
@token_required
def set_classes_to_invoiced_route(user_id):
    data = request.get_json() or {}
    class_ids = data.get('class_ids', [])
    if not class_ids:
        return jsonify({"message": "Missing class_ids"}), 400
    try:
        set_classes_to_invoiced(class_ids, user_id)
        return jsonify({"message": "successfully set classes to invoiced"}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@classes_bp.route('/set-classes-to-paid', methods=["POST"])
@token_required
def set_classes_to_paid_route(user_id):
    data = request.get_json() or {}
    class_ids = data.get('class_ids', [])
    if not class_ids:
        return jsonify({"message": "Missing class_ids"}), 400
    try:
        set_classes_to_paid(class_ids, user_id)
        return jsonify({"message": "successfully set classes to paid"}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@classes_bp.route('/fetch-classes-for-teacher', methods=["GET"])
@token_required
def fetch_classes_for_teacher(user_id):
    try:
        classes = fetch_classes_for_teacher_fn(user_id)
        return jsonify({"classes": classes}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@classes_bp.route('/upload-new-class', methods=["POST"])
@token_required
def upload_new_class(user_id):
    data = request.get_json() or {}
    student_ids = data.get('student_user_ids', [])
    started_at = data.get("started_at")
    ended_at = data.get("ended_at")
    comment = data.get("comment")
    was_canselled = data.get("was_canselled", False)
    groupclass = data.get('groupclass', False)
    # Derived from the rows we create, not client state: group pricing depends on it.
    number_of_students = len(student_ids)

    if not (student_ids and started_at and ended_at):
        return jsonify({"message": "Missing required fields"}), 400

    # Optional: the rules the teacher ticked for this lesson. Names are taken from the KB, never from the client.
    # Only touch the KB when something was ticked, so a KB problem can't block registering lessons.
    pensum = None
    if data.get("pensum"):
        try:
            pensum = pensum_container.curriculum().resolve_rules(data["pensum"]) or None
        except InvalidRulePick as e:
            return jsonify({"message": str(e)}), 400

    classes = []
    for sid in student_ids:
        classes.append(Classes(
            class_id=str(uuid.uuid4()),
            teacher_user_id=user_id,
            student_user_id=sid,
            created_at=datetime.now(),
            started_at=started_at,
            ended_at=ended_at,
            comment=comment,
            paid_teacher=False,
            invoiced_student=False,
            paid_teacher_at=None,
            invoiced_student_at=None,
            was_canselled=was_canselled,
            groupclass=groupclass,
            number_of_students=number_of_students,
            pensum=pensum,
        ))


     #insert the class

    #get info on teacher and all students
    try:
        # Fetch all students
        all_students = []
        for sid in student_ids:
            student_info = get_student_by_user_id(sid)
            if isinstance(student_info, list) and student_info:
                all_students.append(student_info[0])
            elif student_info:
                all_students.append(student_info)

        if not all_students:
            raise ValueError("No valid students found")

        logging.info(f"Fetched info about {len(all_students)} student(s)")

        # Fetch teacher info
        teacher = get_teacher_by_user_id(user_id)
        logging.info("Fetched info about teacher")

        # If get_teacher_by_user_id returns a list, use the first element
        if isinstance(teacher, list) and teacher:
            teacher = teacher[0]
    except Exception as e:
        print(f"Error fetching student or teacher: {e}")
        return jsonify({"message": str(e)}), 500

    #insert the class
    try:
        logging.info("inserting new class into db")
        insert_classes(classes)
        logging.info("inserted new class into db")
    except Exception as e:
        print(f"Error inserting class: {e}")
        return jsonify({"message": str(e)}), 500
    

    # Enqueue email job via Cloud Tasks
    try:
        logging.info("Enqueuing email job for new class")

        # Prepare class data
        class_data = [{
            "class_id": c.class_id,
            "started_at": c.started_at.isoformat() if hasattr(c.started_at, 'isoformat') else str(c.started_at),
            "ended_at": c.ended_at.isoformat() if hasattr(c.ended_at, 'isoformat') else str(c.ended_at),
            "comment": c.comment
        } for c in classes]

        # Prepare student data (use already-fetched data)
        students_data = [{
            "firstname_student": student.get('firstname_student'),
            "lastname_student": student.get('lastname_student'),
            "firstname_parent": student.get('firstname_parent'),
            "email_parent": student.get('email_parent')
        } for student in all_students]

        # Prepare teacher data (use already-fetched data)
        teacher_data = {
            "firstname": teacher.get('firstname'),
            "lastname": teacher.get('lastname'),
            "email": teacher.get('email')
        }

        message = {
            "classes": class_data,
            "students": students_data,
            "teacher": teacher_data,
            "groupclass": bool(groupclass),
            "number_of_students": int(number_of_students) if number_of_students else 1,
            "pensum": pensum or [],
        }

        logging.info(f"Enqueuing message: {message}")

        enqueue_email_task("/tasks/send-class-email", message)
        logging.info(f"Email job enqueued successfully. Message: {message}")
    except Exception as e:
        # IMPORTANT: Class is already inserted - don't fail the request
        logging.error(f"Failed to enqueue email job: {e}, but class already inserted")

    return jsonify({"message": "Class successfully inserted"}), 200


@classes_bp.route('/delete-class', methods=["POST"])
@token_required
def delete_class_route(user_id):
    data = request.get_json() or {}
    class_id = data.get('class_id')
    if not class_id:
        return jsonify({"message": "Missing class_id"}), 400
    try:
        delete_class(user_id, class_id)
        return jsonify({"message": "Class successfully deleted"}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500
    

from db.gets import get_students_with_few_classes
from server_routes.email import sendEmailsToTeacherAndStudentAboutFewClasses
@classes_bp.route('/send-email-to-teachers-and-students-with-few-classes', methods=["GET"])
@admin_or_scheduler
def send_email_to_teachers_and_students_with_few_classes_route():
    try:
        teacherStudents = get_students_with_few_classes(days=14)
    except Exception as e:
        logging.exception("Failed to fetch students with few classes")
        return jsonify({"message": str(e)}), 500
    

    #structure the data
    ts = {}
    
    for row in teacherStudents:
        teacher_id = row['teacher_user_id']
        
        # Create teacher entry if not exists
        if teacher_id not in ts:
            ts[teacher_id] = {
                'firstname': row['firstname'],        # teacher firstname
                'lastname': row['lastname'],          # teacher lastname  
                'email': row['email'],                # teacher email row['email']
                'phone': row['phone'],                # teacher phone
                'students': []                         # initialize students list
            }
        
        # Add student to this teacher
        student = {
            'firstname': row['firstname_parent'],
            'lastname': row['lastname_parent'],
            'firstname_student': row['firstname_student'],
            'email': row['email_parent'],           # using parent email as student contact
        }
        
        ts[teacher_id]['students'].append(student)


    try:
        sendEmailsToTeacherAndStudentAboutFewClasses(ts)
        return jsonify({"message": "Emails sent successfully"}), 200
    except Exception as e:
        logging.exception("Failed to send emails to teachers and students about few classes")
        return jsonify({"message": str(e)}), 500
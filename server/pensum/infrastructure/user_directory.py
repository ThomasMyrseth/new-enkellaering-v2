"""Resolves a user's current role from the teachers and students tables."""

from __future__ import annotations

from sqlalchemy import select

from db.models import Student, Teacher
from db.session import session_scope
from pensum.tutoring.domain.chat import Role

ACTIVE = "active"


class SqlUserDirectory:
    """Implements pensum.tutoring.application.ports.UserDirectory.

    The login token carries no role, and one Firebase account can be in both tables,
    so an active teacher wins over an active student.
    """

    def role_of(self, user_id: str) -> Role | None:
        with session_scope() as s:
            teacher_status = s.scalar(select(Teacher.status).where(Teacher.user_id == user_id))
            if teacher_status == ACTIVE:
                return Role.TEACHER
            student_status = s.scalar(select(Student.status).where(Student.user_id == user_id))
            if student_status == ACTIVE:
                return Role.STUDENT
        return None

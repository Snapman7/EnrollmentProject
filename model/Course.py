from typing import List, Dict, Any

from loggingMixin.LoggingMixin import LoggingMixin
from loggingMixin.NotificationMixin import NotificationMixin
from model import Student, Teacher
from model.Enrollabel import Enrollable
from model.Materials import Materials
from model.Reportable import Reportable


class Course(Enrollable, Reportable, LoggingMixin, NotificationMixin):
    """Класс курса"""

    def __init__(self, course_id: str, course_name: str, teacher: Teacher, schedule: str = ""):
        self._course_id = course_id
        self._course_name = course_name
        self._teacher = teacher  # агрегация
        self._students: List[Student] = []  # агрегация
        self._schedule = schedule
        self._materials = Materials()  # композиция

    def get_course_id(self) -> str:
        return self._course_id

    def get_course_name(self) -> str:
        return self._course_name

    def get_teacher(self) -> Teacher:
        return self._teacher

    def get_schedule(self) -> str:
        return self._schedule

    def get_materials(self) -> Materials:
        return self._materials

    def enroll_student(self, student: Student):
        """Реализация интерфейса Enrollable"""
        if student not in self._students:
            self._students.append(student)
            student.add_course(self._course_id)
            self.log_action(f"Студент записан", f"Студент: {student.get_name()}")
            self.send_notification(student, f"Вы записаны на курс '{self._course_name}'")

    def remove_student(self, student: Student):
        if student in self._students:
            self._students.remove(student)
            student.remove_course(self._course_id)
            self.log_action(f"Студент отчислен", f"Студент: {student.get_name()}")

    def get_students(self) -> List[Student]:
        return self._students.copy()

    def generate_report(self) -> str:
        """Реализация интерфейса Reportable"""
        report = f"Отчет по курсу: {self._course_name}\n"
        report += f"Преподаватель: {self._teacher.get_name()}\n"
        report += f"Количество студентов: {len(self._students)}\n"
        report += f"Студенты: {[student.get_name() for student in self._students]}\n"
        report += f"Расписание: {self._schedule}\n"
        return report

    def __str__(self) -> str:
        return f"Курс: {self._course_name}, Преподаватель: {self._teacher.get_name()}, Студентов: {len(self._students)}"

    def to_dict(self) -> Dict[str, Any]:
        return {
            'course_id': self._course_id,
            'course_name': self._course_name,
            'teacher_id': self._teacher.get_person_id(),
            'student_ids': [student.get_person_id() for student in self._students],
            'schedule': self._schedule,
            'materials': self._materials.to_dict()
        }

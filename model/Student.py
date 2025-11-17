from typing import List, Dict, Any
from model.Person import Person
from loggingMixin.LoggingMixin import LoggingMixin
from loggingMixin.NotificationMixin import NotificationMixin


class Student(Person, LoggingMixin, NotificationMixin):
    """Класс студента"""

    def __init__(self, person_id: str, name: str, age: int, email: str, student_id: str):
        super().__init__(person_id, name, age, email)
        self._student_id = student_id
        self._courses: List[str] = []
        self._grades: Dict[str, List[int]] = {}

    def get_student_id(self) -> str:
        return self._student_id

    def get_courses(self) -> List[str]:
        return self._courses.copy()

    def get_grades(self) -> Dict[str, List[int]]:
        return self._grades.copy()

    def add_course(self, course_id: str):
        """Добавить курс студенту"""
        if course_id not in self._courses:
            self._courses.append(course_id)
            self._grades[course_id] = []
            self.log_action(f"Записан на курс", f"Курс: {course_id}")

    def remove_course(self, course_id: str):
        """Удалить курс у студента"""
        if course_id in self._courses:
            self._courses.remove(course_id)
            self._grades.pop(course_id, None)
            self.log_action(f"Отчислен с курса", f"Курс: {course_id}")

    def add_grade(self, course_id: str, grade: int):
        """Добавить оценку по курсу"""
        if course_id in self._grades:
            self._grades[course_id].append(grade)
            self.log_action(f"Получена оценка", f"Курс: {course_id}, Оценка: {grade}")

    def get_average_grade(self, course_id: str) -> float:
        """Получить среднюю оценку по курсу"""
        if course_id in self._grades and self._grades[course_id]:
            return sum(self._grades[course_id]) / len(self._grades[course_id])
        return 0.0

    def get_role(self) -> str:
        return "student"

    def __str__(self) -> str:
        return f"Студент: {self._name}, ID: {self._student_id}, Курсы: {len(self._courses)}"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            'student_id': self._student_id,
            'courses': self._courses,
            'grades': self._grades
        })
        return data

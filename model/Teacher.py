"""
Класс Teacher
"""

from typing import List, Dict, Any
from model.Person import Person
from loggingMixin.LoggingMixin import LoggingMixin
from loggingMixin.NotificationMixin import NotificationMixin


class Teacher(Person, LoggingMixin, NotificationMixin):
    """Класс преподавателя"""

    def __init__(self, person_id: str, name: str, age: int, email: str, teacher_id: str):
        super().__init__(person_id, name, age, email)
        self._teacher_id = teacher_id
        self._subjects: List[str] = []

    def get_teacher_id(self) -> str:
        return self._teacher_id

    def get_subjects(self) -> List[str]:
        return self._subjects.copy()

    def add_subject(self, subject: str):
        """Добавить предмет преподавателю"""
        if subject not in self._subjects:
            self._subjects.append(subject)
            self.log_action(f"Добавлен предмет", f"Предмет: {subject}")

    def remove_subject(self, subject: str):
        """Удалить предмет у преподавателя"""
        if subject in self._subjects:
            self._subjects.remove(subject)
            self.log_action(f"Удален предмет", f"Предмет: {subject}")

    def get_role(self) -> str:
        return "teacher"

    def __str__(self) -> str:
        return f"Преподаватель: {self._name}, ID: {self._teacher_id}, Предметы: {self._subjects}"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            'teacher_id': self._teacher_id,
            'subjects': self._subjects
        })
        return data

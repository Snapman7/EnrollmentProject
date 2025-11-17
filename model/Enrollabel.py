from abc import ABC, abstractmethod


class Enrollable(ABC):
    """Интерфейс для записи на курс"""

    @abstractmethod
    def enroll_student(self, student, course):
        pass


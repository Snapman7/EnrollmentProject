from abc import ABC, abstractmethod

from exceptions.PermissionDeniedError import PermissionDeniedError
from model.Course import Course
from model.Student import Student


class GradeChangeHandler(ABC):
    """Абстрактный обработчик изменения оценок"""

    def __init__(self, successor=None):
        self._successor = successor

    @abstractmethod
    def handle_request(self, student: Student, course_id: str, old_grade: int, new_grade: int) -> bool:
        pass


class TeacherHandler(GradeChangeHandler):
    """Обработчик преподавателя"""

    def handle_request(self, student: Student, course_id: str, old_grade: int, new_grade: int) -> bool:
        if abs(new_grade - old_grade) <= 1:  # Незначительное изменение
            print(f"Преподаватель одобрил изменение оценки с {old_grade} на {new_grade}")
            return True
        elif self._successor:
            return self._successor.handle_request(student, course_id, old_grade, new_grade)
        return False


class DepartmentHeadHandler(GradeChangeHandler):
    """Обработчик заведующего кафедрой"""

    def handle_request(self, student: Student, course_id: str, old_grade: int, new_grade: int) -> bool:
        if abs(new_grade - old_grade) <= 2:  # Среднее изменение
            print(f"Заведующий кафедрой одобрил изменение оценки с {old_grade} на {new_grade}")
            return True
        elif self._successor:
            return self._successor.handle_request(student, course_id, old_grade, new_grade)
        return False


class DeanHandler(GradeChangeHandler):
    """Обработчик декана"""

    def handle_request(self, student: Student, course_id: str, old_grade: int, new_grade: int) -> bool:
        print(f"Декан одобрил изменение оценки с {old_grade} на {new_grade}")
        return True


class EnrollmentProcess(ABC):
    """Абстрактный класс процесса записи на курс"""

    def enroll_student(self, student: Student, course: Course) -> bool:
        """Шаблонный метод"""
        if not self.check_availability(course):
            return False

        if not self.register_student(student, course):
            return False

        self.confirm_enrollment(student, course)
        return True

    @abstractmethod
    def check_availability(self, course: Course) -> bool:
        pass

    @abstractmethod
    def register_student(self, student: Student, course: Course) -> bool:
        pass

    @abstractmethod
    def confirm_enrollment(self, student: Student, course: Course):
        pass


class OnlineEnrollmentProcess(EnrollmentProcess):
    """Процесс онлайн-записи"""

    def check_availability(self, course: Course) -> bool:
        print(f"Проверка доступности курса {course.get_course_name()} онлайн...")
        return len(course.get_students()) < 30  # Максимум 30 студентов

    def register_student(self, student: Student, course: Course) -> bool:
        print(f"Онлайн-регистрация студента {student.get_name()} на курс {course.get_course_name()}")
        course.enroll_student(student)
        return True

    def confirm_enrollment(self, student: Student, course: Course):
        print(f"Онлайн-подтверждение записи отправлено студенту {student.get_name()}")


class OfflineEnrollmentProcess(EnrollmentProcess):
    """Процесс офлайн-записи"""

    def check_availability(self, course: Course) -> bool:
        print(f"Проверка доступности курса {course.get_course_name()} офлайн...")
        return len(course.get_students()) < 25  # Максимум 25 студентов

    def register_student(self, student: Student, course: Course) -> bool:
        print(f"Офлайн-регистрация студента {student.get_name()} на курс {course.get_course_name()}")
        course.enroll_student(student)
        return True

    def confirm_enrollment(self, student: Student, course: Course):
        print(f"Письменное подтверждение записи выдано студенту {student.get_name()}")


def check_permissions(required_role: str):
    """Декоратор для проверки прав доступа"""

    def decorator(func):
        def wrapper(self, *args, **kwargs):
            if not hasattr(self, 'get_role') or self.get_role() != required_role:
                raise PermissionDeniedError(
                    f"Требуется роль '{required_role}', но текущая роль: {getattr(self, 'get_role', 'не определена')()}"
                )
            return func(self, *args, **kwargs)

        return wrapper

    return decorator

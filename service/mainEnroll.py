import json
import logging
from typing import Dict, Optional, List

from exceptions.CourseNotFoundError import CourseNotFoundError
from exceptions.InvalidPersonError import InvalidPersonError
from loggingMixin.LoggingMixin import LoggingMixin
from model.Course import Course
from model.Person import Person
from model.Student import Student
from model.Teacher import Teacher
from service.main import GradeChangeHandler, DeanHandler, DepartmentHeadHandler, TeacherHandler, EnrollmentProcess


class EducationalInstitution(LoggingMixin):
    """Основной класс образовательного учреждения"""

    def __init__(self, name: str):
        self._name = name
        self._persons: Dict[str, Person] = {}
        self._courses: Dict[str, Course] = {}
        self._grade_handler = self._setup_grade_handler()

        # Настройка логирования
        self._setup_logging()

    def _setup_logging(self):
        """Настройка системы логирования"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('educational_institution.log'),
                logging.StreamHandler()
            ]
        )

    def _setup_grade_handler(self) -> GradeChangeHandler:
        """Настройка цепочки обязанностей для изменения оценок"""
        dean = DeanHandler()
        dept_head = DepartmentHeadHandler(dean)
        teacher = TeacherHandler(dept_head)
        return teacher

    def add_person(self, person: Person):
        """Добавить участника в учреждение"""
        self._persons[person.get_person_id()] = person
        self.log_action(f"Добавлен участник", f"Имя: {person.get_name()}, Роль: {person.get_role()}")

    def remove_person(self, person_id: str):
        """Удалить участника из учреждения"""
        if person_id in self._persons:
            person = self._persons[person_id]
            self.log_action(f"Удален участник", f"Имя: {person.get_name()}")
            del self._persons[person_id]

    def add_course(self, course: Course):
        """Добавить курс в учреждение"""
        self._courses[course.get_course_id()] = course
        self.log_action(f"Добавлен курс", f"Название: {course.get_course_name()}")

    def get_person(self, person_id: str) -> Optional[Person]:
        """Получить участника по ID"""
        return self._persons.get(person_id)

    def get_course(self, course_id: str) -> Optional[Course]:
        """Получить курс по ID"""
        return self._courses.get(course_id)

    def get_all_students(self) -> List[Student]:
        """Получить всех студентов"""
        return [p for p in self._persons.values() if isinstance(p, Student)]

    def get_all_teachers(self) -> List[Teacher]:
        """Получить всех преподавателей"""
        return [p for p in self._persons.values() if isinstance(p, Teacher)]

    def search_by_name(self, name: str) -> List[Person]:
        """Поиск участников по имени"""
        return [p for p in self._persons.values() if name.lower() in p.get_name().lower()]

    def change_grade(self, student: Student, course_id: str, old_grade: int, new_grade: int) -> bool:
        """Изменить оценку студента (использует цепочку обязанностей)"""
        return self._grade_handler.handle_request(student, course_id, old_grade, new_grade)

    def enroll_student_to_course(self, student_id: str, course_id: str, process: EnrollmentProcess) -> bool:
        """Записать студента на курс (использует шаблонный метод)"""
        student = self.get_person(student_id)
        course = self.get_course(course_id)

        if not student or not isinstance(student, Student):
            raise InvalidPersonError("Студент не найден")
        if not course:
            raise CourseNotFoundError("Курс не найден")

        return process.enroll_student(student, course)

    def generate_institution_report(self) -> str:
        """Сгенерировать отчет по учреждению"""
        report = f"Отчет образовательного учреждения: {self._name}\n"
        report += f"Всего участников: {len(self._persons)}\n"
        report += f"Студентов: {len(self.get_all_students())}\n"
        report += f"Преподавателей: {len(self.get_all_teachers())}\n"
        report += f"Курсов: {len(self._courses)}\n"

        for course in self._courses.values():
            report += f"\n{course.generate_report()}"

        return report

    def save_to_file(self, filename: str):
        """Сохранить данные в файл JSON"""
        data = {
            'name': self._name,
            'persons': [person.to_dict() for person in self._persons.values()],
            'courses': [course.to_dict() for course in self._courses.values()]
        }

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        self.log_action(f"Данные сохранены", f"Файл: {filename}")

    def load_from_file(self, filename: str):
        """Загрузить данные из файла JSON"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)

            self._name = data['name']
            self._persons.clear()
            self._courses.clear()

            # Загрузка участников
            for person_data in data['persons']:
                person = Person.from_dict(person_data)
                self._persons[person.get_person_id()] = person

            # Загрузка курсов (требует дополнительной логики для восстановления связей)
            self.log_action(f"Данные загружены", f"Файл: {filename}")

        except FileNotFoundError:
            raise CourseNotFoundError(f"Файл не найден: {filename}")
        except Exception as e:
            raise InvalidPersonError(f"Ошибка загрузки данных: {str(e)}")

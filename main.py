#!/usr/bin/env python3
"""
Основной файл для запуска системы управления образовательным учреждением
"""

import logging
import os
import sys

# Добавляем путь к src в sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from service.mainEnroll import EducationalInstitution
from factories.person.PersonFactory import PersonFactory
from service.main import OnlineEnrollmentProcess
from service.main import check_permissions
from exceptions.PermissionDeniedError import PermissionDeniedError


def setup_logging():
    """Настройка системы логирования"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('educational_institution.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )


def demo_basic_functionality():
    """Демонстрация базовой функциональности системы"""

    # Создание образовательного учреждения
    university = EducationalInstitution("Технический Университет")

    print("=== ДЕМО СИСТЕМЫ УПРАВЛЕНИЯ ОБРАЗОВАТЕЛЬНЫМ УЧРЕЖДЕНИЕМ ===\n")

    # Создание участников через фабрику
    try:
        print("1. СОЗДАНИЕ УЧАСТНИКОВ")
        student1 = PersonFactory.create_person(
            "student",
            name="Иван Петров",
            age=20,
            email="ivan@university.ru"
        )

        student2 = PersonFactory.create_person(
            "student",
            name="Мария Сидорова",
            age=19,
            email="maria@university.ru"
        )

        teacher1 = PersonFactory.create_person(
            "teacher",
            name="Доктор Смит",
            age=45,
            email="smith@university.ru"
        )

        # Добавление участников в учреждение
        university.add_person(student1)
        university.add_person(student2)
        university.add_person(teacher1)

        print(f"✅ Созданы: {student1}, {student2}, {teacher1}\n")

        # Создание курса
        print("2. СОЗДАНИЕ КУРСОВ")
        from src.core.course import Course
        course1 = Course("CS101", "Программирование на Python", teacher1, "Пн 10:00-12:00")
        university.add_course(course1)

        # Добавление материалов курса
        course1.get_materials().add_material("Лекция 1", "Введение в Python")
        course1.get_materials().add_material("Лекция 2", "Типы данных и структуры")

        print(f"✅ Создан курс: {course1}\n")

        # Запись студентов на курс
        print("3. ЗАПИСЬ НА КУРСЫ")
        online_process = OnlineEnrollmentProcess()
        university.enroll_student_to_course(student1.get_person_id(), course1.get_course_id(), online_process)
        university.enroll_student_to_course(student2.get_person_id(), course1.get_course_id(), online_process)

        print("✅ Студенты записаны на курс\n")

        # Работа с оценками
        print("4. СИСТЕМА ОЦЕНОК")
        student1.add_grade("CS101", 5)
        student1.add_grade("CS101", 4)
        student2.add_grade("CS101", 3)

        print(f"✅ Оценки добавлены. Оценки Ивана: {student1.get_grades()}\n")

        # Демонстрация цепочки обязанностей для изменения оценок
        print("5. ЦЕПОЧКА ОБЯЗАННОСТЕЙ (ИЗМЕНЕНИЕ ОЦЕНОК)")
        university.change_grade(student2, "CS101", 3, 4)  # Незначительное изменение
        university.change_grade(student2, "CS101", 4, 2)  # Среднее изменение  
        university.change_grade(student2, "CS101", 2, 5)  # Значительное изменение
        print()

        # Демонстрация проверки прав доступа
        print("6. ПРОВЕРКА ПРАВ ДОСТУПА")
        try:
            @check_permissions("teacher")
            def modify_course(teacher):
                print(f"✅ Преподаватель {teacher.get_name()} изменяет курс")

            modify_course(teacher1)  # Должно работать

            @check_permissions("admin")
            def admin_function(user):
                print("Админ функция")

            admin_function(teacher1)  # Должно вызвать исключение

        except PermissionDeniedError as e:
            print(f"❌ Ошибка прав доступа: {e}\n")

        # Генерация отчетов
        print("7. ГЕНЕРАЦИЯ ОТЧЕТОВ")
        print(course1.generate_report())

        # Сравнение участников
        print("8. СРАВНЕНИЕ УЧАСТНИКОВ")
        print(f"{student1.get_name()} старше {student2.get_name()}: {student1 > student2}")
        print(f"{student1.get_name()} младше {student2.get_name()}: {student1 < student2}")
        print()

        # Поиск
        print("9. ПОИСК УЧАСТНИКОВ")
        found_persons = university.search_by_name("Иван")
        for person in found_persons:
            print(f"🔍 Найден: {person}")
        print()

        # Сохранение данных
        print("10. СЕРИАЛИЗАЦИЯ ДАННЫХ")
        university.save_to_file("university_data.json")
        print("✅ Данные сохранены в university_data.json\n")

        # Отчет по учреждению
        print("11. ОТЧЕТ ПО УЧРЕЖДЕНИЮ")
        print(university.generate_institution_report())

        # Демонстрация доступных типов
        print("12. ДОСТУПНЫЕ ТИПЫ УЧАСТНИКОВ")
        available_types = PersonFactory.get_available_types()
        print(f"Доступные типы: {available_types}")

    except Exception as e:
        print(f"❌ Ошибка в демо: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    setup_logging()
    demo_basic_functionality()

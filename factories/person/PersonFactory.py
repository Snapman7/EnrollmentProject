"""
Фабричные методы для создания объектов
"""

import uuid
from metaclass.PersonMeta import PersonMeta
from exceptions.InvalidPersonError import InvalidPersonError


class PersonFactory:
    """Фабрика для создания участников"""

    @staticmethod
    def create_person(person_type: str, **kwargs):
        """
        Создать участника указанного типа

        Args:
            person_type: Тип участника ('student', 'teacher')
            **kwargs: Параметры для создания

        Returns:
            Объект Person

        Raises:
            InvalidPersonError: Если тип неизвестен или параметры некорректны
        """
        # Получаем класс из реестра метакласса
        person_class = PersonMeta.get_class(person_type)
        if not person_class:
            raise InvalidPersonError(f"Неизвестный тип участника: {person_type}")

        # Общие параметры
        common_params = {
            'person_id': kwargs.get('person_id', str(uuid.uuid4())),
            'name': kwargs['name'],
            'age': kwargs['age'],
            'email': kwargs['email']
        }

        # Специфические параметры для каждого типа
        if person_type == "student":
            specific_params = {
                'student_id': kwargs.get('student_id', str(uuid.uuid4()))
            }
        elif person_type == "teacher":
            specific_params = {
                'teacher_id': kwargs.get('teacher_id', str(uuid.uuid4()))
            }
        else:
            raise InvalidPersonError(f"Неподдерживаемый тип: {person_type}")

        # Объединяем параметры и создаем объект
        all_params = {**common_params, **specific_params}
        return person_class(**all_params)

    @staticmethod
    def get_available_types():
        """Получить доступные типы участников"""
        registry = PersonMeta.get_registered_classes()
        return list(registry.keys())

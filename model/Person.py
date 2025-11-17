from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from exceptions.InvalidPersonError import InvalidPersonError
from metaclass.PersonMeta import PersonMeta


class Person(ABC, metaclass=PersonMeta):
    """Абстрактный класс для всех участников образовательного процесса"""

    def __init__(self, person_id: str, name: str, age: int, email: str):
        self._person_id = person_id
        self._name = name
        self._age = age
        self._email = email

        # Валидация данных
        if age < 0 or age > 150:
            raise InvalidPersonError(f"Некорректный возраст: {age}")
        if '@' not in email:
            raise InvalidPersonError(f"Некорректный email: {email}")

    # Геттеры
    def get_person_id(self) -> str:
        return self._person_id

    def get_name(self) -> str:
        return self._name

    def get_age(self) -> int:
        return self._age

    def get_email(self) -> str:
        return self._email

    # Сеттеры
    def set_name(self, name: str):
        self._name = name

    def set_age(self, age: int):
        if age < 0 or age > 150:
            raise InvalidPersonError(f"Некорректный возраст: {age}")
        self._age = age

    def set_email(self, email: str):
        if '@' not in email:
            raise InvalidPersonError(f"Некорректный email: {email}")
        self._email = email

    @abstractmethod
    def get_role(self) -> str:
        """Абстрактный метод для получения роли"""
        pass

    def __str__(self) -> str:
        return f"Человек: {self._name}, Возраст: {self._age}, Email: {self._email}"

    # Методы сравнения
    def __eq__(self, other) -> bool:
        if not isinstance(other, Person):
            return False
        return self._age == other._age

    def __lt__(self, other) -> bool:
        if not isinstance(other, Person):
            return NotImplemented
        return self._age < other._age

    def __gt__(self, other) -> bool:
        if not isinstance(other, Person):
            return NotImplemented
        return self._age > other._age

    # Методы для сериализации
    def to_dict(self) -> Dict[str, Any]:
        """Преобразовать объект в словарь"""
        return {
            'person_id': self._person_id,
            'name': self._name,
            'age': self._age,
            'email': self._email,
            'type': self.__class__.__name__.lower()
        }
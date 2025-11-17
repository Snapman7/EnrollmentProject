class PersonMeta(type):
    """Метакласс для автоматической регистрации подклассов Person"""
    _registry = {}

    def __init__(cls, name, bases, attrs):
        super().__init__(name, bases, attrs)
        if name != 'Person':  # Не регистрируем абстрактный класс
            cls._registry[name.lower()] = cls
            # Также регистрируем по роли
            if hasattr(cls, 'get_role'):
                cls._registry[cls.get_role()] = cls

    @classmethod
    def get_class(cls, class_name):
        """Получить класс по имени"""
        return cls._registry.get(class_name.lower())

    @classmethod
    def get_registered_classes(cls):
        """Получить все зарегистрированные классы"""
        return cls._registry.copy()

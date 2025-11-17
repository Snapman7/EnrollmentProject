from abc import ABC


class Reportable(ABC):
    """Интерфейс для генерации отчетов"""

    @abstractmethod
    def generate_report(self) -> str:
        pass

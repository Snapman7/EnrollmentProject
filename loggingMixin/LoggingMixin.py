import logging


class LoggingMixin:
    """Миксин для логирования действий"""

    def log_action(self, action: str, details: str = ""):
        logger = logging.getLogger(self.__class__.__name__)
        logger.info(f"{self.__class__.__name__}: {action}. {details}")
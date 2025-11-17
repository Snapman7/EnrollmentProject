from loggingMixin.LoggingMixin import LoggingMixin


class NotificationMixin(LoggingMixin):
    """Миксин для отправки уведомлений"""

    def send_notification(self, recipient, message: str):
        print(f"Уведомление для {recipient.get_name()}: {message}")
        self.log_action(f"Отправлено уведомление", f"Получатель: {recipient.get_name()}")

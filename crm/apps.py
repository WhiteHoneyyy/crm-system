from django.apps import AppConfig


class CrmConfig(AppConfig):
    """Конфигурация приложения CRM."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'crm'

    def ready(self):
        """Подключает обработчики сигналов CRM."""
        from . import signals  # pylint: disable=import-outside-toplevel,unused-import

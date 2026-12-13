from django.apps import AppConfig


class ContractsConfig(AppConfig):
    """Управление контрактами."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'contracts'

    def ready(self):
        """Подключает обработчики документов."""
        # pylint: disable=import-outside-toplevel,unused-import
        from . import signals

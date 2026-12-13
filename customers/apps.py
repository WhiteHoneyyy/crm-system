from django.apps import AppConfig


class CustomersConfig(AppConfig):
    """Управление активными клиентами."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'customers'

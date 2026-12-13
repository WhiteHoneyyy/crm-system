from django.apps import AppConfig


class UsersConfig(AppConfig):
    """Управление пользователями и авторизацией."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'

from django.apps import AppConfig


class CrmConfig(AppConfig):
    """Legacy CRM migration configuration."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "crm"

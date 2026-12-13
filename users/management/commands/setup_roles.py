from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand
from django.db import transaction

ROLE_PERMISSIONS = {
    "Администратор": {
        "auth": {
            "user": ("add", "view", "change"),
            "group": ("add", "view", "change"),
            "permission": ("view",),
        },
    },
    "Оператор": {
        "leads": {
            "lead": ("add", "view", "change"),
        },
    },
    "Маркетолог": {
        "products": {
            "product": ("add", "view", "change", "delete"),
        },
        "advertisements": {
            "advertisement": ("add", "view", "change", "delete"),
        },
    },
    "Менеджер": {
        "leads": {
            "lead": ("view",),
        },
        "contracts": {
            "contract": ("add", "view", "change", "delete"),
        },
        "customers": {
            "customer": ("add", "view", "change", "delete"),
        },
    },
}


class Command(BaseCommand):
    """Создание стандартных ролей CRM."""

    help = "Создаёт группы пользователей и назначает разрешения."

    @transaction.atomic
    def handle(self, *args, **options):
        for role_name, applications in ROLE_PERMISSIONS.items():
            group, _ = Group.objects.get_or_create(name=role_name)
            permissions = []

            for app_label, model_permissions in applications.items():
                for model, actions in model_permissions.items():
                    for action in actions:
                        permission = Permission.objects.get(
                            content_type__app_label=app_label,
                            content_type__model=model,
                            codename=f"{action}_{model}",
                        )
                        permissions.append(permission)

            group.permissions.set(permissions)

            self.stdout.write(
                self.style.SUCCESS(
                    f"{role_name}: {len(permissions)} permissions"
                )
            )

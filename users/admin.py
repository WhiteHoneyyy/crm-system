from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import Group, Permission

from common.constants import CRM_APPLICATIONS

User = get_user_model()



WORKER_ROLES = ("Оператор", "Маркетолог", "Менеджер")


class CRMUserAdmin(UserAdmin):
    """Управление пользователями с ограничением привилегий."""

    def get_queryset(self, request):
        queryset = super().get_queryset(request)

        if request.user.is_superuser:
            return queryset

        return queryset.filter(
            is_staff=False,
            is_superuser=False,
        ).exclude(
            groups__name="Администратор",
        ).exclude(
            groups__permissions__content_type__app_label="auth",
        ).exclude(
            user_permissions__content_type__app_label="auth",
        ).distinct()

    def get_fieldsets(self, request, obj=None):
        if request.user.is_superuser or obj is None:
            return super().get_fieldsets(request, obj)

        return (
            (None, {
                "fields": ("username", "password"),
            }),
            ("Личные данные", {
                "fields": ("first_name", "last_name", "email"),
            }),
            ("Разрешения", {
                "fields": (
                    "is_active",
                    "groups",
                    "user_permissions",
                ),
            }),
        )

    def formfield_for_manytomany(
        self, db_field, request, **kwargs
    ):
        if not request.user.is_superuser:
            if db_field.name == "groups":
                kwargs["queryset"] = Group.objects.filter(
                    name__in=WORKER_ROLES,
                ).exclude(
                    permissions__content_type__app_label="auth",
                )

            elif db_field.name == "user_permissions":
                kwargs["queryset"] = Permission.objects.filter(
                    content_type__app_label__in=CRM_APPLICATIONS,
                )

        return super().formfield_for_manytomany(
            db_field, request, **kwargs
        )


class CRMGroupAdmin(admin.ModelAdmin):
    """Защита системных групп CRM."""

    filter_horizontal = ("permissions",)

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser


admin.site.unregister(User)
admin.site.unregister(Group)

admin.site.register(User, CRMUserAdmin)
admin.site.register(Group, CRMGroupAdmin)

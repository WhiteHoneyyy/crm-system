# Pytest fixtures are injected by argument name.
# pylint: disable=redefined-outer-name,unused-argument

import pytest

from django.contrib.auth.models import Group
from django.core.management import call_command
from django.db import connection
from django.urls import reverse


@pytest.fixture
def roles(db):
    """Создаёт стандартные роли CRM."""
    call_command("setup_roles")


def test_postgresql(db):
    """Проверяет использование PostgreSQL."""
    assert connection.vendor == "postgresql"


def test_roles_created(roles):
    """Проверяет наличие четырёх ролей."""
    assert set(Group.objects.values_list("name", flat=True)) == {
        "Администратор",
        "Оператор",
        "Маркетолог",
        "Менеджер",
    }


def test_anonymous_home(client):
    """Запрещает доступ без авторизации."""
    assert client.get(reverse("home")).status_code == 302


def test_login_page(client):
    """Проверяет доступность страницы входа."""
    assert client.get(reverse("login")).status_code == 200


def test_authenticated_home(client, django_user_model):
    """Проверяет главную страницу после авторизации."""
    user = django_user_model.objects.create_user(username="worker")
    client.force_login(user)

    assert client.get(reverse("home")).status_code == 200


def test_logout_get(client, django_user_model):
    """Запрещает выход через GET."""
    user = django_user_model.objects.create_user(username="worker")
    client.force_login(user)

    assert client.get(reverse("logout")).status_code == 405


def test_logout_post(client, django_user_model):
    """Проверяет выход через POST."""
    user = django_user_model.objects.create_user(username="worker")
    client.force_login(user)

    assert client.post(reverse("logout")).status_code == 302
    assert client.get(reverse("home")).status_code == 302


@pytest.mark.parametrize(
    "role",
    ["Администратор", "Оператор", "Маркетолог", "Менеджер"],
)
def test_statistics_access(
    client, django_user_model, roles, role
):
    """Проверяет доступ всех ролей к статистике."""
    user = django_user_model.objects.create_user(username="worker")
    user.groups.add(Group.objects.get(name=role))
    client.force_login(user)

    assert client.get(reverse("ads-statistic")).status_code == 200


def test_statistics_without_role(client, django_user_model):
    """Запрещает просмотр статистики без рабочей роли."""
    user = django_user_model.objects.create_user(username="worker")
    client.force_login(user)

    assert client.get(reverse("ads-statistic")).status_code == 403

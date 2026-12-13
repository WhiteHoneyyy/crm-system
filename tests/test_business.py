# Pytest fixtures are injected by argument name.
# pylint: disable=redefined-outer-name,unused-argument

from datetime import date, timedelta
from decimal import Decimal

import pytest
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.urls import reverse

from advertisements.models import Advertisement
from contracts.models import Contract
from customers.models import Customer
from leads.models import Lead
from products.models import Product


@pytest.fixture
def employee(db, django_user_model):
    """Создаёт сотрудников с указанной ролью."""
    call_command("setup_roles")

    def create(role):
        user = django_user_model.objects.create_user(username=role)
        user.groups.add(Group.objects.get(name=role))
        return user

    return create


@pytest.fixture
def product(db):
    """Создаёт тестовую услугу."""
    return Product.objects.create(
        name="Test service",
        description="Test description",
        price=Decimal("1500.00"),
    )


@pytest.fixture
def advertisement(product):
    """Создаёт тестовую рекламную кампанию."""
    return Advertisement.objects.create(
        name="Test campaign",
        product=product,
        channel="Internet",
        budget=Decimal("10000.00"),
    )


@pytest.fixture
def lead(advertisement):
    """Создаёт потенциального клиента."""
    return Lead.objects.create(
        full_name="Test Client",
        phone="+70000000000",
        email="client@example.com",
        advertisement=advertisement,
    )


@pytest.fixture
def contract(product):
    """Создаёт тестовый контракт."""
    return Contract.objects.create(
        name="Test contract",
        product=product,
        document="contracts/test.pdf",
        start_date=date.today(),
        duration=timedelta(days=30),
        amount=Decimal("50000.00"),
    )


def test_product_crud(client, employee):
    """Проверяет создание, просмотр и изменение услуги."""
    client.force_login(employee("Маркетолог"))

    data = {
        "name": "New service",
        "description": "Description",
        "price": "1000.00",
    }

    assert client.post(reverse("products-create"), data).status_code == 302

    service = Product.objects.get(name=data["name"])
    args = [service.pk]

    assert client.get(
        reverse("products-detail", args=args)
    ).status_code == 200

    data["price"] = "2000.00"

    assert client.post(
        reverse("products-edit", args=args), data
    ).status_code == 302

    service.refresh_from_db()
    assert service.price == Decimal("2000.00")

    assert client.post(
        reverse("products-delete", args=args)
    ).status_code == 302

    assert not Product.objects.filter(pk=service.pk).exists()


def test_product_access_denied(client, employee):
    """Запрещает оператору просмотр услуг."""
    client.force_login(employee("Оператор"))
    assert client.get(reverse("products-list")).status_code == 403


def test_protected_product(client, employee, advertisement):
    """Защищает услугу, связанную с рекламной кампанией."""
    client.force_login(employee("Маркетолог"))
    product_id = advertisement.product_id

    response = client.post(
        reverse("products-delete", args=[product_id])
    )

    assert response.status_code == 409
    assert Product.objects.filter(pk=product_id).exists()


def test_advertisement_update(client, employee, advertisement):
    """Проверяет завершение рекламной кампании."""
    client.force_login(employee("Маркетолог"))

    response = client.post(
        reverse("ads-edit", args=[advertisement.pk]),
        {
            "name": advertisement.name,
            "product": advertisement.product_id,
            "channel": advertisement.channel,
            "budget": "15000.00",
        },
    )

    assert response.status_code == 302
    advertisement.refresh_from_db()
    assert not advertisement.is_active
    assert advertisement.budget == Decimal("15000.00")


def test_lead_create(client, employee, advertisement):
    """Проверяет создание лида оператором."""
    client.force_login(employee("Оператор"))

    response = client.post(
        reverse("leads-create"),
        {
            "full_name": "New Client",
            "phone": "+70000000000",
            "email": "new@example.com",
            "advertisement": advertisement.pk,
        },
    )

    assert response.status_code == 302
    assert Lead.objects.filter(full_name="New Client").exists()


def test_manager_cannot_edit_lead(client, employee, lead):
    """Запрещает менеджеру редактировать лида."""
    client.force_login(employee("Менеджер"))

    assert client.get(
        reverse("leads-edit", args=[lead.pk])
    ).status_code == 403


def test_customer_conversion(client, employee, lead, contract):
    """Проверяет перевод потенциального клиента в активного."""
    client.force_login(employee("Менеджер"))

    url = reverse("customers-create", args=[lead.pk])

    response = client.get(url)
    assert response.status_code == 200
    assert response.context["form"].fields["lead"].disabled

    assert client.post(
        url, {"contract": contract.pk}
    ).status_code == 302

    customer = Customer.objects.get(lead=lead)
    assert customer.contract_id == contract.pk

    assert client.get(url).status_code == 404


def test_customer_delete(client, employee, lead, contract):
    """Сохраняет лида и контракт при удалении активного клиента."""
    customer = Customer.objects.create(
        lead=lead,
        contract=contract,
    )

    client.force_login(employee("Менеджер"))

    response = client.post(
        reverse("customers-delete", args=[customer.pk])
    )

    assert response.status_code == 302
    assert not Customer.objects.filter(pk=customer.pk).exists()
    assert Lead.objects.filter(pk=lead.pk).exists()
    assert Contract.objects.filter(pk=contract.pk).exists()


def test_contract_access_denied(client, employee, contract):
    """Запрещает оператору доступ к документам."""
    client.force_login(employee("Оператор"))

    assert client.get(
        reverse("contracts-detail", args=[contract.pk])
    ).status_code == 403

    assert client.get(
        reverse("contracts-download", args=[contract.pk])
    ).status_code == 403


def test_statistics_calculation(client, employee, lead, contract):
    """Проверяет расчёт эффективности рекламной кампании."""
    Customer.objects.create(lead=lead, contract=contract)

    client.force_login(employee("Маркетолог"))

    response = client.get(reverse("ads-statistic"))

    assert response.status_code == 200

    result = next(
        item for item in response.context["ads"]
        if item.pk == lead.advertisement_id
    )

    assert result.leads_count == 1
    assert result.customers_count == 1
    assert result.revenue == Decimal("50000.00")
    assert result.profit == Decimal("5.00")

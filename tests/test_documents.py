"""Тесты хранения и очистки документов."""

from datetime import date, timedelta
from decimal import Decimal

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import transaction

from contracts.models import Contract
from products.models import Product

pytestmark = pytest.mark.django_db(transaction=True)


@pytest.fixture(name="document_contract")
def fixture_document_contract(settings, tmp_path):
    """Создаёт контракт во временном файловом хранилище."""
    settings.MEDIA_ROOT = tmp_path

    product = Product.objects.create(
        name="Test service",
        description="Test description",
        price=Decimal("1000.00"),
    )

    return Contract.objects.create(
        name="Test contract",
        product=product,
        document=SimpleUploadedFile(
            "original.pdf", b"%PDF-1.4 test document"
        ),
        start_date=date.today(),
        duration=timedelta(days=30),
        amount=Decimal("1000.00"),
    )


def test_document_replacement(document_contract):
    """Удаляет старый документ после замены."""
    old_path = document_contract.document.path
    storage = document_contract.document.storage
    old_name = document_contract.document.name

    assert storage.exists(old_name), old_path

    document_contract.document = SimpleUploadedFile(
        "replacement.pdf", b"%PDF-1.4 replacement"
    )
    document_contract.save()

    assert not storage.exists(old_name)
    assert storage.exists(document_contract.document.name)


def test_document_deletion(document_contract):
    """Удаляет документ вместе с контрактом."""
    storage = document_contract.document.storage
    name = document_contract.document.name

    assert storage.exists(name)

    document_contract.delete()

    assert not storage.exists(name)


def test_shared_document_preserved(document_contract):
    """Не удаляет файл, используемый другим контрактом."""
    storage = document_contract.document.storage
    name = document_contract.document.name

    Contract.objects.create(
        name="Second contract",
        product=document_contract.product,
        document=name,
        start_date=date.today(),
        duration=timedelta(days=30),
        amount=Decimal("1000.00"),
    )

    document_contract.delete()

    assert storage.exists(name)


def test_document_rollback(document_contract):
    """Сохраняет документ при откате транзакции."""
    storage = document_contract.document.storage
    name = document_contract.document.name
    contract_id = document_contract.pk

    with transaction.atomic():
        document_contract.delete()
        transaction.set_rollback(True)

    assert storage.exists(name)
    assert Contract.objects.filter(pk=contract_id).exists()

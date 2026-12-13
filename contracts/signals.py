"""Автоматическая очистка документов контрактов."""

# Аргумент sender предусмотрен интерфейсом сигналов Django.
# pylint: disable=unused-argument,protected-access

from django.db import transaction
from django.db.models.signals import post_delete, post_save, pre_save
from django.dispatch import receiver

from .models import Contract


def schedule_document_cleanup(name, storage, using):
    """Удаляет неиспользуемый файл после завершения транзакции."""
    if not name:
        return

    def cleanup():
        exists = Contract.objects.using(using).filter(
            document=name
        ).exists()

        if not exists:
            storage.delete(name)

    transaction.on_commit(cleanup, using=using)


@receiver(pre_save, sender=Contract)
def remember_previous_document(sender, instance, using, **kwargs):
    """Запоминает предыдущий документ перед сохранением."""
    instance._previous_document = None

    if not instance.pk or kwargs.get("raw"):
        return

    previous = sender.objects.using(using).filter(
        pk=instance.pk
    ).first()

    if previous:
        instance._previous_document = previous.document


@receiver(post_save, sender=Contract)
def cleanup_replaced_document(sender, instance, using, **kwargs):
    """Планирует очистку после сохранения контракта."""
    previous = getattr(instance, "_previous_document", None)

    if previous and previous.name != instance.document.name:
        schedule_document_cleanup(
            previous.name,
            previous.storage,
            using,
        )


@receiver(post_delete, sender=Contract)
def cleanup_deleted_document(sender, instance, using, **kwargs):
    """Планирует удаление документа удалённого контракта."""
    schedule_document_cleanup(
        instance.document.name,
        instance.document.storage,
        using,
    )

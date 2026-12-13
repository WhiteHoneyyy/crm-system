from django.db import models

from contracts.models import Contract
from leads.models import Lead


class Customer(models.Model):
    """Активный клиент с заключённым контрактом."""

    lead = models.OneToOneField(
        Lead,
        on_delete=models.PROTECT,
        related_name="customer",
        verbose_name="Потенциальный клиент",
    )
    contract = models.OneToOneField(
        Contract,
        on_delete=models.PROTECT,
        related_name="customer",
        verbose_name="Контракт",
    )

    class Meta:
        db_table = "crm_customer"
        verbose_name = "Активный клиент"
        verbose_name_plural = "Активные клиенты"
        ordering = ["lead__full_name"]

    def __str__(self):
        return self.lead.full_name

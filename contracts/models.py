from datetime import timedelta
from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models

from products.models import Product


class Contract(models.Model):
    """Контракт на предоставление услуги."""

    name = models.CharField("Название", max_length=255)
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="contracts",
        verbose_name="Услуга",
    )
    document = models.FileField(
        "Документ",
        upload_to="contracts/",
    )
    start_date = models.DateField("Дата заключения")
    duration = models.DurationField(
        "Период действия",
        validators=[MinValueValidator(timedelta(days=1))],
    )
    amount = models.DecimalField(
        "Сумма",
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )

    class Meta:
        db_table = "crm_contract"
        verbose_name = "Контракт"
        verbose_name_plural = "Контракты"
        ordering = ["name"]

    def __str__(self):
        return self.name

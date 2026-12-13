from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models

from products.models import Product


class Advertisement(models.Model):
    """Рекламная кампания."""

    name = models.CharField("Название", max_length=255)
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="advertisements",
        verbose_name="Услуга",
    )
    channel = models.CharField(
        "Канал продвижения",
        max_length=255,
    )
    budget = models.DecimalField(
        "Рекламный бюджет",
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    is_active = models.BooleanField(
        "Активная кампания",
        default=True,
    )

    class Meta:
        db_table = "crm_advertisement"
        verbose_name = "Рекламная кампания"
        verbose_name_plural = "Рекламные кампании"
        ordering = ["name"]

    def __str__(self):
        return self.name

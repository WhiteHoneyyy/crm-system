from django.db import models

from advertisements.models import Advertisement


class Lead(models.Model):
    """Потенциальный клиент."""

    full_name = models.CharField("Ф. И. О.", max_length=255)
    phone = models.CharField("Телефон", max_length=32)
    email = models.EmailField("Email")
    advertisement = models.ForeignKey(
        Advertisement,
        on_delete=models.PROTECT,
        related_name="leads",
        verbose_name="Рекламная кампания",
    )

    class Meta:
        db_table = "crm_lead"
        verbose_name = "Потенциальный клиент"
        verbose_name_plural = "Потенциальные клиенты"
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name

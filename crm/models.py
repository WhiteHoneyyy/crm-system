from datetime import timedelta
from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Product(models.Model):
    """Предоставляемая компанией услуга."""

    name = models.CharField("Название", max_length=255)
    description = models.TextField("Описание")
    price = models.DecimalField(
        "Стоимость",
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        ordering = ["name"]

    def __str__(self):
        return self.name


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
        verbose_name = "Рекламная кампания"
        verbose_name_plural = "Рекламные кампании"
        ordering = ["name"]

    def __str__(self):
        return self.name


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
        verbose_name = "Потенциальный клиент"
        verbose_name_plural = "Потенциальные клиенты"
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name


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
        verbose_name = "Контракт"
        verbose_name_plural = "Контракты"
        ordering = ["name"]

    def __str__(self):
        return self.name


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
        verbose_name = "Активный клиент"
        verbose_name_plural = "Активные клиенты"
        ordering = ["lead__full_name"]

    def __str__(self):
        return self.lead.full_name

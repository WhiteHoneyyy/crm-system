from decimal import Decimal

from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin,
)
from django.db.models import Count, Sum
from django.views.generic import ListView

from .models import Advertisement


class AdvertisementStatisticsView(
    LoginRequiredMixin, UserPassesTestMixin, ListView
):
    """Статистика эффективности рекламных кампаний."""

    model = Advertisement
    template_name = "ads/ads-statistic.html"
    context_object_name = "ads"

    def test_func(self):
        """Доступ для всех четырёх ролей CRM."""
        user = self.request.user

        return user.is_superuser or user.groups.filter(
            name__in=(
                "Администратор",
                "Оператор",
                "Маркетолог",
                "Менеджер",
            )
        ).exists()

    def get_queryset(self):
        """Подсчёт клиентов и доходов по каждой кампании."""
        advertisements = super().get_queryset().annotate(
            leads_count=Count("leads"),
            customers_count=Count("leads__customer"),
            revenue=Sum(
                "leads__customer__contract__amount",
                default=Decimal("0.00"),
            ),
        )

        for advertisement in advertisements:
            if advertisement.budget:
                advertisement.profit = (
                    advertisement.revenue / advertisement.budget
                ).quantize(Decimal("0.01"))
            else:
                advertisement.profit = None

        return advertisements

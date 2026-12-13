from django.contrib.auth.mixins import (LoginRequiredMixin,
                                        PermissionRequiredMixin)
from django.urls import reverse_lazy
from django.views.generic import (CreateView, DeleteView, DetailView, ListView,
                                  UpdateView)

from common.mixins import ProtectedDeleteMixin

from .models import Advertisement


class AdvertisementListView(
    LoginRequiredMixin, PermissionRequiredMixin, ListView
):
    """Список рекламных кампаний."""

    model = Advertisement
    template_name = "ads/ads-list.html"
    context_object_name = "ads"
    permission_required = "advertisements.view_advertisement"


class AdvertisementDetailView(
    LoginRequiredMixin, PermissionRequiredMixin, DetailView
):
    """Детальная информация о рекламной кампании."""

    model = Advertisement
    template_name = "ads/ads-detail.html"
    permission_required = "advertisements.view_advertisement"


class AdvertisementCreateView(
    LoginRequiredMixin, PermissionRequiredMixin, CreateView
):
    """Создание рекламной кампании."""

    model = Advertisement
    fields = ("name", "product", "channel", "budget", "is_active")
    template_name = "ads/ads-create.html"
    permission_required = "advertisements.add_advertisement"
    success_url = reverse_lazy("ads-list")


class AdvertisementUpdateView(
    LoginRequiredMixin, PermissionRequiredMixin, UpdateView
):
    """Редактирование рекламной кампании."""

    model = Advertisement
    fields = ("name", "product", "channel", "budget", "is_active")
    template_name = "ads/ads-edit.html"
    permission_required = "advertisements.change_advertisement"
    success_url = reverse_lazy("ads-list")


class AdvertisementDeleteView(
    LoginRequiredMixin, PermissionRequiredMixin,
    ProtectedDeleteMixin, DeleteView
):
    """Удаление рекламной кампании."""

    model = Advertisement
    template_name = "ads/ads-delete.html"
    permission_required = "advertisements.delete_advertisement"
    success_url = reverse_lazy("ads-list")

    protected_error_message = 'Нельзя удалить кампанию, связанную с клиентами.'

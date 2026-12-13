from django.contrib.auth.mixins import (LoginRequiredMixin,
                                        PermissionRequiredMixin)
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import (CreateView, DeleteView, DetailView, ListView,
                                  UpdateView)

from common.mixins import ProtectedDeleteMixin

from .forms import ContractForm
from .models import Contract


class ContractListView(
    LoginRequiredMixin, PermissionRequiredMixin, ListView
):
    """Список контрактов."""

    model = Contract
    template_name = "contracts/contracts-list.html"
    context_object_name = "contracts"
    permission_required = "contracts.view_contract"


class ContractDetailView(
    LoginRequiredMixin, PermissionRequiredMixin, DetailView
):
    """Детальная информация о контракте."""

    model = Contract
    template_name = "contracts/contracts-detail.html"
    permission_required = "contracts.view_contract"


class ContractCreateView(
    LoginRequiredMixin, PermissionRequiredMixin, CreateView
):
    """Создание контракта."""

    model = Contract
    form_class = ContractForm
    template_name = "contracts/contracts-create.html"
    permission_required = "contracts.add_contract"
    success_url = reverse_lazy("contracts-list")


class ContractUpdateView(
    LoginRequiredMixin, PermissionRequiredMixin, UpdateView
):
    """Редактирование контракта."""

    model = Contract
    form_class = ContractForm
    template_name = "contracts/contracts-edit.html"
    permission_required = "contracts.change_contract"
    success_url = reverse_lazy("contracts-list")


class ContractDeleteView(
    LoginRequiredMixin, PermissionRequiredMixin,
    ProtectedDeleteMixin, DeleteView
):
    """Удаление контракта."""

    model = Contract
    template_name = "contracts/contracts-delete.html"
    permission_required = "contracts.delete_contract"
    success_url = reverse_lazy("contracts-list")

    protected_error_message = 'Нельзя удалить контракт активного клиента.'


class ContractDownloadView(
    LoginRequiredMixin, PermissionRequiredMixin, View
):
    """Защищённое скачивание документа контракта."""

    permission_required = "contracts.view_contract"

    def get(self, request, pk):
        """Возвращает документ авторизованному сотруднику."""
        contract = get_object_or_404(Contract, pk=pk)

        if not contract.document:
            raise Http404("Документ не найден.")

        try:
            document = contract.document.open("rb")
        except FileNotFoundError as error:
            raise Http404("Документ не найден.") from error

        response = FileResponse(
            document,
            as_attachment=True,
            content_type="application/octet-stream",
        )
        response["X-Content-Type-Options"] = "nosniff"
        response["Cache-Control"] = "private, no-store"
        return response

from django.contrib.auth.mixins import (LoginRequiredMixin,
                                        PermissionRequiredMixin)
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import (CreateView, DeleteView, DetailView, ListView,
                                  UpdateView)

from leads.models import Lead

from .forms import CustomerForm
from .models import Customer


class CustomerListView(
    LoginRequiredMixin, PermissionRequiredMixin, ListView
):
    """Список активных клиентов."""

    model = Customer
    template_name = "customers/customers-list.html"
    context_object_name = "customers"
    permission_required = "customers.view_customer"


class CustomerDetailView(
    LoginRequiredMixin, PermissionRequiredMixin, DetailView
):
    """Информация об активном клиенте."""

    model = Customer
    template_name = "customers/customers-detail.html"
    permission_required = "customers.view_customer"


class CustomerCreateView(
    LoginRequiredMixin, PermissionRequiredMixin, CreateView
):
    """Перевод потенциального клиента в активного."""

    model = Customer
    form_class = CustomerForm
    template_name = "customers/customers-create.html"
    permission_required = ("customers.add_customer", "leads.view_lead")
    success_url = reverse_lazy("customers-list")

    def get_initial(self):
        initial = super().get_initial()

        lead = get_object_or_404(
            Lead,
            pk=self.kwargs["lead_pk"],
            customer__isnull=True,
        )

        initial["lead"] = lead.pk
        return initial

    def form_valid(self, form):
        try:
            with transaction.atomic():
                return super().form_valid(form)
        except IntegrityError:
            form.add_error(
                None,
                "Клиент или контракт уже используется.",
            )
            return self.form_invalid(form)


class CustomerUpdateView(
    LoginRequiredMixin, PermissionRequiredMixin, UpdateView
):
    """Редактирование активного клиента."""

    model = Customer
    form_class = CustomerForm
    template_name = "customers/customers-edit.html"
    permission_required = "customers.change_customer"
    success_url = reverse_lazy("customers-list")

    def form_valid(self, form):
        try:
            with transaction.atomic():
                return super().form_valid(form)
        except IntegrityError:
            form.add_error(None, "Контракт уже используется.")
            return self.form_invalid(form)


class CustomerDeleteView(
    LoginRequiredMixin, PermissionRequiredMixin, DeleteView
):
    """Удаление записи об активном клиенте."""

    model = Customer
    template_name = "customers/customers-delete.html"
    permission_required = "customers.delete_customer"
    success_url = reverse_lazy("customers-list")

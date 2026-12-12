from django.urls import path

from .customer_views import (
    CustomerCreateView,
    CustomerDeleteView,
    CustomerDetailView,
    CustomerListView,
    CustomerUpdateView,
)


urlpatterns = [
    path("", CustomerListView.as_view(), name="customers-list"),
    path(
        "new/<int:lead_pk>/",
        CustomerCreateView.as_view(),
        name="customers-create",
    ),
    path("<int:pk>/", CustomerDetailView.as_view(), name="customers-detail"),
    path(
        "<int:pk>/edit/",
        CustomerUpdateView.as_view(),
        name="customers-edit",
    ),
    path(
        "<int:pk>/delete/",
        CustomerDeleteView.as_view(),
        name="customers-delete",
    ),
]

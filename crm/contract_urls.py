from django.urls import path

from .contract_views import (
    ContractCreateView,
    ContractDeleteView,
    ContractDetailView,
    ContractDownloadView,
    ContractListView,
    ContractUpdateView,
)


urlpatterns = [
    path("", ContractListView.as_view(), name="contracts-list"),
    path("new/", ContractCreateView.as_view(), name="contracts-create"),
    path("<int:pk>/", ContractDetailView.as_view(), name="contracts-detail"),
    path(
        "<int:pk>/edit/",
        ContractUpdateView.as_view(),
        name="contracts-edit",
    ),
    path(
        "<int:pk>/delete/",
        ContractDeleteView.as_view(),
        name="contracts-delete",
    ),
    path(
        "<int:pk>/download/",
        ContractDownloadView.as_view(),
        name="contracts-download",
    ),
]

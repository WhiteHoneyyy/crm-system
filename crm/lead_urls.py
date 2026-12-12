from django.urls import path

from .lead_views import (
    LeadCreateView,
    LeadDeleteView,
    LeadDetailView,
    LeadListView,
    LeadUpdateView,
)


urlpatterns = [
    path("", LeadListView.as_view(), name="leads-list"),
    path("new/", LeadCreateView.as_view(), name="leads-create"),
    path("<int:pk>/", LeadDetailView.as_view(), name="leads-detail"),
    path("<int:pk>/edit/", LeadUpdateView.as_view(), name="leads-edit"),
    path(
        "<int:pk>/delete/",
        LeadDeleteView.as_view(),
        name="leads-delete",
    ),
]

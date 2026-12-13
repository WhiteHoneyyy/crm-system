from django.urls import path

from .statistics_views import AdvertisementStatisticsView
from .views import (AdvertisementCreateView, AdvertisementDeleteView,
                    AdvertisementDetailView, AdvertisementListView,
                    AdvertisementUpdateView)

urlpatterns = [
    path(
        "statistic/",
        AdvertisementStatisticsView.as_view(),
        name="ads-statistic",
    ),
    path("", AdvertisementListView.as_view(), name="ads-list"),
    path("new/", AdvertisementCreateView.as_view(), name="ads-create"),
    path("<int:pk>/", AdvertisementDetailView.as_view(), name="ads-detail"),
    path(
        "<int:pk>/edit/",
        AdvertisementUpdateView.as_view(),
        name="ads-edit",
    ),
    path(
        "<int:pk>/delete/",
        AdvertisementDeleteView.as_view(),
        name="ads-delete",
    ),
]

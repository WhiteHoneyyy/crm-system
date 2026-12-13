from django.contrib import admin
from django.urls import include, path

from users.views import HomeView


urlpatterns = [
    path("customers/", include("customers.urls")),
    path("contracts/", include("contracts.urls")),
    path("leads/", include("leads.urls")),
    path("ads/", include("advertisements.urls")),
    path("products/", include("products.urls")),
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", HomeView.as_view(), name="home"),
]

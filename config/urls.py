from django.contrib import admin
from django.urls import include, path

from crm.views import HomeView


urlpatterns = [
    path("customers/", include("crm.customer_urls")),
    path("contracts/", include("crm.contract_urls")),
    path("leads/", include("crm.lead_urls")),
    path("ads/", include("crm.advertisement_urls")),
    path("products/", include("crm.product_urls")),
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", HomeView.as_view(), name="home"),
]

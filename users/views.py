from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from advertisements.models import Advertisement
from customers.models import Customer
from leads.models import Lead
from products.models import Product


class HomeView(LoginRequiredMixin, TemplateView):
    """Главная страница CRM."""

    template_name = "users/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            products_count=Product.objects.count(),
            advertisements_count=Advertisement.objects.count(),
            leads_count=Lead.objects.count(),
            customers_count=Customer.objects.count(),
        )
        return context

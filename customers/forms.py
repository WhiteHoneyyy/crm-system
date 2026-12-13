from django import forms

from contracts.models import Contract
from leads.models import Lead

from .models import Customer


class CustomerForm(forms.ModelForm):
    """Форма активного клиента."""

    class Meta:
        model = Customer
        fields = ("lead", "contract")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        lead_id = self.initial.get("lead")

        if lead_id:
            self.fields["lead"].queryset = Lead.objects.filter(
                pk=lead_id
            )

        self.fields["lead"].disabled = True

        contracts = Contract.objects.filter(customer__isnull=True)

        if self.instance.pk:
            contracts = contracts | Contract.objects.filter(
                pk=self.instance.contract_id
            )

        self.fields["contract"].queryset = contracts

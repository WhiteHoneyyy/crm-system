from pathlib import Path

from django import forms

from .models import Contract


class ContractForm(forms.ModelForm):
    """Форма создания и редактирования контракта."""

    class Meta:
        model = Contract
        fields = (
            "name",
            "product",
            "document",
            "start_date",
            "duration",
            "amount",
        )
        widgets = {
            "start_date": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"},
            ),
            "document": forms.FileInput(
                attrs={"accept": ".pdf,.doc,.docx"}
            ),
        }
        help_texts = {
            "duration": "Например: 30 00:00:00 (30 дней).",
            "document": "PDF, DOC или DOCX. Максимум 10 МБ.",
        }

    def clean_document(self):
        """Проверка загружаемого документа."""
        document = self.cleaned_data["document"]

        if document:
            extension = Path(document.name).suffix.lower()

            if extension not in {".pdf", ".doc", ".docx"}:
                raise forms.ValidationError(
                    "Разрешены только PDF, DOC и DOCX."
                )

            if document.size > 10 * 1024 * 1024:
                raise forms.ValidationError(
                    "Размер документа не должен превышать 10 МБ."
                )

        return document

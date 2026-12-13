from django.db.models.deletion import ProtectedError
from django.shortcuts import render


class ProtectedDeleteMixin:  # pylint: disable=too-few-public-methods
    """Обработка удаления связанных объектов."""

    protected_error_message = "Нельзя удалить связанную запись."

    def form_valid(self, form):
        """Удаляет объект или отображает сообщение об ошибке."""
        try:
            return super().form_valid(form)
        except ProtectedError:
            return render(
                self.request,
                self.template_name,
                {
                    "object": self.object,
                    "form": form,
                    "error": self.protected_error_message,
                },
                status=409,
            )

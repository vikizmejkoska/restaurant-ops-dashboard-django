from django.contrib import messages
from django.db.models import ProtectedError
from django.shortcuts import redirect


class DeleteMessageMixin:
    success_message = ""
    protected_error_message = ""

    def form_valid(self, form):
        try:
            response = super().form_valid(form)
        except ProtectedError:
            if self.protected_error_message:
                messages.error(self.request, self.protected_error_message)
                return redirect(self.get_success_url())
            raise
        messages.success(self.request, self.success_message)
        return response

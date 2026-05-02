from django import forms

from .models import Order


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            "restaurant",
            "customer_name",
            "customer_phone",
            "notes",
        ]
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 4}),
        }


class OrderStatusForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["status"]

    def clean_status(self):
        new_status = self.cleaned_data["status"]
        if self.instance:
            error_message = self.instance.get_transition_error(new_status)
            if error_message:
                raise forms.ValidationError(error_message)
        return new_status

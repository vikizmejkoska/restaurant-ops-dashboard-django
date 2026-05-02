from django import forms

from .models import MenuItem, Restaurant


class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = [
            "name",
            "address",
            "phone",
            "is_active",
            "opening_time",
            "closing_time",
        ]
        widgets = {
            "opening_time": forms.TimeInput(attrs={"type": "time"}),
            "closing_time": forms.TimeInput(attrs={"type": "time"}),
        }


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = [
            "restaurant",
            "name",
            "category",
            "description",
            "price",
            "preparation_time",
            "is_available",
        ]

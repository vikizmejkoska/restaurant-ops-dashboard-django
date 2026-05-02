from django.contrib import admin
from .models import Restaurant, MenuItem


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "is_active", "opening_time", "closing_time")
    list_filter = ("is_active",)
    search_fields = ("name", "address", "phone")


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("name", "restaurant", "category", "price", "preparation_time", "is_available")
    list_filter = ("category", "is_available", "restaurant")
    search_fields = ("name", "restaurant__name")
from django.contrib import admin

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline]
    list_display = (
        "id",
        "restaurant",
        "customer_name",
        "status",
        "total_price",
        "created_at",
    )
    list_filter = ("status", "restaurant", "created_at")
    search_fields = ("customer_name", "customer_phone", "restaurant__name")


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("order", "menu_item", "quantity", "unit_price")
    list_filter = ("order__restaurant", "menu_item")
    search_fields = ("order__customer_name", "menu_item__name", "order__restaurant__name")

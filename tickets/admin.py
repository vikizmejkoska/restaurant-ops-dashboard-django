from django.contrib import admin

from .models import SupportTicket


@admin.register(SupportTicket)
class SupportTicketAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "restaurant",
        "order",
        "issue_type",
        "priority",
        "status",
        "created_at",
    )
    list_filter = ("priority", "status", "restaurant", "created_at")
    search_fields = ("restaurant__name", "issue_type", "description")

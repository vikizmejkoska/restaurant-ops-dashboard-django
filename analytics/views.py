from decimal import Decimal

from django.db.models import Sum
from django.shortcuts import render
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from orders.models import Order
from restaurants.models import MenuItem, Restaurant
from tickets.models import SupportTicket
from users.permissions import can_access_dashboard, role_required


def get_dashboard_metrics():
    total_revenue = (
        Order.objects.filter(status=Order.Status.COMPLETED).aggregate(
            total=Sum("total_price")
        )["total"]
        or Decimal("0.00")
    )

    return {
        "total_restaurants": Restaurant.objects.count(),
        "active_restaurants": Restaurant.objects.filter(is_active=True).count(),
        "total_menu_items": MenuItem.objects.count(),
        "available_menu_items": MenuItem.objects.filter(is_available=True).count(),
        "total_orders": Order.objects.count(),
        "completed_orders": Order.objects.filter(
            status=Order.Status.COMPLETED
        ).count(),
        "cancelled_orders": Order.objects.filter(
            status=Order.Status.CANCELLED
        ).count(),
        "open_tickets": SupportTicket.objects.filter(
            status=SupportTicket.Status.OPEN
        ).count(),
        "urgent_tickets": SupportTicket.objects.filter(
            priority=SupportTicket.Priority.URGENT
        ).count(),
        "total_revenue_from_completed_orders": total_revenue,
    }


@role_required(
    can_access_dashboard,
    redirect_name="home",
    message="You do not have permission to access the dashboard.",
)
def dashboard_view(request):
    return render(
        request,
        "dashboard.html",
        {"stats": get_dashboard_metrics()},
    )


class DashboardAnalyticsView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response(get_dashboard_metrics())

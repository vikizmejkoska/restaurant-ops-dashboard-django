from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render


class DashboardLoginView(LoginView):
    template_name = "registration/login.html"
    redirect_authenticated_user = True


class DashboardLogoutView(LogoutView):
    http_method_names = ["get", "post", "options"]


def home_view(request):
    return render(request, "home.html")


def api_docs_view(request):
    sections = [
        {
            "title": "Restaurants API",
            "description": "Manage restaurant records and basic location/contact information.",
            "endpoints": [
                {
                    "methods": ["GET", "POST"],
                    "path": "/api/restaurants/",
                    "summary": "List restaurants or create a new restaurant.",
                },
                {
                    "methods": ["GET", "PUT", "PATCH", "DELETE"],
                    "path": "/api/restaurants/<id>/",
                    "summary": "Retrieve, update, or delete a restaurant.",
                },
            ],
        },
        {
            "title": "Menu Items API",
            "description": "Work with restaurant menu items, categories, pricing, and availability.",
            "endpoints": [
                {
                    "methods": ["GET", "POST"],
                    "path": "/api/menu-items/",
                    "summary": "List menu items or create a new item.",
                },
                {
                    "methods": ["GET", "PUT", "PATCH", "DELETE"],
                    "path": "/api/menu-items/<id>/",
                    "summary": "Retrieve, update, or delete a menu item.",
                },
            ],
        },
        {
            "title": "Orders API",
            "description": "Track customer orders and apply status workflow updates.",
            "endpoints": [
                {
                    "methods": ["GET", "POST"],
                    "path": "/api/orders/",
                    "summary": "List orders or create a new order.",
                },
                {
                    "methods": ["GET", "PUT", "PATCH", "DELETE"],
                    "path": "/api/orders/<id>/",
                    "summary": "Retrieve, update, or delete an order.",
                },
                {
                    "methods": ["PUT", "PATCH"],
                    "path": "/api/orders/<id>/status/",
                    "summary": "Update only the order status with transition validation.",
                },
            ],
        },
        {
            "title": "Tickets API",
            "description": "Create and manage operational support tickets linked to restaurants and orders.",
            "endpoints": [
                {
                    "methods": ["GET", "POST"],
                    "path": "/api/tickets/",
                    "summary": "List support tickets or create a new ticket.",
                },
                {
                    "methods": ["GET", "PUT", "PATCH", "DELETE"],
                    "path": "/api/tickets/<id>/",
                    "summary": "Retrieve, update, or delete a support ticket.",
                },
                {
                    "methods": ["PUT", "PATCH"],
                    "path": "/api/tickets/<id>/status/",
                    "summary": "Update only the support ticket status.",
                },
            ],
        },
        {
            "title": "Analytics API",
            "description": "Expose lightweight operational analytics for dashboard and reporting views.",
            "endpoints": [
                {
                    "methods": ["GET"],
                    "path": "/api/analytics/",
                    "summary": "Redirect to or reference the analytics dashboard endpoint.",
                },
                {
                    "methods": ["GET"],
                    "path": "/api/analytics/dashboard/",
                    "summary": "Return the aggregated dashboard metrics payload.",
                },
            ],
        },
    ]
    return render(request, "api_docs.html", {"sections": sections})

"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path

from analytics.views import dashboard_view
from config.views import DashboardLoginView, DashboardLogoutView, api_docs_view, home_view
from orders.views import (
    OrderCreateView,
    OrderDeleteView,
    OrderStatusUpdateView,
    OrderUpdateView,
    order_list_view,
)
from restaurants.views import (
    MenuItemCreateView,
    MenuItemDeleteView,
    MenuItemUpdateView,
    RestaurantCreateView,
    RestaurantDeleteView,
    RestaurantUpdateView,
    menu_item_list_view,
    restaurant_list_view,
)
from tickets.views import (
    SupportTicketCreateView,
    SupportTicketDeleteView,
    SupportTicketStatusUpdateView,
    SupportTicketUpdateView,
    ticket_list_view,
)

urlpatterns = [
    path("", home_view, name="home"),
    path("api/docs/", api_docs_view, name="api-docs"),
    path("accounts/login/", DashboardLoginView.as_view(), name="login"),
    path("accounts/logout/", DashboardLogoutView.as_view(), name="logout"),
    path("dashboard/", dashboard_view, name="dashboard"),
    path("restaurants/", restaurant_list_view, name="restaurant-web-list"),
    path("restaurants/create/", RestaurantCreateView.as_view(), name="restaurant-create"),
    path("restaurants/<int:pk>/edit/", RestaurantUpdateView.as_view(), name="restaurant-edit"),
    path("restaurants/<int:pk>/delete/", RestaurantDeleteView.as_view(), name="restaurant-delete"),
    path("menu-items/", menu_item_list_view, name="menu-item-web-list"),
    path("menu-items/create/", MenuItemCreateView.as_view(), name="menu-item-create"),
    path("menu-items/<int:pk>/edit/", MenuItemUpdateView.as_view(), name="menu-item-edit"),
    path("menu-items/<int:pk>/delete/", MenuItemDeleteView.as_view(), name="menu-item-delete"),
    path("orders/", order_list_view, name="order-web-list"),
    path("orders/create/", OrderCreateView.as_view(), name="order-create"),
    path("orders/<int:pk>/edit/", OrderUpdateView.as_view(), name="order-edit"),
    path("orders/<int:pk>/delete/", OrderDeleteView.as_view(), name="order-delete"),
    path("orders/<int:pk>/status/", OrderStatusUpdateView.as_view(), name="order-status-web"),
    path("tickets/", ticket_list_view, name="ticket-web-list"),
    path("tickets/create/", SupportTicketCreateView.as_view(), name="ticket-create"),
    path("tickets/<int:pk>/edit/", SupportTicketUpdateView.as_view(), name="ticket-edit"),
    path("tickets/<int:pk>/delete/", SupportTicketDeleteView.as_view(), name="ticket-delete"),
    path("tickets/<int:pk>/status/", SupportTicketStatusUpdateView.as_view(), name="ticket-status-web"),
    path("admin/", admin.site.urls),
    path("api/restaurants/", include("restaurants.urls")),
    path("api/menu-items/", include("restaurants.menu_item_urls")),
    path("api/orders/", include("orders.urls")),
    path("api/tickets/", include("tickets.urls")),
    path("api/analytics/", include("analytics.urls")),
]
